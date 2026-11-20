from agent import verifier
from tests.conftest import reponse_outils, reponse_texte


def test_verifier_ok_si_le_modele_appelle_l_outil(faux_modele, monkeypatch, capsys):
    monkeypatch.setenv("LLM_BASE_URL", faux_modele.url)
    monkeypatch.setenv("LLM_MODEL", "faux")
    faux_modele.script = [reponse_texte("prêt"), reponse_outils(("donner_la_date", {}))]
    assert verifier.main() == 0
    assert "Appel d’outil : OK" in capsys.readouterr().out


def test_verifier_echoue_si_le_modele_ignore_l_outil(faux_modele, monkeypatch):
    monkeypatch.setenv("LLM_BASE_URL", faux_modele.url)
    monkeypatch.setenv("LLM_MODEL", "faux")
    faux_modele.script = [reponse_texte("prêt"), reponse_texte("Nous sommes lundi.")]
    assert verifier.main() == 1
