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