"""S1 — Télécharge les anciennes livraisons DVF (juillet 2015 à juin 2021) et garde Limoges.

La livraison d'octobre 2026 ne remonte qu'à juillet 2021. Les livraisons plus anciennes
de la DGFiP (fichiers « valeursfoncieres-AAAA.txt », France entière) ont été retirées de
data.gouv.fr, mais l'Internet Archive en conserve une copie à l'adresse d'origine.

Règle : chaque semestre est pris dans la livraison la plus récente qui le contient et dont
une copie est disponible (tableau LIVRAISONS ci-dessous).

Résultat : data/raw/s1_dvf/archives/dvf_brut_87085_<période>_<livraison>.txt
(format d'origine de la DGFiP, séparateur « | », seulement les lignes de Limoges).

Usage : python scripts/these-1/03_telecharger_archives_dvf.py [--ecraser]
"""

import gzip
import io
import sys
import threading
import time
import urllib.request
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from commun import DOSSIER_S1, RACINE, USER_AGENT  # noqa: E402

DOSSIER = DOSSIER_S1 / "archives"
ORIGINE = "https://static.data.gouv.fr/resources/demandes-de-valeurs-foncieres"
ARCHIVE = "https://web.archive.org/web/{date}id_/{url}"

# période couverte, livraison, date de la copie dans l'Internet Archive, fichier d'origine
LIVRAISONS = [
    ("2015-s2", "2020-10", "20210119105015", "20201026-172120/valeursfoncieres-2015-s2.txt"),
    ("2016", "2021-04", "20210401193140", "20210330-101325/valeursfoncieres-2016.txt"),
    ("2017", "2022-04", "20220802010307", "20220408-141722/valeursfoncieres-2017.txt"),
    ("2017-s2", "2022-10", "20230329102817", "20221017-145353/valeursfoncieres-2017-s2.txt"),
    ("2018", "2022-10", "20230329102817", "20221017-145753/valeursfoncieres-2018.txt"),
    ("2019", "2022-10", "20230329102817", "20221017-150616/valeursfoncieres-2019.txt"),
    ("2019-s2", "2024-10", "20241219013018", "20241008-070929/valeursfoncieres-2019-s2.txt.zip"),
    ("2020", "2025-04", "20250425190500", "20250406-002936/valeursfoncieres-2020.txt.zip"),
    ("2020-s2", "2025-10", "20251101204551", "20251018-234831/valeursfoncieres-2020-s2.txt.zip"),
    ("2021", "2026-04", "20260415123429", "20260405-002223/valeursfoncieres-2021.txt.zip"),
]


def ouvrir_sans_blocage(requete, attente=90):
    """Ouvre la requête, mais abandonne si le serveur n'a pas répondu au bout de `attente` secondes."""
    resultat = {}

    def ouvrir():
        try:
            resultat["reponse"] = urllib.request.urlopen(requete, timeout=60)
        except OSError as erreur:
            resultat["erreur"] = erreur

    fil = threading.Thread(target=ouvrir, daemon=True)
    fil.start()
    fil.join(attente)
    if "reponse" in resultat:
        return resultat["reponse"]
    raise resultat.get("erreur", TimeoutError(f"pas de réponse en {attente} s"))


def telecharger_avec_reprise(url, destination, essais=30):
    """Télécharge url vers destination. L'Internet Archive coupe souvent les gros
    fichiers ou les ralentit presque à l'arrêt : après une coupure, ou si moins de 1 Mo
    arrive en une minute, on reprend là où on s'était arrêté."""
    if destination.exists():
        destination.unlink()
    for essai in range(1, essais + 1):
        deja = destination.stat().st_size if destination.exists() else 0
        entetes = {"User-Agent": USER_AGENT}
        if deja:
            entetes["Range"] = f"bytes={deja}-"
        try:
            with ouvrir_sans_blocage(urllib.request.Request(url, headers=entetes)) as reponse:
                if deja and reponse.status != 206:
                    deja = 0
                with open(destination, "ab" if deja else "wb") as sortie:
                    repere, recu = time.time(), 0
                    while True:
                        bloc = reponse.read(1 << 16)
                        if not bloc:
                            break
                        sortie.write(bloc)
                        recu += len(bloc)
                        if time.time() - repere > 60:
                            if recu < 1_000_000:
                                raise TimeoutError("moins de 1 Mo reçu en 60 s")
                            repere, recu = time.time(), 0
            print(f"  téléchargé : {destination.stat().st_size / 1_000_000:.1f} Mo")
            return
        except OSError as erreur:
            if essai == essais:
                raise
            print(f"  coupure ({erreur}), reprise dans 10 s…")
            time.sleep(10)


def lignes_texte(chemin):
    """Ouvre le fichier téléchargé : zip, gzip ou texte brut selon son contenu."""
    with open(chemin, "rb") as f:
        debut = f.read(4)
    if debut.startswith(b"PK"):
        archive = zipfile.ZipFile(chemin)
        return io.TextIOWrapper(archive.open(archive.namelist()[0]), encoding="utf-8", errors="replace")
    if debut.startswith(b"\x1f\x8b"):
        return io.TextIOWrapper(gzip.open(chemin), encoding="utf-8", errors="replace")
    return open(chemin, encoding="utf-8", errors="replace")


def extraire_limoges(periode, livraison, date, fichier, ecraser):
    destination = DOSSIER / f"dvf_brut_87085_{periode}_{livraison}.txt"
    if destination.exists() and not ecraser:
        print(f"  déjà présent : {destination.relative_to(RACINE)}")
        return
    url = ARCHIVE.format(date=date, url=f"{ORIGINE}/{fichier}")
    temporaire = DOSSIER / ("telechargement" + Path(fichier).suffix)
    telecharger_avec_reprise(url, temporaire)
    texte = lignes_texte(temporaire)
    entete = texte.readline()
    colonnes = entete.rstrip("\n").split("|")
    departement, commune = colonnes.index("Code departement"), colonnes.index("Code commune")
    gardees = 0
    with open(destination, "w", encoding="utf-8", newline="\n") as sortie:
        sortie.write(entete)
        for ligne in texte:
            champs = ligne.split("|")
            if len(champs) > commune and champs[departement] == "87" and champs[commune].lstrip("0") == "85":
                sortie.write(ligne)
                gardees += 1
    texte.close()
    temporaire.unlink()
    print(f"  écrit : {destination.relative_to(RACINE)} ({gardees} lignes)")


def main():
    ecraser = "--ecraser" in sys.argv
    DOSSIER.mkdir(parents=True, exist_ok=True)
    print("S1 — anciennes livraisons DVF (copies de l'Internet Archive), Limoges (87085)")
    for periode, livraison, date, fichier in LIVRAISONS:
        extraire_limoges(periode, livraison, date, fichier, ecraser)


if __name__ == "__main__":
    main()
