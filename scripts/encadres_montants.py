"""Montant que le guide publie pour un dispositif, repris dans l'encadré « Dans les comptes »
(crochet `accounts_boxes.guide_amounts` de plan-macro.yml, lu par `ppg-accounts-boxes`).

Seuls l'impôt sur le revenu et l'impôt sur les sociétés sont chiffrés, par les rapports
d'exécution budgétaire du MFB (annexe 1, lignes A1111 et A1112, budget général de l'État) :
voir `reperes_senegal.execution`. Les autres dispositifs gardent « ne chiffre pas encore ».
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from reperes_senegal import execution  # noqa: E402

# ref d'encadré -> (poste de l'annexe 1, libellé de la ligne)
POSTES = {
    "impot-revenu": ("ir_personnes_physiques", "ligne « à la charge des personnes physiques »"),
    "impot-societes": ("is", "ligne « impôts sur les sociétés et autres entreprises »"),
}


def _millions(v_md: float) -> str:
    return f"{round(v_md * 1000):,}".replace(",", "\u202f")


def guide_amount(ref: str, year: int) -> str | None:
    if ref not in POSTES:
        return None
    poste, lib = POSTES[ref]
    r = execution.lire("msfp_annexe").get((poste, year))
    if r is None:
        return None
    return (f"{_millions(float(r['valeur_md']))} millions de francs CFA en {year} "
            f"(budget général de l'État, {lib})")
