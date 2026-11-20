"""Un faux modèle compatible OpenAI pour tester sans réseau : réponses scriptées, requêtes enregistrées."""

import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest
from openai import OpenAI


def reponse_texte(texte: str) -> dict:
    return {"role": "assistant", "content": texte}


def reponse_outils(*appels: tuple[str, dict | str]) -> dict:
    """Un message qui demande un ou plusieurs appels d’outils. Les arguments peuvent être du JSON invalide (str)."""
    return {
        "role": "assistant",
        "content": None,
        "tool_calls": [
            {
                "id": f"appel-{i}",
                "type": "function",
                "function": {"name": nom, "arguments": args if isinstance(args, str) else json.dumps(args)},
            }
            for i, (nom, args) in enumerate(appels)
        ],
    }


class FauxModele:
    def __init__(self) -> None:
        self.script: list[dict] = []
        self.requetes: list[dict] = []
        faux = self

        class Gestionnaire(BaseHTTPRequestHandler):
            def log_message(self, *args) -> None:
                pass

            def do_POST(self) -> None:
                corps = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                faux.requetes.append(corps)
                message = faux.script.pop(0) if faux.script else reponse_texte("(fin du script)")
                reponse = {
                    "id": "faux",
                    "object": "chat.completion",
                    "created": 0,
                    "model": corps.get("model", "faux"),
                    "choices": [
                        {
                            "index": 0,
                            "finish_reason": "tool_calls" if message.get("tool_calls") else "stop",
                            "message": message,
                        }
                    ],
                    "usage": {"prompt_tokens": 100, "completion_tokens": 20, "total_tokens": 120},
                }
                octets = json.dumps(reponse).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(octets)))
                self.end_headers()
                self.wfile.write(octets)

        self.serveur = HTTPServer(("127.0.0.1", 0), Gestionnaire)
        threading.Thread(target=self.serveur.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.serveur.server_port}/v1"
        self.client = OpenAI(base_url=self.url, api_key="faux")

    def fermer(self) -> None:
        self.serveur.shutdown()


@pytest.fixture
def faux_modele():
    faux = FauxModele()
    yield faux
    faux.fermer()
