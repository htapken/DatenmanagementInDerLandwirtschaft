-- Lizenz: CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück (https://creativecommons.org/licenses/by/4.0/)
-- Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken, Hochschule Osnabrück
-- Beispieldatenbank Hof Hasetal (fiktiv, alle Daten synthetisch), PostgreSQL 16 mit PostGIS
-- 02_inserts.sql: Beispieldaten (nach 01_ddl.sql ausführen)
INSERT INTO betrieb(name) VALUES ('Hof Hasetal');
INSERT INTO kultur(name) VALUES ('Winterweizen'), ('Zuckerrüben'), ('Silomais'), ('Grünland');
INSERT INTO schlag(schlag_id, betrieb_id, bezeichnung, flaeche_ha, geom) VALUES
  (1, 1, 'Schlag 1', 13.50, ST_GeomFromText('POLYGON ((435310.6 5794007.4, 435289.1 5794456.9, 434989.4 5794442.6, 435010.9 5793993.1, 435310.6 5794007.4))', 25832)),
  (2, 1, 'Schlag 2', 13.50, ST_GeomFromText('POLYGON ((435697.6 5793998.4, 435702.4 5794448.4, 435402.4 5794451.6, 435397.6 5794001.6, 435697.6 5793998.4))', 25832)),
  (3, 1, 'Schlag 3', 13.50, ST_GeomFromText('POLYGON ((436113.8 5794009.8, 436085.6 5794458.9, 435786.2 5794440.2, 435814.4 5793991.1, 436113.8 5794009.8))', 25832)),
  (4, 1, 'Schlag 4', 13.50, ST_GeomFromText('POLYGON ((436507.7 5794005.3, 436492.2 5794455.0, 436192.3 5794444.7, 436207.8 5793995.0, 436507.7 5794005.3))', 25832)),
  (5, 1, 'Schlag 5', 13.50, ST_GeomFromText('POLYGON ((435283.7 5794549.9, 435315.5 5794998.8, 435016.3 5795020.1, 434984.5 5794571.2, 435283.7 5794549.9))', 25832)),
  (6, 1, 'Schlag 6', 13.50, ST_GeomFromText('POLYGON ((435718.1 5794573.2, 435680.8 5795021.7, 435381.9 5794996.8, 435419.2 5794548.3, 435718.1 5794573.2))', 25832)),
  (7, 1, 'Schlag 7', 13.50, ST_GeomFromText('POLYGON ((436110.1 5794567.1, 436089.6 5795016.6, 435789.9 5795002.9, 435810.4 5794553.4, 436110.1 5794567.1))', 25832)),
  (8, 1, 'Schlag 8', 13.50, ST_GeomFromText('POLYGON ((436511.0 5794567.8, 436488.6 5795017.2, 436189.0 5795002.2, 436211.4 5794552.8, 436511.0 5794567.8))', 25832)),
  (9, 1, 'Schlag 9', 13.50, ST_GeomFromText('POLYGON ((435285.1 5795110.7, 435314.3 5795559.8, 435014.9 5795579.3, 434985.7 5795130.2, 435285.1 5795110.7))', 25832)),
  (10, 1, 'Schlag 10', 13.50, ST_GeomFromText('POLYGON ((435698.0 5795118.7, 435701.9 5795568.7, 435402.0 5795571.3, 435398.1 5795121.3, 435698.0 5795118.7))', 25832)),
  (11, 1, 'Schlag 11', 13.50, ST_GeomFromText('POLYGON ((436094.9 5795116.7, 436105.0 5795566.6, 435805.1 5795573.3, 435795.0 5795123.4, 436094.9 5795116.7))', 25832)),
  (12, 1, 'Schlag 12', 13.50, ST_GeomFromText('POLYGON ((436516.3 5795131.8, 436482.8 5795580.5, 436183.7 5795558.2, 436217.2 5795109.5, 436516.3 5795131.8))', 25832));
INSERT INTO anbau(schlag_id, jahr, kultur_id) VALUES
  (1, 2026, 1),
  (2, 2026, 2),
  (3, 2026, 3),
  (4, 2026, 4),
  (5, 2026, 1),
  (6, 2026, 2),
  (7, 2026, 3),
  (8, 2026, 4),
  (9, 2026, 1),
  (10, 2026, 2),
  (11, 2026, 3),
  (12, 2026, 4);
INSERT INTO betriebsmittel(name, typ, n_gehalt_prozent) VALUES
  ('KAS 27', 'Dünger', 27.0), ('Harnstoff', 'Dünger', 46.0), ('Fungizid X', 'Pflanzenschutzmittel', NULL);
INSERT INTO massnahme(schlag_id, datum, art, mittel_id, menge_kg_ha) VALUES
  (1, '2026-03-10', 'Düngung', 1, 250), (1, '2026-04-20', 'Düngung', 1, 200), (1, '2026-05-15', 'Pflanzenschutz', 3, 1),
  (2, '2026-04-05', 'Düngung', 2, 150), (3, '2026-05-12', 'Düngung', 1, 444), (4, '2026-04-25', 'Düngung', 1, 300);
INSERT INTO gewaesser(name, geom) VALUES
  ('Haseufer-Bach', ST_GeomFromText('LINESTRING (434950.0 5794300.0, 435500.0 5794450.0, 436000.0 5794700.0, 436700.0 5794900.0)', 25832));
INSERT INTO boden(bodenart, geom) VALUES
  ('Sand', ST_GeomFromText('POLYGON ((435550.0 5793900.0, 435550.0 5795700.0, 434900.0 5795700.0, 434900.0 5793900.0, 435550.0 5793900.0))', 25832)),
  ('lehmiger Sand', ST_GeomFromText('POLYGON ((436150.0 5793900.0, 436150.0 5795700.0, 435550.0 5795700.0, 435550.0 5793900.0, 436150.0 5793900.0))', 25832)),
  ('Lehm', ST_GeomFromText('POLYGON ((436700.0 5793900.0, 436700.0 5795700.0, 436150.0 5795700.0, 436150.0 5793900.0, 436700.0 5793900.0))', 25832));
