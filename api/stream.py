from ollama import chat
from ollama import ResponseError
import time

PROMPT_SYSTEME = "Réponds de maniére concise et en français aux questions posées. Si tu ne sais pas, dit simplement « je ne sais pas » plutôt que d'inventer."
MODELE = "gemma3:4b"
MESSAGE_USER = "Bonjour comment ça va?"

messages= [
                {
                    "role":"system", 
                    "content":PROMPT_SYSTEME
                },
                {
                    "role":"user",
                    "content":MESSAGE_USER
                }
            ]

try:
    affichage_temps = True
    start = time.perf_counter()
    for morceau in chat(model=MODELE, messages=messages, stream=True):
        if affichage_temps:
            elapsed = time.perf_counter() - start
            print(f"Durée premier token : {elapsed:.6f} s")
            affichage_temps = False
        
        print(f"{morceau['message']['content']}", end="", flush= False)

    elapsed = time.perf_counter() - start
    print()
    print(f"Durée total : {elapsed:.6f} s")
    #print(f"la reponse est {response['message']['content']}")
except ConnectionError:
    print("Impossible d'établir la connexion à Ollama")
except ResponseError as e:
    if e.status_code == 404:
        print(f"l'erreur 404:{e.error}")
    else:
        print(f"Erreur: {e.error}")