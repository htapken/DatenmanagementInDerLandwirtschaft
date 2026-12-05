**Lernziel:** Schlagdaten über eine versionierte, abgesicherte Schnittstelle bereitstellen, einen OGC-API-Features-ähnlichen Endpunkt anbieten und Metadaten ausliefern.

**Voraussetzung:** Datenbank aus Übung 1 (Tabelle `massnahme`), `hof_hasetal.gpkg`, `ertrag_schlag1.csv`. Pakete: `fastapi`, `httpx`, `geopandas`, `sqlalchemy`, `psycopg`.

## Aufgaben

1.  Entwerfen Sie die Schnittstelle „Hof Hasetal API“ mit den Pfaden `/v1/schlaege` (Liste mit Filter `kultur`, Seitenaufteilung über `limit` und `offset`), `/v1/schlaege/{id}` (GeoJSON-Feature in EPSG:4326) und `/v1/schlaege/{id}/massnahmen` (aus der Datenbank, optional ab einem Datum).
2.  Sichern Sie die Pfade mit einem API-Schlüssel im Header `X-API-Key` ab: 401 ohne Schlüssel, 403 bei falschem Schlüssel.
3.  Ergänzen Sie einen Endpunkt `/collections/schlaege/items` im Stil von OGC API – Features mit den Parametern `limit` und `bbox` sowie den Feldern `numberMatched` und `numberReturned`. Ein ungültiger `bbox` liefert 400.
4.  Liefern Sie unter `/v1/metadata/ertrag` Metadaten zum Ertragsdatensatz (Titel, Ersteller, Datum, CRS, Zeitbezug, Einheiten, Lizenz, Hash, Zeilenzahl).
5.  Testen Sie alle Pfade mit dem `TestClient`, einschließlich der Fehlerfälle, und lesen Sie die OpenAPI-Beschreibung aus.
6.  Diskutieren Sie: Was fehlt für den Produktivbetrieb?

## Hilfen

GeoJSON verlangt Koordinaten in Grad (Länge, Breite). Parameter gehören gebunden in SQL, nicht zusammengesetzt. Eine Obergrenze für `limit` legen Sie mit `Query(..., le=100)` fest.

## Abgabe

`api.py`, Testskript mit Ausgaben und eine halbe Seite zu Aufgabe 6.
