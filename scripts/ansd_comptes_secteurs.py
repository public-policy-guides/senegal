# /// script
# requires-python = ">=3.11"
# ///
"""Verse au cache les comptes ANSD (CSV tidy déjà extraits au dépôt west-africa), contrôle les identités.

Séries écrites dans `data/seriescache/` (jamais raccordées entre bases) :
- `sn-ansd-s{1,11,12,13,14,15,2}-base2014` : comptes non financiers par secteur institutionnel,
  base 2014 SCN 2008, 2014-2022, millésime du 24/12/2024 (classeur Synthese-compte-secteur_2022_24_12_2024_0.xlsx),
  millions FCFA, prix courants. Les millésimes 2022-05 et 2023-09 ne diffèrent pas sur les valeurs monétaires
  (note west-africa docs/notes/ansd-comptes-nationaux.md) : non versés.
- `sn-ansd-agregats-base2021` : ressources-emplois à prix courants, base 2021, 2014-2025 (classeur CN2025 provisoire
  MAJ 1, 22/09/2026), millions FCFA.
Colonnes : periode, valeur, base, source (modèle socle.cache) + code, operation, compte, cote, statut, unite,
feuille, ligne, code_imprime (si le code a été normalisé : « D41 » → « D.41 »).

Contrôles écrits dans `data/controles/ansd-comptes-secteurs-controles.csv` ; exceptions expliquées dans
`data/controles/ansd-comptes-secteurs-exceptions.csv` ; bilan de quelques lignes à l'écran.
    uv run scripts/ansd_comptes_secteurs.py [--dossier CHEMIN]
"""
import argparse, csv, os, re
from collections import defaultdict
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / "data" / "seriescache"
CTRL = RACINE / "data" / "controles"
SOURCES = Path(os.environ.get("POLICY_GUIDES_SOURCES") or "~/data/policy-guides-sources").expanduser()
# Séries dérivées versionnées du dépôt de sources (INF-19, 30/12/2026 ; avant : corpus/national-sources/ansd).
DEFAUT = SOURCES / "senegal" / "sources" / "series"
EN_TETE = ["periode", "valeur", "base", "source", "code", "operation", "compte", "cote", "statut", "unite",
           "feuille", "ligne", "code_imprime"]
SECTEURS = {"S1": "s1", "S11": "s11", "S12": "s12", "S13": "s13", "S14": "s14", "S15": "s15", "S2": "s2"}
NORMALISE = {"D41": "D.41", "D42": "D.42"}
MIL = "2024-12-24"
SRC_SEC = "ANSD, Synthese-compte-secteur_2022_24_12_2024_0.xlsx (24/12/2024)"
SRC_AGR = "ANSD, Tableaux-publication_CN2025_provisoire_MAJ_1_22-09-2026.xlsx"


