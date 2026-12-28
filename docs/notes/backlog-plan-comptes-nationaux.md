# Backlog — plan « comptes nationaux » (macro)

> Dates : les mentions du 27/12 au 31/12/2026 sont des étiquettes de session erronées (vérifié le
> 26/12/2026 : aucun commit après cette date) ; l'historique git fait foi pour dater une entrée.

Reports issus de la mise en place de la 2ᵉ perspective (`socle.plan`, page
`site/comptes-nationaux-plan.qmd`, `plan-macro.yml`).

## À faire

- **Grandeurs pivots** (2026-12-09) : `pivots.lock.yml` épingle `pib-courant-ansd` au millésime
  2026-09-22 (classeur lu par `scripts/ansd_pib.py`), `echelle: 0.001` ; dépôt de données
  `${POLICY_GUIDES_SOURCES}/west-africa` (`docs/chaines/pivots.md`, backlog `docs/notes/backlog-veille-pivots.md`).
  Contrôle : `uv run --project ../../socle-socio-fiscal ppg-pivots --status`. Verrou du socle relevé (suite 17) ; `ihpc-bceao` épinglé
  au 2025-03-19 (série `sn-ipc`, suite 14) ; `depenses-tofe-bceao` (ligne D1) épinglé au 2025-03-19
  (série `sn-tofe-depenses`, version post-audit, suite 17) ; `pib-volume-ansd` épinglé au 2026-09-22
  (série `sn-pib-volume-base2021`, `echelle: 0.001`, suite 20). Suite 21 : règle de datation EDEN
  (millésime = date de lecture d'EDEN ; l'export direct du 2026-11-27 est un millésime partiel 2018-2022
  des mêmes pivots) ; `recettes-tofe-bceao` et `recettes-fiscales-tofe-bceao` épinglés au 2026-11-27
  (`sn-tofe-recettes`, `sn-recettes-fiscales`) ; `--etat` : 5 à jour, `depenses-tofe-bceao` **en retard**
  (l'export direct révise D1 2019-2022, 2022 : 5 725,7 → 6 256,9). À décider ici : monter D1 (cache
  `sn-tofe-depenses` à deux sources : 2018-2022 export, le reste miroir) ou rester au miroir.
  - [x] (27/12, caveat ajouté au catalogue) `catalog.yml` § `sn.tofe` : dire que `sn-tofe-recettes` 2023 (3 859,8) vient du rapport annuel
    2025 de la BCEAO (annexe A20 ; aussi REF de la LFI 2026), pas d'EDEN (miroir 2025-03-19 : 3 907,8).
  À faire : population à capturer ; `catalog.yml` n'a pas
  de `raw`/`output`, donc `--etat` ne voit que les séries déclarées dans `series`.
