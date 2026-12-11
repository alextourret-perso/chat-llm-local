def vitesse_estimee(taille_go, bande_passante=60, rendement=0.4):
    resultat = (bande_passante/taille_go)*rendement
    return resultat

def ram_necessaire(taille_go):
    resultat = taille_go * 1.25
    return resultat


modeles = {"llama3.2:3b":2, "qwen3.5:0.8b":1.2, "ministral-3:8b":6, "gemma3:4b":3.4}


for modele, taille in modeles.items():
    print(f"Pour le modéle {modele} de taille {taille}, la vitesse estimée est de {vitesse_estimee(taille):.1f} tokens/s")
    print(f"la taille de la RAM est de {ram_necessaire(taille):.1f} Go")