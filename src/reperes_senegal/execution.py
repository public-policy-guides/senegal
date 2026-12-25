"""Recettes du budget général de l'État par impôt, lues dans les rapports trimestriels d'exécution
budgétaire du MFB (rapports du quatrième trimestre).

Lit la table longue `data/seriescache/sn-execution-recettes-detail.csv` (valeur imprimée, page,
millésime par ligne ; écrite par `scripts/execution_recettes.py`). Deux nomenclatures, jamais
mélangées ni raccordées :

- `msfp_annexe` : annexe 1 « Situation détaillée d'exécution des recettes internes du budget
  général » (codes A11, A1111, A1112…), rapports T4 2020 (années 2019 et 2020), T4 2022 (2021 et 2022),
  T4 2023 (2023) et T4 2024 (2024). Une période lue dans plusieurs rapports : la ligne `retenu=oui`
  de la table longue seule est utilisée (la colonne « TRIM_3_2024 » du rapport T4 2024 est l'année
  2023, erreur d'en-tête : `retenu=non`) ;
- `plr` : projets de loi de règlement 2017 à 2021, recouvrements par rubrique de la nomenclature
  budgétaire (711-719) ;
- `administrative` : tableau 3 « Situation de mobilisation des recettes » du rapport T4 2025
  (années 2024 et 2025).

Les parts dans les recettes fiscales sont un calcul (poste / recettes fiscales de la même
nomenclature et du même rapport) ; les montants sont lus, jamais calculés.
"""
from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
DETAIL = RACINE / "data" / "seriescache" / "sn-execution-recettes-detail.csv"

# Clé bibliographique du rapport qui imprime chaque millésime (fiscalite/references.json).
CLES = {"2019-T4": "mfbexec2019t4", "2021-T4": "mfbexec2021t4", "2020-T4": "mfbexec2020t4", "2022-T4": "mfbexec2022t4", "2023-T4": "mfbexec2023t4", "2024-T4": "mfbexec2024t4", "2025-T4": "mfbexec2025t4",
        **{f"PLR-{a}": f"mfbplr{a}" for a in range(2017, 2022)}}


def lire(nomenclature: str) -> dict[tuple[str, int], dict]:
    """{(poste, année): ligne} pour une nomenclature."""
    out = {}
    with DETAIL.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["nomenclature"] == nomenclature and r["retenu"] == "oui":
                out[(r["poste"], int(r["periode"]))] = r
    return out


def _md(v: float, dec: int = 1) -> str:
    s = f"{v:,.{dec}f}".replace(",", "\u202f").replace(".", ",")
    return s


def _source(r: dict) -> str:
    return f"[@{CLES[r['millesime']]}, p. {r['page_imprimee']}]"


def tableau_msfp(poste: str, annees=(2019, 2020, 2021, 2022, 2023, 2024)) -> str:
    """Tableau Markdown : produit du poste MSFP, recettes fiscales (A11), part (calcul).
    Une année sans rapport disponible est une ligne « non disponible »."""
    d = lire("msfp_annexe")
    lignes = ["| Année | Produit<br>(Md FCFA courants) | Recettes fiscales (A11)<br>(Md FCFA courants) "
              "| Part<br>(%, calcul) | Source |",
              "|---|---:|---:|---:|---|"]
    for a in annees:
        r, t = d.get((poste, a)), d.get(("recettes_fiscales", a))
        if r is None or t is None:
            lignes.append(f"| {a} | n.d. | n.d. | n.d. | rapport du quatrième trimestre {a} non disponible |")
            continue
        v, vt = float(r["valeur_md"]), float(t["valeur_md"])
        lignes.append(f"| {a} | {_md(v, 2)} | {_md(vt, 2)} | {_md(100 * v / vt)} | {_source(r)} |")
    return "\n".join(lignes)


def tableau_admin(poste: str, dont: str | None = None, lib_dont: str = "",
                  annees=(2024, 2025)) -> str:
    """Tableau Markdown : produit du poste administratif (et une ligne « dont »), recettes
    fiscales de la même nomenclature, part (calcul)."""
    d = lire("administrative")
    tete = "| Année | Produit<br>(Md FCFA courants) |"
    if dont:
        tete += f" dont {lib_dont}<br>(Md FCFA courants) |"
    tete += " Recettes fiscales<br>(Md FCFA courants) | Part<br>(%, calcul) | Source |"
    lignes = [tete, "|---|" + "---:|" * (4 if dont else 3) + "---|"]
    for a in annees:
        r, t = d[(poste, a)], d[("recettes_fiscales", a)]
        v, vt = float(r["valeur_md"]), float(t["valeur_md"])
        cel = f"| {a} | {_md(v)} |"
        if dont:
            cel += f" {_md(float(d[(dont, a)]['valeur_md']))} |"
        cel += f" {_md(vt)} | {_md(100 * v / vt)} | {_source(r)} |"
        lignes.append(cel)
    return "\n".join(lignes)


