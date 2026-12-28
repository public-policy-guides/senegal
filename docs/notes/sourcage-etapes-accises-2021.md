# Sourçage des valeurs d'accises 2021 en attente d'étape (2026-12-06)

Report de l'étape 4 du plan du helper de section (socle `docs/notes/plan-helper-section-dispositif.md`).
Recherche juriste en lecture seule ; **rien n'est saisi** : le rattachement `etapes: {date: id#n}` à une
étape commencée avant la date de la valeur dépend du socle non commité (étape 5 du plan, autre session).

Fichier visé : `dispositifs/droits-accises.yml`, étape « 2020-2021 (nouvelles taxes, cosmétiques) »
(date_effet 2020-06-17, sans id ; 4 textes : n° 2 = LF 2021, n° 3 = LFR 2021). Id proposé :
`nouvelles-taxes-2020`.

## Taxe sur les produits textiles, 5 %

- Loi n° 2020-33 du 22 décembre 2020 (LF 2021), **art. 40** (chapitre XI, art. 444 quater — assiette —
  et 444 quinquies — « Le taux de la taxe est fixé à 5% »). J.O. n° 7383 du 24-12-2020, p. 2175.
  Lu au JO (`senegal/corpus/official-gazettes/2020/JO-7383…`). L'étape cite « art. 38-40 » : seul l'art. 40 crée la taxe.
- Date d'effet : la loi n'en fixe pas (art. 41 évoque « la date d'entrée en vigueur de la présente
  loi » sans la donner). Retenu **2021-01-01** (année budgétaire ; même choix que la LF 2024 pour
  `alcools_locaux`), statut `annonce`. Alternative : publication 2020-12-24.
- LFR 2021 art. 48 renumérote le chapitre (XII), taux inchangé.

## Taxe sur les bouillons alimentaires, 15 %

- Loi n° 2021-29 du 5 juillet 2021 (LFR 2021), **art. 49** (chapitre IX) et **art. 50** (art. 442 bis,
  ter et **quater** — « est de 15% »). J.O. n° 7437 du 09-07-2021, p. 856. Lu au JO.
  Corriger « 442 bis-quater » → « 442 bis à quater » et « art. 46-50 » → « art. 49-50 » (46-48 :
  renumérotations).
- La LFR 2021 **est** dans l'étape (texte n° 3) : la note « texte absent de l'étape, à sourcer »
  (plan du socle, reports de l'étape 5 ; backlog fiscalité l. ~125) est fausse.
- Date d'effet : aucune clause. Retenu **2021-07-05** (date de la loi, convention du dépôt pour les
  LFR : 2018-03-30, 2020-06-17, 2022-05-27), statut `annonce`. Alternative : publication 2021-07-09.

## Saisie proposée (après commit du socle)

```yaml
  # étape : id: nouvelles-taxes-2020
  - id: textiles
    libelle: Taxe sur les produits textiles
    unite: "%"
    valeurs: {"2021-01-01": 0.05}
    etapes: {"2021-01-01": nouvelles-taxes-2020#2}
  - id: bouillons_alimentaires
    libelle: Taxe sur les bouillons alimentaires
    unite: "%"
    valeurs: {"2021-07-05": 0.15}
    etapes: {"2021-07-05": nouvelles-taxes-2020#3}
```

Mettre à jour aussi le commentaire avant `parametres:` (valeurs « non saisies faute d'étape »).

## Lacunes

- Dates d'effet des deux taxes : à établir par une circulaire DGID ou la règle générale d'entrée en
  vigueur des lois au Sénégal (non consultée).