- **Séries de rendement par impôt** (`serie_rendement` des rattachements, aujourd'hui vides) :
  rendement de l'impôt sur le revenu, de la TVA et des droits de douane, versés au cache
  (`data/seriescache/`). Débloquent les vues `plan.ratios_prelevements_md` (prélèvements
  obligatoires stricto sensu en % du PIB) et `plan.structure_recettes_md` (structure des recettes
  par catégorie). Source candidate : lignes fines du TOFE (EDEN idTab 2) ou annexes budgétaires.
- **Ligne du TOFE par dispositif** à confirmer source à l'appui ; extraire les lignes fines du
  TOFE aujourd'hui vides dans l'instantané (« Impôts directs » KKKFP1014A0AP, « Impôts sur le
  commerce extérieur » KKKFP1009A0AP renvoient « - » sur 2015-2023).
- **Taux de pression fiscale stricto sensu** : actuellement la page affiche « Recettes totales et
  dons / PIB » (majorant), faute de la série « Recettes fiscales » isolée en cache. Mettre en cache
  la ligne « Recettes fiscales » (KKKFP1004A0AP) pour un ratio fiscal pur.
- **Cotisations et prestations** : aucun dispositif de catégorie `cotisation`/`prestation` n'est
  encore rattaché ; à ajouter quand les dispositifs correspondants entreront au catalogue.
- ~~**Changement de base 2021 (nov. 2025)**~~ FAIT 2026-12-03 : séries `sn-pib-nominal` (base 2014,
  1999-2023) et `sn-pib-nominal-base2021` (2014-2025) depuis l'ANSD ; ratio recettes/PIB affiché
  par base. `socle.plan` (`serie_pib`) ne connaît encore qu'une série de PIB : le rendre multi-base.

- **Comptes nationaux longs (chantier core-uemoa, Q63 a, D4 : intégration au guide)** (26/12, branche
  `pib-long-undata`) :
  - [x] `scripts/undata_pib.py` (ppg-undata-sna, table 1.1) : séries brutes `sn-pib-nominal-undata-scn68-s20`
    (1970-1979), `-scn68-s30` (1979-2000), `-scn93` (SCN 1993, base 1999, 1996-2014), au catalogue (famille
    `pib_nominal_long`) ; contrôles `data/controles/sn-pib-undata-controles.csv` (123 lignes, 0 écart : série
    1000 = ANSD base 2014 à l'arrondi 1999-2023 ; série 30 = EDEN 1979-1989 à ±0,5 Md ; PIB = somme des emplois) ;
    diagnostic de raccord `sn-pib-undata-raccord.csv` ; test `tests/test_undata_pib.py`. La « base non identifiée »
    d'EDEN avant 1990 est le SCN 1968 (caveat ajouté).
  - [x] **DÉCISION de l'utilisateur (26/12, Q86)** : « pour les pays, si on veut montrer des séries longues, il
    faut montrer toutes les séries ensemble en choisissant celles qui sont rétropolées ». Appliqué : figure
    `fig-pib-nominal-undata` (annexe PIB, § sec-pib-undata) = cinq bases ensemble (1977, 1987, 1999, 2014 avec
    sa rétropolation 1999-2013, 2021 avec sa rétropolation 2014-2020), sans raccord ; l'annexe comptes
    nationaux renvoie à cette figure comme référence longue (EDEN/WDI/WEO en comparaison). Aucune série
    raccordée ni « PIB de normalisation » (options D/D′ écartées pour l'affichage). Quand l'ANSD publiera sa
    rétropolation 1999-2013 en base 2021, l'ajouter à la figure (elle prendra la place de la base 2014 sur
    ces années si elle est « la rétropolée » la plus récente — à confirmer alors).
  - [x] **Q87 a (auteur, 26/12)** : (1) affichage = #100 ; (2) ratios au PIB sur `sn-pib-nominal-normalisation`
    (scripts/undata_pib.py ; 2021 sur 2014-2025, 2014 sur 1999-2013, 1999, 1987, 1977 ; colonne base = ruptures,
    ampleur au catalogue et dans l'annexe PIB § sec-pib-normalisation) : `plan-macro.yml` passe de `series_pib`
    à `serie_pib` (+ `base_pib: 2021` pour les lignes budgétaires sans base) ; figures « poids de la
    fiscalité », « rendement fiscal » et `fig-recettes-pib` en base 2021 dès 2014 (recettes fiscales/PIB 2022 :
    17,6 → 15,9 %) ; (3) cotisations S13 (comptes des secteurs, base 2014) gardent le PIB base 2014 :
    `plan-comptes-secteurs.yml` (weight.plan du volume cotisations-sociales).
  - [x] Socle, fait (core #217, ppg-core 2257c27, 26/12 : base_pib si elle couvre la période, sinon la base
    la plus récente qui la couvre). Ancien report : avec un `serie_pib` multi-base, les lignes de rendement sans base sont
    toutes divisées par le PIB de `base_pib` ; il faudrait prendre la base de la période (sinon une série
    budgétaire antérieure à 2014 perd ses ratios). Sans effet aujourd'hui (séries budgétaires ≥ 2015).
  - [ ] Quand l'ANSD publiera la rétropolation 1999-2013 en base 2021 (annoncée, note de sept. 2026 p. 23) :
    la capturer, remplacer le segment base 2014 de la normalisation et l'ajouter à la figure longue.
    Contrôle CI (26/12) : EDEN Sénégal avant 1985 non décalé dans le temps (colle à UNdata série 20 à
    l'année près, +0,4 à +0,8 %).
  - [x] Volumes (table 1.2, recapturée par core-uemoa, Q84 a ; lecteur core #198) : `sn-pib-volume-undata-*`
    (prix de 1977, 1987, 1999) au catalogue (famille `pib_volume_long`) ; série 1000 = `sn-pib-volume` à
    l'arrondi 1999-2021, ≤ 0,02 % en 2022-2023 (autre millésime). Années de base (colonne « Base Year ») :
    20 → 1977, 30 → 1987, 100 → 1999, 1000 → 2014 (libellés du catalogue mis à jour).
  - [x] Annexe PIB : § `sec-pib-undata` (figure `fig-pib-nominal-undata`, quatre bases côte à côte, sans
    raccord), clé `unsdsna` (fiscalite/references.json). Aucune série raccordée tant que la DÉCISION ci-dessus
    n'est pas prise.
  - [ ] Reports Q119 : rapport de surveillance multilatérale BCEAO, revues FMI 2023-2025 ; 2018 révisé introuvable.
    Rapprochement des T4 avec le tableau 14 FAIT (27/12, lecture seule) : « II TOTAL DEPENSES DU BUDGET GENERAL »
    exécuté (RTEB T4, tableau de synthèse) 2021 : 3 943,69 (p. 4) ; 2022 : 4 832,17 (p. 2) ; 2023 : 4 824,95
    (p. 5) ; 2024 : 6 506,15 (p. 4, dont 146,30 d'arriérés de subventions à l'énergie) ; contre « Total dépenses et
    prêts nets » du tableau 14 : 5 133 ; 6 257 ; 6 609 ; 6 674. Écarts : 1 189 ; 1 425 ; 1 784 ; 168 Md (2024 :
    2,5 %). Le budget général seul exclut les comptes spéciaux, mais ceux-ci (≈ 110 Md en 2019) n'expliquent pas
    les écarts de 2021-2023. Lecture probable, NON SOURCÉE : dépenses hors budget révélées par l'audit (Cour des
    comptes, 2025) ; ne rien écrire au guide sans le rapport de la Cour (tableaux des dépenses non retracées).
    GUI-55 (27/12, comptable-national, tableau 39 vérifié) : PARTIELLEMENT expliqué. Même base des deux côtés
    (tableau 14 « base ordre de paiement » ; RTEB 2021 « prises en charge comptables »). Écart par ligne (tableau 14
    − RTEB) : investissement sur financement extérieur +630 / +554 / +1 143 / +6 ; transferts et subventions +539 /
    +957 / +551 / +269 ; autres +20 / −87 / +90 / −107. Corrections de dépenses de la Cour (rapport définitif
    d'audit, gestions 2019 au 31 mars 2024, tableau 39, p. 43) : emprunts projets non communiqués 298,0 / 439,0 /
    696,7 ; avance de trésorerie non régularisée 204,58 (2021) ; Sukuk SOGEPA 114,40 (2022) ; surfinancement
    255,36 (2023) ; dette bancaire hors cadrage 282,29 / 507,14 / 373,05 ; somme 784,9 / 1 060,5 / 1 325,1 ;
    RESTE 404 / 364 / 459 Md sans source. Avant l'audit, emprunts projets TOFE (Cour, tableau 13, p. 21) + dons en
    capital = capital sur ressources externes du RTEB (629,82 / 629,84 en 2021). Le tableau 14 révise les prêts
    projets plus que la Cour (1 146 ; 960 ; 1 578) ; déficits révisés (2 067 ; 2 788 ; 2 749) > déficits recalculés
    par la Cour (1 750 ; 2 192 ; 2 291) ; aucune table de passage publiée. Comptes spéciaux 119,84 / 132,48 / 143,03
    (Cour, tableau 17, p. 23), inclusion au tableau 14 non établie. 2024 (168) NON expliqué : les arriérés
    (146,30 + 105,20 + 249,50) sont déjà dans le total RTEB ; reste porté par les transferts (+269).
    Rien d'écrit au guide (reste trop large pour une phrase chiffrée sûre ; décision : option prudente, à rouvrir
    avec la table de passage). Lacunes : TOFE d'avant audit poste par poste 2021-2024 ; note méthodologique de
    la révision MFB ; revues FMI 2024-2025 (déclarations inexactes, hors corpus) ; détail par nature de la dette
    hors cadrage ; RTEB 2022 : 4 891,58 (texte) contre 4 832,17 (tableau), 59 Md inexpliqués.
  - [x] Table 4.5 (S13) capturée par core-uemoa (26/12). Lue (`ppg-undata-sna tidy -g 405 -c 686`) : série 1000
    (2014-2022) = classeur ANSD 0S1003 (D.61 identique au million : 178 244 … 310 738) ; séries 30 (1990-1998)
    et 100 (1996-2006) sans D.61, D.1, D.2 ni D.5 (seulement B.1g, B.2g, D.29, D.4, D.7, B.5g, B.6g, B.8g).
    Rien à brancher : pas de cotisations S13 avant 2014.
  - [x] Prudence TOFE EDEN (core-uemoa, 26/12, comptes-nationaux-longs.md § 6) : millésime 2025-03-19
    incohérent après 2018 (D1 > D2 de 572 à 1 173 Md, lignes 2023 = 2022), soldes d'avant l'audit de la Cour
    des comptes ; B.9 du S13 sans rapport stable avec le solde TOFE (ne pas l'utiliser comme déficit). À
    vérifier : `sn-tofe-recettes` / `sn-tofe-depenses` (plan-macro.yml) touchés ou non par ces défauts.
    CLOS (GUI-54, 27/12) : usages relus. Dépenses : D1 d'EDEN seulement jusqu'en 2018 (Q119 c), MFB ensuite.
    Recettes : EDEN direct ≈ tableau 14 (ci-dessous), 2023 du rapport annuel BCEAO, pas du miroir. Séries
    longues `sn-tofe-long-*` (1962-1997) : même miroir, défauts signalés seulement après 2018, aucun recoupement
    possible (pas de chevauchement). Seule trace du défaut : `site/fr/fiscalite/figdata/rendement-fiscal.csv`, ancien
    instantané du 09/12 (« en % des dépenses » 2019-2022 sur D1), non publié (le rendu lit `_gen/figdata`) : retiré.
    Recettes VÉRIFIÉES (27/12) : sn-tofe-recettes (EDEN) contre sn-mfb-tofe-recettes (tableau 14) : 2019 2 789,1 /
    2 789 ; 2020 2 842,7 / 2 820 ; 2021 2 979,4 / 3 045 ; 2022 3 469 / 3 469 ; 2023 3 859,8 / 3 860 ; écart
    ≤ 2,2 %, pas de rupture : le défaut ne touche que les dépenses (réglé par Q119 c). EDEN s'arrête en 2023,
    le tableau 14 donne 2024 (4 005). Q120 : option A retenue (utilisateur, 27/12) et APPLIQUÉE :
    recettes_publiques en segments (EDEN ≤ 2018, MFB ≥ 2019), rupture affichée ; parts 2020-2021 : 83,3 → 84,0 et
    87,1 → 85,2 %. 2024 sans effet tant que sn-recettes-fiscales s'arrête en 2022. La figure recettes/PIB et
    l'annexe comptes nationaux gardent sn-tofe-recettes (EDEN, jusqu'en 2023), hors décision.
    Q121 : option A retenue (utilisateur, 28/12) et APPLIQUÉE : serie_rendement de `tva` en segments
    (sn-recettes-fiscales ≤ 2018, sn-mfb-recettes-fiscales ≥ 2019) par `bornes_segments` (core #260) ; figures
    « ce que pèse la fiscalité » prolongées à 2024 (16,2 % du PIB, 92,2 % des recettes, 55,3 % des dépenses).
    Constat (26/12) : 2023 ≠ 2022 dans les deux caches (défaut « 2023 = 2022 » absent) ; mais `sn-tofe-depenses`
    saute de 2 902,9 (2018) à 3 994,7 Md (2019), +38 %, ordre de grandeur de l'écart D1 > D2 signalé : probable
    double compte après 2018. Avant toute figure sur les dépenses : confronter aux rapports d'exécution T4
    (dépenses totales) ou au TOFE DPEE ; ne pas corriger sans source.
    Piste (26/12, 15 min) : RTEB T4 2019, page de synthèse, ligne « TOTAL DEPENSES » : TOTAL DEPENSES exécuté = 3 998,75 Md
    (budget général 3 888,53 + comptes spéciaux 110,23), proche de l'EDEN 2019 (3 994,7) ; 2020 : 3 909,83 (RTEB
    T4 2020) contre 4 318,5 (EDEN), donc pas une simple bascule au périmètre budgétaire. Indécidable sans le TOFE
    DPEE (dépenses totales et prêts nets 2018-2020). Effet : figures « en % des dépenses de l'État »
    (rendement-fiscal, fiscalite-weight) sous-estimées dès 2019 si l'EDEN est gonflé.
    Confirmé par core-uemoa (comptes-nationaux-longs.md § 6, verifie) : tableau 2 d'EDEN incohérent après 2018
    (D1 > D2 de 572 à 1 173 Md, prêts nets nuls, mélange de millésimes probable) ; le FMI (CR 22/8, tableau 4,
    GFSM 2001) reprend le solde TOFE mais donne ses propres dépenses (copies web.archive.org, non capturées).
  - [x] **Q119 c (auteur, 26/12)** — FAIT le 26/12 (PR #112-#114) : `depenses_etat` en segments (EDEN ≤ 2018,
    `sn-mfb-tofe-depenses` ≥ 2019, rupture affichée, courbe interrompue ; core #247-#250), golden recapturé. : vue « en % des dépenses de l'État » arrêtée à 2018 ; chercher la cause du
    saut 2019 et une autre source, rouvrir la vue si une source tient. En cours : option `fin` d'un dénominateur
    demandée à core (26/12), puis « segments » (EDEN ≤ 2018, MFB ≥ 2019, rupture affichée) : à brancher dans
    plan-macro.yml dès fusion.
    Résultat de la recherche (chercheur-sources, 26/12, relu) : CAUSE PROBABLE = mélange de millésimes dans le
    tableau 2 d'EDEN : D1 (KKKFP1023A0AP, notre série) ≠ D2 (KKKFP1024A0AP) dès 2019 avec prêts nets nuls ;
    D2 = TOFE d'avant audit (recettes − D2 = solde caisse EDEN = Cour des comptes tableau 39 = FMI : −537, −903,
    −959) ; D1 colle par endroits aux déficits recalculés après audit (2022-2023) ; l'export EDEN direct du
    27/11 donne encore d'autres valeurs. Ni champ, ni rebasage, ni doublon de sous-lignes ; preuve directe
    (BCEAO, historique des millésimes DBnomics) non lue. SOURCE RETENUE : MFB/MEPC, tableau 14, p. 56 (vérifié
    sur la page) → `sn-mfb-tofe-depenses` / `-recettes` 2019-2024 (scripts/mfb_tofe.py, tests/test_mfb_tofe.py) ;
    pas de 2018 révisé : 2018 reste EDEN (D1 = D2), rupture en 2019. Reports : rapport de surveillance
    multilatérale BCEAO, revues FMI 2023-2025, T4 2022-2024 non rapprochés du tableau 14 ; `sn-tofe-recettes`
    garde EDEN (≈ tableau 14 à ±30 Md : 2020 2 842,7 contre 2 820).
  - [x] DÉCISION (auteur) tranchée (Q119 c) : dénominateur `depenses_etat` après 2018.
    A. statu quo avec avertissement dans la légende (zéro travail ; chiffre probablement faux publié).
    B. remplacer 2019-2024 par les dépenses totales des rapports d'exécution T4 (corpus déjà capturé, source
       nationale) : périmètre budgétaire (budget général + comptes spéciaux), pas « dépenses totales et prêts nets »
       du TOFE : rupture de champ à 2019 à signaler.
    C. arrêter la vue « en % des dépenses de l'État » à 2018 tant qu'un TOFE cohérent (DPEE, ou FMI CR capturé)
       manque.
    Recommandation : C (pas de chiffre douteux publié, pas de rupture de champ) ; B si l'auteur tient à la vue
    récente ; changerait si le TOFE DPEE 2019-2024 devient lisible.
  - [x] Socle core #197 (PR « socle-197-citations ») : marche-travail cite les décrets SMIG 96-154, 2019-103, 2023-1710 ; `cross-checks` : WDI et WEO déclarés `controle_de: sn.pib_nominal` (0,5 %). Ancien report : `uncited-volumes` et `cross-checks`
    (déclarer `controle_de`/`tolerance` au catalogue, p. ex. WDI/EDEN contre sn.pib_nominal). À traiter à la
    prochaine montée de ppg-core (citer les sources ou `[recette] uncited_volumes_allowed`).
  - Règle roadmap (Q83 a) : SHA256SUMS d'un corpus supprimé par la session qui tient le dossier, après
    provenance.csv + `ppg-catalog check` propre + core #195 ; accord de l'auteur à chaque suppression. Le guide ne
    tient aucun dossier de ~/data : sans objet ici sauf délégation. (Suspension du 26/12 levée le même jour.) Corpus `corpus/national-sources` : tenu par la session sources ; le guide y a seulement copié des rapports (27/12).

- [x] (26/12, nettoyage, `ppg-sanity`) ids du catalogue alignés sur les caches : `sn.pib_constant` →
  `sn.pib_volume`, `sn.pib_constant_base2021` → `sn.pib_volume_base2021`, `sn.tofe` → `sn.tofe_recettes`,
  entrée `sn.recettes_fiscales` créée ; les lignes Source des figures « poids de la fiscalité » et « rendement »
  citent désormais les recettes. Restent signalés « orphelins » par ppg-sanity les deux tables longues
  `sn-execution-recettes-detail` et `sn-execution-fnr-detail` (pas des séries) : signalé à core.

## Notes d'environnement

- `socle.plan` n'est pas dans la version du socle épinglée par `uv.lock` (git) : build fait avec
  `uv pip install -e ../../socle-socio-fiscal` + `uv run --no-sync`. À régénérer une fois le socle
  publié/épinglé à une révision contenant `socle.plan`.

## Retiré de la page publiée (2026-12-04, garde-fou anti-jargon du socle)
La section « Ce qui manque » de `site/fr/fiscalite/_annexe_comptes_nation.qmd` est devenue
« Limites des séries » (constat factuel seul). Reports qu'elle portait :
- reconstituer le rendement des impôts directs (IR) et du commerce extérieur (droits de douane),
  lignes vides dans le TOFE EDEN 2018-2022 → annexes budgétaires, DGID/DGD ;
- une fois ces catégories isolées, afficher `structure_recettes_md` (structure des recettes par
  catégorie) et `ratios_prelevements_md` (prélèvements obligatoires stricto sensu).

## 2026-12-07 : rendement par le bloc du socle (non commité)

- `_impots_indirects.qmd` (`sec-tva-rendement`) : la cellule écrite à la main est remplacée par le
  bloc `{type: rendement, ref: tva}` du plan `fiscalite-impots-indirects-plan.yml`
  (`_gen/indirects-tva-rendement.md`) et une figure `figure_rendement` (% du PIB). `plan-macro.yml` :
  `base_pib: 2014`, `unite`, `serie_prix: sn-ipc` (montants aux prix de 2024),
  `denominateurs.recettes_publiques` (sn-tofe-recettes). Table identique à l'ancienne, plus la
  colonne aux prix constants ; golden re-capturé (3 lignes).
- ~~Bloquant avant rendu en CI : push du socle~~ : fait (socle a7d9ac0, verrou relevé) ;
  `ppg-verify-all --all` OK sans `--with-editable`.
- 2026-12-07 : en-tête « Recettes fiscales » au lieu de « Rendement » (`libelles` du rattachement
  `tva`, socle `Rattachement.libelles`) ; golden re-capturé.
- Reste : les citations [@bceaoeden] et [@ansd2024cn] sont passées dans la prose (les sources du
  bloc viennent de la colonne `source` du cache, sans clé bibliographique).

## 2026-12-22 : « Dans les comptes » (P9, non commité)

Fait : `plan-macro.yml` complété (opérations des 3 rattachements existants ; ajout impot-societes,
droits-accises, droits-enregistrement, taxe-fonciere, retraites, prestations-familiales ; `secteurs`),
`scripts/encadres_comptes.py` (ANSD secteurs base 2014, année 2022, `--verifier`), 9 encadrés
`site/fr/encadres-comptes/`, sections `comptes` des 6 plans fiscalité, sections « Dans les comptes »
et de passage dans 8 chapitres fr. Écartés : pib, smig. Reste :
- [x] **Secteur de l'IPRES et de la CSS** (S13 ou S12) : tranché le 22/12 (commit cf77f0d, lecture du guide : S13,
  `secteur_verse: [apu]` renseigné ; à revoir si l'ANSD publie un classement écrit). Case périmée cochée le 27/12. Indice ANSD : note
  « Les comptes des secteurs institutionnels et les TCEI du Sénégal 2014-2019 » (mars 2022, p. 15),
  cotisations « recouvrées par la CSS, l'IPRES et le FNR » rattachées aux cotisations reçues par les
  APU (298,1 Md en 2019 = D.61 S13 du classeur). Puis renseigner `secteur_verse` de retraites et
  prestations-familiales.
- [x] Clés bibliographiques créées (27/12) : `ansd2024secteurs` (classeur du 24/12/2024) et `ansd2022secteurs`
  (note de mars 2022 ; « avril 2022 » de plan-macro.yml corrigé : la couverture dit mars) ; 8 passages convertis.
- [ ] Écart 2022 de 121,4 Md entre D.2 + D.5 reçus par S13 et les recettes fiscales du TOFE : à expliquer.
  27/12 (comptable-national, 30 min) : non expliqué. D.2 + D.5 reçus par S13 = 3 180,1 Md (0S1003) ; recettes
  fiscales de l'État 2022 = 3 058,7 (EDEN 2026-11-27), 3 135,5 (EDEN 2025-03-19), 3 133,95 (rapport d'exécution
  budgétaire T4 2022, p. 2, vérifié) ou 3 331,2 (lois de règlement, Cour des comptes, audit 2019-2024, tableau 1
  p. 11 — à revérifier, fichier non conservé). L'écart ANSD − miroir varie de +22,8 à +192,9 Md (2017-2022) :
  pas une simple différence de champ. Champ S13 = État + collectivités + sécurité sociale + ODAC (note de mars
  2022, p. 15, qui définit les recettes fiscales comme D.21 + D.29 + D.5). Trancheraient : impôts propres des
  collectivités 2022 (DGCPT), note de passage TOFE → S13 de l'ANSD, TOFE des APU consolidées, motif de la
  révision EDEN 3 135,5 → 3 058,7.
- [ ] Montants budgétaires par dispositif : IR, IS, TVA, douane, accises chiffrés (encadrés, 2022),
  enregistrement (2017-2021 PLR, 2024-2025 tableau 3, pas 2022) ; restent foncier (collectivités, hors
  budget de l'État), pensions IPRES, prestations CSS (état au 28/12).
  - [x] FNR chiffré (28/12, branche fnr-execution) : `data/seriescache/sn-execution-fnr-detail.csv`
    (saisie des tableaux « Situation d'exécution du FNR » des rapports T4 2019-2025, page et millésime par
    ligne, dernière publication retenue), `execution.tableau_fnr`, § sec-retraites-agents_publics-fnr-execution,
    clés mfbexec2019t4 (nouvelle), mfbexec2021t4 (nouvelle, date = métadonnée PDF) au volume retraites ;
    test tests/test_execution_fnr.py (valeurs retrouvées sur la page du PDF, solde bouclé).
  - [ ] FNR, révisions inexpliquées : 2019 (recettes 132,24 → 113,4 ; dépenses 107,72 → 99,1, rapport 2020
    « sur la base des ordonnancements ») ; 2023 (dépenses 128,229 → 139,282, rapport 2024 « liquidations »).
    PLR lues (28/12, branche fnr-plr, tableau tbl-fnr-plr) : la PLR 2019 confirme le premier rapport (dépenses
    107,72 ; recettes 130,25), pas la révision ; en 2020-2021 les PLR dépassent les rapports de 9 à 15 Md
    (passage non décrit). PLR 2017 : colonnes ambiguës, non versée. Pas de série FNR au catalogue (tableau rendu par le module, pas de figure).
  - [ ] `serie_rendement` des retraites (plan-macro.yml) laissée vide : le FNR seul ne couvre pas l'IPRES.
  Piste (27/12) : rapports d'exécution budgétaire T4 2022, 2024, 2025 et PLR 2021 déjà au corpus de
  sources-afrique-ouest (registre.yml, `sn-rapport-execution-budget-*`) ; T4 2022, p. 2 et annexe 1 : recettes
  fiscales 3 133,95 Md, détail par impôt à extraire (extracteur-tableaux) pour les `serie_rendement`.
  Fait (27/12, branche recettes-par-impot) : `scripts/execution_recettes.py` → table longue
  `data/seriescache/sn-execution-recettes-detail.csv` (149 lignes) + 22 séries (familles `sn-execution-msfp-*`
  : annexes 1 des rapports 2022-T4 p. 26 et 2024-T4 p. 23, années 2021, 2022, 2024 ; `sn-execution-admin-*` :
  tableau 3 du rapport 2025-T4 p. 12, années 2024-2025 ; `sn-plr-*` : PLR 2021 annexe I p. 30), au catalogue.
  `serie_rendement` branchées : IR (A1111), IS (A1112), douane (A1151), accises (A1142), enregistrement
  (administrative). Contrôles : `data/controles/sn-execution-recettes-controles.csv` (totaux bouclés ; A1145
  n'inclut pas A11451 en 2021 et 2024 ; A1141 et A114 dépassent leurs sous-postes imprimés).
  Reste :
  - [x] Rendement IR et IS rendu (27/12, branche rendement-ir-is) : § sec-ir-rendement et sec-is-rendement,
    clés `mfbexec2022t4`, `mfbexec2024t4`, `mfbexec2025t4`, module `reperes_senegal.execution`, encadrés
    « Dans les comptes » IR/IS chiffrés (crochet `guide_amounts`, scripts/encadres_montants.py).
  - [x] Rendre de même la TVA, la douane, les accises et l'enregistrement dans leurs chapitres (branche
    `rendement-indirects`) : § sec-tva-rendement-execution (A11411 ; tableau 3 : TVA intérieure hors
    pétrole, pétrole, import ; somme « calcul »), sec-douane-rendement (A1151 ; droits de porte, PSE,
    COSEC, PROMAD), sec-accises-rendement (A1142 ; taxe spécifique pétrole et taxe sur la consommation
    hors pétrole, non dites accises), sec-enregistrement-rendement (tableau 3 seul) ; fonction
    `execution.tableau_admin_lignes` ; encadrés tva, droits-douane, droits-accises chiffrés (2022).
  - [x] Encadré `droits-douane.md` inclus dans _impots_indirects (§ sec-indirects-comptes), après
    celui de la TVA : les deux diffèrent désormais par le montant chiffré (28/12, branche encadre-douane).
  - [x] Commentaire de plan-macro.yml (bloc accounts_boxes) : déjà à jour (IR, IS, TVA, douane, accises).
  - [x] Annexe 1 2024, colonnes TRIM_3/TRIM_4 : la colonne imprimée « TRIM_3_2024 » reproduit l'année
    2023 (erreur d'en-tête, contrôlée sur 19 lignes contre le rapport T4 2023) ; 1 164,58 est la TVA 2023.
    Baisse 2020 de la TVA (−68,48) et de la douane (−36,40) : expliquées par le rapport T4 2020, pp. 4-5
    (COVID-19, mesures de soutien), citées (28/12). Reste sans source : la baisse 2024 de la TVA
    (1 164,58 → 1 141,16) ; le rapport T4 2024 ne la commente pas (recherche par mots-clés).
  - [x] Clés `mfbplr2017` à `mfbplr2021` (date : métadonnée du PDF, documents non datés) ; § « La
    rubrique 716 des projets de loi de règlement, 2017-2021 » du chapitre enregistrement
    (`execution.tableau_plr`). Reste : périmètre de la rubrique 716 en 2021 (intitulé « Droits
    d'enregistrement et taxes assimilées », 101,77 Md contre 40,19 en 2020) non expliqué.
  - [x] Sigles PSE, COSEC, PROMAD développés (liste des sigles du rapport T4 2025, p. 5).
  - [ ] Contenu de A1151, A1142, A1133-A1134 : aucune table de passage NBE → MSFP dans le corpus
    (documentaliste, 28/12). Cité depuis (clé `mfbvm2025`, p. 25) : « droit de porte » = droit de douane
    + redevance statistique. Non cités : codes 7171 droit de douane,
    7172 redevance statistique, 7174 COSEC, 717903 PROMAD, 7198 PSE (classé avec le FSIPP 7197, hors
    bloc 717x) ; PSE fixé par le décret 2011-170 (voies et moyens PLF 2024, p. 27).
  - [x] Décision de l'utilisateur (27/12) : le rattachement TVA reste sur l'agrégat des recettes fiscales
    (figure « ce que pèse la fiscalité ») ; la TVA propre est montrée à part (sec-tva-rendement-execution).
  - [x] 2023 manquant : rapport T4 2023 capturé (clé `mfbexec2023t4`, annexe 1 p. 28), ainsi que le
    rapport T4 2020 (clé `mfbexec2020t4`, années 2019-2020) ; séries annexe 1 continues 2019-2024 ;
    PLR 2017-2021 lus (`sn-plr-*`). Restent PLR 2022-2023 à capturer. Accord de l'utilisateur (27/12) pour les écrire dans ~/data (sources-afrique-ouest, par les
    commandes de collecte du socle, sur une branche puis PR).
  - [ ] Périmètres MSFP ≠ administratifs, à instruire : 2024, IS 610,76 (A1112) contre 420,2 ; douane
    498,36 (A1151) contre droits de porte 411,2 (+ PSE 18,7, COSEC 27,8, PROMAD 45,9 = 503,6, pas égal).
    Instruction du 28/12 (documentaliste, corpus seul) : INDÉCIDABLE, aucun rapport n'expose le passage.
    Pistes non vérifiées : A1112 « impôts sur les sociétés et autres entreprises » plus large que la
    ligne IS ; total
    des impôts directs 1 326,3 (tableau 3) contre A111+A112+A113 = 1 389,6 (reclassement). Non lus :
    commentaires IS des rapports T4 2024/2025, voies et moyens 2024 (détail 7149), PLFR 2026, LFI
    2021-2022, décret de nomenclature budgétaire. Voie directe : DPB du MFB (envoi à un tiers) : Décision de l'utilisateur (28/12) : pas d'envoi ; en sommeil.
    Instruction du 28/12 (suite, documentaliste, vérifié) : piste 7149 INVALIDÉE — 138,30 Md est la
    projection 2026 (voies et moyens PLF 2025, tableau p. 17 : « 7149 – Autres impôts directs 0 | 3,90 |
    138,30 | 182,11 » pour 2024-2027) ; 714 = 0,06 Md en LFI 2024 (voies et moyens PLF 2024, p. 14 : CGU, CGF,
    autres). Le rapport T4 2024 ne commente pas l'IS ; aucun tableau NBE → MSFP dans les voies et moyens
    2021, 2022, 2024, PLFR 2026. Calcul (non preuve) : A1111 659,22 < IR 747,7 du tableau 3 (−88,5) et
    A1112 − IS = +190,6 : reclassement probable entre A1111, A1112 et IRVM/IRCM (95,9), CFCE (50,5), non
    établi. Douane : PSE+COSEC+PROMAD (cordon douanier, T4 2025 p. 15-16) + droits de porte = 503,6 contre
    A1151 498,36 ; aucune combinaison partielle ne tombe juste ; écart 5,2 Md inexpliqué. IS et douane :
    INDÉCIDABLE sur le corpus. Le rapport T4 2024 n'a pas de tableau par impôt hors de l'annexe 1 (vérifié) :
    pas de comparaison de révisions possible. En sommeil (DPB : pas d'envoi, décision du 28/12).
- [x] Rattachements confirmés (28/12) par le SCN 2008 (clé `scn2008`, version française) : taxe-fonciere en
  D.29 (§ 7.97 b ; propriétaires-occupants compris, § 8.63 a ; reste en D.59), droits-enregistrement en D.21
  (§ 7.96 d ; successions et donations en D.91, § 10.207). Nuance : timbres résiduels (documents officiels,
  chèques) en D.29 (§ 7.97 e) ; baux et actes de sociétés non nommés par le SCN (lecture du guide). `ppg-generate` réécrit les figures du barème IR et
  du rendement (couleurs) sans changement de source : écarts du socle installé, non retenus.
