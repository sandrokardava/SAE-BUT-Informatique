# S2.04 – Exploitation d'une base de données : FuelData

**Semestre 2 · Équipe de 3 (Sandro Kardava, Soulayman Kaddour, Nassim Habbou) · PostgreSQL, Python, Grafana**

## Le sujet

Une entreprise veut suivre l'évolution des prix des carburants en France pour réduire ses coûts de déplacement. Il faut concevoir une base de données, l'alimenter avec les **données ouvertes du ministère de l'Économie**, puis analyser les prix et les présenter dans un tableau de bord.

![Tableau de bord Grafana](captures/dashboard_1.png)

## Ce que nous avons réalisé

- **Modélisation** (mon rôle principal) : modèle entité-association, puis schéma relationnel en 7 tables.
  - Tables : stations, carburants, relevés de prix, ruptures de stock, horaires, services, et une table de liaison stations-services.
- **Base PostgreSQL** : contraintes d'intégrité (`CHECK`, `UNIQUE`, clés étrangères), index et 5 vues prêtes pour Grafana.
- **Script Python** qui récupère les données de l'API open data et **historise les prix** : chaque collecte ajoute des relevés sans écraser les anciens.
- **12 requêtes SQL d'analyse** en 6 thèmes :
  - stations et carburants ;
  - ruptures de stock ;
  - horaires d'ouverture ;
  - comparaison des prix ;
  - indicateurs (moyenne, minimum, maximum) ;
  - recherche multicritère de la « station idéale ».
- **Tableau de bord Grafana** : indicateurs par carburant, évolution des prix, classement des villes les moins chères, suivi des ruptures.

## Quelques résultats (échantillon de 200 relevés)

- L'E85 (0,84 €/L en moyenne) et le GPLc (1,07 €/L) sont les moins chers, mais aussi les plus rares : 82 et 38 stations.
- Le Gazole est le plus distribué : 195 stations, 2,04 €/L en moyenne.
- Les écarts sont forts d'une station à l'autre : le Gazole va de 1,91 à 2,36 €/L.

## Lancer le projet

```bash
createdb fueldata
psql -d fueldata -f sql/01_creation_base.sql

pip install requests psycopg2-binary
export PGPASSWORD=votre_mot_de_passe   # identifiants lus dans les variables d'environnement
python3 scripts/alimentation.py

psql -d fueldata -f sql/02_requetes_analyse.sql
```

Le tableau de bord s'importe dans Grafana depuis `grafana/dashboard.json`.

## Fichiers

| Fichier | Rôle |
| --- | --- |
| `sql/01_creation_base.sql` | Tables, contraintes, index et vues |
| `sql/02_requetes_analyse.sql` | Les 12 requêtes d'analyse |
| `scripts/alimentation.py` | Collecte open data et historisation des prix |
| `grafana/dashboard.json` | Export du tableau de bord |
| `captures/` | Captures des panneaux Grafana |
| `docs/` | Livrables : organisation, modélisation, synthèse finale |
