"""Encadrés « Dans les comptes » des dispositifs du Sénégal (socle.encadre_comptes).

Un fichier site/fr/encadres-comptes/<ref>.md par rattachement de plan-macro.yml qui porte une
opération ; inclus par la section « Dans les comptes » du chapitre domicile
(`{{< include ../encadres-comptes/<ref>.md >}}`).

Chiffres : ANSD, comptes des secteurs institutionnels (base 2014, SCN 2008), classeur
Synthese-compte-secteur_2022_24_12_2024_0.xlsx (millésime du 24/12/2024), lus par la porte du
dépôt (`socle.cache.lire`, data/seriescache/sn-ansd-<secteur>-base2014.csv, catalogue
sn.ansd_*_base2014). Année de référence : la plus récente du millésime sans statut (colonne
`statut` vide) ; l'ANSD donne 2021 et 2022 pour « années de comptes définitifs » (note d'analyse
des comptes des secteurs institutionnels 2021-2022, p. 3). La base 2021 ne publie pas de comptes
par secteur : jamais de raccord.

Les impôts sur les produits (D.21) ne sont pas répartis par secteur : quand aucun secteur ne les
inscrit en emplois, l'encadré donne le montant de l'économie totale (S1).

Montant du guide : aucun chapitre ne chiffre encore un dispositif seul (`MONTANTS_GUIDE` vide) ;
l'encadré le dit.

    uv run python scripts/encadres_comptes.py              # écrit les encadrés
    uv run python scripts/encadres_comptes.py --verifier   # échoue si un encadré n'est pas à jour

Idempotent : même entrée, même sortie (aucune date d'exécution écrite).
"""
from __future__ import annotations

import argparse
from pathlib import Path

from socle import cache
from socle import encadre_comptes as ec
from socle import plan as socle_plan

RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / "data" / "seriescache"
SORTIE = RACINE / "site" / "fr" / "encadres-comptes"
CLASSEUR = "Synthese-compte-secteur_2022_24_12_2024_0.xlsx"
EDITION = "du 24 décembre 2024 des comptes des secteurs institutionnels de l'ANSD, base 2014"

# Secteurs de l'ANSD (fichier du cache) → clé du socle, nom affiché, feuille du classeur.
SECTEURS = {"s11": ("snf", "sociétés non financières", "0S1001"),
            "s12": ("sf", "sociétés financières", "0S1002"),
            "s13": ("apu", "administrations publiques", "0S1003"),
            "s14": ("menages", "ménages", "0S1004"),
            "s15": ("isblsm", "institutions sans but lucratif au service des ménages", "0S1005"),
            "s2": ("rdm", "reste du monde", "0S2")}
TOTAL = ("s1", "l'ensemble de l'économie (non réparti par secteur)", "0S1")

MONTANTS_GUIDE: dict = {}

# Lien de l'encadré vers la longue période dans le guide (chapitres du volume fiscalité).
LIENS = {r: ("_annexe_comptes_nation.html", "l'annexe sur les comptes nationaux")
         for r in ("impot-revenu", "impot-societes", "tva", "droits-douane", "droits-accises",
                   "droits-enregistrement", "taxe-fonciere")}


def nombre_entier(v: float) -> str:
    """Les comptes de l'ANSD sont publiés en millions entiers : pas de décimale ajoutée."""
    return f"{round(float(v)):,d}".replace(",", "\u202f")


def lire(sec: str) -> list[dict]:
    return cache.lire(f"sn-ansd-{sec}-base2014", CACHE)


def reference() -> int:
    """Année la plus récente sans statut (provisoire, semi-définitif) dans S13."""
    return max(int(r["periode"]) for r in lire("s13") if not (r.get("statut") or "").strip())


