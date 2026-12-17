import config
import ollama

def flux_texte(historique_message, temperature, select_model):
    for morceau in ollama.chat(model=select_model,
                        messages=historique_message                                   
                        , options ={"temperature": temperature}
                        , stream=True):
        yield morceau["message"]["content"]

def messages_a_envoyer(messages):
    return [messages[0]] + messages[1:][-config.MAX_MESSAGES_ENVOYES:]

def lister_modeles():
    response = ollama.list()
    return [model.name for model in response.models]