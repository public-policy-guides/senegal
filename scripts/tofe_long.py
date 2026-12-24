"""TOFE du Sénégal 1962-1997 (BCEAO, via DBnomics) : recettes fiscales, impôts sur le commerce extérieur, impôts directs.

Comble la période de l'indépendance au Code général des impôts de 1992 dans le volume fiscalité. Valeurs lues (miroir
DBnomics du TOFE BCEAO, en milliards de FCFA courants), jamais calculées ; la catégorie « autres impôts » (impôts
indirects intérieurs) est un calcul fait à l'affichage (`reperes_senegal.tofe_long`).

Fenêtre 1962-1997 : après 1997, les lignes fines du miroir sont manquantes (1998-1999) ou nulles (2001-2006,
2014 et après), et leur somme dépasse les recettes fiscales en 2011-2013 : non retenues.

Usage : uv run scripts/tofe_long.py  (réseau requis ; réécrit les trois instantanés).
"""
from __future__ import annotations

from pathlib import Path

from ppg_core import cache
from ppg_core.connecteurs.dbnomics import ConnecteurDBnomics

RACINE = Path(__file__).resolve().parents[1]
DOSSIER = RACINE / "data" / "seriescache"
DEBUT, FIN = 1962, 1997
SERIES = {
    "sn-tofe-long-recettes-fiscales": ("KKKFP1004A0AP", "Recettes fiscales"),
    "sn-tofe-long-commerce-exterieur": ("KKKFP1009A0AP", "Impôts sur le commerce extérieur"),
    "sn-tofe-long-impots-directs": ("KKKFP1014A0AP", "Impôts directs"),
}


def main() -> None:
    con = ConnecteurDBnomics("BCEAO", "TOFE")
    for sid, (code, libelle) in SERIES.items():
        s = con.extraire(code, DEBUT, FIN)
        mill = (s.millesime or "")[:10]
        lignes = [{"periode": o.periode, "valeur": f"{o.valeur:g}", "base": "",
                   "source": f"BCEAO, TOFE via DBnomics ({code}, {libelle}, indexé le {mill})"}
                  for o in s.observations]
        cache.ecrire(sid, lignes, DOSSIER)
        print(f"{sid} : {len(lignes)} années ({lignes[0]['periode']}-{lignes[-1]['periode']}), millésime {mill}")


if __name__ == "__main__":
    main()
