#!/usr/bin/env python3
"""Inventaire thématique du corpus JO Sénégal par recherche plein-texte (étape 1 du pilote).

Interroge la table FTS5 du corpus local (`${POLICY_GUIDES_SOURCES}/senegal/corpus/official-gazettes/corpus_cache.db`) sur les thèmes
socio-fiscaux et écrit `sources/inventaire-jo-fts.md` : par thème, les fascicules (année, n°)
contenant le motif, avec un court extrait. Zéro réseau, zéro token — matière brute pour le
dépouillement ciblé (étape 2). Rejouable à volonté.
"""
from __future__ import annotations

import re
import os
import sqlite3
from pathlib import Path

DB = Path(os.environ.get("POLICY_GUIDES_SOURCES") or "~/data/policy-guides-sources").expanduser() / "senegal/corpus/official-gazettes/corpus_cache.db"
SORTIE = Path(__file__).resolve().parent.parent / "sources" / "inventaire-jo-fts.md"

THEMES: dict[str, list[str]] = {
    "IR / impôt sur le revenu": ['"impot sur le revenu"', '"bareme progressif"'],
    "Quotient familial / charge de famille": ['"charge de famille"', '"nombre de parts"'],
    "TVA": ['"taxe sur la valeur ajoutee"'],
    "Lois de finances": ['"loi de finances"'],
    "Code général des impôts": ['"code general des impots"'],
    "Douanes": ['"code des douanes"', '"tarif exterieur commun"'],
    "Salaire minimum (SMIG)": ['"salaire minimum"', "smig"],
    "Sécurité sociale (IPRES, CSS)": ["ipres", '"caisse de securite sociale"'],
}


def _nettoie(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def main() -> int:
    cnx = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    cur = cnx.cursor()
    total = cur.execute("SELECT COUNT(*) FROM textes_fts").fetchone()[0]
    lignes = ["# Inventaire thématique du corpus JO Sénégal (FTS)", "",
              f"Corpus indexé : **{total} fascicules** (texte natif). Engendré par",
              "`scripts/inventaire_fts.py` — matière pour le dépouillement ciblé ;",
              "rien ici n'est une affirmation publiable sans lecture du fascicule.", ""]
    for theme, motifs in THEMES.items():
        vus: dict[str, str] = {}
        for motif in motifs:
            q = """SELECT f.fascicule, snippet(textes_fts, 1, '«', '»', '…', 12)
                   FROM textes_fts f WHERE textes_fts MATCH ? ORDER BY f.fascicule"""
            for fasc, extrait in cur.execute(q, (motif,)):
                vus.setdefault(fasc, _nettoie(extrait))
        lignes += [f"## {theme} — {len(vus)} fascicules", ""]
        if not vus:
            lignes += ["(aucune occurrence)", ""]
            continue
        lignes += ["| Fascicule | Extrait |", "|---|---|"]
        for fasc in sorted(vus):
            lignes.append(f"| {fasc} | {vus[fasc][:140]} |")
        lignes.append("")
    SORTIE.parent.mkdir(exist_ok=True)
    SORTIE.write_text("\n".join(lignes) + "\n", encoding="utf-8")
    print(f"[inventaire-fts] {SORTIE.relative_to(SORTIE.parent.parent)} écrit "
          f"({sum(1 for l in lignes if l.startswith('|')) - 2 * len(THEMES)} entrées)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
