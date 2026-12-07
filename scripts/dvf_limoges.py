#!/usr/bin/env python3
"""DVF géolocalisées (Etalab) : extraction et nettoyage des ventes de logements à Limoges.

Usage :
    python3 scripts/dvf_limoges.py            # télécharge puis nettoie
    python3 scripts/dvf_limoges.py --nettoyer # nettoie seulement (bruts déjà présents)

Dépendances : Python 3.9+ (bibliothèque standard uniquement).

Étapes :
1. Lit la liste des fichiers annuels du jeu « Demandes de valeurs foncières
   géolocalisées » via l'API data.gouv.fr (full-AAAA.csv.gz, full-AAAA-sN.csv.gz).
2. Lit chaque fichier national en flux et ne garde que la commune 87085
   (Limoges) -> data/raw/dvf/dvf_87085_<millésime>.csv (non versionné).
3. Nettoie -> data/processed/dvf_limoges_ventes_logements.csv
   (une ligne = une vente d'un seul logement) et
   data/processed/dvf_limoges_prix_m2_semestre.csv (médianes par semestre).
"""
import csv
import gzip
import json
import re
import statistics
import sys
import urllib.request
from collections import defaultdict
from datetime import date
from pathlib import Path

CODE_COMMUNE = "87085"
DATASET_API = ("https://www.data.gouv.fr/api/1/datasets/"
               "demandes-de-valeurs-foncieres-geolocalisees/")
RACINE = Path(__file__).resolve().parent.parent
DOSSIER_BRUT = RACINE / "data" / "raw" / "dvf"
DOSSIER_SORTIE = RACINE / "data" / "processed"
LOGEMENTS = {"Maison", "Appartement"}
LOCAL_ACTIVITE = "Local industriel. commercial ou assimilé"
SURFACE_MIN = 9  # m², seuil légal d'un logement décent
QUANTILE_BAS, QUANTILE_HAUT = 0.01, 0.99


def lister_ressources():
    """Retourne [(millésime, url)] pour les fichiers nationaux annuels."""
    with urllib.request.urlopen(DATASET_API, timeout=60) as rep:
        meta = json.load(rep)
    motif = re.compile(r"/full-(\d{4}(?:-s\d)?)\.csv\.gz$")
    ressources = []
    for res in meta["resources"]:
        trouve = motif.search(res["url"])
        if trouve:
            ressources.append((trouve.group(1), res["url"]))
    return sorted(ressources)


def telecharger():
    DOSSIER_BRUT.mkdir(parents=True, exist_ok=True)
    for millesime, url in lister_ressources():
        cible = DOSSIER_BRUT / f"dvf_{CODE_COMMUNE}_{millesime}.csv"
        print(f"{millesime} : {url}")
        n = 0
        with urllib.request.urlopen(url, timeout=300) as rep, \
                gzip.open(rep, "rt", encoding="utf-8", newline="") as flux, \
                cible.open("w", encoding="utf-8", newline="") as sortie:
            entete = flux.readline()
            colonne = next(csv.reader([entete])).index("code_commune")
            sortie.write(entete)
            for brute in flux:
                # Pré-filtre textuel rapide, puis vérification sur la colonne.
                if CODE_COMMUNE in brute and \
                        next(csv.reader([brute]))[colonne] == CODE_COMMUNE:
                    sortie.write(brute)
                    n += 1
        print(f"  {n} lignes -> {cible.relative_to(RACINE)}")
    (DOSSIER_BRUT / "TELECHARGEMENT.txt").write_text(
        f"Téléchargé le {date.today().isoformat()} depuis {DATASET_API}\n",
        encoding="utf-8")


def nombre(valeur):
    return float(valeur) if valeur not in ("", None) else None


def quantile(valeurs, q):
    valeurs = sorted(valeurs)
    pos = (len(valeurs) - 1) * q
    bas = int(pos)
    haut = min(bas + 1, len(valeurs) - 1)
    return valeurs[bas] + (valeurs[haut] - valeurs[bas]) * (pos - bas)


