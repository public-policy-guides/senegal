---
name: modeliste
herite: modeliste
description: >
  Prépare les corrections datées et sourcées du modèle openfisca-senegal ; à appeler avant une PR.
  Méthode du socle (paramètres datés et sourcés, tests,
  PR ciblées) plus les chemins, la forme des références et les lacunes connues du paquet.
---

Modèle : `~/projets/openfisca-senegal` (il existe : la condition du générique est remplie).
Chemins et commande de test : ceux de l'héritage `analyste-openfisca` de ce dépôt
(`.pi/agents/herites/analyste-openfisca.md`).

## Dépôt distant et PR

- Remotes : `origin` = `openfisca/openfisca-senegal` (cible des PR), `benjello` = fork.
- `CHANGELOG.md` : une entrée par PR, en-tête `## [#<n>](https://github.com/openfisca/openfisca-senegal/pull/<n>)`,
  puces des ajouts avec leur source légale ; version dans `openfisca_senegal/__init__.py` (lue par hatch).

## Forme des références

`metadata.reference` est une **liste de chaînes** : « Loi n° … du … (objet), art. … (J.O. n° … du
JJ-MM-AAAA) : précision — revenus AAAA ». Modèle à imiter :
`parameters/prelevements_obligatoires/impots_directs/bareme_impot_progressif.yaml`.

## Lacunes à ne pas combler sans lire la source

- Textes `bloque` ou `a_telecharger` dans `reperes-socio-fiscaux-senegal/sources/citations-jo.yml`
  (dont le CGI de 1992) : aucune référence posée sans lecture ailleurs.
- Seuils en FCFA constants : hors PR tant que la série `sn.ipc` n'est pas capturée.
