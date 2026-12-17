import os
from pathlib import Path

DOSSIER_CONVERSATIONS = Path(os.environ.get("CHAT_DOSSIER_CONVERSATIONS", Path(__file__).parent / "conversations"))
MAX_MESSAGES_ENVOYES = int (os.environ.get("CHAT_MAX_MESSAGES_ENVOYES", 10))
PROMPT_SYSTEME = os.environ.get("CHAT_PROMPT_SYSTEME", "Réponds de manière concise et en français aux questions posées. Si tu ne sais pas, dit simplement « je ne sais pas » plutôt que d'inventer.")
MODELE = os.environ.get("CHAT_MODELE", "gemma3:4b")
