"""S4 — Télécharge les rapports annuels de l'exploitant du réseau TCL (STCLM).

Trois PDF publiés par Limoges Métropole (5 à 11 Mo chacun). Les chiffres utilisés
sont recopiés à la main depuis les pages citées dans SOURCES.md (fiche S4).
Résultat : data/raw/s4_rapports/rapport_stclm_<année>.pdf

Usage : python scripts/autres-theses/04_telecharger_rapports.py [--ecraser]
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from commun import DOSSIER_S4, telecharger

BASE = "https://www.limoges-metropole.fr/fileadmin/0-PAGE_ACCUEIL/7-Publications"
RAPPORTS = {
    "2022": f"{BASE}/2023/20230706_ComptesRendusDAAC/Rapport_annuel_2022_STCLM.pdf",
    "2023": f"{BASE}/2024/2024_DACC/Compte_rendu_activit%C3%A9_2023_STCLM.pdf",
    "2025": f"{BASE}/2026/Rapports_d_activit%C3%A9s_2025/20260709_RapportAnnuel_STCL.pdf",
}


def main():
    print("S4 — Rapports annuels STCLM")
    for annee, url in RAPPORTS.items():
        telecharger(url, DOSSIER_S4 / f"rapport_stclm_{annee}.pdf", ecraser="--ecraser" in sys.argv)


if __name__ == "__main__":
    main()
