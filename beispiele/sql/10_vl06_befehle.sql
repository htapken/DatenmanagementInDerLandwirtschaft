-- Lizenz: CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück (https://creativecommons.org/licenses/by/4.0/)
-- Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken, Hochschule Osnabrück
-- Beispieldatenbank Hof Hasetal (fiktiv, alle Daten synthetisch), PostgreSQL 16 mit PostGIS
-- 10_vl06_befehle.sql: alle SQL-Befehle aus den Folien von Vorlesung 6
-- Reihenfolge: 01_ddl.sql, 02_inserts.sql (und für VL 6: 03_inserts_messung.sql)

-- ---------------------------------------------------------
-- Folie: Datenbankschema für Messwerte
-- (steht bereits in 01_ddl.sql)
-- CREATE TABLE messung (
--   sensor_id TEXT        NOT NULL,
--   ts        TIMESTAMPTZ NOT NULL,
--   vwc       DOUBLE PRECISION
--             CHECK (vwc BETWEEN 0 AND 0.7),
--   temp_c    DOUBLE PRECISION,
--   PRIMARY KEY (sensor_id, ts)
-- );
-- CREATE TABLE messung_abgelehnt (
--   id SERIAL PRIMARY KEY,
--   empfangen TIMESTAMPTZ NOT NULL DEFAULT now(),
--   topic TEXT, payload TEXT, grund TEXT);

-- ---------------------------------------------------------
-- Folie: Tagesmittel und Anzahl der Werte
SELECT date_trunc('day', ts) AS tag,
       ROUND(AVG(vwc)::numeric, 3) AS vwc_mittel,
       COUNT(*) AS n
FROM messung
WHERE sensor_id = 'schlag2_30cm'
GROUP BY 1 ORDER BY 1;

-- ---------------------------------------------------------
-- Folie: Lücken erkennen mit LAG
SELECT sensor_id, vorher AS letzte_messung,
       ts AS naechste_messung, ts - vorher AS luecke
FROM (
  SELECT sensor_id, ts,
    LAG(ts) OVER (PARTITION BY sensor_id ORDER BY ts)
      AS vorher
  FROM messung) t
WHERE ts - vorher > interval '30 minutes';

-- ---------------------------------------------------------
-- Folie: Festhängende Sensoren erkennen
SELECT sensor_id, MIN(ts) AS ab, MAX(ts) AS bis,
       COUNT(*) AS n
FROM (
  SELECT sensor_id, ts,
    MAX(vwc) OVER w - MIN(vwc) OVER w AS spanne,
    COUNT(*) OVER w AS anzahl
  FROM messung
  WINDOW w AS (PARTITION BY sensor_id ORDER BY ts
    ROWS BETWEEN 11 PRECEDING AND CURRENT ROW)) x
WHERE spanne = 0 AND anzahl = 12
GROUP BY sensor_id;
