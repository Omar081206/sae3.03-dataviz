# Fiches sources

Quatre sources couvrent les quatre thèses traitées (T1, T2, T3, T5). Toutes sont gratuites et téléchargeables sans clé d'accès. S1, S2 et S3 sont des données brutes ; S4 est un rapport en PDF qui sert de contexte.

| Code | Source | Producteur | Thèses |
|---|---|---|---|
| S1 | Ventes immobilières géolocalisées (DVF) | DGFiP | T1, T2 |
| S2 | Horaires théoriques du réseau de bus TCL (GTFS) | Nouvelle-Aquitaine Mobilités | T2, T3, T5 |
| S3 | Calendrier scolaire de Limoges | Ministère de l'Éducation nationale | T5 |
| S4 | Rapports annuels de l'exploitant du réseau TCL | STCLM, publiés par Limoges Métropole | T2, T5 (contexte) |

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
  Définition du centre-ville : la zone à moins de 1 km de l'hôtel de ville (place Léon-Betoulle, latitude 45,8271, longitude 1,2594, d'après la Base Adresse Nationale). Ce cercle couvre à peu près l'intérieur des boulevards. On prend l'hôtel de ville et non la place Winston-Churchill, où se croisent la plupart des lignes de bus, pour ne pas choisir un centre qui favorise d'avance la thèse.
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
- **Période de T5 vérifiée :** les 17 versions publiées entre le 23/07/2025 et le 21/09/2026 couvrent chaque jour du 01/09/2025 au 06/09/2026, sans trou. Seul le 1er mai 2026 n'a aucun bus, ce qui correspond à un jour sans service.

### Granularité

Chaque passage de chaque bus à chaque arrêt, à la minute, pour chaque jour de service. Une version contient 8 tables. Nous en utilisons 6 :

| Table | Contenu |
|---|---|
| `routes` | Les lignes : numéro, nom |
| `stops` | Les arrêts : nom, latitude, longitude |
| `trips` | Les courses : ligne, sens, jours de circulation |
| `stop_times` | L'heure de passage de chaque course à chaque arrêt |
| `calendar`, `calendar_dates` | Les jours où chaque course circule, avec les exceptions comme les jours fériés |

Dernière version : 47 lignes, 1 649 arrêts, 12 452 courses, 314 775 passages.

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
- Les archives ne remontent qu'au 03/10/2024 : on ne peut pas voir les horaires plus anciens.

#### Vérifications faites sur les archives

Le réseau a été restructuré plusieurs fois depuis 2020 (dates dans la fiche S4). En comparant les versions archivées :

- **T5 :** la période du 01/09/2025 au 06/09/2026 commence juste après la dernière restructuration (septembre 2025), donc tout se passe sur le même réseau. En semaine de période scolaire, l'offre reste stable toute l'année (2 109 courses par jour en septembre 2025, 2 128 en mai 2026). Seuls changements : l'ajout de la ligne AERO en mars 2026 et une légère baisse à partir de mi-juin 2026 (2 016 courses par jour). On commence bien le 01/09/2025 : avant, c'était l'ancien réseau.
- **T2 :** les ventes DVF (mi-2021 à mi-2026) couvrent trois restructurations. Entre octobre 2024 et novembre 2026, seuls 7 arrêts sur 529 ont disparu ou bougé de plus de 100 m, et les lignes principales du centre (trolleybus 1 à 6, lignes 8 et 10) existent toujours. Avant octobre 2024, on ne peut pas vérifier, faute d'archives.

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

---

## S4 — Rapports annuels de l'exploitant du réseau TCL (STCLM)

### Thèse(s) concernée(s)

- **T5** « L'offre de bus à Limoges baisse fortement pendant les vacances scolaires. »
  Usage : dater la dernière restructuration du réseau, pour vérifier que la période étudiée (septembre 2025 à septembre 2026) se passe sur un seul et même réseau.
- **T2** « À Limoges, un logement proche d'une ligne de bus fréquente se vend plus cher. »
  Usage : dater les restructurations pendant la période des ventes DVF (mi-2021 à mi-2026), et vérifier avec la fréquentation par ligne que les lignes avec le plus de bus sont aussi les plus utilisées.

### Producteur et lien

