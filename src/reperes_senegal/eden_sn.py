"""Extraction des séries macro du Sénégal depuis BCEAO EDEN, via `ppg_core.regions.uemoa`.

    uv run reperes-sn-eden --serie sn.tofe_recettes --debut 2018 --fin 2022 -o corpus/tofe.csv
    uv run reperes-sn-eden --tableau 3 --debut 2010 --fin 2023
"""

from __future__ import annotations

import argparse
import csv
import sys

from ppg_core.regions.uemoa.connectors import eden

from . import pays


def extraire_serie(serie_id: str, debut: int, fin: int, freq: str = "A") -> list[list[str]]:
    """Extrait une série du catalogue (ex. 'sn.tofe_recettes') pour le Sénégal."""
    idtab = pays.TABLEAUX_EDEN[serie_id]
    return eden.extract_countries([pays.ISO], idtab=idtab, start=debut, end=fin, freq=freq)


def extraire_tableau(idtab: str, debut: int, fin: int, freq: str = "A") -> list[list[str]]:
    return eden.extract_countries([pays.ISO], idtab=idtab, start=debut, end=fin, freq=freq)


def main() -> None:
    p = argparse.ArgumentParser(description="Extraction EDEN pour le Sénégal (via ppg_core.regions.uemoa).")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--serie", choices=sorted(pays.TABLEAUX_EDEN), help="id de série du catalogue")
    g.add_argument("--tableau", help="idTab EDEN brut (3 PIB nominal, 2 TOFE…)")
    p.add_argument("--debut", type=int, required=True)
    p.add_argument("--fin", type=int, required=True)
    p.add_argument("--freq", default="A")
    p.add_argument("-o", "--sortie", help="fichier CSV (défaut : stdout)")
    a = p.parse_args()

    if a.serie:
        lignes = extraire_serie(a.serie, a.debut, a.fin, a.freq)
    else:
        lignes = extraire_tableau(a.tableau, a.debut, a.fin, a.freq)

    if not eden.has_data(lignes):
        sys.exit("Aucune donnée (EDEN volatile ? réessayer plus tard).")
    sortie = open(a.sortie, "w", newline="", encoding="utf-8") if a.sortie else sys.stdout  # noqa: SIM115
    csv.writer(sortie).writerows(lignes)
    if a.sortie:
        sortie.close()
        print(f"{len(lignes)} lignes écrites dans {a.sortie}", file=sys.stderr)


if __name__ == "__main__":
    main()
