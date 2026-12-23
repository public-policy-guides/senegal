"""Budget local de la colonie du Sénégal : structure des recettes fiscales par rubrique (années de référence).

Lit le cache `sn-colonial-budget-local-rubriques` (calcul sur les comptes définitifs lus sur l'image, écrit par
`scripts/colonial_budget_local.py`). Francs de l'époque : les niveaux ne se comparent pas d'une année à l'autre
(dévaluations), d'où une figure en parts des recettes fiscales recouvrées. Budget local seulement (décision Q3 du
backlog période coloniale) : la douane et les recettes fédérales vont au budget général de l'AOF.
"""
from __future__ import annotations

from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
CACHE = RACINE / "data" / "seriescache" / "sn-colonial-budget-local-rubriques.csv"

# Rubriques fiscales, dans l'ordre d'empilement, avec leur libellé affiché.
RUBRIQUES = {
    "impot_personnel": "Impôt personnel (capitation, prestations, minimum fiscal)",
    "cote_mobiliere": "Cote personnelle-mobilière, contribution mobilière",
    "impot_revenu": "Impôts sur le revenu (IR de 1932, cédulaires, IGR)",
    "foncier": "Impôts fonciers",
    "patentes_licences": "Patentes et licences",
    "patente_taxe_additionnelle": "Patentes et taxe additionnelle (confondues, 1925)",
    "taxes_assimilees": "Taxes assimilées (armes, véhicules, bétail…)",
    "impots_directs_non_ventiles": "Impôts directs non ventilés",
    "enregistrement_timbre": "Enregistrement et timbre",
    "chiffre_affaires": "Chiffre d'affaires et taxes sur les transactions",
    "impots_indirects_domaine_non_ventiles": "Impôts indirects et domaine non ventilés",
}
COULEURS = ["#7f3b08", "#b35806", "#1f4e79", "#e08214", "#fdb863", "#c2a5cf", "#fee0b6",
            "#bdbdbd", "#8073ac", "#542788", "#d8daeb"]


# 1913 : recettes fiscales non ventilées (« contributions directes » en bloc ; service local seul, décision D2).
# 1926 : année atypique (chute du franc ; taxe additionnelle de 78 MF, au-dessus des impôts directs intermédiaires
# de toute l'AOF en 1925 selon Cogneau) ; 1925 la remplace comme année
# de référence des années 1920 (décision D1). Les deux restent au cache.
EXCLUS = ("1913", "1926")


def parts(base: str = "recouvrements", exercices=None):
    """DataFrame : une ligne par exercice ; montants (F de l'époque) et parts (%) des rubriques fiscales.

    Par défaut, tous les exercices saisis sauf ceux dont les impôts directs ne sont pas ventilés (EXCLUS)."""
    import pandas as pd

    df = pd.read_csv(CACHE, dtype={"periode": str})
    if exercices is None:
        exercices = sorted(set(df["periode"]) - set(EXCLUS))
    df = df[(df["base"] == base) & (df["fiscale"] == 1) & df["periode"].isin(exercices)]
    t = df.pivot_table(index="periode", columns="rubrique", values="valeur", aggfunc="sum").fillna(0.0)
    t = t.reindex(columns=[r for r in RUBRIQUES if r in t.columns])
    total = t.sum(axis=1)
    p = t.div(total, axis=0) * 100
    p["total_fiscal"] = total
    return p


def figure_parts(base: str = "recouvrements"):
    """Barres empilées à 100 % : part de chaque rubrique dans les recettes fiscales du budget local."""
    import matplotlib.pyplot as plt

    p = parts(base)
    cols = [c for c in RUBRIQUES if c in p.columns]
    fig, ax = plt.subplots(figsize=(8, 5))
    bas = [0.0] * len(p)
    for c, coul in zip(RUBRIQUES, COULEURS):
        if c not in cols:
            continue
        ax.bar(p.index, p[c], bottom=bas, color=coul, label=RUBRIQUES[c], width=0.6)
        bas = [b + v for b, v in zip(bas, p[c])]
    ax.set_ylabel(f"Part des recettes fiscales du budget local ({base}, %)")
    ax.set_ylim(0, 100)
    ax.legend(loc="center left", bbox_to_anchor=(1.01, 0.5), fontsize=7, frameon=False)
    ax.grid(True, axis="y", alpha=0.3)
    fig.tight_layout()
    return fig


# --- Annexe « Séries de la fiscalité coloniale » (décision D4) ---------------------------------------------------

