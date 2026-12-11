# Thèse 1 — Les prix des logements baissent à Limoges

> « Les prix des logements baissent à Limoges. »

Statut : traitée

## 1. Cadrage (espace, temps, critères pour trancher)

- **Espace :** la commune de Limoges (code 87085), sans les communes voisines (Panazol, Feytiat…) : la thèse parle de Limoges, pas de Limoges Métropole.
- **Temps :** toutes les ventes disponibles, du 01/07/2021 au 30/06/2026, découpées par semestre (10 semestres).
  - Pas avant juillet 2021 : la livraison DVF d'octobre 2026 couvre 5 ans glissants. On n'y ajoute pas l'ancienne livraison d'avril 2026, car chaque livraison corrige les précédentes : mélanger deux livraisons fausserait les chiffres.
  - Pas après juin 2026 : les ventes sont publiées 4 à 10 mois après l'acte.
- **Ce qu'on mesure :** le prix médian au m² des logements vendus, séparément pour les maisons et pour les appartements.
  - Au m² et non le prix total, pour comparer un studio de 25 m² et une maison de 120 m².
  - Maisons et appartements séparés : une maison se vend 22 % plus cher au m² qu'un appartement (médianes de 1 928 et 1 574 €/m²), et la part des maisons varie de 25 % à 30 % selon le semestre. Mélangés, le prix global bougerait selon la part de maisons vendues, sans que les prix changent.
- **Critère pour trancher :** on compare les 12 derniers mois (juillet 2025 à juin 2026) aux 12 mois d'avant (juillet 2024 à juin 2025). Douze mois contre douze évitent l'effet des saisons et doublent le nombre de ventes par rapport à un semestre. Seuil : 3 %.
  - Confirmée si le prix médian au m² baisse d'au moins 3 % pour les maisons et pour les appartements.
  - Nuancée si un seul des deux types baisse d'au moins 3 %, ou si aucun ne baisse d'au moins 3 % mais que les deux restent au moins 3 % en dessous de leur pic.
  - Réfutée dans tous les autres cas : aucun type ne baisse d'au moins 3 %, et au moins un des deux est à moins de 3 % de son pic.
  - Le pic est le prix médian semestriel le plus haut de la période, pour chaque type. On le compare au prix médian des 12 derniers mois.
- Les prix sont en euros courants, sans correction de l'inflation : la thèse parle des prix tels qu'ils sont payés, et corriger l'inflation demanderait une autre source.

## 2. Données retenues et justification

- **S1, DVF géolocalisées** (voir [SOURCES.md](../SOURCES.md)) : c'est la seule source qui donne toutes les ventes avec leur prix et leur surface à l'échelle de Limoges. Les indices des notaires et de l'INSEE ne donnent ni le détail par vente ni de chiffre pour Limoges seule.
- **Nettoyage (D-006) :** 34 599 lignes, soit 13 455 actes (un acte occupe une ligne par bien : un appartement et sa cave font 2 lignes). On écarte :

| Actes écartés | Nombre | Raison |
|---|---|---|
| Pas une vente ordinaire : 529 ventes sur plan (VEFA), 58 échanges, 41 adjudications, 41 terrains à bâtir, 6 expropriations | 675 | Neuf vendu sur plan ou prix qui ne vient pas d'un marché ordinaire |
| Avec un local commercial ou industriel, dont 134 qui contiennent aussi un seul logement | 1 184 | Le prix inclut le local, dont la surface n'est pas comptée |
| Sans maison ni appartement (terrains, garages, parkings) | 1 239 | Pas de logement |
| Avec plusieurs logements, dont 162 maisons qui apparaissent sur plusieurs lignes | 780 | Un seul prix pour plusieurs logements |
| Sans prix ou sans surface | 2 | Pas de prix au m² |

