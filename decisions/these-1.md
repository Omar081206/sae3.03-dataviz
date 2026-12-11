# Thèse 1 — Les prix des logements baissent à Limoges

> « Les prix des logements baissent à Limoges. »

Statut : traitée

## 1. Cadrage (espace, temps, critères pour trancher)

- **Espace :** la commune de Limoges (code 87085), sans les communes voisines.
- **Temps :** toutes les ventes disponibles, du 01/07/2021 au 30/06/2026, découpées par semestre (10 semestres). Le DVF ne remonte pas avant juillet 2021.
- **Ce qu'on mesure :** le prix médian au m² des logements vendus, séparément pour les maisons et pour les appartements. On ne mélange pas les deux, car leur part dans les ventes change d'un semestre à l'autre et ferait bouger le prix médian global sans que les prix changent.
- **Critère pour trancher :** on compare les 12 derniers mois (juillet 2025 à juin 2026) aux 12 mois d'avant (seuil de significativité fixé à 2 %).
  - Confirmée si le prix médian au m² baisse d'au moins 2 % pour les maisons et pour les appartements.
  - Nuancée si un seul des deux types baisse d'au moins 2 %, ou si aucun ne baisse d'au moins 2 % mais que les deux restent au moins 2 % en dessous de leur pic.
  - Réfutée dans tous les autres cas : aucun type ne baisse d'au moins 2 %, et au moins un des deux est à moins de 2 % de son pic.
  - Le pic est le prix médian semestriel le plus haut de la période, pour chaque type. On le compare au prix médian des 12 derniers mois.
- Les prix sont en euros courants, sans correction de l'inflation.

## 2. Données retenues et justification

- **S1, DVF géolocalisées** (voir [SOURCES.md](../SOURCES.md)) : c'est la seule source qui donne toutes les ventes avec leur prix et leur surface à l'échelle de Limoges.
- On garde les ventes (nature « Vente », ce qui écarte notamment les 529 VEFA sur plan, les échanges et les adjudications) d'un seul logement, maison ou appartement, sans local commercial, avec un prix et une surface renseignés : 9 575 ventes. Les ventes de plusieurs logements ou incluant un local commercial n'ont qu'un prix global, on ne peut pas en tirer un prix au m² fiable.
- On prend la médiane et non la moyenne, pour que quelques ventes très chères ou très bon marché ne faussent pas le résultat.

## 3. Visualisations envisagées et choix retenu

| Visualisation | Pour | Contre |
|---|---|---|
| Courbe du prix médian au m² par semestre, une ligne pour les maisons et une pour les appartements | Montre directement l'évolution, sépare les deux types | Ne montre pas combien de ventes il y a derrière chaque point |
| Barres du prix par année | Simple | 2021 et 2026 ne comptent qu'un semestre, les années ne seraient pas comparables |
| Carte des prix par quartier | Montre où sont les prix | Ne montre pas l'évolution dans le temps, qui est la question |

**Choix retenu :** la courbe par semestre, avec en dessous le nombre de ventes de chaque semestre en petites barres, pour montrer sur combien de ventes repose chaque point. L'axe des prix part de 0. Interaction : passer de « maisons et appartements » (les deux courbes) à « maisons », « appartements » ou « ensemble » pour voir que le mélange des deux change la courbe.

## 4. Pronostic (verdict pressenti, confiance, ce qui ferait changer d'avis)

- **Verdict pressenti :** nuancée. On s'attend à une hausse en 2021-2022, puis à une baisse ou une stagnation à partir de 2023 avec la hausse des taux d'intérêt, sans baisse nette sur la dernière année.
- **Confiance :** moyenne. On connaît la tendance nationale, pas celle de Limoges.
- **Ce qui ferait changer d'avis :** une baisse d'au moins 2 % des deux types sur la dernière année (thèse confirmée), ou une absence de baisse récente avec au moins un type restant à moins de 2 % de son pic (thèse réfutée).

## 5. Choix techniques (stack, librairies, justification)

- **Préparation des données :** script Python avec les modules standard (`csv`, `statistics`). Le calcul se limite à filtrer les ventes et à calculer des médianes, pas besoin de bibliothèque en plus.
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