PATENTE_CA = RACINE / "data" / "seriescache" / "sn-colonial-patente-ca.csv"
COGNEAU = RACINE / "data" / "controles" / "colonial-cogneau-comparaison.csv"
CATEGORIES_COGNEAU = {
    "capitation": "Capitation (y c. taxe sur le bétail)",
    "intermediaires_directs": "Directs intermédiaires (foncier, patentes, cote mobilière)",
    "modernes_directs": "Directs modernes (impôt sur le revenu)",
    "modernes_indirects": "Indirects modernes (chiffre d'affaires)",
}


def tableau_parts(base: str = "recouvrements"):
    """Tableau de l'annexe : une ligne par rubrique, une colonne par exercice ; parts (%) et total (millions de F)."""
    import pandas as pd

    p = parts(base)
    cols = [c for c in RUBRIQUES if c in p.columns and p[c].abs().sum() > 0]
    t = pd.DataFrame({"Rubrique": [RUBRIQUES[c] + " (%)" for c in cols]
                      + ["Recettes fiscales recouvrées (millions de F)"]})
    for an in p.index:
        t[str(an)] = [round(float(p.loc[an, c]), 1) for c in cols] + [round(float(p.loc[an, "total_fiscal"]) / 1e6, 1)]
    return t


def patente_ca():
    """Série patentes et licences / chiffre d'affaires en exercice propre (millions de F), une ligne par exercice."""
    import pandas as pd

    d = pd.read_csv(PATENTE_CA)
    t = d.pivot_table(index="periode", columns="rubrique", values="valeur", aggfunc="sum") / 1e6
    t = t.reindex(columns=["patentes_licences", "chiffre_affaires"]).fillna(0.0)
    etab = d.pivot_table(index="periode", columns="rubrique", values="perimetre", aggfunc="first")
    return t, etab


def tableau_patente_ca():
    import pandas as pd

    t, etab = patente_ca()
    marque = lambda an, r: " *" if etab.get(r, {}).get(an) == "non_etabli" else ""  # noqa: E731
    return pd.DataFrame({
        "Exercice": [str(a) for a in t.index],
        "Patentes et licences, taxe additionnelle comprise (millions de F)":
            [f"{v:.1f}{marque(a, 'patentes_licences')}" for a, v in t["patentes_licences"].items()],
        "Taxe sur le chiffre d'affaires (millions de F)":
            [(f"{v:.1f}{marque(a, 'chiffre_affaires')}" if v else "—") for a, v in t["chiffre_affaires"].items()],
    })


def figure_patente_ca():
    """Barres empilées : patentes et licences (taxe additionnelle comprise) et chiffre d'affaires, 1925-1936."""
    import matplotlib.pyplot as plt

    t, _ = patente_ca()
    x = [str(a) for a in t.index]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar(x, t["patentes_licences"], color="#e08214", width=0.6,
           label="Patentes et licences (taxe additionnelle comprise jusqu'en 1932)")
    ax.bar(x, t["chiffre_affaires"], bottom=t["patentes_licences"], color="#542788", width=0.6,
           label="Taxe sur le chiffre d'affaires (à partir de 1933)")
    ax.set_ylabel("Recouvrements, exercice propre (millions de F courants)")
    ax.set_ylim(0, 80)
    ax.legend(loc="upper right", fontsize=8, frameon=False)
    ax.grid(True, axis="y", alpha=0.3)
    fig.tight_layout()
    return fig


def tableau_cogneau(exclus=("1926",)) -> str:
    """Tableau Markdown : part (%) du budget local du Sénégal dans l'agrégat AOF de Cogneau et al., par catégorie."""
    import pandas as pd

    r = pd.read_csv(COGNEAU, dtype={"exercice_senegal": str, "annee_aof": str})
    r = r[~r.exercice_senegal.isin(exclus)]
    piv = r.pivot_table(index=["exercice_senegal", "annee_aof"], columns="categorie", values="part_pct",
                        aggfunc="first")
    partiel = set(r.loc[r.note.fillna("") != "", "exercice_senegal"])
    tete = ["Exercice (Sénégal / AOF)"] + [CATEGORIES_COGNEAU[c] for c in CATEGORIES_COGNEAU]
    lignes = ["| " + " | ".join(tete) + " |", "|" + "---|" * len(tete)]
    for (sn, aof), v in piv.iterrows():
        cel = [f"{sn}{' †' if sn in partiel else ''} / {aof}"]
        for c in CATEGORIES_COGNEAU:
            x = v.get(c)
            cel.append("" if pd.isna(x) else f"{x:.1f}".replace(".", ","))
        lignes.append("| " + " | ".join(cel) + " |")
    return "\n".join(lignes)
