"""Recettes fiscales par impôt de l'État du Sénégal, lues dans les rapports d'exécution budgétaire (pdftotext -layout).

Quatre sources, trois nomenclatures qui ne se mélangent jamais :
  msfp_annexe    : « Annexe 1 » des rapports trimestriels 2022-T4 (2021 et 2022, en F CFA) et 2024-T4 (2024, en Md) ;
  administrative : « Tableau 3 : Situation de mobilisation des recettes » du rapport 2025-T4 (2025 et 2024, en Md) ;
  plr            : « ANNEXE I : SITUATION D'EXECUTION DES RECETTES DU BUDGET GENERAL » du projet de loi de règlement 2021
                   (recouvrements 2021 ; les prévisions ne sont pas versées).

Valeurs lues, jamais calculées. Pages repérées par leur titre. Tout libellé sans entrée dans
data/execution-recettes-libelles.csv fait échouer le script ; toute entrée non utilisée aussi.
Sorties : table longue data/seriescache/sn-execution-recettes-detail.csv, séries sn-execution-<nomenclature>-<poste>.csv,
contrôles data/controles/sn-execution-recettes-controles.csv (tous) et bilan imprimé.

Tolérance : demi-unité du dernier chiffre imprimé par valeur en jeu (arrondi de la publication).
Un « - » imprimé = case imprimée sans montant : valeur_md vide, comptée 0 dans les contrôles.

Usage : uv run scripts/execution_recettes.py   (PDF sous ${POLICY_GUIDES_SOURCES} ou ~/data/policy-guides-sources)
"""
from __future__ import annotations

import csv
import os
import re
import subprocess
import unicodedata
import sys
from collections import Counter
from decimal import Decimal
from pathlib import Path

from ppg_core import cache

RACINE = Path(__file__).resolve().parents[1]
SERIES = RACINE / "data" / "seriescache"
CONTROLES = RACINE / "data" / "controles"
LIBELLES = RACINE / "data" / "execution-recettes-libelles.csv"
DETAIL = "sn-execution-recettes-detail"


def dossier_pdf() -> Path:
    base = os.environ.get("POLICY_GUIDES_SOURCES") or str(Path.home() / "data" / "policy-guides-sources")
    return Path(os.path.expanduser(os.path.expandvars(base))) / "west-africa" / "corpus" / "senegal"


DOCS = {
    "2022-T4": "sn-rapport-execution-budget-2022-t4-ia20231119.pdf",
    "2024-T4": "sn-rapport-execution-budget-2024-t4.pdf",
    "2025-T4": "sn-rapport-execution-budget-2025-t4.pdf",
    "PLR-2021": "sn-plr-2021.pdf",
}
TITRES = {
    "2022-T4": r"^\s*Annexe 1 : Situation d\S+taill\S+e d\S+ex\S+cution des recettes internes",
    "2024-T4": r"^\s*Annexe 1 : Situation d\S+taill\S+e d\S+ex\S+cution des recettes internes",
    "2025-T4": r"^\s*Tableau 3 : Situation de mobilisation des recettes",
    "PLR-2021": r"^\s*071 RECETTES FISCALES\s*$",
}
POSTES_SERIES = {  # nomenclature -> postes versés en série seriescache
    "msfp_annexe": ["recettes_fiscales", "is", "ir_personnes_physiques", "tva", "accises", "douane", "patrimoine"],
    "administrative": ["recettes_fiscales", "is", "ir", "tva_import", "tva_interieure_hors_petrole",
                       "tva_interieure_petrole", "droits_de_porte", "enregistrement_timbre", "enregistrement", "timbre"],
    "plr": ["recettes_fiscales", "impots_revenu_benefices", "biens_services_interieurs", "douane", "enregistrement",
            "patrimoine"],
}
NUM = re.compile(r"^(-?\d[\d ]*(,\d+)?%?|-|\.)$")


def texte(millesime: str) -> str:
    pdf = dossier_pdf() / DOCS[millesime]
    out = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    return unicodedata.normalize("NFC", out)


def cle_norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.strip()).lower()


def lire_valeur(tok: str):
    """-> (valeur Decimal | None, nb de décimales imprimées)"""
    t = tok.strip().replace("\u00a0", " ")
    if t in ("-", "."):
        return None, 0
    t = t.replace(" ", "").replace(",", ".")
    return Decimal(t), (len(t.split(".")[1]) if "." in t else 0)


