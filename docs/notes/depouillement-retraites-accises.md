# Dépouillement : retraites (IPRES, FNR) et droits d'accises

Travail du 2026-12-03, selon `socle-socio-fiscal/docs/conventions/du-corpus-au-repere.md` et
`sources-citations-datation.md`. Ordre suivi : corpus local d'abord (FTS
`${POLICY_GUIDES_SOURCES}/senegal/corpus/official-gazettes/corpus_cache.db`, OCR `${POLICY_GUIDES_SOURCES}/senegal/corpus/official-gazettes/ocr/`, copies déjà présentes dans
`corpus/national-sources/textes/`), puis web national seulement. Livrables : `dispositifs/retraites.yml`,
`dispositifs/droits-accises.yml` (validés par `socle.dispositif.charger`), 20 entrées ajoutées à
`sources/citations-jo.yml` (YAML relu ; `ppg-corpus verify` non lancé). Aucun PDF du corpus
n'a été modifié.

## A. Retraites

### Requêtes FTS (corpus local)
`IPRES`, `"Institution de prévoyance retraite"`, `"Fonds national de retraite"`,
`"pensions civiles et militaires"`, `"81-52"`, `"valeur du point"`, `"point de retraite"`,
`"pension minimale"`, `"admission à la retraite"`, `"âge de la retraite"`, `"régime complémentaire
de pension"`, `"2018-12"`, `retraite AND "60 ans"`, `"retenue(s) pour pension"`, `revalorisation AND
pensions`. Le corpus couvre 2020-2026 en entier, une sonde par lustre avant (aucun texte de
retraite avant 2020, hors CGI 2012).

### Fascicules lus et résultats

| Fascicule | Page(s) | Contenu | Statut |
|---|---|---|---|
| JO 7932 (18-09-2026), loi 2026-19 Code de la sécurité sociale | 1677, 1705-1710, 1719 | régimes IPRES par points, en répartition ; âge, coefficient d'anticipation, pension minimale et valeur du point **renvoyés au décret** ; stage 120 mois/1 000 points (60/500 employés de maison) ; veuve 50 ans (45 avec -5 %/an) ; 60/40 | verifie |
| JO 7931 (17-09-2026), loi 2026-18 Code du travail | 1625 | art. 134 : âge de la retraite par décret ; ±5 ans | verifie |
| JO 7328 (10-06-2020), loi 2020-15 | 1219-1220 | exposé : âge relevé **de 55 à 60 ans « en 2015 »** ; L.69 : poursuite jusqu'à 65 ans | verifie |
| JO 7333 (27-06-2020), loi 2020-22 | 1348 | limite d'âge 65 ans médecins, pharmaciens, dentistes, vétérinaires fonctionnaires | verifie |
| JO 7372 (07-11-2020), arrêtés 024334 et 024335 | 1949-1950 | régime complémentaire FNR au 1-7-2018 : point 162,16 F/an, coût 16 750 F, 130 points gratuits/an ; transfert IPRES -> FNR des fonctionnaires locaux | verifie |
| JO 7438 (10-07-2021), loi 2021-27 | 932 | art. 48 de la loi 81-52 (pension mixte des militaires) | verifie |
| JO 7687 (26-12-2023), LF 2024 | 1510-1511 | art. 47-50 : émoluments de base, réversion, prescriptions (loi 81-52) | verifie |
| JO 7383 (24-12-2020), LF 2021 | 2167 | art. 84 de la loi 81-52 cité (policiers radiés en 1987) ; non repris | — |
| JO 7501 (19-02-2022) | 151 | convention Sénégal-Espagne (calcul points × valeur du point) ; non repris | — |

### Web national
- **vie-publique.sn**, loi n° 2018-12 (doc. 6377, 4 p. scannées) : téléchargée dans
  `corpus/national-sources/textes/vp-loi-2018-12-6377.pdf` (sha256 37640093…1b77c1), OCR tesseract 200 dpi,
  **chiffres vérifiés à l'œil** (37 annuités 6 mois, 60 ans, 50 %, 10 %, 6 % = 2,4 + 3,6, entrée
  en vigueur 1er juillet 2018). Le résumé HTML de la page (généré) n'a pas été utilisé.
