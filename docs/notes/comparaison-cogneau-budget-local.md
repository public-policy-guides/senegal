# Budget local du Sénégal et agrégat AOF de Cogneau : comparaison (23/12/2026)

Objet : confronter notre série (comptes définitifs du budget local, `sn-colonial-budget-local-rubriques`) aux données
de Cogneau, Dupraz et Mesplé-Somps (JEH 2021, `cogneau2018` / openICPSR 133361, CC BY-SA 4.0), pour éclairer les
décisions D1-D3 et repérer des erreurs. Script : `scripts/colonial_cogneau_comparaison.py` → 
`data/controles/colonial-cogneau-comparaison.csv`. Tout chiffre de part ci-dessous est un **calcul** (nous).

## Ce que contiennent les données de Cogneau (inventaire des pièces reçues)

| Pièce | Contenu utile au Sénégal colonial |
|---|---|
| `FrEmpirePubFin.xlsx` (7/12) | AOF **consolidée** (budget général + budgets locaux, transferts internes annulés), tous les 3 ans 1910-1958 ; aucune ligne par colonie |
| `FrEmpireMiliSub.dta` (8/12, `~/relations-donnees/pieces-recues/2026-12-08-cogneau/`) | Empire entier, annuel 1833-1962 : dépenses militaires, subventions nettes, PIB, population. **Rien par colonie** |
| `FrEmpirePersonnel.xlsx` | effectifs publics par fonction, par région ; pas de recettes |
| Annexe des sources du WP 2021 (`cogneau-et-al-2021-annexe-sources.xlsx`) | Sénégal **à partir de 1960** seulement (ZF, FMI, ICTD) |
| Annexe de données du JEH (HAL hal-03105552, p. 9-13, 35-36, liste des sources) | définitions des catégories ; liste des comptes du Sénégal dépouillés |

Lu dans l'annexe (`verifie`, texte du PDF) :
- Sources du Sénégal : « Compte définitif… budget local du Sénégal **Pays de Protectorat** » 1905-1914, 1916-1936
  (BnF NUMP-3098, FOL-LK19-441) et « Compte définitif… budget local du Sénégal » 1873-1959 (dont **1955-1959**, à la
  BnF en imprimé : FOL-LK19-440/441) ; budgets primitifs 1905-1958. Budgets locaux relevés **tous les 3 ans** ;
  substitut d'année voisine pour le Sénégal seulement en 1958 (1959).
- Les deux comptes de 1913 (service local et pays de protectorat) entrent tous deux dans l'agrégat : la colonie y est
  la **somme** des deux budgets.
- Capitation : « also includes **cattle taxes** (… West and Equatorial Africa …) and labor tax redemptions ».
- Intermédiaires directs : impôts fonciers, **patentes** ; modernes directs : impôt sur le revenu ; modernes
  indirects : **impôts sur le chiffre d'affaires**.
- Droits d'enregistrement (« various registration fees ») : classés en **monopoles**, hors recettes fiscales.
- Recettes nettes consolidées : transferts entre budgets d'une même fédération annulés (donc les ristournes du budget
  général aux budgets locaux ne comptent qu'une fois).

## Résultat : part du budget local du Sénégal dans l'AOF (recouvrements, %, calcul)

| Exercice SN / année AOF | capitation (y c. bétail) | intermédiaires directs | modernes directs (IR) | modernes indirects (CA) |
|---|---|---|---|---|
| **1925 / 1925** (compte saisi le 23/12) | 19,1 | 56,9 | | 0 |
| **1926 / 1925** | 20,1 | **116,2** | | 0 |
| 1928 / 1928 (patentes seules, exercice propre) | | 51,7 | | 0 |
| 1931 / 1931 (patentes seules, exercice propre) | | 46,5 | | 0 |
| 1934 / 1934 (patentes seules, exercice propre) | | 13,1 | | 75,5 |
| 1937 / 1937 | 20,9 | 24,0 | 53,9 | 59,1 |
| 1949 / 1949 | 14,0 | 22,8 | 55,8 | 25,2 |
| 1952 / 1952 | 12,7 | 18,9 | 49,5 | 37,3 |
| 1954 / 1955 | 11,9 | 24,1 | 49,0 | 34,9 |

## Constats

