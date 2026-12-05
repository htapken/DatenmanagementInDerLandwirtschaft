**Learning goal:** Provide field data through a versioned, secured interface, offer an endpoint similar to OGC API Features and deliver metadata.

**Prerequisite:** Database from exercise 1 (table `massnahme`), `hof_hasetal.gpkg`, `ertrag_schlag1.csv`. Packages: `fastapi`, `httpx`, `geopandas`, `sqlalchemy`, `psycopg`.

## Tasks

1.  Design the interface "Hof Hasetal API" with the paths `/v1/schlaege` (list with filter `kultur`, pagination via `limit` and `offset`), `/v1/schlaege/{id}` (GeoJSON feature in EPSG:4326) and `/v1/schlaege/{id}/massnahmen` (from the database, optionally from a date onward).
2.  Secure the paths with an API key in the header `X-API-Key`: 401 without a key, 403 with a wrong key.
3.  Add an endpoint `/collections/schlaege/items` in the style of OGC API – Features with the parameters `limit` and `bbox` and the fields `numberMatched` and `numberReturned`. An invalid `bbox` returns 400.
4.  Deliver metadata on the yield data set under `/v1/metadata/ertrag` (title, creator, date, CRS, temporal reference, units, licence, hash, row count).
5.  Test all paths with the `TestClient`, including the error cases, and read out the OpenAPI description.
6.  Discuss: what is missing for production operation?

## Hints

GeoJSON requires coordinates in degrees (longitude, latitude). Parameters belong bound in SQL, not concatenated. Set an upper limit for `limit` with `Query(..., le=100)`.

## Submission

`api.py`, test script with outputs and half a page on task 6.
