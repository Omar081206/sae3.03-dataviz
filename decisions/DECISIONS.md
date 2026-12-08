# Journal de décisions — index et décisions communes

Chaque entrée est **numérotée et horodatée** (AAAA-MM-JJ HH:MM) et écrite **avant** sa mise en œuvre.

Paquet : **Mobilités et territoire**.

## Journaux par thèse

- [Thèse 1](these-1.md) : Les prix des logements baissent à Limoges.
- [Thèse 2](these-2.md) : À Limoges, un logement proche d'une ligne de bus fréquente se vend plus cher.
- [Thèse 3](these-3.md) : Le réseau de bus de Limoges concentre son offre dans le centre-ville.
- [Thèse 4](these-4.md) : Toutes les lignes du réseau de bus de Limoges ne se valent pas.
- [Thèse 5](these-5.md) : L'offre de bus à Limoges baisse fortement pendant les vacances scolaires.

## Décisions communes

### D-001 — AAAA-MM-JJ HH:MM — Classement des thèses par difficulté
- **Décision :**
- **Alternatives écartées :**
- **Raison :**

### D-002 — AAAA-MM-JJ HH:MM — Stack technique transverse
- **Décision :**
- **Alternatives écartées :**
- **Raison :**

### D-003 — 2026-12-07 16:45 — Choix des sources (T1, T2, T3, T5)
- **Décision :** retenir trois sources, toutes en données brutes à manipuler nous-mêmes : S1 Demandes de valeurs foncières géolocalisées (DGFiP / Etalab) pour T1 et T2 ; S2 horaires théoriques du réseau TCL au format GTFS, version actuelle et archives de transport.data.gouv.fr, pour T2, T3 et T5 ; S3 calendrier scolaire zone A (Éducation nationale) pour T5. Critères de choix : source professionnelle, impartiale et récente. Détail dans [SOURCES.md](../SOURCES.md).
- **Alternatives écartées :** la carte explore.data.gouv.fr/immobilier (représentation déjà exploitée, pas des données brutes) ; le DVF brut de la DGFiP (sans coordonnées, nécessaires pour T2) ; les indices Notaires-INSEE (pas de détail par vente ni à l'échelle de Limoges) ; les fiches horaires PDF du site TCL (non exploitables) ; les contours IRIS (IGN) et la population par IRIS (INSEE), inutiles avec l'approche simple de T3 sans rapport à la population ; la liste des jours fériés (calendrier.api.gouv.fr), inutile en comparant des jours de semaine ordinaires, les jours fériés se repérant directement dans le GTFS.
- **Raison :** ces trois sources suffisent à trancher les quatre thèses traitées, viennent d'organismes publics, sont exhaustives et à jour (DVF livré le 2026-10-20, GTFS régénéré le 2026-12-07, calendrier jusqu'en 2027-2028). Le GTFS archivé couvre toute la période sept. 2025 → sept. 2026 nécessaire à T5.


### D-004 — 2026-12-07 15:38 — Abandon de la thèse 4

- **Décision :** on ne traite pas la thèse 4 (« Toutes les lignes du réseau de bus de Limoges ne se valent pas »). On garde les thèses 1, 2, 3 et 5, le sujet en demandant au moins 4 sur 5. Détail dans (these-4.md).
- **Alternatives écartées :** traiter la thèse en gardant un seul critère, la fréquence des bus. Ce choix serait arbitraire et le résultat connu d'avance.
- **Raison :** « se valoir » est flou. Les critères qui comptent pour un usager, la fréquentation et la ponctualité, n'ont aucune donnée ouverte. Avec ce qu'on peut mesurer (les horaires GTFS), la thèse est vraie d'avance et ferait doublon avec la thèse 3.


### Classement des thèses par difficulté (du plus au moins dur)

- [Thèse 2](these-2.md) : À Limoges, un logement proche d'une ligne de bus fréquente se vend plus cher.
- [Thèse 3](these-3.md) : Le réseau de bus de Limoges concentre son offre dans le centre-ville.
- [Thèse 5](these-5.md) : L'offre de bus à Limoges baisse fortement pendant les vacances scolaires.
- [Thèse 1](these-1.md) : Les prix des logements baissent à Limoges.


**Justification**

La thèse 2 est la plus difficile parce que c'est la seule qui croise deux sources, les prix de vente et les horaires de bus. Il faut rattacher chaque vente aux arrêts proches, ce qui demande un calcul de distance. Et même si les logements sont plus chers près des bus fréquents, ça ne prouve pas que le bus en est la cause : les bus fréquents passent surtout dans le centre, où les prix sont déjà différents.

La thèse 3 vient ensuite parce qu'il faut décider ce qu'est le « centre-ville ». La thèse ne le précise pas, et aucun périmètre n'est disponible sous forme de données. On doit donc fixer nous-mêmes une limite et la justifier, et le résultat peut changer selon l'endroit où on la place.

La thèse 5 pose une question claire : y a-t-il moins de bus pendant les vacances ? La difficulté est de comparer des jours comparables, par exemple des jours de semaine en période scolaire et pendant les vacances, sans jours fériés, sur une période d'un an fixée à l'avance (septembre 2025 à septembre 2026).

La thèse 1 est la plus simple. Elle n'utilise qu'une source (DVF) et un calcul : le prix médian au m² par année. Il faut quand même faire attention au choix de la période, au mélange de maisons et d'appartements qui varie d'une année à l'autre, et à l'inflation.
