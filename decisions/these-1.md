# Thèse 1 — Les prix des logements baissent à Limoges

> « Les prix des logements baissent à Limoges. »

Statut : traitée

## 1. Cadrage (espace, temps, critères pour trancher)

- **Espace :** la commune de Limoges (code 87085), sans les communes voisines.
- **Temps :** toutes les ventes disponibles, du 01/07/2021 au 30/06/2026, découpées par semestre (10 semestres). Le DVF ne remonte pas avant juillet 2021.
- **Ce qu'on mesure :** le prix médian au m² des logements vendus, séparément pour les maisons et pour les appartements. On ne mélange pas les deux, car leur part dans les ventes change d'un semestre à l'autre et ferait bouger le prix moyen sans que les prix changent.
- **Critère pour trancher :** on compare les 12 derniers mois (juillet 2025 à juin 2026) aux 12 mois d'avant.
  - Confirmée si le prix médian au m² baisse pour les maisons et pour les appartements.
  - Nuancée si un seul des deux baisse, ou si les prix sont plus bas qu'au plus haut de la période mais ne baissent plus sur la dernière année.
  - Réfutée si les deux montent ou restent stables (écart de moins de 2 %).
- Les prix sont en euros courants, sans correction de l'inflation.

## 2. Données retenues et justification

- **S1, DVF géolocalisées** (voir [SOURCES.md](../SOURCES.md)) : c'est la seule source qui donne toutes les ventes avec leur prix et leur surface à l'échelle de Limoges.
- On garde les ventes (nature « Vente ») d'un seul logement, maison ou appartement, avec un prix et une surface renseignés : 9 760 ventes. Les ventes de plusieurs logements n'ont qu'un prix global, on ne peut pas en tirer un prix au m².
- On prend la médiane et non la moyenne, pour que quelques ventes très chères ou très bon marché ne faussent pas le résultat.

## 3. Visualisations envisagées et choix retenu

| Visualisation | Pour | Contre |
|---|---|---|
| Courbe du prix médian au m² par semestre, une ligne pour les maisons et une pour les appartements | Montre directement l'évolution, sépare les deux types | Ne montre pas combien de ventes il y a derrière chaque point |
| Barres du prix par année | Simple | 2021 et 2026 ne comptent qu'un semestre, les années ne seraient pas comparables |
| Carte des prix par quartier | Montre où sont les prix | Ne montre pas l'évolution dans le temps, qui est la question |

**Choix retenu :** la courbe par semestre, avec en dessous le nombre de ventes de chaque semestre en petites barres, pour montrer sur combien de ventes repose chaque point. L'axe des prix part de 0. Interaction : passer de « maisons » à « appartements » à « ensemble » pour voir que le mélange des deux change la courbe.

## 4. Pronostic (verdict pressenti, confiance, ce qui ferait changer d'avis)

- **Verdict pressenti :** nuancée. On s'attend à une hausse en 2021-2022, puis à une baisse ou une stagnation à partir de 2023 avec la hausse des taux d'intérêt, sans baisse nette sur la dernière année.
- **Confiance :** moyenne. On connaît la tendance nationale, pas celle de Limoges.
- **Ce qui ferait changer d'avis :** une baisse nette des deux types sur la dernière année (thèse confirmée), ou une hausse continue depuis 2021 (thèse réfutée).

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
