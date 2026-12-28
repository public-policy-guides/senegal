# Sources nationales des taux de cotisations sociales (IPRES, CSS)

Travail du 2026-12-03. Règle : sources nationales uniquement (JO, codes, sites officiels
sénégalais) ; le CLEISS n'est admis qu'en dernier recours, avec statut `annonce`. Résultat : **plus
aucun chiffre du volume « cotisations sociales » ne repose sur le CLEISS** ; la référence CLEISS a
été retirée de `site/fr/cotisations-sociales/references.json`.

## Fait majeur : nouveau Code de la sécurité sociale (2026)

**Loi n° 2026-19 du 3 septembre 2026 portant Code de la sécurité sociale**, JO n° 7932 (numéro
spécial) du 18 septembre 2026, p. 1675-1719 (texte natif, `${POLICY_GUIDES_SOURCES}/senegal/corpus/official-gazettes/2026/`). Elle
**abroge et remplace la loi n° 73-37 et la loi n° 75-50** (art. 326, p. 1719). Les pages du volume
présentaient encore la loi 73-37 comme base en vigueur : corrigé (`index.qmd`, `_ipres.qmd`,
`_css.qmd`, résumé de `structure-fr.yml`). Le Code **ne chiffre aucun taux** :

| Article | Page JO | Contenu |
|---|---|---|
| 73 | 1688 | assiette « dans la limite des plafonds réglementaires » ; SMIG pour les non-rémunérés |
| 74 | 1688 | maxima (et minima) par arrêté du ministre ; taux fixés par le conseil d'administration ; taux AT/MP fixé par le ministre selon le risque du secteur |
| 75 | 1688 | PF et AT/MP à la charge exclusive de l'employeur |
| 91 | 1691 | plafonds fixés par arrêté du ministre (pluri-employeurs) |
| 198 | 1704 | taux de base des prestations familiales fixé par décret |
| 212 / 245 | 1706 / 1710 | régime général / complémentaire : taux d'appel fixé chaque année par le CA ; répartition 60 % employeur, 40 % assuré |

## Tableau taux → source nationale

| Paramètre | Valeur | Source nationale | Statut |
|---|---|---|---|
| IPRES régime général | 14 % = 8,4 + 5,6 | portail Ndamli ; JO 7279 p. 473 ; 60/40 : loi 2026-19 art. 212 | verifie |
| IPRES cadres | 6 % = 3,6 + 2,4 | portail Ndamli ; JO 7279 p. 473 ; 60/40 : art. 245 | verifie |
| Plafond régime général | 432 000 FCFA/mois | portail Ndamli (JO 7279 : 300 000 depuis 2016) | verifie (valeur) ; décision CA 25/02/2022 : annonce |
| Plafond cadres | 1 296 000 FCFA/mois | portail Ndamli (JO 7279 : 900 000 depuis 2016) | verifie (valeur) |
| CSS prestations familiales | 7 % | portail Ndamli ; JO 7279 p. 474 (1973 : 6 %, art. 142) | verifie |
| Plafond CSS (PF et AT/MP) | 63 000 FCFA/mois | portail Ndamli ; JO 7279 p. 474 (1973 : 60 000, art. 137) | verifie |
| AT/MP | 1, 3, 5 % | loi 73-37 art. 143 (JO 4308 p. 1576) ; portail Ndamli ; JO 7279 (1 % enseignement) | verifie |
| Assiette ≥ SMIG | — | loi 73-37 art. 137 (p. 1575) ; loi 2026-19 art. 73 ; JO 7279 p. 474 ; plancher 57 860 (Ndamli) | verifie |
| Allocation familiale | 2 600 FCFA/mois/enfant, 6 enfants | portail Ndamli ; limite de 6 : JO 7279 p. 474 | verifie |

## Sources consultées

