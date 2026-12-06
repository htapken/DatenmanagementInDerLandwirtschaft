-- Lizenz: CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück (https://creativecommons.org/licenses/by/4.0/)
-- Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken, Hochschule Osnabrück
-- Beispieldatenbank Hof Hasetal (fiktiv, alle Daten synthetisch), PostgreSQL 16 mit PostGIS
-- 10_vl04_befehle.sql: alle SQL-Befehle aus den Folien von Vorlesung 4
-- Reihenfolge: 01_ddl.sql, 02_inserts.sql (und für VL 6: 03_inserts_messung.sql)

-- ---------------------------------------------------------
-- Folie: Bodenanteile in SQL
SELECT s.bezeichnung, b.bodenart,
  ROUND((SUM(ST_Area(
    ST_Intersection(s.geom, b.geom))) / 10000)
    ::numeric, 2) AS ha
FROM schlag s
JOIN boden b ON ST_Intersects(s.geom, b.geom)
GROUP BY s.schlag_id, s.bezeichnung, b.bodenart
HAVING SUM(ST_Area(
  ST_Intersection(s.geom, b.geom))) > 1
ORDER BY s.schlag_id, ha DESC;

-- ---------------------------------------------------------
-- Folie: Randstreifen in SQL
WITH streifen AS (
  SELECT ST_Buffer(ST_Union(geom), 20) AS geom
  FROM gewaesser
)
SELECT s.bezeichnung,
  ROUND((ST_Area(ST_Intersection(s.geom, st.geom))
    / 10000)::numeric, 2) AS ha_im_streifen
FROM schlag s
JOIN streifen st ON ST_Intersects(s.geom, st.geom)
ORDER BY s.schlag_id;

-- ---------------------------------------------------------
-- Folie: Nächster Nachbar: Abstand zum Bach mit KNN
SELECT s.bezeichnung, g.name,
  ROUND(ST_Distance(s.geom, g.geom)::numeric)
    AS abstand_m
FROM schlag s
CROSS JOIN LATERAL (
  SELECT name, geom FROM gewaesser
  ORDER BY geom <-> s.geom LIMIT 1
) g
ORDER BY abstand_m, s.schlag_id;