- **Portail CSS-IPRES « Ndamli »** (copie locale du 2026-12-03, déjà au dépôt) : chronologie
  (IPRAO 1958, cadres 1973, loi 75-50 et décret 75-455 de 1975, âge 60 ans en février 2015, stage
  120 mois/1 000 points en janvier 2017), conditions (60 ans, anticipation dès 55 ans avec 5 %
  d'abattement), formule points × valeur mensuelle du point. **Aucune valeur du point.** -> annonce.
- **ipres.sn, www.ipres.sn, fnr.sn, secusociale.sn** : DNS en échec -> `bloque`.
- **drh.finances.gouv.sn** (loi 2002-08 : 12 % agent / 23 % employeur selon l'extrait du moteur) :
  HTTP 503 -> non ouvert, annonce. **sentresor.org** (décret 2022-1313 revalorisant les pensions
  FNR) : page de maintenance -> non ouvert. **budget.sec.gouv.sn**, **jo.gouv.sn**, **dri.gouv.sn**
  (dossier de la loi 81-52) : injoignables ou 404.
- **CLEISS** (non national, dernier recours, statut annonce) : valeur mensuelle du point 2025 =
  24,75 F (régime général), 16,5 F (cadres) ; anticipation -1 % par trimestre ; majoration 5 % par
  enfant (3 au plus). Non vérifiable sur source nationale.

### Impasses retraites
- Aucune **valeur du point IPRES** (ni historique), aucune **pension minimale** chiffrée (presse :
  35 000 F, non retenu), aucun **décret d'âge** (55 -> 60 ans, 2015) dans le corpus.
- **Loi 81-52** (âge de droit commun des fonctionnaires, taux d'annuité, retenue 12 %, part
  employeur 23 %) : texte absent du corpus et des sites nationaux joignables.

## B. Droits d'accises

### Requêtes
FTS : `accises`, `"taxe(s) spécifique(s)"`, `"article 4xx"` pour 408-444, `tabacs AND taux`,
`"produits pétroliers" AND hectolitre`, `sachets`, `bouillons`. Balayage regex des articles 408-449
dans 12 lois de finances 2020-2026 (texte natif ou OCR).

### Fascicules et textes lus

| Source | Page(s) | Apport | Statut |
|---|---|---|---|
| JO 6706, CGI 2012 (OCR) | 1448 ; 1535-1539 | état de 2013 : tous taux et tarifs **vérifiés à l'œil** (l'OCR lisait « 1652 » pour 10 % à l'art. 442) | verifie |
| JO 7082, loi 2018-10 (copie vie-publique, texte natif) | 341-343, 347, 353 | tabac 50 % (exposé : « de 45 % à 50 % »), boissons 5 %, jus, corps gras 15/10, véhicules tous CV, sachets 3 F/g | verifie |
| `vp-loi-2015-06.pdf` (OCR antérieur, /tmp/l2015) | — | ne touche que les art. 412, 424, 430 : pas de taux | contrôle |
| JO 7337, ordonnance 07-2020 | 1410 | cosmétiques 10 % (15 % dépigmentants supprimé) | verifie |
| JO 7383, LF 2021 | 2174-2175 | charcuteries, emballages plastiques, textiles 5 % | verifie |
| JO 7437, LFR 2021 | 855-856 | bouillons 15 %, renumérotation des chapitres | verifie |
| JO 7484, LF 2022 | 2029 | exonérations (tissus, corps gras) | verifie |
| JO 7533, LFR 2022 | 601, 603-604 | alcools 50 % + 2 000/6 000 F ; emballages ad valorem | verifie |
| JO 7687, LF 2024 | 1507-1509 | alcools 50 %/25 % local, 800/3 000 F ; e-cigarettes | verifie |
| JO 7800, LF 2025 (OCR) | 37 | tabac **70 %** vérifié à l'œil | verifie |
| JO 7853, loi 2025-17 (OCR) | 1272-1274 | alcools **65 %/40 %**, tabac **100 %**, véhicules importés ; vérifiés à l'œil | verifie |
| JO 7873, LF 2026 | 15-20 | couche texte illisible ; OCR ad hoc p. 1-20 : aucune taxe spécifique modifiée | contrôle négatif |
| JO 7319 (2020) et 7883 (2026), structures des prix des hydrocarbures | 1060-1063 ; 255 | taxe spécifique 216 650 / 198 470 / 38 560 / 103 950 F/m3 = tarifs 2012 ; 7883 vérifié à l'œil | verifie |
| `dgid-CGI-2025.pdf` (DGID, CGI annoté janvier 2025, déjà au dépôt) | 201-211 | recoupement de toute la chaîne ; arrêté 019479/2018 (base minimale 280 F par paquet) | annonce (arrêté seul) |

### Constats notables
- **Taxe additionnelle sur les alcools** : 800/3 000 F par litre (2012), 2 000/6 000 F par litre
  d'alcool (LFR 2022), de nouveau 800/3 000 F par litre d'alcool (LF 2024) ; la LF 2025 la fait
  liquider sur la quantité de liquide alcoolisé. Retour à 800/3 000 F confirmé par le CGI annoté.
- **Produits pétroliers** : tarif nominal inchangé de 2013 à fin 2025.
- Coquilles du JO relevées : LFR 2022 art. 68 (« b) 50 % » pour le a) ; loi 2020-22 (alinéa 6 /
  alinéa 2) ; JO 7438 « Loi n° 20021-27 ».

## Reports (à verser au backlog)
1. Tabacs 2013-2017 : texte supprimant le taux de 40 % (passage à 45 % unique) — LF 2013-2017 non
   dépouillées (JO hors corpus).
2. LF 2019 (loi 2018-29) et LF 2020 (loi 2019-17) : non contrôlées pour les art. 408-444
   (présomption de 50 % pour le tabac de 2018 à 2024).
3. Cosmétiques 2013-2019 : passage éventuel au-dessus de 10 % avant l'ordonnance 07-2020 ; extension
   au chapitre 34 du tarif (art. 441) non datée.
4. IPRES : valeurs du point (RG, cadres) et pension minimale — délibérations du CA et décrets ;
   décret du relèvement à 60 ans (2015) ; décrets d'application du Code de 2026.
5. FNR : texte de la loi 81-52 et de la loi 2002-08 (12 %/23 %, annuités, limite d'âge) ; décret
   2022-1313 (revalorisation) ; numéro du JO de la loi 2018-12.
6. Taxes de 1992-2012 (CGI 1992) : à reconstituer si le JO 5476 réapparaît.
7. Recontrôle web quand ipres.sn, drh.finances.gouv.sn, sentresor.org, jo.gouv.sn répondront.
