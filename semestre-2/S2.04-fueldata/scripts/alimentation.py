#!/usr/bin/env python3
# ============================================================
# SAÉ S2.04
# Kardava Sandro | Kaddour Soulayman | Habbou Nassim
# Script Python : collecte et alimentation de la base PostgreSQL
# Source : https://data.gouv.fr / https://www.prix-carburants.gouv.fr
# ============================================================

import os
import requests
import psycopg2
from datetime import datetime

# ============================================================
# CONFIGURATION — connexion PostgreSQL
# Les identifiants sont lus dans les variables d'environnement
# (aucun mot de passe écrit dans le code).
# ============================================================
DB_CONFIG = {
    "host":     os.environ.get("PGHOST", "localhost"),
    "port":     int(os.environ.get("PGPORT", 5432)),
    "dbname":   os.environ.get("PGDATABASE", "fueldata"),
    "user":     os.environ.get("PGUSER", "postgres"),
    "password": os.environ.get("PGPASSWORD", ""),
}

# URL du flux instantané open data
URL_FLUX = "https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/prix-des-carburants-en-france-flux-instantane-v2/exports/json?limit=100"

# Mapping nom carburant → id_carburant
CARBURANTS = {
    "Gazole": 1,
    "SP95":   2,
    "SP98":   3,
    "E10":    4,
    "E85":    5,
    "GPLc":   6,
}

# ============================================================
# ÉTAPE 1 : Initialisation des référentiels
# ============================================================
def init_referentiels(conn):
    """Insère les données de référence (carburants, services)."""
    cur = conn.cursor()

    carburants = [
        (1, "Gazole", "Gazole / Diesel"),
        (2, "SP95",   "Sans-plomb 95"),
        (3, "SP98",   "Sans-plomb 98"),
        (4, "E10",    "Sans-plomb 10% éthanol"),
        (5, "E85",    "Superéthanol E85"),
        (6, "GPLc",   "Gaz de pétrole liquéfié carburant"),
    ]
    for c in carburants:
        cur.execute("""
            INSERT INTO carburant (id_carburant, nom, description)
            VALUES (%s, %s, %s)
            ON CONFLICT (id_carburant) DO NOTHING
        """, c)

    services = [
        (1,  "Gonflage",          "Station de gonflage des pneus"),
        (2,  "Lavage",            "Station de lavage auto"),
        (3,  "Boutique",          "Boutique / supérette"),
        (4,  "Restauration",      "Restaurant ou sandwicherie"),
        (5,  "DAB",               "Distributeur automatique de billets"),
        (6,  "Toilettes",         "Toilettes publiques"),
        (7,  "Wifi",              "Accès WiFi"),
        (8,  "Borne recharge",    "Borne de recharge électrique"),
        (9,  "Vente additifs",    "Vente d'additifs carburant"),
        (10, "Automate CB 24/24", "Automate carte bancaire 24h/24"),
    ]
    for s in services:
        cur.execute("""
            INSERT INTO service (id_service, nom_service, description)
            VALUES (%s, %s, %s)
            ON CONFLICT (id_service) DO NOTHING
        """, s)

    conn.commit()
    print("[OK] Référentiels insérés.")

# ============================================================
# ÉTAPE 2 : Collecte et insertion des données open data
# ============================================================
def collecter_et_inserer(conn):
    """
    Collecte les données depuis l'API open data et les insère dans la base.
    Mécanisme d'historisation : chaque appel crée de nouveaux relevés
    dans releve_prix sans écraser les anciens.
    """
    print("[...] Téléchargement des données open data...")
    try:
        response = requests.get(URL_FLUX, timeout=30)
        response.raise_for_status()
        stations_data = response.json()
        print(f"[OK] {len(stations_data)} stations reçues depuis l'API.")
    except Exception as e:
        print(f"[ERREUR] Impossible de télécharger les données : {e}")
        print("[INFO] Utilisation des données de démonstration.")
        stations_data = get_demo_data()

    cur = conn.cursor()
    date_collecte = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    nb_stations = 0
    nb_prix = 0

    for s in stations_data:
        id_station = s.get("id")
        if not id_station:
            continue

        # Insertion station (ignorée si déjà existante)
        cur.execute("""
            INSERT INTO station
                (id_station, nom_enseigne, adresse, ville, code_postal, departement, latitude, longitude, autoroute)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (id_station) DO NOTHING
        """, (
            int(id_station),
            s.get("nom_enseigne") or s.get("enseignes") or "Inconnue",
            s.get("adresse", ""),
            s.get("ville", "Inconnue") or "Inconnue",
            str(s.get("cp", ""))[:5],
            str(s.get("dep", ""))[:3],
            s.get("latitude"),
            s.get("longitude"),
            bool(s.get("autoroute", False)),
        ))
        nb_stations += 1

        # Insertion des relevés de prix (historisation)
        prix_list = s.get("prix", [])
        if isinstance(prix_list, list):
            for p in prix_list:
                nom_carbu = p.get("@nom") or p.get("nom")
                valeur    = p.get("@valeur") or p.get("valeur")
                if nom_carbu and valeur and nom_carbu in CARBURANTS:
                    try:
                        cur.execute("""
                            INSERT INTO releve_prix (id_station, id_carburant, prix, date_releve)
                            VALUES (%s, %s, %s, %s)
                        """, (int(id_station), CARBURANTS[nom_carbu], float(valeur), date_collecte))
                        nb_prix += 1
                    except (ValueError, TypeError):
                        pass

        # Insertion des ruptures
        ruptures = s.get("rupture", [])
        if isinstance(ruptures, list):
            for r in ruptures:
                nom_carbu = r.get("@nom") or r.get("nom")
                type_r    = r.get("@type") or r.get("type", "temporaire")
                debut     = r.get("@debut") or r.get("debut", date_collecte[:10])
                if nom_carbu and nom_carbu in CARBURANTS:
                    cur.execute("""
                        INSERT INTO rupture (id_station, id_carburant, type_rupture, date_debut, date_fin)
                        VALUES (%s, %s, %s, %s, NULL)
                        ON CONFLICT DO NOTHING
                    """, (int(id_station), CARBURANTS[nom_carbu], type_r, debut[:10]))

    conn.commit()
    print(f"[OK] {nb_stations} stations traitées, {nb_prix} relevés de prix insérés.")
    print(f"[OK] Date de collecte : {date_collecte}")
    return cur

