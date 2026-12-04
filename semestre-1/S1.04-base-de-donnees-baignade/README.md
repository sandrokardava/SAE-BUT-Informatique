# S1.04 – Création d'une base de données : qualité des eaux de baignade 2024

**Semestre 1 · Individuel · PostgreSQL / SQL / DB Designer**

## Le sujet

Concevoir et remplir une base de données à partir des données ouvertes de la **saison balnéaire 2024** : sites de baignade, événements (pollutions, fermetures) et résultats d'analyses bactériologiques.

## Ce que j'ai réalisé

- **Modélisation** de la base en 6 tables : régions, départements, communes, sites, événements et analyses.
- **Script de création manuel** avec clés primaires, clés étrangères et identifiants auto-incrémentés.
- **Modèle physique avec un AGL** (DB Designer) et comparaison argumentée avec le script manuel : ordre de création des contraintes, types choisis, précision des coordonnées GPS.
- **Script de peuplement** en 3 étapes :
  1. Chargement des CSV bruts dans des tables temporaires typées en texte.
  2. Import avec `\copy`.
  3. Nettoyage et conversion des données (dates, décimales, valeurs vides avec `NULLIF`) avant insertion dans les vraies tables, dans l'ordre des dépendances.

## Lancer le projet

```bash
createdb baignade
psql -d baignade -f sql/01_creation_base.sql
# Placer les 4 fichiers CSV open data dans sql/data/, puis :
cd sql && psql -d baignade -f 02_peuplement.sql
```

Les noms des fichiers CSV attendus sont indiqués dans `02_peuplement.sql`.

## Fichiers

| Fichier | Rôle |
| --- | --- |
| `sql/01_creation_base.sql` | Création des tables et des contraintes |
| `sql/02_peuplement.sql` | Import des CSV et transfert vers les tables |
| `docs/rapport-sae-s1.04.pdf` | Rapport complet (modélisation, scripts, analyse) |
