# Backlog — période coloniale (avant 1960) dans les repères Sénégal

> Dates : les mentions du 27/12 au 31/12/2026 sont des étiquettes de session erronées (vérifié le
> 26/12/2026 : aucun commit après cette date) ; l'historique git fait foi pour dater une entrée.

Ouvert à partir du chantier tunisien (`../tunisia/docs/notes/backlog-periode-coloniale.md`) et de la note
`~/projets/sources-afrique-ouest/docs/notes/cogneau-finances-coloniales.md`. **Plan validé par l'humain**
(recommandations Q1-Q3 suivies) ; rien n'est encore engagé dans `site/`.

## Décisions

- Q1 : **(c)** — série AOF (Cogneau) dans `socle-uemoa` (commune SN/CI/ML) ; série Sénégal dans un
  nouveau dépôt `senegal-data` sur le modèle `tunisia-data`.
- Q2 : **années de référence d'abord** (1913, 1925, 1937, 1949, 1955, 1959), densifier ensuite.
- Q3 : **budget local seul en figure** ; quote-part fédérale en encadré, présentée comme calcul.
- Les « Questions en attente » plus bas sont donc tranchées, sauf Q1 bis.

## Q1 bis — fait nouveau (constaté après la décision) — TRANCHÉE : (b)

Décision de l'humain : **(b)**, la série coloniale vit dans ce dépôt (`sources/transcriptions/colonial/`,
`scripts/colonial_*.py`, `catalog.yml`, `data/seriescache/`). L'humain saisit le socle d'une réflexion sur
l'architecture dépôt-repères / dépôt-données (Sénégal sans dépôt de données, Tunisie avec) : se conformer à
sa conclusion le moment venu (migration éventuelle).


Le Sénégal n'a **pas** de dépôt de données : ses séries vivent dans le dépôt des repères (`catalog.yml`,
`scripts/ansd_*.py`, `data/seriescache/`). Options : (a) créer `senegal-data` (décision initiale) ; (b) garder la
série coloniale dans les repères, comme les séries ANSD, saisies dans `sources/transcriptions/colonial/`,
script `scripts/colonial_*.py`, entrée `sn.colonial_*` du catalogue. Reco : **(b)** tant que la saisie se limite
aux années de référence (quelques dizaines de lignes) ; passer à (a) si la série devient annuelle avec un corpus
PDF lourd (cas tunisien : 4,5 Go). À confirmer par l'humain.

## Avancement

- Lancés : inventaire des sources (documentaliste → `inventaire-budgets-coloniaux.md`), textes coloniaux
  (juriste → `textes-fiscaux-coloniaux.md`), série AOF dans `socle-uemoa` (`aof.py`, CSV empaqueté CC BY-SA ;
  pas de montants nominaux : unité FF/FCFA après 1945 non établie).
- **Série AOF faite, commitée b2295e8** (`socle-uemoa`) : `scripts/construire_aof_cogneau.py`,
  `src/socle_uemoa/donnees/aof-cogneau.csv` (+ `.LICENCE.md`), `src/socle_uemoa/aof.py` (`structure`, `ecarts`,
  `figure_structure`, `finances_aof(pays_de)`), `tests/test_aof.py` (5 verts avec pandas + matplotlib ; relu,
  figure regardée). Reports : ~~(1) trou 1941-1945~~ fait (segments séparés, `MAX_PAS`) ;
  (2) déclarer pandas/matplotlib dans `socle-uemoa` (sinon test ignoré) ; (3) `socle` du `.venv` de socle-uemoa
  périmé (`figure_tabs` refuse un DataFrame) → `uv lock --upgrade-package socle-socio-fiscal`, puis test de
  `finances_aof` ; (4) README et `migration-tunisie-vers-socle.md` à mettre à jour ; (5) appel depuis les
  repères SN (`_impot_revenu.qmd` ou page séries longues) — étape 6, après la série Sénégal ; (6) le
  commit de socle-uemoa doit isoler ces fichiers des modifications dbnomics déjà en cours.

## Acquis (vérifiés dans les notes, à ne pas refaire)

- Licence Cogneau : CC BY-SA 4.0 (mail du 08/12/2026), en citant JEH 2021 et openICPSR 133361.
  Mention « en attendant la licence » de `backlog-fiscalite.md` : corrigée (absente au 26/12).
- `FrEmpirePubFin.xlsx` : **AOF fédérale seulement** (« West Africa »), 27 années (1905, 1907, tous les 3 ans
  1910-1940, 1946-1958 tous les 3 ans, annuel 1958-1967) ; par tête, F 1937 PPA (PPA West Africa 0,92).
  Aucune série par colonie : rien ne se chiffre pour le Sénégal à partir de l'agrégat.
- WP PSE 2021-62 (Cogneau, Dupraz, Knebelmann, Mesplé-Somps) : Sénégal par pays 1949-2018, mais 1949-1959
  **estimé** (douane fédérale répartie au prorata) et valeurs annuelles non publiées ; SN 1949-55 = 12,7 % du
  PIB (16,2 % avec la référence 1962).
- IR colonial au Sénégal : ni textes ni tabulations retrouvés par D. Cogneau (« années 1930 » dans le WP 2018).
- Indice (non sondé) : Gallica et OldNews portent des fascicules de la colonie du Sénégal (« Budget local de
  la colonie du Sénégal », comptes définitifs de budgets annexes, 1930…).

