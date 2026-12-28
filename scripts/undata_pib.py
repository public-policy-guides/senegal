"""Instantanés du PIB nominal du Sénégal tirés de UNdata (table 1.1, « Official Country Data »).

UNdata rediffuse les comptes que l'ANSD (et avant elle la Direction de la prévision et de la statistique) a
transmis à la Division de statistique des Nations unies, série par série, avec leur système de comptabilité
nationale. Pour le Sénégal, la table 1.1 (emplois du PIB, prix courants) contient quatre séries :

- série 20 (SCN 1968) : 1970-1980 ;
- série 30 (SCN 1968) : 1979-2000 ;
- série 100 (SCN 1993) : 1996-2014 (la série « base 1999 », que le guide n'avait pas pu lire ailleurs) ;
- série 1000 (SCN 2008) : 1999-2024, égale à la base 2014 de l'ANSD (`sn-pib-nominal`) à l'arrondi.

Années de base (colonne « Base Year » de la table 1.2) : 1977, 1987, 1999 et 2014. Le script écrit les trois
anciennes séries **brutes**, en valeur (table 1.1) et en volume (table 1.2), (chacune dans sa base, sans raccord) dans
`data/seriescache/`, et deux fichiers de contrôle dans `data/controles/` :

- `sn-pib-undata-controles.csv` : égalité série 1000 = ANSD base 2014, séries SCN 1968 face à EDEN, identité
  PIB = P.3 + P.5 + P.6 − P.7 par série et par année ;
- `sn-pib-undata-raccord.csv` : diagnostic du raccord par chevauchement (`ppg_core.splice`) selon deux bases de
  référence possibles (base 2021 ou base 2014) ; aucune série raccordée n'est publiée tant que ce choix n'est pas
  tranché (backlog-plan-comptes-nationaux.md).

Les pages UNdata sont lues dans le corpus régional (lecture seule) :
`${POLICY_GUIDES_SOURCES}/senegal/corpus/national-sources/undata/undata-sna-g101-c686-pNN.html`.

Lecture, contrôles et normalisation : module partagé `ppg_core.undata_pib` (ppg-core, repris du dépôt régional UEMOA 0.8.0, même sortie
octet par octet que l'ancienne version locale) ; seul le diagnostic de raccord (`ppg_core.splice`) reste ici.

    uv run python scripts/undata_pib.py [--dossier CHEMIN]
"""

from __future__ import annotations

import argparse
import csv
import os
from pathlib import Path

from ppg_core.splice import Segment, splice
from ppg_core.undata_pib import GDP, TOLERANCE, Egalite, Pays, read_cache, run, write_csv

RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / "data" / "seriescache"
CONTROLES = RACINE / "data" / "controles"
SOURCES = Path(os.environ.get("POLICY_GUIDES_SOURCES") or "~/data/policy-guides-sources").expanduser()
DEFAUT = SOURCES / "senegal" / "corpus" / "national-sources" / "undata"
URL = "https://data.un.org/Data.aspx?d=SNA&f=group_code%3a101%3bcountry_code%3a686"

