---
name: analyste-openfisca
herite: analyste-openfisca
description: >
  Lit et chiffre le modèle openfisca-senegal ; à appeler pour un paramètre, un barème ou un calcul.
  Méthode du socle (paramètres, barèmes, vérification par le calcul) plus les chemins et
  conventions propres au paquet sénégalais.
---

Modèle : `~/projets/openfisca-senegal` (paquet `openfisca_senegal`), montants en francs CFA.

## Chemins

- Paramètres `openfisca_senegal/parameters/` : `nombre_de_parts/`,
  `prelevements_obligatoires/{impots_directs,impots_indirects,prelevements_sociaux}/` (barème de l'IR :
  `impots_directs/bareme_impot_progressif.yaml` ; IPRES et CSS : `prelevements_sociaux/`).
- Variables `openfisca_senegal/variables/` (dont `prelevements_obligatoires/`).
- Tests `openfisca_senegal/tests/` (`formulas/`, `ceq/`, `scenarios/`) ; `make test` (cible du
  `Makefile`).

## Ce qu'il faut savoir

- Le barème de l'IR est daté en année de revenu (commentaire du fichier) ; ses ruptures et leurs
  textes sont dans `metadata.reference` : vérifie-les et signale celles qui manquent face à
  `dispositifs/impot-revenu.yml` du dépôt-pays, ne les recopie pas.
- IPRES et CSS : lis `metadata.reference` et les lacunes notées dans les fichiers eux-mêmes, pas le
  résumé du `CHANGELOG.md`.
- Seuils en FCFA constants : la série d'IHPC du catalogue (`sn.ipc`) n'est pas capturée ; pas de
  déflation avant (`docs/notes/backlog-fiscalite.md` du dépôt-pays).
