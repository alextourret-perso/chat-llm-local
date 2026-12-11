from datetime import date

prenom = input('Votre prénom? ')
annee = input('Votre année de naissance? ')

age = date.today().year - int(annee)

print (f"Bonjour {prenom}, vous avez {age} ans")