import requests
NS_PAR_SECONDE = 1_000_000_000
def vitesse(eval_count, eval_duration):
    resultat = eval_count/(eval_duration/NS_PAR_SECONDE)
    return resultat

body_json = {"model": "gemma3:4b", "prompt": "Capital de la France?", "stream": False}
url = 'http://localhost:11434/api/generate'
resultat_http = requests.post(url=url, json=body_json)
print(resultat_http.status_code)
reponse = resultat_http.json()
print(reponse)
vitesse_generation = vitesse(reponse['eval_count'], reponse['eval_duration'])
print(f"la vitesse de génération est de {vitesse_generation:.1f} tokens/s")
print(f"le temps de chargement est de {(reponse['load_duration']/NS_PAR_SECONDE):.3f} secondes")
