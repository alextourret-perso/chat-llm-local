# Chatbot local avec Ollama, Python et Streamlit
Le programme permet de dialoguer avec un LLM local.

## Contexte
Un projet d'apprentissage, en 13 jours, d'un chat avec un LLM local.
![Capture de l'application](docs/capture.png)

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
installation des bibliothéques du projet
```
pip install -r requirements.txt
```
## Configuration

### Variables d'environnement
CHAT_DOSSIER_CONVERSATIONS = dossier contenant les conversations sauvegardées
CHAT_MAX_MESSAGES_ENVOYES = nombre de messages envoyés au LLM
CHAT_PROMPT_SYSTEME = prompt system par défaut
CHAT_MODELE = Modèle utilisé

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

#### Bouton Sauvegarder la conversation en Markdown
Sauvegarde la conversation dans un fichier markdown

## Tests
installer pytest 
```
pip install -r requirements-dev.txt
```
lancer python -m pytest -v à lancer depuis la racine.

## Lancement avec Docker

### Les prérequis : 
Docker Desktop (version récente) et 

Ollama lancé sous Windows avec le modèle téléchargé 
```
ollama pull gemma3:4b
```

###Le lancement : 
```
docker compose up -d --build
```

Puis aller à l'adresse http://localhost:8501 

### L'arrêt : 
```
docker compose down
```
Ou avec suppression des volumes 
```
docker compose down -v 
```
⚠️ Donc toutes les conversations

### La configuration : 
Le changement de modèle se fait avec la variable CHAT_MODELE dans compose.yaml

### L'architecture : 
```
[Navigateur] → [Conteneur : Streamlit] → [Ollama sous Windows]
```

L'application Python tourne dans un conteneur, et le modèle tourne dans Ollama, installé directement sous Windows. 
Le conteneur le joint via host.docker.internal.
L'utilisation de Docker permet une installation facile sans se préoccuper des bibliothèques à charger.
Le conteneur embarque aussi la bonne version de Python.
Le modèle n'est pas dans Docker car pour la RAM, Docker s'exécute dans une machine virtuelle limitée à 4 Go dans ma configuration, alors que le modèle en demande 3 à 6.
Avec l'application seule, la machine virtuelle de Docker n'utilise qu'environ 860 Mo de RAM.
De plus, importer le modèle implique de retélécharger plusieurs Go dans un volume Docker.
Enfin Ollama peut servir pour d'autres applications que celles du conteneur.

### Les inconvénients: 
Tout ne tient pas dans Docker, Ollama doit être installé sur la machine puis le modèle doit être téléchargé avec ollama pull avant de lancer docker compose up.
l'adresse host.docker.internal existe automatiquement avec Docker Desktop, mais pas avec Docker Engine sous Linux, il faudra donc ajouter l'option extra_hosts dans le compose.yaml.