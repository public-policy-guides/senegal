# Bilan chronologique des manques — Sénégal (guide, modèle, lab), 26/12/2026 (fichier daté du 28/12 par erreur, renommé le 26/12)

> Dates : les mentions du 27/12 au 31/12/2026 sont des étiquettes de session erronées (vérifié le
> 26/12/2026 : aucun commit après cette date) ; l'historique git fait foi pour dater une entrée.

Du présent vers le passé. Pour chaque période : ce qui manque au **guide** (repères socio-fiscaux), au **modèle**
(openfisca-senegal 0.29.17) et au **lab** (instances publique et protégée). Sources : backlogs du guide
(`docs/notes/backlog-*.md`), `docs/notes/depouillement-ir-tva-2020-2026.md`, backlog de deploy
(`public-policy-labs/deploy/docs/notes/backlog.md`), vérifications du 28/12 sur le modèle.
« En sommeil » = sans source trouvée après recherches bornées ; « décision » = tranchée par l'utilisateur.

## 1. 2024-2026 : la période courante

- **Guide**
  - J.O. absents du corpus : n° 7857-7871 (oct.-déc. 2025) et 7922-7938 (juil.-oct. 2026) ; une loi fiscale de
    fin 2025 ou une LFR 2026 peut s'y trouver (téléchargement dans ~/data : accord requis).
  - Veille des LF 2024-2026 faite pour l'IR et la TVA seulement (aucune modification du barème ni du taux) ;
    pas pour l'IS, les accises, l'enregistrement, la taxe foncière, les cotisations.
  - Montants : séries administratives 2024-2025 et MSFP 2019-2024 ; **baisse de la TVA en 2024 inexpliquée** ;
    périmètres MSFP ≠ administratifs (IS 610,76 contre 420,2 ; douane 498,36 contre 503,6) **indécidables** sur le
    corpus (pas de table de passage NBE → MSFP ; envoi à la DPB refusé, décision du 28/12).
- **Modèle** : paramètres de 2022-2023 prolongés sans veille des LF 2024-2026 hors IR/TVA ; dernier SMIG au
  2023-07-01. Année « sûre » des cas types : **2023** (réponse à Q22).
- **Lab** : public sn en 0.29.15 (cas types 2023) ; protégé sn en 0.29.10 jusqu'à Q23 (alignement après le 02/01).
  Aucune microdonnée postérieure à 2021.

### Bilan des paramètres 2024-2026 (26/12, juriste, demande de roadmap)

Lus : LF 2024 (loi 2023-18, J.O. 7687), LF 2025 (loi 2025-02), loi 2025-17 du 27-09-2025 (J.O. 7853 du
02-10-2025, pp. 1273-1274, effet 04-10-2025), LF 2026 (loi 2025-19, J.O. 7873) ; projet de LFR 2026, PLF 2027,
DPBEP 2027-2029, rapport annexé à la LFI 2026 (corpus `senegal/corpus/national-sources`). Statut : « vérifié » = lu
dans la loi publiée ; « projet » = PLFR/PLF non voté (rien à créer).

| Impôt | 2024-2026 | Statut | Modèle (openfisca-senegal 0.29.18) |
|---|---|---|---|
| IR, TVA | aucune mesure (barème, 18 %) | vérifié (dépouillement 2020-2026) | à jour |
| IS 30 %, CGU, IRVM/IRC, contribution foncière | aucune mesure trouvée | — | à jour par défaut |
| IMF | projet LFR 2026 art. 28 (planchers/plafonds par service) | projet | 2012 seulement |
| Tabac | 70 % au 15-01-2025, 100 % au 04-10-2025 (art. 434) | vérifié (loi 2025-17, art. 7) | à jour |
| Alcool | 65 %, 40 % local (art. 413) | vérifié (loi 2025-17, art. 6) | à jour |
| Véhicules (art. 439) | taxe étendue à tous les véhicules importés | vérifié (loi 2025-17, art. 8) | assiette non modélisée |
| Timbre des quittances (art. 516) | 1 % en espèces (2025) ; projet : 0 sous 100 000 F | vérifié / projet | pas de paramètre |
| Transferts d'argent (art. 395-399 ter) | 0,5 % plafonné à 2 000 F (2025) ; projet : abrogée, contribution 8-10 % du CA | vérifié / projet | pas de paramètre |
| Jeux de hasard (art. 212 quater, quinquies) | 20 % et prélèvement de 20 % sur les gains (2025) | vérifié (loi 2025-17, art. 2-3) | pas de paramètre |
| Enregistrement (art. 537) | projet : droits fixes et 0,80 % | projet | 2015 |
| IPRES | 14 % / 6 %, plafonds 432 000 et 1 296 000 F | annoncé (DPBEP, tabl. 13, p. 76) | 2022-06-01, cohérent |
| CSS PF | plafond 63 000 F | annoncé (DPBEP) | cohérent |
| SMIG | aucun décret après le 2023-1710 trouvé (tiers : aucun) | absence constatée, non prouvée | 2023-07-01 |

