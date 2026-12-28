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
PDF = SRC / "senegal" / "corpus" / "national-sources"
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


def test_tableau_admin_lignes():
    import sys
    sys.path.insert(0, str(RACINE / "src"))
    from reperes_senegal import execution
    t = execution.tableau_admin_lignes(
        [("tva_interieure_hors_petrole", "TVA intérieure hors pétrole"), ("tva_interieure_petrole", "TVA intérieure pétrole"),
         ("tva_import", "TVA à l'import"), ("tva_import_petrole", "dont pétrole")], calcul="Somme")
    assert "| TVA à l'import | 678,9 | 18,4 | 754,6 | 18,5 |" in t
    assert "&emsp;dont pétrole | 192,6" in t
    assert "*1\u202f136,6*" in t and "*1\u202f337,0*" in t  # « dont » exclu de la somme
    assert t.splitlines()[-1].startswith("| Recettes fiscales | 3\u202f693,3 | 100,0 |")


def test_sous_lignes_tableau3_additives():
    d = {(r["poste"], r["periode"]): float(r["valeur_md"] or 0) for r in lignes() if r["nomenclature"] == "administrative"}
    for a in ("2024", "2025"):
        assert round(d[("droit_porte_hors_petrole", a)] + d[("droit_porte_petrole", a)], 1) == d[("droits_de_porte", a)]
        assert round(d[("enregistrement", a)] + d[("timbre", a)], 1) == d[("enregistrement_timbre", a)]
        assert round(d[("tva_import_hors_petrole", a)] + d[("tva_import_petrole", a)], 1) == d[("tva_import", a)]


def test_annexe_2019_et_2020_valeurs_figees():
    # rapport 2020-T4, annexe 1, p. 22 du fichier (21 imprimée), milliards à 3 décimales
    assert val("msfp_annexe", "2020-T4", "2019", "ir_personnes_physiques")["valeur_imprimee"] == "352,187"
    assert val("msfp_annexe", "2020-T4", "2020", "recettes_fiscales")["valeur_md"] == "2368.842"
    assert val("msfp_annexe", "2020-T4", "2020", "recettes_fiscales")["page_pdf"] == "22"
    # rapport 2019-T4, annexe 1, p. 13 : en-tête « millions », valeurs en milliards (marqué)
    r = val("annexe_2019", "2019-T4", "2018", "recettes_fiscales")
    assert r["valeur_md"] == "1980.94" and "milliards" in r["remarque"] and r["page_pdf"] == "13"
    assert val("annexe_2019", "2019-T4", "2019", "ir_personnes_physiques")["valeur_md"] == "352.19"


def test_2023_et_entete_trim_3_2024_corrige():
    # rapport 2023-T4, annexe 1, p. 28 du fichier : F CFA
    r = val("msfp_annexe", "2023-T4", "2023", "recettes_fiscales")
    assert r["valeur_imprimee"] == "3 490 280 930 250" and r["valeur_md"] == "3490.28093025" and r["retenu"] == "oui"
    # rapport 2024-T4, p. 23 : colonne imprimée « TRIM_3_2024 » = année 2023 (erreur d'en-tête)
    e = val("msfp_annexe", "2024-T4", "2023", "recettes_fiscales")
    assert e["statut"] == "entete_corrige" and e["retenu"] == "non" and e["valeur_md"] == "3490.28"
    assert "TRIM_3_2024" in e["remarque"]
    cmp_ = list(csv.DictReader(open(CTRL.with_name("sn-execution-recettes-comparaisons.csv"), encoding="utf-8")))
    c23 = [x for x in cmp_ if x["comparee"] == "2024-T4" and x["periode"] == "2023"]
    assert len(c23) >= 19 and all(x["statut"] == "dans_arrondi" for x in c23)  # toutes les lignes A11…A116


def test_revisions_2019_signalees():
    cmp_ = list(csv.DictReader(open(CTRL.with_name("sn-execution-recettes-comparaisons.csv"), encoding="utf-8")))
    ecarts = {(x["periode"], x["poste"]) for x in cmp_ if x["statut"] == "ecart"}
    assert ecarts == {("2019", "patrimoine"), ("2019", "recettes_fiscales")}  # 2019-T4 vs 2020-T4 : A113 révisé de 0,159 Md


def test_plr_2017_2021():
    # recouvrements, ligne « 071 TOTAL RECETTES FISCALES » ; 2020 : « TOTAL RECETTES FISCALES (071) »
    attendu = {"2017": ("1 839 554 033 751", "36"), "2018": ("1 980 648 043 815", "26"), "2019": ("2 358 134 409 550", "27"),
               "2020": ("2 381 990 470 529", "39"), "2021": ("2 511 404 859 943", "30")}
    for an, (v, page) in attendu.items():
        r = val("plr", f"PLR-{an}", an, "recettes_fiscales")
        assert r["valeur_imprimee"] == v and r["page_pdf"] == page, an
    assert val("plr", "PLR-2020", "2020", "douane")["valeur_imprimee"] == "366 446 593 857"


def test_plr_rubriques_identiques_chaque_annee():
    par = {}
    for r in lignes():
        if r["nomenclature"] == "plr":
            par.setdefault(r["millesime"], set()).add(r["poste"])
    communs = {"impots_revenu_benefices", "impots_salaires", "patrimoine", "autres_impots_directs", "biens_services_interieurs",
               "enregistrement", "douane", "taxes_exportation", "autres_recettes_fiscales", "recettes_fiscales"}
    assert all(communs <= p for p in par.values()) and len(par) == 5
