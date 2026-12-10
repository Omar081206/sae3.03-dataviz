# Thèse 5 — L'offre de bus à Limoges baisse fortement pendant les vacances scolaires

> « L'offre de bus à Limoges baisse fortement pendant les vacances scolaires. »

Statut : traitée

## 1. Cadrage (espace, temps, critères pour trancher)

- **Espace :** tout le réseau TCL de Limoges Métropole.
- **Temps :** du 01/09/2025 au 31/08/2026, soit exactement l'année scolaire 2025-2026 avec toutes ses vacances. La période commence juste après la restructuration du réseau de septembre 2025, donc tout se passe sur le même réseau ; seuls changements : la fin des lignes 14, 21 et 22 en octobre 2025 et l'ajout de la ligne AERO en mars 2026 (voir [SOURCES.md](../SOURCES.md), fiches S2 et S4).
- **Ce qu'on mesure :** le nombre de courses de bus (un bus qui fait un trajet d'un bout à l'autre de sa ligne) prévues chaque jour.
- **Jours comparés :** uniquement les jours de semaine (lundi à vendredi), sans les jours fériés (repérés dans S2 : ils ont l'offre d'un dimanche, voir SOURCES.md). Le samedi et le dimanche ont leurs propres horaires toute l'année, les mélanger fausserait la comparaison. Le vendredi du pont de l'Ascension (15/05/2026, présent dans S3) est exclu de la période scolaire et traité à part (horaires de vacances). Le lundi 31/08/2026 est dans les vacances d'été selon S3, mais le réseau TCL y reprend déjà les horaires scolaires (pré-rentrée des enseignants) : comme le 15/05/2026, il est exclu des moyennes et traité à part.
- **Critère pour trancher :** on compare la moyenne des courses par jour de semaine pendant chaque grande période de vacances (Toussaint, Noël, hiver, printemps, été) à la moyenne en période scolaire.
  - Confirmée si l'offre baisse d'au moins 25 % pendant toutes les grandes périodes de vacances.
  - Nuancée si l'offre baisse d'au moins 10 % sur au moins une période de vacances, sans atteindre 25 % partout (par exemple baisse ≥ 25 % en été seulement, ou baisse comprise entre 10 % et 24 %).
  - Réfutée si la baisse est inférieure à 10 % (ou absente) sur toutes les périodes de vacances.
- Le seuil de 25 % traduit « fortement » : une baisse d'un quart, c'est un bus sur quatre en moins, ce qu'un usager remarque.

## 2. Données retenues et justification

- **S2, GTFS du réseau TCL, versions archivées** : les horaires prévus pour chaque jour de la période. Pour chaque jour, on prend la dernière version publiée avant ce jour. Les 13 versions publiées entre le 27/08/2025 et le 17/08/2026 couvrent tous les jours, sans trou.
- **S3, calendrier scolaire** : pour classer chaque jour en vacances ou en période scolaire (zone A, académie de Limoges).
- **S4, rapports de l'exploitant** : pour dater la restructuration de septembre 2025 et vérifier que la période est stable.
- On mesure l'offre (le nombre de bus) et pas la fréquentation : c'est ce que dit la thèse, et il n'existe aucun chiffre de fréquentation par mois ou par période de vacances (S4).

## 3. Visualisations envisagées et choix retenu

| Visualisation | Pour | Contre |
|---|---|---|
| Courbe du nombre de courses jour par jour sur l'année, vacances surlignées | Montre toute l'année d'un coup, les baisses se voient | Les week-ends et jours fériés font des creux qui brouillent la lecture |
| Barres : moyenne des courses par jour de semaine, période scolaire contre chaque vacance | Donne un chiffre précis par période, tranche directement | Cache les variations à l'intérieur d'une période |
| Calendrier (une case par jour, couleur selon le nombre de courses) | Se lit comme un agenda | Difficile de comparer des valeurs précises par la couleur |

**Choix retenu :** la courbe jour par jour, limitée aux jours de semaine, avec les vacances surlignées, et les barres par période juste en dessous pour donner les chiffres. L'axe des courses part de 0. Interaction : afficher aussi les samedis et les dimanches, et survoler un jour pour voir sa date et son nombre de courses.

## 4. Pronostic (verdict pressenti, confiance, ce qui ferait changer d'avis)

