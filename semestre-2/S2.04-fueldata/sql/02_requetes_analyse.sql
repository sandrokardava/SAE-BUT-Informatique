-- ============================================================
-- SAÉ S2.04 -- Équipe FuelData
-- Kardava Sandro | Kaddour Soulayman | Habbou Nassim
-- Script SQL : Requêtes d'analyse
-- ============================================================


-- ============================================================
-- SECTION A — Analyse des stations et des carburants
-- ============================================================

-- A1. Liste de toutes les stations avec les carburants disponibles
--     (dernier relevé de prix par station et par carburant)
SELECT
    s.id_station,
    s.nom_enseigne,
    s.ville,
    c.nom           AS carburant,
    r.prix,
    r.date_releve
FROM STATION s
JOIN RELEVE_PRIX r ON r.id_station = s.id_station
JOIN CARBURANT c   ON c.id_carburant = r.id_carburant
WHERE r.date_releve = (
    SELECT MAX(r2.date_releve)
    FROM RELEVE_PRIX r2
    WHERE r2.id_station   = r.id_station
      AND r2.id_carburant = r.id_carburant
)
ORDER BY s.ville, s.nom_enseigne, c.nom;


-- A2. Prix de tous les carburants pour une station donnée (id=75001001)
SELECT
    c.nom       AS carburant,
    r.prix,
    r.date_releve
FROM RELEVE_PRIX r
JOIN CARBURANT c ON c.id_carburant = r.id_carburant
WHERE r.id_station = 75001001
  AND r.date_releve = (
        SELECT MAX(r2.date_releve)
        FROM RELEVE_PRIX r2
        WHERE r2.id_station   = r.id_station
          AND r2.id_carburant = r.id_carburant
  )
ORDER BY c.nom;


-- A3. Stations ne proposant PAS le SP95
--     (utile pour identifier les stations avec offre limitée)
SELECT s.id_station, s.nom_enseigne, s.ville
FROM STATION s
WHERE s.id_station NOT IN (
    SELECT DISTINCT id_station
    FROM RELEVE_PRIX r
    JOIN CARBURANT c ON c.id_carburant = r.id_carburant
    WHERE c.nom = 'SP95'
)
ORDER BY s.ville;


-- ============================================================
-- SECTION B — Analyse des disponibilités (ruptures)
-- ============================================================

-- B1. Stations actuellement en rupture (date_fin NULL = rupture active)
SELECT
    s.nom_enseigne,
    s.ville,
    c.nom       AS carburant,
    r.type_rupture,
    r.date_debut
FROM RUPTURE r
JOIN STATION   s ON s.id_station   = r.id_station
JOIN CARBURANT c ON c.id_carburant = r.id_carburant
WHERE r.date_fin IS NULL
ORDER BY r.date_debut DESC;


-- B2. Fréquence des ruptures par station (nombre de ruptures enregistrées)
SELECT
    s.nom_enseigne,
    s.ville,
    COUNT(*) AS nb_ruptures
FROM RUPTURE r
JOIN STATION s ON s.id_station = r.id_station
GROUP BY s.id_station, s.nom_enseigne, s.ville
ORDER BY nb_ruptures DESC;


-- B3. Stations en rupture de Gazole + leur dernier prix connu
SELECT
    s.nom_enseigne,
    s.ville,
    r.date_debut AS debut_rupture,
    rp.prix      AS dernier_prix_gazole
FROM RUPTURE r
JOIN STATION s ON s.id_station = r.id_station
JOIN CARBURANT c ON c.id_carburant = r.id_carburant AND c.nom = 'Gazole'
LEFT JOIN RELEVE_PRIX rp ON rp.id_station = r.id_station
    AND rp.id_carburant = r.id_carburant
    AND rp.date_releve = (
        SELECT MAX(rp2.date_releve)
        FROM RELEVE_PRIX rp2
        WHERE rp2.id_station   = r.id_station
          AND rp2.id_carburant = r.id_carburant
    )
WHERE r.date_fin IS NULL
ORDER BY s.ville;


-- ============================================================
-- SECTION C — Analyse des horaires
-- ============================================================

-- C1. Stations ouvertes le lundi (jour_semaine = 0) à 8h00
SELECT DISTINCT
    s.id_station,
    s.nom_enseigne,
    s.ville,
    h.heure_ouverture,
    h.heure_fermeture
FROM STATION s
JOIN HORAIRE h ON h.id_station = s.id_station
WHERE h.jour_semaine = 0
  AND (h.ouverture_24h = TRUE
       OR ('08:00' BETWEEN h.heure_ouverture AND h.heure_fermeture))
ORDER BY s.ville;


-- C2. Stations ouvertes 24h/24 (au moins un jour)
SELECT DISTINCT
    s.id_station,
    s.nom_enseigne,
    s.ville
FROM STATION s
JOIN HORAIRE h ON h.id_station = s.id_station
WHERE h.ouverture_24h = TRUE;


-- ============================================================
-- SECTION D — Analyse comparative des prix
-- ============================================================

-- D1. Comparaison du prix du Gazole entre toutes les stations
--     (dernier relevé, trié du moins cher au plus cher)
SELECT
    s.nom_enseigne,
    s.ville,
    s.departement,
    r.prix,
    r.date_releve
FROM RELEVE_PRIX r
JOIN STATION s   ON s.id_station   = r.id_station
JOIN CARBURANT c ON c.id_carburant = r.id_carburant
WHERE c.nom = 'Gazole'
  AND r.date_releve = (
        SELECT MAX(r2.date_releve)
        FROM RELEVE_PRIX r2
        WHERE r2.id_station   = r.id_station
          AND r2.id_carburant = r.id_carburant
  )
