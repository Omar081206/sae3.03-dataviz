# Thèse 2 — À Limoges, un logement proche d'une ligne de bus fréquente se vend plus cher

> « À Limoges, un logement proche d'une ligne de bus fréquente se vend plus cher. »

Statut : traitée

## 1. Cadrage (espace, temps, critères pour trancher)

- **Espace :** les ventes de logements dans la commune de Limoges (code 87085). Les arrêts pris en compte sont tous ceux du réseau TCL, y compris dans les communes voisines, pour les logements situés au bord de Limoges.
- **Temps :** ventes du 01/10/2024 au 30/06/2026 (21 mois), la période où les 7 lignes fréquentes ne changent pas (S2). Réseau de bus du mardi 24/11/2026 (version publiée le 20/11/2026), un jour ordinaire de semaine en période scolaire.
- **Ligne fréquente :** une ligne qui passe au moins 4 fois par heure dans un sens (un bus toutes les 15 minutes ou moins) entre 7 h et 19 h, en semaine de période scolaire.
- **Proche :** à moins de 300 m à vol d'oiseau d'un arrêt de ligne fréquente, soit environ 4 minutes à pied.
- **Comparaison :** prix médian au m² des logements proches d'une ligne fréquente contre celui des autres logements, maisons et appartements confondus, et à distance égale du centre-ville (4 anneaux autour de l'hôtel de ville : 0-1 km, 1-2 km, 2-3 km, plus de 3 km). Regrouper au-delà de 3 km évite un anneau 4-5 km avec trop peu de ventes proches (5 ventes seulement). Comparer à distance égale du centre évite de confondre l'effet du bus avec l'effet du centre, où passent la plupart des lignes fréquentes.
- **Critère pour trancher** (sur les 4 anneaux, chacun devant compter au moins 15 ventes par groupe) :
  - Confirmée si les logements proches sont plus chers d'au moins 5 % dans au moins 3 des 4 anneaux, sans écart inverse d'au moins 5 % dans le dernier.
  - Nuancée si c'est le cas dans 1 ou 2 anneaux, ou dans 3 anneaux avec un écart inverse d'au moins 5 % dans le dernier.
  - Réfutée si aucun anneau n'atteint +5 % en faveur des logements proches.
- Même si l'écart existe, il montrera un lien et pas une cause : un quartier peut être cher pour d'autres raisons que le bus.

## 2. Données retenues et justification

- **S1, DVF géolocalisées** : prix, surface et position GPS de chaque vente. On garde les 3 251 ventes d'un seul logement faites sur la période, moins les 5 sans coordonnées, soit 3 246 ventes.
- **S2, GTFS du réseau TCL** : position des arrêts et horaires, pour repérer les lignes fréquentes.
- **S4, rapports de l'exploitant** : la fréquentation par ligne en 2024 sert à vérifier que les lignes avec le plus de bus sont aussi les plus utilisées.
- **Réseau qui change pendant la période des ventes :** les archives des horaires remontent à décembre 2021, mais le réseau a été restructuré en 2022 et en 2023-2024 (S4). Pour les ventes plus anciennes (66 % des ventes de 2021 à 2026), il faudrait comparer les ventes à plusieurs réseaux différents : ces ventes sont écartées. Sur la période retenue, il y a une restructuration (septembre 2025), mais les 7 lignes fréquentes (1, 2, 4, 5, 6, 8 et 10) sont les mêmes en octobre 2024, en septembre 2025 et en novembre 2026. À l'échelle du réseau, 6 zones d'arrêt sur 529 ont disparu, 1 a bougé de plus de 100 m et 10 ont été créées (533 zones en novembre 2026) ; sur les 7 lignes fréquentes uniquement, seuls 3 arrêts ont été perdus (C.H.U. Dupuytren, Laboratoire Départemental, Campus Marcland) et 1 ajouté (C.H.U. Dupuytren 2) (S2). On utilise le réseau actuel et on écarte uniquement les ventes situées à moins de 300 m de ces 4 arrêts modifiés des lignes fréquentes : aucune vente n'est concernée (la plus proche est à 385 m).

## 3. Visualisations envisagées et choix retenu

| Visualisation | Pour | Contre |
|---|---|---|
| Nuage de points : nombre de passages à l'arrêt le plus proche / prix au m² | Montre toutes les données | Mélange l'effet du centre et l'effet du bus, difficile à lire |
| Carte des ventes colorées par prix, avec les lignes fréquentes | Montre où sont les ventes chères et les lignes | On ne peut pas lire un écart de prix sur une carte |
| Barres groupées : prix médian « proche » / « pas proche », par anneau de distance au centre | Compare à distance égale du centre, se lit directement | Demande d'expliquer les anneaux |

**Choix retenu :** les barres groupées par anneau, avec le nombre de ventes sous chaque barre. Une petite carte à côté montre les lignes fréquentes et les anneaux, pour expliquer la méthode. Interaction : changer le rayon « proche » (200, 300 ou 500 m) comme test de sensibilité — le seuil principal pour trancher reste 300 m (T2-001), 500 m ne servant qu'à vérifier si l'écart résiste à un rayon plus large. Un anneau où un groupe compte moins de 15 ventes n'est pas comparé : à 500 m, c'est le cas de l'anneau 0-1 km, qui n'a plus aucune vente « pas proche ».

