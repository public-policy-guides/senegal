# Backlog — cotisations sociales & quotient familial

> Dates : les mentions du 27/12 au 31/12/2026 sont des étiquettes de session erronées (vérifié le
> 26/12/2026 : aucun commit après cette date) ; l'historique git fait foi pour dater une entrée.

Ajouts (non committés, git laissé prêt pour relecture humaine) :

- Volume `fiscalite` : nouveau chapitre `_quotient_familial.qmd` (parts, art. 174-178 CGI ;
  barème de réduction pour charge de famille ; plafond 43 % loi 2022-19). Source **vérifiée**.
- Nouvelle partie « III. La protection sociale » / volume `cotisations-sociales`
  (`index.qmd`, `_ipres.qmd`, `_css.qmd`, `_glossaire.qmd`). Cadre : Code sécu loi 73-37.
- Glossaire : ajout `charge-de-famille`, `ipres`, `regime-cadres`, `css`, `smig`.
- `references.json` : `cgi2012` (fiscalite) ; `codesecu1973`, `cleiss2026` (cotisations-sociales) ; le 2026-12-03, `cleiss2026` retiré,
  ajout de `codesecu2026`, `ccnenseignementprive2018`, `ndamli2026`.

## Trous / reports à traiter

- **CLEISS remplacé (2026-12-03).** Tous les taux/plafonds reposent désormais sur des sources
  nationales (portail officiel CSS-IPRES, JO n° 7279, loi 73-37 au JO n° 4308, Code 2026 au JO
  n° 7932) : voir `sources-nationales-cotisations.md`. Restent à reconstituer : délibérations du CA
  de l'IPRES (dont relèvement à 432 000 FCFA, 25/02/2022 *annoncé*), arrêté des maxima (art. 74
  Code 2026), décrets PF 7 % / plafond 63 000 / allocation 2 600, barème AT/MP par activité.
- **Code de la sécurité sociale 2026 (loi n° 2026-19).** Abroge la loi 73-37 : pages du volume
  corrigées ; **glossaire** (`glossaire.yml` : entrées CSS, IPRES) cite encore la loi 73-37 comme
  cadre — à mettre à jour (glossaire partagé, non touché ici).
- **`ppg-corpus verify` destructif** sur `sources/citations-jo.yml` (réécrit tout, perd
  commentaires et pages constatées) : à corriger dans le socle ; ne pas lancer sans relire le diff.
