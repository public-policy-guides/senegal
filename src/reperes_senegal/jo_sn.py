"""Téléchargement d'un numéro du Journal officiel du Sénégal (vie-publique.sn), via `socle`.

Le JO sénégalais n'a pas d'URL de PDF devinable : on part de la page d'un numéro
(…/documents/<id>/JO-…), d'où l'on extrait le lien /docs/<uuid>/<fichier>.pdf, puis on télécharge
avec la collecte traçable du cœur.

    uv run reperes-sn-jo --page https://www.vie-publique.sn/documents/14340/JO-7932-du-18-septembre-2026
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

import httpx
from ppg_core.collecte import Provenance, telecharger
from ppg_core.config import Config

from . import pays


def lien_pdf_depuis_page(url_page: str, config: Config | None = None) -> str:
    """Récupère l'URL absolue du PDF à partir de la page d'un numéro de JO."""
    config = config or Config()
    with httpx.Client(timeout=60, follow_redirects=True, verify=config.verify_tls,
                      headers={"User-Agent": config.user_agent}) as client:
        html = client.get(url_page).text
    m = re.search(r'href="(/docs/[^"]+\.pdf)"', html, re.IGNORECASE)
    if not m:
        raise LookupError(f"aucun lien PDF trouvé sur {url_page}")
    return pays.JO_BASE + m.group(1)


def dossier_jo(nom: str) -> Path:
    """Dossier par défaut d'un numéro : le dépôt de sources du Sénégal, rangé par année (TXT-06, Q278 a),
    `$POLICY_GUIDES_SOURCES/senegal/corpus/official-gazettes/<année>/` ; année lue à la fin du nom
    (`JO-7932-du-18-septembre-2026.pdf`), sinon dossier racine des JO."""
    racine = Path(os.environ.get("POLICY_GUIDES_SOURCES") or Path.home() / "data/policy-guides-sources")
    d = racine / "senegal" / "corpus" / "official-gazettes"
    m = re.search(r"(19|20)\d\d(?=\D*$)", Path(nom).stem)
    return d / m.group(0) if m else d


def telecharger_numero(url_page: str, destination: Path | None = None,
                       config: Config | None = None) -> Provenance:
    """Télécharge le PDF du numéro décrit par `url_page`."""
    config = config or Config()
    url_pdf = lien_pdf_depuis_page(url_page, config)
    if destination is None:
        nom = url_pdf.rsplit("/", 1)[-1]
        dossier = dossier_jo(nom)
        dossier.mkdir(parents=True, exist_ok=True)
        destination = dossier / nom
    return telecharger(url_pdf, destination, config, attendu_pdf=True)


def main() -> None:
    p = argparse.ArgumentParser(description="Télécharge un numéro du JO sénégalais (via socle).")
    p.add_argument("--page", required=True, help="URL de la page du numéro (vie-publique.sn)")
    p.add_argument("-o", "--sortie", type=Path, help="chemin du PDF (défaut : ~/data/policy-guides-sources/senegal/corpus/official-gazettes/<année>/)")
    a = p.parse_args()
    prov = telecharger_numero(a.page, a.sortie)
    print(f"{prov.chemin}  ({prov.taille} o)", file=sys.stderr)


if __name__ == "__main__":
    main()
