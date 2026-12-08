# Thèse 2 — À Limoges, un logement proche d'une ligne de bus fréquente se vend plus cher

> « À Limoges, un logement proche d'une ligne de bus fréquente se vend plus cher. »

Statut : traitée

## 1. Cadrage (espace, temps, critères pour trancher)

- **Espace :** les ventes de logements dans la commune de Limoges (code 87085). Les arrêts pris en compte sont tous ceux du réseau TCL, y compris dans les communes voisines, pour les logements situés au bord de Limoges.
- **Temps :** ventes du 01/07/2021 au 30/06/2026. Réseau de bus de novembre 2026, sur un jour ordinaire de semaine en période scolaire.
- **Ligne fréquente :** une ligne qui passe au moins 4 fois par heure dans un sens (un bus toutes les 15 minutes ou moins) entre 7 h et 19 h, en semaine de période scolaire.
- **Proche :** à moins de 300 m à vol d'oiseau d'un arrêt de ligne fréquente, soit environ 4 minutes à pied.
- **Comparaison :** prix médian au m² des logements proches d'une ligne fréquente contre celui des autres logements, maisons et appartements confondus, et à distance égale du centre-ville (anneaux de 1 km autour de l'hôtel de ville). Comparer à distance égale du centre évite de confondre l'effet du bus avec l'effet du centre, où passent la plupart des lignes fréquentes.
- **Critère pour trancher :**
  - Confirmée si les logements proches sont plus chers d'au moins 5 % dans la plupart des anneaux.
  - Nuancée si c'est le cas seulement dans une partie des anneaux.
  - Réfutée si l'écart est inférieur à 5 % ou va dans l'autre sens.
- Même si l'écart existe, il montrera un lien et pas une cause : un quartier peut être cher pour d'autres raisons que le bus.

## 2. Données retenues et justification

- **S1, DVF géolocalisées** : prix, surface et position GPS de chaque vente. On garde les 9 760 ventes d'un seul logement, moins les 10 sans coordonnées.
- **S2, GTFS du réseau TCL** : position des arrêts et horaires, pour repérer les lignes fréquentes.
- **S4, rapports de l'exploitant** : la fréquentation par ligne en 2024 sert à vérifier que les lignes avec le plus de bus sont aussi les plus utilisées.
- **Réseau qui change pendant la période des ventes :** le réseau a été restructuré en septembre 2022, en 2023-2024 et en septembre 2025 (S4). Entre octobre 2024 et novembre 2026, seuls 7 arrêts sur 529 ont disparu ou bougé de plus de 100 m (S2). On utilise le réseau actuel et on écarte les ventes situées près de ces 7 arrêts. Avant octobre 2024, on ne peut pas vérifier les arrêts, faute d'archives : c'est une limite qu'on signalera.

## 3. Visualisations envisagées et choix retenu

| Visualisation | Pour | Contre |
|---|---|---|
| Nuage de points : nombre de passages à l'arrêt le plus proche / prix au m² | Montre toutes les données | Mélange l'effet du centre et l'effet du bus, difficile à lire |
| Carte des ventes colorées par prix, avec les lignes fréquentes | Montre où sont les ventes chères et les lignes | On ne peut pas lire un écart de prix sur une carte |
| Barres groupées : prix médian « proche » / « pas proche », par anneau de distance au centre | Compare à distance égale du centre, se lit directement | Demande d'expliquer les anneaux |

**Choix retenu :** les barres groupées par anneau, avec le nombre de ventes sous chaque barre. Une petite carte à côté montre les lignes fréquentes et les anneaux, pour expliquer la méthode. Interaction : changer le rayon « proche » (200, 300 ou 500 m), pour voir si le résultat tient.

## 4. Pronostic (verdict pressenti, confiance, ce qui ferait changer d'avis)

- **Verdict pressenti :** nuancée ou réfutée. Les lignes fréquentes passent surtout dans le centre, où l'on vend surtout des appartements, souvent moins chers au m² que les maisons des quartiers résidentiels. À distance égale du centre, on s'attend à un écart faible.
- **Confiance :** faible. Le résultat dépend beaucoup des seuils choisis (fréquence, distance).
- **Ce qui ferait changer d'avis :** un écart de prix net en faveur des logements proches, dans la plupart des anneaux.

## 5. Choix techniques (stack, librairies, justification)

- **Préparation des données :** script Python avec les modules standard (`csv`, `math`). Il compte les passages par ligne et par heure, puis calcule la distance de chaque vente à l'arrêt fréquent le plus proche. Le volume (environ 10 000 ventes et 1 100 arrêts) ne demande pas d'outil plus lourd.
- **Visualisation :** D3.js pour les barres groupées et la carte en SVG, avec l'interaction sur le rayon.

## 6. Après exécution : pronostic vs résultats

À remplir après exécution.

## Entrées

### T2-001 — 2026-12-08 15:10 — Cadrage de la thèse
- **Décision :** une ligne fréquente passe au moins toutes les 15 minutes entre 7 h et 19 h en semaine scolaire ; « proche » veut dire à moins de 300 m d'un de ses arrêts ; on compare les prix médians au m² à distance égale du centre-ville, séparément pour les maisons et les appartements.
- **Alternatives écartées :** comparer toutes les ventes sans tenir compte du centre (on mesurerait l'effet du centre et pas celui du bus) ; un rayon de 500 m (trop large en ville, presque tout Limoges serait « proche ») ; classer les arrêts par nombre de passages sans seuil (la thèse parle de lignes fréquentes, pas d'arrêts).
- **Raison :** ces seuils sont courants pour définir une ligne fréquente et une distance à pied acceptable, et la comparaison par anneau est le moyen le plus simple de séparer l'effet du bus de l'effet du centre.

### T2-002 — 2026-12-08 15:10 — Réseau qui change pendant la période des ventes
- **Décision :** utiliser le réseau de novembre 2026 pour toutes les ventes de 2021 à 2026, en écartant les ventes proches des 7 arrêts qui ont disparu ou bougé depuis octobre 2024.
- **Alternatives écartées :** garder seulement les ventes faites depuis la restructuration de septembre 2025 (il ne resterait qu'une dizaine de mois de ventes, trop peu pour comparer par anneau et par type).
- **Raison :** très peu d'arrêts ont changé, et les lignes principales du centre existent toujours. Écarter ces quelques arrêts garde presque toutes les ventes.

### T2-003 — 2026-12-08 15:45 — Modification du plan : maisons et appartements confondus
- **Décision :** comparer un seul prix médian au m², maisons et appartements confondus, au lieu de deux comparaisons séparées.
- **Alternatives écartées :** garder la comparaison séparée par type de logement (prévue en T2-001).
- **Raison :** l'équipe ne distingue pas maisons et appartements dans l'analyse.
