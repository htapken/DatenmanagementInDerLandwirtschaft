---
title: "Tutorial: spatial queries with PostGIS"
---
**Principle from the slides:** first the domain question, then predicate or operation. Type and coordinate system are in the schema (L4). **Prerequisite:** database with PostGIS (tutorial [Docker Compose](docker-compose.html)), filled with `01_ddl.sql` and `02_inserts.sql`. **Basics:** [SQL basics](sql-grundlagen.html).

## 1. Geometry in the schema

```sql
CREATE TABLE gewaesser (name TEXT, geom geometry(LineString, 25832));
```

`geometry(LineString, 25832)` fixes type and SRID. A point in this column or a geometry with SRID 4326 is rejected with an error message, so errors show up immediately. `25832` is ETRS89/UTM 32N, a **metric** system in which you may compute areas and distances directly (L3).

## 2. Check what is in the database

```sql
SELECT bezeichnung, ST_SRID(geom), GeometryType(geom), ST_IsValid(geom)
FROM schlag LIMIT 3;
SELECT ROUND((ST_Area(geom) / 10000)::numeric, 2) AS ha FROM schlag WHERE schlag_id = 1;
```

`ST_Area` returns square metres, divided by 10,000 gives hectares. For field 1 that is 13.50 ha.

## 3. Intersect: soil shares per field

```sql
SELECT s.bezeichnung, b.bodenart,
  ROUND((SUM(ST_Area(ST_Intersection(s.geom, b.geom))) / 10000)::numeric, 2) AS ha
FROM schlag s
JOIN boden b ON ST_Intersects(s.geom, b.geom)
GROUP BY s.schlag_id, s.bezeichnung, b.bodenart
HAVING SUM(ST_Area(ST_Intersection(s.geom, b.geom))) > 1
ORDER BY s.schlag_id, ha DESC;
```

`ST_Intersects` is a **predicate** (true or false), `ST_Intersection` an **operation** that creates a new geometry. `HAVING … > 1` filters out fields that only touch a soil area: the intersection of two areas that only touch at the edge is a line with area 0. Fields 2, 6 and 10 each lie half on two soil types.

## 4. Buffer: riparian strip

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

The buffer width is in units of the coordinate system, here metres. That is why a buffer only makes sense in a metric system. `WITH … AS` (common table expression) names an intermediate result. For field 1 this gives 1.23 ha in the strip.

## 5. Nearest neighbour

```sql
SELECT s.bezeichnung, g.name,
  ROUND(ST_Distance(s.geom, g.geom)::numeric) AS abstand_m
FROM schlag s
CROSS JOIN LATERAL (
  SELECT name, geom FROM gewaesser ORDER BY geom <-> s.geom LIMIT 1
) g
ORDER BY abstand_m, s.schlag_id;
```

The operator `<->` sorts by distance and uses the spatial index. That is much faster than computing and sorting all distances. Fields that cross the stream have a distance of 0 m.

## 6. The spatial index (GIST)

```sql
CREATE INDEX schlag_geom_idx ON schlag USING GIST (geom);
EXPLAIN ANALYZE
SELECT COUNT(*) FROM schlag s JOIN boden b ON ST_Intersects(s.geom, b.geom);
```

The GIST index first checks only bounding boxes in a tree structure and then the exact geometry for the candidates. With millions of objects it makes spatial joins practical in the first place (in the lecture: factor 44 with 500,000 points). The price is additional storage.

## 7. Load data from GeoPandas

```python
import geopandas as gpd
from sqlalchemy import create_engine
engine = create_engine("postgresql+psycopg://agrar:agrar@localhost:5432/agrar")
g = gpd.read_file("daten/gewaesser.gpkg")
g.to_postgis("gewaesser_neu", engine, if_exists="replace")
```

The command-line tool `ogr2ogr` does the same for large files. After loading, check the coordinate system with `ST_SRID`.

## Typical pitfalls

- **"Operation on mixed SRID geometries":** the geometries have different coordinate systems. Align them with `ST_Transform(geom, 25832)`.
- **Area 0 for an intersection:** the areas only touch. Filter with `HAVING` or check beforehand with `ST_Overlaps`.
- **Slow joins:** a GIST index is missing, or the query uses a function that bypasses it.
- **Invalid geometry:** check `ST_IsValid`, repair with `ST_MakeValid`.

**Next:** [GeoPandas, Shapely and pyproj](geopandas.html) · [Slides L4](../folien/vl04.html) · [Learning path, exercise 3](../lernpfade/pfad-03.html)
