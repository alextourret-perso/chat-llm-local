import pytest
import config
import stockage


def test_verifier_les_accents(tmp_path, monkeypatch):
    # Préparer
    monkeypatch.setattr(stockage, "DOSSIER_CONVERSATIONS", tmp_path)
    messages = [
                {"role": "system", "content": "Vous êtes un assistant utile."},
                {"role":"user", "content":"Où est la bibliothèque ?"},
                {"role":"assistant", "content":"La bibliothèque est située au centre-ville"}
                ]
    
    # Agir
    stockage.sauvegarder("test_id", messages)
    conversation_charger = stockage.charger("test_id")
    # Vérifier
    assert conversation_charger == messages

def test_verifier_la_creation_texte_markdown(tmp_path, monkeypatch):
    # Préparer
    monkeypatch.setattr(stockage, "DOSSIER_CONVERSATIONS", tmp_path)
    messages = [
                {"role": "system", "content": "Vous êtes un assistant utile."},
                {"role":"user", "content":"Où est la bibliothèque ?"},
                {"role":"assistant", "content":"La bibliothèque est située au centre-ville"}
                ]
    markdown_attendu = "# Conversation test_id\n\n**Utilisateur :** Où est la bibliothèque ?\n\n**Assistant :** La bibliothèque est située au centre-ville\n\n"
    # Agir
    stockage.sauvegarder("test_id", messages)
    convertion_markdown = stockage.convertion_markdown(messages, "test_id")
    # Vérifier
    assert markdown_attendu == convertion_markdown