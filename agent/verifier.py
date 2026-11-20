"""Vérifie que le modèle répond et sait appeler un outil : uv run python -m agent.verifier"""

import sys
import time

from openai import OpenAIError

from agent.config import client_et_modele

OUTIL_TEST = {
    "type": "function",
    "function": {
        "name": "donner_la_date",
        "description": "Donne la date du jour.",
        "parameters": {"type": "object", "properties": {}},
    },
}


def main() -> int:
    client, modele = client_et_modele()
    print(f"Modèle : {modele} ({client.base_url})")

    try:
        debut = time.perf_counter()
        reponse = client.chat.completions.create(
            model=modele,
            messages=[{"role": "user", "content": "Réponds seulement : prêt."}],
        )
        print(f"1. Réponse simple en {time.perf_counter() - debut:.1f} s : {reponse.choices[0].message.content!r}")

        reponse = client.chat.completions.create(
            model=modele,
            messages=[{"role": "user", "content": "Quelle est la date du jour ? Utilise ton outil."}],
            tools=[OUTIL_TEST],
        )
    except OpenAIError as erreur:
        print(f"Échec de l’appel au modèle : {erreur}")
        print("Vérifie LLM_BASE_URL, LLM_MODEL et LLM_API_KEY dans .env (et qu’Ollama tourne, pour le chemin A).")
        return 1

    appels = reponse.choices[0].message.tool_calls or []
    if any(a.function.name == "donner_la_date" for a in appels):
        print("2. Appel d’outil : OK. Tout est prêt.")
        return 0
    print("2. Le modèle n’a pas appelé l’outil. Choisis un modèle qui gère les outils (« tools »).")
    return 1


if __name__ == "__main__":
    sys.exit(main())
