-- Lizenz: CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück (https://creativecommons.org/licenses/by/4.0/)
-- Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken, Hochschule Osnabrück
-- Beispieldatenbank Hof Hasetal (fiktiv, alle Daten synthetisch), PostgreSQL 16 mit PostGIS
-- 10_vl12_befehle.sql: alle SQL-Befehle aus den Folien von Vorlesung 12
-- Reihenfolge: 01_ddl.sql, 02_inserts.sql (und für VL 6: 03_inserts_messung.sql)

-- ---------------------------------------------------------
-- Folie: Text zu SQL: Frage, Abfrage, Ergebnis
-- Frage: Wie viel Stickstoff wurde 2026 je Schlag gedüngt?
SELECT m.schlag_id,
  SUM(m.menge_kg_ha * b.n_gehalt_prozent / 100)
    AS n_kg_ha
FROM massnahme m
JOIN betriebsmittel b USING (mittel_id)
WHERE m.art = 'Düngung'
GROUP BY m.schlag_id ORDER BY 1;

-- ---------------------------------------------------------
-- Folie: Wenn das Modell Spalten erfindet
-- (zeigt absichtlich Fehlermeldungen; zum Ausprobieren die Kommentarzeichen entfernen)
-- SELECT schlag_id, SUM(duenger_menge)
-- FROM massnahme GROUP BY 1;
-- ERROR:  column "duenger_menge" does not exist
-- -- Lesezugriff erzwingen:
-- BEGIN READ ONLY;
-- DELETE FROM massnahme;
-- ERROR:  cannot execute DELETE in a read-only transaction
