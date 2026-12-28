# Dépouillement SMIG/SMAG et impôt sur les sociétés (2026-12-03)

Méthode : `socle-socio-fiscal/docs/conventions/du-corpus-au-repere.md`. Livrables :
`dispositifs/smig.yml`, `data/smig.csv`, `dispositifs/impot-societes.yml`, nouvelles entrées en fin de
`sources/citations-jo.yml` (statuts posés à la main ; `ppg-corpus verify` non lancé).

## A. SMIG / SMAG

| Date d'effet | SMIG (F/h, 40 h) | SMIG mensuel (×173,33, calculé) | SMAG (F/h) | Texte | JO, page | Statut |
|---|---|---|---|---|---|---|
| 1996-01-01 | 209,10 | 36 243 | 182,95 | Décret n° 96-154 du 19-02-1996, art. 1er, 2 et 6 (abroge le décret n° 89-850 du 29-07-1989) | 5676 du 24-02-1996, p. 99-100 | verifie (23/12/2026, PDF vie-publique.sn lu par OCR ; montants en lettres et en chiffres concordants) |
| 2018-01-01 | — | — | 213,392 | Décret n° 2019-103, art. 2 | 7183, p. 966 | verifie |
| 2018-06-01 | 302,890 | 52 500 | — | Décret n° 2019-103, art. 1er | 7183, p. 966 | verifie |
| 2019-01-01 | 317,313 | 55 000 | — | idem | idem | verifie |
| 2019-12-01 | 333,808 | 57 859 | — | idem | idem | verifie |
| 2023-07-01 | 370,526 | 64 223 | 236,865 | Décret n° 2023-1710 du 07-08-2023 | 7653, p. 1026-1027 | verifie |

- Le mensuel n'est pas fixé par les décrets : il est calculé à 173,33 h (40 h × 52 / 12). Les
  arrondis ronds (52 500, 55 000) et l'arrêté n° 012677 de 2025 (domestiques 1re catégorie :
  64 223 F, JO 7827 p. 646, vérifié à l'œil) confirment ce coefficient.
- Discordance interne au décret 2019-103 : SMAG « à compter du 1er janvier 2018 » (art. 2) mais
  effet du décret au 1er juin 2018 (art. 6). Reproduite telle quelle.
- Arrêtés n° 012677/012678 du 25-04-2025 (JO 7827, scan) : minima catégoriels domestiques et
  agricoles ; ne touchent pas SMIG/SMAG. Curiosité : le barème agricole « 2009 » de la 1re
  catégorie (44 386 F pour 208 h) = SMAG 2018 × 208.
- Base légale : Code du travail 1997 (loi 97-17, art. L. 109, visé) ; Code du travail 2026 (loi
  2026-18, art. 54 et 195, JO 7931 p. 1612 et 1633).

Requêtes : FTS `"salaire minimum" OR SMIG OR SMAG OR "salaires minima"` (10 fascicules, dont
7827 via son OCR de sommaire) ; lecture de 7653, 7931, 7932, 7300, 7276, 7414 (mentions sans
montant hors 7653). Le décret 2019-103 n'était pas dans le corpus (2019 non moissonné) : **une
recherche web** sur vie-publique.sn l'a localisé au JO 7183 du 01-06-2019, téléchargé (un PDF)
dans `corpus/national-sources/textes/` (non versionné).

## B. Impôt sur les sociétés

| Exercices | Taux IS | IMF | Source | Statut |
|---|---|---|---|---|
| avant 2000 | 35 % | forfaitaire progressif | rapport États généraux, p. 48 | a_reconstituer |
| années 2000 - 2011 | 25 % | forfaitaire progressif | idem | annonce |
| clos au 31-12-2012 → | 30 % (art. 36) | 0,5 % du CA HT, min 500 000, max 5 000 000 (art. 40) | CGI 2012, JO 6706 p. 1446, 1461, 1602 | verifie |
| 2013-2019 | ? | ? | JO non moissonnés | a_reconstituer |
| 2021-2026 | 30 % inchangé | inchangé (IMF existant fin 2020) | LF 2021 à 2026, LFR 2022/2025, loi 2025-17 | verifie |

- **Date d'effet** : l'art. 718 du CGI 2012 applique le titre I du livre I (dont l'IS) aux
  « résultats des exercices clos » au 31 décembre 2012 — donc dès les résultats 2012, pas 2013.
  Le même article vise les « revenus acquis, perçus ou réalisés au 31 décembre 2012 » :
  **à confronter avec `impot-revenu.yml`**, qui date le barème du CGI 2012 des revenus 2013
  (seuls traitements et salaires sont visés au 1er janvier 2013).
- « Minimum fiscal » : dans le CGI, l'« impôt du minimum fiscal » (art. 270 s.) est un impôt
  personnel, distinct ; le plancher de l'IS est l'IMF.
- Régimes particuliers repérés (hors régime général) : dispense d'IS et d'IMF pour le tourisme
  et la presse (LF 2021, art. 24-27, 01-10-2020 au 31-12-2021) ; IS conventionnel de 3,5 % du CA
  (pont de Rosso, JO 7387 p. 2261) ; statut EFE (loi 95-34) prorogé au 31-12-2025 (LF 2025,
  art. 39, p. 39) ; Code des investissements 2025 (loi 2025-16, JO 7853, art. 36 « avantages
  fiscaux ») non dépouillé.
- OCR : `ppg-corpus ocr --list` lancé sur **2025 7853** (texte complet ajouté dans
  `senegal/corpus/official-gazettes/ocr/`) ; la loi 2025-17 (art. 1-9) ne touche pas l'IS.
- Chiffres OCR vérifiés à l'œil : JO 6706 pdf p. 2, 17, 157 ; JO 7800 pdf p. 9 ; JO 7827 pdf p. 2.

## Sources web nationales utilisées
- [JO n° 7183 du 01-06-2019 (vie-publique.sn)](https://www.vie-publique.sn/docs/83be1bcf-5a98-4ab9-ba06-d99a13de6b26/JO-7183-du-01-juin-2019.pdf) — téléchargé, lu.
- [Rapport des États généraux de l'industrie, du commerce et des PME-PMI (vie-publique.sn)](https://www.vie-publique.sn/docs/ec395649-c56a-4352-bc59-ae04e1834e2d/rapport-etats-generaux-de-l-industrie-du-commerce-et-des-pme-pmi-555.pdf) — lu dans /tmp, p. 48 ; source secondaire → `annonce`.

## Restes (backlog)
1. Décrets antérieurs au décret n° 96-154 (lu le 23/12/2026) : le décret n° 89-850 du 29-07-1989
   (cité en visa et abrogé par le 96-154) est la prochaine piste (JO de 1989).
2. IS avant 2013 : loi ayant abaissé l'IS de 35 % à 25 % (date et texte), barème de l'IMF
   forfaitaire progressif ; CGI 1992 (JO 5476 introuvable).
3. IS/IMF 2013-2019 : dépouiller les LF 2014-2020 et la loi n° 2015-06 (JO non moissonnés).
4. Art. 718 du CGI 2012 vs date « revenus 2013 » de `impot-revenu.yml` : à trancher.
5. Code des investissements 2025 (JO 7853) et régimes dérogatoires (EFE, zones économiques
   spéciales) : taux réduits d'IS non inventoriés.
6. SMAG mensuel : base horaire du régime agricole non établie (non calculé).
