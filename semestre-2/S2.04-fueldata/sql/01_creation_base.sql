-- =========================================================
-- 01_creation_base.sql
-- Création de la base fueldata
-- Kardava Sandro | Kaddour Soulayman | Habbou Nassim
-- =========================================================

-- =========================================================
-- SUPPRESSION DES OBJETS EXISTANTS (relance propre)
-- =========================================================
DROP VIEW IF EXISTS v_evolution_prix;
DROP VIEW IF EXISTS v_stations_par_departement;
DROP VIEW IF EXISTS v_ruptures_actives;
DROP VIEW IF EXISTS v_stats_carburant;
DROP VIEW IF EXISTS v_prix_actuels;

DROP TABLE IF EXISTS station_service;
DROP TABLE IF EXISTS rupture;
DROP TABLE IF EXISTS releve_prix;
DROP TABLE IF EXISTS horaire;
DROP TABLE IF EXISTS service;
DROP TABLE IF EXISTS carburant;
DROP TABLE IF EXISTS station;

-- =========================================================
-- TABLES
-- =========================================================

CREATE TABLE station (
    id_station    INT          PRIMARY KEY,
    nom_enseigne  VARCHAR(100),
    adresse       VARCHAR(200),
    ville         VARCHAR(100) NOT NULL,
    code_postal   VARCHAR(5),
    departement   VARCHAR(3),
    latitude      DOUBLE PRECISION,
    longitude     DOUBLE PRECISION,
    autoroute     BOOLEAN      DEFAULT FALSE,

    CONSTRAINT chk_station_ville_non_vide
        CHECK (btrim(ville) <> '')
);

CREATE TABLE carburant (
    id_carburant  INT         PRIMARY KEY,
    nom           VARCHAR(20) NOT NULL,
    description   VARCHAR(200),

    CONSTRAINT uq_carburant_nom
        UNIQUE (nom),

    CONSTRAINT chk_carburant_nom_non_vide
        CHECK (btrim(nom) <> '')
);

CREATE TABLE releve_prix (
    id_releve    SERIAL       PRIMARY KEY,
    id_station   INT          NOT NULL,
    id_carburant INT          NOT NULL,
    prix         DECIMAL(5,3) NOT NULL,
    date_releve  TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_releve_station
        FOREIGN KEY (id_station)
        REFERENCES station(id_station),

    CONSTRAINT fk_releve_carburant
        FOREIGN KEY (id_carburant)
        REFERENCES carburant(id_carburant),

    CONSTRAINT chk_releve_prix_positif
        CHECK (prix > 0)
);

CREATE TABLE rupture (
    id_rupture   SERIAL      PRIMARY KEY,
    id_station   INT         NOT NULL,
    id_carburant INT         NOT NULL,
    type_rupture VARCHAR(50),
    date_debut   DATE        NOT NULL,
    date_fin     DATE,

    CONSTRAINT fk_rupture_station
        FOREIGN KEY (id_station)
        REFERENCES station(id_station),

    CONSTRAINT fk_rupture_carburant
        FOREIGN KEY (id_carburant)
        REFERENCES carburant(id_carburant),

    CONSTRAINT chk_rupture_type
        CHECK (type_rupture IN ('temporaire', 'definitive')),

    CONSTRAINT chk_rupture_dates
        CHECK (date_fin IS NULL OR date_fin >= date_debut)
);

CREATE TABLE horaire (
    id_horaire       SERIAL   PRIMARY KEY,
    id_station       INT      NOT NULL,
    jour_semaine     SMALLINT NOT NULL,
    heure_ouverture  TIME,
    heure_fermeture  TIME,
    ouverture_24h    BOOLEAN  DEFAULT FALSE,

    CONSTRAINT fk_horaire_station
        FOREIGN KEY (id_station)
        REFERENCES station(id_station),

    CONSTRAINT chk_horaire_jour
        CHECK (jour_semaine BETWEEN 0 AND 6)
);

