import streamlit as st
from ollama import ResponseError
import httpx
from datetime import datetime
import config
import llm
import stockage

def nouvelle_conversation(prompt_system):
    st.session_state.id_conversation = datetime.now().strftime("%Y%m%d_%H%M%S") 
    st.session_state.messages = [{"role": "system", "content": prompt_system}]

def chargement_conversation(id_conversation):
    st.session_state.messages = stockage.charger(id_conversation)
    st.session_state.id_conversation = id_conversation
    st.session_state.prompt_system = st.session_state.messages[0]["content"]

@st.cache_data
def cached_format(messages, id_conversation):
    if not id_conversation:
        return ""
    else:
        return stockage.convertion_markdown(messages, id_conversation)


st.title("Mon premier ChatBot")
st.sidebar.title("Paramètres")

try:
    liste_modeles = llm.lister_modeles()
except ConnectionError:
    st.error("Impossible d'établir la connexion à Ollama")
    st.stop()
    
if not liste_modeles:
    st.error("Aucun modèle disponible sur Ollama")
    st.stop()
else:
    index_modele_defaut = liste_modeles.index(config.MODELE) if config.MODELE in liste_modeles else 0

if "prompt_system" not in st.session_state:
    st.session_state.prompt_system = config.PROMPT_SYSTEME

conversations = stockage.lister()



with st.sidebar:
    prompt_system = st.text_area("Prompt systéme: ", key = "prompt_system")
    temperature = st.slider("Température", min_value = 0.0, max_value = 1.5, value = 0.5, step = 0.1)
    select_model = st.selectbox("Modèle", options=liste_modeles, index=index_modele_defaut)
    id_conversation = st.selectbox("conversations enregistrées", options = conversations)
    st.button("Charger la conversation", on_click=chargement_conversation, args=(id_conversation,), disabled = not conversations)
    st.button("Nouvelle conversation", on_click=nouvelle_conversation, args=(prompt_system,))
    
    
#initialise l'historique de chat
if "messages" not in st.session_state:
    nouvelle_conversation(prompt_system)

if st.session_state.messages[0]["content"] != prompt_system:
    nouvelle_conversation(prompt_system)
    st.info("Le prompt système a été modifié.")

with st.sidebar:
    st.download_button(
        label="Sauvegarder la conversation en Markdown",
        data=cached_format(st.session_state.messages, st.session_state.id_conversation),
        file_name=f"{st.session_state.id_conversation}.md",
        mime="text/plain",
        icon=":material/download:",
        disabled = not conversations
        )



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
            texte_response = st.write_stream(llm.flux_texte(historique_message=llm.messages_a_envoyer(st.session_state.messages), 
                                                    temperature=temperature, 
                                                    select_model=select_model))

        # Ajoute les réponses de l'assistant dans le chat history
        st.session_state.messages.append({"role": "assistant", "content": texte_response})
        stockage.sauvegarder(st.session_state.id_conversation, st.session_state.messages)
        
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

