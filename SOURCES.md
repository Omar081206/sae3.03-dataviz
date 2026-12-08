# Fiches sources

Trois sources couvrent les quatre thèses traitées (T1, T2, T3, T5). Toutes sont des données brutes, gratuites et téléchargeables sans clé d'accès.

| Code | Source | Producteur | Thèses |
|---|---|---|---|
| S1 | Ventes immobilières géolocalisées (DVF) | DGFiP | T1, T2 |
| S2 | Horaires théoriques du réseau de bus TCL (GTFS) | Nouvelle-Aquitaine Mobilités | T2, T3, T5 |
| S3 | Calendrier scolaire de Limoges | Ministère de l'Éducation nationale | T5 |

---

## S1 — Ventes immobilières géolocalisées (DVF)

### Thèse(s) concernée(s)

- **T1** « Les prix des logements baissent à Limoges. »
  Usage : évolution du prix au m² des logements vendus.
- **T2** « À Limoges, un logement proche d'une ligne de bus fréquente se vend plus cher. »
  Usage : prix au m² selon la distance aux arrêts des lignes fréquentes (S2), grâce aux coordonnées de chaque vente.

### Producteur et lien

- **Producteur :** Direction générale des Finances publiques (DGFiP), à partir des actes de vente enregistrés par les notaires. Mise en forme et géolocalisation par Etalab.
- **Lien :** <https://www.data.gouv.fr/datasets/demandes-de-valeurs-foncieres-geolocalisees>
- **Version :** 20/10/2026, téléchargée le 07/12/2026.

### Couverture

- **Lieu :** toutes les ventes immobilières de Limoges (code commune 87085).
- **Période :** du 01/07/2021 au 30/06/2026, soit 5 ans. 2021 et 2026 ne comptent qu'un semestre chacune.

### Granularité

- Une ligne par bien d'une vente : une vente qui comprend un appartement et une cave occupe 2 lignes avec le même identifiant.
- Date au jour près.
- Position GPS du centre de la parcelle.

Le fichier compte 40 colonnes. Nous en utilisons 8 :

| Colonne | Contenu |
|---|---|
| `id_mutation` | Identifiant de la vente |
| `date_mutation` | Date de la vente |
| `nature_mutation` | Vente, adjudication, échange… |
| `valeur_fonciere` | Prix total en € |
| `surface_reelle_bati` | Surface en m² |
| `type_local` | Sert uniquement à garder les maisons et appartements, et à écarter dépendances et locaux commerciaux |
| `longitude`, `latitude` | Position de la vente |

### Format et accès

- Fichiers CSV, un par année, téléchargeables pour la France entière ou pour la seule commune de Limoges.
- Limoges sur 5 ans : 34 599 lignes, soit 13 455 ventes.
- Après nettoyage : 9 760 ventes d'un seul logement (maison ou appartement).

### Licence

Licence Ouverte 2.0 : réutilisation libre, à condition de citer « DGFiP, Demandes de valeurs foncières géolocalisées, Etalab, octobre 2026 ».

### Limites repérées

- Pas de données avant juillet 2021.
- Une vente de plusieurs logements n'a qu'un prix global, donc pas de prix au m² par logement : ces ventes sont écartées.
- Rien sur l'état du bien, son étage ou son étiquette énergie.
- Les ventes apparaissent avec environ 6 mois de retard.
- 10 ventes de logement n'ont pas de coordonnées et ne peuvent pas servir pour T2.

### Pourquoi celle-ci

- C'est la seule source qui recense toutes les ventes avec leur prix et leur position.
- Le fichier DVF d'origine de la DGFiP n'a pas de coordonnées.
- Les indices des notaires et de l'INSEE ne donnent ni le détail par vente ni de chiffre pour Limoges seule.

---

## S2 — Horaires théoriques du réseau de bus TCL (GTFS)

### Thèse(s) concernée(s)

- **T2** « À Limoges, un logement proche d'une ligne de bus fréquente se vend plus cher. »
  Usage : repérer les arrêts desservis par des lignes fréquentes.
- **T3** « Le réseau de bus de Limoges concentre son offre dans le centre-ville. »
  Usage : compter les passages de bus selon la distance au centre-ville.
- **T5** « L'offre de bus à Limoges baisse fortement pendant les vacances scolaires. »
  Usage : comparer le nombre de passages les jours de vacances et les jours d'école, de septembre 2025 à septembre 2026.

### Producteur et lien