def ecrire(sid, lignes):
    CACHE.mkdir(parents=True, exist_ok=True)
    with (CACHE / f"{sid}.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=EN_TETE)
        w.writeheader()
        w.writerows(lignes)


def lire_csv(p):
    with p.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def verser(dossier):
    sec = [r for r in lire_csv(dossier / "cn-secteurs-institutionnels-sn.csv")
           if r["millesime"] == MIL and r["mesure"] == "courant" and r["cote"]]
    par = defaultdict(list)
    for r in sec:
        s = r["secteur"].split()[0]
        code = r["code"]
        c = NORMALISE.get(code, code)
        par[s].append(dict(
            periode=r["annee"], valeur=r["valeur"], base=2014, code=c, operation=r["libelle"].strip(),
            compte=r["compte"], cote=r["cote"], statut=r["statut_annee"], unite=r["unite"],
            feuille=r["feuille"], ligne=r["ligne"], code_imprime=code if c != code else "",
            source=f"{SRC_SEC}, feuille {r['feuille']}, ligne {r['ligne']}"))
    for s, lg in par.items():
        ecrire(f"sn-ansd-{SECTEURS[s]}-base2014", lg)
    agr = [r for r in lire_csv(dossier / "cn-agregats-sn.csv")
           if "CN2025_provisoire" in r["fichier"] and r["mesure"] == "courant"]
    lg = [dict(periode=r["annee"], valeur=r["valeur"], base=2021, code=r["code"], operation=r["libelle"].strip(),
               compte=r["compte"], cote=r["cote"], statut=r["statut_annee"], unite=r["unite"],
               feuille=r["feuille"], ligne=r["ligne"], code_imprime="",
               source=f"{SRC_AGR}, feuille {r['feuille']}, ligne {r['ligne']}") for r in agr]
    ecrire("sn-ansd-agregats-base2021", lg)
    return par, lg


def indexer(lignes):
    """(compte, cote, code, annee) -> valeur ; code vide → libellé."""
    ix = {}
    for r in lignes:
        if not r["code"]:
            continue  # sous-lignes sans code (ventilation de P.12) : hors contrôle d'équilibre
        k = (r["compte"], r["cote"], r["code"], int(r["periode"]))
        if k in ix:  # même code deux fois (ex. D.9 reçus / payés) : on distingue par le libellé
            k = (r["compte"], r["cote"], r["code"] + "|" + r["operation"], int(r["periode"]))
        ix[k] = float(r["valeur"])
    return ix


def lire_cache(sid):
    return lire_csv(CACHE / f"{sid}.csv")


def controles():
    res = []  # (serie, controle, annee, ecart, tolerance, statut)

    def noter(serie, ctl, an, ecart, n, detail=""):
        tol = 0.5 * n  # valeurs imprimées en entiers (millions FCFA) : arrondi à l'unité, 0,5 par valeur
        res.append((serie, ctl, an, round(ecart, 3), tol, "ok" if abs(ecart) <= tol else "ECART", detail))

    ix = {s: indexer(lire_cache(f"sn-ansd-{SECTEURS[s]}-base2014")) for s in SECTEURS}
    for s, d in ix.items():
        cptes = sorted({(k[0]) for k in d})
        annees = sorted({k[3] for k in d})
        for cp in cptes:
            # équilibre ressources = emplois sur les codes de rang supérieur (sans parent présent)
            for an in annees:
                R = {k[2]: v for k, v in d.items() if k[0] == cp and k[1] == "Ressources" and k[3] == an}
                E = {k[2]: v for k, v in d.items() if k[0] == cp and k[1] == "Emplois" and k[3] == an}
                if not R or not E:
                    continue
                def haut(D):
                    return {c: v for c, v in D.items() if not any(re.fullmatch(re.escape(p.split("|")[0]) + r"\d+", c.split("|")[0])
                                                               for p in D)}
                RH, EH = haut(R), haut(E)
                if "B*.1" in EH:  # S1 : PIB = B*.1 ; B.1 n'est pas un poste d'équilibre
                    EH.pop("B.1", None)
                ecart = sum(RH.values()) - sum(EH.values())
                noter(s, f"équilibre R-E : {cp}", an, ecart, len(RH) + len(EH),
                      f"R={sorted(RH)} E={sorted(EH)}")
    # sous-totaux : parent = somme des enfants (même compte, même côté, même secteur)
    for s, d in ix.items():
        for (cp, ct, c, an), v in sorted(d.items()):
            if "|" in c:
                continue
            enf = [(k[2], x) for k, x in d.items() if k[:2] == (cp, ct) and k[3] == an and "|" not in k[2]
                   and re.fullmatch(re.escape(c) + r"\d+", k[2])]
            if len(enf) >= 2:
                noter(s, f"sous-total {c} : {cp}, {ct}", an, v - sum(x for _, x in enf), 1 + len(enf))
    # S1 = somme des secteurs résidents (S11…S15), poste par poste
    for (cp, ct, c, an), v in sorted(ix["S1"].items()):
        if c in ("B*.1", "D21-D31") or "|" in c:
            continue
        parts = [ix[s].get((cp, ct, c, an)) for s in ("S11", "S12", "S13", "S14", "S15")]
        got = [x for x in parts if x is not None]
        if len(got) == 5:
            noter("S1", f"S1 = S11+…+S15 : {c}, {cp}, {ct}", an, v - sum(got), 6)
    # identité du revenu disponible brut des APU, des ménages (distribution secondaire)
    for s in ("S13", "S14", "S11", "S12", "S15"):
        d = ix[s]
        for an in sorted({k[3] for k in d}):
            g = lambda ct, c: d.get(("Compte de distribution secondaire du revenu", ct, c, an), 0.0)
            ress = sum(g("Ressources", c) for c in ("B.5", "D.1", "D.4", "D.5", "D.61", "D.62", "D.7", "D.8"))
            emp = sum(g("Emplois", c) for c in ("D.4", "D.5", "D.61", "D.62", "D.7", "D.8"))
            b6 = g("Emplois", "B.6")
            noter(s, "B.6 = B.5 + reçus − versés (D.5, D.61, D.62, D.7)", an, ress - emp - b6, 14)
    # S2 : capacité de financement de la nation S1 (B.9) + B.9 de S2 = 0
    for an in sorted({k[3] for k in ix["S1"]}):
        b1 = ix["S1"].get(("Compte de capital", "Emplois", "B.9", an))
        b2 = ix["S2"].get(("Compte de capital", "Emplois", "B.9", an))
        if b1 is not None and b2 is not None:
            noter("S2", "B.9 S1 + B.9 S2 = 0", an, b1 + b2, 2)
    # agrégats base 2021 : total ressources = PIB + importations ; total emplois = somme ; ressources = emplois
    ag = lire_cache("sn-ansd-agregats-base2021")
    A = defaultdict(dict)
    for r in ag:
        A[int(r["periode"])][(r["cote"], r["operation"])] = float(r["valeur"])
    for an, d in sorted(A.items()):
        pib = d[("Ressources", "Produit intérieur brut")]
        imp = d[("Ressources", "Importations")]
        tr = d[("Ressources", "Total")]
        te = d[("Emplois", "Total")]
        noter("agrégats 2021", "total ressources = PIB + importations", an, tr - pib - imp, 3)
        em = [v for (ct, o), v in d.items() if ct == "Emplois" and o not in ("Total", "Publique", "Privée")
              and not o.startswith("Formation")]
        fb = d[("Emplois", "Formation brute de capital fixe")]
        noter("agrégats 2021", "total emplois = CF + FBCF + stocks + objets + X", an, te - sum(em) - fb, len(em) + 2)
        noter("agrégats 2021", "total ressources = total emplois", an, tr - te, 2)
        pu, pr = d.get(("Emplois", "Publique")), d.get(("Emplois", "Privée"))
        if pu is not None:
            noter("agrégats 2021", "FBCF = publique + privée", an, fb - pu - pr, 3)
    return res, ix


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dossier", default=str(DEFAUT))
    a = ap.parse_args()
    par, agr = verser(Path(a.dossier))
    res, ix = controles()
    CTRL.mkdir(parents=True, exist_ok=True)
    with (CTRL / "ansd-comptes-secteurs-controles.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["serie", "controle", "annee", "ecart", "tolerance", "statut", "detail"])
        w.writerows(res)
    n = defaultdict(int)
    for r in res:
        n[r[5]] += 1
    print({s: len(l) for s, l in par.items()}, "agrégats:", len(agr), dict(n))


if __name__ == "__main__":
    main()
