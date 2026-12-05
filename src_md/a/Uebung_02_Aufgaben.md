**Lernziel:** Koordinatensysteme sicher handhaben und Flächen korrekt berechnen.

**Daten:** `hof_hasetal.gpkg`.

## Aufgaben

1.  Laden Sie `hof_hasetal.gpkg` mit GeoPandas. Geben Sie Koordinatensystem (EPSG-Code), Anzahl der Objekte, Geometrietyp, Ausdehnung und Gültigkeit aller Geometrien aus.
2.  Berechnen Sie die Fläche von Schlag 1 in EPSG:25832, EPSG:3035, EPSG:3857 und EPSG:4326 sowie geodätisch (`pyproj.Geod`). Tabellieren Sie die Ergebnisse in ha und erklären Sie die Abweichungen.
3.  Transformieren Sie den Punkt Dom Osnabrück (52,2799° N, 8,0472° E) nach EPSG:25832 und berechnen Sie seinen Abstand zum Schwerpunkt von Schlag 1 in Metern. Welcher Schlag liegt dem Punkt am nächsten?
4.  Exportieren Sie die Schläge als GeoJSON (EPSG:4326) und als Shapefile. Vergleichen Sie Dateigrößen und Spaltennamen mit dem GeoPackage und erklären Sie Unterschiede.
5.  Erzeugen Sie ein ungültiges Polygon (Schleife, „Schmetterling“), prüfen Sie `is_valid` und reparieren Sie es mit `make_valid`. Was geschieht mit der Fläche?

## Hilfen

Achten Sie auf die Reihenfolge Länge/Breite bei Punkten. `to_crs` transformiert ganze GeoDataFrames. Eine Fläche in Grad ist keine Fläche in Hektar.

## Abgabe

Notebook mit Tabelle der Flächen, Begründung der Abweichungen und kurzem Vergleich der Dateiformate.