- **Producteur :** Nouvelle-Aquitaine Mobilités, pour Limoges Métropole (réseau TCL, exploité par la STCL).
- **Archivage :** chaque version publiée est archivée par transport.data.gouv.fr, le portail national des données de transport.
- **Lien (liste des versions) :** <https://transport.data.gouv.fr/datasets/211/resources_history_csv>
- **Téléchargé le :** 07/12/2026.

### Couverture

- **Lieu :** tout le réseau de Limoges Métropole, y compris les communes voisines.
- **Période :** 77 versions publiées entre le 03/10/2024 et le 20/11/2026.
- Chaque version couvre quelques mois de service : la dernière va du 17/11/2026 au 13/06/2027.

### Granularité

Chaque passage de chaque bus à chaque arrêt, à la minute, pour chaque jour de service. Une version contient 8 tables. Nous en utilisons 6 :

| Table | Contenu |
|---|---|
| `routes` | Les lignes : numéro, nom |
| `stops` | Les arrêts : nom, latitude, longitude |
| `trips` | Les courses : ligne, sens, jours de circulation |
| `stop_times` | L'heure de passage de chaque course à chaque arrêt |
| `calendar`, `calendar_dates` | Les jours où chaque course circule, avec les exceptions comme les jours fériés |

Dernière version : 46 lignes, 1 649 arrêts, 12 452 courses, 314 775 passages.

### Format et accès

- Format standard international GTFS : un ZIP de fichiers CSV par version (2,6 Mo compressé, 52 Mo décompressé).
- La liste des versions est un CSV : chaque ligne donne la date de publication et le lien de téléchargement (colonne `permanent_url`).
- Les lignes `resource_id` = 82348 sont au format GTFS.
- Les lignes 82349 contiennent les mêmes données dans un autre format (NeTEx, XML) et ne sont pas utilisées.

### Licence

ODbL (Open Database License).

### Limites repérées

- Ce sont les horaires **prévus** : pas de retards, pas de bus supprimés, pas de nombre de voyageurs.
- Pour un jour donné, il faut utiliser la dernière version publiée avant ce jour.

### Pourquoi celle-ci

- C'est la seule source officielle et lisible par un programme des horaires du réseau.
- C'est la seule qui garde les horaires des mois passés (nécessaires pour T5).
- Les fiches horaires du site TCL sont des PDF, sans historique.

---

## S3 — Calendrier scolaire de Limoges

### Thèse(s) concernée(s)

- **T5** « L'offre de bus à Limoges baisse fortement pendant les vacances scolaires. »
  Usage : classer chaque jour de septembre 2025 à septembre 2026 en jour de vacances ou jour d'école.

### Producteur et lien

- **Producteur :** ministère de l'Éducation nationale.
- **Lien (export limité à Limoges) :** <https://data.education.gouv.fr/api/explore/v2.1/catalog/datasets/fr-en-calendrier-scolaire/exports/csv?where=location%3D%22Limoges%22>
- **Téléchargé le :** 07/12/2026.

### Couverture

- **Lieu :** académie de Limoges (zone A).
- **Période :** années scolaires 2017-2018 à 2027-2028.

Vacances 2025-2026 (la date de fin est celle de la reprise des cours) :

| Vacances | Début | Fin |
|---|---|---|
| Toussaint | 18/10/2025 | 03/11/2025 |
| Noël | 20/12/2025 | 05/01/2026 |
| Hiver | 07/02/2026 | 23/02/2026 |
| Printemps | 04/04/2026 | 20/04/2026 |
| Pont de l'Ascension | 14/05/2026 | 18/05/2026 |
| Été | 04/07/2026 | — |

### Granularité

Une ligne par période de vacances. Le fichier compte 7 colonnes. Nous en utilisons 4 :

| Colonne | Contenu |
|---|---|
| `description` | Nom des vacances |
| `population` | Élèves ou enseignants |
| `start_date`, `end_date` | Début et fin |

### Format et accès

Un CSV (séparateur `;`) de 75 lignes.

### Licence

Licence Ouverte 2.0 : réutilisation libre en citant le ministère de l'Éducation nationale.

### Limites repérées

- Les dates sont en heure universelle (UTC) : `2025-10-17T22:00:00+00:00` correspond au samedi 18/10/2025 à 0 h, heure de Paris. Il faut les convertir avant de les comparer aux horaires de bus.
- Les vacances d'été apparaissent deux fois, une ligne pour les élèves et une pour les enseignants : on garde la ligne des élèves.

### Pourquoi celle-ci

C'est le calendrier officiel publié par le ministère, déjà filtrable sur Limoges.
