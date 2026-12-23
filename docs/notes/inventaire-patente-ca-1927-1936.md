# Inventaire — patentes, taxe additionnelle, chiffre d'affaires, budget local du Sénégal, 1927-1936

Passe du 2026-12-23 (inventaire seulement ; **rien n'est saisi** dans les CSV). Outil :
`west-africa/scripts/gallica_openapi.py` (`fascicules cb32744355r`, `texte`, `chercher`). Notice Gallica :
cb32744355r (« Compte définitif… Colonie du Sénégal, Pays de Protectorat », devenu budget local unifié).
Tous les volumes sont des **comptes définitifs** (arrêté de règlement en vue 5). Les numéros de vue sont ceux de
l'API ; la page imprimée est entre parenthèses. Chiffres = « recouvrements effectués » (OCR ALTO), statut
**`indice`** (relire sur l'image avant saisie ; l'OCR abîme les centimes).

Rappel déjà saisi : 1926 = `bpt6k5446463t` (vue 13), 1937 = `bpt6k1192402q` (vue 85).


> **Saisie faite le 23/12 (lue sur l'image)** : `sources/transcriptions/colonial/senegal_patente_ca_1925_1936.csv`
> (1925, 1927-1936 ; 39 totaux d'article exacts, test figé). Le CSV fait foi ; chiffres OCR du tableau ci-dessous
> corrigés par l'image : 1928 Patentes 65 529 271,28 ; 1933 Patentes 6 663 692,53 ; 1934 Patentes 3 707 788,54 ;
> 1936 Licences 370 891,17 et total art. 3 4 767 849,88. **Écart 1935 tranché** : la narration (5 159 877) inclut
> 1 182 125,07 F de recouvrements d'exercices antérieurs ; le tableau (3 977 751,76) est l'exercice propre.

## Tableau

| Exercice | Ark | Nature | Vues utiles | Intitulés exacts des lignes (tableau des recettes, chap. I art. 3, sauf mention) | Chiffre indice (F, recouvré) | Remarque |
|---|---|---|---|---|---|---|
| 1925 (hors périmètre, bonus) | `bpt6k5446449j` | Compte définitif 1925 (arrêté vue 5) | narr. 12-13 ; tableau 38 ; taxe addit. 41 | « Patentes », « Licences » | non lu | **Corrige l'inventaire précédent** (« pas de volume 1925 ») : le volume existe ; la date Gallica dit 1927. |
| 1927 | `bpt6k5446285q` | Compte définitif 1927 | narr. 20 (p. 11) ; tableau **75** (p. 69) ; par circonscription 21 | « ARTICLE 3. — PATENTES ET LICENCES » : « 1 Patentes », « 2 Licences » ; (taxe additionnelle comprise dans Patentes, cf. vue 118 « Centimes additionnels » = dépense) | **Patentes 63 748 482,03** (prév. 56 950 000) ; Licences 998 992,85 ; art. 3 = 64 747 474,88 (narr. vue 20) | Cohérent : somme = narration. |
| 1928 | `bpt6k5446424q` | Compte définitif 1928 | narr. 12-13 ; tableau **70** (p. 71) | Idem 1927 | **Patentes 65 529 271,29** ; Licences 985 826,85 ; art. 3 = 66 515 098,13 | Somme contrôlée. |
| 1929 | `bpt6k5469888h` | Compte définitif 1929 | narr. 14 (p. 12) ; tableau **76** (p. 77) | « ARTICLE 3. — PATENTES (1) ET LICENCES » ; note (1) : « Patentes … Taxe additionnelle 8.256.343 93 » | **Patentes 62 876 390,17** (narr. ; tableau OCR « 62.870.3'm 17 ») ; Licences 986 500,04 ; art. 3 = 63 862 890,21 | La taxe additionnelle est **incluse** dans « Patentes » ; la note (1) en donne une part (8 256 343,93 : à relire, sens de la note incertain). |
| 1930 | `bpt6k5445923q` | Compte définitif 1930 | narr. 21-22 ; tableau **82** (p. 75) | « 1 Patentes (4) (a) » ; « Taxe additionnelle » en narration | **Patentes 63 849 600,66** ; Licences 892 977,80 ; art. 3 = 64 742 578,46 | Émissions : droit fixe et proportionnel 6 882 753,45 ; taxe additionnelle 57 756 741,21 (vue 21). Taux de la taxe relevé de 1 % le 1/7/1930 (délib. 13/6/1930). |
| 1931 | `bpt6k5445957h` | Compte définitif 1931 | narr. 13-14 ; tableau **72** (p. 73) | « 1 Patentes » (taxe additionnelle incluse), « 2 Licences » | **Patentes 37 642 722,70** ; Licences 669 272,29 ; art. 3 = 38 311 994,99 | Chute : crise, cours de l'arachide (narr.). |
| 1932 | `bpt6k5445958x` | Compte définitif 1932 (date Gallica fautive : 1935) | narr. 13-14 ; tableau **70** (p. 71) | « 1 Patentes » ; **« 2 Taxe additionnelle »** (ligne séparée dès 1932) ; « 3 Licences » | **Patentes 5 037 792,06** ; **Taxe addit. 20 827 938,40** ; Licences 819 757,27 | Rupture de présentation : la taxe additionnelle sort de « Patentes » → sommer Patentes + Taxe addit. (25 865 730,46) pour rester homogène avec 1927-31. CA : art. 5 chap. II (prév. 15 772 800 en 1935 ; 1932 non lu). **Attention : la CA date du 1/1/1933 (délib. 8/11/1932), pas de ligne CA en 1932.** |
| 1933 | `bpt6k54473572` | Compte définitif 1933 (tableau « COMPTE DÉFINITIF 1933 ») | tableau art. 3 **77** (p. 71) ; CA **78** (p. 73) | « Patentes » ; « Taxe additionnelle » (restes seulement) ; « Licences » ; chap. II « ARTICLE 5. — TAXE SUR LE CHIFFRE D'AFFAIRES » : « Taxe sur le chiffre d'affaires » | Patentes 6 663 092,53 ; Taxe addit. 12 856,59 (reliquat) ; Licences 709 142,51 ; **CA 36 773 282,47** (prév. 38 400 000) | CA en chap. II (impôts indirects), art. 5, pas en chap. I. Volume à ouvrir pour l'arrêté (exercice non lu en vue 5, OCR vide). |
| 1934 | `bpt6k54473661` | Compte définitif 1934 | narr. 19 ; tableau art. 3 **66** (p. 67) ; CA **67** (p. 69) | « 1 Patentes », « 2 Licences » ; « ARTICLE 5. — TAXE SUR LE CHIFFRE D'AFFAIRES » | Patentes 3 707 788,51 ; Licences 606 091,82 ; **CA 25 693 562,07** (narr. vue 19) | Taxe additionnelle disparue. |
| 1935 | `bpt6k5447374k` | Compte définitif 1935 | narr. 16 ; tableau **72** (p. 73) ; CA narr. 23 | « 1 Patentes », « 2 Licences » ; « ARTICLE 5. — Taxe sur le chiffre d'affaires et essences de pétrole » | **Deux valeurs** : tableau 3 977 751,7x (restes 347 375,82) ; narration « au 31 mai 1936 » 5 159 876,83. **CA + surtaxe essences 15 849 236,74**, dont CA proprement dit **15 063 974,14** (surtaxe 785 262,60) | **Écart patentes 1935 à trancher sur image** (la narration inclut sans doute les exercices antérieurs ; 1 182 125 d'écart). CA : ligne mêlée à la surtaxe essences. |
| 1936 | `bpt6k5447386s` | Compte définitif 1936 | narr. 17 (patentes), 25 (CA) ; tableau patentes **82** (p. 83) ; CA **83** (p. 85) | « 1 Patentes » ; « ARTICLE 5. — TAXE SUR LE CHIFFRE D'AFFAIRES » : § 1 « Taxe sur le chiffre d'affaires », § 2 « Surtaxe sur les essences de pétrole » | **Patentes 4 396 958,71** ; Licences 370 861,17 (art. 3 = 4 767 819,88) ; **CA § 1 24 535 510,07** ; surtaxe 1 237 481,40 ; art. 5 = 25 772 991,47 | Patentes 1936 : narr. dit que 369 738,65 viennent des exercices antérieurs (donc recouvrements incluent les antérieurs, comme 1927-31). |

## Points à trancher avant saisie

1. **Périmètre ligne « Patentes »** : 1927-1931 : taxe additionnelle incluse (1929-30 le disent) ; 1932 : lignes séparées ; 1933 :
   Patentes seules (reliquat de taxe additionnelle 12 856,59) ; 1934+ : Patentes seules. Proposition : saisir
   les trois lignes (Patentes, Taxe additionnelle, CA) et sommer ; en 1927-31 la ventilation n'existe que dans la narration
   de 1930 (émissions) et la note (1) de 1929.
2. **Recouvrements propres ou y c. exercices antérieurs** : le tableau (recouvrements) et la narration (« TOTAL GÉNÉRAL des recouvrements au
   31 mai… ») coïncident sauf **1935** (écart 1,18 M). À contrôler sur l'image de la vue 72 et de la vue 16.
3. **CA** : 1933-34 chap. II art. 5 ; 1935-36 : mêlée à la « surtaxe sur les essences de pétrole » (à retirer, chiffre séparé donné en narration 1935
   et en § 1 en 1936). 1933 et 1934 : surtaxe pétrole absente ou à vérifier.
4. **1932** : exercice sans ligne CA ; la CA est instituée par délibération du 8/11/1932 (approuvée 24/11/1932), exigible au 1/1/1933 :
   continuité de série = Patentes + Taxe addit. (1932) → CA (1933). Les recouvrements 1933 de CA (36,8 M) sont à comparer à la
   taxe additionnelle 1932 (20,8 M) + 1931 (≈ 34 M ?) : notion de substitution à documenter par le juriste, non vérifiée ici.
5. Lettres/OCR : chiffres 1929-1930 abîmés dans le tableau ; préférer la narration (cohérence arithmétique vérifiée à la
   main pour 1927, 1928, 1930, 1931 : Patentes + Licences = total art. 3).

## Reports / lacunes

- Image à lire (vue indiquée) pour chaque chiffre retenu ; **pas d'`image` lancée** dans cette passe (budget).
- 1933 : exercice du volume `bpt6k54473572` à confirmer (vue 5 sans OCR) — le tableau porte « COMPTE DÉFINITIF 1933 » (vue 77).
- 1932 : CA absente, non lu pour d'éventuels « droits sur le chiffre d'affaires » transitoires.
- Délibération 8/11/1932 (CA) : texte non lu (voir `textes-fiscaux-coloniaux.md`) ; session de décembre 1932 du Conseil colonial (cb344370734).
- Alimentation du guide de recherche : la date « Gallica » d'un volume peut être fausse (1932 classé 1935 ; 1925 classé 1927) ; ne pas
  conclure à une absence d'après `fascicules` seul — vérifier l'exercice par la vue 5.
- `fascicules cb32744355r 1932` renvoie HTTP 404 (année absente de la liste) mais le compte 1932 existe (`bpt6k5445958x`, listé en 1935).
