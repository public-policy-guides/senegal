# Backlog — cotisations sociales & quotient familial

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
