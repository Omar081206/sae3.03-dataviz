"""Recalcule les chiffres cités dans SOURCES.md à partir des fichiers de data/raw/.

À lancer après les scripts 01 à 04. Chaque ligne affiche [OK] si le chiffre recalculé
est celui de SOURCES.md, [ÉCART] sinon (avec la valeur attendue entre parenthèses).
Le script s'arrête avec un code d'erreur s'il trouve au moins un écart.

Usage : python scripts/sources/05_verifier_sources.py [--these 1|2|3|5] [--source s1|s2|s3|s4]
"""

import collections
import csv
import datetime
import glob
import io
import math
import sys
import zipfile

from commun import (
    DEBUT_T5,
    DOSSIER_S1,
    DOSSIER_S3,
    DOSSIER_S4,
    FIN_T5,
    JOURS_VERIFIES,
    charger_historique,
    jours_entre,
    version_pour_jour,
)

ECARTS = []


def verifier(libelle, obtenu, attendu):
    if obtenu == attendu:
        print(f"  [OK]     {libelle} : {obtenu}")
    else:
        print(f"  [ÉCART]  {libelle} : {obtenu} (SOURCES.md : {attendu})")
        ECARTS.append(libelle)


def info(libelle, valeur):
    print(f"  [info]   {libelle} : {valeur}")


# ---------------------------------------------------------------- S1 — DVF

def verifier_s1():
    print("\nS1 — DVF géolocalisées, Limoges")
    fichiers = sorted(glob.glob(str(DOSSIER_S1 / "dvf_87085_*.csv")))
    verifier("fichiers extraits", len(fichiers), 6)
    lignes = []
    for chemin in fichiers:
        with open(chemin, encoding="utf-8", newline="") as f:
            lecteur = csv.DictReader(f)
            colonnes = len(lecteur.fieldnames)
            lignes.extend(lecteur)
    verifier("colonnes", colonnes, 40)
    verifier("lignes", len(lignes), 34599)
    dates = sorted(l["date_mutation"] for l in lignes)
    verifier("première vente", dates[0], "2021-07-01")
    verifier("dernière vente", dates[-1], "2026-06-30")

    ventes = collections.defaultdict(list)
    for l in lignes:
        ventes[l["id_mutation"]].append(l)
    verifier("ventes (id_mutation distincts)", len(ventes), 13455)

    # Nettoyage décrit dans SOURCES.md et D-006 : nature « Vente », aucun local
    # commercial, un seul logement (maison ou appartement) dans la vente, prix et
    # surface renseignés.
    retenues = []
    for lignes_vente in ventes.values():
        if lignes_vente[0]["nature_mutation"] != "Vente":
            continue
        if any(l["type_local"] == "Local industriel. commercial ou assimilé" for l in lignes_vente):
            continue
        logements = [l for l in lignes_vente if l["type_local"] in ("Maison", "Appartement")]
        if len(logements) != 1:
            continue
        logement = logements[0]
        if logement["valeur_fonciere"] and logement["surface_reelle_bati"]:
            retenues.append(logement)
    depuis_oct_2024 = [l for l in retenues if l["date_mutation"] >= "2024-10-01"]
    verifier("ventes d'un seul logement après nettoyage", len(retenues), 9575)
    verifier("dont depuis le 01/10/2024 (T2)", len(depuis_oct_2024), 3251)
    verifier("sans coordonnées", sum(not l["longitude"] for l in retenues), 7)
    verifier("sans coordonnées depuis le 01/10/2024", sum(not l["longitude"] for l in depuis_oct_2024), 5)
    avant = sum(l["date_mutation"] < "2024-10-01" for l in lignes)
    verifier("part des lignes avant le 01/10/2024", f"{round(100 * avant / len(lignes))} %", "66 %")


# ---------------------------------------------------------------- S2 — GTFS

