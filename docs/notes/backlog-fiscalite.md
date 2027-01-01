# Backlog — fiscalité (IR, TVA) et compta nationale

> Dates : les mentions du 27/12 au 31/12/2026 sont des étiquettes de session erronées (vérifié le
> 26/12/2026 : aucun commit après cette date) ; l'historique git fait foi pour dater une entrée.

Ouvert le 2026-12-03. Détail du dépouillement : `depouillement-ir-tva-2020-2026.md`.

## Fait (2026-12-03, non commité)

- OCR complet des 115 scans 2020-2026 (1 735 pages, `indexe_ocr`, aucun PDF touché).
- Lignées IR et TVA reprises sur source : CGI 2012 (JO 6706, art. 173-174 p. 1485, art. 369
  p. 1525 : TVA 18 % / 10 % pour l'hébergement-restauration touristique agréé) ; LF 2024, LF 2025,
  LFR 2025, loi 2025-17 confirmées sans effet sur le barème IR ni sur les taux de TVA ; arrêté
  034269 du 08-11-2023 (JO 7717, p. 401 : TVA 18 % sur les services numériques étrangers).
- `citations-jo.yml` corrigé (JO 7305 : p. 891-892) ; `_impot_revenu.qmd` : la tranche à 43 %
  s'applique *à compter* des revenus 2022 ; golden régénéré.

## Chapitre pilote « L'impôt sur le revenu » (2026-12-04, non commité)

Réécrit selon `socle-socio-fiscal/docs/conventions/rediger-un-chapitre.md` ; plan :
`fiscalite-impot-revenu-plan.md`. Fait : `_impot_revenu.qmd` (en bref, mise en place, calcul en
7 étapes et formule, réformes 2013 et 2022 avec registre replié à colonne « Portée », état du droit
au 1er janvier 2026, dispositifs secondaires, rendement, notations) ; 10 clés ajoutées à
`fiscalite/references.json` (lf2021, lfr2022, lf2023-lf2026, lfr2025, loi2018-10, loi2025-17,
ord2020-002) ; clé `cgi2012` rendue générique (titre, J.O., URL) dans les trois `references.json`
qui la portent ; `impot-revenu.yml` (étape 2018, LF 2021 art. 37, mentions d'OCR sorties des champs
`jo`) ; `citations-jo.yml` (pages IR complémentaires du n° 6706, n° 7082) ; golden recapturé (seul
`_impot_revenu` change), recette OK, pytest 4/4.

Reports et lacunes du chapitre (ancres `RECHERCHE` / `TODO` du qmd) :

- **Blocs repliables inactifs au Sénégal** : le site n'inclut pas l'asset `infobulles.html` du socle
  (script qui transforme `div.chronologie-repliable` en `<details>`) ; les quatre blocs s'affichent
  dépliés. Correctif proposé : copier l'asset dans chaque volume et l'ajouter à
  `include_after_body` de `structure-fr.yml` (plus `infobulles.scss` au thème), ou le faire
  engendrer par `ppg-structure` (besoin socle).
- **Vérification à l'œil** (pages relues sur OCR seulement, outil d'image indisponible) : JO 6706,
  art. 47-55 (p. 1462-1464), 131-137 (p. 1475-1476), 164-172 (p. 1482-1485), 180-183, exposé des
  motifs p. 1445-1448 ; JO 7800 p. 36-37 (déjà vérifié par le dépouillement du 2026-12-03).
- **Seuil d'exonération de l'art. 52** (OCR « 639.000 », probablement 630 000) : non publié.
- `RECHERCHE ir-art718` : revenus 2012 ou 2013 pour le barème du CGI 2012 (circulaire DGID). Le
  chapitre l'écrit comme réserve sourcée, sans trancher.
- `RECHERCHE ir-date-2022` : date d'effet du barème de la LFR 2022 (circulaire DGID).
- `RECHERCHE ir-2014-2019` : dépouillement IR des LF 2014-2020 et de la loi 2015-06 (art. 164,
  168, 173, 174) — corpus JO 2015-2019 lacunaire ; seule la loi 2018-10 est relue (art. 9, 20).
- `RECHERCHE ir-aof-cedulaires` : textes de l'IR colonial (JO de l'AOF, ANS séries S et T, thèse
  A. Touré 1991, *Annuaire du Sénégal*) et régime 1960-1992 ; transposition à l'AOF du modèle
  cédulaire + surtaxe (phrase retirée du chapitre faute de source). Piste : lien éventuel entre
  capitation et « impôt du minimum fiscal » (à ne pas affirmer sans source).
- **Code de 1992** : JO 5476 inaccessible ; exposé des motifs, barème initial 1992-1997, seuils
  intermédiaires du barème de 1998 (art. 112), taux du droit proportionnel (art. 111), objet de la
  loi 2004-12 (CGU « annoncée »).
- **Contexte des réformes** : sources de l'époque pour 2012 (presse, FMI, débats) et exposé des
  motifs / rapport de commission de la LFR 2022 (absent du JO).
