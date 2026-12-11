"""S3 — Télécharge le calendrier scolaire de Limoges (ministère de l'Éducation nationale).

Export CSV (séparateur ;) limité à Limoges, toutes les années scolaires disponibles.
Résultat : data/raw/s3_calendrier/calendrier_scolaire_limoges.csv

Usage : python scripts/autres-theses/03_telecharger_calendrier.py [--ecraser]
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from commun import DOSSIER_S3, telecharger

URL = (
    "https://data.education.gouv.fr/api/explore/v2.1/catalog/datasets/"
    "fr-en-calendrier-scolaire/exports/csv?where=location%3D%22Limoges%22"
)


def main():
    print("S3 — Calendrier scolaire de Limoges")
    telecharger(URL, DOSSIER_S3 / "calendrier_scolaire_limoges.csv", ecraser="--ecraser" in sys.argv)


if __name__ == "__main__":
    main()
