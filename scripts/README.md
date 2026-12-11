# Scripts de préparation

Chaque script part des fichiers de `data/raw/` et écrit dans `data/processed/`. Indiquer ici l'ordre d'exécution et les dépendances.

## Dépendances

Python 3.10 ou plus récent, avec seulement la bibliothèque standard : rien à installer. Les scripts se lancent depuis la racine du dépôt.

## Organisation

- `scripts/sources/` : téléchargement et vérification des 4 sources communes décrites dans [SOURCES.md](../SOURCES.md) (plusieurs sources sont partagées entre plusieurs thèses : S1 → T1/T2, S2 → T2/T3/T5, S4 → T2/T5).
- `scripts/these_1/`, `scripts/these_2/`, `scripts/these_3/`, `scripts/these_5/` : scripts de préparation propres à chaque thèse (produits après le feu vert de chaque revue, écrivant dans `data/processed/`).

## Téléchargement et vérification des sources

Ces scripts téléchargent les 4 sources décrites dans [SOURCES.md](../SOURCES.md) dans `data/raw/`, puis recalculent les chiffres cités dans les fiches. À lancer dans cet ordre (01 à 04 sont indépendants, 05 a besoin des quatre) :

| Script (`scripts/sources/`) | Source | Ce qu'il écrit dans `data/raw/` | Durée |
|---|---|---|---|
| `01_telecharger_dvf.py` | S1 — DVF géolocalisées, livraison du 20/10/2026 | `s1_dvf/dvf_87085_<période>.csv` : les lignes de Limoges, 6 fichiers (2021-s2 à 2026-s1) | plusieurs minutes |
| `02_telecharger_gtfs.py` | S2 — GTFS du réseau TCL, archives transport.data.gouv.fr | `s2_gtfs/historique_versions.csv` (liste des versions) et `s2_gtfs/versions/AAAA-MM-JJ.zip` (une archive par version utile) | environ 1 minute |
| `03_telecharger_calendrier.py` | S3 — Calendrier scolaire de Limoges | `s3_calendrier/calendrier_scolaire_limoges.csv` | quelques secondes |
| `04_telecharger_rapports.py` | S4 — Rapports annuels STCLM 2022, 2023 et 2025 | `s4_rapports/rapport_stclm_<année>.pdf` | quelques secondes |
| `05_verifier_sources.py` | Les 4 (ou filtre `--these 1\|2\|3\|5` / `--source s1\|s2\|s3\|s4`) | Rien : affiche chaque chiffre de SOURCES.md recalculé, avec [OK] ou [ÉCART] | environ 1 minute |

```
python scripts/sources/01_telecharger_dvf.py
python scripts/sources/02_telecharger_gtfs.py
python scripts/sources/03_telecharger_calendrier.py
python scripts/sources/04_telecharger_rapports.py
python scripts/sources/05_verifier_sources.py
python scripts/sources/05_verifier_sources.py --these 1
```

Un fichier déjà présent n'est pas retéléchargé. L'option `--ecraser` force un nouveau téléchargement.

### Détails par source

- **S1 :** les fichiers de la livraison d'octobre 2026 couvrent la France entière (plusieurs dizaines de Mo chacun, compressés). Le script les lit au fil du téléchargement et n'écrit que les lignes du code commune `87085`. Les liens sont figés sur cette livraison : une livraison plus récente donnerait d'autres chiffres (voir SOURCES.md, limites de S1).
- **S2 :** pour un jour donné, on utilise la dernière version publiée avant ce jour. Par défaut, le script ne télécharge que les versions utiles : une pour chaque jour de T5 (du 01/09/2025 au 31/08/2026) et celles des jours qui servent aux vérifications de T2 et T3 (liste dans `commun.py`). `--toutes` télécharge les 205 versions. Les versions publiées après le 07/12/2026, date de téléchargement de SOURCES.md, sont ignorées.
- **S3 :** export CSV (séparateur `;`) limité à Limoges. Les dates sont en heure universelle (UTC) : voir SOURCES.md.
- **S4 :** les chiffres utilisés sont recopiés à la main depuis les pages citées dans SOURCES.md. Le script ne fait que télécharger les PDF.

### Ce qui est versionné dans Git

Les fichiers lourds (archives GTFS `.zip`, PDF, fichiers `.csv.gz`) sont exclus par `.gitignore` : il suffit de relancer les scripts pour les retrouver. Les petits fichiers bruts sont versionnés, pour garder une trace exacte des données utilisées : l'extrait DVF de Limoges, la liste des versions GTFS et le calendrier scolaire.

### Fichiers

- `commun.py` : chemins de `data/raw/`, fonction de téléchargement, règle de choix de la version GTFS pour un jour, jours vérifiés.
