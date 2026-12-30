# SMIG : lire le bon taux sur un téléphone (note pour la visio du 14/01)

30/12/2026. Demande relayée par relations (proposition d'un lecteur sénégalais, mails des 29 et 30/12) ; pages
d'essai demandées par roadmap. Captures faites dans Chromium sans interface, en émulation de téléphone (390 × 844 px,
écran ×2), sur la page publiée le 30/12
(<https://public-policy-guides.github.io/senegal/fr/marche-travail/index.html> ; l'ancienne adresse
`_salaire_minimum.html` y renvoie).

**La question du test**, posée sans indice : « Quel taux horaire s'appliquait en janvier 1996, et quelle date vous
permet de le dire ? ». Réponse attendue : 209,10 F de l'heure ; date d'effet le 1er janvier 1996 (art. 6 du décret
n° 96-154, signé le 19 février et publié le 24 février 1996).

## 1. Ce que voit aujourd'hui un lecteur sur mobile

- **Pas de débordement de la page** : elle tient en largeur (390 px) ; elle fait environ 6 000 px de haut, soit sept
  écrans environ.
- **L'encadré « Quelle date retenir… » vient tôt** : il commence vers 625 px, soit au premier défilement, juste sous le
  titre « Le montant dans le temps » et au-dessus de la figure (capture 1). Il donne lui-même la réponse (209,10 F,
  1er janvier 1996). Sur mobile, un lecteur qui lit dans l'ordre la trouve donc sans chercher.
- **Le graphique est illisible à cette largeur** : il fait environ 300 px de large et ses étiquettes sont minuscules.
- **L'onglet « Données » ne permet pas de répondre** (capture 2) : c'est un tableau **annuel** (grandeur, année,
  montant mensuel moyen de l'année, indice des prix, montant en valeurs de 2024). Il ne montre ni le **taux horaire**
  ni la **date d'effet**, et il fait environ 1 250 px de large dans une boîte de 303 px : on ne voit que les colonnes
  « Grandeur » et « Année », le reste demande un défilement horizontal. L'encadré renvoie pourtant à « son onglet
  Données » comme lieu où « chaque période » s'ouvre à sa date d'effet : **ce renvoi est faux en l'état**.
- **Les dates d'effet n'apparaissent qu'en bas de page**, dans « Le salaire minimum : les textes, date par date »,
  qui est replié par défaut, vers 4 300 px, ou dans la base législative, sous forme de liste.

![Capture 1 : encadré au-dessus de la figure](img/smig-mobile/n1-actuel-encadre.png)
![Capture 2 : onglet Données sur mobile](img/smig-mobile/n2-actuel-donnees.png)

## 2. À quoi ressemblerait la variante (b), « note sur la ligne du tableau »

Il faut d'abord un tableau qui porte les lignes datées, ce que l'onglet Données n'est pas. Les deux pages d'essai
ajoutent donc, sous la figure, un tableau **« Le SMIG période par période »** à trois colonnes qui tiennent dans
390 px : « Depuis le » (date d'effet), « Taux horaire (mensuel à 173,33 h) » et « Texte ».

- **Essai A** : l'encadré actuel est placé au-dessus de la figure, puis vient le tableau, sans note. Son renvoi est
  corrigé : il dit désormais « du graphique et du tableau ci-dessous ».
- **Essai B** : il n'y a pas d'encadré. La ligne « 1er janvier 1996 » est surlignée, avec juste en dessous la note
  « Date à retenir : le 1er janvier 1996. Le décret a été signé le 19 février et publié le 24 février 1996 (J.O.
  n° 5676, p. 99-100), mais son article 6 le rend applicable dès le 1er janvier : le salaire de janvier 1996 se lit au
  nouveau taux, 209,10 F de l'heure. » (capture 3).

Adresses, après la mise en ligne, hors sommaire et non indexées :
<https://public-policy-guides.github.io/senegal/fr/marche-travail/essai-smig-a.html> et
<https://public-policy-guides.github.io/senegal/fr/marche-travail/essai-smig-b.html>. Ce sont des pages seules : ni
barre latérale ni fil d'Ariane du guide, mais le même thème, la même figure et les mêmes références.

![Capture 3 : essai B, note sur la ligne de 1996](img/smig-mobile/n3-essai-b.png)

## 3. Avis

- **Le test vaut d'être fait, mais tel que posé, il favorise A** : dans les deux essais, la réponse est écrite en toutes
  lettres près de l'endroit où le lecteur arrive. Le test mesure surtout la place de l'explication. Plus probant :
  poser une **autre date rétroactive**, que l'encadré ne cite pas. Le SMIG de juin 2018 convient : décret n° 2019-103
  publié le 1er juin 2019, avec effet au 1er juin 2018. Par exemple : « Quel taux s'appliquait en juillet 2018 ? ».
  Cela dit si le lecteur a compris la règle (lire la date d'effet), non s'il a trouvé la phrase.
- **À changer dans le guide, quel que soit le résultat** :
  1. corriger le renvoi de l'encadré à l'onglet Données, qui ne porte ni dates d'effet ni taux horaire ;
  2. ajouter à la page publiée le tableau « période par période » (date d'effet, taux horaire, mensuel, texte), qui
     tient sur mobile, car c'est lui qui répond à la question ;
  3. sur mobile, le graphique n'apprend presque rien. Le garder, mais ne pas compter sur lui pour la lecture d'un
     montant.
- **Après le test**, garder l'une des deux formes sur la page publiée, ou les deux, puisque la note de ligne coûte
  peu. Retirer ensuite les pages d'essai et le pas qui les rend dans `.github/workflows/pages.yml`.

Rien n'a changé sur la page publiée. Les pages d'essai sont hors sommaire et attendent la décision de Mahdi pour
toute reprise dans le guide.
