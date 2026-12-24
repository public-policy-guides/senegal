"""Valeurs figées du budget local du Sénégal colonial (lues sur l'image Gallica) et absence d'échec de contrôle."""
import csv
from pathlib import Path

from ppg_core import cache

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


def test_1925_vue_38():
    # compte définitif 1925, ark bpt6k5446449j, lu sur l'image
    assert val(1925, "recouvrements", "L", "Patentes") == 37469634.53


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
    # 1913 (non ventilé) et 1926 (atypique, remplacé par 1925) hors des années de référence (décisions D1, D2)
    assert list(p.index) == ["1925", "1937", "1949", "1950", "1951", "1952", "1953", "1954"]
    assert (p.drop(columns="total_fiscal").sum(axis=1).round(6) == 100).all()


def _patente_ca():
    p = RACINE / "sources" / "transcriptions" / "colonial" / "senegal_patente_ca_1925_1936.csv"
    with p.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def test_patente_ca_1925_1936_totaux_d_article():
    # somme des paragraphes = total d'article imprimé (TA), à l'arrondi du centime
    rs = _patente_ca()
    groupes = {}
    for r in rs:
        if not r["montant_francs"]:
            continue  # colonne non imprimée (« » »)
        k = (r["exercice"], r["chapitre"], r["article"], r["colonne"])
        g = groupes.setdefault(k, {"L": 0.0, "TA": None})
        if r["niveau"] == "L":
            g["L"] += float(r["montant_francs"])
        elif r["niveau"] == "TA":
            g["TA"] = float(r["montant_francs"])
    controles = [g for g in groupes.values() if g["TA"] is not None]
    assert len(controles) == 39
    assert all(abs(g["TA"] - g["L"]) < 0.015 for g in controles)


def test_patente_ca_valeurs_figees():
    rs = _patente_ca()

    def v(ex, art, niveau, col, par=""):
        r = [x for x in rs if x["exercice"] == str(ex) and x["article"] == art and x["niveau"] == niveau
             and x["colonne"] == col and (not par or x["paragraphe"] == par)]
        assert len(r) == 1, (ex, art, niveau, col, par, len(r))
        return float(r[0]["montant_francs"])

    assert v(1932, "3", "TA", "recouvrements") == 26685487.73  # bpt6k5445958x vue 70
    assert v(1933, "5", "L", "recouvrements") == 36773282.47  # bpt6k54473572 vue 78
    assert v(1936, "3", "TA", "recouvrements") == 4767849.88  # bpt6k5447386s vue 82


def test_1950_1953_totaux_generaux():
    # recouvrements, total général imprimé : 1950 bpt6k1422831m vue 337 (p. 20) ; 1952 bpt6k14228321 vue 157 (p. 38)
    assert val(1950, "recouvrements", "RG", "Totaux généraux") == 3623899700.40
    assert val(1952, "recouvrements", "RG", "Total général") == 5639608008
    # 1951 : total corrigé à la main sur l'imprimé (vue 40), = arrêté de règlement (vue 11)
    assert val(1951, "recouvrements", "RG", "Total général") == 5268633233
    assert val(1953, "recouvrements", "RG", "Total général") == 6386078339


def _rub(ex, rubrique, sous=None):
    return round(sum(float(x["valeur"]) for x in cache.lire("sn-colonial-budget-local-rubriques", D)
                     if x["periode"] == str(ex) and x["base"] == "recouvrements" and x["rubrique"] == rubrique
                     and (sous is None or x["sous_rubrique"] == sous)), 2)


def test_ristournes_budget_general_a_part():
    # décision D3 : transfert du budget général, rubrique propre, non fiscale
    assert _rub(1953, "ristournes_budget_general") == 1479250000 + 49233851 + 80005336 + 206408917
    assert _rub(1949, "ristournes_budget_general") == 920000000 + 40014113
    r = {x["fiscale"] for x in cache.lire("sn-colonial-budget-local-rubriques", D)
         if x["rubrique"] == "ristournes_budget_general"}
    assert r == {"0"}


def test_betail_sous_rubrique_des_taxes_assimilees():
    # décision D3 : la taxe sur le bétail reste en taxes assimilées ; la sous-rubrique sert à la comparaison Cogneau
    assert _rub(1954, "taxes_assimilees", "betail") == _rub(1954, "taxes_assimilees")
    assert 0 < _rub(1925, "taxes_assimilees", "betail") < _rub(1925, "taxes_assimilees")


def test_patente_ca_exercice_propre():
    # décision D3 : antérieurs imprimés retranchés (1927-1933, 1936) ; valeurs = « Totaux » des narrations
    rs = {(x["periode"], x["article"]): x for x in cache.lire("sn-colonial-patente-ca", D)}
    assert float(rs[("1927", "3")]["valeur"]) == 63607341.03  # vue 21
    assert float(rs[("1929", "3")]["valeur"]) == 62189444.31  # vue 14
    assert float(rs[("1936", "3")]["valeur"]) == 4358056.77  # vue 17
    assert float(rs[("1934", "3")]["valeur"]) == 4313883.36  # tableau = exercice propre
    assert rs[("1925", "3")]["perimetre"] == "non_etabli"


def test_annexe_series_coloniales():
    """Annexe D4 : tableaux tirés des caches (valeurs figées), 1926 écarté du recoupement Cogneau."""
    from reperes_senegal import colonial
    t = colonial.tableau_parts()
    assert list(t.columns[1:]) == ["1925", "1937", "1949", "1950", "1951", "1952", "1953", "1954"]
    assert t.iloc[-1]["1937"] == 94.4
    pc = colonial.tableau_patente_ca()
    assert pc.Exercice.tolist()[0] == "1925" and "1926" not in pc.Exercice.tolist()
    assert pc.iloc[-1, 2] == "25.8 *"
    md = colonial.tableau_cogneau()
    assert "1926" not in md and "| 1928 † / 1928 |  | 51,7 |" in md


def test_tofe_1962_1997():
    """Série TOFE 1962-1997 (BCEAO) : valeurs figées et catégorie résiduelle calculée."""
    from reperes_senegal import tofe_long
    d = tofe_long.donnees()
    assert d.index[0] == "1962" and d.index[-1] == "1997" and len(d) == 36
    assert d.loc["1962", "commerce_exterieur"] == 28.7 and d.loc["1992", "recettes_fiscales"] == 264.1
    assert round(d.loc["1962", "part_commerce_exterieur"], 1) == 66.3
    assert (d.autres > 0).all()
