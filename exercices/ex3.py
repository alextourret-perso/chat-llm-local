liste = ["llama3.2:3b", "qwen3.5:0.8b", "ministral-3:8b", "gemma3:4b" ]
listesaisie = []
for _ in range(4):
    reponse = input('nom du modele ')
    listesaisie.append(reponse)

for index, modele in enumerate(liste, start=1):
    print(f"{str(index)}:{modele}")

for index, modele in enumerate(listesaisie, start=1):
    print(f"{str(index)}:{modele}")

print(f"il y a {len(liste)} modéles")