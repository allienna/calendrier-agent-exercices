# Calendrier de l’Agent : les exercices

Le code des exercices pratiques du Calendrier de l’Agent. Chaque box qui a un exercice te dit quoi lancer ici.

Le dossier `notes/` contient les notes d’une équipe tech **fictive** : personnes, incidents et décisions sont inventés.

## Mise en place (une seule fois, 10 minutes)

1. Installe [uv](https://docs.astral.sh/uv/) : il installe aussi Python 3.12 pour ce projet.
2. Récupère le dépôt et ses dépendances :
   ```bash
   git clone https://github.com/allienna/calendrier-agent-exercices.git
   cd calendrier-agent-exercices
   uv sync
   cp .env.example .env
   ```
3. Choisis comment accéder à un modèle, puis remplis `.env` :
   - **Chemin A, en local avec [Ollama](https://ollama.com)** : sans compte, hors ligne, rien ne sort de ta machine. Prends un modèle marqué « tools » sur ollama.com, à la taille de ta mémoire : environ 8B avec 16 Go de RAM, 3 à 4B avec 8 Go. Le téléchargement fait plusieurs Go : lance-le en avance.
     ```bash
     ollama pull qwen3:8b
     ```
   - **Chemin B, API Gemini en offre gratuite** : crée une clé dans Google AI Studio, puis renseigne l’adresse compatible OpenAI et un modèle de l’offre gratuite. N’y envoie pas de données sensibles.
4. Vérifie que tout répond :
   ```bash
   uv run python -m agent.verifier
   ```
   Tu dois lire « Appel d’outil : OK ».

## Si tu as manqué un jour

Chaque étape terminée porte un tag. Pour repartir d’un état propre :
```bash
git fetch --tags
git checkout <tag indiqué dans la box>
```

## Licence

Le code est sous licence [Apache 2.0](LICENSE). Les notes fictives du dossier `notes/` et ce README sont sous licence [CC BY 4.0](LICENSE-CC-BY-4.0.txt).