class VersionGTFS:
    """Une archive GTFS ouverte, avec les calculs utilisés dans les vérifications."""

    def __init__(self, version):
        self.publication = version["publication"]
        self.zip = zipfile.ZipFile(version["fichier"])
        self.fichiers = self.zip.namelist()

    def close(self):
        self.zip.close()

    def table(self, nom):
        if nom not in self.fichiers:
            return []
        with self.zip.open(nom) as f:
            return list(csv.DictReader(io.TextIOWrapper(f, encoding="utf-8-sig", newline="")))

    def services_actifs(self, jour):
        """Services qui circulent ce jour (calendar, puis exceptions de calendar_dates)."""
        date = datetime.date.fromisoformat(jour)
        code = date.strftime("%Y%m%d")
        nom_jour = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"][date.weekday()]
        if not hasattr(self, "_calendar"):
            self._calendar = self.table("calendar.txt")
            self._calendar_dates = self.table("calendar_dates.txt")
        actifs = {c["service_id"] for c in self._calendar
                  if c["start_date"] <= code <= c["end_date"] and c[nom_jour] == "1"}
        for c in self._calendar_dates:
            if c["date"] == code:
                if c["exception_type"] == "1":
                    actifs.add(c["service_id"])
                else:
                    actifs.discard(c["service_id"])
        return actifs

    def couvre(self, jour):
        code = jour.replace("-", "")
        if not hasattr(self, "_calendar"):
            self.services_actifs(jour)
        debut = min(c["start_date"] for c in self._calendar)
        fin = max(c["end_date"] for c in self._calendar)
        return debut <= code <= fin

    def courses_du_jour(self, jour):
        if not hasattr(self, "_trips"):
            self._trips = self.table("trips.txt")
        actifs = self.services_actifs(jour)
        return [t for t in self._trips if t["service_id"] in actifs]

    def lignes_frequentes(self, jour):
        """Lignes avec au moins 4 départs par heure dans un sens, chaque heure de 7 h à 19 h.

        Le départ d'une course est l'heure de passage à son premier arrêt.
        """
        courses = {t["trip_id"]: t for t in self.courses_du_jour(jour)}
        noms = {r["route_id"]: r["route_short_name"] for r in self.table("routes.txt")}
        depart = {}
        for s in self.table("stop_times.txt"):
            if s["trip_id"] in courses:
                rang = int(s["stop_sequence"])
                if s["trip_id"] not in depart or rang < depart[s["trip_id"]][0]:
                    depart[s["trip_id"]] = (rang, s["departure_time"])
        par_heure = collections.defaultdict(collections.Counter)
        for trip_id, (_, heure) in depart.items():
            t = courses[trip_id]
            par_heure[(noms[t["route_id"]], t.get("direction_id", ""))][int(heure[:2])] += 1
        frequentes = {ligne for (ligne, _), compte in par_heure.items()
                      if all(compte[h] >= 4 for h in range(7, 19))}
        return sorted(frequentes, key=lambda x: (len(x), x))

    def zones_des_lignes(self, jour, lignes):
        """Zones d'arrêt desservies par les lignes données ce jour (dict stop_id -> nom)."""
        noms = {r["route_id"]: r["route_short_name"] for r in self.table("routes.txt")}
        courses = {t["trip_id"] for t in self.courses_du_jour(jour) if noms[t["route_id"]] in lignes}
        arrets = {a["stop_id"]: a for a in self.table("stops.txt")}
        zones = {}
        for s in self.table("stop_times.txt"):
            if s["trip_id"] in courses:
                arret = arrets[s["stop_id"]]
                zone_id = arret.get("parent_station") or arret["stop_id"]
                if zone_id in arrets:
                    zones[zone_id] = arrets[zone_id]["stop_name"]
        return zones


def distance_m(a, b):
    """Distance à vol d'oiseau (formule de haversine), en mètres."""
    lat1, lat2 = math.radians(float(a["stop_lat"])), math.radians(float(b["stop_lat"]))
    dlat = lat2 - lat1
    dlon = math.radians(float(b["stop_lon"]) - float(a["stop_lon"]))
    h = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    return 2 * 6371000 * math.asin(math.sqrt(h))


