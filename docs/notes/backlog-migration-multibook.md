# Backlog — migration multi-book (socle.structure)

Migration du site vers l'arborescence multi-book du socle (`structure-fr.yml`, `site/fr/<slug>/`).
Fait : 2 parties / 2 volumes (`fiscalite`, `comptes-nationaux`), `ppg-structure` + `ppg-assemble`
OK, `_freeze` peuplé avec le modèle, `ppg-deploy verify --render` finit par `OK` sans le modèle.
Git laissé prêt (non committé).

## Reports / points ouverts

- **Glossaire partagé entre volumes.** Le glossaire vit dans le seul volume `fiscalite`
  (`_glossaire.qmd`). Les chapitres de `comptes-nationaux` pointent vers lui en dur
  (`../fiscalite/_glossaire.html#g-…`). Si l'ordre ou les slugs des volumes changent, ces liens
  cassent. La Tunisie contourne en **dupliquant `_glossaire.qmd` dans chaque volume** ; à trancher
  pour le Sénégal (duplication vs lien cross-volume). Piste socle : un glossaire de site résolu par
  le générateur (chemin relatif calculé), plutôt que codé en dur dans le contenu.

- **Infobulles sans JS.** `_glossaire.infobulles.html` (bloc JSON) est inclus via
  `include-after-body`, mais le script qui l'active (équivalent du `legendes.html` tunisien) n'existe
  pas côté Sénégal — les infobulles ne s'affichent pas. À fournir au socle (asset JS générique)
  plutôt que par un `legendes.html` recopié par pays.

- **`ppg-assemble` ne nettoie pas la sortie.** Un `site/_site/` préexistant (ancien monolithe)
  n'est pas purgé avant assemblage : des fichiers obsolètes subsistent à la racine de la sortie.
  Contourné ici en supprimant `site/_site` avant le ré-assemblage. Piste socle : vider
  `sortie/<lang>/` (voire la racine) en début d'`assembler`, ou option `--propre`.

## Adaptations propres à un pays non-tunisien (retour d'expérience du test générique)

- **Chemins de données.** Les chunks lisent `racine()/"data"/…` et `racine()/"plan-macro.yml"` ;
  `socle.quarto.racine()` remonte jusqu'à `pyproject.toml`/`catalog.yml`. Aucun ajustement de
  chemin nécessaire malgré le changement de cwd (de `site/` à `site/fr/<slug>/`). Bon point du socle.
- **Pas de `scripts/` ni de `figtools` local.** Le Sénégal n'a ni hack `sys.path` vers `scripts/`
  ni `figtools` de dépôt : tout passe par `socle` (`figtools_riche`, `quarto`, `plan`, `dispositif`).
  Le seul `sys.path.insert(0, ".")` des chunks est vestigial (aucun import local) — à retirer un jour.
- **CSL / bibliographie.** Une seule `references.json` et `precis.csl` par volume (vs la pile
  `references.json`/`../references.json`/`../references.bib` tunisienne). Le schéma `socle.structure`
  encaisse une bibliographie minimale sans friction.