def trouver_page(txt: str, millesime: str):
    m = [x for x in re.finditer(TITRES[millesime], txt, re.M)]
    if len(m) != 1:
        sys.exit(f"{millesime} : {len(m)} titres trouvés (attendu 1)")
    # Premier caractère visible du titre : le `^\s*` du motif peut avaler le saut de page (\f) précédent.
    deb = m[0].start() + len(m[0].group()) - len(m[0].group().lstrip())
    page_pdf = txt.count("\f", 0, deb) + 1
    page = txt.split("\f")[page_pdf - 1]
    imp = re.search(r"Page (\d+) sur \d+", page) or re.search(r"^\s*(\d{1,3})\s*$", page, re.M)
    return deb, page_pdf, (imp.group(1) if imp else "")


def lignes_msfp(bloc: str, nb_val: int):
    """Annexe 1 : lignes (code, libellé imprimé, [valeurs imprimées], recollé?) de A11 à A116."""
    res, pend, vu = [], None, False
    for ln in bloc.splitlines():
        if not ln.strip():
            continue
        parts = [p for p in re.split(r"\s{2,}", ln.strip()) if p]
        nums = [p for p in parts if NUM.match(p)]
        lab = " ".join(p for p in parts if not NUM.match(p))
        mc = re.match(r"^(A1\d*)\s+(.*)$", lab)
        if not vu:
            if mc and mc.group(1) == "A11":
                vu = True
            else:
                continue
        if mc and mc.group(1) == "A13":
            break
        if mc:
            if len(nums) == nb_val:
                res.append([mc.group(1), mc.group(2), nums, False])
                pend = None
            elif not nums:
                pend = [mc.group(1), mc.group(2)]
            else:
                sys.exit(f"msfp : {len(nums)} valeurs : {ln[:80]}")
        elif pend and len(nums) == nb_val:
            res.append([pend[0], (pend[1] + " " + lab).strip(), nums, True])
            pend = None
        elif pend:
            pend[1] += " " + lab
        elif res and lab and not nums:
            res[-1][1] += " " + lab
            res[-1][3] = True
        else:
            sys.exit(f"msfp : ligne non interprétée : {ln[:80]}")
    return res


def lignes_admin(bloc: str):
    res, vu = [], False
    for ln in bloc.splitlines():
        if not ln.strip():
            continue
        parts = [p for p in re.split(r"\s{2,}", ln.strip()) if p]
        if not vu:
            if parts[0] == "RECETTES FISCALES":
                vu = True
            else:
                continue
        lab, nums = parts[0], parts[1:]
        if len(nums) != 6 or not all(NUM.match(n) for n in nums):
            sys.exit(f"admin : ligne non interprétée ({len(nums)} cellules) : {ln[:80]}")
        res.append([lab, lab, [nums[3], nums[1]], False, nums])  # [réal. 2024, réal. 2025]
        if lab == "Autres recettes fiscales":
            break
    return res


def lignes_plr(bloc: str):
    res = []
    for ln in bloc.splitlines():
        if not ln.strip():
            continue
        m = re.match(r"^(.*?\S)\s{2,}([\d ]+)\s{2,}([\d ]+)\s*$", ln)
        if m:
            res.append([m.group(1), m.group(1), [m.group(3).strip()], False])
        if ln.startswith("071 TOTAL RECETTES FISCALES"):
            break
    return res


def charger_libelles():
    with open(LIBELLES, newline="", encoding="utf-8") as f:
        return {(r["nomenclature"], r["cle"]): r for r in csv.DictReader(f)}


