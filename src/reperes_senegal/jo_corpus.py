"""Connecteur Sénégal pour le moteur générique `socle.corpus`.

vie-publique.sn n'a pas d'URL de PDF devinable : on inventorie une année via ses pages de
listing (`/documents/journal-officiel-senegal/annee/AAAA`, paginées par `?page=N`), on en
extrait la page de chaque numéro (`/documents/<id>/JO-NNNN-du-...`), puis le lien PDF
(`/docs/<uuid>/...pdf`) via `jo_sn.lien_pdf_depuis_page`.

Contrat du moteur : `candidats(manifeste, annee) -> [(numero:int, url_pdf:str)]`, branché
dans `corpus.yml` par `connecteur: "reperes_senegal.jo_corpus:candidats"`.

Politesse : requêtes séquentielles, délai `manifeste.delai_s` entre GET, User-Agent du socle.
Cache de session en mémoire : une page (listing ou numéro) n'est jamais ouverte deux fois.
Particularités du site : un même numéro peut avoir plusieurs pages (scans en plusieurs
parties) — on garde la première rencontrée ; un numéro sans PDF extractible est sauté
avec un avertissement, sans exception.
"""

from __future__ import annotations

import re
import sys
import time

import httpx
from ppg_core.config import Config

from .jo_sn import lien_pdf_depuis_page
from .pays import JO_BASE, JO_LISTING

_MOTIF_DOCUMENT = re.compile(r'href="(/documents/\d+/[Jj][Oo]-(\d{1,5})-du-[^"]+)"')
# payload Nuxt : {"page":i,"limit":j,"total":k,"totalPages":l} suivi des valeurs
_MOTIF_PAGINATION = re.compile(r'"totalPages":\d+\},(\d+),(\d+),(\d+),(\d+)')
_MAX_PAGES = 40  # garde-fou si la pagination n'est pas lisible

# caches de session : jamais deux GET sur la même URL
_cache_listing: dict[str, str] = {}
_cache_pdf: dict[str, str | None] = {}


def _get(client: httpx.Client, url: str, delai_s: float) -> str:
    """GET avec cache de session et délai de politesse (uniquement si requête réelle)."""
    if url not in _cache_listing:
        _cache_listing[url] = client.get(url).text
        time.sleep(delai_s)
    return _cache_listing[url]


def _total_pages(html: str) -> int | None:
    m = _MOTIF_PAGINATION.search(html)
    if m:
        page, limite, total, total_pages = (int(x) for x in m.groups())
        if 0 < total_pages <= _MAX_PAGES and limite > 0:
            return total_pages
    return None


def _pages_numeros(client: httpx.Client, annee: int, delai_s: float) -> dict[int, str]:
    """Numéro -> URL de la page du numéro, par balayage du listing paginé de l'année."""
    base = f"{JO_LISTING}/annee/{annee}"
    numeros: dict[int, str] = {}
    page = 1
    total_pages: int | None = None
    while True:
        url = base if page == 1 else f"{base}?page={page}"
        html = _get(client, url, delai_s)
        if total_pages is None:
            total_pages = _total_pages(html)
        trouves = _MOTIF_DOCUMENT.findall(html)
        for chemin, brut in trouves:
            numero = int(brut)
            if numero in numeros:
                continue  # numéro en plusieurs parties : on garde la première page vue
            numeros[numero] = JO_BASE + chemin
        page += 1
        if total_pages is not None:
            if page > total_pages:
                break
        elif not trouves or page > _MAX_PAGES:
            break
    return numeros


def candidats(manifeste, annee: int) -> list[tuple[int, str]]:
    """Fascicules (numero, url_pdf) d'une année, pour `socle.corpus.sonder`."""
    config = Config()
    resultat: list[tuple[int, str]] = []
    with httpx.Client(
        timeout=60, follow_redirects=True, verify=config.verify_tls,
        headers={"User-Agent": config.user_agent},
    ) as client:
        pages = _pages_numeros(client, annee, manifeste.delai_s)
        for numero in sorted(pages):
            url_page = pages[numero]
            if url_page not in _cache_pdf:
                try:
                    _cache_pdf[url_page] = lien_pdf_depuis_page(url_page, config)
                except (LookupError, httpx.HTTPError) as exc:
                    print(f"  ! JO n°{numero} {annee} sans PDF extractible, sauté : {exc}",
                          file=sys.stderr)
                    _cache_pdf[url_page] = None
                time.sleep(manifeste.delai_s)
            url_pdf = _cache_pdf[url_page]
            if url_pdf:
                resultat.append((numero, url_pdf))
    return resultat
