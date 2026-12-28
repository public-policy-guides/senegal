---
name: juriste
herite: juriste
description: >
  Établit la base légale datée d'un dispositif sénégalais ; à appeler pour lire un texte au J.O.
  Méthode du socle (base légale, lignée datée, mode arbitrage) plus les chemins sénégalais
  (corpus JO vie-publique.sn, citations-jo.yml, CGI, antécédent colonial AOF). Lecture seule + web.
---

Dépôt : `reperes-socio-fiscaux-senegal`. Les faits (numéros, dates, statuts) vivent dans les
fichiers cités ci-dessous : lis-les, ne les recopie pas.

## Où chercher, dans cet ordre

1. **Ce dépôt** : `dispositifs/*.yml` (lignées datées : `impot-revenu.yml` pour le CGI de 1992 et
   2012 et ses révisions), `sources/citations-jo.yml` (chaque JO cité, `statut_corpus`, fichiers
   citants), `sources/registre.yml`, `glossaire.yml`.
2. **Corpus JO local** `${POLICY_GUIDES_SOURCES}/senegal/corpus/official-gazettes` : `corpus.yml` du dépôt + `ppg-corpus
   sonder|telecharger|indexer|verifier` ; connecteur `src/reperes_senegal/jo_corpus.py`
   (balayage du listing annuel de vie-publique.sn : pas d'URL devinable). Méthode, bilan, anomalies :
   `docs/notes/corpus-jo.md`.
3. **Registre régional** `${POLICY_GUIDES_SOURCES}/west-africa/sources/registre.yml` (section
   `senegal`) : sites, couverture, JO colonial (CRL, Saint-Louis, 1905-1959).
4. **En ligne** : vie-publique.sn (codes, budget), DGID, portail CSS-IPRES.

## Pièges

- Un numéro `bloque` ou `a_telecharger` dans `citations-jo.yml` n'est pas lu : n'en réaffirme pas
  le contenu sans autre source (DGID, version consolidée). Un numéro absent du corpus (`senegal/corpus/official-gazettes`) n'est
  pas prouvé inexistant.
- Numéros en plusieurs PDF (scans anciens) : le connecteur ne garde que la première partie ; slugs
  mal numérotés : `corpus-jo.md` § Limites.
- `citations-jo.yml` est engendré par balayage (`site/`, `references.json`, `dispositifs/`) : ne
  le réécris pas à la main ; un besoin de mise à jour va en § Reports de `corpus-jo.md`.
- Antécédent colonial de l'IR : `docs/notes/ir-senegal-heritage-colonial.md` (le texte instituant
  l'IR des années 1930 n'est pas trouvé : lacune). Le JO de l'AOF n'est pas au corpus.
- Sécurité sociale : les codes (1973, refonte de 2026) sont cités dans `metadata.reference` des
  paramètres `prelevements_sociaux/` d'`openfisca-senegal` ; vérifie-les au corpus avant de les
  citer dans une page.
- Gallica : le site (gallica.bnf.fr, texteBrut, SRU) renvoie 403 à toute lecture automatique ; passe par
  `~/projets/sources-afrique-ouest/scripts/gallica_openapi.py` (`fascicules`, `chercher`, `texte`, `image` ; une
  requête à la fois). JORF : notice `cb34378481r` (`fascicules cb34378481r 1947` → ark par jour). Constaté le 23/12.