- Il reste **9 575 ventes**. Les autres variantes donnent la même tendance : de 2021-S2 à 2026-S1, la médiane passe de 1 714 à 1 545 €/m² (−9,9 %), contre −10,1 % en gardant les 134 ventes avec commerce et −10,2 % en récupérant les 162 maisons sur plusieurs lignes (−10,4 % avec les deux).
- **Médiane et non moyenne :** 28 ventes sont sous 100 €/m² (jusqu'à 0,01 €/m²) et 10 au-dessus de 5 000 €/m². La moyenne (1 719 €/m²) en dépend ; la médiane (1 667 €/m²) ne bouge pas si on les retire. Aucun filtre sur les prix n'est donc nécessaire.
- **Limites assumées :** pas de correction de l'inflation ; rien sur l'état, l'étage ou l'étiquette énergie des biens ; 5 ans seulement ; on mesure le marché des ventes ordinaires d'un seul logement (sans VEFA ni ventes groupées).

## 3. Visualisations envisagées et choix retenu

| Visualisation | Pour | Contre |
|---|---|---|
| Courbe du prix médian au m² par semestre, une ligne pour les maisons et une pour les appartements | Montre directement l'évolution, sépare les deux types | Ne montre pas combien de ventes il y a derrière chaque point |
| Barres du prix par année | Simple | 2021 et 2026 ne comptent qu'un semestre, les années ne seraient pas comparables |
| Carte des prix par quartier | Montre où sont les prix | Ne montre pas l'évolution dans le temps, qui est la question |

**Choix retenu :** la courbe par semestre, avec en dessous le nombre de ventes de chaque semestre en petites barres, pour montrer sur combien de ventes repose chaque point (de 1 180 ventes au 2e semestre 2021 à 752 au 1er semestre 2024). L'axe des prix part de 0, pour ne pas grossir une petite variation. Interaction : passer de « maisons et appartements » (les deux courbes) à « maisons », « appartements » ou « ensemble » pour voir que le mélange des deux change la courbe.

## 4. Pronostic (verdict pressenti, confiance, ce qui ferait changer d'avis)

- **Verdict pressenti :** nuancée. On s'attend à une hausse en 2021-2022, quand les crédits étaient bon marché, puis à une baisse ou une stagnation à partir de 2023 avec la hausse des taux d'intérêt, sans baisse nette sur la dernière année.
- **Confiance :** moyenne. On connaît la tendance nationale, pas celle de Limoges.
- **Ce qui ferait changer d'avis :** une baisse d'au moins 3 % des deux types sur la dernière année (thèse confirmée), ou une absence de baisse récente avec au moins un type restant à moins de 3 % de son pic (thèse réfutée).

## 5. Choix techniques (stack, librairies, justification)

- **Préparation des données :** script Python avec les modules standard (`csv`, `statistics`) : rien à installer, et le calcul se limite à filtrer les ventes et à calculer des médianes. Les scripts de la thèse sont dans `scripts/these-1/`.
- **Visualisation :** D3.js, pour construire la courbe sur mesure et l'interaction maisons / appartements / ensemble.

## 6. Après exécution : pronostic vs résultats

À remplir après exécution.

## Entrées

### T1-001 — 2026-12-08 15:10 — Cadrage de la thèse
- **Décision :** mesurer le prix médian au m² par semestre, de juillet 2021 à juin 2026, séparément pour les maisons et les appartements, et trancher en comparant les 12 derniers mois aux 12 mois d'avant.
- **Alternatives écartées :** le prix moyen (trop sensible aux ventes extrêmes) ; maisons et appartements mélangés (leur part change d'un semestre à l'autre) ; des prix corrigés de l'inflation (il faudrait une source en plus, et la thèse parle des prix tels qu'ils sont affichés).
- **Raison :** c'est la mesure la plus simple qui reste juste malgré le mélange des types de logement, sur toute la période que le DVF couvre.

### T1-002 — 2026-12-10 09:42 — Précision des seuils de verdict
- **Décision :** appliquer explicitement le seuil de 2 % aux trois cas du verdict (confirmée, nuancée, réfutée) pour éviter tout chevauchement si une variation se situe entre 0 % et -2 %.
- **Alternatives écartées :** laisser le critère « confirmée » sans seuil alors que « réfutée » comporte un seuil de 2 %.
- **Raison :** les trois issues doivent former une partition sans ambiguïté avant l'exécution.

### T1-003 — 2026-12-10 10:45 — Écart au pic chiffré
- **Décision :** « en dessous du pic » veut dire au moins 2 % sous le prix médian le plus haut de la période.
- **Alternatives écartées :** « nettement en dessous du pic », sans chiffre (un recul de 1 % ne donnait ni « nuancée » ni « réfutée »).
- **Raison :** le même seuil de 2 % sert partout, et chaque résultat mène à un seul verdict.

### T1-004 — 2026-12-10 11:25 — Verdict sans cas oublié
- **Décision :** « réfutée » couvre tous les cas qui ne sont ni « confirmée » ni « nuancée », et le pic est le prix médian semestriel le plus haut de chaque type, comparé au prix médian des 12 derniers mois.
- **Alternatives écartées :** garder les critères de T1-003 (un type stable et l'autre en hausse ne menait à aucun verdict) ; un pic calculé sur 12 mois glissants (plus long à expliquer).
- **Raison :** chaque résultat possible mène à un seul verdict, et le pic se lit directement sur la courbe par semestre.

### T1-005 — 2026-12-11 09:45 — Seuil de 3 %
- **Décision :** le seuil passe de 2 % à 3 %, pour la baisse sur un an et pour l'écart au pic.
- **Alternatives écartées :** 2 % (avec environ 500 maisons vendues par an, la médiane annuelle des maisons peut bouger de 2 à 3 % par simple hasard) ; 5 % ou 10 % (on raterait une baisse réelle de 3 à 4 % en un an, déjà importante pour l'immobilier).
- **Raison :** 3 % correspond à ce que le hasard peut faire bouger la médiane annuelle des maisons (de 2,3 à 3,1 % selon l'année), tout en captant une vraie baisse : environ 50 €/m² sur une médiane de 1 667 €/m².
