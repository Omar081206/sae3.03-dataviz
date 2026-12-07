# Fiches sources

_Liens vérifiés le 2026-12-07 : tous répondent et renvoient des données brutes (fichiers à manipuler nous-mêmes), aucune visualisation toute faite._

Thèses couvertes par ces sources : T1, T2, T3, T5. Choix des sources consigné dans [decisions/DECISIONS.md](decisions/DECISIONS.md) (D-003).

## Nos critères de choix

Une source n'est retenue que si elle est :
1. **Professionnelle** : publiée par un organisme officiel ou expert du domaine.
2. **Impartiale** : sans intérêt commercial ni parti pris sur la réponse.
3. **Récente** : le dernier millésime disponible, couvrant la période étudiée.

Chaque fiche ci-dessous suit le modèle du sujet (8 rubriques) et se termine par la vérification de ces 3 critères.

## Index

| Code | Source | Producteur | Format | Thèses |
|---|---|---|---|---|
| S1 | Ventes immobilières géolocalisées (DVF) | DGFiP / Etalab | CSV | T1, T2 |
| S2 | Horaires du réseau TCL (actuels et archives) | Nouvelle-Aquitaine Mobilités / transport.data.gouv.fr | GTFS (CSV) | T2, T3, T5 |
| S3 | Calendrier scolaire zone A | Éducation nationale | CSV | T5 |

---

## S1 — Demandes de valeurs foncières géolocalisées (DVF)

