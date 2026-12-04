-- =========================================================
-- SAÉ S1.04 – Création de la base de données (script manuel)
-- Saison balnéaire 2024 – Sandro Kardava
-- SGBD : PostgreSQL
-- =========================================================

CREATE TABLE regions (
code VARCHAR PRIMARY KEY,
nom TEXT NOT NULL
);
CREATE TABLE departements (
code VARCHAR PRIMARY KEY,
region VARCHAR NOT NULL REFERENCES regions(code),
nom TEXT NOT NULL
);
CREATE TABLE communes (
code VARCHAR PRIMARY KEY,
departement VARCHAR NOT NULL REFERENCES departements(code),
nom TEXT NOT NULL
);
CREATE TABLE sites (
idSite VARCHAR PRIMARY KEY,
nom TEXT NOT NULL,
codeCommune VARCHAR NOT NULL REFERENCES communes(code),
dateDeclaration DATE,
typeEau TEXT,
longitude DECIMAL,
latitude DECIMAL
);
CREATE TABLE evenements (
idEvenement BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
idSite VARCHAR NOT NULL REFERENCES sites(idSite),
evenement TEXT NOT NULL,
debut DATE,
fin DATE,
mesure TEXT
);
CREATE TABLE analyses (
idAnalyse BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
idSite VARCHAR NOT NULL REFERENCES sites(idSite),
datePrelevement DATE NOT NULL,
enterocoques INT,
escherichia INT
);
