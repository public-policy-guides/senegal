"""TOFE révisé du ministère des Finances (MFB/MEPC), 2019-2024 : dépenses totales et prêts nets.

Source : « Sénégal : Développements économiques récents et Perspectives » (avril 2026), tableau 14
« Opérations Financières de l'Etat 2019 – 2031 », p. 56 du PDF, milliards FCFA. Le document est dans le corpus
régional (lecture seule) : `${POLICY_GUIDES_SOURCES}/senegal/corpus/national-sources/
sn-developpements-economiques-recents-2026-04.pdf`.

Pourquoi (décision de l'auteur Q119, 26/12) : la ligne D1 du tableau 2 d'EDEN (`sn-tofe-depenses`) mêle des
millésimes après 2018 (D1 ≠ D2 alors que les prêts nets sont nuls ; saut de +38 % en 2019) ; ce tableau du MFB
donne une série d'un seul millésime, cohérente en interne (recettes − dépenses = solde publié à ±1 près ; voir
`tests/test_mfb_tofe.py`). Elle ne se raccorde pas à l'ancien TOFE (rupture en 2019).

Seules les années réalisées sont gardées (2019-2024) ; 2025e (estimation), la LFI et les projections sont laissées.
Valeurs lues sur la page, jamais calculées.

    uv run python scripts/mfb_tofe.py
"""

from __future__ import annotations

import csv
import os
import re
import subprocess
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / "data" / "seriescache"
SOURCES = Path(os.environ.get("POLICY_GUIDES_SOURCES") or "~/data/policy-guides-sources").expanduser()
PDF = SOURCES / "senegal" / "corpus" / "national-sources" / "sn-developpements-economiques-recents-2026-04.pdf"
PAGE = 56
ANNEES = [str(a) for a in range(2019, 2025)]
LIGNES = {  # libellé imprimé -> série du cache
    "Total dépenses et Prêts nets": "sn-mfb-tofe-depenses",
    "Total recettes et dons": "sn-mfb-tofe-recettes",
    "Recettes Fiscales": "sn-mfb-recettes-fiscales",
}
SOURCE = ("MFB/MEPC, Sénégal : Développements économiques récents et Perspectives (avril 2026), tableau 14 "
          "« Opérations Financières de l'Etat 2019 – 2031 », p. 56 du PDF, ligne « {lib} »")
NOMBRE = re.compile(r"-?\d+(?:,\d+)?")


def lire_page(pdf: Path = PDF, page: int = PAGE) -> str:
    return subprocess.run(["pdftotext", "-layout", "-f", str(page), "-l", str(page), str(pdf), "-"],
                          capture_output=True, check=True, text=True).stdout


def extraire(texte: str) -> dict[str, dict[str, float]]:
    """{libellé: {année: valeur}} des lignes de `LIGNES`, années 2019-2024 (six premières colonnes)."""
    if "Tableau 14" not in texte:
        raise ValueError("titre « Tableau 14 » absent de la page : page décalée ?")
    entete = next(ln for ln in texte.splitlines() if re.search(r"\b2019\s+2020\s+2021", ln))
    if NOMBRE.findall(entete)[:6] != ANNEES:
        raise ValueError(f"en-tête inattendu : {entete.strip()}")
    out = {}
    for ln in texte.splitlines():
        for lib in LIGNES:
            if ln.strip().startswith(lib):
                vals = NOMBRE.findall(ln[len(ln) - len(ln.lstrip()) + len(lib):])[:6]
                out[lib] = {a: float(v.replace(",", ".")) for a, v in zip(ANNEES, vals, strict=True)}
    manque = set(LIGNES) - set(out)
    if manque:
        raise ValueError(f"lignes absentes : {sorted(manque)}")
    return out


def main() -> None:
    donnees = extraire(lire_page())
    for lib, sid in LIGNES.items():
        with open(CACHE / f"{sid}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["periode", "valeur", "base", "source"])
            for a in ANNEES:
                w.writerow([a, f"{donnees[lib][a]:g}", "", SOURCE.format(lib=lib)])
        print(f"{sid} : {len(ANNEES)} années")


if __name__ == "__main__":
    main()
