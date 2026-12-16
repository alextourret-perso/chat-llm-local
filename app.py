from pathlib import Path
import streamlit as st
from ollama import ResponseError
import ollama
import httpx
import chatbot
from datetime import datetime
import json

DOSSIER_CONVERSATIONS = Path(__file__).parent / "conversations"
MAX_MESSAGES_ENVOYES = 10

DOSSIER_CONVERSATIONS.mkdir(parents=True, exist_ok=True)

def flux_texte(historique_message, temperature, select_model):
    for morceau in ollama.chat(model=select_model,
                        messages=historique_message                                   
                        , options ={"temperature": temperature}
                        , stream=True):
        yield morceau["message"]["content"]

        
def nouvelle_conversation(prompt_system):
    st.session_state.id_conversation = datetime.now().strftime("%Y%m%d_%H%M%S") 
    st.session_state.messages = [{"role": "system", "content": prompt_system}]

def sauvegarder_conversation():
    with open(DOSSIER_CONVERSATIONS / f"{st.session_state.id_conversation}.json", "w", encoding="utf-8") as f:
        json.dump(st.session_state.messages, f, indent= 2 , ensure_ascii= False)

def lister_conversations():
    conversations = []
    for file in DOSSIER_CONVERSATIONS.glob("*.json"):
        conversations.append(file.stem)
    conversations.sort(reverse=True)
    return conversations

def charger_conversation(id_conversation):
    with open(DOSSIER_CONVERSATIONS / f"{id_conversation}.json", "r", encoding="utf-8") as f:
        st.session_state.messages = json.load(f)
        st.session_state.id_conversation = id_conversation
        st.session_state.prompt_system = st.session_state.messages[0]["content"]

def messages_a_envoyer(messages):
    return [messages[0]] + messages[1:][-MAX_MESSAGES_ENVOYES:]

st.title("Mon premier ChatBot")
st.sidebar.title("Paramètres")

try:
    response: ollama.ListResponse = ollama.list()
except ConnectionError:
    st.error("Impossible d'établir la connexion à Ollama")
    st.stop()
    
models = [model.name for model in response.models]
if not models:
    st.error("Aucun modèle disponible sur Ollama")
    st.stop()
else:
    index_modele_defaut = models.index(chatbot.MODELE) if chatbot.MODELE in models else 0

if "prompt_system" not in st.session_state:
    st.session_state.prompt_system = chatbot.PROMPT_SYSTEME

conversations = lister_conversations()


with st.sidebar:
    prompt_system = st.text_area("Prompt systéme: ", value = chatbot.PROMPT_SYSTEME)
    temperature = st.slider("Température", min_value = 0.0, max_value = 1.5, value = 0.5, step = 0.1)
    select_model = st.selectbox("Modèle", options=models, index=index_modele_defaut)
    id_conversation = st.selectbox("conversations enregistrées", options = conversations)
    st.button("Charger la conversation", on_click=charger_conversation, args=(id_conversation,), disabled = not conversations)
    st.button("Nouvelle conversation", on_click=nouvelle_conversation, args=(prompt_system,))
    

#initialise l'historique de chat
if "messages" not in st.session_state:
    nouvelle_conversation(prompt_system)

if st.session_state.messages[0]["content"] != prompt_system:
    nouvelle_conversation(prompt_system)
    st.info("Le prompt système a été modifié.")





prompt = st.chat_input("Que veux-tu savoir?")

for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])


if prompt:
    # Affiche les messages de l'utilisateur dans le chat container
    with st.chat_message("user"):
        st.markdown(prompt)
    
    try:
        
        # Ajoute le message utilisateur dans le chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        ##Envoi vers Ollama retour en streaming
        with st.chat_message("assistant"):
            response = st.write_stream(flux_texte(historique_message=messages_a_envoyer(st.session_state.messages), 
                                                    temperature=temperature, 
                                                    select_model=select_model))

        # Ajoute les réponses de l'assistant dans le chat history
        st.session_state.messages.append({"role": "assistant", "content": response})
        sauvegarder_conversation()

    except ConnectionError:
        st.error("Impossible d'établir la connexion à Ollama")
        st.session_state.messages.pop()
    except httpx.ConnectError as e:
        st.error(f"Impossible d'établir la connexion à Ollama : {e}")
        st.session_state.messages.pop()
    except ResponseError as e:
        st.session_state.messages.pop()
        if e.status_code == 404:
            st.error(f"l'erreur 404:{e.error}")
        else:
            st.error(f"Erreur: {e.error}")