def construire():
    lib = charger_libelles()
    utilisees, out, pages = set(), [], {}
    spec = [
        ("2022-T4", "msfp_annexe", "F CFA", [("2021", 0), ("2022", 1)]),
        ("2024-T4", "msfp_annexe", "Md", [("2024", 1)]),
        ("2025-T4", "administrative", "Md", [("2024", 0), ("2025", 1)]),
        ("PLR-2021", "plr", "F CFA", [("2021", 0)]),
    ]
    for mill, nomen, unite, cols in spec:
        txt = texte(mill)
        deb, ppdf, pimp = trouver_page(txt, mill)
        pages[mill] = (ppdf, pimp)
        bloc = txt[deb:]
        if nomen == "msfp_annexe":
            lignes = lignes_msfp(bloc, 2)
        elif nomen == "administrative":
            lignes = lignes_admin(bloc)
        else:
            lignes = lignes_plr(bloc)
        for code_ou_lab, lab, vals, recolle, *_ in lignes:
            cle = code_ou_lab if nomen == "msfp_annexe" else cle_norm(code_ou_lab)
            ent = lib.get((nomen, cle))
            if ent is None:
                sys.exit(f"libellé non mappé : {nomen} {cle!r}")
            utilisees.add((nomen, cle))
            for periode, i in cols:
                brut = vals[i if nomen != "plr" else 0]
                v, dec = lire_valeur(brut)
                md = "" if v is None else (v / Decimal(10**9) if unite == "F CFA" else v)
                out.append({
                    "periode": periode, "valeur_md": "" if v is None else format(md.normalize(), "f"),
                    "valeur_imprimee": brut.strip(), "unite_imprimee": unite, "decimales": dec,
                    "nomenclature": nomen, "code": cle if nomen == "msfp_annexe" else "",
                    "libelle_imprime": re.sub(r"\s+", " ", lab), "poste": ent["poste"], "document": DOCS[mill],
                    "page_pdf": ppdf, "page_imprimee": pimp, "millesime": mill,
                    "statut": "corrige_couche_texte" if recolle else "lu",
                })
    orph = set(lib) - utilisees
    if orph:
        sys.exit(f"entrées de libellés orphelines : {sorted(orph)}")
    return out


# (nomenclature, parent, [enfants]) ; parent absent d'un millésime -> contrôle sauté
CONTROLES_DEF = {
    "msfp_annexe": [
        ("recettes_fiscales", ["impots_revenu_benefices", "impots_salaires", "patrimoine", "biens_services", "commerce_exterieur", "autres_recettes_fiscales"]),
        ("impots_revenu_benefices", ["ir_personnes_physiques", "is", "impots_revenu_non_ventilables"]),
        ("patrimoine", ["successions_donations", "transactions_financieres_capital"]),
        ("biens_services", ["biens_services_generaux", "accises", "taxes_services_determines", "taxes_utilisation_biens"]),
        ("biens_services_generaux", ["tva", "impots_chiffre_affaires"]),
        ("taxes_utilisation_biens", ["taxes_vehicules", "taxes_utilisation_autres"]),
        ("commerce_exterieur", ["douane", "taxes_exportation"]),
    ],
    "administrative": [
        ("recettes_fiscales", ["impots_directs", "impots_indirects_hors_fsipp", "enregistrement_timbre", "fsipp", "autres_recettes_fiscales"]),
        ("impots_directs", ["is", "ir", "cfce", "irvm_ircm", "plus_value_immobiliere"]),
        ("impots_indirects_hors_fsipp", ["taxes_biens_services", "droits_de_porte", "pse", "cosec", "promad"]),
        ("taxes_biens_services", ["tbs_interieurs", "tva_import"]),
        ("tbs_interieurs", ["tva_interieure_hors_petrole", "tva_interieure_petrole", "taf", "taxe_consommation_hors_petrole",
                            "taxe_specifique_petrole", "tavem", "taxe_assurances", "taxe_ciment", "csmc", "mesures_pres"]),
        ("tva_import", ["tva_import_hors_petrole", "tva_import_petrole"]),
        ("droits_de_porte", ["droit_porte_hors_petrole", "droit_porte_petrole"]),
        ("enregistrement_timbre", ["enregistrement", "timbre"]),
    ],
    "plr": [
        ("total_711_712", ["impots_revenu_benefices", "impots_salaires"]),
        ("impots_directs", ["impots_revenu_benefices", "impots_salaires", "patrimoine", "autres_impots_directs"]),
        ("impots_indirects", ["biens_services_interieurs", "enregistrement", "douane", "taxes_exportation", "autres_recettes_fiscales"]),
        ("recettes_fiscales", ["impots_directs", "impots_indirects"]),
    ],
}


