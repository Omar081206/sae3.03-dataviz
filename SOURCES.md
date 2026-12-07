# Fiches sources

Une fiche par source retenue, remplie **avant la revue de fin de J2**.

## S1 — Demandes de valeurs foncières géolocalisées (DVF, Etalab)

| Rubrique | Contenu |
|---|---|
| Thèse(s) concernée(s) | T1 (évolution des prix) ; T2 (prix selon la proximité du bus, grâce aux coordonnées de chaque vente) |
| Producteur et lien | DGFiP (données sources DVF), mises en forme et géolocalisées par Etalab / data.gouv.fr. Page : <https://www.data.gouv.fr/datasets/demandes-de-valeurs-foncieres-geolocalisees>. C'est le jeu utilisé par <https://explore.data.gouv.fr/fr/immobilier>. Téléchargé le 2026-12-07 (livraison du 2026-10-20). |
| Couverture | Livraison actuelle : 2021-07-01 → 2026-06-30 (2021 et 2026 = un seul semestre). France hors Alsace-Moselle et Mayotte ; Limoges (INSEE 87085) couverte. Les 5 années sont recalculées à chaque livraison semestrielle, et les années plus anciennes en sortent. |
| Granularité | Une ligne par local ou parcelle d'une mutation, à la date de l'acte (jour). Coordonnées WGS-84 au centroïde de la parcelle cadastrale. |
| Format et accès | CSV UTF-8 compressé, un fichier national par année (`full-AAAA.csv.gz`, ~80 Mo) sans clé d'API. Le script `scripts/dvf_limoges.py` lit l'API data.gouv.fr, filtre Limoges en flux (34 599 lignes, ~7 Mo dans `data/raw/dvf/`, non versionné) et nettoie. |
| Licence | Licence Ouverte 2.0 (Etalab). Mention : « Source : DGFiP, Demandes de valeurs foncières géolocalisées, Etalab / data.gouv.fr, livraison octobre 2026 ». |
| Limites repérées | Seulement 5 ans glissants (pas de tendance longue avant mi-2021). Pas de prix des ventes en Alsace-Moselle (sans effet ici). Le prix est celui de toute la mutation : les ventes de plusieurs biens n'ont pas de prix unitaire et sont écartées. Pas d'information sur l'état du bien, le DPE ou l'étage. Délai d'environ un semestre. 10 ventes retenues sans coordonnées. |
| Pourquoi celle-ci | Source officielle et exhaustive des ventes. Préférée au DVF brut de la DGFiP (format texte « \| », sans coordonnées, noms de colonnes peu lisibles) et aux indices Notaires-INSEE (pas de détail à l'échelle de Limoges ni par vente). L'outil explore.data.gouv.fr n'est qu'une visualisation de ce même jeu. |

**Nettoyage** (`scripts/dvf_limoges.py`, résultat dans `data/processed/`) :
1. Mutations de nature « Vente » uniquement (sont exclus les VEFA, adjudications, échanges, etc.).
2. Une seule valeur foncière par mutation et aucun local d'activité dans la vente.
3. Exactement un logement (maison ou appartement) par vente, après dédoublonnage des lignes répétées par parcelle. Les dépendances (garage, cave) sont tolérées et comptées.
4. Surface réelle bâtie ≥ 9 m². Prix au m² = valeur foncière / surface réelle bâtie.
5. Colonne `aberrant` = 1 hors de l'intervalle [P1 ; P99] du prix au m² par type, toutes années confondues (appartements 534–3 078 €/m², maisons 571–4 049 €/m²). Les lignes sont conservées mais exclues des médianes.

Résultat : 13 455 mutations, dont **9 760 ventes de logement** retenues (6 856 appartements, 2 904 maisons) et 198 marquées aberrantes.
- `dvf_limoges_ventes_logements.csv` : une ligne par vente (date, type, prix, surface, pièces, prix_m2, terrain, adresse, parcelle, longitude, latitude, aberrant).
- `dvf_limoges_prix_m2_semestre.csv` : nombre de ventes, Q1, médiane et Q3 du prix au m² par semestre et par type.

## S2 — _Nom de la source_

| Rubrique | Contenu |
|---|---|
| Thèse(s) concernée(s) | |
| Producteur et lien | Organisme, page d'accès, date de téléchargement |
| Couverture | Période, zone géographique, trous éventuels |
| Granularité | Pas de temps, échelle spatiale |
| Format et accès | Fichier, API, clé nécessaire, volume |
| Licence | Conditions de réutilisation, mention à citer |
| Limites repérées | Ce que la source ne permet pas de dire |
| Pourquoi celle-ci | Alternatives envisagées et raison du choix |
