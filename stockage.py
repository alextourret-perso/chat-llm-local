import config
import json

DOSSIER_CONVERSATIONS = config.DOSSIER_CONVERSATIONS

def sauvegarder(id_conversation, messages):
    DOSSIER_CONVERSATIONS.mkdir(parents=True, exist_ok=True)
    with open(DOSSIER_CONVERSATIONS / f"{id_conversation}.json", "w", encoding="utf-8") as f:
        json.dump(messages, f, indent= 2 , ensure_ascii= False)


def lister():
    conversations = []
    for file in DOSSIER_CONVERSATIONS.glob("*.json"):
        conversations.append(file.stem)
    conversations.sort(reverse=True)
    return conversations

def charger(id_conversation):
    with open(DOSSIER_CONVERSATIONS / f"{id_conversation}.json", "r", encoding="utf-8") as f:
        conversation = json.load(f)
    return conversation

def convertion_markdown(messages, titre):
    markdown = ""
    markdown = f"# Conversation {titre}\n\n"
    for message in messages: 
        role = message["role"]
        content = message["content"]
        if role == "user":
            markdown += f"**Utilisateur :** {content}\n\n"
        elif role == "assistant":
            markdown += f"**Assistant :** {content}\n\n"
    return markdown