1. **Aucune incohérence de niveau, sauf 1926** : partout ailleurs, le Sénégal pèse une part plausible et stable de
   l'AOF (capitation 12-21 % ; patentes environ 50 % jusqu'en 1931 ; IR environ 50 % ; CA 25-75 %). Le profil
   AOF des intermédiaires directs (22 MF en 1922, 71 en 1925, 127 en 1928, 79 en 1931, 33 en 1934) est celui de notre
   « patente + taxe additionnelle » : Cogneau classe la taxe additionnelle avec les patentes, puis le chiffre
   d'affaires de 1933 en moderne indirect (34 MF AOF en 1934, dont 25,7 MF pour le Sénégal). **Même convention que
   la nôtre** : rubrique distincte `patente_taxe_additionnelle` jusqu'en 1932, `chiffre_affaires` ensuite.
2. **1926 n'est pas un bon substitut de 1925** : la taxe additionnelle rapporte 78,4 MF en 1926 contre 37,5 MF en
   1925 (et 63,7 en 1927). Les montants sont exacts (contrôlés par la ventilation par circonscription), mais 1926 est
   l'année de la chute du franc, et la taxe est assise sur la valeur des marchandises. En parts, 1926 gonfle la
   patente (75 % des recettes fiscales). Or le compte de 1925 existe (`bpt6k5446449j`) et c'est l'année de
   Cogneau → **1925 saisi** (`senegal_budget_local_1925.csv`, chap. I-IV, VI, VIII, IX ; 1 059 contrôles exacts, une
   exception : prévision totale 49 333 913 au compte 1925 contre 48 215 328 au rétrospectif de 1926). En 1925 contre
   1925, les parts redeviennent cohérentes : capitation 19,1 %, intermédiaires directs 56,9 %.
3. **Taxe sur le bétail** : 2,9 MF en 1926 (19 % de l'impôt personnel), 43,8 MF en 1949 (16 %), seule composante
   de l'article 2 en 1953-1954 (79,6 MF). Notre grille la range en « taxes assimilées » avec les armes et les véhicules ;
   Cogneau la met en capitation. Elle n'existe plus en 1937 (taxe sur chevaux et chameaux : 2 000 F). Effet sur la
   figure : la part de l'impôt de type capitation est sous-estimée de 2 à 3 points (2,8 en 1926 et 1949, 2,3 en 1954).
4. **Enregistrement et timbre** : en recettes fiscales chez nous, en monopoles chez Cogneau. Effet faible (3,7 % des
   recettes fiscales en 1926, 2 % en 1937, 0,6 % en 1954) ; à signaler en note de figure, pas à changer (les droits
   d'enregistrement sont des impôts dans les nomenclatures actuelles).
5. **1913** : le service local seul (1,1 MF de recettes fiscales, non ventilées) ne représente pas la colonie : la
   capitation est au budget des pays de protectorat (environ 5,1 MF recouvrés). Cogneau additionne les deux.
6. **Comptes 1955-1959** : en imprimé à la BnF (Cogneau les a dépouillés), non numérisés. Le solde de l'avance de
   700 MF et l'année de référence 1955 passent par la BnF (ou une demande aux auteurs : envoi à un tiers → accord).
7. Le WP 2021 (Sénégal 1949-55 : 12,7 % du PIB, estimation des auteurs) ne publie pas de valeurs annuelles : pas de
   recoupement chiffré possible.

## Incidence sur les décisions

**Principe (consigne de l'utilisateur, 23/12)** : Cogneau sert aux **vérifications**, pas de norme. Notre grille
suit la structure et la nature juridique des comptes imprimés du Sénégal. Quand nos conventions diffèrent, on
passe des unes aux autres par une table de correspondance dans `scripts/colonial_cogneau_comparaison.py`, sans
modifier nos rubriques.

- **D3 (grille)** :
  - « ristournes du budget général » à part : justifié pour une raison propre (c'est un transfert, pas un impôt) ;
    Cogneau les annule aussi.
  - **taxe sur le bétail** : elle reste là où l'imprimé la classe (taxes assimilées). Seul un code de
    sous-rubrique est utile, pour que la comparaison la regroupe avec la capitation à la manière de Cogneau
    (écart de 2 à 3 points, expliqué par cette différence de convention).
  - enregistrement : il reste où l'imprimé le classe ; la correspondance se fait dans le script.
  - « exercice propre » : c'est notre convention ; reco inchangée.
- **D2 (1913)** : la somme des deux budgets est une convention de Cogneau ; on ne la reprend pas. Reco : le service
  local seul, hors figure des parts (ses impôts directs ne sont pas ventilés). Le budget des pays de protectorat
  (vues 13-15) n'est saisi que s'il faut vérifier un écart avec Cogneau : priorité basse.
- **D1 (figure)** : remplacer 1926 par 1925 avant toute intégration (1926 est atypique, chute du franc ; raison
  propre). Une phrase de recoupement avec l'AOF (part du Sénégal) peut accompagner la figure.
