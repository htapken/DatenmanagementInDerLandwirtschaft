---
title: "Tutorial: räumliche Abfragen mit PostGIS"
---
**Prinzip aus den Folien:** Erst die fachliche Frage, dann Prädikat oder Operation. Typ und Koordinatensystem stehen im Schema (VL 4). **Voraussetzung:** Datenbank mit PostGIS (Tutorial [Docker Compose](docker-compose.html)), gefüllt mit `01_ddl.sql` und `02_inserts.sql`. **Grundlagen:** [SQL-Grundlagen](sql-grundlagen.html).

## 1. Geometrie im Schema

```sql
CREATE TABLE gewaesser (name TEXT, geom geometry(LineString, 25832));
```

`geometry(LineString, 25832)` legt Typ und SRID fest. Ein Punkt in dieser Spalte oder eine Geometrie mit SRID 4326 wird mit einer Fehlermeldung abgewiesen, Fehler fallen also sofort auf. `25832` ist ETRS89/UTM 32N, ein **metrisches** System, in dem man Flächen und Abstände direkt berechnen darf (VL 3).

## 2. Prüfen, was in der Datenbank liegt

```sql
SELECT bezeichnung, ST_SRID(geom), GeometryType(geom), ST_IsValid(geom)
FROM schlag LIMIT 3;
SELECT ROUND((ST_Area(geom) / 10000)::numeric, 2) AS ha FROM schlag WHERE schlag_id = 1;
```

`ST_Area` liefert Quadratmeter, geteilt durch 10.000 ergeben sich Hektar. Für Schlag 1 sind das 13,50 ha.

## 3. Verschneiden: Bodenanteile je Schlag

```sql
SELECT s.bezeichnung, b.bodenart,
  ROUND((SUM(ST_Area(ST_Intersection(s.geom, b.geom))) / 10000)::numeric, 2) AS ha
FROM schlag s
JOIN boden b ON ST_Intersects(s.geom, b.geom)
GROUP BY s.schlag_id, s.bezeichnung, b.bodenart
HAVING SUM(ST_Area(ST_Intersection(s.geom, b.geom))) > 1
ORDER BY s.schlag_id, ha DESC;
```

`ST_Intersects` ist ein **Prädikat** (wahr oder falsch), `ST_Intersection` eine **Operation**, die eine neue Geometrie erzeugt. `HAVING … > 1` filtert Schläge heraus, die eine Bodenfläche nur berühren: Der Schnitt zweier Flächen, die sich nur am Rand berühren, ist eine Linie mit der Fläche 0. Die Schläge 2, 6 und 10 liegen je zur Hälfte auf zwei Bodenarten.

## 4. Puffer: Gewässerrandstreifen

```sql
WITH streifen AS (
  SELECT ST_Buffer(ST_Union(geom), 20) AS geom FROM gewaesser
)
SELECT s.bezeichnung,
  ROUND((ST_Area(ST_Intersection(s.geom, st.geom)) / 10000)::numeric, 2) AS ha_im_streifen
FROM schlag s
JOIN streifen st ON ST_Intersects(s.geom, st.geom)
ORDER BY s.schlag_id;
```

Die Pufferbreite steht in Einheiten des Koordinatensystems, hier Meter. Deshalb ist ein Puffer nur in einem metrischen System sinnvoll. `WITH … AS` (Common Table Expression) benennt ein Zwischenergebnis. Für Schlag 1 ergeben sich 1,23 ha im Streifen.

## 5. Nächster Nachbar

```sql
SELECT s.bezeichnung, g.name,
  ROUND(ST_Distance(s.geom, g.geom)::numeric) AS abstand_m
FROM schlag s
CROSS JOIN LATERAL (
  SELECT name, geom FROM gewaesser ORDER BY geom <-> s.geom LIMIT 1
) g
ORDER BY abstand_m, s.schlag_id;
```

Der Operator `<->` sortiert nach Abstand und nutzt den Raumindex. Das ist deutlich schneller, als alle Abstände zu berechnen und zu sortieren. Schläge, die den Bach schneiden, haben 0 m Abstand.

## 6. Der Raumindex (GIST)

```sql
CREATE INDEX schlag_geom_idx ON schlag USING GIST (geom);
EXPLAIN ANALYZE
SELECT COUNT(*) FROM schlag s JOIN boden b ON ST_Intersects(s.geom, b.geom);
```

Der GIST-Index prüft zuerst nur Hüllrechtecke in einer Baumstruktur und danach für die Kandidaten die exakte Geometrie. Bei Millionen von Objekten macht er räumliche Verbunde erst praktikabel (in der Vorlesung: Faktor 44 bei 500.000 Punkten). Der Preis ist zusätzlicher Speicher.

## 7. Daten aus GeoPandas laden

```python
import geopandas as gpd
from sqlalchemy import create_engine
engine = create_engine("postgresql+psycopg://agrar:agrar@localhost:5432/agrar")
g = gpd.read_file("daten/gewaesser.gpkg")
g.to_postgis("gewaesser_neu", engine, if_exists="replace")
```

Das Kommandozeilenwerkzeug `ogr2ogr` leistet dasselbe für große Dateien. Prüfen Sie nach dem Laden das Koordinatensystem mit `ST_SRID`.

## Typische Stolpersteine

- **„Operation on mixed SRID geometries“:** Die Geometrien haben verschiedene Koordinatensysteme. Mit `ST_Transform(geom, 25832)` angleichen.
- **Fläche 0 bei einem Schnitt:** Die Flächen berühren sich nur. Filtern Sie mit `HAVING` oder prüfen Sie vorher mit `ST_Overlaps`.
- **Langsame Verbunde:** Es fehlt ein GIST-Index, oder die Abfrage nutzt eine Funktion, die ihn umgeht.
- **Ungültige Geometrie:** `ST_IsValid` prüfen, mit `ST_MakeValid` reparieren.

**Weiter:** [GeoPandas, Shapely und pyproj](geopandas.html) · [Folien VL 4](../folien/vl04.html) · [Lernpfad Übung 3](../lernpfade/pfad-03.html)
