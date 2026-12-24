"""Recettes fiscales du Sénégal 1962-1997 (TOFE BCEAO) : composition par grande catégorie.

Lit les instantanés `sn-tofe-long-*` (valeurs lues, milliards de FCFA courants, écrits par `scripts/tofe_long.py`).
« Autres impôts » = recettes fiscales − commerce extérieur − impôts directs : CALCUL (impôts indirects intérieurs
et impôts non classés). Les parts sont des calculs.
"""
from __future__ import annotations

from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
DOSSIER = RACINE / "data" / "seriescache"
SERIES = ("sn-tofe-long-recettes-fiscales", "sn-tofe-long-commerce-exterieur", "sn-tofe-long-impots-directs")
CATEGORIES = {
    "commerce_exterieur": ("Impôts sur le commerce extérieur", "#1f4e79"),
    "impots_directs": ("Impôts directs", "#b35806"),
    "autres": ("Autres impôts (indirects intérieurs, calcul)", "#bdbdbd"),
}
# Année signalée : impôts directs (102,5 Md) au-dessus du commerce extérieur et « autres » à 22,2 Md, entre 64,2
# (1992) et 125,0 (1994) : ventilation probablement atypique, non expliquée (montants tels que publiés).
SIGNALEES = ("1993",)  # première année civile (exercices juillet-juin jusqu'en 1991, 1991/92 sur douze mois ; S2 1992 sans point)


def donnees():
    """DataFrame indexé par année (str) : niveaux (Md FCFA) et parts (%) des trois catégories."""
    import pandas as pd
    from ppg_core import cache

    def s(sid):
        return {x["periode"]: float(x["valeur"]) for x in cache.lire(sid, DOSSIER)}

    fisc, com, dir_ = (s(x) for x in SERIES)
    d = pd.DataFrame({"recettes_fiscales": fisc, "commerce_exterieur": com, "impots_directs": dir_})
    d["autres"] = d.recettes_fiscales - d.commerce_exterieur - d.impots_directs
    for c in CATEGORIES:
        d[f"part_{c}"] = 100 * d[c] / d.recettes_fiscales
    return d


def tableau():
    import pandas as pd

    d = donnees()
    return pd.DataFrame({
        "Année": [f"{a}{' *' if a in SIGNALEES else ''}" for a in d.index],
        "Recettes fiscales (Md FCFA)": d.recettes_fiscales.round(1).values,
        "Commerce extérieur (Md FCFA)": d.commerce_exterieur.round(1).values,
        "Impôts directs (Md FCFA)": d.impots_directs.round(1).values,
        "Autres impôts, calcul (Md FCFA)": d.autres.round(1).values,
        "Part du commerce extérieur (%)": d.part_commerce_exterieur.round(1).values,
        "Part des impôts directs (%)": d.part_impots_directs.round(1).values,
    })


def figure():
    """Barres empilées à 100 % : part de chaque catégorie dans les recettes fiscales, 1962-1997."""
    import matplotlib.pyplot as plt

    d = donnees()
    x = [int(a) for a in d.index]
    fig, ax = plt.subplots(figsize=(9, 4.8))
    bas = [0.0] * len(d)
    for c, (lib, coul) in CATEGORIES.items():
        ax.bar(x, d[f"part_{c}"], bottom=bas, color=coul, label=lib, width=0.8)
        bas = [b + v for b, v in zip(bas, d[f"part_{c}"])]
    ax.set_ylabel("Part des recettes fiscales (%)")
    ax.set_ylim(0, 100)
    ax.set_xlim(x[0] - 0.7, x[-1] + 0.7)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=3, fontsize=8, frameon=False)
    fig.tight_layout()
    return fig
