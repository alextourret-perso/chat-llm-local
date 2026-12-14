import streamlit as st
from ollama import chat
from ollama import ResponseError
import time
import keyboard
import os
import psutil


MODELE = "gemma3:4b"
PROMPT_SYSTEME = "Réponds de maniére concise et en français aux questions posées. Si tu ne sais pas, dit simplement « je ne sais pas » plutôt que d'inventer."

def quitter():
    time.sleep(2)
    keyboard.press_and_release('ctrl+w')  # ferme l'onglet
    p = psutil.Process(os.getpid())
    p.terminate()  # tue le processus Streamlit

def ajout_prompt_system():
    st.session_state.messages.append({"role": "system", "content": PROMPT_SYSTEME})

st.title("Mon premier ChatBot")

#initialise l'historique de chat
if "messages" not in st.session_state:
    st.session_state.messages = []
    ajout_prompt_system()


for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])



if prompt := st.chat_input("What is up?"):
    if prompt == "/reset":
        st.session_state.messages = []
        ajout_prompt_system()
    else:
        # Affiche les messages de l'utilisateur dans le chat container
        with st.chat_message("user"):
            st.markdown(prompt)
        
        try:
            # Ajoute le message utilisateur dans le chat history
            st.session_state.messages.append({"role": "user", "content": prompt})
            ##Envoi vers Ollama 
            response = ""
            for morceau in chat(model=MODELE, 
                                    messages=[{"role": m["role"], "content": m["content"]}
                                    for m in st.session_state.messages]#historique
                                    , stream=True):
                    response += morceau['message']['content']
                #response = f"Echo: {prompt}"
            # Affiche les réponses de l'assistant dans le chat container
            with st.chat_message("assistant"):
                st.markdown(response)
            # Ajoute les réponses de l'assistant dans le chat history
            st.session_state.messages.append({"role": "assistant", "content": response})

        except ConnectionError:
            st.error("Impossible d'établir la connexion à Ollama")
        except httpx.ConnectError as e:
            st.error(f"Impossible d'établir la connexion à Ollama : {e}")
        except ResponseError as e:
            if e.status_code == 404:
                st.error(f"l'erreur 404:{e.error}")
            else:
                st.error(f"Erreur: {e.error}")

st.write(st.session_state.messages)
