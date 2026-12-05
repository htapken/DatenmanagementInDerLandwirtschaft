**Learning goal:** Formulate spatial queries in PostGIS and measure the benefit of a spatial index. The prerequisite is the database from exercise 1.

**Data:** `hof_hasetal.gpkg`, `gewaesser.gpkg` (one line), `boden.gpkg` (three soil types).

## Tasks

1.  Add a geometry column `geom geometry(Polygon, 25832)` to the table `schlag` and take over the field geometries from the GeoPackage. Create a GIST index.
2.  Load the additional layers `gewaesser` and `boden` into the database.
3.  Determine the area shares of the soil types per field (ha and percent).
4.  Determine per field the area that lies within a 20 m riparian buffer strip (ha and percent).
5.  Determine for each field the distance to the nearest water body (nearest-neighbour query with `<->`).
6.  Measure the effect of the spatial index: generate 500,000 random points, count the points in field 1 with `EXPLAIN ANALYZE` without and with the GIST index and compare the execution time.

## Hints

`ST_Intersects` also returns fields that merely touch. For the buffer strip, first form a common buffer area. `generate_series` with `ST_MakePoint` is suitable for random points.

## Submission

SQL scripts, result tables, both execution plans with times and a short comment.
