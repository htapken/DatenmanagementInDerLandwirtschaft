**Lernziel:** Räumliche Abfragen in PostGIS formulieren und den Nutzen eines Raumindex messen. Voraussetzung ist die Datenbank aus Übung 1.

**Daten:** `hof_hasetal.gpkg`, `gewaesser.gpkg` (eine Linie), `boden.gpkg` (drei Bodenarten).

## Aufgaben

1.  Ergänzen Sie die Tabelle `schlag` um eine Geometriespalte `geom geometry(Polygon, 25832)` und übernehmen Sie die Schlaggeometrien aus dem GeoPackage. Legen Sie einen GIST-Index an.
2.  Laden Sie die Zusatzschichten `gewaesser` und `boden` in die Datenbank.
3.  Bestimmen Sie je Schlag die Flächenanteile der Bodenarten (ha und Prozent).
4.  Ermitteln Sie je Schlag die Fläche, die in einem 20-m-Gewässerrandstreifen liegt (ha und Prozent).
5.  Bestimmen Sie für jeden Schlag den Abstand zum nächsten Gewässer (Nächster-Nachbar-Abfrage mit `<->`).
6.  Messen Sie den Effekt des Raumindex: Erzeugen Sie 500.000 Zufallspunkte, zählen Sie die Punkte in Schlag 1 mit `EXPLAIN ANALYZE` ohne und mit GIST-Index und vergleichen Sie die Ausführungszeit.

## Hilfen

`ST_Intersects` liefert auch Schläge, die nur berühren. Bilden Sie für den Randstreifen zuerst eine gemeinsame Pufferfläche. Für Zufallspunkte eignet sich `generate_series` mit `ST_MakePoint`.

## Abgabe

SQL-Skripte, Ergebnistabellen, beide Ausführungspläne mit Zeiten und ein kurzer Kommentar.
