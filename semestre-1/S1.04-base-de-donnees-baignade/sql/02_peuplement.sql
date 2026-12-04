-- =========================================================
-- SAÉ S1.04 – Peuplement de la base (import CSV + transfert)
-- Saison balnéaire 2024 – Sandro Kardava
-- SGBD : PostgreSQL (à lancer avec psql après 01_creation_base.sql)
-- =========================================================


-- Étape 1 : Création des tables temporaires
CREATE TEMPORARY TABLE tmp_departements (
code_dep TEXT,
nom_dep TEXT,
code_reg TEXT,
nom_reg TEXT
);
CREATE TEMPORARY TABLE tmp_sites (
saison TEXT,
region TEXT,
dep TEXT,
id_site TEXT,
prec_id TEXT,
evol TEXT,
nom_site TEXT,
code_commune TEXT,
nom_commune TEXT,
date_decl TEXT,
type_eau TEXT,
longitude TEXT,
latitude TEXT
);
CREATE TEMPORARY TABLE tmp_evenements (
saison TEXT, region TEXT, dep TEXT, id_site TEXT,
type_event TEXT, date_debut TEXT, date_fin TEXT, mesures TEXT
);
CREATE TEMPORARY TABLE tmp_analyses (
saison TEXT, region TEXT, dep TEXT, id_site TEXT,
date_prel TEXT, res_entero TEXT, res_ecoli TEXT, statut TEXT,
tri1 TEXT, tri2 TEXT, tri3 TEXT
);

-- Étape 2 : Import des fichiers CSV (open data)
-- Placer les fichiers CSV dans un dossier data/ à côté de ce script,
-- puis lancer le script avec psql depuis ce dossier.
\copy tmp_departements FROM 'data/departements-france.csv' WITH (FORMAT csv, HEADER true, DELIMITER ',');
\copy tmp_sites FROM 'data/liste-des-sites-de-baignade-saison-balneaire-2024.csv' WITH (FORMAT csv, HEADER true, DELIMITER ';');
\copy tmp_evenements FROM 'data/saison-balneaire-2024-informations-sur-la-saison.csv' WITH (FORMAT csv, HEADER true, DELIMITER ';');
\copy tmp_analyses FROM 'data/saison-balneaire-2024-resultats-danalyses.csv' WITH (FORMAT csv, HEADER true, DELIMITER ';');

-- Étape 3 : Transfert vers les vraies tables (INSERT)

-- 1. Les Régions
INSERT INTO regions (code, nom)
SELECT DISTINCT code_reg, nom_reg
FROM tmp_departements
ON CONFLICT (code) DO NOTHING;

-- 2. Les Départements
INSERT INTO departements (code, region, nom)
SELECT DISTINCT code_dep, code_reg, nom_dep
FROM tmp_departements
ON CONFLICT (code) DO NOTHING;

-- 3. Les Communes
INSERT INTO communes (code, departement, nom)
SELECT DISTINCT
code_commune,
CASE
WHEN LENGTH(dep) = 3 THEN SUBSTRING(dep, 2, 2) -- Si '001', on garde '01'
ELSE dep
END,
nom_commune
FROM tmp_sites
WHERE code_commune IS NOT NULL
ON CONFLICT (code) DO NOTHING;

-- 4. Les Sites
INSERT INTO sites (idSite, nom, codeCommune, dateDeclaration, typeEau, longitude, latitude)
SELECT
id_site,
nom_site,
code_commune,
TO_DATE(date_decl, 'DD/MM/YYYY'),
type_eau,
CAST(REPLACE(longitude, ',', '.') AS DECIMAL),
CAST(REPLACE(latitude, ',', '.') AS DECIMAL)
FROM tmp_sites
ON CONFLICT (idSite) DO NOTHING;

-- 5. Les Événements
INSERT INTO evenements (idSite, evenement, debut, fin, mesure)
SELECT
id_site,
type_event,
TO_DATE(date_debut, 'DD/MM/YYYY'),
TO_DATE(date_fin, 'DD/MM/YYYY'),
mesures
FROM tmp_evenements
WHERE id_site IN (SELECT idSite FROM sites);

-- 6. Les Analyses
-- NULLIF transforme un texte vide '' '' en valeur NULL (rien)
-- C'est nécessaire car on ne peut pas mettre de texte vide dans un nombre entier
INSERT INTO analyses (idSite, datePrelevement, enterocoques, escherichia)
SELECT
id_site,
TO_DATE(date_prel, 'DD/MM/YYYY'),
CAST(NULLIF(res_entero, '') AS INTEGER),
CAST(NULLIF(res_ecoli, '') AS INTEGER)
FROM tmp_analyses
WHERE id_site IN (SELECT idSite FROM sites);