CREATE TABLE service (
    id_service   INT          PRIMARY KEY,
    nom_service  VARCHAR(100) NOT NULL,
    description  VARCHAR(200),

    CONSTRAINT uq_service_nom
        UNIQUE (nom_service),

    CONSTRAINT chk_service_nom_non_vide
        CHECK (btrim(nom_service) <> '')
);

CREATE TABLE station_service (
    id_station  INT NOT NULL,
    id_service  INT NOT NULL,

    PRIMARY KEY (id_station, id_service),

    CONSTRAINT fk_ss_station
        FOREIGN KEY (id_station)
        REFERENCES station(id_station)
        ON DELETE CASCADE,

    CONSTRAINT fk_ss_service
        FOREIGN KEY (id_service)
        REFERENCES service(id_service)
        ON DELETE CASCADE
);

-- =========================================================
-- INDEX UTILES
-- =========================================================

CREATE INDEX idx_station_departement  ON station(departement);
CREATE INDEX idx_station_ville        ON station(ville);
CREATE INDEX idx_station_autoroute    ON station(autoroute);

CREATE INDEX idx_releve_station       ON releve_prix(id_station);
CREATE INDEX idx_releve_carburant     ON releve_prix(id_carburant);
CREATE INDEX idx_releve_date          ON releve_prix(date_releve);
CREATE INDEX idx_releve_station_carb  ON releve_prix(id_station, id_carburant);

CREATE INDEX idx_rupture_station      ON rupture(id_station);
CREATE INDEX idx_rupture_active       ON rupture(date_fin) WHERE date_fin IS NULL;

CREATE INDEX idx_horaire_station      ON horaire(id_station);
CREATE INDEX idx_horaire_jour         ON horaire(jour_semaine);

-- =========================================================
-- VUES UTILES POUR GRAFANA
-- =========================================================

CREATE VIEW v_prix_actuels AS
SELECT
    s.id_station,
    s.nom_enseigne,
    s.ville,
    s.departement,
    c.nom          AS carburant,
    r.prix,
    r.date_releve
FROM releve_prix r
JOIN station    s ON s.id_station   = r.id_station
JOIN carburant  c ON c.id_carburant = r.id_carburant
WHERE r.date_releve = (
    SELECT MAX(r2.date_releve)
    FROM releve_prix r2
    WHERE r2.id_station   = r.id_station
      AND r2.id_carburant = r.id_carburant
);

CREATE VIEW v_stats_carburant AS
SELECT
    c.nom                          AS carburant,
    COUNT(DISTINCT r.id_station)   AS nb_stations,
    ROUND(AVG(r.prix)::NUMERIC, 3) AS prix_moyen,
    MIN(r.prix)                    AS prix_min,
    MAX(r.prix)                    AS prix_max
FROM releve_prix r
JOIN carburant c ON c.id_carburant = r.id_carburant
WHERE r.date_releve = (
    SELECT MAX(r2.date_releve)
    FROM releve_prix r2
    WHERE r2.id_station   = r.id_station
      AND r2.id_carburant = r.id_carburant
)
GROUP BY c.nom;

CREATE VIEW v_ruptures_actives AS
SELECT
    s.nom_enseigne,
    s.ville,
    s.departement,
    c.nom            AS carburant,
    ru.type_rupture,
    ru.date_debut,
    CURRENT_DATE - ru.date_debut AS jours_en_rupture
FROM rupture ru
JOIN station   s ON s.id_station   = ru.id_station
JOIN carburant c ON c.id_carburant = ru.id_carburant
WHERE ru.date_fin IS NULL;

CREATE VIEW v_stations_par_departement AS
SELECT departement, COUNT(*) AS nb_stations
FROM station
GROUP BY departement
ORDER BY nb_stations DESC;

CREATE VIEW v_evolution_prix AS
SELECT
    date_trunc('day', r.date_releve)::date AS jour,
    c.nom                                   AS carburant,
    ROUND(AVG(r.prix)::NUMERIC, 3)          AS prix_moyen_jour
FROM releve_prix r
JOIN carburant c ON c.id_carburant = r.id_carburant
GROUP BY jour, c.nom
ORDER BY jour;