## 4. Pronostic (verdict pressenti, confiance, ce qui ferait changer d'avis)

- **Verdict pressenti :** nuancée ou réfutée. Les lignes fréquentes passent surtout dans le centre, où l'on vend surtout des appartements, souvent moins chers au m² que les maisons des quartiers résidentiels. À distance égale du centre, on s'attend à un écart faible.
- **Confiance :** faible. Le résultat dépend beaucoup des seuils choisis (fréquence, distance).
- **Ce qui ferait changer d'avis :** un écart de prix net en faveur des logements proches, dans la plupart des anneaux.

## 5. Choix techniques (stack, librairies, justification)

- **Préparation des données :** script Python avec les modules standard (`csv`, `math`). Il compte les passages par ligne et par heure, puis calcule la distance de chaque vente à l'arrêt fréquent le plus proche. Le volume (environ 3 300 ventes et 533 zones d'arrêt) ne demande pas d'outil plus lourd.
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

### T2-004 — 2026-12-09 15:24 — Modification du plan : ventes limitées à octobre 2024 - juin 2026
- **Décision :** ne garder que les ventes du 01/10/2024 au 30/06/2026 (3 284 ventes d'un seul logement), au lieu de toutes les ventes de 2021 à 2026 (remplace la période de T2-002).
- **Alternatives écartées :** garder 2021-2026 avec le réseau de novembre 2026 (pour 66 % des ventes, on appliquerait un réseau de bus de 2 à 5 ans plus tard, sans pouvoir le vérifier, et après deux restructurations) ; garder 2021-2026 et refaire le calcul sur la sous-période pour comparer (plus long, et le résultat sur 2021-2024 resterait invérifiable) ; seulement les ventes depuis septembre 2025 (trop peu de ventes, voir T2-002).
- **Raison :** c'est la seule période où l'on peut vérifier le réseau de bus au moment des ventes. Les 7 lignes fréquentes y sont identiques d'un bout à l'autre, et 3 284 ventes suffisent pour des médianes par anneau (le découpage par type de logement évoqué en T2-002 ayant été abandonné en T2-003 ; le biais possible de composition maisons/appartements sera signalé en limite).

### T2-005 — 2026-12-10 10:45 — Correction de T2-004 : archives et nombre de ventes
- **Décision :** garder la période du 01/10/2024 au 30/06/2026, avec 3 251 ventes (nettoyage de D-006). La raison de T2-004 est corrigée : les archives des horaires remontent au 02/12/2021, pas à octobre 2024.
- **Alternatives écartées :** remonter à décembre 2021 en comparant chaque vente au réseau de sa date (trois réseaux différents, avec deux restructurations, dans une même comparaison).
- **Raison :** depuis octobre 2024, les 7 lignes fréquentes sont les mêmes : toutes les ventes sont comparées au même réseau.

### T2-006 — 2026-12-10 10:49 — Anneaux fixes, seuils chiffrés et arrêts modifiés à écarter
- **Décision :** fixer 4 anneaux autour de l'hôtel de ville (0-1 km, 1-2 km, 2-3 km, plus de 3 km) avec un minimum de 15 ventes par groupe, chiffrer le critère de verdict sur ces 4 anneaux (confirmée ≥ 3/4 sans écart inverse ≥ 5 %, nuancée 1-2/4 ou 3/4 avec écart inverse, réfutée 0/4), et préciser qu'on écarte uniquement les ventes à moins de 300 m des 4 arrêts modifiés sur les 7 lignes fréquentes (3 perdus, 1 ajouté).
- **Alternatives écartées :** découper par tranches de 1 km jusqu'à 5 km et plus (l'anneau 4-5 km n'a que 5 ventes proches, trop peu pour une médiane fiable) ; laisser « la plupart des anneaux » sans chiffre ; écarter les 7 arrêts modifiés de tout le réseau (dont 3 hors lignes fréquentes, sans effet sur la distance aux lignes fréquentes).
- **Raison :** chaque anneau garde un effectif suffisant (au moins 19 ventes par groupe), les trois verdicts forment une partition sans ambiguïté comme pour T1 et T5, et le filtre sur les arrêts modifiés est exactement aligné sur les 7 lignes fréquentes.

### T2-007 — 2026-12-10 11:25 — Correction de T2-006 et précisions
- **Décision :** corriger T2-006 : sur les 7 arrêts modifiés de tout le réseau, 3 sont sur les lignes fréquentes et 4 en dehors (La Châtaigneraie, Uzurat, Pont Saint-Etienne, Les Renardières). Aucune vente n'est à moins de 300 m des 4 arrêts modifiés des lignes fréquentes : 3 246 ventes sont comparées. Le réseau est celui du mardi 24/11/2026. Un anneau où un groupe compte moins de 15 ventes n'est pas comparé, aussi dans le test à 200 ou 500 m.
- **Alternatives écartées :** retirer le test à 500 m (il reste utile dans les anneaux 1-2 km, 2-3 km et plus de 3 km).
- **Raison :** les chiffres du journal correspondent aux données, et le test de sensibilité suit la même règle d'effectif que le verdict.
