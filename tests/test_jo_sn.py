"""Dossier par défaut d'un numéro du JO (Q278 a) : dépôt de sources du Sénégal, rangé par année."""

from pathlib import Path

from reperes_senegal.jo_sn import dossier_jo


def test_dossier_jo_par_annee(monkeypatch, tmp_path):
    monkeypatch.setenv("POLICY_GUIDES_SOURCES", str(tmp_path))
    base = tmp_path / "senegal" / "corpus" / "official-gazettes"
    assert dossier_jo("JO-7932-du-18-septembre-2026.pdf") == base / "2026"
    assert dossier_jo("sans-annee.pdf") == base


def test_dossier_jo_defaut(monkeypatch):
    monkeypatch.delenv("POLICY_GUIDES_SOURCES", raising=False)
    d = dossier_jo("JO-7797-du-04-janvier-2025.pdf")
    assert d == Path.home() / "data/policy-guides-sources/senegal/corpus/official-gazettes/2025"
