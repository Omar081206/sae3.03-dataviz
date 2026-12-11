"""Thèse 1 — vérifie les chiffres des données utilisées (S1, DVF géolocalisées).

Recalcule depuis data/raw/s1_dvf/ les chiffres cités dans SOURCES.md (fiche S1)
et dans decisions/these-1.md (cadrage et nettoyage), et affiche [OK] ou [ÉCART].
Ne calcule pas le résultat de la thèse : cela vient après le feu vert de la revue.

Usage : python scripts/these-1/02_verifier_donnees.py
"""

import collections
import csv
import glob
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from commun import DOSSIER_S1  # noqa: E402

LOCAL_COMMERCIAL = "Local industriel. commercial ou assimilé"
LOGEMENTS = ("Maison", "Appartement")
SEMESTRES = [
    ("2021-07-01", "2022-01-01"), ("2022-01-01", "2022-07-01"),
    ("2022-07-01", "2023-01-01"), ("2023-01-01", "2023-07-01"),
    ("2023-07-01", "2024-01-01"), ("2024-01-01", "2024-07-01"),
    ("2024-07-01", "2025-01-01"), ("2025-01-01", "2025-07-01"),
    ("2025-07-01", "2026-01-01"), ("2026-01-01", "2026-07-01"),
]

ecarts = 0


def verifier(libelle, valeur, attendu):
    global ecarts
    ok = valeur == attendu
    if not ok:
        ecarts += 1
    etat = "[OK]    " if ok else "[ÉCART]"
    suite = "" if ok else f" (attendu : {attendu})"
    print(f"  {etat} {libelle} : {valeur}{suite}")


def prix_m2(ligne):
    return float(ligne["valeur_fonciere"]) / float(ligne["surface_reelle_bati"])


def main():
    print("Thèse 1 — S1, DVF géolocalisées, Limoges")
    fichiers = sorted(glob.glob(str(DOSSIER_S1 / "dvf_87085_*.csv")))
    if len(fichiers) != 6:
        print("  Fichiers DVF manquants : lancer d'abord scripts/these-1/01_telecharger_dvf.py")
        return 1
    lignes = []
    for chemin in fichiers:
        with open(chemin, encoding="utf-8", newline="") as f:
            lignes.extend(csv.DictReader(f))
    verifier("lignes", len(lignes), 34599)
    dates = sorted(l["date_mutation"] for l in lignes)
    verifier("période", f"{dates[0]} → {dates[-1]}", "2021-07-01 → 2026-06-30")

    actes = collections.defaultdict(list)
    for l in lignes:
        actes[l["id_mutation"]].append(l)
    verifier("actes (id_mutation distincts)", len(actes), 13455)

    # Nettoyage (D-006), dans l'ordre du tableau de these-1.md
    natures = collections.Counter()
    ecartes = collections.Counter()
    mixtes_un_logement = 0
    maisons_plusieurs_lignes = 0
    retenues = []
    for lignes_acte in actes.values():
        nature = lignes_acte[0]["nature_mutation"]
        logements = [l for l in lignes_acte if l["type_local"] in LOGEMENTS]
        if nature != "Vente":
            natures[nature] += 1
            ecartes["pas une vente ordinaire"] += 1
        elif any(l["type_local"] == LOCAL_COMMERCIAL for l in lignes_acte):
            ecartes["avec un local commercial"] += 1
            if len(logements) == 1 and logements[0]["valeur_fonciere"] and logements[0]["surface_reelle_bati"]:
                mixtes_un_logement += 1
        elif not logements:
            ecartes["sans logement"] += 1
        elif len(logements) > 1:
            ecartes["plusieurs logements"] += 1
            if all(l["type_local"] == "Maison" for l in logements) and len({l["surface_reelle_bati"] for l in logements}) == 1:
                maisons_plusieurs_lignes += 1
        elif not (logements[0]["valeur_fonciere"] and logements[0]["surface_reelle_bati"]):
            ecartes["sans prix ou sans surface"] += 1
        else:
            retenues.append(logements[0])

    verifier("écartés : pas une vente ordinaire", ecartes["pas une vente ordinaire"], 675)
    verifier("  dont VEFA", natures["Vente en l'état futur d'achèvement"], 529)
    verifier("  dont échanges", natures["Echange"], 58)
    verifier("  dont adjudications", natures["Adjudication"], 41)
    verifier("  dont terrains à bâtir", natures["Vente terrain à bâtir"], 41)
    verifier("  dont expropriations", natures["Expropriation"], 6)
    verifier("écartés : avec un local commercial", ecartes["avec un local commercial"], 1184)
    verifier("  dont avec un seul logement", mixtes_un_logement, 134)
    verifier("écartés : sans logement", ecartes["sans logement"], 1239)
    verifier("écartés : plusieurs logements", ecartes["plusieurs logements"], 780)
    verifier("  dont maisons sur plusieurs lignes", maisons_plusieurs_lignes, 162)
    verifier("écartés : sans prix ou sans surface", ecartes["sans prix ou sans surface"], 2)
    verifier("ventes retenues", len(retenues), 9575)

    # Médiane et valeurs extrêmes
    prix = [prix_m2(l) for l in retenues]
    verifier("ventes sous 100 €/m²", sum(p < 100 for p in prix), 28)
    verifier("ventes au-dessus de 5 000 €/m²", sum(p > 5000 for p in prix), 10)
    verifier("médiane (€/m²)", round(statistics.median(prix)), 1667)
    verifier("médiane sans ces ventes (€/m²)", round(statistics.median([p for p in prix if 100 <= p <= 5000])), 1667)
    verifier("moyenne (€/m²)", round(statistics.mean(prix)), 1719)

    # Maisons et appartements
    maison = statistics.median([prix_m2(l) for l in retenues if l["type_local"] == "Maison"])
    appartement = statistics.median([prix_m2(l) for l in retenues if l["type_local"] == "Appartement"])
    verifier("médiane maisons (€/m²)", round(maison), 1928)
    verifier("médiane appartements (€/m²)", round(appartement), 1574)
    verifier("écart maisons / appartements", f"{round(100 * (maison / appartement - 1))} %", "22 %")
    parts, volumes = [], []
    for debut, fin in SEMESTRES:
        semestre = [l for l in retenues if debut <= l["date_mutation"] < fin]
        volumes.append(len(semestre))
        parts.append(100 * sum(l["type_local"] == "Maison" for l in semestre) / len(semestre))
    verifier("part des maisons selon le semestre", f"{min(parts):.0f} % à {max(parts):.0f} %", "25 % à 30 %")
    verifier("ventes au 2e semestre 2021", volumes[0], 1180)
    verifier("ventes au 1er semestre 2024 (minimum)", min(volumes), 752)

    # Tendance sur 5 ans (D-006)
    debut = statistics.median([p for l, p in zip(retenues, prix) if l["date_mutation"] < "2022-01-01"])
    fin = statistics.median([p for l, p in zip(retenues, prix) if l["date_mutation"] >= "2026-01-01"])
    verifier("médiane 2021-S2 → 2026-S1 (€/m²)", f"{round(debut)} → {round(fin)}", "1714 → 1545")

    print("\nTous les chiffres vérifiés correspondent." if not ecarts else f"\n{ecarts} écart(s) à corriger.")
    return 1 if ecarts else 0


if __name__ == "__main__":
    sys.exit(main())
