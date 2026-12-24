"""Valeurs figées des comptes ANSD versés au cache (lues par socle.cache) et absence d'échec de contrôle."""
import csv
from pathlib import Path

from ppg_core import cache

RACINE = Path(__file__).resolve().parent.parent
D = RACINE / "data" / "seriescache"


def val(sid, code, an, ct=None, compte=None):
    r = [x for x in cache.lire(sid, D) if x["code"] == code and x["periode"] == str(an)
         and (ct is None or x["cote"] == ct) and (compte is None or compte in x["compte"])]
    assert len(r) == 1, (sid, code, an, len(r))
    return float(r[0]["valeur"])


def test_s13_2022_feuille_0S1003():
    # Synthese-compte-secteur_2022_24_12_2024_0.xlsx, feuille 0S1003 (note ANSD secteurs 2021-2022 : mêmes valeurs)
    assert val("sn-ansd-s13-base2014", "D.5", 2022, "Ressources") == 1080828
    assert val("sn-ansd-s13-base2014", "D.61", 2022) == 310738
    assert val("sn-ansd-s13-base2014", "D.62", 2022) == 279999
    assert val("sn-ansd-s13-base2014", "B.6", 2022, "Emplois", "distribution secondaire") == 3093643
    assert val("sn-ansd-s13-base2014", "B.9", 2022) == -637565


def test_s2_b9_2022():
    # besoin de financement de la nation 2022 = 3 335,8 Md (note ANSD) = B.9 de S2
    assert val("sn-ansd-s2-base2014", "B.9", 2022) == 3335854


def test_bases_non_raccordees():
    assert {r["base"] for r in cache.lire("sn-ansd-s13-base2014", D)} == {"2014"}
    assert {r["base"] for r in cache.lire("sn-ansd-agregats-base2021", D)} == {"2021"}
    assert {r["periode"] for r in cache.lire("sn-ansd-agregats-base2021", D)} == {str(a) for a in range(2014, 2026)}


def test_pib_base2021_2022():
    r = [x for x in cache.lire("sn-ansd-agregats-base2021", D) if x["code"] == "B.1" and x["periode"] == "2022"]
    assert float(r[0]["valeur"]) == 19196998


def test_controles_sans_echec_hors_exceptions():
    ctl = list(csv.DictReader((RACINE / "data/controles/ansd-comptes-secteurs-controles.csv").open(encoding="utf-8")))
    exc = list(csv.DictReader((RACINE / "data/controles/ansd-comptes-secteurs-exceptions.csv").open(encoding="utf-8")))
    cles = {(e["serie"], e["controle"], e["annee"]) for e in exc}
    ech = [c for c in ctl if c["statut"] == "ECART" and (c["serie"], c["controle"], c["annee"]) not in cles]
    assert len(ctl) > 1000 and not ech
