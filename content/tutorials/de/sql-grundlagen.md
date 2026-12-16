---
title: "Tutorial: SQL-Grundlagen mit PostgreSQL"
---
**Prinzip aus den Folien:** Eine Abfrage beschreibt, **was** Sie wollen, nicht wie die Datenbank es findet (VL 2). **Voraussetzung:** Die Datenbank läuft (Tutorial [Docker Compose](docker-compose.html)) und ist mit `01_ddl.sql` und `02_inserts.sql` gefüllt. **Werkzeug:** `psql`, DBeaver oder pgAdmin.

## 1. Verbinden

```bash
docker compose exec db psql -U agrar -d agrar
```

Nützliche `psql`-Befehle: `\dt` listet die Tabellen, `\d schlag` zeigt eine Tabelle, `\q` beendet. SQL-Befehle enden mit einem Semikolon.

## 2. SELECT, WHERE, ORDER BY

```sql
SELECT bezeichnung, flaeche_ha
FROM schlag
WHERE flaeche_ha >= 13
ORDER BY bezeichnung;
```

`SELECT` wählt Spalten, `FROM` die Tabelle, `WHERE` filtert Zeilen, `ORDER BY` sortiert.

## 3. JOIN: Tabellen über Schlüssel verbinden

Welche Kultur steht 2026 auf welchem Schlag?

```sql
SELECT s.bezeichnung, k.name AS kultur, s.flaeche_ha
FROM schlag s
JOIN anbau a USING (schlag_id)
JOIN kultur k USING (kultur_id)
WHERE a.jahr = 2026
ORDER BY s.schlag_id;
```

Der **Alias** (`s`, `a`, `k`) kürzt Tabellennamen ab. `USING (schlag_id)` verbindet über die gleichnamige Spalte. Ein `JOIN` liefert nur Zeilen, die auf beiden Seiten einen Partner haben (INNER JOIN).

## 4. GROUP BY: Gruppen auswerten

```sql
SELECT k.name AS kultur, COUNT(*) AS schlaege, SUM(s.flaeche_ha) AS ha
FROM schlag s
JOIN anbau a USING (schlag_id)
JOIN kultur k USING (kultur_id)
WHERE a.jahr = 2026
GROUP BY k.name
ORDER BY ha DESC;
```

Ergebnis: vier Kulturen mit je 3 Schlägen und 40,50 ha. Jede Spalte im `SELECT`, die keine Aggregatfunktion (`COUNT`, `SUM`, `AVG`) ist, muss im `GROUP BY` stehen.

## 5. LEFT JOIN und NOT EXISTS: Was fehlt?

Schläge ohne Düngung finden Sie, indem Sie nach fehlenden Partnern fragen:

```sql
SELECT s.bezeichnung
FROM schlag s
WHERE NOT EXISTS (
  SELECT 1 FROM massnahme m
  WHERE m.schlag_id = s.schlag_id AND m.art = 'Düngung')
ORDER BY s.schlag_id;
```

Das sind in den Beispieldaten die Schläge 5 bis 12. Ein `INNER JOIN` könnte sie nicht liefern, weil ihnen der Partner fehlt. Ein `LEFT JOIN` behält alle Zeilen der linken Tabelle und füllt fehlende Partner mit `NULL`.

## 6. Rechnen und Fensterfunktion

Stickstoff in kg N/ha berechnet sich aus der Produktmenge und dem N-Gehalt. Die Fensterfunktion `SUM(...) OVER` bildet die laufende Summe je Schlag, ohne Zeilen zusammenzufassen:

```sql
SELECT s.bezeichnung, m.datum, b.name,
       m.menge_kg_ha * b.n_gehalt_prozent / 100 AS n_kg_ha,
       SUM(m.menge_kg_ha * b.n_gehalt_prozent / 100)
         OVER (PARTITION BY m.schlag_id ORDER BY m.datum) AS n_kumuliert
FROM massnahme m
JOIN schlag s USING (schlag_id)
JOIN betriebsmittel b USING (mittel_id)
WHERE m.art = 'Düngung'
ORDER BY s.schlag_id, m.datum;
```

Auf Schlag 1 ergeben sich 67,5 und danach kumuliert 121,5 kg N/ha.

## 7. Daten ändern und Regeln der Datenbank

```sql
BEGIN;
INSERT INTO massnahme (schlag_id, datum, art, mittel_id, menge_kg_ha)
VALUES (1, '2026-06-01', 'Düngung', 1, -5);
ROLLBACK;
```

Die negative Menge verletzt die `CHECK`-Bedingung `menge_kg_ha >= 0`, und PostgreSQL meldet einen Fehler. Eine **Transaktion** (`BEGIN … COMMIT`) fasst Änderungen zusammen: mit `ROLLBACK` verwerfen Sie alles, mit `COMMIT` übernehmen Sie es. Constraints sind die günstigste Qualitätssicherung (VL 2).

## 8. Index und EXPLAIN

```sql
EXPLAIN ANALYZE
SELECT * FROM massnahme WHERE schlag_id = 3 ORDER BY datum;
```

`EXPLAIN ANALYZE` zeigt, wie die Datenbank die Abfrage ausführt und wie lange es dauert. Ein *Seq Scan* liest die ganze Tabelle, ein *Index Scan* springt direkt zu den Treffern. Bei zwölf Schlägen ist der Unterschied winzig, bei Millionen Messwerten entscheidend.

## Typische Stolpersteine

- **Fehlendes Semikolon:** `psql` wartet auf mehr Eingabe (Eingabezeile `-#`). Semikolon eintippen.
- **„column must appear in the GROUP BY clause“:** Eine nicht aggregierte Spalte fehlt im `GROUP BY`.
- **Doppelte Zeilen nach einem JOIN:** Die Verbindung ist nicht eindeutig (zum Beispiel mehrere Maßnahmen je Schlag). Prüfen Sie, auf welcher Seite „viele“ stehen.
- **Zeichenketten:** Text steht in einfachen Anführungszeichen (`'Düngung'`), doppelte Anführungszeichen sind für Spaltennamen.

**Weiter:** [PostgreSQL aus Python](sql-python.html) · [PostGIS](postgis.html) · [Folien VL 2](../folien/vl02.html) · [Lernpfad Übung 1](../lernpfade/pfad-01.html)
