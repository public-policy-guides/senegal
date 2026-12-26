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
`${POLICY_GUIDES_SOURCES}/west-africa/corpus/senegal/undata/undata-sna-g101-c686-pNN.html`.

    uv run python scripts/undata_pib.py [--dossier CHEMIN]
"""

from __future__ import annotations

import argparse
import csv
import os
from pathlib import Path

from ppg_core.splice import Segment, splice
from ppg_core.undata_sna import tidy

RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / "data" / "seriescache"
CONTROLES = RACINE / "data" / "controles"
SOURCES = Path(os.environ.get("POLICY_GUIDES_SOURCES") or "~/data/policy-guides-sources").expanduser()
DEFAUT = SOURCES / "west-africa" / "corpus" / "senegal" / "undata"
URL = "https://data.un.org/Data.aspx?d=SNA&f=group_code%3a101%3bcountry_code%3a686"
SOURCE = "UNdata, National Accounts Official Country Data, table 1.1, Sénégal, série {s} ({sna}), capture du 2026-12-26"

# série UNdata -> (fichier, libellé de base)
# Années de base : colonne « Base Year » de la table 1.2 (20 : 1977, 30 : 1987, 100 : 1999, 1000 : 2014).
ANCIENNES = {
    "20": ("sn-pib-nominal-undata-scn68-s20", "SCN 1968, base 1977 (série UNdata 20)"),
    "30": ("sn-pib-nominal-undata-scn68-s30", "SCN 1968, base 1987 (série UNdata 30)"),
    "100": ("sn-pib-nominal-undata-scn93", "SCN 1993, base 1999 (série UNdata 100)"),
}
VOLUMES = {
    "20": ("sn-pib-volume-undata-scn68-s20", "SCN 1968, prix de 1977 (série UNdata 20)"),
    "30": ("sn-pib-volume-undata-scn68-s30", "SCN 1968, prix de 1987 (série UNdata 30)"),
    "100": ("sn-pib-volume-undata-scn93", "SCN 1993, prix de 1999 (série UNdata 100)"),
}
SOURCE_VOL = ("UNdata, National Accounts Official Country Data, table 1.2, Sénégal, série {s} ({sna}), "
              "capture du 2026-12-26")
TOLERANCE = 0.15  # milliards : arrondi au dixième des deux côtés, plus marge


def _lire_cache(nom: str) -> dict[int, float]:
    with open(CACHE / f"{nom}.csv", encoding="utf-8") as f:
        return {int(r["periode"]): float(r["valeur"]) for r in csv.DictReader(f)}


def _ecrire(chemin: Path, lignes: list[dict], champs: list[str]) -> None:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    with open(chemin, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=champs, lineterminator="\n")
        w.writeheader()
        w.writerows(lignes)


def agregats(dossier: Path, groupe: int = 101) -> dict[tuple[str, str], dict[int, float]]:
    """{(série, code SCN): {année: milliards FCFA}} pour la table 1.1 (101) ou 1.2 (102)."""
    out: dict[tuple[str, str], dict[int, float]] = {}
    for r in tidy(dossier, groupe, 686):
        if r["value"] is None or r["currency"] != "CFA franc":
            continue
        if r["code"] == "P.3" and r["item"] != "Final consumption expenditure":
            continue  # P.3 désigne aussi ses composantes (ménages, ISBLSM, administrations)
        out.setdefault((r["series"], r["code"]), {})[int(r["year"])] = r["value"] / 1e9
    return out


# (fichier du cache, base) par ordre de priorité : la base la plus récente d'abord.
NORMALISATION = [("sn-pib-nominal-base2021", "2021"), ("sn-pib-nominal", "2014"),
                 ("sn-pib-nominal-undata-scn93", "1999"), ("sn-pib-nominal-undata-scn68-s30", "1987"),
                 ("sn-pib-nominal-undata-scn68-s20", "1977")]


def normalisation() -> None:
    """Écrit `sn-pib-nominal-normalisation` (base officielle la plus récente pour chaque année)."""
    lignes: dict[int, dict] = {}
    for nom, base in NORMALISATION:
        with open(CACHE / f"{nom}.csv", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                y = int(r["periode"])
                if y not in lignes:
                    lignes[y] = {"periode": y, "valeur": r["valeur"], "base": base, "source": r["source"]}
    _ecrire(CACHE / "sn-pib-nominal-normalisation.csv", [lignes[y] for y in sorted(lignes)],
            ["periode", "valeur", "base", "source"])
    bornes: dict[str, list[int]] = {}
    for y in sorted(lignes):
        bornes.setdefault(lignes[y]["base"], []).append(y)
    print("sn-pib-nominal-normalisation : " + " ; ".join(f"base {b} {min(a)}-{max(a)}" for b, a in bornes.items()))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dossier", type=Path, default=DEFAUT)
    a = ap.parse_args(argv)
    ag = agregats(a.dossier)
    sna = {"20": "SCN 1968", "30": "SCN 1968", "100": "SCN 1993", "1000": "SCN 2008"}

    # 1. séries brutes
    for s, (nom, base) in ANCIENNES.items():
        pib = ag[(s, "B.1*g")]
        _ecrire(CACHE / f"{nom}.csv",
                [{"periode": y, "valeur": f"{v:.1f}", "base": base, "source": SOURCE.format(s=s, sna=sna[s])}
                 for y, v in sorted(pib.items())],
                ["periode", "valeur", "base", "source"])
        print(f"{nom}: {min(pib)}-{max(pib)}")
    vol = agregats(a.dossier, 102)
    for s, (nom, base) in VOLUMES.items():
        pib = vol[(s, "B.1*g")]
        _ecrire(CACHE / f"{nom}.csv",
                [{"periode": y, "valeur": f"{v:.1f}", "base": base, "source": SOURCE_VOL.format(s=s, sna=sna[s])}
                 for y, v in sorted(pib.items())],
                ["periode", "valeur", "base", "source"])
        print(f"{nom}: {min(pib)}-{max(pib)}")

    # 2. contrôles
    ansd14 = _lire_cache("sn-pib-nominal")
    eden = _lire_cache("sn-pib-nominal-eden-long")
    ctl = []
    for y, v in sorted(ag[("1000", "B.1*g")].items()):
        if y in ansd14:
            e = v - ansd14[y]
            ctl.append({"controle": "serie 1000 = ANSD base 2014", "serie": "1000", "annee": y,
                        "valeur": f"{v:.1f}", "reference": f"{ansd14[y]:.1f}", "ecart": f"{e:.1f}",
                        "statut": "ok" if abs(e) <= TOLERANCE else "ecart"})
    vol14 = _lire_cache("sn-pib-volume")
    for y, v in sorted(vol[("1000", "B.1*g")].items()):
        if y in vol14:
            e = v - vol14[y]
            # 2022-2023 : millésime UNdata autre que l'édition ANSD de déc. 2024 (écart ≤ 0,02 %)
            ok = abs(e) <= TOLERANCE or (y >= 2022 and abs(e) <= 0.0002 * vol14[y])
            ctl.append({"controle": "volume serie 1000 = ANSD base 2014", "serie": "1000", "annee": y,
                        "valeur": f"{v:.1f}", "reference": f"{vol14[y]:.1f}", "ecart": f"{e:.1f}",
                        "statut": "ok" if ok else "ecart"})
    for s in ("20", "30"):
        for y, v in sorted(ag[(s, "B.1*g")].items()):
            if y in eden and y < 1990:
                e = v - eden[y]
                ctl.append({"controle": "SCN 1968 face a EDEN avant 1990", "serie": s, "annee": y,
                            "valeur": f"{v:.1f}", "reference": f"{eden[y]:.1f}", "ecart": f"{e:.1f}",
                            "statut": "ok" if abs(e) <= max(TOLERANCE, 0.01 * eden[y]) else "ecart"})
    for s in sna:
        pib = ag[(s, "B.1*g")]
        for y, v in sorted(pib.items()):
            try:
                somme = ag[(s, "P.3")][y] + ag[(s, "P.5")][y] + ag[(s, "P.6")][y] - ag[(s, "P.7")][y]
            except KeyError:
                continue
            e = v - somme
            ctl.append({"controle": "PIB = P.3 + P.5 + P.6 - P.7", "serie": s, "annee": y,
                        "valeur": f"{v:.1f}", "reference": f"{somme:.1f}", "ecart": f"{e:.1f}",
                        "statut": "ok" if abs(e) <= max(TOLERANCE, 0.001 * v) else "ecart"})
    _ecrire(CONTROLES / "sn-pib-undata-controles.csv", ctl,
            ["controle", "serie", "annee", "valeur", "reference", "ecart", "statut"])
    n_ecart = sum(r["statut"] == "ecart" for r in ctl)
    print(f"contrôles : {len(ctl)} lignes, {n_ecart} écarts")

    # 3. diagnostic du raccord (non publié)
    anciennes = [Segment(f"undata-{s}", ANCIENNES[s][1], ag[(s, "B.1*g")]) for s in ("100", "30", "20")]
    b14 = Segment("ansd-base2014", "base 2014 (ANSD)", ansd14)
    b21 = Segment("ansd-base2021", "base 2021 (ANSD)", _lire_cache("sn-pib-nominal-base2021"))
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
    _ecrire(CONTROLES / "sn-pib-undata-raccord.csv", diag,
            ["option", "ancre", "segment", "statut", "annees_communes", "coefficient", "ratio_min", "ratio_max",
             "ecart_max_pct"])
    print(f"raccord : {len(diag)} lignes de diagnostic (aucune série raccordée écrite)")

    # 4. PIB de normalisation par période (décision Q87 a, 26/12) : chaque année prend la base officielle la plus
    # récente qui la couvre, sans coefficient ; la colonne base porte la rupture.
    normalisation()
    return 1 if n_ecart and any(r["controle"] != "PIB = P.3 + P.5 + P.6 - P.7" and r["statut"] == "ecart"
                                for r in ctl) else 0


if __name__ == "__main__":
    raise SystemExit(main())
