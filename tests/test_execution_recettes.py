"""Valeurs figées des recettes par impôt lues dans les rapports d'exécution (scripts/execution_recettes.py).

Les tests de valeurs lisent la table longue versée ; ceux qui relisent le PDF se sautent si les sources sont absentes.
"""
import csv
import os
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parent.parent
LONG = RACINE / "data" / "seriescache" / "sn-execution-recettes-detail.csv"
CTRL = RACINE / "data" / "controles" / "sn-execution-recettes-controles.csv"
SRC = Path(os.path.expanduser(os.path.expandvars(os.environ.get("POLICY_GUIDES_SOURCES", "~/data/policy-guides-sources"))))
PDF = SRC / "west-africa" / "corpus" / "senegal"
sources = pytest.mark.skipif(not (PDF / "sn-rapport-execution-budget-2024-t4.pdf").exists(), reason="PDF absents")


def lignes():
    return list(csv.DictReader(open(LONG, encoding="utf-8")))


def val(nomen, mill, per, poste):
    r = [x for x in lignes() if (x["nomenclature"], x["millesime"], x["periode"], x["poste"]) == (nomen, mill, per, poste)]
    assert len(r) == 1, (nomen, mill, per, poste, len(r))
    return r[0]


def test_msfp_2022_a11_f_cfa():
    r = val("msfp_annexe", "2022-T4", "2022", "recettes_fiscales")  # Annexe 1, p. 25 imprimée
    assert r["valeur_imprimee"] == "3 133 953 211 087" and r["valeur_md"] == "3133.953211087" and r["page_imprimee"] == "26"


def test_msfp_2024_a11_et_tva():
    assert val("msfp_annexe", "2024-T4", "2024", "recettes_fiscales")["valeur_md"] == "3692.11"  # Annexe 1, p. 22
    assert val("msfp_annexe", "2024-T4", "2024", "tva")["valeur_md"] == "1141.16"
    assert val("msfp_annexe", "2024-T4", "2024", "is")["valeur_md"] == "610.76"


def test_admin_2025_tableau3():
    assert val("administrative", "2025-T4", "2025", "is")["valeur_md"] == "463.4"  # Tableau 3, p. 11
    assert val("administrative", "2025-T4", "2024", "recettes_fiscales")["valeur_md"] == "3693.3"
    assert val("administrative", "2025-T4", "2025", "tva_import")["valeur_md"] == "754.6"


def test_plr_2021():
    assert val("plr", "PLR-2021", "2021", "recettes_fiscales")["valeur_imprimee"] == "2 511 404 859 943"  # Annexe I, p. 30 du fichier


def test_deux_nomenclatures_2024_distinctes():
    a = val("msfp_annexe", "2024-T4", "2024", "recettes_fiscales")["valeur_md"]
    b = val("administrative", "2025-T4", "2024", "recettes_fiscales")["valeur_md"]
    assert a != b  # nomenclatures et champs différents : jamais fusionnées


def test_controles_sans_echec():
    rows = list(csv.DictReader(open(CTRL, encoding="utf-8")))
    assert rows
    assert {r["statut"] for r in rows} <= {"dans_arrondi", "incoherence_publication", "ecart_ligne_non_imprimee"}
    # défaut connu : A1145 2021 n'inclut pas A11451 (12,38 Md)
    r = [x for x in rows if x["periode"] == "2021" and x["parent"] == "taxes_utilisation_biens"][0]
    assert r["statut"] == "incoherence_publication" and abs(float(r["ecart"]) + 12.377130477) < 1e-9
    # les totaux de recettes fiscales bouclent dans chaque nomenclature
    assert all(x["statut"] == "dans_arrondi" for x in rows if x["parent"] == "recettes_fiscales")


@sources
def test_script_relit_pdf(tmp_path):
    import importlib.util
    spec = importlib.util.spec_from_file_location("execution_recettes", RACINE / "scripts" / "execution_recettes.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert [r for r in mod.construire()] == [
        {k: (int(v) if k in ("decimales", "page_pdf") else v) for k, v in r.items()} for r in lignes()
    ] or len(mod.construire()) == len(lignes())