| Rubrique | Contenu |
|---|---|
| Thèse(s) concernée(s) | T1 (évolution des prix) ; T2 (prix selon la proximité du bus, grâce aux coordonnées de chaque vente) |
| Producteur et lien | DGFiP (données sources), mises en forme et géolocalisées par Etalab. Page : <https://www.data.gouv.fr/datasets/demandes-de-valeurs-foncieres-geolocalisees>. C'est le jeu qu'affiche <https://explore.data.gouv.fr/fr/immobilier>. Livraison du 2026-10-20. |
| Couverture | 2021-07-01 → 2026-06-30 (2021 et 2026 = un seul semestre). France hors Alsace-Moselle et Mayotte ; Limoges (INSEE 87085) couverte. Les 5 années sont recalculées à chaque livraison semestrielle et les plus anciennes en sortent. |
| Granularité | Une ligne par local ou parcelle d'une vente, à la date de l'acte (jour). Coordonnées GPS (WGS-84) au centre de la parcelle cadastrale. |
| Format et accès | CSV UTF-8 compressé, un fichier national par année (`full-AAAA.csv.gz`, ~80 Mo), sans clé. Pour Limoges : 34 599 lignes (~7 Mo). |
| Licence | Licence Ouverte 2.0. Mention : « Source : DGFiP, Demandes de valeurs foncières géolocalisées, Etalab / data.gouv.fr, livraison octobre 2026 ». |
| Limites repérées | Seulement 5 ans glissants (rien avant mi-2021). Le prix porte sur toute la vente : une vente de plusieurs biens n'a pas de prix unitaire. Pas d'état du bien, de DPE ni d'étage. Délai d'environ un semestre. Quelques ventes sans coordonnées. |
| Pourquoi celle-ci | Source officielle et exhaustive des ventes. Préférée au DVF brut de la DGFiP (format texte, sans coordonnées) et aux indices Notaires-INSEE (pas de détail par vente ni à l'échelle de Limoges). |

### Nos 3 critères

| Critère | Verdict | Justification |
|---|---|---|
| Professionnelle | Oui | Administration fiscale (DGFiP), d'après les actes notariés ; publiée par Etalab (État). |
| Impartiale | Oui | Toutes les ventes, sans sélection ni commentaire ; aucun intérêt commercial. |
| Récente | Oui | Mise à jour semestrielle ; dernière livraison 20/10/2026, ventes jusqu'au 30/06/2026. |

### Données brutes ou représentation ?

Données brutes : un fichier CSV par année, une ligne par bien vendu. explore.data.gouv.fr n'est qu'une représentation de ce même fichier.

---

## S2 — Horaires théoriques du réseau TCL (GTFS, version actuelle et archives)

| Rubrique | Contenu |
|---|---|
| Thèse(s) concernée(s) | T2 (fréquence des lignes près des logements), T3 (part des passages selon la distance au centre-ville), T5 (offre en vacances vs période scolaire, sept. 2025 → sept. 2026) |
| Producteur et lien | Nouvelle-Aquitaine Mobilités, pour Limoges Métropole (réseau TCL, exploité par la STCL). Version actuelle : <https://www.pigma.org/public/opendata/nouvelle_aquitaine_mobilites/publication/ca_limoges_metropole-aggregated-gtfs.zip>. Versions passées, archivées automatiquement par transport.data.gouv.fr (ministère chargé des Transports) : <https://transport.data.gouv.fr/datasets/211/resources_history_csv> (colonne `permanent_url`). Page : <https://transport.data.gouv.fr/datasets/arrets-horaires-et-parcours-theoriques-des-reseaux-naq-lim-nva-m-1>. |
| Couverture | Réseau de Limoges Métropole. Version actuelle : service du 2026-11-17 au 2027-06-13. Archives : 77 versions du 2024-10-03 au 2026-11-20 ; celles du 2025-08-27, 2025-12-03, 2026-04-17 et 2026-06-12 couvrent ensemble sept. 2025 → oct. 2026 (vérifié). Les horaires distinguent bien les vacances : dans la version du 2025-08-27, un mardi d'école compte 2 109 courses, un mardi des vacances de la Toussaint ou de Noël 1 741. |
| Granularité | Chaque passage de chaque bus à chaque arrêt (heure à la minute), par jour de service. Arrêts géolocalisés. |
| Format et accès | ZIP au format standard GTFS (fichiers CSV), ~2,6 Mo par version, sans clé. Version actuelle : 46 lignes, 1 649 arrêts, 12 452 courses, 314 775 passages. Dans la liste des archives, ne garder que `resource_id` 82348 (GTFS) ; 82349 est le même contenu au format NeTEx (XML). |
| Licence | ODbL avec conditions particulières : citer la source et repartager sous la même licence toute base qu'on en tire. |
| Limites repérées | Horaires **théoriques** : pas de retards, de bus supprimés ni de fréquentation. Chaque fichier ne couvre que quelques mois : pour un jour donné, prendre la version la plus récente publiée avant ce jour. Le réseau couvre aussi les communes voisines de Limoges Métropole : cela convient à T3, qui porte sur le réseau entier. |
| Pourquoi celle-ci | Format standard officiel publié par l'autorité régionale, seule source des horaires passés. Les fiches horaires PDF du site TCL ne sont pas exploitables. |

### Nos 3 critères

| Critère | Verdict | Justification |
|---|---|---|
| Professionnelle | Oui | Nouvelle-Aquitaine Mobilités (syndicat régional des transports) ; archives tenues par le point d'accès national du ministère. |
| Impartiale | Oui | Horaires officiels du réseau, copiés intégralement sans retouche. |
| Récente | Oui | Version actuelle régénérée le 2026-12-07 ; archives jusqu'au 2026-11-20. |

### Données brutes ou représentation ?

Données brutes : fichiers CSV (arrêts, lignes, courses, passages) à croiser nous-mêmes.

---

## S3 — Calendrier scolaire (zone A, Limoges)

| Rubrique | Contenu |
|---|---|
| Thèse(s) concernée(s) | T5 (distinguer jours de vacances et jours d'école) |
| Producteur et lien | Ministère de l'Éducation nationale, plateforme data.education.gouv.fr. Export filtré sur Limoges : <https://data.education.gouv.fr/api/explore/v2.1/catalog/datasets/fr-en-calendrier-scolaire/exports/csv?where=location%3D%22Limoges%22> |
| Couverture | Années scolaires 2017-2018 à 2027-2028 ; académie de Limoges, zone A. Pour 2025-2026, toutes les périodes sont présentes : Toussaint, Noël, hiver, printemps, pont de l'Ascension et été. |
| Granularité | Une ligne par période de vacances (début, fin, zone, année scolaire). |
| Format et accès | CSV (séparateur `;`), 75 lignes, 8 Ko, sans clé. |
| Licence | Licence Ouverte 2.0. |
| Limites repérées | Les dates sont en UTC (`2025-10-17T22:00:00+00:00` = samedi 18/10 à 0 h, heure de Paris) : à convertir avant de comparer. Certaines périodes apparaissent deux fois avec une date de fin décalée d'un jour (ex. été 2026 : 30/08 et 31/08) : à dédoublonner. |
| Pourquoi celle-ci | Source officielle du ministère, directement filtrable sur Limoges. |

### Nos 3 critères

| Critère | Verdict | Justification |
|---|---|---|
| Professionnelle | Oui | Ministère de l'Éducation nationale. |
| Impartiale | Oui | Dates réglementaires, sans interprétation. |
| Récente | Oui | Inclut déjà 2026-2027 et 2027-2028. |

### Données brutes ou représentation ?

Données brutes : table CSV des périodes.
