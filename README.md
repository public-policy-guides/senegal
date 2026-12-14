# Public Policy Guide — Senegal

**Site: <https://public-policy-guides.github.io/senegal/>** · part of [Public Policy Guides](https://public-policy-guides.github.io/)

An open, sourced guide to the tax and social benefit legislation of Senegal: what the law says, how it has changed, and where each rule comes from, with references to the official texts.

- **Status**: draft.
- **Read**: [Français](https://public-policy-guides.github.io/senegal/fr/).
- **Feedback**: corrections and comments are welcome as [issues](https://github.com/public-policy-guides/senegal/issues).

## Français

Guide ouvert et sourcé de la législation fiscale et sociale du Sénégal : ce que dit le droit, comment il a évolué, d’où vient chaque règle, avec renvoi aux textes officiels. État : ébauche. Site : <https://public-policy-guides.github.io/senegal/>. Corrections et remarques bienvenues dans les *issues*.

## License

- **Code** (scripts, simulators, models): [GNU AGPL v3 or later](LICENSE). If you run a modified version as a service, you must offer its source code to its users.
- **Content** (texts, tables, series compiled for the guide): [Creative Commons Attribution-ShareAlike 4.0](LICENSE-content.txt) (CC BY-SA 4.0).
- Official texts quoted or reproduced remain subject to their own terms. To cite the guide, see [CITATION.cff](CITATION.cff).

Licence : code sous AGPL v3 ou ultérieure, contenu sous CC BY-SA 4.0.

## For maintainers (notes in French)

Guide des politiques publiques — dépôt du **Sénégal** : registre des sources, séries macro (comptes nationaux, TOFE,
prix), Journal officiel. Bâti sur le cœur réutilisable
`socle-socio-fiscal` (shared core, private) — ce dépôt ne contient que le
spécifique Sénégal.

### Contenu

| Élément | Rôle |
|---|---|
| `sources/registre.yml` | sources sénégalaises, validées par `socle.registre` |
| `catalog.yml` | séries macro (PIB, TOFE, IPC), validées par `socle.serie` |
| `src/reperes_senegal/pays.py` | constantes SN (code EDEN `K`, tableaux, JO) |
| `src/reperes_senegal/eden_sn.py` | extraction EDEN via `socle.connecteurs.eden` |
| `src/reperes_senegal/jo_sn.py` | téléchargement d'un JO via `socle.connecteurs.jo` / `collecte` |

### Installation

```bash
uv sync            # tire le cœur socle-socio-fiscal (dépôt privé, via git SSH)
```

### Usage

```bash
# Comptes nationaux / TOFE depuis EDEN
uv run reperes-sn-eden --serie sn.tofe --debut 2018 --fin 2022 -o corpus/tofe.csv
uv run reperes-sn-eden --tableau 3 --debut 2010 --fin 2023

# Un numéro du Journal officiel
uv run reperes-sn-jo --page https://www.vie-publique.sn/documents/14340/JO-7932-du-18-septembre-2026
```

> EDEN est une source volatile : réessayer si une extraction revient vide (cf. le cœur, qui retente
> tant qu'aucune donnée n'apparaît).

### Tests

```bash
uv run --extra dev pytest -q
```
