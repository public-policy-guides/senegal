"""Situation d'exécution du Fonds national de retraite (data/seriescache/sn-execution-fnr-detail.csv),
saisie à la main depuis les rapports T4 2019-2025. Le contrôle sur PDF se saute si les sources sont absentes."""
import csv
import os
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parent.parent
FNR = RACINE / "data" / "seriescache" / "sn-execution-fnr-detail.csv"
SRC = Path(os.path.expanduser(os.path.expandvars(os.environ.get("POLICY_GUIDES_SOURCES", "~/data/policy-guides-sources"))))
PDF = SRC / "senegal" / "corpus" / "national-sources"


def lignes():
    return list(csv.DictReader(open(FNR, encoding="utf-8")))


def test_un_seul_retenu_par_annee_et_poste():
    c = Counter((r["periode"], r["poste"]) for r in lignes() if r["retenu"] == "oui")
    assert all(n == 1 for n in c.values()), [k for k, n in c.items() if n > 1]
    assert {a for a, p in c if p == "recettes"} == {str(a) for a in range(2018, 2026)}


def test_solde_egal_recettes_moins_depenses():
    d = defaultdict(dict)
    for r in lignes():
        d[(r["periode"], r["millesime"])][r["poste"]] = float(r["valeur"])
    for k, v in d.items():
        if "solde" in v:
            assert abs(v["recettes"] - v["depenses"] - v["solde"]) <= 0.0015, k


@pytest.mark.skipif(not (PDF / "sn-rapport-execution-budget-2024-t4.pdf").exists(), reason="PDF absents")
def test_valeurs_imprimees_sur_la_page():
    pages = {}
    for r in lignes():
        cle = (r["document"], r["page_pdf"])
        if cle not in pages:
            pages[cle] = subprocess.run(["pdftotext", "-f", r["page_pdf"], "-l", r["page_pdf"], "-layout",
                                         str(PDF / r["document"]), "-"], capture_output=True, text=True).stdout
        assert r["valeur_imprimee"] in pages[cle], (r["periode"], r["poste"], r["millesime"])
