import streamlit as st
from ollama import chat
from ollama import ResponseError
import httpx
import chatbot
import time

def ajout_prompt_system():
    st.session_state.messages.append({"role": "system", "content": chatbot.PROMPT_SYSTEME})

def stream_data(reponse):
    for word in reponse.split(" "):
        yield word + " "
        time.sleep(0.02)

st.title("Mon premier ChatBot")

#initialise l'historique de chat
if "messages" not in st.session_state:
    st.session_state.messages = []
    ajout_prompt_system()


prompt = st.chat_input("Que veux-tu savoir?")
if prompt == "/reset":
    st.session_state.messages = []
    ajout_prompt_system()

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
            ##Envoi vers Ollama 
            response = ""
            for morceau in chat(model=chatbot.MODELE, 
                                messages=st.session_state.messages                                   
                                , stream=True):
                    response += morceau['message']['content']
            # Affiche les réponses de l'assistant dans le chat container
            with st.chat_message("assistant"):
                st.write_stream(stream_data(response))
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