1. **Corpus local, hors ligne** (FTS `${POLICY_GUIDES_SOURCES}/senegal/corpus/official-gazettes/corpus_cache.db`, 645 fascicules
   indexés ; balayage regex de 432 000, 1 296 000, 63 000, 8,4 %, 5,6 %, « taux de cotisation »,
   « prestations familiales », « accidents du travail », 73-37, « régime complémentaire », 2 600) :
   - **JO n° 7932** (18-09-2026) : Code 2026 ci-dessus. Texte natif.
   - **JO n° 7279** (07-03-2020), p. 473-474 : Convention collective nationale de l'enseignement
     privé du 4 janvier 2018, notes sous art. 32-33. Texte **conventionnel** qui rappelle les taux
     « actuellement » en vigueur : preuve nationale publiée au JO, mais pas l'acte qui les fixe.
     Texte natif.
   - **JO n° 7665** (07-10-2023), p. 1185 : arrêté interministériel n° 24319 du 6 juillet 2023,
     revalorisation de 10 % des rentes AT/MP (hors taux de cotisation, non cité).
   - Aucun décret, arrêté ou délibération fixant les taux ou plafonds actuels dans le corpus (qui
     couvre surtout 2020-2026 ; une seule sonde par lustre avant 2020).
2. **Web national** (requêtes espacées d'au moins 3 s) :
   - **vie-publique.sn**, dossier de la loi 73-37 (un seul PDF de 5,6 Mo, 25 p. : exposé des motifs,
     rapport de l'intercommission, puis **JO n° 4308 numéro spécial du 4 août 1973**, p. 1565-1578).
     Copie locale non versionnée : `corpus/national-sources/textes/loi-73-37-du-31-juillet-1973-code-securite-sociale.pdf`
     (sha256 491501ba…25b5145c). OCR bruité : n° du JO, art. 137, 142, 143 **vérifiés à l'œil sur
     l'image** (150 dpi).
   - **online.secusociale.sn** (portail « Ndamli » commun CSS-IPRES) : application monopage ; le
     contenu est dans `main.c3a539d9523fb075.js` (sha256 b0045a36…ad4c1, copie dans
     `corpus/national-sources/textes/`). Rubriques « Le plafond de cotisations », « Le taux de
     cotisations », « Les allocations familiales ». Une **coquille** dans l'un des deux blocs :
     « 5,4 % » pour la part salariale du régime général (5,6 % dans l'autre bloc et dans l'exemple
     chiffré 360 000 × 5,6 % = 20 160) ; 5,6 % retenu, recoupé par le JO 7279.
   - **ipres.sn** et **secusociale.ipres.sn** : **ne résolvent pas** (DNS) le 2026-12-03 → `bloque`.
     Les extraits de moteur de recherche (14 %, 8,4/5,6, 6 %) n'ont pas été ouverts : non utilisés.

## Ce qui reste à reconstituer

- **Délibérations du conseil d'administration de l'IPRES** fixant les taux d'appel et les plafonds
  (dont le relèvement à 432 000 / 1 296 000 FCFA, date annoncée 25/02/2022, effet 1er juin 2022 —
  date non vérifiée, aucun texte national ouvert).
- **Arrêté ministériel** des maxima/minima de taux (art. 74 du Code 2026), probablement à venir.
- **Décret(s)** portant la cotisation PF de 6 % à 7 %, le plafond CSS de 60 000 à 63 000 FCFA, et
  fixant l'allocation familiale à 2 600 FCFA ; **barème AT/MP** annexé à la loi 73-37 (classement
  des activités par taux) et son successeur sous le Code 2026.
- Piste : l'arrêté d'extension de la convention de l'enseignement privé et d'autres conventions
  collectives publiées au JO (motif « Notes ») peuvent dater les états intermédiaires des plafonds.

## Outillage : avertissement

`ppg-corpus verify --citations sources/citations-jo.yml` **réécrit tout le fichier** : perte des
commentaires, `page_constatee` ramenée à 1 pour des citations vérifiées à la main, n° 6706 passé à
tort de `scan_sans_texte` à `verifie`. Lancé une fois par erreur, le fichier a été **restauré** depuis
`HEAD` puis complété à la main. À signaler au socle (le vérificateur ne devrait pas écraser des
statuts posés à la main ni des pages constatées plus précises).
