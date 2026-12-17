# Chatbot local avec Ollama, Python et Streamlit
Le programme permet de dialoguer avec un LLM local.

## Contexte
Un projet d'apprentissage, en 13 jours, d'un chat avec un LLM local.

## Fonctionnalités du ChatBot
Il fonctionne **100 % en local**, affiche la réponse en streaming, garde la mémoire de la conversation et gère les erreurs.

## Prérequis
- Windows version 10 ou plus récent
- Python version 3.12 ou plus récent
- Ollama en version 0.40 ou plus récent
- Modèle gemma3:4b

## Installation
Récupération du projet : 
`git clone https://github.com/alextourret-perso/chat-llm-local.git`, puis `cd chat-llm-local`.

Installation d'Ollama https://ollama.com/download

Télécharger le modèle : « Modèle gemma3:4b » 
```
ollama pull gemma3:4b
``` 

installation du .venv
```
python -m venv .venv    
```
activation du .venv
```
.venv\Scripts\Activate.ps1  
```
installation de la dernière version de pip
```
python.exe -m pip install --upgrade pip
```
installation de la dernière bibliothèque Python ollama
```
pip install ollama
```
installation de streamlit
```
pip install streamlit
```


## Lancement du ChatBot par le terminal
Le ChatBot peut se lancer via la commande:
```
python chatbot.py
```

### Commandes disponibles
#### /historique
Affiche l'ensemble des dialogues entre l'utilisateur et le chatbot
#### /reset
Remet à zéro l'historique des dialogues
#### /bye
Quitter l'application

## Lancement du ChatBot web

### Fonctionnalités spécifiques
- Affichage en streaming
- Réglages dans la barre latérale du prompt system, de la température et du modèle
- sauvegarde et rechargement des conversations
- limitation des messages envoyés aux 5 derniéres questions/réponses

Le ChatBot peut se lancer via la commande:
```
streamlit run app.py
```
### Commande disponible
#### Bouton nouvelle conversation
Remet à zéro l'historique des dialogues

#### Bouton charger la conversation
Charge la conversation sélectionner dans la listbox conversations enregistrées

## À venir
Docker…
