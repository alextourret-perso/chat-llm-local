from datetime import date

prenom = input('Votre prénom? ')
annee = input('Votre année de naissance? ')

age = date.today().year - int(annee)
if age < 18:
    type_personne = 'mineur'
elif age < 65:
    type_personne = 'adulte'
else: 
    type_personne = 'senior'

print (f"Bonjour {prenom}, vous avez {age} ans et vous êtes un {type_personne}")