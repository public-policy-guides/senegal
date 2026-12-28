# Dépouillement hors ligne : IR et TVA du Sénégal (2020-2026)

Date : 2026-12-03. Travail entièrement hors ligne : PDF locaux `${POLICY_GUIDES_SOURCES}/senegal/corpus/official-gazettes/<année>/`
et index FTS5 `corpus_cache.db` (`textes_fts(fascicule, texte)`, clés `senegal-<année>-<numéro>`).
Pages localisées avec `pdftotext … | grep -n`, lues avec `pdftotext -f N -l N`. Fascicules
scannés : rasterisation `pdftoppm` (200 dpi) et `tesseract -l fra` **dans /tmp, hors index et sans
toucher aux PDF** ; tout fait tiré d'un OCR a été **vérifié à l'œil sur l'image de la page**.
Méthode : `socle-socio-fiscal/docs/conventions/du-corpus-au-repere.md`.

## Couverture du corpus (contrainte majeure)

| Année | Fascicules indexés | Scans sans texte | Trous (numéros absents) |
|---|---|---|---|
| 2020 | 133 | 1 | 7331 |
| 2021 | 102 | 0 | — |
| 2022 | 95 | 0 | 7535 |
| 2023 | 99 | 4 (dont 7686 du 23-12-2023) | 7646, 7681 |
| 2024 | 55 | 45 (janvier-septembre surtout) | 7692, 7699, 7702, 7720, 7734, 7735, 7759, 7769 |
| 2025 | 4 | 55 (quasi toute l'année) | 7817, **7857-7871 (oct.-déc. 2025)** |
| 2026 | 41 (couche texte d'OCR médiocre) | 10 (juin-juillet) | 7874, 7899, **7922-7938 (juil.-oct. 2026)** |

*État initial. Depuis le soir du 2026-12-03, tous les « scans sans texte » 2020-2026 sont océrisés
et indexés (`indexe_ocr`, 0 illisible) : voir la dernière section.*

La loi de finances pour 2020 (loi n° 2019-17 du 20 décembre 2019) est publiée en 2019 :
hors corpus local (le corpus saute de 2015 à 2020).

## Requêtes FTS utilisées

- `"portant loi de finances"` (≥ 2020) → 17 fascicules ; recensement des LFI/LFR 2020-2024.
- `NEAR(modifiant "code général des impôts", 5)`, `NEAR(modification "code général des impôts", 8)`
  → 7337, 7383, 7437, 7533, 7585 ; `"code général des impôts" OR "taxe sur la valeur ajoutée" OR
  "impôt sur le revenu"` (≥ 7688) → seulement 7849 et 7931 (2024-2026 très mal couverts).
- `"article 173"`, `"article 174"`, `"charges de famille"`, `"charge de famille"`, `"quotient
  familial"`, `"nombre de parts"`, `"réductions d impôt"` → seul 7533 touche le CGI (les autres
  occurrences : conventions fiscales 7315/7534, pensions 7501, code du travail 2026).
- `NEAR(tva 18, 6)`, `NEAR(taux tva, 4)`, `"taux réduit"`, `"article 369"`, `"article 380"` →
  taux de 18 % cité par 7497 et 7626 ; « taux réduit » de TVA : **aucune occurrence** 2020-2026.
- `ordonnance AND "code général des impôts" AND (covid OR pandémie)` → 7305 (ordonnance 002-2020).
- Scans : OCR des pages 1-2 (sommaire) des **112 fascicules scannés** 2023-2026, puis recherche
  `loi n°|ordonnance n°|finances pour|rectificative|code général des impôts` → LF 2025 (7800),
  LFR 2025 (7835), loi 2025-17 modifiant le CGI (7853) ; aucune autre loi fiscale.

## Fascicules lus (18 en lecture ciblée, + 112 sommaires de scans)

| Fascicule | Texte | Pages JO (pdf) | Constat IR / TVA |
|---|---|---|---|
| 7305 (25-04-2020) | Ordonnance n° 002-2020 du 23-04-2020, mesures fiscales COVID-19 | 891-892 (19-20) | CGI art. 185 bis : subvention = retenues sur salaires dues dès mars 2020 (entreprises touchées) ; 634 bis/ter, 706 bis. Barème intact |
| 7308 (30-04-2020) | Ordonnance n° 004-2020 (prévisions budgétaires) | sommaire | Pas de disposition fiscale |
| 7337 (08-07-2020) | Ordonnance n° 07-2020 du 17-06-2020 (LFR 2020) | 1410 (8) | Art. 28 : CGI art. 361-27) (exonération TVA, énergies renouvelables) et art. 442. Ni taux de TVA ni IR |
| 7383 (24-12-2020) | Loi n° 2020-33 du 22-12-2020 (LF 2021) | 2171-2176 (7-12) | Art. 24-25 : prestations de l'hébergement touristique agréé et de la presse « non recherchées en paiement » de la TVA du 1-10-2020 au 31-12-2021 (p. 2171) ; art. 37 : CGI art. 171 (étalement des revenus exceptionnels, p. 2173). Barème intact |
| 7437 (09-07-2021) | Loi n° 2021-29 du 05-07-2021 (LFR 1 2021) | 855-860 (5-10) | Art. 25 modifié : **abroge l'art. 25 de la LF 2021** (fin de la TVA non recherchée, p. 855) ; art. 45-58 : obligations déclaratives, taxe sur les bouillons, etc. Ni IR ni taux TVA |
| 7477 (29-11-2021) | Loi n° 2021-37 du 22-11-2021 (LFR 2 2021) | articles 2-20 | Aucune disposition fiscale |
| 7484 (24-12-2021) | Loi n° 2021-42 du 20-12-2021 (LF 2022) | 2028-2029 (6) | Art. 20 : point f) ajouté à l'art. 380 (livraisons de lait pasteurisé) ; art. 21-22 : textiles, corps gras. Ni IR ni taux TVA |
| 7497 (12-02-2022) | Décret n° 2022-86 du 17-01-2022 (biocarburants) | 115 (13) | Art. 42-43 : structure de prix « TVA de 18 % » |
| 7533 (27-05-2022) | Loi n° 2022-19 du 27-05-2022 (LFR 2022) | 591-604 (1-14) | Art. 42 : art. 174-1, impôt plafonné à **43 %** (p. 597) ; art. 52 : art. 173, barème 0/20/30/35/37/**40/43 %** (p. 598-599) ; art. 63 : art. 361-5) et 26) (exonérations TVA, p. 601). Confirme le repère |
| 7585 (31-12-2022) | Loi n° 2022-22 du 19-12-2022 (LF 2023) | 1478-1482 (6-10) | Art. 19 : art. 361-1 (chambres des cliniques privées exclues de l'exonération) ; art. 24, 31 : TVA des services numériques (art. 363-4, 355 bis). Ni art. 173-174 ni taux |
| 7626 (12-05-2023) | Décret n° 2022-720 du 24-03-2022 (prix du gaz importé) | 601 (3) | Art. 22 : « en application de la directive n° 02/98/CM/UEMOA … un taux de TVA de 18 % » |
| 7687 (26-12-2023) | Loi n° 2023-18 du 15-12-2023 (LF 2024) | 1504-1510 (6-12) | Art. 34-35 : art. 355 et 355 bis (TVA numérique, p. 1508) ; art. 39 : art. 258, rémunérations occultes au taux de 43 % (p. 1509). Ni art. 173-174 ni taux |
| 7800 (13-01-2025), scan | Loi n° 2025-02 du 06-01-2025 (LF 2025) | 31-38 (1-8) | Art. 18 : abrogation de l'art. 185 bis ; art. 21 : de l'art. 634 ter ; art. 30 : art. 212 ter, retenue libératoire de 10 % sur prestations médicales (p. 36-37) ; art. 33-34 : art. 372 (point 3-e) et 393 (restitution du crédit de TVA). Ni art. 173-174 ni taux |
| 7835 (10-07-2025), scan | Loi n° 2025-10 du 08-07-2025 (LFR 2025) | 791-796 (1-6) | Titre II = art. 41-43 (hydrocarbures, décret d'avance, dettes) : aucune disposition fiscale |
| 7836 (12-07-2025), scan | (OCR complet, hit de sommaire) | — | Décrets d'organisation, états financiers : hors sujet |
| 7849 (13-09-2025) | Arrêté n° 021868 du 12-06-2025 | 1188 (18) | Création du Comité de coordination de la **réforme du CGI** |
| 7853 (02-10-2025), scan | Lois n° 2025-17 et 2025-18 du 27-09-2025 | 1272-1274 (14-16) | 2025-17 : jeux de hasard (20 %), transferts d'argent (0,5 %), alcools (65 %/40 %), tabacs (100 %), timbre. Ni IR des personnes ni taux de TVA. 2025-18 : téléphones « recherchés en paiement … de la TVA » à l'importation |
| 7873 (08-01-2026) | Loi n° 2025-19 du 22-12-2025 (LF 2026) | 15-20 (1-6) | Titre II = art. 19-26 (droit de sortie cajou, dépenses, hydrocarbures, saisie-attribution, parapublic) : **aucune modification du CGI** |

## Constats

1. **Barème IR après 2022 : aucune modification** dans le corpus. Le barème de la LFR 2022
   (art. 52) et le plafond de 43 % (art. 42) restent en vigueur pour les revenus 2023-2026 :
   ni la LF 2023, ni la LF 2024, ni la LF 2025, ni la LFR 2025, ni la loi 2025-17, ni la LF 2026
   ne touchent les art. 173-174. Les seules retouches de l'IR des personnes sont latérales :
   art. 171 (LF 2021), art. 258 à 43 % (LF 2024), retenue libératoire art. 212 ter (LF 2025),
   subvention COVID art. 185 bis (2020, abrogée en 2025).
2. **Réductions pour charges de famille / plafond (art. 174)** : seul changement 2020-2026, le
   plafond porté à 43 % du revenu imposable (LFR 2022, art. 42, p. 597). Aucune modification
   des réductions elles-mêmes (le terme « quotient familial » n'apparaît dans aucun texte).
3. **TVA** : le taux normal de 18 % est cité expressément en 2022 (deux décrets) ; aucune loi de
   finances ou loi fiscale 2020-2026 ne modifie le taux normal ou le taux réduit. Le **taux réduit
   de 10 %** n'apparaît dans **aucun** fascicule 2020-2026 : sa confirmation dépend toujours du
   CGI 2012 (JO 6706, scan sans texte). Seule mesure touchant l'hébergement touristique : la
   TVA « non recherchée » d'octobre 2020, abrogée par la LFR du 5 juillet 2021.
4. **Pagination** : le repère citait la loi 2022-19 « p. 591 » (début de la loi) ; l'art. 173
   est p. 598-599 et l'art. 174 p. 597 — précisé dans `impot-revenu.yml` et `citations-jo.yml`.
5. Curiosités de texte : la LFR 2022 annonce modifier « les points 1 et 2 de l'article 173 »
   mais numérote le texte réécrit « 3. » (p. 598) ; elle date la LF 2022 tantôt du 20, tantôt
   du 30 décembre 2021 (art. 1er et 2) — le JO 7484 donne le 20 décembre ; le sommaire du JO
   7800 date la LF 2025 du « 05 janvier », le titre et la signature du 06 janvier 2025.

## Reports et lacunes (→ backlog)

> Mise à jour du 2026-12-03 (soir) : voir la section « OCR complet des 115 scans » en fin de
> note ; les deux premiers reports historiques (taux réduit / art. 369, OCR complet 2024-2026)
> sont **levés**.

- ~~**Taux réduit de TVA (10 %) et art. 369**~~ : levé (JO 6706 océrisé, p. 1525 vérifiée).
- **Date d'effet du barème 2022** : la loi 2022-19 n'en fixe pas pour les art. 173-174 ; le
  repère retient les revenus 2022 (`date_effet: 2022-01-01`) — à confirmer (circulaire DGID ?).
- **Fascicules manquants** non téléchargés : 7857-7871 (oct.-déc. 2025) et 7922-7938
  (juil.-oct. 2026) — une loi fiscale de fin 2025 ou une LFR 2026 pourrait s'y trouver ;
  téléchargement soumis à l'accord humain.
- ~~**Scans 2024-2026** : seuls les sommaires lus~~ : levé (OCR complet des 115 scans, voir fin).
- **LF 2020** (loi 2019-17) et **LFR 2020** hors ordonnance 07-2020 : corpus 2019 absent.
- Non traités au-delà de ce qui est cité : les retenues sur revenus de capitaux mobiliers (taux
  réécrits dans le même art. 173 par la LFR 2022, p. 599) et le détail des exonérations de TVA
  (art. 361).

## Complément — fascicules absents (vérifié le 2026-12-03)
Le listing de vie-publique.sn ne publie pour 2025 que les n°7797-7856 et, pour 2026, 51 des
68 numéros de la plage 7872-7939. Les n°7857-7871 (oct.-déc. 2025) et les trous de 2026 sont
**absents de la source en ligne**, pas du moissonnage (sondage rafraîchi : 0 nouveau fascicule).

## Complément — relecture sur textes complets (OCR ciblé, 2026-12-03)
Repérage par sommaires des 115 scans 2020-2026 (`ppg-corpus ocr --toc-pages 2`), puis OCR
complet de 14 fascicules fiscaux. Confirmations : aucun changement du barème (art. 173) ni des
taux de TVA (art. 369) dans les fascicules 2023-2024 ; la LF 2025 (JO 7800) institue l'art.
212 ter (retenue libératoire de 10 % sur les honoraires médicaux, p. 37 — taux vérifié à l'œil).
Art. 369 du CGI 2012 (JO 6706, p. 1525) désormais lu sur le texte : 18 %, réduit 10 %.

## OCR complet des 115 scans 2020-2026 et relecture (2026-12-03, soir)

**OCR.** Au point de départ, 20 fascicules seulement étaient océrisés en entier (`indexe_ocr`) ;
96 n'avaient que leur sommaire (`indexe_sommaire` : 38 en 2024, 48 en 2025, 10 en 2026). OCR complet
de ces 96 (1 735 pages) par `uv run ppg-corpus ocr --manifest corpus.yml --list <lot>` en
6 lots parallèles (`OMP_THREAD_LIMIT=1`, ~45 min), textes dans `${POLICY_GUIDES_SOURCES}/senegal/corpus/official-gazettes/ocr/`,
**aucun PDF modifié**. Résultat : **0 illisible** ; tous les scans 2020-2026 sont `indexe_ocr`
(2020 : 1, 2023 : 4, 2024 : 45, 2025 : 55, 2026 : 10 ; plus le CGI 2012, n° 6706). Seule page
quasi vide par fascicule : la dernière (4e de couverture). Reste `scan_sans_texte` hors périmètre :
n° 6828 (2015).

**Requêtes FTS sur 2024-2026 océrisés** : `"loi de finances"`, `"rectificative"`, `"code général
des impôts"`, `"taxe sur la valeur ajoutée"`, `"impôt sur le revenu"`, `"article 173"`,
`"article 369"`, `"taux réduit"`, `NEAR(tva 10, 8)`, `"décret d avance"`, et relevé de toutes les
« Loi n° 2023/2024/2025-NN » (titres de sommaire).

| Constat | Source vérifiée |
|---|---|
| **LF 2024** : loi n° 2023-18 du 15-12-2023, sans art. 173-174 ni taux de TVA — confirmé | JO 7687 du 26-12-2023, p. 1504-1510 |
| **LFR 2024** : **aucune** dans le corpus. Lois 2024 relevées : 2024-02 à 2024-11 (OFNAC, patrimoine, amnistie 2024-09, action de l'État en mer, pension des députés…), aucune fiscale | sommaires JO 7701, 7705, 7709, 7712, 7716, 7728 |
| **LF 2025** : loi n° 2025-02 du 06-01-2025 — art. 29-30 (art. 212 ter, p. 36), retenue libératoire de **10 %** (p. 37) — confirmé ; ni art. 173-174 ni art. 369 | JO 7800 du 13-01-2025 |
| **LFR 2025** : loi n° 2025-10 du 08-07-2025, sans disposition fiscale — confirmé | JO 7835, p. 791-796 |
| Loi n° 2025-17 (CGI : jeux, transferts, alcools, tabacs, timbre) et 2025-18 (téléphones/TVA) — confirmé | JO 7853 du 02-10-2025, p. 1272-1274 |
| **Nouveau** : arrêté n° 034269 du 08-11-2023 (application de l'art. 355 bis, TVA des services numériques des assujettis étrangers), art. 4 : « Le taux applicable au montant des prestations est de **18 %** » (vérifié à l'œil) | JO 7717 du 23-03-2024, p. 399-402 (taux p. 401, pdf 3) |
| Textes d'application latéraux (non repris dans les lignées) : arrêté n° 001013 du 15-01-2024 (prélèvement de conformité fiscale, art. 220 bis) ; arrêtés art. 31 ter (déclaration pays par pays, n° 0001697 du 22-01-2024) et 31 quater (n° 001320 du 21-01-2025) ; arrêté n° 036360 rendant exécutoire le rôle d'IR 2023 | JO 7696 p. 120, 7698 p. 145, 7733, 7807, 7703 |
| « Taux réduit » de TVA / TVA à 10 % : **aucune occurrence** 2020-2026 (corpus désormais entièrement cherchable) | FTS |

**TVA à 10 % (JO 6706, CGI 2012).** Art. 369, p. 1525 (pdf 82), vérifié à l'œil : « Le taux de
la TVA est fixé à 18 %. Ce taux est réduit à 10 % pour les prestations d'hébergement et de
restauration fournies par les établissements d'hébergement touristique agréés. » **Date d'effet** :
le CGI n'en fixe pas pour la TVA — l'art. 718 (p. 1602) vise le titre Ier du livre I (impôts sur le
revenu), l'art. 719 (p. 1603) les art. 529-530 (1er juillet 2013), l'art. 720 abroge la loi 92-40 ;
le 1er janvier 2013 est donc une convention (code promulgué et publié le 31-12-2012).

**IR 2013 (JO 6706).** Art. 173 p. 1485 (pdf 41) vérifié à l'œil : 0 % jusqu'à 630 000, 20 %,
30 %, 35 %, 37 %, 40 % au-delà de 13 500 001 ; art. 174 : réduction par parts (1 à 5 parts, 0 % à
45 %, minimum 100 000 à 800 000, maximum 300 000 à 3 180 000) et plafond de **40 %** du revenu
imposable. **Point à trancher** : l'art. 718 rend le titre Ier du livre I applicable « aux revenus
acquis, perçus ou réalisés au 31 décembre 2012 » et la retenue sur salaires aux salaires versés à
compter du 1er janvier 2013 ; le nouveau barème pourrait donc valoir dès les **revenus 2012**
(impôt de 2013), alors que le repère retient « revenus 2013 ». Non modifié, signalé dans
`impot-revenu.yml`.

**Corrections apportées.**
- `sources/citations-jo.yml` : n° 6706 passé de `scan_sans_texte` à `verifie` (p. 1485 et 1525) ;
  n° 7305 : page erronée (pdf 3 / p. 601) corrigée en pdf 19 / **p. 891-892** ; 7800, 7835, 7853
  `statut_corpus` → `verifie` ; entrées du bas : pages pdf/JO distinguées (6706 : pdf 82 = p. 1525 ;
  7800 : pdf 7 = p. 37) ; ajout du n° 7717. (`ppg-corpus verify` **non lancé** sur ce fichier.)
- `dispositifs/tva.yml` : étape 2013 (champ exact du taux réduit, date d'effet conventionnelle,
  antériorité non vérifiée) ; étape « depuis 2023 » + arrêté 034269 (18 %) ; étape 2020-2026
  (absence du 10 % après OCR complet).
- `dispositifs/impot-revenu.yml` : étape 2013 détaillée (barème, plafond 40 %, art. 718, p. 1485
  et 1602) ; étape 2023-2026 : aucune LFR 2024.
- `site/fr/fiscalite/_impot_revenu.qmd` : la tranche à 43 % était dite « propre aux revenus 2022 » ;
  elle s'applique **à compter** des revenus 2022 (inchangée jusqu'aux revenus 2026).
- Rendu : cache `_freeze` de `_impots_indirects` purgé (la chronologie lit `tva.yml`, que le gel
  ne suit pas), `ppg-assemble` avec le modèle (`--with-editable ../../openfisca-senegal`), golden
  recapturé (2 empreintes changées : `_impot_revenu`, `_impots_indirects`), `ppg-acceptance` OK,
  `pytest` 4/4, `ppg-deploy verify --render` OK.

**Reports et lacunes (suite).**
- **Revenus 2012 ou 2013** pour l'entrée en vigueur du barème CGI 2012 (art. 718) : à trancher
  (juriste / circulaire DGID), avec effet possible sur la frise du taux marginal supérieur.
- **Antériorité du taux réduit de 10 %** (avant le CGI 2012 : modification de la loi 92-40 ?) et
  **loi de 2001** (taux unique 18 %) : non vérifiées ; corpus 2001-2011 : seules 2005 et 2010 sont
  inventoriées (un fascicule téléchargé chacune).
- **Fascicules absents de la source** : 2024 (7692, 7699, 7702, 7720, 7734, 7735, 7759, 7769),
  2025 (7817, 7857-7871), 2026 (7874, 7899, 7922-7938) — une LFR 2024 ou une loi fiscale de fin 2025
  pourrait s'y trouver ; recherche hors vie-publique.sn (DGID, Assemblée nationale) à faire.
- **Couche texte native de 2026** (41 fascicules) de mauvaise qualité : non réocérisée (le socle
  n'océrise que `scan_sans_texte`/`indexe_sommaire`) ; une recherche FTS 2026 peut manquer des textes.
- **Améliorations socle souhaitables** (non faites, socle non modifié) : (1) `ppg-corpus ocr`
  séquentiel et sans `flush` des impressions — une option `--jobs N` (tesseract avec
  `OMP_THREAD_LIMIT=1`) diviserait le temps par ~6 ; (2) option pour réocériser des fascicules
  `indexe` à couche texte médiocre ; (3) `ppg-corpus verify` qui préserve les commentaires et
  les champs manuels de `citations-jo.yml` ; (4) le gel Quarto (`freeze: auto`) ne suit pas les YAML
  de `dispositifs/` lus par les chapitres : changer un dispositif sans toucher au qmd laisse le site
  périmé — prévoir une invalidation (empreinte des YAML lus) dans `ppg-assemble`.
