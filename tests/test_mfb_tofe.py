"""TOFE révisé du MFB (scripts/mfb_tofe.py) : valeurs figées, cohérence, relecture de la page si le PDF est là."""
import csv
import importlib.util
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / "data" / "seriescache"
spec = importlib.util.spec_from_file_location("mfb_tofe", RACINE / "scripts" / "mfb_tofe.py")
mfb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mfb)

# Solde budgétaire global imprimé (même tableau, même page)
SOLDE = {"2019": -1870, "2020": -1359, "2021": -2067, "2022": -2788, "2023": -2749, "2024": -2669}


def serie(sid):
    return {r["periode"]: float(r["valeur"]) for r in csv.DictReader(open(CACHE / f"{sid}.csv", encoding="utf-8"))}


def test_valeurs_figees():
    assert serie("sn-mfb-tofe-depenses") == {"2019": 4659, "2020": 4179, "2021": 5133, "2022": 6257,
                                             "2023": 6609, "2024": 6674}


def test_recettes_moins_depenses_egal_solde():
    r, d = serie("sn-mfb-tofe-recettes"), serie("sn-mfb-tofe-depenses")
    ecarts = {a: r[a] - d[a] - SOLDE[a] for a in SOLDE}
    # arrondi à l'unité des trois lignes ; 2021 : −2 088 calculé contre −2 067 imprimé (écart du document)
    assert all(abs(e) <= 1.5 for a, e in ecarts.items() if a != "2021"), ecarts
    assert abs(ecarts["2021"] + 21) <= 1.5


@pytest.mark.skipif(not mfb.PDF.exists(), reason="PDF absent")
def test_page_relue():
    d = mfb.extraire(mfb.lire_page())
    assert d["Total dépenses et Prêts nets"] == serie("sn-mfb-tofe-depenses")
    assert d["Total recettes et dons"] == serie("sn-mfb-tofe-recettes")
    assert d["Recettes Fiscales"] == serie("sn-mfb-recettes-fiscales")


def test_recettes_fiscales_sous_recettes_totales():
    f, r = serie("sn-mfb-recettes-fiscales"), serie("sn-mfb-tofe-recettes")
    assert f["2023"] == 3462 and f["2024"] == 3692
    assert all(f[a] < r[a] for a in f)
