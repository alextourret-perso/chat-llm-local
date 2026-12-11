from ollama import chat
from ollama import ResponseError

prompt_system = "Réponds de maniére concise et en français aux questions posées. Si tu ne sais pas, dit simplement « je ne sais pas » plutôt que d'inventer."
message_user = "Quel est la capital de l'allemagne"

url = 'http://localhost:11434/api/chat'
messages= [
                {
                    "role":"system", 
                    "content":prompt_system
                },
                {
                    "role":"user",
                    "content":"Je m'appelle Alexandre"
                },
                {
                    "role":"assistant",
                    "content":"Enchanté Alexandre !"
                },
                {
                    "role":"user",
                    "content":"Comment je m'appelle ?"#message_user
                }
            ]

try:
    response = chat(model= "gemma3:4b", messages=messages, stream=False)
    
    print(f"la reponse est {response['message']['content']}")
except ConnectionError:
    print("Impossible d'établir la connexion à Ollama")
except ResponseError as e:
    if e.status_code == 404:
        print(f"l'erreur 404:{e.error}")
    else:
        print(f"Erreur: {e.error}")