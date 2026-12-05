**Lernziel:** Auftragsdaten im ISO-XML-Format lesen, ein Maschinenprotokoll georeferenzieren und auf Plausibilität prüfen.

**Daten:** `TASKDATA.XML` (12 Schläge, 12 Aufträge) und `protokoll_schlag3.csv` (Düngerstreuer, Soll 120 kg N/ha, vereinfachtes Zeitprotokoll).

## Aufgaben

1.  Lesen Sie `TASKDATA.XML` mit `xml.etree.ElementTree`. Bauen Sie aus den `PFD`-Elementen ein GeoDataFrame (Schlag, Fläche laut Datei, Polygon aus den `PNT`-Punkten, EPSG:4326). Vergleichen Sie die Flächenangabe der Datei mit der aus der Geometrie berechneten Fläche (in EPSG:25832).
2.  Verknüpfen Sie die Aufträge (`TSK`) über die Schlagreferenz mit den Schlägen.
3.  Laden Sie `protokoll_schlag3.csv`, wandeln Sie es in ein GeoDataFrame um und projizieren Sie nach EPSG:25832.
4.  Prüfen Sie die Plausibilität: Liegen alle Punkte im Schlag? Wie lang ist der Auftrag? Wie lang ist die gefahrene Strecke (ohne Wenden), und stimmt die aus Weg und Zeit berechnete Geschwindigkeit mit der protokollierten überein? Wie viele Fahrspuren wurden gefahren?
5.  Berechnen Sie die ausgebrachte Gesamtmenge, den Anteil der Punkte mit mehr als 10 % Abweichung vom Soll und den Abdeckungsgrad (Strecke × Arbeitsbreite 24 m / Schlagfläche).
6.  Stellen Sie die Ausbringmenge als Spurkarte dar (Punkte, eingefärbt nach Menge, mit Schlagumriss).

## Hilfen

In ISO-XML steht die Breite in `C` und die Länge in `D`. Wenden erkennen Sie an großen Sprüngen zwischen aufeinanderfolgenden Punkten.

## Abgabe

Notebook mit Tabelle der Prüfungen, Spurkarte und kurzer Bewertung des Protokolls.