- **Effectifs IPRES (`annonce`).** ≈567 000 cotisants, ≈111 000 pensionnés (2023) : chiffres de
  presse citant DST/ANSD, non vérifiés sur source primaire (l'ANSD refuse la lecture automatique).
  Cités une seule fois avec caveat explicite dans `_ipres.qmd`.
- **Cotisations sociales en % du PIB (`à reconstituer`).** Non trouvé : aucune série publiée.
- **Barème de réduction pour charge de famille.** Repris tel quel de la source vérifiée ; non
  branché au modèle OpenFisca (chapitre en tableaux markdown, sans import du modèle).
- **Glossaire partagé.** Les nouvelles entrées sont dupliquées dans les trois volumes (même
  mécanisme que l'existant) ; report socle déjà noté dans backlog-migration-multibook.md.

## État build

`ppg-structure` + render (fiscalite avec modèle, cotisations-sociales sans) + `ppg-assemble`
OK. Aucune mention « openfisca » dans `site/_site`. `ppg-deploy verify --render` → **OK**.

## Reports du dépouillement retraites et accises (2026-12-03)

Détail dans `docs/notes/depouillement-retraites-accises.md` (section « Reports ») :
valeur du point et pension minimale IPRES (seule source : CLEISS, `annonce`) ; décret du
relèvement à 60 ans (2015) ; loi 81-52 et loi 2002-08 (FNR : 12 %/23 %, annuités, limite d'âge)
non lues ; décrets d'application du Code de 2026 ; accises : tabac 2013-2017 (40 % supprimé ?),
LF 2019-2020 non contrôlées, cosmétiques 2013-2019. Sites bloqués : ipres.sn, fnr.sn,
drh.finances.gouv.sn (503), sentresor.org (maintenance), jo.gouv.sn, budget.sec.gouv.sn.

## Dates des taux CSS (27/12)

Modèle (openfisca-senegal 0.29.13) : `css.prestations_familiales.taux` = 7 % et `plafond_mensuel` = 63 000 F
depuis 1950-01-01 (date de la branche ceq), alors que la loi 73-37 fixe 6 % (art. 142) et 60 000 F (art. 137)
au 1973 (vérifié, J.O. n° 4308). Aucun texte national de relèvement trouvé (deux recherches bornées du 27/12).
Pistes d'un tiers (SSA, Social Security Programs Throughout the World, non citable) : 7 % dès l'édition
2002-2003 ; plafond 63 000 F « last adjusted in January 2004 » (éd. 2004-2005) ; allocation 1 600 F (2003),
2 250 F (avril 2005), 2 600 F aujourd'hui.
- [ ] Lire en entier les J.O. 2003-2004 (scans de 27 à 34 Mo, OCR ; sommaires des n° 6141 à 6153 seulement vus,
  sans résultat) pour le décret du plafond ; J.O. 2005 pour l'allocation de 2 250 F ; J.O. 1995-2002 pour le 7 %.
  Lot du 28/12 (documentaliste, OCR des sommaires p. 1-2 à 200 dpi) : n° 6100-6129, 6131-6140 (2003) et 6154-6167
  (2004) examinés, plus 6141-6153 déjà vus : AUCUN texte sur le plafond CSS ni le taux PF (faux positifs : prix
  plafond des hydrocarbures, régies d'avances). Sans PDF sur le site : 6130, 6149, 6151. Restent : 6081-6099
  (janv.-avr. 2003), 6168-6198 (juil.-déc. 2004), 2002 et 1994-2001 (pour le 7 %). L'absence aux sommaires ne
  prouve rien (décret non publié, intitulé général « modifiant le décret 75-455 », circulaire CSS). Pistes : texte
  intégral 250 dpi des décrets de 2004 visant l'art. 137 ; décret SMIG 2003-2004. Option A maintenue.
  Lot 2 du 28/12 (documentaliste, même méthode) : n° 6081-6099 (2003) et 6168-6198 (2004), 50 sommaires, AUCUN
  texte (faux positifs : prix plafond des hydrocarbures 6171, 6086, 6087, 6096, 6099). Couverture : 6081-6198 sauf
  6130, 6149, 6151 (sans PDF). Restent : J.O. 2005 (2 250 F), 2002 et 1994-2001 (7 %), texte intégral des décrets
  2004. Rendement nul sur deux lots : en sommeil.
  29/12 : repasse indépendante du lot 2 (75 PDF, doublons du site compris, OCR p. 1-2) : même résultat, aucun
  texte CSS/PF (faux positif SIPRES, J.O. 6189). Ne pas relancer : piste close pour les sommaires 2003-2004.
  Lot 3 du 28/12 (J.O. 2005, n° 6199-6257 sauf 6231 absent du listing, sommaires p. 1-3) : AUCUN texte sur
  l'allocation 2 250 F, le plafond ni le taux PF (faux positifs : prix plafond, régies, nominations d'inspecteurs).
  Pistes non suivies : 2006-2007, actes CSS (conseil d'administration, circulaire), plein texte mars-juin 2005,
  n° 6231 ailleurs. Trois lots nuls : en sommeil (recherche plein texte = chantier lourd, à rouvrir sur demande).
- [x] Archives SSPTW (29/12) : ssa.gov refuse (403) ; édition 1999 lue sur la Wayback Machine
  (`web.archive.org/web/2005id_/http://www.ssa.gov/policy/docs/progdesc/ssptw/1999/senegal.pdf`, p. 312, tiers non
  citable) : PF **7 %** employeur, plafond **60 000 F**/mois (PF et AT/MP), allocation 1 000 F (750 F au-delà du
  6e enfant), « Current laws: 1973 and 1991 » (1991 = loi 91-33, statut de la CSS, déjà cité). Donc : le 7 % est
  antérieur à 1999 (relèvement entre 1974 et 1998, à chercher dans les J.O. 1974-1998, pas en 2003-2004) ; le
  63 000 F est postérieur à 1999 (cohérent avec « janvier 2004 »). Éditions antérieures à 1999 absentes de la
  Wayback (index CDX en échec) ; HathiTrust (éd. 1989-1997, documents fédéraux) non essayé. Le code consolidé de
  vie-publique.sn (`code-securite-social-senegal.pdf`) ne donne aucun taux (fixés par décret). Option A inchangée.
- [x] SSPTW 1987-1997 (archive.org, plein texte OCR `…/<id>_djvu.txt`, tiers non citable ; documentaliste,
  26/12) : PF employeur **6 %** dans les éd. 1987 (`socialsecuritypr00unit`), 1989 (`_0`), 1991 (`_1`), 1993
  (`_2`, plafond 60 000 F, loi 1973 seule) ; **7 %** en 1995 (`ssptw1995`, OCR « 796 », à confirmer sur l'image)
  et 1997 (`_3`, 60 000 F, « 1973 and 1991 »). Relèvement donc **vers 1993-1995** (dévaluation de janvier 1994 :
  piste la plus forte). Mécanisme (vérifié, Code consolidé vie-publique.sn, art. 137 et 142 réd. loi 97-05,
  pp. 21-22) : depuis 1997, taux PF/AT et plafond fixés par le **conseil d'administration** dans la limite d'un
  **arrêté conjoint** ; d'où l'absence de décret en 2003-2005 (acte = arrêté ou délibération). Décret 75-455 =
  IPRES (NATLEX 14570), hors sujet. Reports : éd. 1975-1985 non lues ; NATLEX bloqué (403) ; texte « 1991 »
  non identifié ; arrêtés conjoints post-1997 (taux maximum, plafond 63 000 F).
- [x] Lots J.O. 1993-1995 (documentaliste, 26/12, sommaires p. 1-3 à 200 dpi) : 1994 entier (n° 5559-5614 sauf
  5572 absent du listing), 1995 entier (5522, 5615-5668 ; 5638 mal océrisé), 1993 n° 4946, 5501-5551 (5510,
  5523, 5534 absents ; 5552-5558 non conclus) : AUCUN texte sur le taux PF. Pistes non suivies : loi 93-23 du
  2-9-1993 « portant modification de taux… » (n° 5539, probablement fiscale) ; arrêté interministériel 4953
  MTE-DTSS (n° 5644, rentes AT 1994, hors sujet) ; corps des numéros (l'acte peut être un arrêté non cité au
  sommaire) ; délibérations du conseil d'administration de la CSS. Quatre lots nuls : EN SOMMEIL.
- [x] **Décision de l'utilisateur, 27/12 : option A (statu quo)** ; les notes des paramètres citent déjà 6 % et 60 000 F en
  1973 (loi 73-37), donc le modèle ne change pas ; à revoir quand les J.O. 2003-2004 auront été lus. Valeurs du modèle avant le relèvement. Options :
  A. statu quo (7 % / 63 000 dès 1950) : aucune date inventée, mais faux pour 1973 au moins ;
  B. 6 % / 60 000 au 1973-08-04, 7 % / 63 000 « au plus tard » au 2020-03-07 (J.O. n° 7279, seule source
     nationale datée) : conforme à la règle des sources, mais probablement faux de 2004 à 2019 ;
  C. 6 % / 60 000 au 1973-08-04, puis 7 % et 63 000 aux dates du tiers (2003, 2004-01-01) : plus proche du
     réel, mais repose sur un tiers non citable.
  Recommandation : A en attendant la lecture des J.O. 2003-2004 (B fausserait les années où le modèle sert,
  enquêtes EHCVM 2018-2022) ; ajouter seulement une note au paramètre sur les valeurs de 1973. Changerait si
  l'on simulait des années antérieures à 2003 (alors C, à titre provisoire, ou B).

## Références du modèle non datées, palier C (27/12, openfisca-senegal 0.29.21)

Restent non datées faute de texte lu (en sommeil) : CSS `accidents_travail` (1973-08-04 = date de publication au
J.O. de la loi 73-37, pas forcément date d'effet) ; `prestations_familiales` plafond et taux (1950 conventionnel,
relèvement introuvable) ; IPRES, 6 taux (1994-04-01 selon l'IPRES, non vérifié sur texte) et plafonds 2017
(annoncés, non lus ; 2 dates de valeur non couvertes) ; délibération IPRES 2022-06-01 « annoncée, non consultée »
laissée sous sa date ; maladie, plafond et taux minimaux (1950 conventionnel ; arrêté 2159/2013 et décret 75-895
non lus) ; `duree_mensuelle_reference` (date conventionnelle). Fiscalité : `backlog-fiscalite.md`.

## Raccord guide ↔ modèle des cotisations (GUI-53, 27/12)

`dispositifs/cotisations-sociales.yml` relie 8 feuilles du modèle (CSS : taux et plafond PF, taux AT/MP mini et
maxi ; IPRES : quatre parts patronales et salariales) ; couverture 140/148 (ppg-coverage). Accord : valeur
153/159, date 145/151, texte 136/136 ; les 6 points en écart sont des dates conventionnelles du modèle
(PF 1950-01-01 ; taux IPRES 1994-04-01), sans texte côté guide. Restent :
- [x] (Q161 a, 27/12 : reliés, 2008/2016/2017 au statut « annoncé », openfisca-senegal 0.29.22 et ticket #156 ; couverture 142/148) Plafonds IPRES (2 feuilles) non reliés : le J.O. n° 7279 (convention du 4 janvier 2018) donne 300 000 /
  900 000 F « depuis le 1er janvier 2016 » ; le modèle porte 300 000 au 2016-04-01 puis 360 000 / 1 080 000 au
  2017-01-01 (presse et documents IPRES non lus) ; `ppg-contribute` les classe « corriger le modèle ». Question
  Q160 (roadmap/decisions.yml, reco a : corriger le modèle d'après le J.O.).
  Recoupement (27/12, documentaliste, demandé par la note de l'auteur) : 360 000 / 1 080 000 F en 2017 PROBABLE,
  niveau « annoncé » : guide de l'employeur IPRES-CSS (secusociale.ipres.sn/guide-de-lemployeur, extrait de moteur,
  page hors ligne) ; Dakarposte 04-12-2016 (DG IPRES cité) ; Dakarmidi 25-10-2016 (PCA, « 1er janvier 2017 ») ;
  communiqués 2022 relayés (4A Partners) partant de 360 000 ; délibération CA 07-01-2016 effet 1er avril 2016
  (LinkedIn N. Camara) — le « 1er janvier 2016 » du J.O. 7279 serait inexact. Modèle NON modifié ; Q160 renvoyée
  à l'auteur (cas 3). Pistes : J.O. 2017-2019 (TXT-27 : 261 numéros téléchargés dans /tmp/jo-txt27, tous des scans ; OCR des
  sommaires p. 1 à faire sous ppg-long.slice, script /tmp/jo-txt27/ocr1.sh), note de service 2017,
  [27/12, TXT-27 lot 1] sommaires p. 1 des 261 J.O. 2017-2019 indexés sur vie-publique.sn (2017 : n° 6984-7064,
  81 ; 2018 : 87 ; 2019 : n° 7151-7253, 93) OCRés : AUCUNE mention d'IPRES, de plafond de cotisation, de 360 000
  ni de 1 080 000 F (seuls : pensions civiles 2017-25, régime complémentaire des fonctionnaires 2018-12, IPM
  7086/7144). Lot 2 : pages 2 des 261 sommaires OCRées aussi : rien. Conclusion TXT-27 : INTROUVABLE sur le
  corpus J.O. 2017-2019 de vie-publique.sn (sommaires p. 1-2 ; numéros absents de l'index non couverts ; un texte
  publié sans entrée de sommaire non exclu). Le plafond IPRES relève sans doute d'une délibération du conseil
  d'administration non publiée au J.O. : 2017 reste « annoncé », Q160/Q161 restent à l'auteur.
  Pistes restantes : communiqué IPRES juin 2022, Wayback ipres.sn. Aussi : dates 2008-01-01 « suspectes » (date de référence).
- [x] (GUI-67, 27/12 : page `_ipm.qmd`, dispositif `assurance-maladie.yml`, 3 feuilles reliées, couverture 152/152)
  Assurance maladie (IPM, 3 feuilles `prelevements_sociaux.maladie`) : le guide ne la documente pas.
  Lu : décret n° 2012-832 (J.O. n° 6687 du 22-09-2012, p. 1177-1184, rapport de présentation vérifié sur l'image) ;
  Code de 2026 (art. 74-75, 262-278, 326). Restent :
  - [x] (27/12, PR gui67-textes-1975-2013) Loi n° 75-50 lue (J.O. n° 4419 du 28-04-1975, p. 557-558 : art. 10, taux
    maximal et plafond par l'autorité compétente ; art. 16). Décret n° 75-895 du 14 août 1975 lu (J.O. n° 4447 du
    27-09-1975, p. 1360-1365 ; le sommaire le date du « 14 septembre ») : IPM obligatoire à partir de 100 travailleurs
    (art. 2), cotisations art. 11, taux et plafond renvoyés à un arrêté conjoint (art. 28) : il NE fixe PAS 4-6 % ni
    60 000 F. Arrêté n° 2159 lu (J.O. n° 6742 du 03-08-2013, p. 679-680) : art. 5, taux maximal 15 %, plafond
    250 000 F, fourchette transitoire 4-15 % la première année ; art. 7, abroge les arrêtés interministériels
    n° 9174 et 9176 du 31 juillet 1976.
  - [x] (27/12 : recherche close, non trouvés) Arrêtés interministériels n° 9174 et 9176/MFPTE/DTESS du 31 juillet 1976 :
    source probable des 4-6 % et 60 000 F (aujourd'hui « rapport de 2012 ») ; sommaires (OCR p. 1, p. 2 si le
    sommaire déborde) des J.O. n° 4507 à 4605 (31-07-1976 au 31-12-1977) : absents ; n° 4536 absent du site du J.O.
    Probablement jamais publiés au J.O. ; à reprendre seulement si une autre source (archives du ministère, recueil)
    apparaît.
  - [x] (27/12, openfisca-senegal#162, 0.29.25) Modèle : notes et références des 3 feuilles maladie à jour (décret
    75-895 et arrêté 2159 lus, J.O. 4447 et 6742 ; arrêtés de 1976 non trouvés). Aucune date ni valeur changée.
  - [x] (Q235 a, 28/12 : openfisca-senegal#163, 0.29.26 ; instantané rafraîchi ; accord date 166/174, texte 149/149,
    verrou relevé) Modèle : dates conventionnelles 1950-01-01 des 3 feuilles maladie → 1975-08-14 (décret 75-895,
    valeurs fixées par arrêté conjoint non lu). En passant : 2 écarts de texte levés (arrêté 2159 lu sans suffixe de
    service ; taux réduit de TVA 2011 relié au seul texte n° 1 de l'étape).
- [x] (GUI-66, 27/12 : instantané complet sur openfisca-senegal 0.29.24 ; accord texte 145/145 ; SMIG : étapes `smig-1996#1` ; durée mensuelle datée au décret 96-154 au modèle, #160 ; 5 autres levés par core#314, références datées des feuilles d'un nœud) (Q165 b, 27/12 : rentes AT et régime complémentaire FNR reliés, 0.29.23, senegal#133 ; couverture 146/152) Rafraîchir tout l'instantané sur openfisca-senegal 0.29.23 (était 0.29.21) fait tomber 5 points « texte » hors cotisations
  (accises produits_petroliers 2013-01-04 ; réduction famille taux/min/max 2013-01-01 : référence portée par les
  feuilles, le modèle n'y cite plus d'acte au nœud ; capitaux mobiliers 1997 ; SMIG 1996 : l'étape cite aussi
  le décret 2019-103). Seules les entrées cotisations ont été ajoutées à `data/instantanes.yml`.
  GUI-65 (27/12) : 6e point, `marche_travail.duree_mensuelle_reference` (le modèle cite la loi 97-17 sans date ; le
  guide date le 173,33 h du décret 96-154, régime de 40 heures) : dater la référence du modèle au 1996-01-01.
