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

### D-003 — 2026-12-07 15:30 — Source et nettoyage des prix immobiliers (T1, T2)
- **Décision :** utiliser les DVF géolocalisées Etalab (livraison d'octobre 2026, 2021-S2 → 2026-S1), filtrées sur Limoges (87085) par `scripts/dvf_limoges.py`. Garder les ventes d'un seul logement (maison ou appartement), surface ≥ 9 m², prix au m² = valeur foncière / surface bâtie, et marquer comme aberrantes les valeurs hors [P1 ; P99] par type. Comparer les médianes par semestre.
- **Alternatives écartées :** la visualisation explore.data.gouv.fr (pas de contrôle sur le traitement), le DVF brut DGFiP (pas de coordonnées, nécessaires pour T2), les indices Notaires-INSEE (pas de détail par vente), l'archive par commune de files.data.gouv.fr (livraison d'avril 2026, marquée à supprimer).
- **Raison :** c'est la source officielle et exhaustive, avec des coordonnées par vente utiles pour T2. La médiane résiste aux ventes atypiques et le filtre mono-logement donne un prix unitaire fiable. Voir la fiche S1 dans SOURCES.md.
