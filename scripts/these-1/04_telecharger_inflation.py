"""S5 — Télécharge l'indice des prix à la consommation de l'INSEE (inflation), de juillet 2015 à juin 2026.

Série : indice des prix à la consommation, base 2025, ensemble des ménages, France,
ensemble hors tabac (identifiant 011814056), un indice par mois.
Il sert à exprimer les prix de vente de la thèse 1 en euros de juin 2026.

Résultat : data/raw/s5_inflation/ipc_insee_011814056.csv (colonnes mois, indice).

Usage : python scripts/these-1/04_telecharger_inflation.py [--ecraser]
"""

import csv
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from commun import DOSSIER_S5, RACINE, ouvrir_url  # noqa: E402

SERIE = "011814056"
URL = f"https://bdm.insee.fr/series/sdmx/data/SERIES_BDM/{SERIE}"
PREMIER_MOIS = "2015-07"  # mois de la première vente utilisée
DERNIER_MOIS = "2026-06"  # dernier mois des ventes DVF, et mois de référence des prix
DESTINATION = DOSSIER_S5 / f"ipc_insee_{SERIE}.csv"


def main():
    print("S5 — Indice des prix à la consommation (INSEE)")
    if DESTINATION.exists() and "--ecraser" not in sys.argv:
        print(f"  déjà présent : {DESTINATION.relative_to(RACINE)}")
        return
    with ouvrir_url(URL) as reponse:
        racine = ET.fromstring(reponse.read())
    indices = {}
    for element in racine.iter():
        if element.tag.split("}")[-1] == "Obs":
            mois = element.get("TIME_PERIOD")
            if PREMIER_MOIS <= mois <= DERNIER_MOIS:
                indices[mois] = element.get("OBS_VALUE")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="") as f:
        sortie = csv.writer(f, lineterminator="\n")
        sortie.writerow(["mois", "indice"])
        for mois in sorted(indices):
            sortie.writerow([mois, indices[mois]])
    print(f"  écrit : {DESTINATION.relative_to(RACINE)} ({len(indices)} mois, {min(indices)} à {max(indices)})")


if __name__ == "__main__":
    main()
