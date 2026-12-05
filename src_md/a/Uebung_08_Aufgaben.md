**Lernziel:** Einen fehlerbehafteten Ertragsdatensatz mit dokumentierten Regeln bereinigen, die Wirkung belegen und eine Ertragskarte erzeugen.

**Daten:** `ertrag_schlag1.csv` (3.748 Punkte, Winterweizen, Ernte am 5. August 2026, synthetisch, mit eingebauten Fehlern) und `hof_hasetal.gpkg`.

## Aufgaben

1.  Prüfen Sie den Datensatz auf fehlende Werte, doppelte Zeitstempel und die zeitliche Ordnung.
2.  Berechnen Sie für jeden Punkt den Abstand zur Schlaggrenze (EPSG:25832, Meter).
3.  Entwickeln Sie Bereinigungsregeln für Stillstand (v \< 1 km/h), Randbereich (unter 15 m), Wertebereich (0 bis 200 dt/ha) und statistische Ausreißer (3 × IQR). Wenden Sie sie nacheinander an und zählen Sie, wie viele Punkte jede Regel entfernt.
4.  Vergleichen Sie Mittelwert, Median und Standardabweichung vor und nach der Bereinigung sowie Randbereich gegen Innenbereich.
5.  Erzeugen Sie aus den bereinigten Punkten ein 10-m-Raster (Zellmittel). Geben Sie Zahl der Zellen, Zellen mit Daten, Anteil NoData und die mittlere Punktzahl je Zelle an. Erklären Sie die NoData-Zellen.
6.  Prüfen Sie Roh- und bereinigten Datensatz mit `pandera` und erzeugen Sie einen Qualitätsbericht als JSON-Datei.
7.  Bonus: Ersetzen Sie die Randdistanz durch einen negativen Puffer der Schlaggeometrie und vergleichen Sie die Punktzahl.

## Hilfen

Die Position steht in `rechtswert` und `hochwert` (EPSG:25832). Das Raster lässt sich mit Ganzzahldivision der Koordinaten durch die Zellgröße aufbauen. Rohdaten nie überschreiben.

## Abgabe

Notebook mit Regelprotokoll (entfernte Punkte je Regel), Vorher-nachher-Vergleich, Ertragskarte und Bericht.
