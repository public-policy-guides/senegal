"""Recettes fiscales par impôt de l'État du Sénégal, lues dans les rapports d'exécution budgétaire et les projets de loi de règlement (pdftotext -layout).

Sources et nomenclatures qui ne se mélangent jamais :
  msfp_annexe    : « Annexe 1 » codée A11… des rapports trimestriels 2020-T4 (2019, 2020 ; Md à 3 décimales), 2022-T4 (2021, 2022 ;
                   F CFA), 2023-T4 (2022, 2023 ; F CFA) et 2024-T4 (2023 sous l'en-tête imprimé erroné « TRIM_3_2024 », puis 2024 ; Md) ;
  annexe_2019    : « Annexe 1 » du rapport 2019-T4 (présentation « dont… », 2018 et 2019 ; en-tête « millions », valeurs en milliards) ;
  administrative : « Tableau 3 : Situation de mobilisation des recettes » du rapport 2025-T4 (2025 et 2024, en Md) ;
  plr            : projets de loi de règlement 2017 à 2021, recouvrements, rubriques 711-719 (les prévisions ne sont pas versées).
                   2017-2019 et 2021 : « 071 RECETTES FISCALES » (une rubrique par code, libellés variables d'un document à l'autre) ;
                   2020 : totaux « TOTAL 0 71x » de l'Annexe I détaillée par compte (pas de ligne « 711+712 »).

Valeurs lues, jamais calculées. Pages repérées par leur titre. Tout libellé sans entrée dans
data/execution-recettes-libelles.csv fait échouer le script ; toute entrée non utilisée aussi.
Une période présente dans plusieurs rapports : une seule ligne `retenu=oui` (alimente les séries), les autres restent dans la
table longue et sont comparées (data/controles/sn-execution-recettes-comparaisons.csv).
Sorties : table longue data/seriescache/sn-execution-recettes-detail.csv, séries sn-execution-<nomenclature>-<poste>.csv,
contrôles data/controles/sn-execution-recettes-controles.csv (tous), comparaisons entre millésimes, bilan imprimé.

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
    return Path(os.path.expanduser(os.path.expandvars(base))) / "senegal" / "corpus" / "national-sources"


DOCS = {
    "2019-T4": "sn-rapport-execution-budget-2019-t4.pdf",
    "2020-T4": "sn-rapport-execution-budget-2020-t4-ia20210517.pdf",
    "2022-T4": "sn-rapport-execution-budget-2022-t4-ia20231119.pdf",
    "2023-T4": "sn-rapport-execution-budget-2023-t4.pdf",
    "2024-T4": "sn-rapport-execution-budget-2024-t4.pdf",
    "2025-T4": "sn-rapport-execution-budget-2025-t4.pdf",
    "PLR-2017": "sn-plr-2017.pdf",
    "PLR-2018": "sn-plr-2018.pdf",
    "PLR-2019": "sn-plr-2019.pdf",
    "PLR-2020": "sn-plr-2020.pdf",
    "PLR-2021": "sn-plr-2021.pdf",
}
_ANNEXE1 = r"^\s*Annexe 1 : Situation d\S+taill\S+e d\S+ex\S+cution des recettes internes"
_PLR_TAB = r"^\s*071 RECETTES FISCALES\s*$"
TITRES = {
    "2019-T4": r"^\s*Annexe 1 : Situation trimestrielle d\S+ex\S+cution des recettes budg\S+taires en cumul",
    "2020-T4": _ANNEXE1, "2022-T4": _ANNEXE1, "2023-T4": _ANNEXE1, "2024-T4": _ANNEXE1,
    "2025-T4": r"^\s*Tableau 3 : Situation de mobilisation des recettes",
    "PLR-2017": _PLR_TAB, "PLR-2018": _PLR_TAB, "PLR-2019": _PLR_TAB, "PLR-2021": _PLR_TAB,
    "PLR-2020": r"^\s*ANNEXE I : SITUATION D\S+EXECUTION DES RECETTES DU BUDGET GENERAL\s*$",
}
# Titres attendus : le tableau de 2023-T4 court sur deux pages, titre répété (A11-A116 sur la première).
ATTENDUS = {"2023-T4": 2}
# Période -> rapport dont la valeur alimente la série (msfp_annexe) ; les autres millésimes restent dans la table longue.
RETENU_MSFP = {"2019": "2020-T4", "2020": "2020-T4", "2021": "2022-T4", "2022": "2022-T4", "2023": "2023-T4", "2024": "2024-T4"}
REM_2019 = ("en-tête imprimé « en millions FCFA » mais valeurs en milliards (A11 2018 = 1 980,94 ; le TOFE donne 1 990,4)")
REM_2024_2023 = ("colonne imprimée « TRIM_3_2024 » : erreur d'en-tête, valeurs identiques à l'année 2023 de l'annexe 2023-T4 "
                 "(contrôle ligne à ligne : comparaisons.csv)")
POSTES_SERIES = {  # nomenclature -> postes versés en série seriescache
    "msfp_annexe": ["recettes_fiscales", "is", "ir_personnes_physiques", "tva", "accises", "douane", "patrimoine"],
    "annexe_2019": ["recettes_fiscales", "impots_revenu_benefices", "is", "ir_personnes_physiques", "ccap", "impots_salaires",
                    "patrimoine", "biens_services", "tva_interieure", "tva_importation", "fsipp", "commerce_exterieur",
                    "autres_recettes_fiscales"],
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


def page_de(txt: str, offset: int):
    """(page du fichier, numéro imprimé) de la page qui contient le caractère `offset`."""
    page_pdf = txt.count("\f", 0, offset) + 1
    page = txt.split("\f")[page_pdf - 1]
    imp = re.findall(r"Page (\d+) sur \d+", page)
    if imp:
        return page_pdf, imp[-1]
    # Dernier numéro isolé de la page : sur le fichier 2023-T4 un « 25 » invisible précède le « 28 » visible du pied de page.
    imp = re.findall(r"^\s*(\d{1,3})\s*$", page, re.M)
    return page_pdf, (imp[-1] if imp else "")


def trouver_page(txt: str, millesime: str):
    m = [x for x in re.finditer(TITRES[millesime], txt, re.M)]
    if len(m) != ATTENDUS.get(millesime, 1):
        sys.exit(f"{millesime} : {len(m)} titres trouvés (attendu {ATTENDUS.get(millesime, 1)})")
    # Premier caractère visible du titre : le `^\s*` du motif peut avaler le saut de page (\f) précédent.
    deb = m[0].start() + len(m[0].group()) - len(m[0].group().lstrip())
    page_pdf, imp = page_de(txt, deb)
    # Le pied « Page N sur M » d'un PLR est en bas de la page qui précède ou qui suit selon le document : voir la sonde.
    return deb, page_pdf, imp


def lignes_de(bloc: str, base: int = 0):
    """(décalage dans le texte, ligne) pour chaque ligne du bloc."""
    pos = base
    for ln in bloc.split("\n"):
        yield pos, ln
        pos += len(ln) + 1


def decouper(ln: str, nb_val: int, mode: str):
    """-> (libellé, [valeurs imprimées]). mode « ecarts » : cellules séparées par 2 espaces au moins ;
    mode « fin » : nb_val nombres décimaux sans séparateur de milliers en fin de ligne (une seule espace possible)."""
    if mode == "fin":
        m = re.match(r"^(.*?)((?:\s+(?:-?\d+,\d+|-)){%d})\s*$" % nb_val, ln.rstrip())
        if m:
            return m.group(1).strip(), m.group(2).split()
        return ln.strip(), []
    parts = [p for p in re.split(r"\s{2,}", ln.strip()) if p]
    return " ".join(p for p in parts if not NUM.match(p)), [p for p in parts if NUM.match(p)]


def lignes_msfp(bloc: str, nb_val: int, mode: str = "ecarts"):
    """Annexe 1 : lignes (code, libellé imprimé, [valeurs imprimées], recollé?) de A11 à A116."""
    res, pend, vu = [], None, False
    for ln in bloc.splitlines():
        if not ln.strip():
            continue
        lab, nums = decouper(ln, nb_val, mode)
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


def lignes_annexe2019(bloc: str):
    """Annexe 1 du rapport 2019-T4 : A11…A116 et lignes « dont » ; 5 colonnes (T4_2018, T1..T4_2019). Clé = code ou libellé."""
    res, vu = [], False
    for ln in bloc.splitlines():
        if not ln.strip():
            continue
        lab, nums = decouper(ln, 5, "ecarts")
        mc = re.match(r"^(A1\d*)\s+(.*)$", lab)
        if not vu:
            if mc and mc.group(1) == "A11":
                vu = True
            else:
                continue
        if mc and mc.group(1) == "A13":
            break
        if len(nums) != 5:
            sys.exit(f"annexe_2019 : {len(nums)} valeurs : {ln[:80]}")
        res.append([mc.group(1) if mc else cle_norm(lab), mc.group(2) if mc else lab, nums, False])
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


def _sans_accent(t: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", t) if not unicodedata.combining(c)).lower()


# Rubriques du PLR (identiques d'un document à l'autre, libellés variables) : motif sur le début de la rubrique -> identifiant.
RUBRIQUES_PLR = [
    (r"^(71[1-9])\s", None), (r"^total impots sur revenu", "total_711_712"), (r"^total impots directs", "total_directs"),
    (r"^total impots indirects", "total_indirects"), (r"^071 total recettes", "071"),
]


def rubrique_plr(ln: str):
    t = _sans_accent(ln.strip())
    for motif, ident in RUBRIQUES_PLR:
        m = re.match(motif, t)
        if m:
            return ident or m.group(1)
    return None


def _derniere_valeur(ln: str):
    """Dernier nombre imprimé de la ligne (cellules séparées par 2 espaces ou plus), ou None."""
    parts = [p for p in re.split(r"\s{2,}", ln.strip()) if p]
    nums = [p for p in parts if re.match(r"^(\d[\d ]*|-)$", p)]
    return nums[-1] if nums else None


def lignes_plr(bloc: str, base: int):
    """Tableau « 071 RECETTES FISCALES » (2017-2019, 2021) : une rubrique commence à son code, peut courir sur plusieurs
    lignes ; la valeur versée est le dernier nombre de la rubrique (colonne des recouvrements)."""
    res, cur = [], None
    for off, ln in lignes_de(bloc, base):
        if not ln.strip() or re.match(r"^\s*(Page \d+ sur \d+|PROJET DE LOI DE REGLEMENT.*|Projet de loi de règlement.*)\s*$", ln):
            continue
        if re.match(r"^\s*072\b", ln):
            break
        rub = rubrique_plr(ln)
        if rub:
            cur = [rub, "", None, False, off]
            res.append(cur)
        if cur is None:
            continue
        parts = [p for p in re.split(r"\s{2,}", ln.strip()) if p]
        lab = " ".join(p for p in parts if not re.match(r"^(\d[\d ]*|-)$", p))
        if cur[1]:
            cur[3] = True
        cur[1] = (cur[1] + " " + lab).strip()
        v = _derniere_valeur(ln)
        if v is not None:
            cur[2], cur[4] = v, off
    out = []
    for rub, lab, v, recolle, off in res:
        if v is None:
            sys.exit(f"plr : rubrique {rub} sans valeur")
        out.append([rub, lab, [v], recolle, off])
    return out


def lignes_plr_2020(bloc: str, base: int):
    """PLR 2020 : Annexe I détaillée par compte ; on lit les lignes de total « TOTAL 0 71x (071x) », « TOTAL IMPOTS DIRECTS »,
    « TOTAL IMPOTS INDIRECTS » et « TOTAL RECETTES FISCALES (071) » (dernière colonne : réalisations)."""
    res, ident, lab, nl = [], None, "", 0
    for off, ln in lignes_de(bloc, base):
        t = ln.strip()
        if not t:
            continue
        m = re.match(r"^TOTAL 0 (71[1-9])\b", t)
        if m:
            ident, lab, nl = m.group(1), t, 1
        elif re.match(r"^TOTAL IMPOTS\s*$", t):
            ident, lab, nl = "?", t, 1
        elif re.match(r"^TOTAL RECETTES FISCALES \(071\)", t):
            ident, lab, nl = "071", t, 1
        elif ident is not None:
            lab += " " + t
            nl += 1
        else:
            continue
        v = _derniere_valeur(ln)
        if v is not None:
            if ident == "?":
                ident = "total_indirects" if "INDIRECTS" in lab else "total_directs"
            res.append([ident, re.sub(r"\s+", " ", lab), [v], nl > 1, off])
            if ident == "071":
                break
            ident, lab = None, ""
    return res


def charger_libelles():
    with open(LIBELLES, newline="", encoding="utf-8") as f:
        return {(r["nomenclature"], r["cle"]): r for r in csv.DictReader(f)}


# (rapport, nomenclature, unité imprimée, colonnes [(période, indice de colonne, statut, remarque)], en-têtes attendus, mode)
SPEC = [
    ("2019-T4", "annexe_2019", "Md", [("2018", 0, "lu", REM_2019), ("2019", 4, "lu", REM_2019)], ["TRIM_4_2018", "TRIM_4_2019"], "ecarts"),
    ("2020-T4", "msfp_annexe", "Md", [("2019", 0, "lu", ""), ("2020", 1, "lu", "")], ["T4_2019", "T4_2020"], "fin"),
    ("2022-T4", "msfp_annexe", "F CFA", [("2021", 0, "lu", ""), ("2022", 1, "lu", "")], [], "ecarts"),
    ("2023-T4", "msfp_annexe", "F CFA", [("2022", 0, "lu", ""), ("2023", 1, "lu", "")], ["TRIM_4_2022", "TRIM_4_2023"], "ecarts"),
    ("2024-T4", "msfp_annexe", "Md", [("2023", 0, "entete_corrige", REM_2024_2023), ("2024", 1, "lu", "")], ["TRIM_3_20", "TRIM_4_20"], "ecarts"),
    ("2025-T4", "administrative", "Md", [("2024", 0, "lu", ""), ("2025", 1, "lu", "")], [], "ecarts"),
    ("PLR-2017", "plr", "F CFA", [("2017", 0, "lu", "")], [], ""),
    ("PLR-2018", "plr", "F CFA", [("2018", 0, "lu", "")], [], ""),
    ("PLR-2019", "plr", "F CFA", [("2019", 0, "lu", "")], [], ""),
    ("PLR-2020", "plr", "F CFA", [("2020", 0, "lu", "")], [], ""),
    ("PLR-2021", "plr", "F CFA", [("2021", 0, "lu", "")], [], ""),
]


def construire():
    lib = charger_libelles()
    utilisees, out = set(), []
    for mill, nomen, unite, cols, entetes, mode in SPEC:
        txt = texte(mill)
        deb, ppdf, pimp = trouver_page(txt, mill)
        bloc = txt[deb:]
        if entetes:
            haut = " ".join(bloc[:1200].split())
            for e in entetes:
                if e not in haut:
                    sys.exit(f"{mill} : en-tête {e!r} absent de la page du tableau")
        nb = {"annexe_2019": 5}.get(nomen, 2)
        if nomen == "msfp_annexe":
            lignes = lignes_msfp(bloc, nb, mode)
        elif nomen == "annexe_2019":
            lignes = lignes_annexe2019(bloc)
        elif nomen == "administrative":
            lignes = lignes_admin(bloc)
        elif mill == "PLR-2020":
            lignes = lignes_plr_2020(bloc, deb)
        else:
            lignes = lignes_plr(bloc, deb)
        for code_ou_lab, lab, vals, recolle, *reste in lignes:
            cle = code_ou_lab if nomen in ("msfp_annexe", "annexe_2019", "plr") else cle_norm(code_ou_lab)
            ent = lib.get((nomen, cle))
            if ent is None:
                sys.exit(f"libellé non mappé : {nomen} {cle!r}")
            utilisees.add((nomen, cle))
            lp, li = (ppdf, pimp)
            if nomen == "plr":
                lp, li = page_de(txt, reste[0])
            for periode, i, statut, rem in cols:
                brut = vals[i if nomen != "plr" else 0]
                v, dec = lire_valeur(brut)
                md = "" if v is None else (v / Decimal(10**9) if unite == "F CFA" else v)
                st = statut if statut != "lu" else ("corrige_couche_texte" if recolle else "lu")
                out.append({
                    "periode": periode, "valeur_md": "" if v is None else format(md.normalize(), "f"),
                    "valeur_imprimee": brut.strip(), "unite_imprimee": unite, "decimales": dec,
                    "nomenclature": nomen, "code": cle if nomen in ("msfp_annexe", "annexe_2019") and cle.startswith("A") else "",
                    "libelle_imprime": re.sub(r"\s+", " ", lab), "poste": ent["poste"], "document": DOCS[mill],
                    "page_pdf": lp, "page_imprimee": li, "millesime": mill, "statut": st,
                    "retenu": "non" if (nomen == "msfp_annexe" and RETENU_MSFP[periode] != mill) else "oui",
                    "remarque": rem + (" ; libellé recollé" if recolle and statut != "lu" else ""),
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
    "annexe_2019": [
        ("recettes_fiscales", ["impots_revenu_benefices", "impots_salaires", "patrimoine", "biens_services", "commerce_exterieur", "autres_recettes_fiscales"]),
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


def comparer(detail):
    """Même poste et même période lus dans plusieurs rapports (msfp_annexe et annexe_2019 comparées par poste) :
    écart de chaque lecture non retenue à la lecture retenue ; tolérance = demi-unité imprimée des deux valeurs."""
    fam = {"msfp_annexe": "msfp", "annexe_2019": "msfp"}
    groupes = {}
    for r in detail:
        if r["nomenclature"] in fam and r["valeur_md"]:
            groupes.setdefault((r["periode"], r["poste"]), []).append(r)
    res = []

    def tol(r):
        u = Decimal(1) / Decimal(10**9) if r["unite_imprimee"] == "F CFA" else Decimal(1)
        return Decimal("0.5") * u * Decimal(10) ** -int(r["decimales"])

    for (per, poste), rs in sorted(groupes.items()):
        ref = [r for r in rs if r["retenu"] == "oui" and r["nomenclature"] == "msfp_annexe"]
        if len(rs) < 2 or len(ref) != 1:
            continue
        for r in rs:
            if r is ref[0]:
                continue
            ecart = Decimal(r["valeur_md"]) - Decimal(ref[0]["valeur_md"])
            t = tol(r) + tol(ref[0])
            res.append(dict(periode=per, poste=poste, code=ref[0]["code"] or r["code"], retenu=ref[0]["millesime"],
                            valeur_retenue=ref[0]["valeur_md"], comparee=r["millesime"], valeur_comparee=r["valeur_md"],
                            ecart=format(ecart.normalize(), "f"), tolerance=format(t.normalize(), "f"),
                            statut="dans_arrondi" if abs(ecart) <= t else "ecart"))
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
              "libelle_imprime", "poste", "document", "page_pdf", "page_imprimee", "millesime", "statut", "retenu", "remarque"]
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
    cmp_ = comparer(detail)
    ecrire("sn-execution-recettes-comparaisons.csv", cmp_,
           ["periode", "poste", "code", "retenu", "valeur_retenue", "comparee", "valeur_comparee", "ecart", "tolerance", "statut"],
           CONTROLES)
    # séries
    n_series = 0
    for nomen, postes in POSTES_SERIES.items():
        court = {"msfp_annexe": "msfp", "administrative": "admin", "plr": "plr", "annexe_2019": "annexe2019"}[nomen]
        for poste in postes:
            lignes, vus = [], set()
            for r in detail:
                if r["nomenclature"] == nomen and r["poste"] == poste and r["valeur_md"] and r["retenu"] == "oui":
                    if r["periode"] in vus:
                        sys.exit(f"doublon {nomen} {poste} {r['periode']}")
                    vus.add(r["periode"])
                    lignes.append({"periode": r["periode"], "valeur": r["valeur_md"], "base": "",
                                   "source": f"{r['document']}, " + (f"p. {r['page_imprimee']} imprimée (p. {r['page_pdf']} du fichier), " if r["page_imprimee"] else f"p. {r['page_pdf']} du fichier (numéro imprimé absent), ")
                                             + f"{r['millesime']}, nomenclature {nomen}, libellé « {r['libelle_imprime']} »"
                                             + (f" ; {r['remarque']}" if r["remarque"] else "")})
            if not lignes:
                sys.exit(f"série vide {nomen} {poste}")
            lignes.sort(key=lambda x: x["periode"])
            sid = f"sn-{'plr' if nomen == 'plr' else 'execution-' + court}-{poste.replace('_', '-')}"
            cache.ecrire(sid, lignes, SERIES)
            n_series += 1
    bilan = Counter(c["statut"] for c in ctr)
    print(f"lignes de la table longue : {len(detail)} ; corrigées (libellé recollé) : "
          f"{sum(r['statut'] != 'lu' for r in detail)} ; séries : {n_series}")
    bc = Counter((c["retenu"], c["comparee"], c["periode"], c["statut"]) for c in cmp_)
    print("comparaisons (retenu, comparé, période, statut) : " + "; ".join(f"{'/'.join(k)}={v}" for k, v in sorted(bc.items())))
    print("contrôles : " + ", ".join(f"{k}={v}" for k, v in sorted(bilan.items())))


if __name__ == "__main__":
    main()