ORDER BY r.prix ASC;


-- D2. Évolution du prix du SP95 dans une station donnée dans le temps
SELECT
    r.prix,
    r.date_releve
FROM RELEVE_PRIX r
JOIN CARBURANT c ON c.id_carburant = r.id_carburant
WHERE r.id_station = 75001001
  AND c.nom = 'SP95'
ORDER BY r.date_releve ASC;


-- D3. Écart de prix par département pour le Gazole
--     (moyenne par département)
SELECT
    s.departement,
    ROUND(AVG(r.prix), 3) AS prix_moyen,
    ROUND(MIN(r.prix), 3) AS prix_min,
    ROUND(MAX(r.prix), 3) AS prix_max,
    COUNT(DISTINCT s.id_station) AS nb_stations
FROM RELEVE_PRIX r
JOIN STATION s   ON s.id_station   = r.id_station
JOIN CARBURANT c ON c.id_carburant = r.id_carburant
WHERE c.nom = 'Gazole'
  AND r.date_releve = (
        SELECT MAX(r2.date_releve)
        FROM RELEVE_PRIX r2
        WHERE r2.id_station   = r.id_station
          AND r2.id_carburant = r.id_carburant
  )
GROUP BY s.departement
ORDER BY prix_moyen ASC;


-- ============================================================
-- SECTION E — Indicateurs synthétiques
-- ============================================================

-- E1. Moyenne, minimum, maximum et nombre de stations par carburant
SELECT
    c.nom           AS carburant,
    ROUND(AVG(r.prix), 3) AS prix_moyen,
    ROUND(MIN(r.prix), 3) AS prix_min,
    ROUND(MAX(r.prix), 3) AS prix_max,
    COUNT(DISTINCT r.id_station) AS nb_stations
FROM RELEVE_PRIX r
JOIN CARBURANT c ON c.id_carburant = r.id_carburant
WHERE r.date_releve = (
    SELECT MAX(r2.date_releve)
    FROM RELEVE_PRIX r2
    WHERE r2.id_station   = r.id_station
      AND r2.id_carburant = r.id_carburant
)
GROUP BY c.nom
ORDER BY c.nom;


-- E2. Stations dont le prix du Gazole est inférieur à la moyenne nationale
SELECT
    s.nom_enseigne,
    s.ville,
    r.prix AS prix_gazole,
    ROUND((SELECT AVG(r2.prix) FROM RELEVE_PRIX r2
           JOIN CARBURANT c2 ON c2.id_carburant = r2.id_carburant
           WHERE c2.nom = 'Gazole'), 3) AS prix_moyen_national
FROM RELEVE_PRIX r
JOIN STATION s   ON s.id_station   = r.id_station
JOIN CARBURANT c ON c.id_carburant = r.id_carburant
WHERE c.nom = 'Gazole'
  AND r.date_releve = (
        SELECT MAX(r2.date_releve)
        FROM RELEVE_PRIX r2
        WHERE r2.id_station   = r.id_station
          AND r2.id_carburant = r.id_carburant
  )
  AND r.prix < (
        SELECT AVG(r3.prix)
        FROM RELEVE_PRIX r3
        JOIN CARBURANT c3 ON c3.id_carburant = r3.id_carburant
        WHERE c3.nom = 'Gazole'
  )
ORDER BY r.prix ASC;


-- E3. Top 5 des stations les moins chères pour l'E10
SELECT
    s.nom_enseigne,
    s.ville,
    s.departement,
    r.prix
FROM RELEVE_PRIX r
JOIN STATION s   ON s.id_station   = r.id_station
JOIN CARBURANT c ON c.id_carburant = r.id_carburant
WHERE c.nom = 'E10'
  AND r.date_releve = (
        SELECT MAX(r2.date_releve)
        FROM RELEVE_PRIX r2
        WHERE r2.id_station   = r.id_station
          AND r2.id_carburant = r.id_carburant
  )
ORDER BY r.prix ASC
LIMIT 5;


-- ============================================================
-- SECTION F — Sélection multi-critères (analyse contextuelle)
-- ============================================================

-- F1. Stations idéales : Gazole pas cher + pas en rupture + ouvertes le lundi matin
--     Critères combinés : prix, disponibilité, horaires
SELECT
    s.nom_enseigne,
    s.ville,
    r.prix AS prix_gazole
FROM STATION s
JOIN RELEVE_PRIX r ON r.id_station = s.id_station
JOIN CARBURANT c   ON c.id_carburant = r.id_carburant AND c.nom = 'Gazole'
JOIN HORAIRE h     ON h.id_station = s.id_station AND h.jour_semaine = 0
WHERE r.prix < (
        SELECT AVG(r2.prix)
        FROM RELEVE_PRIX r2
        JOIN CARBURANT c2 ON c2.id_carburant = r2.id_carburant
        WHERE c2.nom = 'Gazole'
  )
  AND s.id_station NOT IN (
        SELECT id_station FROM RUPTURE
        JOIN CARBURANT c3 ON c3.id_carburant = RUPTURE.id_carburant
        WHERE c3.nom = 'Gazole' AND date_fin IS NULL
  )
  AND (h.ouverture_24h = TRUE OR h.heure_ouverture <= '08:00')
  AND r.date_releve = (
        SELECT MAX(r3.date_releve)
        FROM RELEVE_PRIX r3
        WHERE r3.id_station   = r.id_station
          AND r3.id_carburant = r.id_carburant
  )
ORDER BY r.prix ASC;