# ============================================================
# DONNÉES DE DÉMONSTRATION (si l'API n'est pas accessible)
# ============================================================
def get_demo_data():
    return [
        {
            "id": 75001001, "nom_enseigne": "Total", "adresse": "1 Rue de Rivoli",
            "ville": "Paris", "cp": "75001", "dep": "75",
            "latitude": 48.8566, "longitude": 2.3522, "autoroute": False,
            "prix": [
                {"@nom": "Gazole", "@valeur": "1.799"},
                {"@nom": "SP95",   "@valeur": "1.889"},
                {"@nom": "SP98",   "@valeur": "1.939"},
                {"@nom": "E10",    "@valeur": "1.849"},
            ]
        },
        {
            "id": 75002001, "nom_enseigne": "BP", "adresse": "10 Rue de la Paix",
            "ville": "Paris", "cp": "75002", "dep": "75",
            "latitude": 48.8700, "longitude": 2.3310, "autoroute": False,
            "prix": [
                {"@nom": "Gazole", "@valeur": "1.779"},
                {"@nom": "SP95",   "@valeur": "1.869"},
                {"@nom": "E10",    "@valeur": "1.829"},
            ]
        },
        {
            "id": 91001001, "nom_enseigne": "E.Leclerc", "adresse": "5 Avenue de Corbeil",
            "ville": "Corbeil-Essonnes", "cp": "91100", "dep": "91",
            "latitude": 48.6132, "longitude": 2.4770, "autoroute": False,
            "prix": [
                {"@nom": "Gazole", "@valeur": "1.699"},
                {"@nom": "SP95",   "@valeur": "1.769"},
                {"@nom": "SP98",   "@valeur": "1.849"},
                {"@nom": "E10",    "@valeur": "1.749"},
                {"@nom": "E85",    "@valeur": "0.899"},
            ]
        },
        {
            "id": 69001001, "nom_enseigne": "Intermarché", "adresse": "12 Cours Charlemagne",
            "ville": "Lyon", "cp": "69002", "dep": "69",
            "latitude": 45.7500, "longitude": 4.8500, "autoroute": False,
            "prix": [
                {"@nom": "Gazole", "@valeur": "1.749"},
                {"@nom": "SP95",   "@valeur": "1.819"},
                {"@nom": "E10",    "@valeur": "1.789"},
            ]
        },
        {
            "id": 13001001, "nom_enseigne": "Esso", "adresse": "3 Avenue du Prado",
            "ville": "Marseille", "cp": "13006", "dep": "13",
            "latitude": 43.2965, "longitude": 5.3810, "autoroute": False,
            "prix": [
                {"@nom": "Gazole", "@valeur": "1.829"},
                {"@nom": "SP95",   "@valeur": "1.919"},
                {"@nom": "SP98",   "@valeur": "1.969"},
            ],
            "rupture": [
                {"@nom": "E10", "@type": "temporaire", "@debut": "2026-05-28"}
            ]
        },
    ]

# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    print("=" * 50)
    print("FuelData -- Alimentation de la base de données")
    print("=" * 50)

    conn = psycopg2.connect(**DB_CONFIG)

    init_referentiels(conn)
    cur = collecter_et_inserer(conn)

    # Résumé
    cur.execute("SELECT COUNT(*) FROM station")
    print(f"\n[RÉSUMÉ] Stations en base   : {cur.fetchone()[0]}")
    cur.execute("SELECT COUNT(*) FROM releve_prix")
    print(f"[RÉSUMÉ] Relevés de prix    : {cur.fetchone()[0]}")
    cur.execute("SELECT COUNT(*) FROM rupture")
    print(f"[RÉSUMÉ] Ruptures           : {cur.fetchone()[0]}")

    conn.close()
    print("\n[OK] Alimentation terminée.")