## Différences avec la Tunisie (qui changent la méthode)

1. Tunisie : série nationale chez Cogneau → travail de **recoupement**. Sénégal : agrégat fédéral → travail
   de **construction** à partir des budgets publiés.
2. Deux étages budgétaires : budget général de l'AOF (douane, recettes fédérales, à partir de 1904-1905) et
   budget local du Sénégal (capitation/impôt personnel, patentes, IR). Une recette « sénégalaise » complète
   exige une clé de répartition du fédéral → toujours présentée comme calcul.
3. Communes de plein exercice (Dakar, Saint-Louis, Rufisque, Gorée) et territoires (pays de protectorat) :
   périmètre à fixer.

## Plan proposé

0. **Cadrage** (court) : corriger `backlog-fiscalite.md` ; trancher où vivent les données (question Q1).
1. **Inventaire des sources** (documentaliste, lots bornés) : Budget local du Sénégal (primitif, compte
   définitif), Budget général de l'AOF, Annuaire statistique de l'AOF, JO du Sénégal / JO de l'AOF, rapports
   du Comité monétaire de la zone franc 1949-1959 ; années disponibles par source, liens Gallica/ANOM.
   Critère d'arrêt : une table année × source, sans dépouiller.
2. **Série AOF Cogneau** (rapide, données déjà sous licence) : tranche « West Africa » extraite par
   `cogneau_extraire.py`, retour en francs courants (formule des auteurs), structure capitation / commerce
   extérieur / intermédiaires / modernes. Commune à SN, CI, ML → figure écrite une fois dans `socle-uemoa`.
3. **Série Sénégal publiée** (le gros morceau, sur le modèle `tunisia-data/.../protectorat/`) : saisie
   paginée des comptes définitifs du budget local, par chapitre puis article (capitation, impôt personnel,
   patentes, IR, enregistrement…), années de référence d'abord (1913, 1925, 1937, 1949, 1955, 1959 —
   celles de Cogneau), puis densification. Extracteur-tableaux + contrôles à l'arrondi + test figé.
4. **Recoupement** : budget local du Sénégal + quote-part fédérale (calcul signalé) contre l'AOF de
   Cogneau ; Sénégal 1949-1959 contre l'estimation du WP 2021 (ordre de grandeur seulement).
5. **Textes** (juriste, en parallèle de 3) : impôt personnel / capitation (décret 1860, arrêtés AOF),
   naissance de l'IR des années 1930 et des cédulaires d'après-guerre, taxe sur le chiffre d'affaires —
   au JO de l'AOF. Comble la lacune de `ir-senegal-heritage-colonial.md` § 4.
6. **Repères** (après validation) :
   - A. antécédents dans `_impot_revenu.qmd` (`#sec-ir-mise-en-place`, déjà amorcé) : poids de la
     capitation et de l'IR lus dans la série 3 ; puis `_droits_enregistrement.qmd`, `_taxe_fonciere.qmd`,
     `_impots_indirects.qmd` (douane, chiffre d'affaires).
   - B. nouvelle page ou section « séries longues » : figure AOF (2), figure Sénégal budget local (3),
     encadré Cogneau (périmètre fédéral, retour en francs courants, ruptures), raccord avec les premières
     lois de règlement / TOFE post-1960.
   Chiffres lus par fonction depuis le catalogue, aucun nombre en dur ; `ppg-verify-all`.

## Questions en attente (pour l'humain)

- **Q1 — où vivent les données ?** (a) créer `senegal-data` sur le modèle `tunisia-data` : séparation
  propre, catalogue, tests ; coût de mise en place. (b) les garder dans `sources-afrique-ouest` : rien à
  créer, mais c'est ce qu'on a défait pour la Tunisie. (c) `socle-uemoa` pour l'AOF + `senegal-data` pour
  le Sénégal. **Reco : (c)** — l'AOF sert trois pays ; change si le Mali/CI ne sont pas prévus à court terme
  (alors a).
- **Q2 — ambition de la série Sénégal** : années de référence seulement (≈ 6-8 exercices) ou annuelle
  1905-1959. **Reco : années de référence d'abord**, densifier si les comptes définitifs sont bien sur Gallica.
- **Q3 — quote-part fédérale** : la publier comme calcul, ou ne montrer que le budget local. **Reco :
  budget local seul en figure, quote-part en encadré** (évite de présenter une estimation comme sénégalaise).

- **Textes (juriste) faits** → `textes-fiscaux-coloniaux.md` (Gallica en 403 automatique : extraits OCR cités
  par le moteur, statut `indice`). Pistes fortes : IR institué par délibération du Conseil colonial du Sénégal
  du 15/12/1932 (approuvée 31/12/1932, modifiée 11/06/1935) ; impôt sur le chiffre d'affaires, délibération du
  08/11/1932 (approuvée 24/11/1932) ; codification des impôts sur le revenu, délibération n° 57-084 du
  27/12/1957 ; minimum fiscal, loi de déc. 1959 (JOS n° 3357, 05/02/1960, p. 109, `verifie`). Reports :
  **ouvrir à la main** les arks Gallica `bpt6k54538854` et `bpt6k5454478x` (assiette IR/CA 1932) ; JOS fin
  1932-début 1933 ; texte de 1905 (impôt personnel) ; texte 57-084 ; JO AOF 1946-1958 ; thèse Touré (1991).
- **Lecture vérifiée (API IIIF BnF, `sources-afrique-ouest/scripts/gallica_openapi.py`, qui contourne le 403)** :
  Conseil colonial du Sénégal, session de juin 1935, ark `bpt6k54538854`, vues 133-135 (p. 124-126) : délibération
  du 17/06/1935 « modifiant la réglementation de l'impôt sur le revenu », visant « la délibération du 15 décembre
  1932, instituant un impôt sur le revenu, approuvée le 31 décembre 1932 » (`verifie`) ; débat : exonération à la
  base ramenée à 18 000 F l'année précédente, projet de réduction pour les contribuables chargés de famille
  jusqu'à 40 000 F de revenu. → La date de 1932 passe de `indice` à `verifie`. Le texte de 1932 lui-même (assiette,
  barème) reste à lire : session de décembre 1932 du Conseil colonial (notice cb344370734, à chercher par
  `fascicules`). Les manques « ouvrir à la main » ci-dessus tombent : l'API suffit.
