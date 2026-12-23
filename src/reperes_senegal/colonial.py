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
