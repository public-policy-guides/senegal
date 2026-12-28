# Corpus des Journaux officiels cités — état au 2026-12-02

Inventaire des citations : `sources/citations-jo.yml`. Corpus : `${POLICY_GUIDES_SOURCES}/senegal/corpus/official-gazettes`
(cache `corpus_cache.db`), piloté par `corpus.yml` + moteur générique `socle.corpus`.

## Méthode

- Connecteur `reperes_senegal.jo_corpus:candidats` : balaye le listing paginé de l'année
  (`vie-publique.sn/documents/journal-officiel-senegal/annee/AAAA`, `?page=N`, totalPages lu
  dans le payload Nuxt), extrait la page de chaque numéro (slug `JO-NNNN-du-…`), puis le lien
  PDF `/docs/<uuid>/…pdf` via `jo_sn.lien_pdf_depuis_page`. Délai 3 s entre requêtes,
  séquentiel, User-Agent du socle, cache de session (aucune page ouverte deux fois).
- `ppg-corpus probe` sur les 3 années citées UNIQUEMENT (1992, 2012, 2022) ;
  `telecharger --liste` restreint aux 2 fascicules cités disponibles ; `indexer` ;
  `verifier --citations sources/citations-jo.yml`.

## Bilan

| JO cité | Texte | Statut |
|---|---|---|
| n° 5476 du 11-07-1992 | Loi 92-40 (CGI 1992) | `bloque` : **absent de vie-publique.sn** (trou dans le listing 1992 entre 5475 et 5477 ; recherche par numéro et par date négative) |
| n° 6706 du 31-12-2012 | Loi 2012-31 (CGI 2012) | `scan_sans_texte` : téléchargé (134 Mo), PDF image, vérification manuelle requise |
| n° 7533 du 27-05-2022 | Loi 2022-19 (LFR 2022, art. 173) | `verifie` : téléchargé (18 Mo), « Loi n° 2022-19 … rectificative » au sommaire p. 1 (p. 591 du JO) |

## Volumétrie

- Inventaire des 3 années sondées : **219 numéros** (1992 : 54 ; 2012 : 70 ; 2022 : 95).
- Les HEAD sur `/docs/<uuid>/…` ne renvoient **pas de Content-Length** : tailles inconnues
  avant téléchargement (le cache affiche 0 Mo). Échantillon : scan 2012 ≈ 134 Mo,
  natif 2022 ≈ 18 Mo.
- Extrapolation 1960-2026 (67 ans × ~73 numéros/an) : **~4 900 fascicules** ; en volume,
  très grossièrement 100-400 Go selon la part de scans anciens lourds. Moissonnage complet
  = décision explicite, non prise ici.

## Limites et anomalies relevées

- **Slugs mal numérotés** sur le site : `JO-500-du-04-juin-1992`, `JO-561-du-11-avril-1992`,
  `JO-0085-du-07-juillet-2012` (numéros tronqués/erronés) — inventoriés tels quels, à corriger
  à la main si cités un jour.
- **Numéros en plusieurs parties** (scans anciens, ex. 5498/1992 en 3 PDF) : le connecteur ne
  garde que la première partie rencontrée ; un texte cité peut se trouver dans une autre partie.
- Le `verifier` du socle écrit un champ `statut` ; le champ historique `statut_corpus` du YAML
  est réaligné à la main. Sa réécriture YAML avale les commentaires du corps du fichier.
- Couverture réelle du site avant ~1964 à sonder ; des trous existent (cf. 5476).

## Reports

- ~~Vérification manuelle de la loi 2012-31 dans le scan JO 6706~~ : faite le 2026-12-03 (OCR
  `indexe_ocr`, art. 173-174 p. 1485 et art. 369 p. 1525 vérifiés à l'œil). Tous les scans 2020-2026
  sont océrisés (`indexe_ocr`) ; voir `depouillement-ir-tva-2020-2026.md`.
- Loi 92-40 : trouver une autre source (JO 5476 introuvable en ligne ; DGID ? version consolidée ?).
- Sondage des autres années au fil des besoins de citation (pas de moissonnage massif).