- **Verdict pressenti :** nuancée. Les réseaux urbains réduisent en général leur offre pendant les vacances, surtout en été, quand les lignes scolaires ne circulent plus. Pendant les petites vacances, la baisse devrait être plus faible.
- **Confiance :** forte pour la baisse en été, moyenne pour les petites vacances.
- **Ce qui ferait changer d'avis :** une baisse d'au moins 25 % pendant toutes les vacances (thèse confirmée), ou une offre identique toute l'année (thèse réfutée).
- **Attention :** en vérifiant que les archives couvraient bien la période (SOURCES.md), on a déjà compté les courses jour par jour. Ce pronostic n'est donc pas fait à l'aveugle.

## 5. Choix techniques (stack, librairies, justification)

- **Préparation des données :** script Python avec les modules standard (`csv`, `datetime`). Pour chaque jour, il lit le calendrier de la bonne version du GTFS, compte les courses et ajoute le type de jour (vacances ou période scolaire, férié ou non). Le résultat tient dans un petit fichier CSV de 365 lignes, une par jour.
- **Visualisation :** D3.js pour la courbe et les barres, avec l'interaction sur les jours affichés et le survol.

## 6. Après exécution : pronostic vs résultats

À remplir après exécution.

## Entrées

### T5-001 — 2026-12-08 15:10 — Cadrage de la thèse
- **Décision :** comparer le nombre moyen de courses par jour de semaine pendant chaque période de vacances à celui de la période scolaire, du 01/09/2025 au 06/09/2026 ; « fortement » veut dire une baisse d'au moins 25 %.
- **Alternatives écartées :** compter tous les jours, week-ends compris (leurs horaires sont différents toute l'année) ; une période à cheval sur la restructuration de septembre 2025 (on comparerait deux réseaux différents) ; mesurer la fréquentation (aucun chiffre par période de vacances n'existe).
- **Raison :** une année scolaire complète contient toutes les vacances une fois, sur un réseau stable, et les jours de semaine sont les seuls comparables entre période scolaire et vacances.

### T5-002 — 2026-12-09 15:24 — Modification du plan : fin de la période au 31/08/2026
- **Décision :** arrêter la période au 31/08/2026 au lieu du 06/09/2026 (remplace la fin de période de T5-001).
- **Alternatives écartées :** garder le 06/09/2026 (les jours du 01 au 06/09/2026 sont déjà la rentrée 2026-2027, et ils dépendent de la version du 02/09/2026, qui n'a pas de fichier `calendar_dates` pour les exceptions).
- **Raison :** la période correspond exactement à l'année scolaire 2025-2026, et elle n'utilise que des versions complètes du GTFS (13 versions, du 27/08/2025 au 17/08/2026).

### T5-003 — 2026-12-10 09:42 — Précision des critères de verdict, du pont de l'Ascension et du 31/08/2026
- **Décision :** couvrir tous les cas possibles dans les critères de verdict (notamment les baisses entre 10 % et 24 % ou limitées à certaines périodes), exclure le vendredi du pont de l'Ascension (15/05/2026) de la moyenne scolaire pour le traiter à part, et signaler la reprise anticipée des horaires scolaires TCL dès le lundi 31/08/2026.
- **Alternatives écartées :** laisser le pont de l'Ascension dans la période scolaire (cela tirerait sa moyenne vers le bas) ; laisser un trou entre 10 % et 25 % dans les critères de verdict.
- **Raison :** aligner exactement T5 sur le calendrier S3 et garantir que les trois verdicts possibles couvrent tous les résultats observables.

### T5-004 — 2026-12-10 11:25 — Lundi 31/08/2026 et jours fériés
- **Décision :** exclure le lundi 31/08/2026 des moyennes et le traiter à part, comme le vendredi 15/05/2026 (remplace le classement en vacances d'été de T5-003). Un jour de semaine est férié quand il a l'offre d'un dimanche dans S2.
- **Alternatives écartées :** garder le 31/08/2026 dans les vacances d'été (il a l'offre d'un jour d'école, ce qui ferait monter la moyenne de l'été) ; le classer en période scolaire (S3 le place dans les vacances) ; ajouter une liste officielle des jours fériés (écartée en D-003).
- **Raison :** les deux jours où S3 et les horaires TCL ne disent pas la même chose sont traités de la même façon, et les jours fériés se repèrent sans source en plus.
