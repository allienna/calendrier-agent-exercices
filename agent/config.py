"""Configuration du modèle : lue dans .env ou dans l’environnement, jamais écrite dans le code."""

import os
from pathlib import Path

from openai import OpenAI

RACINE = Path(__file__).resolve().parent.parent
DOSSIER_NOTES = RACINE / "notes"


def lire_env(fichier: Path = RACINE / ".env") -> None:
    """Charge les variables de .env sans écraser celles déjà définies dans le terminal."""
    if not fichier.exists():
        return
    for ligne in fichier.read_text(encoding="utf-8").splitlines():
        ligne = ligne.strip()
        if not ligne or ligne.startswith("#") or "=" not in ligne:
            continue
        cle, valeur = ligne.split("=", 1)
        valeur = valeur.split(" #", 1)[0].strip().strip('"').strip("'")
        os.environ.setdefault(cle.strip(), valeur)


def client_et_modele() -> tuple[OpenAI, str]:
    """Client compatible OpenAI (Ollama, Gemini…) et nom du modèle à utiliser."""
    lire_env()
    manquantes = [v for v in ("LLM_BASE_URL", "LLM_MODEL") if not os.environ.get(v)]
    if manquantes:
        raise SystemExit(
            f"Variable(s) manquante(s) : {', '.join(manquantes)}. "
            "Copie .env.example en .env et choisis un chemin (A ou B)."
        )
    client = OpenAI(base_url=os.environ["LLM_BASE_URL"], api_key=os.environ.get("LLM_API_KEY") or "local")
    return client, os.environ["LLM_MODEL"]
