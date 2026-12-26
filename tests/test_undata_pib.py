"""Instantanés UNdata du PIB nominal : contrôles figés (scripts/undata_pib.py)."""

import csv
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent


def _lire(nom):
    with open(RACINE / "data" / "seriescache" / f"{nom}.csv", encoding="utf-8") as f:
        return {int(r["periode"]): float(r["valeur"]) for r in csv.DictReader(f)}


def test_controles_sans_ecart():
    with open(RACINE / "data" / "controles" / "sn-pib-undata-controles.csv", encoding="utf-8") as f:
        lignes = list(csv.DictReader(f))
    assert len(lignes) > 100
    assert all(r["statut"] == "ok" for r in lignes)


def test_valeurs_lues_sur_les_pages():
    # undata-sna-g101-c686 : B.1*g, série 30 en 1985 = 1 158 200 000 000 F ; série 100 en 2014 = 7 554,7 Md
    assert _lire("sn-pib-nominal-undata-scn68-s30")[1985] == 1158.2
    assert _lire("sn-pib-nominal-undata-scn93")[2014] == 7554.7
    assert min(_lire("sn-pib-nominal-undata-scn68-s20")) == 1970
