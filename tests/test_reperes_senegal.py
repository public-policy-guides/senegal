"""Tests du dépôt Sénégal — valident que le spécifique pays tient sur le cœur, sans réseau."""

from pathlib import Path

import csv

import ppg_core.frise as frise
from ppg_core.registre import charger, filtrer
from ppg_core.serie import charger_catalogue

from reperes_senegal import pays
from reperes_senegal.eden_sn import extraire_serie  # import vérifie le câblage avec le cœur

RACINE = Path(__file__).resolve().parent.parent


def test_registre_senegal_valide():
    data = charger(RACINE / "sources" / "registre.yml")
    assert "senegal" in data
    verifiees = filtrer(data, statut="verifie")
    noms = {e["nom"] for e in verifiees}
    assert "BCEAO EDEN" in noms and "ANSD" in noms


def test_catalogue_valide():
    series = charger_catalogue(RACINE / "catalog.yml")
    ids = {s.id for s in series}
    assert {"sn.pib_nominal", "sn.tofe_recettes", "sn.ipc"} <= ids
    # toute série dont une source est EDEN a un tableau EDEN associé, sauf les séries longues
    # (famille pib_nominal_long), lues dans le miroir DBnomics et non dans EDEN en direct
    for s in series:
        if s.famille != "pib_nominal_long" and any("EDEN" in src.nom for src in s.sources):
            assert s.id in pays.TABLEAUX_EDEN, s.id


def test_pays_constantes():
    assert pays.ISO == "SN" and pays.CODE_EDEN == "K"


def test_cablage_eden():
    # la fonction existe et référence un idTab connu (pas d'appel réseau ici)
    assert callable(extraire_serie)
    assert pays.TABLEAUX_EDEN["sn.tofe_recettes"] == "2"


def test_ipc_escalier_constants():
    """L'IPC en cache (IHPC base 2014, BCEAO/DBnomics) déflate bien une figure en escalier."""
    rows = list(csv.DictReader((RACINE / "data" / "seriescache" / "sn-ipc.csv").open()))
    assert len(rows) >= 50  # 1971-2024
    indice = {int(r["periode"]): float(r["valeur"]) for r in rows}
    assert indice[2014] == 100.0  # année de base de l'IHPC harmonisé UEMOA
    serie = {"x": [("2010-01-01", 100.0), ("2020-01-01", 150.0)]}
    lignes, base = frise.constants_escalier(serie, ["x"], indice=indice)
    assert base == max(indice)
    assert len(lignes) > 0
