import json


liste_message = [
                {"role":"user", "content":"Où est la bibliothèque ?"},
                {"role":"assistant", "content":"La bibliothèque est située au centre-ville"}
                ]
with open("exercices/test.json", "w", encoding="utf-8") as f:
    json.dump(liste_message, f, indent = 2, ensure_ascii=False)

retour_liste = json.load(open("exercices/test.json", "r", encoding="utf-8"))

if retour_liste == liste_message:
    print("Le contenu du fichier JSON est identique à la liste d'origine.")