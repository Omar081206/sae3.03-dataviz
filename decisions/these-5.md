# Thèse 5 — L'offre de bus à Limoges baisse fortement pendant les vacances scolaires

> « L'offre de bus à Limoges baisse fortement pendant les vacances scolaires. »

Statut : traitée

## 1. Cadrage (espace, temps, critères pour trancher)

- **Espace :** tout le réseau TCL de Limoges Métropole.
- **Temps :** du 01/09/2025 au 06/09/2026, soit une année scolaire complète avec toutes ses vacances. La période commence juste après la restructuration du réseau de septembre 2025, donc tout se passe sur le même réseau (voir [SOURCES.md](../SOURCES.md), fiches S2 et S4).
- **Ce qu'on mesure :** le nombre de courses de bus (un bus qui fait un trajet d'un bout à l'autre de sa ligne) prévues chaque jour.
- **Jours comparés :** uniquement les jours de semaine (lundi à vendredi), sans les jours fériés. Le samedi et le dimanche ont leurs propres horaires toute l'année, les mélanger fausserait la comparaison.
- **Critère pour trancher :** on compare la moyenne des courses par jour de semaine pendant chaque période de vacances (Toussaint, Noël, hiver, printemps, été) à la moyenne en période scolaire.
  - Confirmée si l'offre baisse d'au moins 25 % pendant toutes les vacances.
  - Nuancée si elle baisse pendant toutes les vacances, mais d'au moins 25 % seulement pour certaines.
  - Réfutée si la baisse est inférieure à 10 % ou absente.
- Le seuil de 25 % traduit « fortement » : une baisse d'un quart, c'est un bus sur quatre en moins, ce qu'un usager remarque.

## 2. Données retenues et justification

- **S2, GTFS du réseau TCL, versions archivées** : les horaires prévus pour chaque jour de la période. Pour chaque jour, on prend la dernière version publiée avant ce jour. Les 17 versions publiées entre juillet 2025 et septembre 2026 couvrent tous les jours, sans trou.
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

- **Préparation des données :** script Python avec les modules standard (`csv`, `datetime`). Pour chaque jour, il lit le calendrier de la bonne version du GTFS, compte les courses et ajoute le type de jour (vacances ou période scolaire, férié ou non). Le résultat tient dans un petit fichier CSV d'environ 370 lignes.
- **Visualisation :** D3.js pour la courbe et les barres, avec l'interaction sur les jours affichés et le survol.

## 6. Après exécution : pronostic vs résultats

À remplir après exécution.

## Entrées

### T5-001 — 2026-12-08 15:10 — Cadrage de la thèse
- **Décision :** comparer le nombre moyen de courses par jour de semaine pendant chaque période de vacances à celui de la période scolaire, du 01/09/2025 au 06/09/2026 ; « fortement » veut dire une baisse d'au moins 25 %.
- **Alternatives écartées :** compter tous les jours, week-ends compris (leurs horaires sont différents toute l'année) ; une période à cheval sur la restructuration de septembre 2025 (on comparerait deux réseaux différents) ; mesurer la fréquentation (aucun chiffre par période de vacances n'existe).
- **Raison :** une année scolaire complète contient toutes les vacances une fois, sur un réseau stable, et les jours de semaine sont les seuls comparables entre période scolaire et vacances.