def _valeurs(sec: str, an: int, code: str, cote: str) -> list[tuple[float, str]]:
    """(montant, ligne) des postes de l'opération ; un code peut apparaître dans deux comptes
    (D.29 emplois du compte d'exploitation…) : une seule ligne non nulle est admise."""
    v = [(float(r["valeur"]), r["ligne"]) for r in lire(sec)
         if int(r["periode"]) == an and r["code"] == code and r["cote"].lower() == cote
         and str(r["valeur"]).strip() not in ("", "nan")]
    v = [x for x in v if x[0]]
    if len({x[0] for x in v}) > 1:
        raise ValueError(f"{code} {sec} {cote} {an} : montants différents {v}")
    return v[:1]


def flux_operation(an: int, code: str) -> list[tuple[str, str, str, float, str, str]]:
    """(cache, clé, côté, montant, feuille, ligne), secteurs principaux ; S1 en emplois si aucun
    secteur n'inscrit l'opération en emplois (impôts sur les produits)."""
    out = []
    for sec, (cle, _, feuille) in SECTEURS.items():
        for cote in ("emplois", "ressources"):
            for m, ligne in _valeurs(sec, an, code, cote):
                out.append((sec, cle, cote, m, feuille, ligne))
    if not any(c == "emplois" for _, _, c, *_ in out):
        for m, ligne in _valeurs(TOTAL[0], an, code, "emplois"):
            out.insert(0, (TOTAL[0], "", "emplois", m, TOTAL[2], ligne))
    return out


def _nom(sec: str) -> str:
    return TOTAL[1] if sec == TOTAL[0] else SECTEURS[sec][1]


def encadre_de(r: socle_plan.Rattachement, an: int) -> str:
    fl = flux_operation(an, r.operation)
    if not fl:
        raise ValueError(f"{r.ref} : opération {r.operation} absente en {an}")
    flux = [ec.Flux(_nom(s), m, cote) for s, _, cote, m, _, _ in fl]
    cle = ec.secteur_compare(r.cote, r.secteur_verse, r.secteur_recoit)
    comp = None
    if cle:
        v = [m for _, k, cote, m, _, _ in fl if k == cle and cote == r.cote]
        comp = ec.Comparaison(cle, v[0], r.cote) if v else None
    m = MONTANTS_GUIDE.get(r.ref, lambda an: None)(an)
    lien, lien_texte = LIENS.get(r.ref, (None, None))
    texte = ec.encadre(code_scn=r.operation, libelle_operation=r.libelle_operation or r.operation,
                       annee=an, edition=EDITION, flux=flux, comparaison=comp,
                       montant_reference=m, unite_flux="en millions de francs CFA",
                       unite="millions de francs CFA", lien=lien, lien_texte=lien_texte,
                       nombre=nombre_entier)
    lieux = " ; ".join(f"feuille {f}, ligne {li}" for f, li in
                      sorted({(f, li) for *_, f, li in fl}, key=lambda x: (x[0], int(x[1]))))
    source = (f"Source : ANSD, comptes des secteurs institutionnels, classeur {CLASSEUR} "
              f"({lieux}).")
    return texte.replace("\n:::\n", f"\n\n{source}\n:::\n")


def engendrer() -> dict[Path, str]:
    plan = socle_plan.charger(RACINE / "plan-macro.yml")
    an = reference()
    return {SORTIE / f"{r.ref}.md": encadre_de(r, an) for r in plan.rattachements if r.operation}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--verifier", action="store_true", help="n'écrit rien ; échoue si un encadré diffère")
    a = ap.parse_args(argv)
    sorties = engendrer()
    ecarts = [p for p, txt in sorties.items()
              if not p.exists() or p.read_text(encoding="utf-8") != txt]
    if a.verifier:
        for p in ecarts:
            print(f"pas à jour : {p.relative_to(RACINE)}")
        return 1 if ecarts else 0
    SORTIE.mkdir(parents=True, exist_ok=True)
    for p in ecarts:
        p.write_text(sorties[p], encoding="utf-8")
    print(f"{len(sorties)} encadrés, {len(ecarts)} réécrits ({SORTIE.relative_to(RACINE)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
