from pyexpat.errors import messages

import pytest
import llm
import config

#le message system est toujours le premier 
def test_garde_le_message_systeme():
    # Préparer
    messages = ([{"role": "system", "content": "Vous êtes un assistant utile."}] 
    + [{"role": "user", "content": f"message {i}"} for i in range(20)])
    
    # Agir
    resultat = llm.messages_a_envoyer(messages)
    # Vérifier
    assert resultat[0]["role"] == "system"

#une conversation courte est envoyée en entier
def test_envoie_une_conversation_courte_en_entier():
    # Préparer
    messages = [
                {"role": "system", "content": "Vous êtes un assistant utile."},
                {"role":"user", "content":"Où est la bibliothèque ?"},
                {"role":"assistant", "content":"La bibliothèque est située au centre-ville"}
                ]
    longueur_message = len(messages)
    # Agir
    resultat = llm.messages_a_envoyer(messages)
    # Vérifier
    assert longueur_message == len(resultat)
    assert resultat == messages
#une conversation longue est réduite à system + les N derniers messages, et ce sont bien les derniers ;
def test_envoie_une_conversation_longue():
    # Préparer
    messages = ([
                {"role": "system", "content": "Vous êtes un assistant utile."}]
    + [{"role": "user", "content": f"message {i}"} for i in range(30)])
    # Agir
    resultat = llm.messages_a_envoyer(messages)
    # Vérifier
    assert resultat[0]["role"] == "system"
    assert len(resultat) == config.MAX_MESSAGES_ENVOYES + 1
    assert resultat[1:] == messages[-config.MAX_MESSAGES_ENVOYES:]

#bonus : la liste d'origine n'est pas modifiée.
