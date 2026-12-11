"""S2 — Télécharge la liste des versions GTFS du réseau TCL et les versions utiles.

1. data/raw/s2_gtfs/historique_versions.csv : toutes les versions archivées par
   transport.data.gouv.fr (date de publication et lien de téléchargement).
2. data/raw/s2_gtfs/versions/AAAA-MM-JJ.zip : une archive GTFS par version, nommée
   d'après sa date de publication.

Versions téléchargées par défaut (règle : pour un jour donné, la dernière version
publiée avant ce jour) :
- celles de chaque jour de T5, du 01/09/2025 au 31/08/2026 ;
- celles des jours qui servent aux vérifications de SOURCES.md (voir commun.py).
Avec --toutes : les 205 versions (environ 2,6 Mo chacune).

Usage : python scripts/autres-theses/02_telecharger_gtfs.py [--toutes] [--ecraser]
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from commun import (
    DOSSIER_S2_VERSIONS,
    FICHIER_HISTORIQUE_GTFS,
    URL_HISTORIQUE_GTFS,
    charger_historique,
    telecharger,
    versions_utiles,
)


def main():
    ecraser = "--ecraser" in sys.argv
    print("S2 — GTFS du réseau TCL (archives transport.data.gouv.fr)")
    # La liste des versions change à chaque nouvelle publication : on la retélécharge
    # seulement si on le demande, pour garder celle qui a servi aux chiffres.
    telecharger(URL_HISTORIQUE_GTFS, FICHIER_HISTORIQUE_GTFS, ecraser=ecraser)

    versions = charger_historique()
    a_telecharger = versions if "--toutes" in sys.argv else versions_utiles(versions)
    print(f"  {len(versions)} versions au format GTFS, {len(a_telecharger)} à télécharger")
    DOSSIER_S2_VERSIONS.mkdir(parents=True, exist_ok=True)
    for v in a_telecharger:
        telecharger(v["url"], v["fichier"], ecraser=ecraser)


if __name__ == "__main__":
    main()