def nettoyer():
    fichiers = sorted(DOSSIER_BRUT.glob(f"dvf_{CODE_COMMUNE}_*.csv"))
    if not fichiers:
        sys.exit("Aucun fichier brut : lancer d'abord le téléchargement.")
    mutations = defaultdict(list)
    total = 0
    for fichier in fichiers:
        with fichier.open(encoding="utf-8", newline="") as f:
            for ligne in csv.DictReader(f):
                mutations[ligne["id_mutation"]].append(ligne)
                total += 1

    rejets = defaultdict(int)
    ventes = []
    for id_mut, lignes in mutations.items():
        premiere = lignes[0]
        if premiere["nature_mutation"] != "Vente":
            rejets["pas une vente simple"] += 1
            continue
        valeurs = {l["valeur_fonciere"] for l in lignes}
        if len(valeurs) != 1 or not premiere["valeur_fonciere"]:
            rejets["valeur absente ou multiple"] += 1
            continue
        if any(l["type_local"] == LOCAL_ACTIVITE for l in lignes):
            rejets["contient un local d'activité"] += 1
            continue
        # Une maison apparaît une fois par parcelle/culture : on dédoublonne.
        logements = {}
        for l in lignes:
            if l["type_local"] in LOGEMENTS:
                cle = (l["type_local"], l["id_parcelle"], l["lot1_numero"],
                       l["surface_reelle_bati"], l["nombre_pieces_principales"])
                logements.setdefault(cle, l)
        if len(logements) != 1:
            rejets["0 ou plusieurs logements"] += 1
            continue
        logement = next(iter(logements.values()))
        surface = nombre(logement["surface_reelle_bati"])
        valeur = nombre(premiere["valeur_fonciere"])
        if not surface or surface < SURFACE_MIN or not valeur:
            rejets["surface ou prix invalide"] += 1
            continue
        terrains = {(l["id_parcelle"], l["code_nature_culture"],
                     l["surface_terrain"]) for l in lignes if l["surface_terrain"]}
        dependances = {(l["id_parcelle"], l["lot1_numero"]) for l in lignes
                       if l["type_local"] == "Dépendance"}
        ventes.append({
            "id_mutation": id_mut,
            "date_mutation": premiere["date_mutation"],
            "annee": premiere["date_mutation"][:4],
            "semestre": premiere["date_mutation"][:4] + "-S"
                        + ("1" if int(premiere["date_mutation"][5:7]) <= 6 else "2"),
            "type_local": logement["type_local"],
            "valeur_fonciere": round(valeur, 2),
            "surface_reelle_bati": int(surface),
            "nombre_pieces_principales": logement["nombre_pieces_principales"],
            "prix_m2": round(valeur / surface, 2),
            "surface_terrain": int(sum(float(t[2]) for t in terrains)),
            "nb_dependances": len(dependances),
            "adresse_numero": logement["adresse_numero"],
            "adresse_suffixe": logement["adresse_suffixe"],
            "adresse_nom_voie": logement["adresse_nom_voie"],
            "code_postal": logement["code_postal"],
            "id_parcelle": logement["id_parcelle"],
            "longitude": logement["longitude"],
            "latitude": logement["latitude"],
        })

    # Valeurs aberrantes : hors [P1 ; P99] du prix au m², par type, toutes années.
    bornes = {}
    for type_local in LOGEMENTS:
        prix = [v["prix_m2"] for v in ventes if v["type_local"] == type_local]
        bornes[type_local] = (quantile(prix, QUANTILE_BAS), quantile(prix, QUANTILE_HAUT))
    for v in ventes:
        bas, haut = bornes[v["type_local"]]
        v["aberrant"] = int(not bas <= v["prix_m2"] <= haut)

    ventes.sort(key=lambda v: (v["date_mutation"], v["id_mutation"]))
    DOSSIER_SORTIE.mkdir(parents=True, exist_ok=True)
    sortie = DOSSIER_SORTIE / "dvf_limoges_ventes_logements.csv"
    with sortie.open("w", encoding="utf-8", newline="") as f:
        ecrivain = csv.DictWriter(f, fieldnames=list(ventes[0].keys()))
        ecrivain.writeheader()
        ecrivain.writerows(ventes)

    groupes = defaultdict(list)
    for v in ventes:
        if not v["aberrant"]:
            groupes[(v["semestre"], v["type_local"])].append(v["prix_m2"])
            groupes[(v["semestre"], "Ensemble")].append(v["prix_m2"])
    resume = DOSSIER_SORTIE / "dvf_limoges_prix_m2_semestre.csv"
    with resume.open("w", encoding="utf-8", newline="") as f:
        ecrivain = csv.writer(f)
        ecrivain.writerow(["semestre", "type_local", "nb_ventes",
                           "prix_m2_q1", "prix_m2_median", "prix_m2_q3"])
        for (semestre, type_local), prix in sorted(groupes.items()):
            ecrivain.writerow([semestre, type_local, len(prix),
                               round(quantile(prix, 0.25)),
                               round(statistics.median(prix)),
                               round(quantile(prix, 0.75))])

    print(f"{total} lignes brutes, {len(mutations)} mutations")
    for motif, n in sorted(rejets.items()):
        print(f"  écartées ({motif}) : {n}")
    print(f"{len(ventes)} ventes de logement retenues, "
          f"{sum(v['aberrant'] for v in ventes)} marquées aberrantes")
    for type_local, (bas, haut) in sorted(bornes.items()):
        print(f"  bornes {type_local} : {bas:.0f} à {haut:.0f} €/m²")
    print(f"-> {sortie.relative_to(RACINE)}\n-> {resume.relative_to(RACINE)}")


if __name__ == "__main__":
    if "--nettoyer" not in sys.argv:
        telecharger()
    nettoyer()
