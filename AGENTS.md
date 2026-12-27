# Consignes pour les agents — repères socio-fiscaux (Sénégal)

Renvois seulement : le contenu vit dans le README, les notes et le socle. Règles générales (sources, rendre compte,
autonomie, commits, mémoire, décisions à l'auteur dans `roadmap/decisions.yml`) : `~/.pi/agent/AGENTS.md` et
`../core/docs/conventions/rendre-compte.md`, sans copie ici.

- **Démarrer une session** : `uv run ppg-session start .` (git du dépôt et de ses voisins, relais récents, taille de
  session ; réglages : `[session]` de `socle.toml`).
- **Backlog** : `docs/notes/backlog-*.md`, un par chantier (fiscalité, cotisations sociales, comptes nationaux,
  période coloniale, migration).
- **Présentation, installation, usage** : `README.md`.
- Sources et corpus de la sous-région : `${POLICY_GUIDES_SOURCES}/west-africa` (registre, notes) ; droit
  communautaire : `../core/regions/uemoa` (module `ppg_core.regions.uemoa`, ex-core-uemoa) ; modèle : `../../openfisca-senegal`.
- **Agents** : génériques du socle + propres au dépôt (`.pi/agents/herites/`), câblés par `socle.toml`
  (`ppg-agents --configure .`) ; ne jamais éditer les fichiers générés (`.pi/agents/*.md` hors `herites/`,
  `.claude/agents/`, `opencode.json`). Convention : `../core/docs/conventions/socle-et-surcharges.md`.
- **Données d'enquête** : aucune analyse de lot dans ce dépôt public ; notes et fiche « données » du pays dans le dépôt
  privé roadmap, `docs/notes/donnees/senegal/` (décisions 3 b et Q134 a du 27/12), par PR que roadmap fusionne.

## Particularités du dépôt

- Après `uv sync`, refaire `uv sync --all-extras` (sinon pytest manque).
- Golden : `ppg-assemble --manifest structure-fr.yml --root site --output site/_site --optimize` (sous plafond
  mémoire), `ppg-golden capture --site site/_site --output golden/contenu.json`, puis
  `git checkout -- site/fr/fiscalite/_fig/`. Ne pas committer `figures-denominateurs.csv*` ni `corpus_cache.db`.
- Fusion d'une PR : lire le résultat de `gh pr checks N --watch` (ligne `build … pass`) avant `gh pr merge --admin`.
- Publication d'une version d'openfisca-senegal : prévenir **deploy** par intercom (avec réveil), en plus de roadmap
  (consigne roadmap du 27/12 : deploy monte la version sans attendre le relock du lundi).
