# Thèse 3 — Le réseau de bus de Limoges concentre son offre dans le centre-ville

> « Le réseau de bus de Limoges concentre son offre dans le centre-ville. »

Statut : traitée

## 1. Cadrage (espace, temps, critères pour trancher)

- **Espace :** tout le réseau TCL de Limoges Métropole.
- **Centre-ville :** la zone à moins de 1 km de l'hôtel de ville (place Léon-Betoulle), qui englobe l'hypercentre tout en débordant au sud de la Vienne car l'hôtel de ville est au bord sud des boulevards (voir [SOURCES.md](../SOURCES.md), fiche S2). On prend l'hôtel de ville et non la place Winston-Churchill, où se croisent la plupart des lignes, pour ne pas choisir un centre qui favorise d'avance la thèse.
- **Temps :** le mardi 24/11/2026, un jour ordinaire de semaine en période scolaire, dans la version des horaires publiée le 20/11/2026.
- **Ce qu'on mesure :** le nombre de passages de bus à chaque arrêt dans la journée (bus où l'on peut monter). Un arrêt est une zone d'arrêt au sens de l'usager (533 dans le réseau actuel) : on additionne les passages de ses quais (voir SOURCES.md, fiche S2). Les arrêts sont regroupés par anneau de distance à l'hôtel de ville : 0-1 km, 1-2 km, 2-3 km, 3-5 km, plus de 5 km.
- **Critère pour trancher :**
  - Confirmée si le centre-ville a au moins le double de passages par arrêt que le reste du réseau, et si le nombre de passages par arrêt baisse d'un anneau au suivant.
  - Nuancée si le centre a plus de passages par arrêt que le reste, mais moins du double, ou si un anneau plus éloigné a autant ou plus de passages par arrêt que l'anneau précédent.
  - Réfutée si le centre n'a pas plus de passages par arrêt que le reste.

## 2. Données retenues et justification

- **S2, GTFS du réseau TCL** : position de chaque arrêt et heure de chaque passage. C'est la seule source qui donne l'offre de bus arrêt par arrêt.
- On compte par arrêt et non par ligne, car la thèse parle de l'endroit où se trouve l'offre.
- On compte les passages par arrêt plutôt que le total par anneau : un anneau plus grand contient forcément plus d'arrêts, et le total serait plus élevé sans que l'offre y soit plus concentrée.
- Pas de données de population (contours IRIS, INSEE) : la thèse porte sur la répartition de l'offre, pas sur son adéquation aux habitants (décision D-003).

## 3. Visualisations envisagées et choix retenu

| Visualisation | Pour | Contre |
|---|---|---|
| Carte des arrêts, cercles proportionnels au nombre de passages, avec le cercle de 1 km | Montre où est l'offre, se comprend tout de suite | Les cercles se superposent dans le centre, difficile de comparer des chiffres |
| Barres : passages moyens par arrêt selon l'anneau de distance | Donne un chiffre précis par anneau, tranche directement | Ne montre pas la géographie |
| Carte de chaleur | Visuellement forte | Dépend beaucoup du réglage du lissage, peu lisible en chiffres |

**Choix retenu :** la carte des arrêts et les barres par anneau, côte à côte. La carte montre où est l'offre, les barres donnent les chiffres pour trancher. Interaction : un curseur pour changer le rayon du centre-ville (1, 1,5 ou 2 km) — qui déplace le cercle du centre-ville sur la carte et recalcule la comparaison centre / reste du réseau, les anneaux des barres restant fixes — pour vérifier que la conclusion ne dépend pas de la limite choisie, et le survol d'un arrêt pour voir son nom et son nombre de passages.

## 4. Pronostic (verdict pressenti, confiance, ce qui ferait changer d'avis)

- **Verdict pressenti :** confirmée. Presque toutes les lignes passent par le centre pour les correspondances (place Winston-Churchill, à environ 640 m de l'hôtel de ville).
- **Confiance :** forte.
- **Ce qui ferait changer d'avis :** des pôles hors du centre (par exemple le pôle La Bastide ou le pôle Saint-Lazare) avec autant de passages par arrêt que le centre.

## 5. Choix techniques (stack, librairies, justification)

- **Préparation des données :** script Python avec les modules standard (`csv`, `math`, `datetime`). Il lit le calendrier pour trouver les bus du jour choisi, compte les passages par arrêt et calcule la distance à l'hôtel de ville.
- **Visualisation :** D3.js pour la carte en SVG (projection des coordonnées GPS) et les barres, avec le curseur de rayon et le survol.

## 6. Après exécution : pronostic vs résultats

À remplir après exécution.

## Entrées

### T3-001 — 2026-12-08 15:10 — Cadrage de la thèse
- **Décision :** le centre-ville est la zone à moins de 1 km de l'hôtel de ville ; on compare le nombre moyen de passages par arrêt selon la distance au centre, un jour de semaine en période scolaire.
- **Alternatives écartées :** le périmètre officiel Action cœur de ville (pas disponible en fichier de données) ; un centre placé à la place Winston-Churchill (cela favoriserait la thèse d'avance) ; le total des passages par zone (les zones plus grandes ont plus d'arrêts) ; une comparaison avec la population par quartier (hors du sujet de la thèse, décision D-003).
- **Raison :** un cercle autour de l'hôtel de ville est simple à calculer et à expliquer, et le curseur de rayon permet de montrer que la conclusion ne dépend pas de cette limite.

### T3-002 — 2026-12-09 15:28 — Précision : un arrêt = une zone d'arrêt
- **Décision :** compter les passages par zone d'arrêt (533), en additionnant les passages des quais de chaque zone, et non par quai (1 116).
- **Alternatives écartées :** compter par quai (une grande zone comme la place Churchill compte de nombreux quais : chaque quai aurait peu de passages, et le centre paraîtrait moins desservi qu'il ne l'est pour un usager).
- **Raison :** l'usager attend son bus à un arrêt, pas à un quai précis. Le même mot « arrêt » désignait jusqu'ici trois chiffres différents (1 649, 1 100 et 529) : on fixe un seul sens dans tout le projet.

### T3-003 — 2026-12-10 10:45 — Anneaux fixes quand le rayon change
- **Décision :** le curseur (1, 1,5 ou 2 km) change seulement le cercle du centre-ville et la comparaison « centre / reste du réseau ». Les anneaux des barres (0-1, 1-2, 2-3, 3-5, plus de 5 km) ne bougent pas.
- **Alternatives écartées :** faire varier la limite du premier anneau (à 1,5 ou 2 km, il chevaucherait l'anneau 1-2 km).
- **Raison :** les barres gardent la même échelle, et le curseur teste seulement la limite du centre.

### T3-004 — 2026-12-10 11:25 — Verdict sans cas oublié et jour fixé
- **Décision :** « confirmée » demande au moins le double de passages par arrêt au centre et une baisse d'un anneau au suivant ; « nuancée » couvre aussi le cas où la baisse n'est pas régulière. Le jour étudié est le mardi 24/11/2026.
- **Alternatives écartées :** garder les critères de T3-001 (un centre au moins deux fois mieux servi, mais avec un anneau éloigné plus servi que le précédent, ne menait à aucun verdict) ; « un jour ordinaire » sans date (le résultat ne serait pas reproductible).
- **Raison :** chaque résultat possible mène à un seul verdict, et le calcul peut être refait à l'identique.