Conclusion : **année sûre = 2025** pour l'impôt direct et les cotisations (aucun changement 2024-2026 trouvé
dans les lois lues) ; pour les accises, 2025 change le 04-10-2025 (tabac). Les taxes nouvelles de 2025
(transferts d'argent, jeux, timbre) sont des impôts indirects : règle commune des modèles (roadmap, 26/12) = cadre
CEQ, pas le modèle pays ; rien à créer dans openfisca-senegal. Réserves : J.O. 7857-7871 (oct.-déc. 2025) et
7922-7938 (2026) absents ; LFR 2026 non votée à notre connaissance ; taux CSS AT/maladie 2024-2026 non vérifiés ;
annexe fiscale du PLF 2027 non lue. Côté guide : ces taxes de 2025 ne sont pas documentées (report au backlog).

Compléments du 26/12 (après-midi) :
- **J.O. 7857-7871 (oct.-déc. 2025)** : absents du listing de vie-publique.sn (dernier numéro 2025 en ligne :
  7856). **J.O. 7922-7935 (août-sept. 2026)** en ligne (7936-7938 absents), lus dans /tmp (sommaires p. 1-2,
  OCR 200 dpi ; 7931 et 7932 ont une couche texte) : aucune loi de finances ni modification du CGI ou des
  cotisations ; seul texte fiscal, l'arrêté conjoint n° 019972 du 17-07-2026 fixant la liste des matériels et
  prestations agricoles exonérés de TVA (art. 361, al. 26 du CGI), J.O. 7933, p. 1726 (liste d'exonération,
  taux inchangé ; OCR du sommaire, non vu sur l'image). Capturés le 26/12 (accord de l'utilisateur, option A).
- **Taux CSS AT/MP et maladie (IPM) 2024-2026** : la loi 2026-19 (J.O. 7932) abroge la loi 73-37 et la loi
  75-50 (art. 326) et renvoie les taux à un arrêté du ministre (art. 74) ; aucun arrêté de taux trouvé dans les
  sommaires lus. Modèle inchangé (AT 1 à 5 % ; IPM 2 % + 2 % au minimum, plafond 250 000 F depuis 2013).
- **Taxes de 2025** (transferts d'argent, jeux, timbre des quittances) : documentées (§ sec-indirects-2025,
  PR #106) ; produit 2025 : 4,2 Md (RTEB T4 2025, pp. 12 et 16).

- **LFR 2026 EN VIGUEUR** (constat du 26/12, après le bilan ci-dessus) : rejetée par l'Assemblée le 03-11-2026,
  mise en vigueur par le **décret n° 2026-2416 du 19-11-2026** (Constitution, art. 68 al. 5 ; scan de 4 p. sur
  archives.sn, SHA256 b08bfb25…, lu par OCR). Le projet annexé est celui déposé le 18-09-2026 =
  `sn-plfr-2026.pdf` du corpus (métadonnées du PDF). Mesures fiscales (art. 27-31) : TTA abrogée ;
  art. 220 ter → contribution de solidarité économique des opérateurs de monnaie électronique (8/9/10 % du CA) ;
  IMF (art. 40) : min./max. par service (1 M/10 M GE ; 500 k/5 M ME ; 250 k/5 M DSF) ; timbre des quittances :
  dispense ≤ 100 000 F, 1 % au-delà ; art. 537 réécrit à tarifs inchangés. Documenté : § sec-indirects-2025,
  étapes `lfr-2026` (IS) et 2022-2026 (enregistrement). Le « projet » du tableau ci-dessus est donc en vigueur.
  Modèle : IMF à un seul min./max. (500 k/5 M, valeurs des moyennes entreprises) ; mise à jour au backlog.

## 2. 2013-2023 : le CGI de 2012

- **Guide**
  - Corpus J.O. **2016-2019 absent** (le corpus saute de 2015 à 2020) : LF 2020 (loi 2019-17) et LFR 2020 non lues.
  - Date d'effet du barème IR de la LFR 2022 conventionnelle (revenus 2022 ; pas de clause d'effet).
  - Écart 2022 de 121,4 Md entre impôts reçus par les APU (comptes nationaux) et recettes du TOFE : inexpliqué.
  - PLR 2022-2023 introuvables ; révisions inexpliquées du FNR (2019, 2023) ; rubrique 716 en 2021.
  - Prestations familiales et pensions : **montants sans texte identifié** (allocation 2 600 F aujourd'hui ;
    pensions IPRES) ; `serie_rendement` des retraites vide.
- **Modèle**
  - **Bogue bloquant (vérifié le 28/12)** : `salaire_brut` (`inversion.py`) n'a qu'une formule, celle de
    l'ancien CGI, qui lit `abattement_forfaitaire` (sans valeur depuis 2013) → `ParameterNotFoundError` pour
    toute année ≥ 2013. Bloquait l'inversion net → brut de l'EHCVM 2021 (LAB-24). **Corrigé dans 0.29.16** (PR #149, PyPI) : formule
    CGI 2012 exacte ; au passage, la branche « cadre » (toutes années) appliquait le barème des cotisations au lieu
    de son inverse → résultats changés pour les cadres sur l'ESPS 2011 (deploy prévenu pour Q23).
  - **Test par année** (0.29.17, PR #150, leçon 1 appliquée) : toutes les variables calculent pour 2011-2025 dans
    les deux modes ; il a corrigé la réduction famille avant 2013 et le calcul direct (revenus bruts non déclarés).
  - Pas de paramètre de prestation (familiales, retraites) : rien à créer sans texte daté.
  - Indépendants : CGU seule ; BIC hors modèle (décision A du 28/12).
- **Lab** : EHCVM Sénégal 2021 bloquée (bogue ci-dessus, puis harmonisation TaxeIneq : transferts publics, CGU,
  secteurs = questions aux coauteurs du 07/01) ; pas de builder SEN 2018 ; **note de généalogie de l'EHCVM**
  préalable à toute mise en ligne (règle du 26/12) ; mise en ligne provisoire refusée (décision (a) du 26/12).

## 3. 1993-2012 : l'ancien CGI (loi 92-40)

- **Guide**
  - J.O. 5476 (CGI 1992) non lu (pas de démarche, décision du 26/12) → dates « au plus tard » : fonciers 20 % et
    frais professionnels 10 % (revenus 1993), abattements de la loi 95-06 (revenus 1995) ; abattement fixe de
    1 800 000 F d'avant 1996 indécidable.
  - Prélèvement communautaire de solidarité (PCC) : « 2003 au plus tard ».
  - CSS : textes du plafond PF 63 000 F (≈ 2004), du taux PF 7 % (avant 2003) et de l'allocation 1 600 → 2 250 F
    (2005) **introuvables** : sommaires des J.O. 6081-6257 (2003-2005) lus sans résultat (sauf 6130, 6149, 6151,
    6231 sans PDF) ; restent le plein texte, 2006-2007, 1994-2002.
- **Modèle** : PF 7 % / 63 000 F datés de 1950 (convention de la branche ceq ; statu quo A du 27/12, les valeurs
  de 1973 sont en note) ; BIC 25 % de l'ancien CGI hors modèle (décision A).
- **Lab** : le protégé calcule sur l'**ESPS 2011 harmonisée TaxeIneq** (fichiers dérivés et détenus, pas le lot
  brut de l'ANSD) : généalogie à documenter ; 2011 relève de l'ancien CGI, moins bien daté que 2013+.

## 4. 1960-1992 : des indépendances au CGI de 1992

- **Guide** : détail des recettes par impôt absent (les données de Cogneau ne donnent que des codes de source ;
  pistes publiques : ICTD/UNU-WIDER GRD 1980+, BCEAO, archives du FMI 1961-1979) ; impôts directs 1993 non
  ventilés ; J.O. 1994-2002 non lus pour le 7 %. Chantier en pause (rendement faible).
- **Modèle** : rien avant 1973 sauf dates conventionnelles ; valeurs de la loi 73-37 (PF 6 %, 60 000 F) en note
  seulement.
- **Lab** : sans objet (pas d'enquête).

## 5. Période coloniale

- **Guide** : backlog vide ; encadré chiffré « douane de l'AOF » non rédigé (décision A du 28/12 : série fédérale,
  unités non comparables).
- **Modèle, lab** : sans objet.

## Leçons transposables aux autres pays

1. **Tester chaque formule sur chaque année d'enquête** : un paramètre qui s'éteint (valeur `null`) casse
   silencieusement toute formule non découpée par régime (cas de `salaire_brut`). Un test « calcul de toutes les
   variables d'entrée pour chaque année d'enquête » attraperait ce cas ; à mettre au socle des modèles.
2. **Trous du corpus J.O. d'abord** : dresser la couverture par année avant toute veille ; les trous (ici 2016-2019,
   fins 2025-2026) font les « dates au plus tard ».
3. **Recherche par sommaires = plafond de rendement** : trois lots nuls ne prouvent pas l'absence ; noter
   « en sommeil » et la voie lourde restante (plein texte) plutôt que relancer.
4. **Montants budgétaires** : la présentation MSFP des rapports d'exécution et le tableau administratif ne se
   raccordent pas sans table de passage ; le documenter comme indécidable au lieu de forcer un rapprochement.
5. **Année sûre des cas types** par pays (sn 2023, ci 2024, ml 2016-2026) : la dériver des dates des derniers
   textes vérifiés, pas de l'année courante.
6. **Généalogie des enquêtes** avant tout choix de lot (règle du 26/12) : les labs protégés tournent sur des bases
   harmonisées dérivées.