- **Producteur :** Société des transports en commun de Limoges Métropole (STCLM), qui exploite le réseau TCL. Chaque année, elle doit remettre ce rapport à Limoges Métropole, qui organise le réseau et le publie.
- **Liens :**
  - Rapport 2025 (le plus récent, publié en juillet 2026) : <https://www.limoges-metropole.fr/fileadmin/0-PAGE_ACCUEIL/7-Publications/2026/Rapports_d_activit%C3%A9s_2025/20260709_RapportAnnuel_STCL.pdf>
  - Rapport 2023 : <https://www.limoges-metropole.fr/fileadmin/0-PAGE_ACCUEIL/7-Publications/2024/2024_DACC/Compte_rendu_activit%C3%A9_2023_STCLM.pdf>
  - Rapport 2022 : <https://www.limoges-metropole.fr/fileadmin/0-PAGE_ACCUEIL/7-Publications/2023/20230706_ComptesRendusDAAC/Rapport_annuel_2022_STCLM.pdf>
- **Téléchargés le :** 08/12/2026.

### Couverture

- **Lieu :** tout le réseau TCL de Limoges Métropole.
- **Période :** restructurations de 2022 à 2025 ; fréquentation par ligne pour 2024.
- **Trou :** pas de rapport 2024 en ligne. La fréquentation 2024 vient du rapport 2025, qui compare 2024 et 2025.

Restructurations pendant nos périodes d'étude :

| Date | Changement | Source |
|---|---|---|
| Septembre 2022 | Phase 2 | Rapport 2022 |
| Septembre 2023 et janvier 2024 | Phase 3 (Limoges et Panazol, puis Le Palais, Feytiat, Boisseuil, Saint-Just) | Rapport 2023 |
| Septembre 2025 | Phase 4 : lignes 14, 21, 22 et 44 supprimées ; lignes 15, 32, R2, 45, N1 et N2 créées | Rapport 2025 |

Lignes les plus fréquentées en 2024 : ligne 10 (2,2 millions de voyages), trolleybus 4 (1,5 million) et 5 (1,4 million).

### Granularité

- Fréquentation : un chiffre par an et par ligne.
- Restructurations : datées au mois près.

Chaque rapport compte 220 à 300 pages. Nous en utilisons 4 passages :

| Rapport | Page du PDF | Contenu |
|---|---|---|
| 2022 | 32 | Phase 2 de la restructuration, à la rentrée 2022 |
| 2023 | 30 | Phase 3 : partie 1 en septembre 2023, partie 2 en janvier 2024 |
| 2025 | 31 | Nombre de voyages par ligne, 2024 et 2025 |
| 2025 | 56 | Phase 4 : lignes supprimées et créées à la rentrée 2025 |

### Format et accès

- Un PDF par année, de 5 à 11 Mo, téléchargeable sans clé d'accès.
- Les chiffres sont dans des tableaux à recopier à la main : ce ne sont pas des données lisibles par un programme.

### Licence

Document public publié par Limoges Métropole, sans licence ouverte explicite. Les informations publiques peuvent être réutilisées en citant la source et la date : « STCLM, Rapport annuel du délégataire 2025, Limoges Métropole, juillet 2026 ».

### Limites repérées

- Le rapport est écrit par l'exploitant, qui rend compte de son propre travail : il n'est pas totalement neutre. Les chiffres sont toutefois contrôlés par Limoges Métropole.
- La fréquentation 2025 n'est pas utilisable : le nouveau système de validation des tickets a mal fonctionné (jusqu'à 40 % de validations non enregistrées) et les voyages gratuits du week-end ne sont plus comptés depuis juillet 2025. L'année fiable la plus récente est 2024.
- Aucun chiffre par mois ni par période de vacances : on ne peut pas mesurer la fréquentation pendant les vacances. Pour T5, ce n'est pas bloquant, car la thèse porte sur l'offre (le nombre de bus) et pas sur le nombre de voyageurs.

### Pourquoi celle-ci

- C'est la seule source publique sur la fréquentation du réseau TCL et sur les dates de ses restructurations.
- Le GTFS (S2) ne donne pas le nombre de voyageurs, et ses archives ne remontent qu'à octobre 2024.
