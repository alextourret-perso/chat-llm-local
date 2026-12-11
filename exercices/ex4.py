def Calcul_vitesse_estimee(taille):
    resultat = ((60/float(taille))*0.4)
    return resultat

DictModele = {"llama3.2:3b":"2", "qwen3.5:0.8b":"1.2", "ministral-3:8b":"6", "gemma3:4b":"3.4"}


for modele, taille in DictModele.items():
    print(f"Pour le modéle {modele} de taille {taille}, la vitesse estimée est de {Calcul_vitesse_estimee(taille):.1f} tokens/s")