def verifier_s2():
    print("\nS2 — GTFS du réseau TCL")
    versions = charger_historique()
    verifier("versions au format GTFS", len(versions), 205)
    verifier("première publication", versions[0]["publication"], "2021-12-02")
    verifier("dernière publication", versions[-1]["publication"], "2026-11-20")

    jours_t5 = jours_entre(DEBUT_T5, FIN_T5)
    requises = {versions[-1]["fichier"]: versions[-1]}
    for jour in jours_t5 + list(JOURS_VERIFIES):
        v = version_pour_jour(versions, jour)
        if v:
            requises[v["fichier"]] = v
    for v in versions:
        if v["publication"] == "2026-09-02":
            requises[v["fichier"]] = v
    manquantes = [p.name for p in sorted(requises) if not p.exists()]
    if manquantes:
        verifier("archives GTFS présentes (lancer 02_telecharger_gtfs.py)", False, True)
        info("archives manquantes", f"{len(manquantes)} ({', '.join(manquantes[:3])}…)")
        return

    ouvertes = {}

    def ouvrir(version):
        if version["publication"] not in ouvertes:
            ouvertes[version["publication"]] = VersionGTFS(version)
        return ouvertes[version["publication"]]

    try:
        # Dernière version
        derniere = ouvrir(versions[-1])
        arrets = derniere.table("stops.txt")
        calendrier = derniere.table("calendar.txt")
        verifier("dernière version : tables", len(derniere.fichiers), 8)
        verifier("dernière version : lignes", len(derniere.table("routes.txt")), 47)
        verifier("dernière version : lignes de la table stops", len(arrets), 1649)
        verifier("dernière version : zones d'arrêt", sum(a["location_type"] == "1" for a in arrets), 533)
        verifier("dernière version : quais", sum(a["location_type"] == "0" for a in arrets), 1116)
        verifier("dernière version : courses", len(derniere.table("trips.txt")), 12452)
        verifier("dernière version : passages", len(derniere.table("stop_times.txt")), 314775)
        verifier("dernière version : validité",
                 f"{min(c['start_date'] for c in calendrier)} → {max(c['end_date'] for c in calendrier)}",
                 "20261117 → 20270613")

        # T5 : une version par jour, chaque jour couvert
        utilisees = sorted({version_pour_jour(versions, j)["publication"] for j in jours_t5})
        verifier("T5 : versions utilisées", len(utilisees), 13)
        verifier("T5 : première et dernière version utilisées",
                 f"{utilisees[0]} → {utilisees[-1]}", "2025-08-27 → 2026-08-17")
        hors_validite, sans_bus = [], []
        for jour in jours_t5:
            gtfs = ouvrir(version_pour_jour(versions, jour))
            if not gtfs.couvre(jour):
                hors_validite.append(jour)
            if not gtfs.courses_du_jour(jour):
                sans_bus.append(jour)
        verifier("T5 : jours hors de la validité de leur version", hors_validite, [])
        verifier("T5 : jours sans aucun bus", sans_bus, ["2026-05-01"])
        septembre_2026 = [v for v in versions if v["publication"] == "2026-09-02"]
        if septembre_2026:
            verifier("version du 02/09/2026 sans calendar_dates",
                     "calendar_dates.txt" not in ouvrir(septembre_2026[0]).fichiers, True)

        # Courses par jour et lignes fréquentes, aux jours vérifiés
        attendu_courses = {"2024-10-15": 1938, "2025-09-16": 2109, "2026-05-12": 2128, "2026-06-16": 2016}
        for jour, raison in JOURS_VERIFIES.items():
            gtfs = ouvrir(version_pour_jour(versions, jour))
            nb = len(gtfs.courses_du_jour(jour))
            libelle = f"courses le {jour} (version du {gtfs.publication}) — {raison}"
            if jour in attendu_courses:
                verifier(libelle, nb, attendu_courses[jour])
            else:
                info(libelle, nb)
        frequentes = ["1", "2", "4", "5", "6", "8", "10"]
        for jour in ("2024-10-15", "2025-09-16", "2026-11-24"):
            gtfs = ouvrir(version_pour_jour(versions, jour))
            verifier(f"lignes fréquentes le {jour}", gtfs.lignes_frequentes(jour), frequentes)

        # Zones d'arrêt : octobre 2024 contre novembre 2026 (réseau complet et 7 lignes fréquentes)
        octobre_2024 = ouvrir(version_pour_jour(versions, "2024-10-15"))
        avant = {a["stop_id"]: a for a in octobre_2024.table("stops.txt") if a["location_type"] == "1"}
        apres = {a["stop_id"]: a for a in arrets if a["location_type"] == "1"}
        verifier("zones d'arrêt en octobre 2024", len(avant), 529)
        verifier("zones disparues depuis octobre 2024", sum(z not in apres for z in avant), 6)
        verifier("zones déplacées de plus de 100 m",
                 sum(z in apres and distance_m(avant[z], apres[z]) > 100 for z in avant), 1)
        verifier("zones créées", sum(z not in avant for z in apres), 10)

        freq_set = set(frequentes)
        z_freq_avant = octobre_2024.zones_des_lignes("2024-10-15", freq_set)
        z_freq_apres = derniere.zones_des_lignes("2026-11-24", freq_set)
        verifier("7 lignes fréquentes : zones perdues", sum(z not in z_freq_apres for z in z_freq_avant), 3)
        verifier("7 lignes fréquentes : zones ajoutées", sum(z not in z_freq_avant for z in z_freq_apres), 1)
    finally:
        for gtfs in ouvertes.values():
            gtfs.close()


