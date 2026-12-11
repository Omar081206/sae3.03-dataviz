"""S1 — Télécharge les ventes DVF géolocalisées (livraison d'octobre 2026) et garde Limoges.

Les fichiers de la livraison du 20/10/2026 couvrent la France entière, un par année
(un par semestre pour 2021 et 2026). Chacun pèse plusieurs dizaines de Mo compressé :
le script les lit au fil du téléchargement, sans les enregistrer, et n'écrit que les
lignes de Limoges (code commune 87085).

Résultat : data/raw/s1_dvf/dvf_87085_<période>.csv (6 fichiers, mêmes 40 colonnes).

Usage : python scripts/these-1/01_telecharger_dvf.py [--ecraser]
"""

import csv
import gzip
import io
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from commun import DOSSIER_S1, RACINE, ouvrir_url

CODE_COMMUNE = "87085"

# Liens figés sur la livraison du 20/10/2026 (voir SOURCES.md, fiche S1).
# Page de la source : https://www.data.gouv.fr/datasets/demandes-de-valeurs-foncieres-geolocalisees
BASE = "https://static.data.gouv.fr/resources/demandes-de-valeurs-foncieres-geolocalisees"
FICHIERS = {
    "2021-s2": f"{BASE}/20261020-113024/full-2021-s2.csv.gz",
    "2022": f"{BASE}/20261020-114218/full-2022.csv.gz",
    "2023": f"{BASE}/20261020-114336/full-2023.csv.gz",
    "2024": f"{BASE}/20261020-114532/full-2024.csv.gz",
    "2025": f"{BASE}/20261020-114721/full-2025.csv.gz",
    "2026-s1": f"{BASE}/20261020-114825/full-2026-s1.csv.gz",
}


def extraire_limoges(periode, url, ecraser):
    destination = DOSSIER_S1 / f"dvf_{CODE_COMMUNE}_{periode}.csv"
    if destination.exists() and not ecraser:
        print(f"  déjà présent : {destination.relative_to(RACINE)}")
        return
    print(f"  {periode} : lecture de {url}")
    with ouvrir_url(url) as reponse:
        texte = io.TextIOWrapper(gzip.GzipFile(fileobj=reponse), encoding="utf-8", newline="")
        lecteur = csv.reader(texte)
        entete = next(lecteur)
        colonne = entete.index("code_commune")
        temporaire = destination.with_suffix(".csv.part")
        gardees = 0
        with open(temporaire, "w", encoding="utf-8", newline="") as sortie:
            ecrivain = csv.writer(sortie)
            ecrivain.writerow(entete)
            for ligne in lecteur:
                if ligne[colonne] == CODE_COMMUNE:
                    ecrivain.writerow(ligne)
                    gardees += 1
    temporaire.replace(destination)
    print(f"  écrit : {destination.relative_to(RACINE)} ({gardees} lignes)")


def main():
    ecraser = "--ecraser" in sys.argv
    DOSSIER_S1.mkdir(parents=True, exist_ok=True)
    print("S1 — DVF géolocalisées, livraison du 20/10/2026, Limoges (87085)")
    for periode, url in FICHIERS.items():
        extraire_limoges(periode, url, ecraser)


if __name__ == "__main__":
    main()