- **Séries** : ~~seuils du barème en FCFA constants~~ fait (2026-12-09, `socle.bareme_reel`,
  @fig-ir-annuel, IHPC `sn-ipc`, FCFA de 2024) ; reste les abattements (900 000, 1 800 000 FCFA)
  en FCFA constants ; population couverte (rôles d'IR — arrêté n° 036360, JO 7703 —, DGID) ; rendement
  budgétaire de l'IR (lois de règlement, annexes de recettes, DGID), puis ratio au PIB par base ;
  série coloniale capitation / IR → **chantier dédié : `backlog-periode-coloniale.md`** (licence
  CC BY-SA 4.0 acquise le 08/12/2026 ; `FrEmpirePubFin.xlsx` = AOF agrégée seulement, la série
  Sénégal se construit à partir des budgets locaux) ; montant de la subvention COVID
  (art. 185 bis). La figure du taux marginal supérieur pourrait remonter à 1998 (droit progressif).
- **CGU** : naissance (2004), tarif et évolution 2013-2026.
- **Glossaire** (non modifié pour ne pas toucher les autres pages) : entrées utiles — retenue à la
  source, revenu net global, contribution globale unique, taux marginal supérieur, droit
  proportionnel.
- **Style de citation** : `precis.csl` répète le titre complet de la loi à chaque appel ; une forme
  abrégée après la première citation allégerait la lecture (socle).

## Reports

- **GUI-69 noyau** (31/12, #182-#186) : noyau de 10 chapitres (socle.toml) ; IR, TVA, accises, IPRES, CSS au niveau 3
  (chiffres concordants MEFP, pas de relecteur) ; IPM, PF, retraites ×2, PNBSF au niveau 2. Restes :
  - [ ] source_checks pour IPM, prestations familiales, retraites ×2, PNBSF : aucune source secondaire locale ;
    à collecter : FMI Article IV récent, rapports annuels CSS/IPRES, Revenue Statistics in Africa (texte).
  - [ ] Subventions indirectes (Q437 a, carburants, électricité, denrées) : aucun chapitre ; à créer sur demande.
  - [ ] 9 lacunes signalées (`gap`) à lever si un texte apparaît : TVA taux réduit 2011, délai de stage 2017,
    CGU 2004 (J.O. 6149 absent de vie-publique.sn), plafonds IPRES 1976-2022 (délibérations CA), montant PNBSF.
  - [ ] PNBSF : décret 2012-1311 (J.O. non identifié ; OCR des sommaires de janvier 2013) ; décret 2026-1435
    du 5-08-2026 (fascicule à collecter) ; manuel des opérations (35 000 F) chez la DGPSN. Règle Q446 b (31/12) :
    sans acte publié fixant les montants, une étape est prouvée par un document budgétaire présenté au Parlement
    (exposé budgétaire, LFI et annexes, DPPD/PAP) ; un communiqué ministériel reste « annonce » ou lacune.
  - [ ] Accises : étape « avant 2013 » non marquable before_series (chevauche 2009) ; la scinder ?
  - [ ] Entrée du registre 7279 sans champ `jo` : l'étape constat-2018 est reliée par l'adresse.
  - [x] Q444 b (31/12, #188, #190) : fichier scindé en ipres.yml / css.yml (décision roadmap) ; _css niveau 3 ;
    plafonds 2017 et 2022 prouvés (DPBEP 2021-2023 p. 73, DPBEP 2024-2026 p. 72 ; corpus sources-senegal#15).
  - [ ] _ipres reste au niveau 1 (3 lacunes sur 8, plafond 2) : il manque UNE preuve. Pistes : copie officielle
    (ipres.sn, Wayback en 429 le 31/12 : réessayer avec pauses longues) du « Mémo de l'employeur » (2008) ;
    DPBEP 2017-2019, 2018-2020, 2019-2021, 2020-2022, 2022-2024, 2023-2025 (absents du corpus) pour dater 2016
    (1er avril) ; délibération CA du 7/01/2016 et note de service n° 006 ; rapports annuels IPRES, Cour des comptes.
    Le plafond cadres de 2017 n'est constaté qu'en 2020 (DPBEP 2021-2023 p. 69) : le confirmer pour 2017.
    01/01 : Wayback toujours en 429 (N3). Lus sans preuve nouvelle : DOB juin 2017 (DPBEP 2018-2020, 19 p.), DPBEP
    2020-2022 (p. 62 : « revalorisations ad hoc des plafonds de 15 % en 2016, puis de 20 % en 2017 », sans valeur
    ni date), 2022-2024 (juin et oct. 2021), 2023-2025 act. (p. 78 : 1er juin 2022, déjà prouvé), 2026-2028 act.
    (tableau 14 : note de service IPRES du 16-01-2024). Introuvables : DPBEP 2017-2019, 2018-2020 complet, 2019-2021
    (liste budget.sec.gouv.sn « autres documents », pages 3-7 : liens décalés par rapport aux titres). Piste non
    lue : rapports économiques et financiers annexés aux LF 2017 et 2018 (présentés au Parlement, Q446 b).
  - [ ] PNBSF (Q446 b, 01/01) : DPBEP 2024-2026 (juin 2023) « faire passer … le montant de la bourse de 25 000 à
    35 000 FCFA » (intention, sans date) → à ajouter comme texte d'appui de pnbsf-montant au prochain rendu ;
    lacune maintenue (date non écrite) ; PLF 2027 et PLFR 2026 sans montant daté.
- **À trancher** : date d'effet du barème du CGI 2012 — l'art. 718 (JO 6706, p. 1602) vise « les
  revenus acquis, perçus ou réalisés au 31 décembre 2012 » ; le repère dit revenus 2013 (réserve
  écrite dans le chapitre, ancre `RECHERCHE ir-art718`).
- **TVA** (30/12, tâche roadmap) : loi n° 2001-07 vérifiée sur l'image (J.O. 6007, p. 583 exposé des motifs : 20 %
  et 10 % alors en vigueur ; p. 584 art. 299 : 18 %) ; dispositif et citations-jo.yml repointés sur le fascicule
  (plus la copie Wayback). Taux réduit de 2011 : **toujours indécidable au J.O.** — LFR 2011 = loi n° 2011-16 du
  08-07-2011 (rapport d'exécution de la Cour des comptes), absente des sommaires 2011 (numéros 6563-6634 sans
  lacune) ; lois 2010-16 à 2010-23 toutes identifiées, aucune autre fiscale ; exposé du CGI 2012 muet. Pistes
  restantes : corps des J.O. 2011 après juillet (OCR complet), texte de la LFR 2011, corps de la LFI 2010 (J.O.
  6516) au-delà des 3 premières pages.
  - J.O. 2010 (31/12, tâche roadmap) : 56 numéros collectés (sources-senegal#14 ; 57/57 en local), sommaires
    (3 p.) océrisés : **aucun texte de TVA ni de taux réduit**. LFI 2010 (loi 2009-35, J.O. 6516) : articles
    budgétaires seuls dans les pages lues ; LFR 2010 (loi 2010-14 du 23-06-2010, J.O. 6540) : exposé des motifs
    sans TVA (apurement d'engagements, réaménagements, ratification de décrets d'avance, redevance RUTEL de la loi
    2008-46). Statut de l'étape inchangé : taux réduit 2011 indécidable au J.O. Le fascicule daté du 06-02-2010
    porte le n° 6810 imprimé (sans doute 6510) : rangé tel quel. Taux de 20 % / 10 % d'avant 2001 : textes 1979-2001 non localisés. Date d'effet TVA du
  CGI 2012 = convention (1er janvier 2013).
- **Art. 718** (relu sur l'image le 30/12, p. 1602) : le texte ne tranche pas (al. 1 : titre Ier aux revenus
  « acquis, perçus ou réalisés au 31 décembre 2012 » ; al. 2 : retenue sur salaires dus et versés à compter du
  1er janvier 2013). Q407 a (30/12) : revenus 2013 (2013-01-01), réserve conservée dans l'encadré ; clos.
- **Numéros absents de vie-publique.sn** (LFR 2024 ou loi fiscale fin 2025 possibles) :
  2024 : 7692, 7699, 7702, 7720, 7734, 7735, 7759, 7769 ; 2025 : 7817, 7857-7871 ;
  2026 : 7874, 7899, 7922-7938.
- **Couche texte 2026 médiocre** (41 fascicules non réocérisés) : la recherche sur 2026 peut
  manquer des textes — réocériser quand le socle le permettra.
- [x] **Scans indexés comme natifs (27/12, MOD-24)** : 43 fascicules de mai à décembre 2024 (7737-7795) n'avaient
  dans `textes_fts` que le filigrane « Vie-publique.sn » (statut `indexe`, moins de 3 000 caractères) : la
  recherche en texte intégral ne les voyait pas. OCR complet le 27/12 (`ppg-corpus ocr --list --force --jobs 1`,
  47 fascicules avec 7557, 7761, 7791, 7798 ; 618 pages ; 0 illisible). Restent courts : 7270, 7290, 7292, 7304,
  7338, 7346, 7557, 7761, 7786, 7791, 7798, numéros d'une ou deux pages. Requêtes MOD-24 relancées : rien de
  neuf (7782 : pièces justificatives des dépenses, sans montant). Requêtes fiscales (loi de finances, CGI, TVA,
  accises, IR, enregistrement, SMIG) : seul fait neuf, l'arrêté n° 006775 du 21-05-2024 (J.O. 7789, p. 3728-3732)
  qui abroge et remplace l'arrêté 034269 (TVA numérique) et maintient 18 % : ajouté à `tva.yml` et
  `citations-jo.yml` ; prise d'effet imprimée « 1er juillet 2004 » (coquille). 7747 : décret 2024-1316 (taxe
  parafiscale sur le ciment, hors champ).
- **PIB base 2021 — FAIT (2026-12-03)** : `scripts/ansd_pib.py` écrit `sn-pib-nominal` (base 2014,
  1999-2023, ANSD ; identique à EDEN sur 2018-2022) et `sn-pib-nominal-base2021` (2014-2025).
  Annexe PIB à deux séries non raccordées (révision année par année), ratio recettes/PIB par base
  (2015-2023) dans l'annexe comptes nationaux, catalogue et `pib.yml` (note ANSD de rétropolation)
  à jour ; golden recapturé, recette et `ppg-deploy verify --manifest structure-fr.yml --render` OK.
  Reports : citations « ANSD 2026 » non désambiguïsées (2026a/b) par le style CSL ; ratios des
  chapitres impôts (rendement fiscal) restent en base 2014 seulement ; fichiers non suivis
  `site/_glossaire.qmd`, `site/_glossaire.infobulles.html`, `site/precis.csl` apparus au build
  (artefacts à ignorer dans `.gitignore` ?) ; les classeurs ANSD vivent dans
  `sources-afrique-ouest/corpus/` (non versionnés) : le script en dépend.
- Socle (remonté au backlog du socle) : `--jobs` pour `ppg-corpus ocr`, réocérisation des
  couches médiocres, `_freeze` Quarto qui ne suit pas `dispositifs/*.yml` (purge manuelle de
  `site/fr/fiscalite/_freeze/_impots_indirects`).
- **PIB 2025 base 2021 (à surveiller, 2026-12-04)** : la page reprend 25 767 Md (classeur ANSD
  MAJ 1 du 22-09-2026) ; la note d'analyse provisoire 2025 qui l'accompagne donne 24 794 Md
  (mêmes taux de croissance). À trancher à la prochaine publication ANSD.
- **Comptes des APU** disponibles en base 2014 (2014-2022) : impôts, cotisations et prestations
  des administrations publiques au sens SCN (famille « comptabilité nationale », distincte du TOFE)
  — `sources-afrique-ouest/corpus/national-sources/ansd/cn-secteurs-institutionnels-sn.csv`.
- **PIB en volume — FAIT (2026-12-04, non commité)** : `scripts/ansd_pib.py` écrit aussi
  `sn-pib-volume` (base 2014, 1999-2023, prix de 2014) et `sn-pib-volume-base2021` (2014-2025,
  chaîné, réf. 2021) ; catalogue : `sn.pib_constant` (ANSD au lieu d'EDEN tableau 17, sans snapshot
  jusqu'ici) et `sn.pib_constant_base2021`, familles `pib_volume` et `pib_nominal` déclarées. Contrôle :
  volume = nominal à l'année de référence. Reports : aucune page ne les affiche encore (croissance
  réelle par base dans l'annexe comptes nationaux ?) ; `pays.TABLEAUX_EDEN["sn.pib_constant"] = "17"`
  ne correspond plus à la source retenue ; non versés : emplois, secteurs institutionnels, APU base 2014.
- **Pilote `socle.repere` (TVA, douane) — fait (2026-12-05)** : `parametres:` dans
  `dispositifs/tva.yml` et `droits-douane.yml`, capture `--depuis-dispositifs`, `_impots_indirects.qmd`
  sur `repere.section_md` ; socle verrouillé à `d33f84c`, golden format 2 recapturé.
  Détail et reports : `socle-socio-fiscal/docs/notes/plan-helper-section-dispositif.md` § Étape 2.
  Reports propres au pays : jargon « océrisé/OCR » dans `tva.yml` (rendu) ; sources de l'étape
  douane 2015 (lien `douanes.ci`, PDF UEMOA 2017) ; **lacune** taux RS et PCS (aucun texte au corpus) ;
  bandes TEC UEMOA 2000 non saisies.
- **Pages minimales sur `socle.repere` (IS, accises, enregistrement, taxe foncière) — fait
  (2026-12-06)** : `parametres:` saisis d'après les étapes des 4 dispositifs, section « … en vigueur »
  (`repere.section_md`, `DATE = "2026-12-01"`) avant la chronologie ; accises rattachées au CGI 2012 par
  `etapes:` (id d'étape `cgi-2012`) ; provenance de lecture (« scan lu par OCR »…) des champs `jo`/`titre`
  déplacée dans `lecture:` (non publié). Détail : `socle-socio-fiscal/docs/notes/plan-helper-section-dispositif.md` § Étape 4.
  Reports : taxes textile (5 %) et bouillons (15 %) de 2021 non saisies (pas d'étape à leur date) ;
  taxes plastiques non saisies ; surtaxe foncière (art. 307, barèmes par groupe de localités) non saisie ;
  IS 35 %/25 % d'avant 2013 et barème de 1992 des droits d'enregistrement non datés ; droit fixe
  10 000 F (2019-2020) adossé au seul CGI consolidé DGID (étape `annonce`) ; jargon restant : 5 tournures
  dans `_impots_indirects` (champs de `tva.yml`), à passer en `lecture:`.

## Reports de l'étape 5 du helper de section (socle, 2026-12-06)

Détail : socle-socio-fiscal/docs/notes/plan-helper-section-dispositif.md, « Étape 5 ».
- Jargon dans le texte engendré (14 tournures : `jo` « lu par OCR » dans tva, smig, prestations familiales ;
  « océrisé » ; retraites « non lus ») → `lecture` ou réécriture.
- ~~Taxe textile 5 % et bouillons 15 %~~ **fait (2026-12-06, non commité)** : saisis et rattachés aux
  textes 2 (LF 2021, art. 40) et 3 (LFR 2021, art. 49-50 — la LFR **était** dans l'étape) de l'étape
  `nouvelles-taxes-2020` (`docs/notes/sourcage-etapes-accises-2021.md`). Reste : dates d'effet retenues
  (2021-01-01 ; 2021-07-05, date de la loi) faute de clause, à confirmer par une circulaire DGID ou la
  règle d'entrée en vigueur des lois. À committer avec le relèvement du verrou du socle (étape 5).

## Premier plan de chapitre (étape 6 du helper de section, 2026-12-07)

- `docs/notes/fiscalite-impots-indirects-plan.yml` : `_impots_indirects.qmd` inclut les blocs
  `_gen/indirects-*.md` (valeurs, historique, continuités TVA et douane, base législative) écrits
  par `ppg-generate`. Socle verrouillé à `1ee3ce0` ; `ppg-verify-all` vert.
- ~~Suite : pages minimales en blocs de plan~~ : fait (2026-12-07) — IS, accises, enregistrement, taxe foncière : un plan par page
  (`docs/notes/fiscalite-<dispositif>-plan.yml`, blocs valeurs, historique, continuités, base
  législative dans `_gen/`) ; socle verrouillé à `11728ea` ; `ppg-verify-all` vert.
  IS sans bloc historique (paramètre à un seul état).

## Rendu depuis le modèle (24/12/2026)

- [x] `socle.toml` : `[parametres] source = "modele"` ; instantané recapturé sur openfisca-senegal 0.23.0
  (44 entrées) ; `ppg-contribute --references` : 0 conflit, 0 absent, 0 date suspecte.
- [x] Réduction pour charge de famille : modèle restructuré (nœuds `taux`/`minimum`/`maximum`, feuilles
  `parts_1` … `parts_5`) ; trois ensembles + `parts_maximum`, `demi_part_enfant` dans `impot-revenu.yml` ;
  @tbl-charge-famille et la figure du taux marginal supérieur engendrés depuis le dispositif.
- [x] `bareme_ir_par_part` (CGI 1992, art. 112) sans chemin : le modèle porte ce barème dans
  `bareme_impot_progressif` au 2007-01-01 (date conventionnelle de la branche ceq), le dispositif au
  1999-01-01 (loi 98-52, clause d'effet non lue). Choix à faire : (a) paramètre distinct dans le modèle
  (`bareme_impot_progressif_par_part`, 1999-2012) — propre, formule `droit_progressif` d'avant 2013 à
  adapter ; (b) redater au 1999-01-01 dans le modèle et laisser le dispositif sans chemin ; recommandé (a).
  **Décision utilisateur 24/12 : (a).**
  Avertissements « change au 2007-01-01 dans l'instantané (non publiée) » sur `bareme_ir` et
  `parts_maximum` : attendus tant que (a) n'est pas fait.
  **Fait (24/12)** : openfisca-senegal PR #130, 0.27.0 publiée (nouveau `bareme_impot_progressif_par_part`
  1999-01-01 → 2013, `bareme_impot_progressif` réduit au CGI 2012, formules d'avant 2013 et inversion
  adaptées, résultats 2008/2011 identiques, test de non-régression) ; `chemin:` ajouté ; ppg-contribute :
  0 écart, plus aucun paramètre sans chemin ; rendu de _impot_revenu sans avertissement.
- [x] Abattements art. 164/168 b/172 : cinq paramètres reliés aux `abattement_*` du modèle, 0 conflit,
  @tbl-ir-abattements engendré (24/12). Reste en dur la ligne des agents diplomatiques (art. 168 a, 10 %
  / 20 %), absente du modèle.
- [x] Barème au 1er janvier 2026 (@tbl-ir-bareme-2026) engendré depuis `bareme_ir` (PR #38).
- [x] CGU (art. 141) : trois barèmes + minimum reliés à `impots_directs/cgu`, @tbl-ir-cgu engendré ;
  étape « revenus 2020 » (LF 2020, art. 22 et 27, J.O. 7247 p. 3300, lue au corpus local) ; référence
  `lf2020` ajoutée. Faux conflit « 5 tranches à 5 % » levé dans le socle (`bareme_serie` fusionne les
  tranches contiguës de même taux, socle PR #58). PR #39.
- [x] Capitaux mobiliers (art. 173-2) et charges déductibles (art. 55) : versés au modèle (PR #127,
  openfisca-senegal 0.24.0 publiée), ensemble `capitaux_mobiliers` et sept `charge_*` au dispositif,
  0 conflit, @tbl-ir-capitaux et @tbl-ir-charges engendrés. Restent en dur les lignes sans montant
  (art. 55-2, 55-6, 55-7). Art. 55 : modifications 2013-2019 non contrôlées (corpus 2013-2019 incomplet).
- [x] Agents en poste diplomatique (art. 168 a, 10 % / 20 %) : versés au modèle (PR #128, 0.25.0 publiée),
  ensemble `abattement_diplomatique`, ligne de @tbl-ir-abattements engendrée. @tbl-ir-parts : ligne
  « par enfant » engendrée depuis `demi_part_enfant` (PR #41).
- [x] Train de vie (art. 169, J.O. 6706 p. 1483-1484, lu sur l'image) : versé au modèle (PR #129, 0.26.0
  publiée), quatorze `tdv_*` au dispositif, paragraphe engendré. Bateaux à voiles : fait (24/12,
  openfisca-senegal PR #131, 0.28.0 publiée ; correspondance tonnage/montant d'après le CGI DGID 2025,
  art. 169, pdf p. 80 ; trois `tdv_voilier_*`). Reste ouvert : « au-dessus de 10 tonneaux, 100 000 F » —
  par tonneau ou forfait, le texte ne le dit pas. Non saisis : vergers (revenu cadastral).
- [x] CGU 2004-2012 (24/12) : loi 2004-12 (J.O. 6149 du 23-02-2004, art. 4 et 6 : CGU applicable au
  1er janvier 2004, tarif art. 77) et loi 2006-17 (J.O. 6291 du 05-08-2006, art. 77 ter) lues dans la
  transcription du J.O. sur jo.gouv.sn (via web.archive.org : site injoignable en direct) ; modèle 0.29.0
  (PR #132 : valeurs 2004, tarif 2007 vérifié et sourcé) ; socle PR #61 (`bareme_serie` lit les barèmes
  à montants) ; trois `cgu_forfait_*` + étapes `cgu-2004`/`cgu-2007` au dispositif ; paragraphe,
  @tbl-ir-cgu-forfaits, lignes des tableaux 1992/registre/secondaires ; références `loi2004-12`,
  `loi2006-17`. Date 2007-01-01 du tarif 2006-17 : conventionnelle (voir décision en attente).
- [x] Tableaux comparatifs (@tbl-ir-cgi-1992, @tbl-ir-avant-apres-2013) : barèmes engendrés depuis
  `bareme_ir_par_part` et `bareme_ir` (24/12, PR #45) ; restent en dur les plafonds (50 %/40 %) et la
  réduction 0-45 %.
- [x] **DÉCIDÉ le 24/12 : (a) 2007-01-01** (recommandation suivie par l'utilisateur ; état du modèle et du dispositif inchangé) — date du tarif CGU de la loi 2006-17 (J.O. 6291 du samedi 05-08-2006,
  sans clause d'effet). Options : (a) 2007-01-01, CGU de 2007, première année établie après la loi
  (art. 78 : CGU assise sur le CA de l'année précédente) — date actuelle du modèle et du dispositif,
  aucune modification ; (b) entrée en vigueur de droit commun (loi 70-14 : J.O. + délai, 8 ou 9 août 2006
  selon le décompte du dimanche) — conforme à la lettre de la convention du 10/12, mais un tarif annuel
  changé en cours d'année n'a pas de sens pour une CGU déjà établie ; (c) 2006-01-01 (année de la loi,
  analogie LFR 2022) — rétroactif sur une CGU 2006 déjà mise en recouvrement. **Recommandé : (a)**
  (changerait si une circulaire DGID d'application fixait l'année d'imposition).
- [x] Loi 98-52 (barème par part) : J.O. n° 5838 du 02-01-1999 lu (scan vie-publique.sn) ; art. 3 : art. 104,
  111-I-1° et 111-I-4° applicables aux revenus perçus à compter du 1er janvier 1999 (26/12).
- [ ] Bateaux à voiles « au-dessus de 10 tonneaux : 100 000 F » : par tonneau ou forfait, ni le J.O. ni
  le CGI DGID 2025 ne le disent (lacune de source, pas de décision).
- [ ] Pages des autres volumes (prestations familiales, SMIG, retraites) : dispositifs sans chemin. 26/12 : SMIG
  relié (`marche_travail.smig_horaire`, 2023-07-01 ajouté au modèle 0.29.12, PR #145) ; accord 141/139/134.
  Restent prestations familiales et retraites : le modèle n'a pas de paramètre de prestations (à créer côté modèle).

## Réconciliation dispositifs / modèle et convention de date (2026-12-09, non commité)

- **Dates (décision du 10/12/2026, voir socle `.pi/agents/modeliste.md`)** : date de la valeur = entrée en vigueur (obligatoire) ; sans clause d'effet, JO + délai légal (CIV 3 jours francs, décret 61-175 ; SN lois 70-14/2021-21 ; Mali à documenter). `official_journal_date` = date réelle du JO, absente si pas de JO ou inconnue ; signature, délai, raisonnement → `documentation`.
- [x] PR modèle https://github.com/openfisca/openfisca-senegal/pull/115 (0.15.0, FUSIONNÉE le 10/12, 8d6e5e7 ; dispositif accises redaté 2013-01-04, 21 chemins ajoutés accises/IS/foncier, instantané recapturé, 0 écart) : accises CGI 2012 redatées 2013-01-04 (loi 70-14, art. 2 ; art. 718 ne couvre que IR/IS/salaires) ; foncier reste 2013-01-01 (règle 2). Après fusion : instantané, dispositifs droits-accises.
- [x] Paramètres CSS (AT/MP, prestations familiales, code 1973) datés 2013-01-01 sans lien avec le CGI : à redater.
  27/12 : openfisca-senegal 0.29.13 (PR #146, PyPI) : les valeurs 2013-01-01 étaient des doublons (même valeur),
  retirées ; `taux_maximum` AT/MP (5 %) daté du 1973-08-04 comme `taux_minimum`. Suite (PF 6 → 7 %, plafond
  60 000 → 63 000) : backlog-cotisations-sociales.md § « Dates des taux CSS ».
- [x] Sans chemin : droits-enregistrement (9 paramètres) — versés au modèle 0.23.0 (PR openfisca-senegal #126,
  24/12), chemins ajoutés, 0 conflit.
- [x] Date des droits d'enregistrement du CGI 2012 : 2012-12-31 dans le dispositif ET le modèle, alors que la
  convention du 10/12 (pas de clause d'effet pour le livre III → JO + délai de la loi 70-14) donnerait
  2013-01-04, comme les accises. À redater des deux côtés ensemble (dispositif + modèle), puis recapturer.
  **Décision utilisateur 24/12 : redater.** Fait (24/12) : modèle 0.27.0 (PR #130, `official_journal_date`
  ajoutée), dispositif `droits-enregistrement.yml` (étape et neuf paramètres au 2013-01-04), recapture 0 écart.
  Reste : la loi 2015-06 (étape 2015-03-23) est datée de sa promulgation, J.O. non identifié (convention :
  J.O. + délai) — à redater quand le J.O. sera trouvé.
- [x] Rendu et golden des dispositifs alignés : faits avec le commit « figures riches » (même page _impots_indirects) ; déploiement à la prochaine poussée.
- [x] Test modèle impots_indirects/tva.yaml en échec sur master (antérieur à la PR 115). Obsolète au 26/12 : plus
  de test TVA dans le modèle ; 62 tests YAML et 14 pytest passent (0.29.11).

Fait : `tva.yml` (taux normal 2001-09-24 → 2001-09-21, loi n° 2001-07 du 18-09-2001, JO 6007 du
18-09-2001, lue ; étape `taux-reduit-2011`, 10 % au 2011-01-01, annonce), `droits-accises.yml`
(dates de signature → entrée en vigueur, alignées sur la PR #113 : 2018-04-04, 2020-07-11,
2021-07-11, 2022-05-29, 2025-01-15, 2025-10-04 ; jalon 2001 dans l'étape « avant 2013 »),
`droits-enregistrement.yml` (droit fixe 10 000 F : 2019 → 2020-01-01, LF 2020 ; étape LFR 2022 →
2022-05-29), `droits-douane.yml` (bandes TEC UEMOA au 2000-01-01, d'après FMI/modèle). Reports :
- **Règle 3 de la convention** (« date de publication au J.O. ») appliquée comme *entrée en vigueur
  de droit commun* (publication + délai des lois n° 70-14 / n° 2021-21), comme le modèle : à confirmer
  par l'utilisateur ; sinon toutes ces dates reculent de 1 à 5 jours (dispositifs **et** PR #112/#113).
- **2018-04-04** (loi n° 2018-10) : jour férié lui-même, « date à confirmer » dans le modèle ; textes
  des lois n° 70-14 et n° 2021-21 non lus (règle rapportée par lexifina/senegal-law).
- **LF 2025** publiée le 13-01-2025 : règle 1 (1er janvier N) contre 2025-01-15 (modèle) — gardé
  2025-01-15 (pas de rétroactivité lue) ; à arbitrer.
- **IS/IMF** : 2012-12-31 (art. 718, exercices clos au 31-12-2012 ; modèle idem) contre 2012-01-01
  par la règle 2 / `datation: revenus` — à arbitrer ; `Parametre.datation` absent du socle verrouillé
  (c301dfe), disponible à partir de 2f1363a : relever le verrou.
- Enregistrement : CGI 2012 au 2012-12-31 (TVA, accises : 2013-01-01) ; loi n° 2015-06 datée de sa
  signature (JO non identifié) ; JO de la LF 2020 (loi n° 2019-17) à lire (2019 non moissonné).
- Taxe foncière : étape LFR 2022 au 2022-05-27 (exonérations) — règle 2 suggérerait 2023-01-01.
- Taux réduit TVA : texte instituant de 2011 non retrouvé (piste : loi n° 2012-04 du 3 janvier 2012,
  lien dri.gouv.sn mort ; LF 2011) ; taux de 20 %/10 % d'avant 2001 non datés.
- Douane : taux 2000 du FMI (IMF Country Report 00/91), page non vérifiée ; RS et PCS toujours sans texte.
- Après fusion des PR #112/#113 : recapturer `data/instantanes.yml`, ajouter `chemin:` aux accises,
  IS, foncier (30 paramètres « sans chemin ») ; `metadata.official_journal_date` (règle 4) absent des PR.
- `ppg-verify-all` : golden en écart attendu (non recapturé) ; pytest `test_catalogue_valide`
  rouge (`sn.tofe_depenses` absent de `TABLEAUX_EDEN`, catalog.yml modifié hors de ce chantier) ;
  le rendu exige le socle ≥ 2f1363a (`socle.plan.figure_rendement_parts`).

## Modèle 0.13.0-0.14.0 (PR openfisca-senegal #110, #114, fusionnées le 10/12/2026) — reports
- #110 (barème IR 43 % au-delà de 50 M, LFR 2022 ; cotisations IPRES/CSS) fusionnée : la recapture
  depuis master perdait sinon la tranche à 43 %.
- #114 : IS/IMF au 2012-01-01 (CGI art. 718, exercices clos au 31/12/2012) ; `official_journal_date`.
- À trancher : LF 2025 (publiée le 13/01, valeurs au 2025-01-15, sans clause « à compter du 1er janvier ») ;
  accises du CGI 2012 au 2013-01-01 par convention (droit commun ≈ 2013-01-04) ; accises LF 2021 et
  LF 2024 au 1er janvier ; 2018-04-04 (jour férié, loi n° 70-14 non lue).
- Pas de date de J.O. pour le taux réduit de TVA ni pour les règlements UEMOA (douane).
- Pivots : contrôle rouge (recettes-fiscales-tofe-bceao, « valeurs périmées » suspectes) — autre session.


## Figures riches (2026-12-09, chantier « figures riches » du socle)
- [x] Toutes les figures des volumes passent par le composant riche du socle (onglets Graphique,
  Données exportables, Sources détaillées tirées de `catalog.yml` par `figtools_riche.charger_catalogue`) :
  rendement (`plan.rendement_onglets`), annexes PIB/comptes, salaire minimum (`figure_escalier_csv`,
  FCFA courants et constants, IHPC BCEAO), IPRES. Include `_gen/*-rendement.md` retiré (même table dans
  l'onglet Données). `_freeze` régénéré, golden recapturé, `ppg-verify-all` vert (`figures_riches : 0`).
- [x] Commit APRÈS poussée du socle et de socle-uemoa, avec `uv lock --upgrade-package socle-socio-fiscal
  --upgrade-package socle-uemoa` (les pages appellent les nouvelles fonctions). `.venv` local : socle en
  éditable, `uv sync --extra site` le rétablit.

## Contrôle CI non bloquant (signalé par la session policy-lab-deploy, 20/12/2026, chantier D11 du socle)

- [x] (vérifié le 24/12 : `editorial` vert, PR #50) `editorial` : `jargon_depouillement` en échec dans l'étape « Contrôles du guide (ppg-verify-all --no-render) »
  du CI (run 50606312233). Cause : « n'a pas été consulté » dans `site/fr/fiscalite/_impot_revenu.qmd:116`
  (tournure de dépouillement interdite sur la page publiée). Reformuler (ou sortir l'aveu vers ce backlog), puis
  `ppg-verify-all`. Bloque le passage de l'étape en bloquant dans les huit guides (gabarit du socle) : prévenir
  la session policy-lab-deploy une fois vert.

## CI du main remise au vert (24/12/2026, PR #50)

pages.yml rouge depuis #46 (avant le renommage ppg-core). Corrigé : arbre du modèle recapturé
(`ppg-coverage --module openfisca_senegal:CountryTaxBenefitSystem --write-tree data/arbre-modele.yml`, à refaire
à chaque version du modèle — sinon `inventaire` rouge) ; aperçus, besoins, blocs engendrés régénérés ; plan du
volume complété (annexe séries longues) ; sous-section « Les sept étapes » dans l'IR ; sources coloniales du
catalogue sans chemin interne ; golden recapturé (fusion du quotient familial dans l'IR).
Reports :
- [x] Le workflow ne tourne pas sur les PR (push main seulement) : une PR n'est pas contrôlée avant fusion.
  Option : ajouter `pull_request` avec déploiement conditionné à `main` (décision : gabarit du socle, huit guides).
  → [x] FAIT le 24/12 : socle #70 (`ppg-deploy install` : `pull_request`, artefact et deploy réservés à main,
  concurrence par référence) ; senegal #53 (premier run PR vert, deploy sauté). Autres guides : à régénérer
  par `ppg-deploy install` (reporté au backlog du socle).
- [ ] Les `caveats` du catalogue citent encore `scripts/…` et `data/seriescache/…` (non publiés aujourd'hui ;
  à surveiller si le rendu les affiche un jour).

## Période coloniale et 1960-1992 : ce que donnent les données de Cogneau (23/12)

- **Fait** : deux phrases sur la douane fédérale de l'AOF dans `_impots_indirects.qmd` (« Continuités et
  ruptures » des droits de douane), source `cogneau2021taxation` (WP PSE 2021-62, p. 4 et 6, `verifie` sur le PDF),
  renvoi à l'annexe C. Figure `fig-ir-colonial-parts` passée en onglets riches (contrôle `figures_riches`).
- [x] Décision de l'utilisateur (28/12) : option A, statu quo (encadré non rédigé). (28/12 : la raison « rendement actuel non chiffré » est tombée — A1151 chiffré 2019-2024 ; la décision
  du 23/12 peut être revue, voir les décisions du relais.) **Encadré chiffré « douane de l'AOF »** (taxes sur le commerce extérieur de la fédération, série Cogneau
  1905-1959) : **non retenu pour l'instant** (décision du 23/12). Raisons : le rendement actuel des droits de
  douane n'est pas chiffré (TODO du chapitre : ligne TOFE vide) ; série AOF, pas Sénégal, en F de 1937 par habitant,
  tous les 3 ans, non raccordable après 1960 ; le message tient en une phrase (fait). À rouvrir si l'on rédige
  l'histoire de la douane (AOF → UDEAO 1966 → CEAO 1973 → UEMOA). Calcul indicatif non publié : commerce extérieur
  ≈ 48 % des recettes fiscales de l'AOF en 1905, 43 % en 1955.
- **Fait (23/12, PR suivante)** : série 1962-1997 tirée du **TOFE BCEAO via DBnomics** (source nationale, préférée à
  ICTD/GRD) : `scripts/tofe_long.py` → `data/seriescache/sn-tofe-long-{recettes-fiscales,commerce-exterieur,
  impots-directs}.csv`, catalogue `sn.tofe_long_*`, module `reperes_senegal.tofe_long`, section C.2 de l'annexe
  renommée `_annexe_series_longues.qmd` (« Séries longues de la fiscalité », `sec-tofe-1962-1997`), renvoi depuis le
  chapitre IR. Reports : (1) **recouper** 2-3 années avec une publication imprimée (FMI *Recent Economic
  Developments*, rapports de la Zone franc, BCEAO *Notes d'information*) ; (2) **1993** atypique (impôts directs
  102,5 Md) à expliquer ; (3) année du tableau / exercice budgétaire (juillet-juin ?) non documentée ; (4) rupture de
  composition de 1994 non expliquée dans le texte (dévaluation, réformes : à sourcer) ; (5) lignes fines après 1997
  manquantes ou nulles dans le miroir : relier à la série 2018-2022 (TODO rendement douane) ; (6) l'ancienne URL
  `_annexe_series_coloniales.html` disparaît (annexe renommée le jour même).
- **Recoupement (23/12, chercheur-sources, 30 min)** : aucune année `verifie`. Indice : FMI, *Senegal: Recent
  Economic Developments*, SCR 00/091 (2000), annexe statistique, « Tax revenue » 1993 220,2 ; 1994 267,8 ; 1995
  330,3 ; 1996 369,3 ; 1997 401,1 (extrait de moteur de recherche ; PDF imf.org et elibrary en 403, absent de
  Wayback) : totaux identiques au TOFE BCEAO à 0,1 près (1994). Ventilation non recoupée ; 1970-1992 sans source
  trouvée ; 1993 et rupture 1994 non expliquées (dévaluation évoquée par des sources secondaires non relues).
  Reports : ouvrir SCR 00/091 dans un navigateur (tableau « Central Government Operations », note sur l'exercice) ;
  RED/Staff Reports FMI 1990-1996 ; rapports de la Zone franc ; UCLGA « évaluation du potentiel fiscal du Sénégal ».
- **Recoupé (23/12)** : Banque mondiale, *Senegal: Macroeconomic Update Report* n° 11041-SE (4 juin 1993,
  documents.worldbank.org, PDF ouvert) : SA Table 44 p. 106, recettes fiscales des exercices 1981/82-1991/92 =
  années 1982-1992 du TOFE BCEAO (0,8 Md près ; 1986 : 185,1 contre 189,1) ; Table 2.7 p. 20, composition moyenne
  cohérente ; **exercice juillet-juin jusqu'en 1991, 1991/92 de 18 mois, année civile dès 1993** (p. liminaire ;
  idem rapport 11506-SE). Texte et note de figure de C.2 corrigés, référence `worldbank1993senegal`. Restent :
  avant 1982 : **1973-1977 vérifiés** (BM 1720a-SE, 1979, Table 7 p. 58 : recettes courantes = R2 BCEAO à 0,1
  près) ; années 1960 : BM 212 vol. 3 (1973, Plasschaert, Table 6, exercices 1964/65-1971/72, détail par impôt) proche
  en ordre de grandeur mais alignement et nomenclature non établis (piste : détail des impôts 1965-1972) ; 1993 (première année civile : ventilation atypique non
  expliquée), écart 1986. Rupture 1994 **sourcée**
  (BM ICR n° 15874, 26/06/1996, p. 3-4 : baisse des recettes d'importation, réforme tarifaire 6-124 % → 5-45 %, TVA
  cinq taux 7-34 % → deux taux 10-20 %) ; à reporter aussi dans la chronologie TVA / douane (dispositifs) si un texte
  daté est trouvé.
  Autres documents BM utiles non lus en détail : 11506-SE (sept. 1993), Public Expenditure Review (mai 1993).
- **Corrigé (23/12, PR fiscalite-tofe-1992)** : le « 1992 de 18 mois » était faux pour la série. Le budget de
  transition de 18 mois existe (11041-SE p. 37), mais la Table 44 donne 1991/92 sur **douze mois** (263,3 Md ;
  TOFE BCEAO 1992 : 264,1) et la BM publie à part une année civile 1992 (P-6273-SE, 28/02/1994, annexe I p. 5 : recettes
  et dons 1991/92 327,5 ; 1992 313,9 ; 1993 est. 273,1). Le second semestre 1992 n'a donc pas de point propre. Texte,
  note de figure, catalogue et référence `worldbank1994senegalerc` mis à jour ; 1993 mise en contexte (plan d'août
  1993 : salaires publics, droits d'importation, produits pétroliers ; P-6273 § 4). Reste ouvert : **niveau des
  impôts directs 1993** (102,5 Md) sans ventilation publiée trouvée (P-6273 ne ventile pas les recettes) ; écart
  1986 ; années 1960. Rendement faible : chantier en pause.
- [ ] Pistes restantes pour la période 1960-1992 (détail des impôts) : l'annexe des sources du WP
  2021-62 (`cogneau-et-al-2021-annexe-sources.xlsx`) ne donne **que des codes de source**, pas de valeurs : Sénégal
  1960 Zone franc ; 1961-1979 archives du FMI (archivescatalog.imf.org) ; 1980-2017 ICTD/UNU-WIDER GRD ; compléments
  BCEAO (impôts sur le commerce 1980-90) et FERDI (indirects 1980-90, directs 1981-92). Les auteurs « prévoient de
  publier » les séries (WP, p. 44 environ). Pistes publiques : **ICTD/UNU-WIDER GRD (1980+)** et **BCEAO EDEN
  (1960-2017 annoncé)** pour une série de rendement 1980-1992 par grande catégorie ; 1960-1979 : rapports annuels de
  la Zone franc (Comité monétaire) ou archives du FMI. Demander la série aux auteurs = envoi à un tiers (accord).
- Rien pour les volumes cotisations sociales et retraites : transferts de sécurité sociale nuls dans la série AOF
  jusqu'en 1959 ; antécédents à chercher dans les textes (Code du travail de l'outre-mer 1952, allocations
  familiales, caisses de retraite de la fin des années 1950).


## Accord guide ↔ modèle, composante texte (SOC-10)

- Fait : ppg-core → fea01f2 (PR #59) ; références légales portées par les feuilles du modèle (openfisca-senegal
  PR #135, 0.29.2) ; texte 61/111 → 101/111.
- Fait (25/12) : texte 101/111 → 104/105, verrou relevé (`agreement.lock.yml`).
  - `impot-revenu` 2007 (parts_maximum, demi_part_enfant, abattements, reduction_artisans) : **pas** de
    référence à ajouter au modèle. La loi 2006-17 (J.O. 6291, transcription jo.gouv.sn article4921 lue le 25/12)
    modifie les art. 19, 20, 77 à 77 quater, 136, 308 bis, 426, 496, 501, 771 à 773 et 986 du CGI de 1992, mais
    aucun article de l'IR. L'écart venait de l'outil : le guide ne documente ces paramètres qu'à partir de 2013,
    et ppg-agreement leur prêtait l'étape `cgu-2007` à la date 2007 du modèle. Correctif dans core (PR #83) :
    pas de point texte avant la première valeur du guide (111 → 105 points).
  - `cgu_forfait_*` 2013 : le modèle cite la loi 2012-31, art. 141 (p. 1478) et 720 (abrogation de la loi 92-40,
    p. 1603) (openfisca-senegal PR #136, 0.29.3, publiée sur PyPI).
- Fait (25/12) : texte 105/105, verrou relevé. `droit_fixe_societes` 2020 rattaché (champ `etapes`, texte 1 de
  l'étape de 2020) à la seule loi 2019-17. Lois lues dans leur texte promulgué : 2019-17, art. 28 (art. 471-II,
  10 000 F ; copie DGB, pdf p. 56) ; 2019-13 (LFR 2019, scan vie-publique.sn, pdf p. 5 = p. 44) : réécrit
  seulement l'art. 472-II-6 et 472-V-8, pas l'art. 471. Étape de 2020 passée à `verifie`.
  - Reste (mineur) : fascicules du J.O. non consultés (J.O. n° 7247 du 23-12-2019 pour la 2019-17, cité par le
    modèle ; J.O. de la 2019-13 non identifié) ; numéro de l'article de la 2019-13 qui modifie le CGI non lu
    (pages impaires absentes du scan). Corpus J.O. local sans 2019.

## Accord guide ↔ modèle, composantes valeur et date (SOC-10, 25/12)

- Fait : valeur 116/126 → 122/124, date 114/121 → 122/122 (verrou relevé). openfisca-senegal PR #137 (0.29.4) :
  RS 1 % et PCS 1 % au 2000-01-01, PCS 0,8 % au 2017-07-01 (textes lus dans core-uemoa,
  `docs/notes/tec-uemoa-cedeao.md` ; acte 07/99 relu) ; abattements de l'ancien CGI redatés (pensions 1/3 et
  minimum 1 800 000 F : revenus 1997, loi 97-11 ; salaires 13,2 % : revenus 2005, LF 2005) ; réduction des
  artisans au 2013-01-01 (absente du CGI de 1992, art. 111 : demi-taux). Guide : IS en convention « revenus »
  (exercice 2012, art. 718), RS et PCS saisis et publiés (étapes `tec-uemoa-2000`, `pcs-2017`), étape 2000 des
  douanes passée à `verifie` sur le règlement 02/97 (art. 7, 8, 11, 14).
- Fait (25/12) : `parts_maximum` et `demi_part_enfant` datés du 2008-01-01 dans le guide (étape `quotient-2008`)
  et le modèle (PR openfisca-senegal #138, 0.29.5, avec `repartition_marie_conjoint` et `veuf_avec_enfant`) :
  loi 2008-01 du 8 janvier 2008, art. 2 (CGI art. 105-II et III) et art. 3 (applicable au 1er janvier 2008),
  J.O. n° 6387 du 21-01-2008 (numéro spécial), p. 57-60, scan vie-publique.sn lu par OCR. Accord valeur 124/124,
  texte 112/112. Reste : rédaction de l'art. 105 d'avant 2008 (CGI 1992 ; J.O. 5476 introuvable) — l'exposé des
  motifs dit que seul l'époux exerçant la puissance paternelle bénéficiait des parts des enfants ; plafond de
  parts antérieur inconnu. J.O. 6387 non inscrit dans `sources/citations-jo.yml` (inventaire non tenu pour les
  J.O. ajoutés depuis décembre).
- Fait (26/12) : clauses d'effet lues au J.O. (scans vie-publique.sn, OCR tesseract). Loi 97-11 du 6 mai 1997,
  J.O. n° 5742 du 10-05-1997, p. 191-195 : art. 3 (CGI art. 96-I al. 2, tiers des pensions, minimum 1 800 000 F),
  art. 4 « applicables aux pensions imposables à compter du 1er janvier 1996 » → `abattement_pensions` et
  `abattement_pensions_minimum` redatés du 1996-01-01 (étape `pensions-1996`). Loi 2004-39 (LF 2005), J.O.
  n° 6203 du 29-01-2005, p. 74 : art. 22 (CGI art. 99-b, 111-I-1°, 114), « applicable aux revenus perçus à
  compter du 1er janvier 2005 » → 13,2 % confirmé au 2005-01-01 (étape `salaires-2005`). Loi 98-52, J.O. n° 5838
  du 02-01-1999, p. 737-738 : barème de l'art. 112 vérifié sur l'image ; l'art. 3 (revenus perçus à compter du
  1er janvier 1999) nomme les art. 104 et 111, pas l'art. 112 — date 1999 du barème conventionnelle (alignée sur
  le plafond de l'art. 104). openfisca-senegal PR #139 → 0.29.6 (PyPI). J.O. 5742, 5838, 6203 et 6387 inscrits
  dans `sources/citations-jo.yml` (PDF dans `corpus/senegal/jo/`). Accord valeur 124/124, date 122/122, texte
  116/116.
- Fait (26/12) : droit proportionnel sur les salaires de l'ancien CGI (art. 111-I-1°) saisi dans le guide
  (`droit_proportionnel_salaires_seuil`, `droit_proportionnel_salaires_taux`) et daté dans le modèle : 0 % jusqu'à
  600 000 F et 11 % au-delà pour les revenus perçus à compter du 1er janvier 1999 (loi 98-52, art. 2 et 3,
  J.O. 5838 p. 737), seuil de 700 000 F pour les revenus 2005 (LF 2005, art. 22, J.O. 6203 p. 74), fin au
  2013-01-01 (CGI 2012). Chiffres lus sur l'image (l'OCR donnait « 1 % » en 2005). openfisca-senegal PR #140
  (0.29.7) et #141 (0.29.8, référence 2012-31). Accord valeur 129/129, date 127/127, texte 121/121.
- Fait (26/12) : taux de l'art. 111-3° de l'ancien CGI (10, 13, 15, 16 et 8 %) datés du 1997-01-01 — loi 97-11,
  art. 3 et 4 al. 2 (J.O. 5742, p. 192 et 195) et loi 97-19 (LFR 1997), art. 4 et 5 (J.O. 5778, p. 571), chiffres
  vérifiés sur l'image ; abattements de l'art. 114 (10 % retraite avant les 13,2 % de 2005, 15 % du droit
  progressif) dans la rédaction de la loi 95-06 du 5 janvier 1995 (J.O. 5619, p. 77-78), datés des revenus 1995
  (date conventionnelle « au plus tard » : seuls 99 a et 114 al. 3 rétroagissent au 1994). Guide : étapes
  `retenue-1995` et `capitaux-1997`, paramètres `abattement_droit_progressif` et
  `droit_proportionnel_capitaux_mobiliers` (ensemble sur le nœud `bareme_impot_proportionnel`, rendu possible par
  core PR #100 : seules les bandes des `libelles` comptent). openfisca-senegal 0.29.9 (PR #142) et 0.29.10
  (PR #143, loi 2012-31 citée pour la fin des abattements). J.O. 5619 et 5778 inscrits dans
  `sources/citations-jo.yml`. Accord valeur 132/132, date 130/130, texte 125/125.
- **Fait (26/12, suite)** : la version consolidée annotée du CGI de 1992 (DGID 2008, fiduciasn.com, `cgi_fondas.pdf`)
  marque chaque disposition modifiée d'un « (Loi …) » ; elle n'en marque aucune pour les art. 99 c (p. PDF 102) et
  111-I-2 (p. PDF 111) : rédaction d'origine de la loi 92-40. openfisca-senegal 0.29.11 (PR #144, PyPI) : fonciers
  20 % et frais professionnels 10 % datés des revenus 1993 (au plus tard ; J.O. 5476 non lu, décision du 26/12 : pas
  de démarche), fin du taux foncier au 2013-01-01. Guide : paramètres `abattement_frais_professionnels` et
  `droit_proportionnel_fonciers` (étape `cgi-1992#1`) ; étape `cgi-1992` complétée de l'art. 111-I-4° al. 2 (BIC,
  BA, BNC : 25 % au-delà de 330 000 F, loi 98-52, J.O. 5838 p. 738, lu sur l'image ; revenus 1999). Accord valeur
  136/136, date 134/134, texte 129/129. PCC CEDEAO : l'acte est le protocole A/P1/7/96 (art. 7, 0,5 %), déjà relu dans
  core-uemoa (note tec-uemoa-cedeao) ; paragraphe du chapitre impôts indirects corrigé (il disait « introduit avec le
  tarif de 2015 ») : perçu au Sénégal en 2003 au plus tard (OMC WT/TPR/S/119), régime définitif au 1er juillet 2003
  (rapport intérimaire 2003 du Secrétariat exécutif de la CEDEAO, § 166).
- Reste (sans décision) : abattement fixe de 1 800 000 F sur les pensions d'avant 1996 (rédaction d'origine de
  l'art. 96, absente de la consolidation de 2008) ; date de début de perception du PCC au Sénégal ; PCC non chiffré
  (ni paramètre du modèle ni ligne des tableaux douaniers) ; BIC 25 % / 330 000 F hors modèle (pas de variable).
  Point du 28/12 : (1) 1 800 000 F d'avant 1996 : indécidable sans le J.O. 5476 (CGI 1992), pour lequel la
  décision du 26/12 est de ne pas faire de démarche → en sommeil ; (2) PCC : une recherche web bornée n'apporte rien
  de mieux que « 2003 au plus tard » (OMC WT/TPR/S/119) → en sommeil ; (3) BIC hors modèle : créer une variable
  BIC dans openfisca-senegal est une extension du modèle, pas une correction → à trancher (DÉCISION : A. ne rien
  faire, le guide documente le taux ; B. variable `benefices_industriels_commerciaux` et droit proportionnel 25 %
  de l'ancien CGI, sans donnée d'enquête pour l'alimenter ; recommandation A tant qu'aucune simulation ne vise les
  indépendants avant 2013). Décision de l'utilisateur (28/12) : option A, rien à faire.
- openfisca-senegal 0.29.4 publiée sur PyPI (25/12) ; guide : PR #63 fusionnée (main 02393a3).

## Rendement de l'IR et de l'IS par les rapports d'exécution budgétaire du MFB (branche `rendement-ir-is`, non commité)

Fait : clés `mfbexec2022t4`, `mfbexec2024t4`, `mfbexec2025t4` ; § « Le rendement » de l'IR
(@sec-ir-rendement) et de l'IS (nouveau @sec-is-rendement), tableaux engendrés par
`src/reperes_senegal/execution.py` depuis `data/seriescache/sn-execution-recettes-detail.csv`,
deux nomenclatures jamais raccordées (annexe 1 « MSFP » 2021, 2022, 2024 ; tableau 3
administratif 2024, 2025) ; passages aux comptes (2022 : A1111 525,08 Md contre D.5 ménages
558 040 M ; A1112 450,24 Md contre D.5 sociétés 510 162 M) ; encadrés « Dans les comptes » IR/IS
chiffrés par le crochet `scripts/encadres_montants.py` (`plan-macro.yml`, `guide_amounts`).

- [x] ~~`RECHERCHE ir-rendement-2023`~~ : résolu (branche `recettes-par-impot-2017-2023`) — rapport
  T4 2023 capturé (clé `mfbexec2023t4`, annexe 1 p. 28) et rapport T4 2020 (clé `mfbexec2020t4`,
  annexe 1 p. 21 imprimée, années 2019-2020) ; séries `sn-execution-msfp-*` continues 2019-2024 ;
  ancres retirées et prose des §§ « Le rendement » (IR, IS, TVA, douane, accises, enregistrement)
  réécrite sur 2019-2024.
- `RECHERCHE ir-rendement-nomenclatures` : contenu des lignes A1111 / A1112 (annexe 1) et
  « Impôts sur le revenu » / « Impôts sur les sociétés » (tableau 3) ; pourquoi l'IS 2024 vaut
  610,76 Md dans l'une et 420,2 Md dans l'autre (IR : 659,22 contre 747,7) pour des recettes
  fiscales presque identiques (3 692,11 / 3 693,3). Pistes : guide de nomenclature budgétaire
  (directive UEMOA n° 08/2009, nomenclature budgétaire de l'État), DGID, TOFE MFB.
- **Séries avant 2019** (2019-2020 faits par le rapport T4 2020) : rapports T4 antérieurs (2013-2018), lois de règlement ; puis ratio au PIB
  par segment de base. Réforme 2013 (IR) à marquer.
- **Passage aux comptes** : note méthodologique ANSD des comptes des secteurs (D.5 : champ S13,
  patrimoine, base caisse/droits constatés) ; écarts 2022 de 33 Md (IR) et 60 Md (IS) non
  expliqués.
- Les mêmes rapports isolent TVA, douane et accises (`sn-execution-msfp-*`) : le rendement propre
  des chapitres TVA / douane / accises reste « non chiffré » dans le texte ; chantier à ouvrir.

## Règle commune des modèles (roadmap, 26/12/2026)

- [x] (MOD-23, openfisca-senegal#155, 27/12 : tests/test_years.py sur le gabarit du socle, 0.29.22 non publiée) REVENUS = entrées fournies par l'injecteur d'enquête ; IMPÔTS INDIRECTS (TVA, accises) = cadre CEQ
  (consommation × taux effectifs), pas le modèle pays (exemple : openfisca-cote-d-ivoire 2.4.0, #123,
  `tests/test_years.py` avec `OUTSIDE_MODEL`). À appliquer à openfisca-senegal quand on touche à `test_years`
  ou aux revenus ; une variable de revenu sans formule pour certaines années se déclare en entrée. Pas d'urgence.

## Mesures fiscales 2025 non documentées (bilan 2024-2026, 26/12)

- [x] Fait (26/12, § sec-indirects-2025 des impôts indirects, textes vus sur l'image du J.O. 7853 ; produit
  2025 de 4,2 Md, RTEB T4 2025 pp. 12 et 16). Ancien report : loi 2025-17 du 27-09-2025 (J.O. 7853, pp. 1273-1274, effet 04-10-2025) : taxe sur les transferts d'argent
  (0,5 %, plafond 2 000 F, art. 395-399 ter), jeux de hasard (art. 212 quater, quinquies), timbre des quittances
  (art. 516), assiette de la taxe sur les véhicules (art. 439), tabac 100 % et alcool 65 %/40 % (déjà
  au chapitre accises, clé `loi2025-17`) ; les trois taxes nouvelles ne sont décrites nulle part (choix éditorial :
  encadré « mesures de 2025 » dans impôts indirects, à faire avec le rédacteur sur la base du J.O.).
- [x] LFR 2026 : mise en vigueur par le décret n° 2026-2416 du 19-11-2026 (rejet de l'Assemblée) ; documentée le
  26/12 (PR lfr-2026-decret). Restent : (a) openfisca-senegal, IMF par service (1 M/10 M, 500 k/5 M, 250 k/5 M)
  si une variable de service d'immatriculation existe, sinon note au paramètre ; (b) publication du décret au
  J.O. (n° postérieur à 7939) pour la référence officielle ; (c) capture : FAITE le 26/12 (option A de l'utilisateur),
  décret → corpus/national-sources/sn-decret-2026-2416-lfr-2026.pdf, J.O. 7922-7930 et 7933-7935 →
  senegal/corpus/official-gazettes/2026 (ppg-collect, provenance.csv) ; registre west-africa PR #13. OCR et
  indexation FTS FAITS le 26/12 (`ppg-corpus adopt`, core #224, puis `ppg-corpus ocr --list`) : 12 fascicules
  `indexe_ocr`, 0 illisible, pages relues (noms, dates lisibles ; « 1® » pour « 1er »). Défaut core signalé et
  corrigé (#232 : `adopt --ocr` océrisait toute la destination). J.O. 2019-7247 adopté (couche texte). Ancien report : à la publication de la LFR 2026 (projet : IMF art. 28, transferts d'argent art. 27 et 29, timbre art. 30,
  enregistrement art. 537 art. 31) : la lire, puis dater. J.O. 7857-7871 absents de vie-publique.sn ; 7922-7935 lus le 26/12 (rien), capturés le 26/12 ; 7936-7938 absents du site.


## Références du modèle non datées, palier C (27/12, après openfisca-senegal 0.29.21, PR #154)

`ppg-explorer audit` (actif dans ppg-sanity depuis la PR #124 : `[modele]` dans socle.toml) : palier C 57 → 27 ;
32 paramètres datés d'après les textes déjà établis par le guide, titres 43/43. Restent, faute de texte lu
(en sommeil, sans source) :
- IR : `abattement_salaire`, `frais_professionnels`, `forfaitaire` (dates conventionnelles 1993/1995) ;
  `bareme_impot_progressif_par_part` (1999, clause d'effet muette sur l'art. 112) ; `revenus_fonciers` (1993,
  CGI 1992 non lu) ; `salaires_imposables` (loi 2004-39 reconduit 11 %, aucune date de valeur correspondante).
- CGU, 3 montants : date 2007 conventionnelle (loi 2006-17 sans clause d'effet). À relire : taux CGU 2020 datés
  par la règle du 1er janvier (loi 2019-17, art. 22 et 27, sans clause d'effet propre).
- Contribution foncière (`cfpb`) : décret 2020-765 sans date de valeur correspondante ; CGI 2012 p. 1510-1511 non lues.
- TVA `taux_reduit` : texte instituant le taux non retrouvé.
Volet cotisations : `backlog-cotisations-sociales.md`, même date.

- [x] (28/12, report core-uemoa, core#352) Douane, étape 2015 : elle citait le PDF du TEC UEMOA de 2017, qui ne
  prouve que l'édition 2017. Elle cite désormais la déclaration d'Abuja du 15-12-2014 (date), l'acte additionnel
  A/SA.1/06/09 (35 %) et le règlement C/REG.1/06/13 (catégories). Le règlement 06/2014 est seulement mentionné
  (attesté). Nouvelle étape 2017 (SH 2017, règlements 01/2019 et 02/2019, BO UEMOA n° 105) avec le PDF de 2017.

## GUI-64 — dispositions à prouver (27/12, Q164 a)

Niveau 2 calculé par les citations (`ppg-verification --provisions-csv`). Fait : 18 → 11 non prouvées, 4 → 7 chapitres
vérifiés (J.O. 6007, 6291 téléchargés au corpus local et océrisés ; J.O. 7247, décret 2026-2416, notes ANSD/MEFP
base 2014 et 2021 inscrits à `sources/citations-jo.yml`). Restent :
- [ ] CGU 2004 (loi n° 2004-12, J.O. n° 6149) : fascicule absent de vie-publique.sn (listing 2004) ; seule une
  reproduction privée (juriafrica) existe : pas de copie officielle, indécidable sans le J.O.
- [ ] (TXT-28, 27/12 : date de la TVA corrigée, 5 étapes vérifiées ; indirects 6/7, retraites 9/10) Étapes au statut
  « annonce » ou « a_reconstituer » : TVA 1980 et taux réduit 2011 ; retraites IPRAO 1958-1975, âge de 60 ans
  (février 2015), délai de stage 2017, Code des pensions de 1981 (loi 81-52). Trouvé et lu :
  - [x] TVA : loi n° 79-55 du 25-06-1979 (J.O. 4713, numéro spécial du 13-07-1979, art. 344 et 354 : 18,5 / 5 / 50 %,
    TPS 15 %) ; la date « 1980 » était fausse ; effet 16-07-1979 par la règle de la loi 70-14 (comme en 2001).
  - [x] Décret n° 75-455 du 24-04-1975 (J.O. 4422, p. 627-628, hors sommaire) : étape ipres-1975 vérifiée.
  - [x] Arrêté n° 01418 du 02-02-2015 (J.O. 6847, p. 454-455, délibération 02/14 du Collège des représentants) :
    âge de 60 ans, étape au 2015-02-02 vérifiée.
  - [x] Loi n° 81-52 (J.O. 4852 du 22-08-1981, p. 787-800 : 55 ans, 2 %, 10 % / 20 %) et loi n° 2002-08 (J.O. 6038,
    p. 1014-1017 : 60 ans, 1,80 %, 12 % / 23 %, effet 01-01-2002) : étape scindée en 1981 et 2002, vérifiées.
  Restent (pistes du juriste, PDF et OCR dans /tmp/txt28) :
  - [ ] Taux réduit 2011 : texte instituant introuvable (2e passe, 27/12 : LFI 2011 = loi 2010-16, J.O. 6600 du
    09-07-2011, art. 1-8 sans TVA ; LFR 2010-23, J.O. 6580, rien ; sommaires 6561-6634 rien). Ajoutés : presse du
    09-11-2010, rapport de commission de la loi 2015-06 (taux préexistant). Pistes : annexes de la LFI (p. 15-44),
    LFR 2011-16 (J.O. non identifié), texte d'origine de l'art. 369 du CGI de 2012.
  - [ ] Délai de stage 2017 : introuvable (sommaires des J.O. 6899-7253 parcourus). Trouvé en chemin : arrêté
    n° 9115 du 24-06-2016 (J.O. 6959, p. 1175 ; retraite sans abattement pour inaptitude ou pénibilité), ajouté comme
    étape vérifiée (retraites 9/10). Pistes : corps des J.O. 2016-2017, 2e page des arrêtés sur dgtss.gouv.sn.
  - [x] Décret n° 76-017 du 09-01-1976 (29/12) : J.O. 4480 du 20-03-1976, p. 422-423 (OCR des corps 4469-4490 ;
    art. 21 vérifié sur l'image) ; entrée en vigueur du décret 75-455 reportée au 1er janvier 1976, art. 11 (fonds
    collectif) remplacé ; étape ipres-1975 et citations-jo.yml mis à jour.
  - [ ] Arrêté n° 3043 du 09-03-1978 (statuts
    et règlements intérieurs de l'IPRES) ; lois 96-01, 98-10, 2000-03 (taux du Code des pensions entre 1981 et 2002) ;
    taux de TVA entre 1979 et 2001.
  - Passe catalogue (29/12, `gazette.sqlite` du 28/12, 4 152 textes ; `gazette_search` / `gazette_fulltext`) : les
    trois restes sont **indécidables par le catalogue**, qui n'a aucun fascicule (ni local ni distant) pour 1976-1978,
    2011, 2014, 2017 et 2018 (2010 : 57 dont 1 local ; 2016 : le seul 6959).
    - Décret 76-17 : search « 76-17 » (tous ans : 7 bruits 2022-2023), « IPRES » (decret, 1976), « retraite »
      (1976) : 0 ; fulltext « 76-17 » (1976-1977) : 0, « décret n° 76-17 » (tous ans : bruits 2026, loi 76-67 et
      loi 64-46), « Institution de Prévoyance Retraite » (1976) : 0, « article 21 du décret n° 75-455 » (1975-1977) :
      seul le sommaire du J.O. 4422 ; search « 3043 » (1977-1979, arrêté de 1978) : 0.
    - Délai de stage 2017 : search « IPRES » (2013-2026), « stage » (arrete) : 0 ; fulltext « délai de stage »
      (2015-2019) : 0, (tous ans) et « stage préalable » : seulement la loi 2026-19 (J.O. 7932, art. 215,
      p. 1707 : 120 mois ou 1 000 points), déjà citée par l'étape 2026.
    - Taux réduit 2011 : search « taux réduit » (2010-2012), « 2011-16 », « loi de finances 2011 » (loi) : 0 ;
      « 2010-16 » : 3 bruits ; fulltext « taux réduit », « taux réduit de 10 », « hébergement et de restauration »
      (2009-2013) : seulement le CGI 2012 (J.O. 6706, art. 369, pdf 82), déjà cité ; « directive n° 02/2009 » :
      seulement des J.O. 2022-2025.
    - Fait (29/12, accord roadmap) : J.O. de 1976-1978, 2011 et 2016-2018 collectés (540 fascicules,
      sources-senegal#5) ; OCR (a) des corps 1976 n° 4469-4490 : décret 76-017 trouvé (senegal#162,
      openfisca-senegal#166) ; OCR (b) des sommaires (3 p.) de 2011, 2017, 2016, 2018 (322 fascicules) ; catalogue
      refait (5 902 textes, 2 082 fascicules dont 1 230 locaux ; ancien en `gazette.sqlite.prec-20261229T0930`).
      (c) 1977-1978 non lancé (1976 a suffi).
    - Bloc (b), résultat : **indécidable par les sommaires**. Taux réduit 2011 : sommaires 2011 sans texte TVA
      (grep « TVA », « valeur ajoutée », « taux réduit », « loi de finances » : seulement la LFI 2011, loi 2010-16,
      J.O. 6600 p. 719, et la LFR 2010-23, J.O. 6580, déjà lues) ; fulltext « taux réduit », « hébergement et de
      restauration » (2010-2012) : seulement le CGI 2012. Délai de stage 2017 : sommaires 2016-2018 sans texte IPRES
      (« IPRES », « stage », « retraite », « Prévoyance Retraite » : seulement l'arrêté 9115 de 2016, J.O. 6959,
      déjà cité, les lois 2017-25 et 2018-12 sur le Code des pensions, et un règlement d'IPM, J.O. 7182, p. 18 :
      stage de deux mois pour la maladie). Restent : OCR complet du J.O. 6600 (annexes de la LFI 2011) et des corps
      2016-2017 (plusieurs jours de calcul), ou une source IPRES (délibération du conseil d'administration).
    - J.O. 6600 (LFI 2011, loi 2010-16) océrisé en entier (29/12, 44 p.) : **aucune disposition de TVA**. Le texte
      (art. 1er à 18, pdf 8-12) n'arrête que les ressources, charges et crédits ; les annexes (pdf 13-44 : recettes par
      article budgétaire, crédits, taxes parafiscales en annexe VI, pdf 34) ne citent ni la TVA ni un taux réduit
      (recherche « TVA », « valeur ajoutée », « taux réduit », « hébergement », « restauration », « directive »). Le taux
      réduit de 2011 n'est pas dans la LFI 2011 ; texte instituant toujours non identifié (pistes restantes : LFR 2011,
      J.O. non identifié ; arrêté ou décret de 2011 hors sommaire). Délibération du CA de l'IPRES sur le délai de
      stage : demande possible notée par roadmap (registre relations).

## TXT-10 — copie locale du guide versée au dépôt de sources, catalogue JO refait (28/12) : PR ouverte

- Feu vert roadmap (copie, sans déplacement ni suppression) : `corpus/senegal/jo` (19 JO) et `textes/JO-7183` vers
  `official-gazettes/<année>/`, 9 textes vers `national-sources/textes/` ; policy-guides-sources-senegal#4 (catalogues),
  **à ne pas fusionner sans roadmap**. Adoptés (`ppg-corpus adopt --index`), OCR du seul JO 4422 (24 p., 4 min).
- `gazette.sqlite` refait avec core fe3abcd (4 079 textes, 1 542 fascicules dont 690 locaux) ; ancien gardé en
  `gazette.sqlite.prec-20261228T1305`. Décret 75-455 : trouvé par `75455` (sommaire OCR sans tiret) et par motif
  (« employeurs », decret, 1975 : rang 1) ; `gazette_fulltext` « 75-455 » : JO 4422, pdf 13 (= guide).
- 28/12 après-midi (TXT-10 B, core#387, senegal#159) : OCR des 18 scans fait (322 p., 18 indexés, 0 illisible) ;
  catalogue refait (4 152 textes, 13 061 pages ; ancien en `gazette.sqlite.prec-20261228T1436`) ; « 75-455 » trouve
  « 75455 » ; plein texte 75-455 : pdf 2 (sommaire) puis 13 (corps). Restent : arrêté 034269 sans page (sommaire
  « à relire ») et introuvable par « portant application » (césure « applica- : tion » non recollée) ; JO 4713 daté
  1979-07-18 au catalogue contre 13/07 au nom du fichier.
- Reports (avant OCR) : 18 JO copiés restaient `scan_sans_texte` ; JO-5741 sans URL ; URL des 9 textes
  inconnues ; `gazette_search` « 75-455 » ne trouve pas « 75455 » (normaliser le numéro : core) ; suppression de la
  copie du guide : question à part (roadmap).

## Q262 — documents nationaux hors JO rangés dans le dépôt de sources du pays (28/12, Q262 a) : fait

- `ppg-move` de `west-africa/corpus/senegal` vers `senegal/corpus/national-sources` (liens physiques, 465 fichiers,
  0,19 Go, mêmes inodes) ; `benjello/policy-guides-sources-senegal#2` : 3 catalogues `provenance.csv`, README ;
  `ppg-catalog check` : senegal/corpus 732 binaires, 0 non catalogué, 0 absent.
- Guide : `ppg-repath` (`--repo west-africa=senegal`, `--repo sources-afrique-ouest=senegal`), 60 citations dans
  17 fichiers ; 16 résidus = URL de l'ANSD, inchangés à raison ; agents reconfigurés ; `ppg-verify-all --no-render` OK.
  Correctif (senegal, branche q262-repath-correctif) : `--repo` avait aussi réécrit 36 chemins de la copie locale du
  guide (`corpus/senegal/jo/` et `corpus/senegal/textes/`, hors Git, 31 fichiers) vers un
  `corpus/national-sources/{jo,textes}/` inexistant ; rétablis (25 `fichier_local` de citations-jo.yml tous présents).
  MANIFEST : sans objet (l'entrée `policy-guides-sources/senegal/corpus` couvre le nouveau dossier).
- Reports : ancien chemin `west-africa/corpus/senegal` gardé jusqu'à la passe A et l'accord de l'auteur
  (suppression : roadmap). `src/reperes_senegal/jo_sn.py` : fait le 28/12 (Q278 a), défaut
  `$POLICY_GUIDES_SOURCES/senegal/corpus/official-gazettes/<année>/` (`dossier_jo`, tests/test_jo_sn.py).
  `dgid-CGI-2025.pdf` est bien dans la copie locale du guide (`corpus/senegal/textes/`) : citation juste.
  Copie locale `corpus/senegal/{jo,textes}` du guide (31 fichiers hors Git, hors ~/data) : à verser au dépôt de
  sources pays (JO vers `official-gazettes`, textes vers `national-sources`), décision de roadmap. `west-africa/corpus` : 14 fichiers catalogués
  absents (cogneau/tunisie, faolex Côte d'Ivoire et Mali), sans lien avec ce lot.

## TXT-06 — corpus JO rangé dans le dépôt de sources du pays (28/12, Q188 a) : fait

- `benjello/policy-guides-sources-senegal` (privé) ouvert par `ppg-init --sources` ; #1 : `ppg-move` de
  `official-gazettes/senegal` vers `senegal/corpus/official-gazettes` (liens physiques, 970 fichiers, 3,54 Go,
  `corpus_cache.db` et `ocr/` compris ; `ppg-catalog check` : 670 binaires, 0 non catalogué) ; agents configurés.
- Manifeste ~/data : machine-config#3 (3 entrées ; ancien chemin gelé).
- senegal#151 : `ppg-repath`, 78 citations dans 20 fichiers (`corpus.yml`, `citations-jo.yml`, notes, agents,
  `collecter_recent.sh`, `inventaire_fts.py`) ; 288 résidus = noms de fichiers nus, inchangés à raison ;
  ppg-core monté (core#361), agents reconfigurés ; `ppg-verify-all --tout` OK.
- Reports : ancien chemin `official-gazettes/senegal` et lien `~/projets/jo-senegal` gardés jusqu'à la passe A
  restic et l'accord de l'auteur (suppression : roadmap). `west-africa/corpus/senegal` (184 Mo : ANSD, Cour des
  comptes, budget, décret 2026-2416) restait dans west-africa : rangé par Q262 (section suivante). Défaut core : `ppg-init --sources --guide <chemin absolu>` double le chemin dans `[session] voisins`.

## EHCVM 2021 provisoire sur lab-senegal (deploy, 29/12, Q340 b)

- [ ] Agrégats 2021 (openfisca-senegal 0.29.27) : TVA 957,8 Md, IR 192,9 Md ; revenu disponible 7 411,6 Md
  < consommation 9 401,7 Md (ratio 0,79). Attendu d'une enquête de consommation (revenus sous-déclarés) ; à
  documenter : base de revenu retenue pour la recette CEQ 2021 et confrontation aux comptes nationaux.

## GUI-30 — lisibilité (30/12) : 27 → 12 constats, cliquet posé

- Manifeste : `volume_mono_chapitre: entree` (Marché du travail : le chapitre SMIG devient la page d'entrée ;
  index.qmd engendré, A2 et B1 levés) et `parties_mono_volume: aplatir` (A1). Résumés des volumes Fiscalité et
  Cotisations sociales réécrits pour ne plus redire la présentation (B1 ×2). Ouverture des IPM : redite levée (B1).
- « Dans les comptes » fusionné avec « Des … au chiffre des comptes » (8 chapitres : C1 ×6, C2) ; dans IS et
  accises, passé en sous-section du rendement (sinon C6 à 4 sœurs).
- Restent au cliquet `lisibilite.lock.yml` : C1 ×10 (sections « taux en vigueur » et « Base législative » faites
  d'includes engendrés, faux positif connu ; « Continuités et ruptures » des indirects, 51 mots), B3 ×1 (tableau des
  dispositifs secondaires de l'IR, détail voulu), A3 (présentation des retraites lourde face à deux chapitres courts).

## Instantané sur openfisca-senegal 0.29.30 (30/12, après le relock de deploy)
- [x] `data/instantanes.yml` régénéré (0.29.26 → 0.29.30) : plafonds IPRES au 1976-01-01 (au lieu de 1950),
  accises de la loi n° 2009-19 au 2009-07-22. Dispositif droits-accises : étape `loi-2009-19` (alcools 40 %,
  boissons gazeuses 2,75 %, tabacs 45 %), J.O. n° 6480 du 18-07-2009, p. 782-783, fascicule collecté
  (`senegal/corpus/official-gazettes/2009/`), taux lus sur l'image ; citation inscrite (sources/citations-jo.yml).
  Accord valeur 177/185, date 171/177, texte 152/152, verrou relevé ; accises 8/8 contrôlées ; golden recapturé.
  Plafonds IPRES : le départ 1976-01-01 du modèle était signalé « date suspecte » (date du décret 76-017, pas
  d'un barème) ; étape `ipres-plafonds-avant-2008` (statut a_reconstituer) ajoutée aux cotisations sociales,
  qui dit la convention (246 000 / 738 000 F avant 2008, départ conventionnel au début du régime obligatoire).
- [ ] Lois de finances 2010 à 2012 non contrôlées pour les accises (même réserve que le modèle) ; 20 % des
  cigarettes économiques et taxe additionnelle 2009 (seuil de 18°) non saisis comme paramètres.

## SMIG, encadré « Quelle date retenir » : test de lecture avec M. Mendy (relations, 30/12)
- [x] (30/12 : pages essai-smig-a/b hors sommaire, note docs/notes/smig-lecture-mobile.md) Avant le jeudi 14/01 (10 h Dakar, rendez-vous à confirmer par lui ; lien de visio fourni par Mahdi) : préparer
  deux présentations sur mobile du SMIG de 1996 (A : encadré au-dessus du graphique, en ligne ; B : note sur la
  ligne du tableau) et la question posée sans indice : « Quel taux horaire s'appliquait en janvier 1996, et quelle
  date vous permet de le dire ? ». Page : site/fr/marche-travail/_salaire_minimum.qmd (encadré de #167).
- [x] (30/12, Q377 a, Q378 c) Page publiée : tableau « Le SMIG période par période » (date d'effet, taux horaire et
  mensuel, texte avec lien, J.O. daté) sous le graphique, note sur la ligne de 1996 en plus de l'encadré ; renvoi
  de l'encadré corrigé (vers ce tableau, et non plus vers l'onglet Données annuel). Module site/fr/marche-travail/_smig_tableau.py.
- [ ] (Q376 b : test sur juillet 2018) Après le test : forme retenue (encadré, note de ligne ou les deux) ; tableau « période par
  période » sur la page publiée ; renvoi faux de l'encadré à l'onglet Données à corriger ; puis retirer les pages
  essai-smig-* et l'entrée « Pages d'essai » de `[publication] build_steps` (socle.toml, core#509, #193), puis
  `ppg-deploy installer`.

## openfisca-ceq 3.2.1 sur lab-senegal (deploy, 30/12, deploy#186)
- [ ] TVA du lab, après la correction de #127 : 2011 345,1 → 309,4 Md (−10,4 %) ; 2021 EHCVM 957,8 → 848,1 Md (−11,5 %) ;
  la consommation agrégée change aussi (+4,4 % en 2011, appariement données/variables corrigé), à confirmer côté
  openfisca-ceq-afrique-ouest. Le niveau de TVA 2021 du lab dépasse celui de la chaîne afrique-ouest de 51 Md, avant
  comme après la correction : écart de périmètre (pondération ou options du lab ?) à instruire. Relock-auto des publics le 31/12.