def tableau_admin_lignes(postes, annees=(2024, 2025), calcul: str | None = None) -> str:
    """Tableau Markdown de plusieurs lignes du tableau 3 (nomenclature administrative) : une
    ligne par poste, une colonne de produit et une colonne de part (calcul) par année, puis la
    ligne des recettes fiscales du même tableau.

    `postes` : liste de postes, ou de couples (poste, libellé affiché) ; un libellé commençant
    par « dont » est mis en retrait. `calcul` : libellé d'une ligne de somme des postes qui ne
    commencent pas par « dont », marquée « calcul » (le tableau 3 ne l'imprime pas)."""
    d = lire("administrative")
    tete = "| Ligne du tableau 3 |"
    for a in annees:
        tete += f" {a}<br>(Md FCFA courants) | Part {a}<br>(%, calcul) |"
    lignes = [tete + " Source |", "|---|" + "---:|---:|" * len(annees) + "---|"]
    tot = {a: float(d[("recettes_fiscales", a)]["valeur_md"]) for a in annees}
    somme = {a: 0.0 for a in annees}
    for p in postes:
        poste, lib = p if isinstance(p, tuple) else (p, d[(p, annees[0])]["libelle_imprime"])
        retrait = lib.startswith("dont")
        cel = f"| {'&emsp;' if retrait else ''}{lib} |"
        for a in annees:
            v = float(d[(poste, a)]["valeur_md"])
            if not retrait:
                somme[a] += v
            cel += f" {_md(v)} | {_md(100 * v / tot[a])} |"
        lignes.append(cel + f" {_source(d[(poste, annees[-1])])} |")
    if calcul:
        cel = f"| *{calcul} (calcul)* |"
        for a in annees:
            cel += f" *{_md(somme[a])}* | *{_md(100 * somme[a] / tot[a])}* |"
        lignes.append(cel + " calcul |")
    cel = "| Recettes fiscales |"
    for a in annees:
        cel += f" {_md(tot[a])} | 100,0 |"
    lignes.append(cel + f" {_source(d[('recettes_fiscales', annees[-1])])} |")
    return "\n".join(lignes)


def tableau_plr(poste: str, annees=(2017, 2018, 2019, 2020, 2021)) -> str:
    """Tableau Markdown : recouvrements d'une rubrique des projets de loi de règlement, recettes
    fiscales (rubrique 071) du même document, part (calcul)."""
    d = lire("plr")
    lignes = ["| Année | Produit<br>(Md FCFA courants) | Recettes fiscales (071)<br>(Md FCFA courants) "
              "| Part<br>(%, calcul) | Source |",
              "|---|---:|---:|---:|---|"]
    for a in annees:
        r, t = d[(poste, a)], d[("recettes_fiscales", a)]
        v, vt = float(r["valeur_md"]), float(t["valeur_md"])
        lignes.append(f"| {a} | {_md(v, 2)} | {_md(vt, 2)} | {_md(100 * v / vt)} | {_source(r)} |")
    return "\n".join(lignes)


FNR = RACINE / "data" / "seriescache" / "sn-execution-fnr-detail.csv"


def lire_fnr(retenu_seul: bool = True) -> dict[tuple[str, int], dict]:
    """{(poste, année): ligne} du Fonds national de retraite (table saisie à la main depuis les
    tableaux « Situation d'exécution du FNR » des rapports T4 ; `retenu=oui` : dernière
    publication de l'année)."""
    out: dict[tuple[str, int], dict] = {}
    with FNR.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if retenu_seul and r["retenu"] != "oui":
                continue
            out[(r["poste"], int(r["periode"]))] = r
    return out


def tableau_fnr(annees=range(2018, 2026)) -> str:
    """Tableau Markdown : recettes (dont régime complémentaire), dépenses (pensions), solde,
    cotisants et allocataires du FNR. Une case non imprimée est « n.d. »."""
    d = lire_fnr()

    def cel(poste, a, dec=1):
        r = d.get((poste, a))
        if r is None:
            return "n.d."
        v = float(r["valeur"])
        return (_md(v, 0) if r["unite"] == "individus" else _md(v, dec)).replace("-", "\u2212")

    lignes = ["| Année | Recettes<br>(Md FCFA) | dont régime<br>complémentaire | Dépenses<br>(pensions, Md FCFA) "
              "| Solde<br>(Md FCFA) | Cotisants | Allocataires | Source |",
              "|---|---:|---:|---:|---:|---:|---:|---|"]
    for a in annees:
        r = d[("recettes", a)]
        lignes.append(f"| {a} | {cel('recettes', a)} | {cel('recettes_complementaire', a)} "
                      f"| {cel('depenses', a)} | {cel('solde', a)} | {cel('cotisants', a)} "
                      f"| {cel('allocataires', a)} | {_source(r)} |")
    return "\n".join(lignes)


def tableau_fnr_plr(annees=(2018, 2019, 2020, 2021)) -> str:
    """Tableau Markdown : recettes et dépenses du FNR selon les rapports trimestriels (ligne retenue)
    et selon les projets de loi de règlement (compte 96.101), écart (calcul)."""
    tout = defaultdict(dict)
    with FNR.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            tout[(r["poste"], int(r["periode"]))][r["millesime"]] = r
    lignes = ["| Année | Recettes,<br>rapports | Recettes,<br>loi de règlement | Dépenses,<br>rapports "
              "| Dépenses,<br>loi de règlement | Sources |",
              "|---|---:|---:|---:|---:|---|"]
    for a in annees:
        cel, src = [], []
        for poste in ("recettes", "depenses"):
            d = tout[(poste, a)]
            rap = next(r for r in d.values() if r["retenu"] == "oui")
            plr = d[f"PLR-{a}"]
            cel += [_md(float(rap["valeur"])), _md(float(plr["valeur"]))]
            src += [_source(rap), _source(plr)]
        src = list(dict.fromkeys(src))
        lignes.append(f"| {a} | " + " | ".join(cel) + " | " + " ; ".join(s.strip("[]") for s in src).join("[]") + " |")
    return "\n".join(lignes)
