import streamlit as st
from ollama import ResponseError
import ollama
import httpx
import chatbot

def flux_texte(historique_message, temperature, select_model):
    for morceau in ollama.chat(model=select_model,
                        messages=historique_message                                   
                        , options ={"temperature": temperature}
                        , stream=True):
        yield morceau["message"]["content"]



def nouvelle_conversation(prompt_system):
    st.session_state.messages = [{"role": "system", "content": prompt_system}]

st.title("Mon premier ChatBot")
st.sidebar.title("Paramètres")
with st.sidebar:
    prompt_system = st.text_area("Prompt systéme: ", value = chatbot.PROMPT_SYSTEME)
    temperature = st.slider("Température", min_value = 0.0, max_value = 1.5, value = 0.5, step = 0.1)
    response: ollama.ListResponse = ollama.list()
    models = [model.name for model in response.models]
    select_model = st.selectbox("Modèle", options=models, index=models.index(chatbot.MODELE))



#initialise l'historique de chat
if "messages" not in st.session_state:
    nouvelle_conversation(prompt_system)

if st.session_state.messages[0]["content"] != prompt_system:
    nouvelle_conversation(prompt_system)
    st.info("Le prompt système a été modifié.")





prompt = st.chat_input("Que veux-tu savoir?")
if prompt == "/reset":
    nouvelle_conversation(prompt_system)

for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])


if prompt:
    if prompt != "/reset":
        # Affiche les messages de l'utilisateur dans le chat container
        with st.chat_message("user"):
            st.markdown(prompt)
        
        try:
            
            # Ajoute le message utilisateur dans le chat history
            st.session_state.messages.append({"role": "user", "content": prompt})
            ##Envoi vers Ollama retour en streaming
            with st.chat_message("assistant"):
                response = st.write_stream(flux_texte(historique_message=st.session_state.messages, 
                                                      temperature=temperature, 
                                                      select_model=select_model))

            # Ajoute les réponses de l'assistant dans le chat history
            st.session_state.messages.append({"role": "assistant", "content": response})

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
st.write(st.session_state.messages)
