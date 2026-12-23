# /// script
# requires-python = ">=3.11"
# ///
"""Contrôle les saisies des comptes définitifs du budget local du Sénégal colonial et les verse au cache.

Entrée : `sources/transcriptions/colonial/senegal_budget_local_<exercice>.csv` (saisie paginée, valeurs lues
sur l'image Gallica ; colonnes exercice, section, chapitre, article, paragraphe, niveau, libelle, colonne,
montant_francs, ark, vue, page_imprimee, note). Niveaux : L ligne, G groupe sous accolade, TA total d'article,
TC total de chapitre, R récapitulation par chapitre, RT total de section, RG total général.

Contrôles, par exercice et par colonne (prevision, droits_constates, recouvrements), au centime :
  1. article  : somme des L + G = TA ;
  2. chapitre : somme des TA (ou des L + G d'un article sans total) = TC ;
  3. récap    : TC = R du même chapitre ;
  4. section  : somme des R de la section = RT (si imprimé) ;
  5. général  : somme des R = RG.
Un écart n'est admis que s'il figure dans `data/controles/colonial-budget-local-exceptions.csv` (écart de
l'imprimé, vérifié sur l'image). Résultats : `data/controles/colonial-budget-local-controles.csv`.

Sortie : `data/seriescache/sn-colonial-budget-local.csv` (format long ; periode = exercice, valeur en francs
courants de l'époque, base = colonne comptable ; aucune conversion).
    uv run scripts/colonial_budget_local.py
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SAISIES = RACINE / "sources" / "transcriptions" / "colonial"
CACHE = RACINE / "data" / "seriescache"
CTRL = RACINE / "data" / "controles"
EXCEPTIONS = CTRL / "colonial-budget-local-exceptions.csv"
SERIE = "sn-colonial-budget-local"
EN_TETE = ["periode", "valeur", "base", "source", "section", "chapitre", "article", "paragraphe", "niveau",
           "libelle", "ark", "vue", "page_imprimee", "note"]
SOURCE = "Colonie du Sénégal, compte définitif des recettes du budget local, exercice {e} (Gallica, ark {a})"


def lire(p):
    with p.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    # Une virgule non protégée dans `note` décale les champs sans erreur : la refuser.
    mauvaises = [i + 2 for i, r in enumerate(rows) if None in r or None in r.values()]
    if mauvaises:
        sys.exit(f"{p.name} : nombre de champs incorrect aux lignes {mauvaises[:10]} (guillemets autour de `note` ?)")
    return rows


def montant(r):
    v = (r["montant_francs"] or "").strip()
    return round(float(v), 2) if v else None


def somme(rs):
    vs = [montant(r) for r in rs]
    vs = [v for v in vs if v is not None]
    return round(sum(vs), 2) if vs else None


def controler(rows):
    """Liste de dicts (exercice, controle, cle, colonne, imprime, calcule, ecart)."""
    out = []

    def comparer(ex, ctl, cle, col, imprime, calcule):
        if imprime is None and calcule is None:
            return
        ecart = round((imprime or 0) - (calcule or 0), 2)
        out.append(dict(exercice=ex, controle=ctl, cle=cle, colonne=col, imprime=imprime, calcule=calcule,
                        ecart=ecart))

    par = defaultdict(list)
    for r in rows:
        par[(r["exercice"], r["colonne"])].append(r)
    for (ex, col), rs in sorted(par.items()):
        chap = defaultdict(list)
        for r in rs:
            if r["niveau"] in ("L", "G", "TA", "TC"):
                chap[(r["section"], r["chapitre"])].append(r)
        recap = {(r["section"], r["chapitre"]): montant(r) for r in rs if r["niveau"] == "R"}
        chap_calc = {}
        for (sec, ch), crs in chap.items():
            arts = defaultdict(list)
            for r in crs:
                if r["niveau"] != "TC":
                    arts[r["article"]].append(r)
            sous_totaux = []
            for a, ars in arts.items():
                lignes = [r for r in ars if r["niveau"] in ("L", "G")]
                ta = [r for r in ars if r["niveau"] == "TA"]
                imprime = montant(ta[0]) if ta else None
                if imprime is not None and somme(lignes) is not None:
                    comparer(ex, "article", f"{sec}-{ch}-{a}", col, imprime, somme(lignes))
                # total d'article non imprimé (colonne vide) → lignes ; détail non imprimé → total seul
                sous_totaux.append(imprime if imprime is not None else somme(lignes))
            chap_calc[(sec, ch)] = round(sum(v for v in sous_totaux if v is not None), 2)
            tc = [r for r in crs if r["niveau"] == "TC"]
            calc = round(sum(v for v in sous_totaux if v is not None), 2)
            if tc and arts:  # chapitre imprimé en une seule ligne (TC sans article) : rien à sommer
                comparer(ex, "chapitre", f"{sec}-{ch}", col, montant(tc[0]), calc)
            if tc:
                if (sec, ch) in recap:
                    comparer(ex, "recap", f"{sec}-{ch}", col, recap[(sec, ch)], montant(tc[0]))
            elif (sec, ch) in recap:
                comparer(ex, "recap", f"{sec}-{ch}", col, recap[(sec, ch)], calc)
        for r in rs:
            if r["niveau"] == "RT":
                sec = r["section"]
                # somme des récapitulations ; à défaut (volume sans récap, ex. 1913), des chapitres calculés
                parts = [v for (s, _), v in recap.items() if s == sec] or \
                        [v for (s, _), v in chap_calc.items() if s == sec]
                if parts:
                    comparer(ex, "section", sec, col, montant(r), round(sum(v or 0 for v in parts), 2))
            if r["niveau"] == "RG" and "-" in ex:
                # total d'un tableau rétrospectif (« 1924-1926 ») = somme des totaux annuels du même tableau
                a, b = (int(x) for x in ex.split("-"))
                ann = [montant(x) for x in rows if x["niveau"] == "RG" and x["colonne"] == col
                       and x["section"] == r["section"] and x["exercice"] in {str(y) for y in range(a, b + 1)}]
                comparer(ex, "retrospectif", ex, col, montant(r), round(sum(v or 0 for v in ann), 2))
            elif r["niveau"] == "RG" and recap:
                comparer(ex, "general", "TOT", col, montant(r), round(sum(v or 0 for v in recap.values()), 2))
    return out


RUBRIQUES = SAISIES / "rubriques-budget-local.csv"
SERIE_RUB = "sn-colonial-budget-local-rubriques"
FISCALES = {"impot_personnel", "cote_mobiliere", "impot_revenu", "foncier", "patentes_licences",
            "patente_taxe_additionnelle", "taxes_assimilees", "impots_directs_non_ventiles", "enregistrement_timbre", "chiffre_affaires",
            "impots_indirects_domaine_non_ventiles"}


def rubriquer(rows, table):
    """Montants par (exercice, colonne, rubrique) et postes non rubriqués.

    Le poste le plus fin disponible est retenu : lignes (L, G) d'un article s'il en a de remplies, sinon son total
    (TA), sinon le total de chapitre (TC) ou la récapitulation (R) d'un chapitre saisi sans détail. Clé de la table :
    exercice, section, chapitre, article, paragraphe ; une case vide de la table vaut pour tout le niveau. La table
    donne une rubrique et, au besoin, une sous-rubrique (ex. « betail » dans les taxes assimilées, pour la
    comparaison avec Cogneau) : la clé de sortie est (exercice, colonne, rubrique, sous-rubrique).
    """
    def rub(ex, sec, ch, art="", par=""):
        for k in ((ex, sec, ch, art, par), (ex, sec, ch, art, ""), (ex, sec, ch, "", "")):
            if k in table:
                return table[k]
        return None

    out, manquants = defaultdict(float), set()

    def ajouter(ex, col, r, v, cle):
        if v is None:
            return
        if r is None:
            manquants.add(cle)
            return
        k = (ex, col) + tuple(r)
        out[k] = round(out[k] + v, 2)

    par = defaultdict(list)
    for r in rows:
        if "-" not in r["exercice"] and r["section"] != "RECETTES":
            par[(r["exercice"], r["colonne"])].append(r)
    for (ex, col), rs in sorted(par.items()):
        chap = defaultdict(list)
        for r in rs:
            if r["niveau"] in ("L", "G", "TA", "TC", "R"):
                chap[(r["section"], r["chapitre"])].append(r)
        for (sec, ch), crs in chap.items():
            arts = defaultdict(list)
            for r in crs:
                if r["niveau"] in ("L", "G", "TA"):
                    arts[r["article"]].append(r)
            if arts:
                for a, ars in arts.items():
                    lignes = [r for r in ars if r["niveau"] in ("L", "G") and montant(r) is not None]
                    if lignes:
                        for r in lignes:
                            ajouter(ex, col, rub(ex, sec, ch, a, r["paragraphe"]), montant(r),
                                    (ex, sec, ch, a, r["paragraphe"], r["libelle"][:60]))
                    else:
                        ta = [r for r in ars if r["niveau"] == "TA"]
                        if ta:
                            ajouter(ex, col, rub(ex, sec, ch, a), montant(ta[0]), (ex, sec, ch, a, "", ta[0]["libelle"][:60]))
            else:
                t = [r for r in crs if r["niveau"] == "TC"] or [r for r in crs if r["niveau"] == "R"]
                if t:
                    ajouter(ex, col, rub(ex, sec, ch), montant(t[0]), (ex, sec, ch, "", "", t[0]["libelle"][:60]))
    return out, manquants


def main():
    fichiers = sorted(SAISIES.glob("senegal_budget_local_*.csv"))
    if not fichiers:
        sys.exit(f"aucune saisie dans {SAISIES}")
    rows = [r for p in fichiers for r in lire(p)]
    admis = {(e["exercice"], e["controle"], e["cle"], e["colonne"]): float(e["ecart"])
             for e in (lire(EXCEPTIONS) if EXCEPTIONS.exists() else [])}
    res = controler(rows)
    echecs = 0
    for c in res:
        k = (c["exercice"], c["controle"], c["cle"], c["colonne"])
        if c["ecart"] == 0:
            c["statut"] = "exact"
        elif k in admis and abs(admis[k] - c["ecart"]) < 0.005:
            c["statut"] = "exception"
        else:
            c["statut"] = "ECHEC"
            echecs += 1
    for k in admis:
        if not any((c["exercice"], c["controle"], c["cle"], c["colonne"]) == k for c in res):
            print(f"exception sans contrôle correspondant : {k}")
            echecs += 1
    CTRL.mkdir(parents=True, exist_ok=True)
    with (CTRL / "colonial-budget-local-controles.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(res[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(res)
    CACHE.mkdir(parents=True, exist_ok=True)
    with (CACHE / f"{SERIE}.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=EN_TETE, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(dict(periode=r["exercice"], valeur=r["montant_francs"], base=r["colonne"],
                            source=SOURCE.format(e=r["exercice"], a=r["ark"]),
                            **{k: r[k] for k in EN_TETE[4:]}))
    table = {(t["exercice"], t["section"], t["chapitre"], t["article"], t["paragraphe"]):
             (t["rubrique"], t.get("sous_rubrique", "")) for t in lire(RUBRIQUES)}
    agr, manquants = rubriquer(rows, table)
    with (CACHE / f"{SERIE_RUB}.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["periode", "valeur", "base", "rubrique", "sous_rubrique", "fiscale", "source"])
        for (ex, col, r, sr), v in sorted(agr.items()):
            w.writerow([ex, f"{v:.2f}", col, r, sr, int(r in FISCALES),
                        f"somme des postes de {SERIE} rubriqués par {RUBRIQUES.name} (calcul)"])
    with (CTRL / "colonial-budget-local-non-rubriques.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["exercice", "section", "chapitre", "article", "paragraphe", "libelle"])
        w.writerows(sorted(manquants))
    if manquants:
        print(f"{len(manquants)} poste(s) sans rubrique (data/controles/colonial-budget-local-non-rubriques.csv)")
    n = defaultdict(int)
    for c in res:
        n[c["statut"]] += 1
    print(f"{len(fichiers)} exercice(s), {len(rows)} lignes ; contrôles : " +
          ", ".join(f"{k} {v}" for k, v in sorted(n.items())))
    for c in res:
        if c["statut"] == "ECHEC":
            print(f"  ECHEC {c['exercice']} {c['controle']} {c['cle']} {c['colonne']} : imprimé {c['imprime']}, "
                  f"calculé {c['calcule']}, écart {c['ecart']}")
    sys.exit(1 if echecs else 0)


if __name__ == "__main__":
    main()