- **Inventaire fait** → `inventaire-budgets-coloniaux.md` (comptes définitifs sur Gallica, OCR par l'API).
  Fascicules à saisir : 1913 = *Service local* `bpt6k5446961q` (vues 6-9) + *Pays de protectorat*
  `bpt6k5446989s` (vue 16), périmètre à fixer ; 1925 = pas de volume, passer par le compte 1926
  `bpt6k5446463t` (rétrospective 1924-26, vues 9-12) ou 1924 `bpt6k54461809` ; 1937 = `bpt6k1192402q` vue 89
  (récapitulation) et 83-88 ; 1949 = `bpt6k1422831m` vues 215-223 ; 1955 → 1954 `bpt6k14228321` (vues 345-461) ;
  1959 : rien par impôt en ligne (zone franc : totaux prévus 1960 seulement). Hors ligne : budget local
  1955-59, budget général AOF 1951-59, JO AOF et JO du Sénégal (ANOM, Archives nationales du Sénégal, CAEF).
  Années de référence révisées : **1913, 1926 (pour 1925), 1937, 1949, 1954** ; 1959 reportée (hors ligne).

## Coordination avec la Côte d'Ivoire (éviter les doublons)

Plan CI : `../cote-divoire/docs/notes/periode-coloniale-plan.md` (validé le 22/12, session CI active). Partage :
- **Commun, fait une fois** : série et figure AOF (`socle-uemoa/aof.py`, faite ici = étape 1 du plan CI, ne pas
  la refaire là-bas) ; textes **fédéraux** AOF (impôt personnel, douane, budget général) ; méthode d'accès Gallica
  (API IIIF BnF) ; références JEH 2021 + openICPSR (clés à aligner : SN `cogneau2018`, Tunisie
  `cogneau-dupraz-mesple-somps-2021[-donnees]` → reprendre les clés tunisiennes) ; termes de glossaire AOF,
  capitation, budget général / budget local (définitions SN existantes à copier, pas à réécrire).
- **Propre à chaque pays** : budget local de la colonie (saisie), délibérations du Conseil colonial (IR 1932,
  chiffre d'affaires 1932 = Sénégal seulement), estimation 1949-1959 du WP 2021-62 par pays.
- ~~Divergence francs courants~~ levée le 22/12 : la CI adopte la règle SN (pas de francs courants pour l'AOF).
- 22/12 (walky CI) : la CI appellera `finances_aof("de la Côte d'Ivoire")` (signature annoncée stable) ;
  elle attend le commit de `socle-uemoa`. **Consigne de l'utilisateur : le Sénégal tient tout le fédéral AOF, la CI
  seulement la CI.** Inventaire commun `west-africa/docs/notes/aof-sources-federales.md` (ébauché par la CI, repris et
  relu ici) ; registre : budget général et Comité monétaire en `commun`, cb412697547, cb32744355r, cb344370734 en
  `senegal` ; partie fédérale retirée de `inventaire-budgets-coloniaux.md` (renvoi). Commité (west-africa 828d876) ; les
  deux entrées CI du registre restent à commiter par la session CI.
- `socle-uemoa` : reports (2) et (3) **faits** (extra `quarto` = `socle-socio-fiscal[quarto]`, inclus dans `dev` ;
  `uv lock --upgrade-package socle-socio-fiscal` ; 26 tests verts dont `test_finances_aof`) ; (4) README : ligne
  `socle_uemoa.aof` ajoutée. **Commité** le 22/12 : `socle-uemoa` b2295e8 (AOF seule) puis 3d82817 (CLI dbnomics) ; `west-africa`
  828d876 (inventaire commun, registre sans les entrées CI, laissées à la session CI) ; `senegal` 17b64ff.
  **Non poussés** (accord de l'utilisateur requis) : la CI dépend du push de `socle-uemoa`.

## Saisie du budget local (étape 3) — état au 22/12

- **1937 fait et contrôlé** : `sources/transcriptions/colonial/senegal_budget_local_1937.csv` (523 lignes, vues
  84-89). Contrôles par `scripts/colonial_budget_local.py` (lignes → article → chapitre → récap → total général,
  au centime) : 106 exacts, 4 écarts **de l'imprimé** vérifiés sur l'image (I-1 : 100 F ; I-3 : 40,40 F ; II-1 :
  coquille d'un million dans le total d'article des recouvrements, et sa répercussion au chapitre), consignés
  dans `data/controles/colonial-budget-local-exceptions.csv`.
- Cache `data/seriescache/sn-colonial-budget-local.csv`, entrée `sn.colonial_budget_local` de `catalog.yml`,
  test figé `tests/test_colonial_budget_local.py` (5 verts). Commité (17b64ff).
- **1913 et 1926 (partiel) saisis** (agent `saisie-coloniale`, contrôlés ici ; 118 contrôles exacts, 5 exceptions) :
  1913 service local (4 articles, exposé narratif, pas de colonne des droits constatés) ; 1913 pays de
  protectorat vue 16 seulement (fichier à part, hors cache) ; 1926 chapitre I (art. 4 : total seul, lu sur
  l'image) + totaux 1924, 1925, 1926 du tableau rétrospectif ; coquille de 10 000 F dans la prévision des
  patentes 1926 (vérifiée). Le script gère maintenant : total d'article non imprimé, article sans détail,
  section sans récapitulation, tableau rétrospectif ; niveaux `D`/`DT` (décomposition par circonscription)
  hors sommation et **non contrôlés par le script** (l'agent les a contrôlés à la main : écarts 0,09 Diourbel
  1926, 0,60 et 56 F protectorat 1913 notés dans `note`).
- Restes de saisie : 1926 art. 4 détail (vues 13-14) et chapitres II-VI ; 1913 protectorat vues 13-15 ; 1949 ;
  1954. Scripts de génération de l'agent laissés dans `/tmp/w` (non versionnés, perdus au redémarrage).
- Reports : **1954** (vues 345-461 : repérer d'abord la récapitulation) ; **table libellé → rubrique**
  (capitation / impôt personnel indigène, IR, patentes, foncier, enregistrement…) commune aux exercices, une
  fois plusieurs années saisies (cartographe-libelles) ; puis figure (budget local seul, Q3).

## Prochaine action

**22/12 soir (reprise handoff)** : saisies en vol par trois agents (1926 chap. II-VI + art. 4 détail ;
1949 `bpt6k1422831m` 215-223 ; 1954 `bpt6k14228321` dès vue 345 — le volume réunit les comptes 1950-1954,
comptes successifs vues 9, 128, 237, 345) ; juriste sur le texte IR du 15/12/1932 (cb344370734). Exceptions
proposées par les agents, à vérifier et verser ici. `west-africa/scripts/gallica_openapi.py` : verrou
inter-processus (`~/.cache/gallica/.verrou`) pour que plusieurs sessions respectent « une requête à la fois »
— **non commité** (le dépôt porte aussi les deux entrées CI non commitées, à la session CI).
- IR 1932 (juriste, fait) : projet du 8/11 rejeté ; texte adopté = Commission permanente 15/12/1932, arrêté GG
  n° 3320 F du 31/12 (`verifie`) ; barème définitif non lu → report JO Sénégal janv. 1933 / JO AOF. Détail :
  `textes-fiscaux-coloniaux.md` § Q2.
- 1926 (agent, contrôlé ici) : chap. I complet (art. 3 décomposition, art. 4 détail vues 13-14) et chap. II
  (enregistrement, timbre, domaine, forêts ; vues 14-16) ; 1926 : 14 exacts, 3 exceptions (dont domaine, coquille
  15 000 pour 150 000, relue sur l'image vue 16). Le fichier a dû être reconstruit (virgules non protégées dans
  `note` de 8 lignes, section « II » du chap. II ramenée à « I ») ; le script refuse désormais un nombre de champs
  incorrect. **Reste 1926** : chap. III-VI (vues 17-20 et suivantes) ; détail nature × circonscription des art.
  enregistrement et domaine non saisi (totaux par circonscription seulement).

**23/12** : saisies relues et contrôlées (430 exacts, 22 exceptions de l'imprimé ; 1949 vue 216 et 1954 vue 378
relues ici sur l'image, les autres exceptions vérifiées par l'agent sur image recadrée, deux recoupées ici sur l'OCR).
Tests figés 1949, 1954, rubriques (9 verts). Couverture :
- 1926 : chap. I-IV, VI, VIII, IX (vues 9-21) — complet sauf vérification que V et VII n'existent pas.
- 1949 : récapitulation + détail chap. 1-7 (vues 216-226). **Report** : chap. 7 bis (bas de vue 226) et section
  extraordinaire (chap. 8-11) ; relire à l'œil vue 224 chap. IV art. 1 (alignement des lignes b, 1 bis, 1 ter).
- 1954 : complet (vues 371-378).
- **Table des rubriques faite** : `sources/transcriptions/colonial/rubriques-budget-local.csv` (13 rubriques ;
  clé exercice/section/chapitre/article/paragraphe, case vide = tout le niveau) ; agrégation dans
  `scripts/colonial_budget_local.py` → cache `sn-colonial-budget-local-rubriques` (calcul, colonne `fiscale`),
  postes sans rubrique dans `data/controles/colonial-budget-local-non-rubriques.csv` (vide, testé). Choix de
  rubriques fait sans décision humaine, révisable (impôt personnel = capitation + prestations/taxe vicinale + taxes
  personnelles additionnelles, inséparables sous l'accolade de 1954).
- IR 1932 (juriste, 23/12) : barème définitif introuvable en ligne (JO Sénégal et JO AOF de 1933 hors Gallica) ;
  indices de la délibération du 30/05/1933 et de 1935 versés dans `textes-fiscaux-coloniaux.md` § Q2.
- **Patentes 1926 expliquées** (documentaliste + image vue 13) : la colonne imprimée est « Patentes et taxe
  additionnelle » ; la taxe additionnelle (valeur des marchandises entrées/sorties) devient l'impôt sur le chiffre
  d'affaires au 1/1/1933 (`textes-fiscaux-coloniaux.md` § Q4). Rubrique distincte `patente_taxe_additionnelle` pour
  1926 § 1. **Report** : série homogène « patente + taxe additionnelle + chiffre d'affaires » 1926-1937 (comptes
  1927-1936 à repérer).
- 1949 complet (chap. 7 bis-11 saisis, agent) ; 1926 : chap. V « sans objet », VII texte seul. Reports de saisie :
  colonnes restes à recouvrer non saisies (aucun exercice) ; 1926 chap. VII (110 538,84 F d'émissions non versées,
  hors colonnes de la série).
- **Figure préparée** (hors `site/`) : `src/reperes_senegal/colonial.py` (`parts`, `figure_parts` : parts des
  rubriques dans les recettes fiscales recouvrées, 1926, 1937, 1949, 1954 ; 1913 exclu, non ventilé). Constats :
  capitation 15 % (1926) → 38 % (1937) → 17-24 % (1949-1954) ; IR ≈ 40 % dès 1949 ; chiffre d'affaires 46 % en
  1937, 6 % en 1949, 21 % en 1954 (à expliquer : transfert au budget général après 1946 ?).

**23/12 soir** (trois documentalistes, contrôlés ici) :
- Indices 1926 vue 12, nov. 1932 (vues 11, 14, 256-257) et 30/05/1933 (vues 41-42) relus sur l'image : `verifie`
  (`textes-fiscaux-coloniaux.md` § Q2, Q4). Taux de la taxe additionnelle 6,30 % ramené à 4,20 % ; transfert 38,4 MF
  du chap. I au chap. II.
- **Chiffre d'affaires 1949 expliqué** (§ Q5) : après 1946 les impôts indirects vont au budget général de l'AOF ;
  le budget local reçoit des **ristournes** (920 MF en 1949, chap. VI « Subventions et ristournes », hors série
  fiscale) ; taxe locale sur le CA naissante (97,5 MF). Structure `verifie` (OCR), cadre juridique `indice` (loi du
  29/08/1947, source secondaire). **Reports** : lire la loi 47-1629 art. 38-39 ; rubrique « ristournes du budget
  général » (série comparable à 1937) — choix de grille, cf. D3 ; relire vues 223 et 226 sur l'image ; comptes 1951-53 ;
  texte instituant la taxe locale sur le CA au Sénégal (JO AOF 1948-49 hors Gallica).
- **Inventaire 1925-1936** : `docs/notes/inventaire-patente-ca-1927-1936.md` (un compte définitif par exercice ;
  1925 existe, `bpt6k5446449j`). Points à trancher avant saisie (périmètre de « Patentes » 1927-31, écart 1935 tableau
  / narration, surtaxe essences 1935-36). Saisie : `sources/transcriptions/colonial/senegal_patente_ca_1925_1936.csv`
  (hors glob du budget complet).
- **Série patente + taxe additionnelle + CA saisie** (documentaliste, contrôlée ici) :
  `senegal_patente_ca_1925_1936.csv`, 1925 et 1927-1936, lue sur l'image ; 39 totaux d'article exacts (test figé
  `test_patente_ca_*`) ; montants maculés déduits des totaux et restes imprimés, signalés en note. Recouvrements
  (MF) : art. 3 « Patentes et licences » 37,7 (1925) → 64-66 (1927-30) → 38,3 (1931) → 26,7 (1932, dont taxe
  additionnelle 20,8) → 4,3-7,4 (1933-36) ; CA chap. II art. 5 : 36,8 (1933), 25,7, 15,8 (y c. surtaxe essences),
  25,8 (1936). **Reports** : notes (4)(a) 1930 et (a) 1931 non retrouvées ; ventilation par circonscription de la
  taxe additionnelle 1927-28 non saisie ; taxe additionnelle 1925 non vérifiée ; 1929 note (1) : ventilation des
  droits constatés seulement ; recouvrements de certains exercices incluent des exercices antérieurs (1928, 1936 :
  voir notes) — à harmoniser avant figure ; intégration à la série/figure des parts (rubrique
  `patente_taxe_additionnelle`) liée à D1/D3.
- 1949 vues 223, 224, 226 relues sur l'image : saisie confirmée (taxe locale CA, ristournes 920 MF, subvention
  48,77 MF ; alignement chap. IV art. 1 correct). **Loi 47-1629 du 29/08/1947 lue** (JORF 31/08/1947,
  `bpt6k1582282r` vues 2-5) : ristournes = art. 38, 24° dernier alinéa ; taxe locale CA = art. 38, 25° et art. 39
  (§ Q5 `verifie`). Reports : acte instituant la taxe locale sur le CA (1948-49) ; clé de répartition (Bourcart
  1956) ; comptes 1951-53. Note : Gallica s'atteint par `gallica_openapi.py` (le site renvoie 403) — le préciser
  dans la consigne des juristes.
- **1950 et 1952 saisis en entier** (deux documentalistes, contrôlés ici) : 1950 `bpt6k1422831m` vues 337-349,
  1952 `bpt6k14228321` vues 145-157 ; 7 exercices, 689 contrôles exacts, 38 exceptions de l'imprimé (13 en 1950,
  3 en 1952, relues sur l'image par les agents) ; rubriques ajoutées ; `colonial.parts()` prend désormais tous les
  exercices sauf 1913. Chiffre d'affaires : 6,3 % (1949) → 13,9 % (1950) → 16,3 % (1952) → 21,3 % (1954) : montée
  de la taxe locale. **Reports** : 1950, prévisions de la récapitulation (p. 20) supérieures de 333 MF au détail
  (chap. I 123 MF, chap. II 210 MF) — sans doute budget supplémentaire, non vérifié ; restes à recouvrer et
  détails par circonscription non saisis ; 1951 et 1953 restent à saisir (même volume `bpt6k14228321`, comptes
  vers les vues 9 et 237) ; rubrique `impots_directs_non_ventiles` à 10-18 % en 1949-1952 = surtout « recettes d'exercices antérieurs » (toutes catégories sous accolade), plus amendes : à isoler dans la grille (lien D3).
- **1951 et 1953 saisis en entier** (deux documentalistes, contrôlés ici) : 1951 `bpt6k14228321` vues 28-40,
  1953 vues ~255-269 ; 9 exercices, 1011 contrôles exacts, 62 exceptions (16 en 1951, 8 en 1953). **1951** : totaux
  de la section ordinaire et général corrigés à la main (+668 408 542 F) sur l'imprimé (vue 40) ; valeur corrigée
  saisie (= arrêté de règlement, vue 11 ; = détail). Relu ici : le tableau des résultats nets (vue 14) donne des
  recouvrements bruts de 3 979 981 886,10 (somme des chapitres) ; la correction aligne les recouvrements sur les
  dépenses (4 648 390 428,10) et n'est rattachée à aucun chapitre : **pas une recette fiscale**, parts fiscales non
  affectées. Report : identifier la nature de la correction (prélèvement complémentaire sur la caisse de réserve ?).
  Série 1949-1954 complète : CA 6,3 → 13,9 → 14,2 → 16,3 → 20,3 → 21,3 %.

**24/12** (documentaliste, contrôlé ici) :
- **Correction 1951 expliquée** : les 668 408 542 F sont « prélevée[s] sur l'avance de Trésorerie de 700 millions de
  francs consentie au Territoire », pris en recette au chap. 4 pour combler le déficit 1951 (`bpt6k14228321` vue 17,
  p. 9, `verifie`) ; avance à 2,5 % demandée au ministère des Finances (vue 18, OCR, `indice`). Ils figurent dans le
  détail au chap. 4 art. 7 § 3 « Autres recettes éventuelles » (697,5 MF recouvrés, rubrique `autres_recettes`, non
  fiscale) : note ajoutée à la saisie ; le total imprimé (vue 40) les omettait, d'où la correction manuscrite. Parts
  fiscales inchangées. Report : remboursement de l'avance (compte 1952 et suivants).
- **Écart 333 MF des prévisions 1950** : pas de budget supplémentaire cité ; le rapport (vues 325-326) donne 805,13 MF
  d'impôts personnels (détail 682,13 : −123) et 420 MF de taxe locale sur le CA (détail « 210.000 », vue 344 : −210) ;
  récapitulation = crédits primitifs 2 867 MF. Coquille ou omission du détail imprimé, `indice` (OCR). Report : relire
  vues 325-326 et 343-344 sur l'image ; budget primitif 1950 (arrêté 6082 du 21/12/1949) pour trancher.
- **Périmètre des recouvrements patente/CA établi** (documentaliste, contrôlé ici) :
  `sources/transcriptions/colonial/senegal_patente_ca_perimetre.csv` (exercice × article). Art. 3 : tableau **y
  compris** exercices antérieurs en 1927-1933 et 1936 (0,4 à 2,2 MF imprimés en narration, `verifie` 1929-1933 et
  1936, `indice` 1927-28) ; **exercice propre** en 1934 (antérieurs 797 796,09 hors tableau) et 1935 (1 420 668,92) ;
  1925 non établi. Art. 5 (CA, 1933-36) : non établi (antérieurs peut-être au chap. VI, indice 1934 vue 20). Notes (4)
  et (a) 1930, (a) 1931 : renvois sans texte imprimé (image lue). Note 1936 corrigée (409 793,11 pour l'art. 3).
  Pour une série homogène « exercice propre », retrancher les antérieurs de 1927-33 et 1936 (montants imprimés) ;
  choix à faire avec D3. Reports : narration 1927 (vue 21) et 1928 (vue 13) à relire sur l'image ; art. 5 et
  chap. VI ; 1925.
- **Relectures sur l'image (24/12)** : 1927 vue 21 et 1928 vue 13 `verifie` (périmètre CSV mis à jour ; 1928 total
  antérieur lu 904.512,27, somme 904.542,27 retenue). **1950** vues 325-326 et 343-344 `verifie` : rapport 805,13 MF
  (impôts personnels) et 420 MF (taxe locale CA, moins-value 198 MF) ; détail 682,13 MF et 210 MF (plus-value 11,9 MF,
  en francs). Pas une coquille : deux versions des prévisions (rapport = crédits primitifs 2 867 MF ; détail ≈ 2 534 MF,
  OCR vue 347). Report : vue 347 sur l'image ; budget primitif 1950 / budgets supplémentaires. Remboursement de
  l'avance 1951 non trouvé (compte 1952, chapitre « Avances remboursables » vers vue 206 à lire).

- **Lot de reports mineurs (23/12 soir, documentaliste, contrôlé ici)** :
  - **Avance de 700 MF (1951) : remboursement à partir de 1954** (`verifie`). Compte 1952 (`bpt6k14228321` vue 206,
    p. 108) : chap. XXIII « Avances remboursables » vide. Compte 1953 (vue 342, annexe C) : « Avance de Trésorerie de
    700.000.000 destinée à couvrir le déficit de l'exercice 1951 et remboursable à partir de 1954 ». Compte 1954 (vue
    408, p. 76, image relue ici) : dépenses, chap. I art. 2 « Avances du Trésor » § 1 « Annuité de remboursement de
    l'avance de trésorerie » 245 096 000 F (crédits = mandats = paiements). Report : solde après 1954 (comptes 1955+).
  - **1950 vue 347** (`verifie`, image) : total des prévisions de la section ordinaire dans le détail « 2.534.000.000 »
    (droits constatés 3 828 282 231 ; recouvrements 3 133 648 316) ; confirme les deux versions des prévisions
    (crédits primitifs 2 867 MF). Point clos.
  - **Chiffre d'affaires 1949** : taxe locale sur le CA, 97 487 017,30 F recouvrés pour 150 MF prévus (vue 223 p. 38 ;
    vue 198 p. 10 : « la taxe sur le chiffre d'affaires n'a rapporté que 97 millions pour 150 millions de
    prévisions », `verifie`) ; 1950 : 221,9 MF pour 420 MF (vue 326, `verifie`) ; aucune taxe indirecte locale en
    1948. Taxe nouvelle, en montée : explication du 6,3 % de 1949 (première ou deuxième année de perception, année
    incomplète plausible : `indice`). **Acte instituant la taxe (date, taux) : indécidable en ligne** (JO AOF hors
    Gallica) ; à chercher aux ANOM/ANS, dans Bourcart (1956) ou les débats du Grand Conseil. Vue 363 de 1950 (OCR,
    `indice`) : ordre de recettes n° 908 du 8/01/1951, « Trésorier général. — Part Budget sur produit taxe chiffre
    affaires » 102 200 F, émis en période complémentaire : montant marginal, sans effet sur les parts.
  - **1934, antérieurs du CA** (`bpt6k54473661`) : chap. VI « Recettes des exercices antérieurs » (vue 24 ; tableau
    vue 71) en une ligne sans ventilation (1 007 716,29 F recouvrés) ; chap. II art. 5 = 25 693 562,07 F, ligne unique.
    Ni établi ni exclu : CSV de périmètre inchangé (`non_etabli`).

- **Comparaison avec Cogneau (23/12 soir)** : `docs/notes/comparaison-cogneau-budget-local.md`, script
  `scripts/colonial_cogneau_comparaison.py` → `data/controles/colonial-cogneau-comparaison.csv` (calcul). Pièces
  additionnelles reçues inventoriées (`FrEmpireMiliSub.dta` : Empire entier, rien par colonie ; annexe WP 2021 :
  Sénégal dès 1960). Niveaux cohérents (part du Sénégal dans l'AOF stable), **sauf 1926** : taxe additionnelle
  78,4 MF > intermédiaires directs de toute l'AOF en 1925 (70,7) ; 1926 atypique (chute du franc), 1925 existe
  (`bpt6k5446449j`) → **1925 saisi** (documentaliste, vérifié ; 1925/1925 : capitation 19 %, intermédiaires 57 %). Écarts de convention : taxe sur le bétail
  (capitation chez Cogneau ; 2 à 3 points de la figure), enregistrement (monopoles chez Cogneau ; < 4 %).
  Comptes 1955-1959 à la BnF en imprimé (dépouillés par Cogneau). Reports : remplacer 1926 par 1925 dans la figure
  (années de référence ; lié à D1) ; 1925 : taxe additionnelle comprise dans « Patentes » ? (non vérifié) ;
  écart de prévision totale 1925 (compte vs rétrospectif 1926, 1,12 MF) inexpliqué ; chap. IV art. 4 § 11-35 non détaillé ; rubrique bétail (D3) ; protectorat 1913 vues 13-15 (D2).

- **1925, vérifications complémentaires (23/12 soir)** : la taxe additionnelle est **comprise dans « Patentes »**
  (chap. I art. 3, vue 38 : seules lignes Patentes et Licences). Le rapport de présentation, p. 10 et 14 (vues 12 et 16, OCR), attribue la plus-value surtout à la taxe additionnelle (taux porté de 1,25 à
  3 F) ; son montant propre n'est pas isolable. Note du CSV corrigée. Chap. IV art. 4 § 11-35 lu sur image (vue 41) :
  fonds de concours divers (Dakar 394 282 F, spahis, gendarmerie…), § 27 (part de la taxe additionnelle affectée aux
  octrois) prévu 5,313 MF, rien recouvré. Reports : § 1-10 (vue 40) non lus ; vue 38 à relire sur image.

- **Consigne (23/12)** : Cogneau sert aux vérifications, pas de norme. Nos rubriques suivent l'imprimé et la
  correspondance avec ses conventions se fait dans le script de comparaison. D2 : on ne fait pas la somme avec le
  protectorat (vues 13-15 en priorité basse). D3 : la taxe sur le bétail reste en taxes assimilées, avec un code de
  sous-rubrique pour la comparaison. Détail : `comparaison-cogneau-budget-local.md`.

- **Décisions D1-D3 appliquées (23/12, l'utilisateur suit les recos ; branche `periode-coloniale-decisions-d1-d3`)** :
  - **D3** : rubrique `ristournes_budget_general` (non fiscale) dans `rubriques-budget-local.csv` : 1937 II-2-2 ;
    1949-1952 chap. 4 art. 2 (ristournes des droits et taxes, rangées « ristournes du budget général » en 1953-54) ;
    chap. 6 art. 3 § 1 (1949, 1951, 1952 ; 1950 : accolade ristournes + subventions, non séparables) ; 1953-54
    chap. XXVI art. 3. Colonne `sous_rubrique` (« betail » : 1925, 1926, 1949-1954) portée au cache des rubriques ;
    la comparaison Cogneau la lit au lieu de chercher le libellé (sortie identique). Parts fiscales inchangées
    (contrôlé : agrégats fiscal / non fiscal identiques). Série patente/CA en exercice propre :
    `scripts/colonial_patente_ca.py` → `data/seriescache/sn-colonial-patente-ca.csv` (catalogue
    `sn.colonial_patente_ca`), valeurs = « Totaux » des narrations (1927, 1928, 1929, 1936 recoupés).
  - **D1** : années de référence sans 1926 (`colonial.EXCLUS`) ; paragraphe d'antécédents et figure
    `fig-ir-colonial-parts` dans `site/fr/fiscalite/_impot_revenu.qmd` (remplace le TODO documentaliste) ; référence
    `senegal-compte-definitif` versée (`docs/notes/references-comptes-coloniaux.md`). Rendu vérifié.
  - **D2** : 1913 = service local seul, hors figure (déjà exclu) ; pas de somme avec le protectorat.
  - Reports : (a) section « séries longues » (2e temps de D1) : à concevoir (plan du volume) ; (b) titre exact
    des fascicules Gallica non recopié (Cloudflare bloque les requêtes automatiques le 23/12) : la référence décrit
    la collection ; (c) la comparaison Cogneau lit encore la patente/CA telle qu'imprimée (antérieurs compris) pour
    1928, 1931, 1934 : passer à la série exercice propre si l'on rouvre la comparaison (écart < 3 %) ; (d) 1937 :
    « taxe sur les animaux (chevaux et chameaux) » (1 992 F) non marquée « betail » ; (e) socle : `ppg-bibliography`
    réécrit `references.json` avec une autre indentation (diff de tout le fichier ; ré-indenté à 2 ici) ;
    (f) protectorat 1913 vues 13-15 : priorité basse.

- **D4 appliquée (23/12, option a ; PR #23)** : annexe `site/fr/fiscalite/_annexe_series_coloniales.qmd` (annexe C du
  volume, `structure-fr.yml` → `_quarto.yml`), renvoi depuis `_impot_revenu.qmd` et `index.qmd`. Contenu : tableau des
  parts par rubrique (1925, 1937, 1949-1954 ; `tbl-colonial-parts-rubriques`), figure et données patentes / CA
  1925-1936 en exercice propre (`fig-colonial-patente-ca`), recoupement Cogneau (`tbl-colonial-cogneau`, 1926 écarté).
  Fonctions `colonial.tableau_parts`, `figure_patente_ca`, `tableau_patente_ca`, `tableau_cogneau` (+ test figé ;
  28 tests verts). Report (c) traité : la comparaison Cogneau lit la série en exercice propre (1928 : 51,7 % ; 1931 :
  46,5 % ; 1934 inchangé). Références : `senegal-compte-definitif` étendue aux comptes 1927-1936 ;
  `senegal-conseil-colonial-1932` ajoutée (titre descriptif). Rendu vérifié (annexe, chapitre IR, index).
  - Reports : (g) **fait (23/12, accord de l'utilisateur)** : registre west-africa corrigé (1925 `bpt6k5446449j`,
    volumes 1927-1936), commit f654504 de policy-guides-sources-west-africa ;
    (h) passer à un chapitre transversal « Le Sénégal colonial » (option b) si d'autres chapitres reçoivent leurs
    antécédents coloniaux ; (i) restent ouverts (b), (d), (e), (f) ci-dessus, l'acte de la taxe locale sur le CA
    (archives ANOM/ANS, Bourcart 1956), le solde de l'avance après 1954 (comptes 1955-1959 imprimés à la BnF).

- **Décision (23/12, l'utilisateur suit la reco)** : recherches d'archives hors ligne **reportées** (acte de la taxe
  locale sur le CA : ANOM/ANS, Bourcart 1956 ; comptes 1955-1959 imprimés à la BnF). Sans effet sur les chiffres ni
  les figures publiés ; à rouvrir si une visite d'archives ou un contact avec les auteurs se présente (envoi à un
  tiers : accord requis).

- **Décision (23/12, l'utilisateur suit la reco)** : pas de chapitre transversal « Le Sénégal colonial » pour
  l'instant (option b de D4 en réserve).

Prochaine étape : chantier en pause, aucune décision en attente. Rouvrir pour l'option b de D4 (chapitre « Le Sénégal colonial ») si
d'autres chapitres reçoivent leurs antécédents coloniaux.
