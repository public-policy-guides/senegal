# Dépouillement : prestations familiales, droits d'enregistrement, contributions foncières

Travail du 2026-12-03, selon `socle-socio-fiscal/docs/conventions/du-corpus-au-repere.md` (corpus
local d'abord, OCR vérifié visuellement) et `sources-citations-datation.md` (sources nationales).
Livrables : `dispositifs/prestations-familiales.yml`, `dispositifs/droits-enregistrement.yml`,
`dispositifs/taxe-fonciere.yml` (validés par `socle.dispositif.charger`), entrées ajoutées en fin
de `sources/citations-jo.yml` (YAML valide ; `ppg-corpus verify` non lancé). Aucun PDF
modifié ; pas de qmd.

## 1. Hors ligne (corpus local)

Requêtes FTS (`${POLICY_GUIDES_SOURCES}/senegal/corpus/official-gazettes/corpus_cache.db`, 645 fascicules) : « allocations
familiales », « prestations familiales », « contribution foncière » / « propriétés bâties »,
« article 464 / 468 / 471 / 472 », « article 293-304 » croisé avec foncière/locative/vénale,
« loi de finances » ∧ CGI ∧ enregistrement. Fascicules et fichiers lus :

| Source | Pages | Apport |
|---|---|---|
| JO 6706 (CGI 2012), OCR `ocr/senegal-2012-6706.txt` | 1448, 1507-1509, 1512, 1550-1552, 1562-1563, 1603 | enregistrement art. 468, 471, 472 ; publicité foncière art. 537 ; foncier art. 283-291, 305-307 ; abrogation du CGI 1992 (art. 720) |
| JO 7932 (Code de la sécurité sociale 2026), natif | 1703-1705, 1719 | PF art. 193-206 |
| Loi 73-37, dossier vie-publique (copie locale `corpus/national-sources/textes/`), OCR 200 dpi | JO 4308 p. 1566-1567 ; rapport pdf 4 | PF 1973 ; état antérieur (5,2 %, 45 000 F, allocation de 7 800 F) |
| JO 7279 (convention enseignement privé), natif | 473-474 | limite de six enfants, âges |
| Portail Ndamli (copie locale du bundle JS, sha256 b0045a36…) | — | montants : AF 2 600 F/enfant/mois (6 enfants) ; mensualité prénatale et maternité 2 250 F ; IJ = salaire |
| JO 7280 (décret 2020-765), natif | 495-496 | valeur locative, méthode cadastrale simplifiée |
| JO 7533 (LFR 2022), natif | 596, 599-603 | art. 511 ; art. 284-287, 298, 303, 306, 314, 316 |
| JO 7687 (LF 2024), natif | 1507, 1509-1510 | art. 464, 471-II-3°, 472-V-9° |
| JO 7800 (LF 2025), OCR | 37-38 | art. 464 (délai 30 jours) |
| JO 7835, 7853, 7873 (LFR 2025, loi 2025-17, LF 2026) | — | aucune modification des articles étudiés (constat des citations existantes et grep OCR) |

Vérifications visuelles (pdftoppm 150 dpi) : art. 471-472 et 537 (JO 6706 pdf 107-109, 120),
abattements art. 468, exonérations art. 285 (1 500 000 / 1 800 000 F), barème de surtaxe art. 307
(pdf 68 : **l'OCR lisait 1 600 000 au lieu de 1 000 000** pour Diourbel…Ziguinchor), art. 21 de
la loi 73-37 et chiffres du rapport de 1973.

### Impasses hors ligne

- **JO 6706 incomplet** : la copie vie-publique.sn saute de la p. 1509 à la p. 1512 (en-têtes
  vérifiés sur l'image). Les p. 1510-1511 portent les art. 292-305, dont les **taux** de la CFPB
  (art. 294) et de la CFPNB (art. 302). Autre saut probable p. 1571 → 1574 (en-têtes OCR).
- **Coquille au JO 4308** : l'art. 21 imprimé dit « âgé de plus de **douze** ans et de moins de
  quinze ans » (vérifié sur l'image) ; l'art. 23, la version consolidée (loi 97-05) et le JO 7279
  lisent « deux ans ».
- Aucun décret fixant le « taux de base » des prestations familiales (2 600 F, 2 250 F) ni le
  régime des fonctionnaires dans le corpus (2020-2026 surtout, sondes avant 2020).
- JO 2013-2019 non moissonnés : lois n° 2015-06, 2018-10, 2019-13, 2019-17 absentes du corpus.

## 2. Web national (requêtes espacées d'au moins 3 s), le 2026-12-03

Copies téléchargées dans `corpus/national-sources/textes/` (hors Git) :

| Source | Fichier, sha256 | Usage | Statut retenu |
|---|---|---|---|
| vie-publique.sn, JO n° 7082 du 30-03-2018 (loi 2018-10), doc. 11018, 21 p. natives | `vp-loi-2018-10-11018.pdf`, 31f3aaa4…2e2e0 | CFPB uniformisée à 5 % (art. 294), effet 1er janvier 2018 (art. 61) | verifie |
| vie-publique.sn, dossier loi 2015-06, doc. 7024, 42 p. scannées (OCR 200 dpi) | `vp-loi-2015-06.pdf`, 7eda721a…ba2b6 | nouvel art. 472 (immobilier 10 → 5 %) ; rapport : « passés de 15 % à 10 % » | verifie (texte adopté ; JO non identifié) |
| vie-publique.sn, Code de la sécurité sociale consolidé (loi 73-37 modifiée par 97-05) | `vp-code-securite-sociale-consolide.pdf`, adba88db…58b9 | art. 21 « plus de deux ans » | recoupement |
| dgid.sn, CGI mis à jour janvier 2025 (340 p.) | `dgid-CGI-2025.pdf`, dd900a24…64dd | état consolidé art. 283-307, 471-472, 537 ; annotations des lois modificatives | annonce pour les modifications connues seulement par lui |
| itie.sn (comité national ITIE), CGI 2012 (PDF du 9 janvier 2013) — certificat TLS invalide, téléchargé avec `-k` | `itie-cgi2013.pdf`, 28779a68…be1e | art. 294 (5 % / 7,5 % usines), 302 (5 %), 303 (chefs-lieux de régions) | annonce (copie non officielle, faute des p. 1510-1511 du JO) |
| budget.sec.gouv.sn (Direction générale du Budget), fiche « Demander la prise en compte d'un enfant » | page HTML | fonctionnaires : AF payées par la Solde « à partir du second enfant » | annonce |

Non lu : vie-publique.sn doc. 6142 (dossier parlementaire scanné de la loi 2018-10, 114 p.,
sha256 b1d3483a…46df). Aucune source non nationale utilisée.

## 3. Résultats (résumé)

- **Prestations familiales** : lignée 1973 → 2026 vérifiée sur le texte des deux Codes (conditions,
  types, échéancier des mensualités, âges 2-15/18/21 puis 2-18/21/25) ; montants (2 600 F, six
  enfants, 2 250 F) connus par le portail national et le JO 7279, sans le décret ni sa date.
- **Droits d'enregistrement** : 15 % (CGI 1992, annoncé) → 10 % (CGI 2012, vérifié) → 5 % (loi
  2015-06, vérifiée sur le texte adopté) pour les mutations immobilières à titre onéreux ; baux 2 % ;
  actes de sociétés : droit fixe (25 000 F puis 10 000 F, ce dernier annoncé) jusqu'à 100 millions,
  1 % au-delà ; apports immobiliers 3 % puis 2 % ; publicité foncière 1 % / 0,80 %.
- **Contributions foncières** : CFPB sur la valeur locative, 5 % (7,5 % pour les usines jusqu'en
  2017, annoncé ; uniformisé à 5 % au 1er janvier 2018, vérifié) ; CFPNB 5 % de la valeur vénale
  (annoncé) ; surtaxe progressive 1/2/3 % (vérifiée) ; exonération de l'habitation principale
  jusqu'à 1,5 million de valeur locative.

## 4. Backlog (reports à traiter)

1. Retrouver un exemplaire complet du **JO n° 6706** (p. 1510-1511, et contrôler 1572-1573) pour
   faire passer les taux 2013-2017 de la CFPB et de la CFPNB de `annonce` à `verifie`.
2. Moissonner les JO de **2015** (loi 2015-06 : numéro et date d'effet), **2019** (lois 2019-13 et
   2019-17 : droit fixe 25 000 → 10 000 F) ; vérifier les lois de finances 2013-2019 (dont LFR
   2014, 2015-20, 2018-24) pour d'éventuelles retouches des art. 294, 302, 471-472.
3. **Décrets fixant le taux de base des prestations familiales** (2 600 F par enfant, 2 250 F la
   mensualité prénatale/maternité) et la limite de six enfants (base légale non trouvée : ni dans
   la loi 73-37 ni dans le Code 2026) ; décrets d'application du Code 2026 (art. 198, 204).
4. **Fonctionnaires** : décret sur les allocations familiales des agents de l'État (art. 97 de la
   loi 61-33), montant et rang des enfants (« à partir du second enfant », DGB).
5. CGI de 1992 (JO n° 5476 introuvable) : droits d'enregistrement (15 % annoncé) et contributions
   foncières avant 2013.
6. Date d'entrée en vigueur du Code de la sécurité sociale 2026 (non précisée dans la loi) et de
   la loi 73-37.
7. Hors champ mais repéré : taxe de plus-value immobilière (art. 556 : 15 % / 10 % / 5 %, LF 2021
   et LFR 2022), contribution globale foncière (2013, relevée en 2018), CEL (2018).
