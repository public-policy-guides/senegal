"""Recoupement du budget local du Sénégal avec l'agrégat AOF de Cogneau, Dupraz et Mesplé-Somps (JEH 2021).

L'agrégat AOF (« West Africa ») consolide budget général + budgets locaux des colonies, transferts internes annulés.
On le ramène en francs courants par la formule des auteurs (valeur / déflateur / PPA × population) et l'on calcule la
part du budget local du Sénégal (recouvrements) dans chaque catégorie de Cogneau. Tout est calcul : les deux sources
sont lues, les parts ne sont publiées nulle part.

Classement de Cogneau (annexe de données, p. 35-36) appliqué à nos rubriques :
- capitation (head taxes) : impôt personnel, prestations, ET taxe sur le bétail ;
- intermédiaires directs : foncier, patentes (y c. taxe additionnelle), licences, cote mobilière (choix nôtre) ;
- modernes directs : impôt sur le revenu ; modernes indirects : chiffre d'affaires ;
- enregistrement : « registration fees » classés en monopoles (hors recettes fiscales).

Sortie : data/controles/colonial-cogneau-comparaison.csv (une ligne par couple d'années × catégorie).
Usage : uv run --with pandas scripts/colonial_cogneau_comparaison.py
"""
from __future__ import annotations

import os
from pathlib import Path

import pandas as pd

RACINE = Path(__file__).resolve().parents[1]
SOURCES = Path(os.environ.get("POLICY_GUIDES_SOURCES", Path.home() / "data" / "policy-guides-sources"))
COGNEAU = SOURCES / "west-africa" / "corpus" / "cogneau" / "cogneau-series.csv"
TRANSCRIPTIONS = RACINE / "sources" / "transcriptions" / "colonial"
SORTIE = RACINE / "data" / "controles" / "colonial-cogneau-comparaison.csv"

# exercice du Sénégal -> année de l'agrégat AOF (Cogneau : tous les 3 ans)
COUPLES = {1925: 1925, 1926: 1925, 1928: 1928, 1931: 1931, 1934: 1934, 1937: 1937, 1949: 1949, 1952: 1952,
           1954: 1955}
CATEGORIES = {
    "capitation": "head_taxes",
    "intermediaires_directs": "direct_intermediate_taxes",
    "modernes_directs": "direct_modern_taxes",
    "modernes_indirects": "indirect_modern_taxes",
}


def aof_courant() -> pd.DataFrame:
    c = pd.read_csv(COGNEAU)
    w = c[c.territoire == "West Africa"].pivot_table(index="annee", columns="variable", values="valeur")
    k = w["total_population"] / w["deflator_base_100_1937"] / w["purchasing_power_parity_adjustor"]
    return w[list(CATEGORIES.values()) + ["tax_revenue", "external_trade_taxes"]].mul(k, axis=0)


def _lignes(fichier: Path) -> pd.DataFrame:
    d = pd.read_csv(fichier, dtype=str)
    d = d[(d.colonne == "recouvrements") & (d.niveau == "L")].copy()
    d["montant"] = pd.to_numeric(d.montant_francs, errors="coerce").fillna(0.0)
    return d


def senegal() -> pd.DataFrame:
    """Recouvrements par catégorie de Cogneau (F courants), budget local saisi + série patentes/CA."""
    rub = pd.read_csv(RACINE / "data" / "seriescache" / "sn-colonial-budget-local-rubriques.csv", dtype={"periode": str})
    rub = rub[rub.base == "recouvrements"]
    t = rub.pivot_table(index="periode", columns="rubrique", values="valeur", aggfunc="sum").fillna(0.0)
    t.index = t.index.astype(int)
    g = lambda cols: t[[c for c in cols if c in t.columns]].sum(axis=1)  # noqa: E731
    out = pd.DataFrame({
        "capitation": g(["impot_personnel"]),
        "intermediaires_directs": g(["foncier", "patentes_licences", "patente_taxe_additionnelle", "cote_mobiliere"]),
        "modernes_directs": g(["impot_revenu"]),
        "modernes_indirects": g(["chiffre_affaires"]),
        "taxes_assimilees": g(["taxes_assimilees"]),
        "enregistrement": g(["enregistrement_timbre"]),
    })
    # taxe sur le bétail : lue au détail des comptes, reclassée en capitation (convention Cogneau)
    for an in out.index:
        f = TRANSCRIPTIONS / f"senegal_budget_local_{an}.csv"
        if not f.exists():
            continue
        d = _lignes(f)
        b = d[d.libelle.str.contains("bétail", case=False, na=False)].montant.sum()
        if an in (1953, 1954):  # article 2 « taxe sur le bétail » imprimé sans détail (total d'article)
            b = out.loc[an, "taxes_assimilees"]
        out.loc[an, "betail"] = b
    out["betail"] = out.get("betail", 0.0).fillna(0.0)
    out["capitation_cogneau"] = out.capitation + out.betail
    # années de la seule série patentes / CA (1925, 1928, 1931, 1934) : intermédiaires directs et CA partiels
    pc = _lignes(TRANSCRIPTIONS / "senegal_patente_ca_1925_1936.csv")
    pc["exercice"] = pc.exercice.astype(int)
    for an in (1925, 1928, 1931, 1934):
        if an in out.index:
            continue
        d = pc[pc.exercice == an]
        out.loc[an, "intermediaires_directs"] = d[d.chapitre == "I"].montant.sum()
        out.loc[an, "modernes_indirects"] = d[d.chapitre == "II"].montant.sum()
        out.loc[an, "partiel"] = 1
    return out.sort_index()


def comparer() -> pd.DataFrame:
    a, s = aof_courant(), senegal()
    rows = []
    for sn, aof in COUPLES.items():
        if sn not in s.index:
            continue
        for cat, var in CATEGORIES.items():
            v = s.loc[sn, "capitation_cogneau" if cat == "capitation" else cat]
            if pd.isna(v) or (s.loc[sn].get("partiel") == 1 and cat in ("capitation", "modernes_directs")):
                continue
            ref = a.loc[aof, var]
            rows.append(dict(exercice_senegal=sn, annee_aof=aof, categorie=cat, senegal_mf=round(v / 1e6, 3),
                             aof_mf=round(ref / 1e6, 3), part_pct=round(100 * v / ref, 1) if ref else None,
                             note="série patentes/CA seule" if s.loc[sn].get("partiel") == 1 else ""))
    return pd.DataFrame(rows)


if __name__ == "__main__":
    r = comparer()
    SORTIE.parent.mkdir(parents=True, exist_ok=True)
    r.to_csv(SORTIE, index=False, lineterminator="\n")
    piv = r.pivot_table(index=["exercice_senegal", "annee_aof"], columns="categorie", values="part_pct")
    print("Part du budget local du Sénégal dans l'agrégat AOF de Cogneau (%, recouvrements, calcul) :")
    print(piv.to_string())
    flag = r[r.part_pct > 100]
    print(f"{len(r)} lignes -> {SORTIE.relative_to(RACINE)} ; parts > 100 % : {len(flag)}")
    for _, x in flag.iterrows():
        print(f"  ALERTE {x.exercice_senegal}/{x.annee_aof} {x.categorie} : {x.senegal_mf} MF > AOF {x.aof_mf} MF")
