import requests

prompt_system = "Réponds de maniére concise et en français aux questions posées. Si tu ne sais pas, dit simplement « je ne sais pas » plutôt que d'inventer."
message_user = "Quel est la capital de l'allemagne"

url = 'http://localhost:11434/api/chat'
body_json = {"model": "gemma3:4b", 
             "messages": [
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
             ],
             "stream": False
}

try:
    resultat_http = requests.post(url = url, json = body_json)
    resultat_http.raise_for_status() 
    print(resultat_http.status_code)
    reponse = resultat_http.json()

    print(f"la reponse est {reponse['message']['content']}")
except requests.exceptions.ConnectionError:
    print("Impossible d'établir la connexion à Ollama")
except requests.exceptions.HTTPError as err:
    if err.response.status_code == 404:
        print(f"Erreur 404 : {err.response.json()['error']}")
    else:
        print(f"Erreur: {err.response.json()['error']}")