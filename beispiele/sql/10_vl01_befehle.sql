-- Lizenz: CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück (https://creativecommons.org/licenses/by/4.0/)
-- Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken, Hochschule Osnabrück
-- Beispieldatenbank Hof Hasetal (fiktiv, alle Daten synthetisch), PostgreSQL 16 mit PostGIS
-- 10_vl01_befehle.sql: alle SQL-Befehle aus den Folien von Vorlesung 1
-- Reihenfolge: 01_ddl.sql, 02_inserts.sql (und für VL 6: 03_inserts_messung.sql)

-- ---------------------------------------------------------
-- Folie: Beispiel: Eine Frage an die Schlagkartei
SELECT s.bezeichnung,
  SUM(m.menge_kg_ha * b.n_gehalt_prozent / 100)
    AS n_kg_ha,
  SUM(m.menge_kg_ha * b.n_gehalt_prozent / 100)
    * s.flaeche_ha AS n_kg_gesamt
FROM massnahme m
JOIN betriebsmittel b USING (mittel_id)
JOIN schlag s USING (schlag_id)
WHERE m.art = 'Düngung'
GROUP BY s.schlag_id, s.bezeichnung,
         s.flaeche_ha;
