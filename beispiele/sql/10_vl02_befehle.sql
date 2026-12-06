-- Lizenz: CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück (https://creativecommons.org/licenses/by/4.0/)
-- Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken, Hochschule Osnabrück
-- Beispieldatenbank Hof Hasetal (fiktiv, alle Daten synthetisch), PostgreSQL 16 mit PostGIS
-- 10_vl02_befehle.sql: alle SQL-Befehle aus den Folien von Vorlesung 2
-- Reihenfolge: 01_ddl.sql, 02_inserts.sql (und für VL 6: 03_inserts_messung.sql)

-- ---------------------------------------------------------
-- Folie: Beispiel: Eine Frage über fünf Tabellen
SELECT s.bezeichnung, k.name AS kultur, s.flaeche_ha,
       SUM(m.menge_kg_ha * b.n_gehalt_prozent / 100) AS n_kg_ha,
       SUM(m.menge_kg_ha * b.n_gehalt_prozent / 100)
         * s.flaeche_ha AS n_gesamt_kg
FROM schlag s
JOIN anbau a USING (schlag_id)
JOIN kultur k USING (kultur_id)
JOIN massnahme m USING (schlag_id)
JOIN betriebsmittel b USING (mittel_id)
WHERE s.schlag_id = 3 AND a.jahr = 2026
  AND m.art = 'Düngung'
GROUP BY s.schlag_id, s.bezeichnung, k.name, s.flaeche_ha;

-- ---------------------------------------------------------
-- Folie: Das Datenbankschema in SQL (Auszug)
-- (steht bereits in 01_ddl.sql)
-- CREATE TABLE schlag (
--   schlag_id   INT PRIMARY KEY,
--   betrieb_id  INT NOT NULL
--               REFERENCES betrieb(betrieb_id),
--   bezeichnung TEXT NOT NULL UNIQUE,
--   flaeche_ha  NUMERIC(8,2) NOT NULL
--               CHECK (flaeche_ha > 0)
-- );
-- CREATE TABLE anbau (
--   anbau_id  SERIAL PRIMARY KEY,
--   schlag_id INT NOT NULL REFERENCES schlag(schlag_id),
--   jahr      INT NOT NULL,
--   kultur_id INT NOT NULL REFERENCES kultur(kultur_id),
--   UNIQUE (schlag_id, jahr)
-- );

-- ---------------------------------------------------------
-- Folie: SQL Grundlagen: SELECT, JOIN, WHERE
SELECT s.bezeichnung, s.flaeche_ha,
       k.name AS kultur
FROM schlag s
JOIN anbau a USING (schlag_id)
JOIN kultur k USING (kultur_id)
WHERE a.jahr = 2026
ORDER BY s.schlag_id
LIMIT 5;

-- ---------------------------------------------------------
-- Folie: JOIN: Tabellen über Schlüssel verbinden
-- (Fragment, kein vollständiger Befehl)
-- FROM schlag s
-- JOIN anbau a USING (schlag_id)
-- JOIN kultur k USING (kultur_id)

-- ---------------------------------------------------------
-- Folie: INNER JOIN gegen LEFT JOIN: Schläge ohne Düngung
SELECT s.bezeichnung,
       COUNT(m.massnahme_id) AS duengungen
FROM schlag s
LEFT JOIN massnahme m
  ON m.schlag_id = s.schlag_id
 AND m.art = 'Düngung'
GROUP BY s.schlag_id, s.bezeichnung
ORDER BY s.schlag_id;

-- ---------------------------------------------------------
-- Folie: Aggregation: Fläche je Kultur
SELECT k.name, COUNT(*) AS schlaege,
       SUM(s.flaeche_ha) AS ha
FROM anbau a
JOIN kultur k USING (kultur_id)
JOIN schlag s USING (schlag_id)
WHERE a.jahr = 2026
GROUP BY k.name
ORDER BY ha DESC;

-- ---------------------------------------------------------
-- Folie: Fensterfunktion: kumulierte Stickstoffmenge
SELECT m.schlag_id, m.datum,
  m.menge_kg_ha * b.n_gehalt_prozent / 100
    AS n_kg_ha,
  SUM(m.menge_kg_ha * b.n_gehalt_prozent / 100)
    OVER (PARTITION BY m.schlag_id
          ORDER BY m.datum) AS n_kumuliert
FROM massnahme m
JOIN betriebsmittel b USING (mittel_id)
WHERE m.art = 'Düngung'
ORDER BY m.schlag_id, m.datum;

-- ---------------------------------------------------------
-- Folie: Unterabfrage: Schläge ohne Düngung 2026
SELECT s.bezeichnung
FROM schlag s
WHERE NOT EXISTS (
  SELECT 1 FROM massnahme m
  WHERE m.schlag_id = s.schlag_id
    AND m.art = 'Düngung'
    AND EXTRACT(YEAR FROM m.datum) = 2026)
ORDER BY s.schlag_id;

-- ---------------------------------------------------------
-- Folie: Transaktion im Test: ROLLBACK nimmt alles zurück
BEGIN;
INSERT INTO massnahme(schlag_id, datum, art,
                      mittel_id, menge_kg_ha)
VALUES (1, '2026-06-01', 'Düngung', 1, 100);
SELECT count(*) FROM massnahme;   -- 7
ROLLBACK;
SELECT count(*) FROM massnahme;   -- 6

-- ---------------------------------------------------------
-- Folie: Zeitreihen: Tagesmittel mit SQL
SELECT sensor_id,
       date_trunc('day', ts) AS tag,
       ROUND(AVG(vwc)::numeric, 3) AS vwc_mittel,
       COUNT(*) AS n
FROM messung
WHERE sensor_id = 'schlag2_30cm'
GROUP BY 1, 2 ORDER BY 2;
