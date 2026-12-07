# Scripts de préparation

Chaque script part des fichiers de `data/raw/` et écrit dans `data/processed/`. Indiquer ici l'ordre d'exécution et les dépendances.

## Ordre d'exécution

1. `python3 scripts/dvf_limoges.py` : télécharge les DVF géolocalisées (data.gouv.fr), garde Limoges (87085) dans `data/raw/dvf/` puis écrit `data/processed/dvf_limoges_ventes_logements.csv` et `data/processed/dvf_limoges_prix_m2_semestre.csv`. Python 3.9+ uniquement, sans bibliothèque externe, environ 1 min. Option `--nettoyer` pour relancer seulement le nettoyage.