# Années de base : colonne « Base Year » de la table 1.2 (20 : 1977, 30 : 1987, 100 : 1999, 1000 : 2014).
SN = Pays(
    686, "sn", {"20": "SCN 1968", "30": "SCN 1968", "100": "SCN 1993", "1000": "SCN 2008"},
    {"20": ("sn-pib-nominal-undata-scn68-s20", "SCN 1968, base 1977 (série UNdata 20)"),
     "30": ("sn-pib-nominal-undata-scn68-s30", "SCN 1968, base 1987 (série UNdata 30)"),
     "100": ("sn-pib-nominal-undata-scn93", "SCN 1993, base 1999 (série UNdata 100)")},
    "UNdata, National Accounts Official Country Data, table 1.1, Sénégal, série {s} ({sna}), capture du 2026-12-26",
    volume={"20": ("sn-pib-volume-undata-scn68-s20", "SCN 1968, prix de 1977 (série UNdata 20)"),
            "30": ("sn-pib-volume-undata-scn68-s30", "SCN 1968, prix de 1987 (série UNdata 30)"),
            "100": ("sn-pib-volume-undata-scn93", "SCN 1993, prix de 1999 (série UNdata 100)")},
    source_volume=("UNdata, National Accounts Official Country Data, table 1.2, Sénégal, série {s} ({sna}), "
                   "capture du 2026-12-26"),
    equalities=(
        Egalite("serie 1000 = ANSD base 2014", "1000", "sn-pib-nominal"),
        # 2022-2023 : millésime UNdata autre que l'édition ANSD de déc. 2024 (écart ≤ 0,02 %)
        Egalite("volume serie 1000 = ANSD base 2014", "1000", "sn-pib-volume", group=102,
                tolerance=lambda y, r: TOLERANCE if y < 2022 else max(TOLERANCE, 0.0002 * r)),
        *(Egalite("SCN 1968 face a EDEN avant 1990", s, "sn-pib-nominal-eden-long",
                  years=lambda y: y < 1990, tolerance=lambda y, r: max(TOLERANCE, 0.01 * r)) for s in ("20", "30"))),
    # PIB de normalisation (Q87 a, 26/12) : base officielle la plus récente qui couvre l'année, sans coefficient.
    normalisation=(("sn-pib-nominal-base2021", "2021"), ("sn-pib-nominal", "2014"),
                   ("sn-pib-nominal-undata-scn93", "1999"), ("sn-pib-nominal-undata-scn68-s30", "1987"),
                   ("sn-pib-nominal-undata-scn68-s20", "1977")))


def raccord(ag: dict) -> None:
    """Diagnostic du raccord par chevauchement (non publié) : `sn-pib-undata-raccord.csv`."""
    anciennes = [Segment(f"undata-{s}", SN.nominal[s][1], ag[(s, GDP)]) for s in ("100", "30", "20")]
    b14 = Segment("ansd-base2014", "base 2014 (ANSD)", read_cache(CACHE, "sn-pib-nominal"))
    b21 = Segment("ansd-base2021", "base 2021 (ANSD)", read_cache(CACHE, "sn-pib-nominal-base2021"))
    diag = []
    for option, segs in (("reference base 2021", [b21, b14, *anciennes]),
                         ("reference base 2014", [b14, *anciennes])):
        for ancre in ("earliest", "mean"):
            _, ds = splice(segs, anchor=ancre)
            for d in ds:
                diag.append({"option": option, "ancre": ancre, "segment": d.segment_id, "statut": d.status,
                             "annees_communes": f"{min(d.common_years)}-{max(d.common_years)}" if d.common_years else "",
                             "coefficient": f"{d.coefficient:.5f}" if d.coefficient else "",
                             "ratio_min": f"{d.ratio_min:.5f}" if d.ratio_min else "",
                             "ratio_max": f"{d.ratio_max:.5f}" if d.ratio_max else "",
                             "ecart_max_pct": f"{d.max_dev_pct:.2f}" if d.max_dev_pct is not None else ""})
    write_csv(CONTROLES / "sn-pib-undata-raccord.csv", diag,
              ["option", "ancre", "segment", "statut", "annees_communes", "coefficient", "ratio_min", "ratio_max",
               "ecart_max_pct"])
    print(f"raccord : {len(diag)} lignes de diagnostic (aucune série raccordée écrite)")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dossier", type=Path, default=DEFAUT)
    a = ap.parse_args(argv)
    res = run(SN, a.dossier, CACHE, CONTROLES)
    raccord(res.tables[101])
    return 1 if any(r["controle"] != "PIB = P.3 + P.5 + P.6 - P.7" for r in res.gaps) else 0


if __name__ == "__main__":
    raise SystemExit(main())
