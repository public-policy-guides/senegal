"""Valeurs figées du budget local du Sénégal colonial (lues sur l'image Gallica) et absence d'échec de contrôle."""
import csv
from pathlib import Path

from socle import cache

RACINE = Path(__file__).resolve().parent.parent
D = RACINE / "data" / "seriescache"
SID = "sn-colonial-budget-local"


def val(ex, col, niveau, libelle):
    r = [x for x in cache.lire(SID, D) if x["periode"] == str(ex) and x["base"] == col
         and x["niveau"] == niveau and x["libelle"].startswith(libelle)]
    assert len(r) == 1, (ex, col, niveau, libelle, len(r))
    return float(r[0]["valeur"])


def test_1937_vue_84():
    # compte définitif 1937, ark bpt6k1192402q, vue 84 (p. 74), relu sur l'image
    assert val(1937, "droits_constates", "L", "Cote personnelle des habitants de statut indigène") == 24068137.44
    assert val(1937, "recouvrements", "L", "Impôt personnel sur le revenu") == 1704422.71
    assert val(1937, "prevision", "L", "Patentes") == 4300000


def test_1937_total_general_vue_89():
    assert val(1937, "recouvrements", "RG", "Total général") == 126253140.92
    assert val(1937, "prevision", "RG", "Total général") == 101535000


def test_controles_sans_echec():
    with (RACINE / "data" / "controles" / "colonial-budget-local-controles.csv").open(encoding="utf-8") as f:
        statuts = {r["statut"] for r in csv.DictReader(f)}
    assert "ECHEC" not in statuts


def test_1926_vues_12_13():
    # compte définitif 1926, ark bpt6k5446463t, relu sur l'image
    assert val(1926, "prevision", "L", "Patentes") == 44440000  # coquille imprimée (exception)
    assert val(1926, "recouvrements", "TA", "Patentes et licences") == 79310828.73
    assert val(1926, "recouvrements", "TA", "Taxes assimilées") == 3335377.09


def test_1913_total_recettes_ordinaires():
    # service local 1913, ark bpt6k5446961q, vues 6-9 : saisie de l'agent, bouclée par les contrôles (non relue ici)
    r = [x for x in cache.lire(SID, D) if x["periode"] == "1913" and x["niveau"] == "RT" and x["section"] == "I"]
    assert {x["base"]: float(x["valeur"]) for x in r if x["valeur"]} == {"prevision": 2312942.15,
                                                                        "recouvrements": 2148890.68}


def test_1949_vue_216():
    # compte définitif 1949, ark bpt6k1422831m, vue 216 (p. 28), relu sur l'image
    assert val(1949, "recouvrements", "RG", "Totaux généraux") == 3212603987.30
    assert val(1949, "prevision", "RG", "Totaux généraux") == 2664900000


def test_1954_vue_378():
    # compte définitif 1954, ark bpt6k14228321, vue 378 (p. 44-45), relu sur l'image
    assert val(1954, "recouvrements", "RG", "Total général") == 5987518229
    assert val(1954, "droits_constates", "R", "Récapitulation : Chapitre Ier") == 1124940902
    assert val(1954, "recouvrements", "R", "Récapitulation : Chapitre Ier") == 913262294


def test_tous_les_postes_rubriques():
    with (RACINE / "data" / "controles" / "colonial-budget-local-non-rubriques.csv").open(encoding="utf-8") as f:
        assert list(csv.DictReader(f)) == []


def test_rubriques_bouclent_sur_1937():
    # 1937 : aucune coquille dans les lignes → la somme des rubriques retrouve le total général imprimé
    r = [x for x in cache.lire("sn-colonial-budget-local-rubriques", D)
         if x["periode"] == "1937" and x["base"] == "recouvrements"]
    assert round(sum(float(x["valeur"]) for x in r), 2) == val(1937, "recouvrements", "RG", "Total général")


def test_parts_fiscales_somment_a_100():
    import pytest
    pytest.importorskip("pandas")
    from reperes_senegal import colonial
    p = colonial.parts()
    assert list(p.index) == ["1926", "1937", "1949", "1954"]
    assert (p.drop(columns="total_fiscal").sum(axis=1).round(6) == 100).all()