def controler(detail):
    idx = {}
    for r in detail:
        idx[(r["nomenclature"], r["millesime"], r["periode"], r["poste"])] = r
    res = []
    cles = sorted({(r["nomenclature"], r["millesime"], r["periode"]) for r in detail})
    for nomen, mill, per in cles:
        for parent, enfants in CONTROLES_DEF[nomen]:
            p = idx.get((nomen, mill, per, parent))
            if p is None:
                continue
            manque = [e for e in enfants if (nomen, mill, per, e) not in idx]
            if manque:
                res.append(dict(nomenclature=nomen, millesime=mill, periode=per, parent=parent, enfants="+".join(enfants),
                                valeur_parent="", somme_enfants="", ecart="", tolerance="", statut=f"enfants_absents:{'+'.join(manque)}"))
                continue
            def v(r):
                return Decimal(r["valeur_md"]) if r["valeur_md"] else Decimal(0)
            somme = sum((v(idx[(nomen, mill, per, e)]) for e in enfants), Decimal(0))
            lignes = [p] + [idx[(nomen, mill, per, e)] for e in enfants]
            unite_md = {"F CFA": Decimal(1) / Decimal(10**9)}.get(p["unite_imprimee"], Decimal(1))
            # demi-unité du dernier chiffre imprimé, par valeur en jeu
            tol = sum((Decimal("0.5") * unite_md * Decimal(10) ** -int(r["decimales"]) for r in lignes), Decimal(0))
            ecart = v(p) - somme
            res.append(dict(nomenclature=nomen, millesime=mill, periode=per, parent=parent, enfants="+".join(enfants),
                            valeur_parent=format(v(p).normalize(), "f"), somme_enfants=format(somme.normalize(), "f"),
                            ecart=format(ecart.normalize(), "f"), tolerance=format(tol.normalize(), "f"),
                            statut="dans_arrondi" if abs(ecart) <= tol else "ecart"))
    return res


def exceptions():
    f = CONTROLES / "sn-execution-recettes-exceptions.csv"
    if not f.exists():
        return {}
    with open(f, newline="", encoding="utf-8") as fh:
        return {(r["nomenclature"], r["millesime"], r["periode"], r["parent"]): r for r in csv.DictReader(fh)}


def ecrire(nom, lignes, champs, dossier):
    dossier.mkdir(parents=True, exist_ok=True)
    with open(dossier / nom, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, champs)
        w.writeheader()
        w.writerows(lignes)


def main() -> None:
    detail = construire()
    detail.sort(key=lambda r: (r["nomenclature"], r["millesime"], r["periode"]))
    champs = ["periode", "valeur_md", "valeur_imprimee", "unite_imprimee", "decimales", "nomenclature", "code",
              "libelle_imprime", "poste", "document", "page_pdf", "page_imprimee", "millesime", "statut"]
    ecrire(DETAIL + ".csv", detail, champs, SERIES)
    ctr = controler(detail)
    exc = exceptions()
    for c in ctr:
        e = exc.get((c["nomenclature"], c["millesime"], c["periode"], c["parent"]))
        c["explication"] = e["explication"] if e and c["statut"] == "ecart" else ""
        if e and c["statut"] == "ecart":
            c["statut"] = e["classe"]
    ecrire("sn-execution-recettes-controles.csv", ctr,
           ["nomenclature", "millesime", "periode", "parent", "enfants", "valeur_parent", "somme_enfants", "ecart",
            "tolerance", "statut", "explication"], CONTROLES)
    # séries
    n_series = 0
    for nomen, postes in POSTES_SERIES.items():
        court = {"msfp_annexe": "msfp", "administrative": "admin", "plr": "plr"}[nomen]
        for poste in postes:
            lignes, vus = [], set()
            for r in detail:
                if r["nomenclature"] == nomen and r["poste"] == poste and r["valeur_md"]:
                    if r["periode"] in vus:
                        sys.exit(f"doublon {nomen} {poste} {r['periode']}")
                    vus.add(r["periode"])
                    lignes.append({"periode": r["periode"], "valeur": r["valeur_md"], "base": "",
                                   "source": f"{r['document']}, p. {r['page_imprimee']} imprimée (p. {r['page_pdf']} du fichier), "
                                             f"{r['millesime']}, nomenclature {nomen}, libellé « {r['libelle_imprime']} »"})
            if not lignes:
                sys.exit(f"série vide {nomen} {poste}")
            lignes.sort(key=lambda x: x["periode"])
            sid = f"sn-{'plr' if nomen == 'plr' else 'execution-' + court}-{poste.replace('_', '-')}"
            cache.ecrire(sid, lignes, SERIES)
            n_series += 1
    bilan = Counter(c["statut"] for c in ctr)
    print(f"lignes de la table longue : {len(detail)} ; corrigées (libellé recollé) : "
          f"{sum(r['statut'] != 'lu' for r in detail)} ; séries : {n_series}")
    print("contrôles : " + ", ".join(f"{k}={v}" for k, v in sorted(bilan.items())))


if __name__ == "__main__":
    main()
