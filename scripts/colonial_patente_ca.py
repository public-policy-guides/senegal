# /// script
# requires-python = ">=3.11"
# ///
"""Série des patentes et licences (art. 3) et de la taxe sur le chiffre d'affaires (art. 5), 1925-1936, en
convention « exercice propre » (décision D3 du backlog période coloniale).

Entrées :
- `sources/transcriptions/colonial/senegal_patente_ca_1925_1936.csv` : recouvrements imprimés au tableau du compte
  définitif (total d'article TA, sinon la ligne unique), lus sur l'image ;
- `sources/transcriptions/colonial/senegal_patente_ca_perimetre.csv` : le tableau comprend-il les recouvrements sur
  exercices antérieurs ? (`oui` : 1927-1933 et 1936 pour l'art. 3, montant imprimé dans la narration ; `non` : 1934,
  1935 ; `non_etabli` : 1925 et l'art. 5).

Convention « exercice propre » : valeur = recouvrement imprimé − antérieurs imprimés quand le tableau les comprend
(`oui`) ; valeur = recouvrement imprimé sinon. Quand le périmètre n'est pas établi, la valeur est celle du tableau
et la colonne `perimetre` le dit. CALCUL (une soustraction de deux montants imprimés), pas une lecture.

Sortie : `data/seriescache/sn-colonial-patente-ca.csv` (francs courants de l'époque).
    uv run scripts/colonial_patente_ca.py
"""
import csv
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SAISIES = RACINE / "sources" / "transcriptions" / "colonial"
SERIE = SAISIES / "senegal_patente_ca_1925_1936.csv"
PERIMETRE = SAISIES / "senegal_patente_ca_perimetre.csv"
SORTIE = RACINE / "data" / "seriescache" / "sn-colonial-patente-ca.csv"
ARTICLES = {"3": "patentes_licences", "5": "chiffre_affaires"}
SOURCE = ("recouvrements du tableau du compte définitif (ark {ark}, vue {vue}) moins les recouvrements sur exercices "
          "antérieurs imprimés (senegal_patente_ca_perimetre.csv) ; calcul")


def lire(p):
    with p.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def imprimes():
    """(exercice, article) -> ligne du recouvrement imprimé (TA, sinon ligne unique de l'article)."""
    ta, lignes = {}, {}
    for r in lire(SERIE):
        if r["colonne"] != "recouvrements" or not r["montant_francs"] or r["article"] not in ARTICLES:
            continue
        k = (r["exercice"], r["article"])
        if r["niveau"] == "TA":
            ta[k] = r
        elif r["niveau"] == "L":
            lignes.setdefault(k, []).append(r)
    out = dict(ta)
    for k, ls in lignes.items():
        if k in out:
            continue
        if len(ls) != 1:
            sys.exit(f"{k} : plusieurs lignes sans total d'article")
        out[k] = ls[0]
    return out


def serie():
    per = {(p["exercice"], p["article"]): p for p in lire(PERIMETRE)}
    rows = []
    for (ex, art), r in sorted(imprimes().items()):
        brut = round(float(r["montant_francs"]), 2)
        p = per.get((ex, art))
        statut = p["anterieurs_inclus"] if p else "non_etabli"
        ant = round(float(p["montant_anterieurs_francs"]), 2) if p and statut == "oui" else 0.0
        rows.append(dict(periode=ex, valeur=f"{brut - ant:.2f}", base="recouvrements", rubrique=ARTICLES[art],
                         article=art, recouvrement_imprime=f"{brut:.2f}", anterieurs_retranches=f"{ant:.2f}",
                         perimetre=statut, statut_perimetre=p["statut"] if p else "",
                         source=SOURCE.format(ark=r["ark"], vue=r["vue"])))
    return rows


def main():
    rows = serie()
    SORTIE.parent.mkdir(parents=True, exist_ok=True)
    with SORTIE.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    n = sum(r["perimetre"] == "oui" for r in rows)
    ne = sum(r["perimetre"] == "non_etabli" for r in rows)
    print(f"{len(rows)} valeurs -> {SORTIE.relative_to(RACINE)} ; antérieurs retranchés : {n} ; "
          f"périmètre non établi : {ne}")


if __name__ == "__main__":
    main()
