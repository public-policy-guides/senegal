"""Montant que le guide publie pour un dispositif, repris dans l'encadré « Dans les comptes »
(crochet `accounts_boxes.guide_amounts` de plan-macro.yml, lu par `ppg-accounts-boxes`).

Sont chiffrés, par les rapports d'exécution budgétaire du MFB (annexe 1, budget général de
l'État) : l'impôt sur le revenu (A1111), l'impôt sur les sociétés (A1112), la TVA (A11411), les
droits de douane (A1151) et les droits d'accises (A1142) ; voir `reperes_senegal.execution`. Les
droits d'enregistrement n'ont pas de ligne dans l'annexe 1 (le tableau 3 qui les isole commence en
2024, après l'année des comptes) : ils gardent, comme les autres dispositifs, « ne chiffre pas
encore ».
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
    "tva": ("tva", "ligne « impôts sur la valeur ajoutée »"),
    "droits-douane": ("douane", "ligne « droits de douane et autres droits à l'importation »"),
    "droits-accises": ("accises", "ligne « accises »"),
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
