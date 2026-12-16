---
title: "Tutorial: SQL basics with PostgreSQL"
---
**Principle from the slides:** a query describes **what** you want, not how the database finds it (L2). **Prerequisite:** the database is running (tutorial [Docker Compose](docker-compose.html)) and filled with `01_ddl.sql` and `02_inserts.sql`. **Tool:** `psql`, DBeaver or pgAdmin.

## 1. Connect

```bash
docker compose exec db psql -U agrar -d agrar
```

Useful `psql` commands: `\dt` lists the tables, `\d schlag` shows a table, `\q` quits. SQL commands end with a semicolon.

## 2. SELECT, WHERE, ORDER BY

```sql
SELECT bezeichnung, flaeche_ha
FROM schlag
WHERE flaeche_ha >= 13
ORDER BY bezeichnung;
```

`SELECT` chooses columns, `FROM` the table, `WHERE` filters rows, `ORDER BY` sorts.

## 3. JOIN: connect tables via keys

Which crop stands on which field in 2026?

```sql
SELECT s.bezeichnung, k.name AS kultur, s.flaeche_ha
FROM schlag s
JOIN anbau a USING (schlag_id)
JOIN kultur k USING (kultur_id)
WHERE a.jahr = 2026
ORDER BY s.schlag_id;
```

The **alias** (`s`, `a`, `k`) abbreviates table names. `USING (schlag_id)` joins via the column of the same name. A `JOIN` returns only rows that have a partner on both sides (INNER JOIN).

## 4. GROUP BY: evaluate groups

```sql
SELECT k.name AS kultur, COUNT(*) AS schlaege, SUM(s.flaeche_ha) AS ha
FROM schlag s
JOIN anbau a USING (schlag_id)
JOIN kultur k USING (kultur_id)
WHERE a.jahr = 2026
GROUP BY k.name
ORDER BY ha DESC;
```

Result: four crops with 3 fields each and 40.50 ha. Every column in the `SELECT` that is not an aggregate function (`COUNT`, `SUM`, `AVG`) must appear in the `GROUP BY`.

## 5. LEFT JOIN and NOT EXISTS: what is missing?

You find fields without fertilising by asking for missing partners:

```sql
SELECT s.bezeichnung
FROM schlag s
WHERE NOT EXISTS (
  SELECT 1 FROM massnahme m
  WHERE m.schlag_id = s.schlag_id AND m.art = 'Düngung')
ORDER BY s.schlag_id;
```

In the sample data these are fields 5 to 12. An `INNER JOIN` could not deliver them because they lack a partner. A `LEFT JOIN` keeps all rows of the left table and fills missing partners with `NULL`.

## 6. Calculating and window function

Nitrogen in kg N/ha is computed from the product quantity and the N content. The window function `SUM(...) OVER` forms the running sum per field without collapsing rows:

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

For field 1 this gives 67.5 and then cumulatively 121.5 kg N/ha.

## 7. Changing data and database rules

```sql
BEGIN;
INSERT INTO massnahme (schlag_id, datum, art, mittel_id, menge_kg_ha)
VALUES (1, '2026-06-01', 'Düngung', 1, -5);
ROLLBACK;
```

The negative quantity violates the `CHECK` condition `menge_kg_ha >= 0` and PostgreSQL reports an error. A **transaction** (`BEGIN … COMMIT`) groups changes: with `ROLLBACK` you discard everything, with `COMMIT` you keep it. Constraints are the cheapest quality assurance (L2).

## 8. Index and EXPLAIN

```sql
EXPLAIN ANALYZE
SELECT * FROM massnahme WHERE schlag_id = 3 ORDER BY datum;
```

`EXPLAIN ANALYZE` shows how the database executes the query and how long it takes. A *seq scan* reads the whole table, an *index scan* jumps directly to the hits. With twelve fields the difference is tiny, with millions of measurements it is decisive.

## Typical pitfalls

- **Missing semicolon:** `psql` waits for more input (prompt `-#`). Type the semicolon.
- **"column must appear in the GROUP BY clause":** a non-aggregated column is missing in the `GROUP BY`.
- **Duplicate rows after a JOIN:** the join is not unique (for example several operations per field). Check on which side "many" stands.
- **Strings:** text goes in single quotes (`'Düngung'`), double quotes are for column names.

**Next:** [PostgreSQL from Python](sql-python.html) · [PostGIS](postgis.html) · [Slides L2](../folien/vl02.html) · [Learning path, exercise 1](../lernpfade/pfad-01.html)