# ---------------------------------------------------------------- S3 — calendrier

def date_paris(valeur_utc):
    """Les dates du fichier sont à minuit heure de Paris, écrites en UTC (22 h ou 23 h la veille).

    Ajouter 3 heures donne le bon jour, en heure d'été comme en heure d'hiver.
    """
    instant = datetime.datetime.fromisoformat(valeur_utc) + datetime.timedelta(hours=3)
    return instant.strftime("%d/%m/%Y")


def verifier_s3():
    print("\nS3 — Calendrier scolaire de Limoges")
    with open(DOSSIER_S3 / "calendrier_scolaire_limoges.csv", encoding="utf-8-sig", newline="") as f:
        lecteur = csv.DictReader(f, delimiter=";")
        colonnes = len(lecteur.fieldnames)
        lignes = list(lecteur)
    verifier("lignes", len(lignes), 75)
    verifier("colonnes", colonnes, 7)
    attendu = {
        "Vacances de la Toussaint": ("18/10/2025", "03/11/2025"),
        "Vacances de Noël": ("20/12/2025", "05/01/2026"),
        "Vacances d'Hiver": ("07/02/2026", "23/02/2026"),
        "Vacances de Printemps": ("04/04/2026", "20/04/2026"),
        "Pont de l'Ascension": ("14/05/2026", "18/05/2026"),
        "Vacances d'Été": ("04/07/2026", "01/09/2026"),
    }
    for l in lignes:
        if l["annee_scolaire"] == "2025-2026" and l["population"] in ("-", "Élèves"):
            obtenu = (date_paris(l["start_date"]), date_paris(l["end_date"]))
            verifier(l["description"], obtenu, attendu.get(l["description"]))


# ---------------------------------------------------------------- S4 — rapports

def verifier_s4():
    print("\nS4 — Rapports annuels STCLM")
    for annee in ("2022", "2023", "2025"):
        chemin = DOSSIER_S4 / f"rapport_stclm_{annee}.pdf"
        if not chemin.exists():
            verifier(f"rapport {annee} présent", False, True)
            continue
        contenu = chemin.read_bytes()
        verifier(f"rapport {annee} : fichier PDF", contenu[:4] == b"%PDF", True)
        taille = len(contenu) / 1_000_000
        verifier(f"rapport {annee} : taille entre 5 et 11 Mo", 5 <= taille <= 11, True)
        info(f"rapport {annee} : taille", f"{taille:.1f} Mo")


SOURCES_PAR_THESE = {
    "1": ["s1"],
    "2": ["s1", "s2", "s4"],
    "3": ["s2"],
    "5": ["s2", "s3", "s4"],
}

VERIFICATEURS = {
    "s1": verifier_s1,
    "s2": verifier_s2,
    "s3": verifier_s3,
    "s4": verifier_s4,
}


def choisir_sources(argv):
    """Sélectionne les sources à vérifier selon --these ou --source (toutes par défaut)."""
    if "--these" in argv:
        idx = argv.index("--these")
        if idx + 1 >= len(argv):
            sys.exit("Usage : --these 1|2|3|5")
        clef = argv[idx + 1].lower().lstrip("t")
        if clef not in SOURCES_PAR_THESE:
            sys.exit(f"Thèse inconnue : {argv[idx + 1]} (attendu : 1, 2, 3 ou 5)")
        return SOURCES_PAR_THESE[clef]
    if "--source" in argv:
        idx = argv.index("--source")
        if idx + 1 >= len(argv):
            sys.exit("Usage : --source s1|s2|s3|s4")
        clef = argv[idx + 1].lower()
        if clef not in VERIFICATEURS:
            sys.exit(f"Source inconnue : {argv[idx + 1]} (attendu : s1, s2, s3 ou s4)")
        return [clef]
    return ["s1", "s2", "s3", "s4"]


def main():
    for code in choisir_sources(sys.argv[1:]):
        VERIFICATEURS[code]()
    print()
    if ECARTS:
        print(f"{len(ECARTS)} écart(s) avec SOURCES.md : " + " ; ".join(ECARTS))
        sys.exit(1)
    print("Tous les chiffres vérifiés correspondent à SOURCES.md.")


if __name__ == "__main__":
    main()
