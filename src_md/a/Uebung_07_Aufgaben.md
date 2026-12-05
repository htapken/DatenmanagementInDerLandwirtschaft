**Lernziel:** Szenen suchen, NDVI je Schlag berechnen, Wolken maskieren und eine geglättete Zeitreihe mit Kennwerten erzeugen.

**Daten:** Szenenstapel `szenen/s2_JJJJMMTT.tif` (26 Szenen von März bis Juli 2026, je drei Bänder: Rot, NIR, SCL; Skalierung 10.000, Offset 1.000; synthetisch, Winterweizen auf allen Schlägen; 13 Szenen enthalten eine Wolke mit Schatten).

**Teil A (optional, online):** Suchen Sie mit `pystac-client` Sentinel-2-L2A-Szenen für die Ausdehnung der Schläge (April bis Juli, Wolkenbedeckung unter 30 %) und lesen Sie die Bänder `red`, `nir` und `scl` für Schlag 1 mit `rasterio.mask`.

## Aufgaben (Teil B)

1.  Lesen Sie alle Szenen. Wandeln Sie die Pixelwerte mit Offset und Skalierung in Reflexion um und berechnen Sie den NDVI.
2.  Berechnen Sie je Szene und Schlag den mittleren NDVI über die gültigen Pixel (SCL-Klassen 0, 1, 3, 8, 9, 10, 11 ausschließen) und den Anteil gültiger Pixel.
3.  Verwenden Sie nur Beobachtungen mit mindestens 80 % gültigen Pixeln. Zählen Sie, wie viele Zeilen wegfallen.
4.  Bilden Sie für Schlag 1 eine Zeitreihe: interpolieren Sie auf ein Tagesraster und glätten Sie mit Savitzky-Golay (Fenster 21, Grad 3).
5.  Bestimmen Sie Maximum und Datum, den ersten Tag mit NDVI ≥ 0,5 und den Tag, ab dem der NDVI nach dem Maximum wieder unter 0,5 liegt.
6.  Vergleichen Sie für die am stärksten von Wolken betroffene Beobachtung den NDVI ohne und mit Maske.
7.  Bestimmen Sie das geglättete NDVI-Maximum für alle zwölf Schläge und speichern Sie es (wird in Übung 10 gebraucht).

## Hilfen

Reflexion = (Pixelwert − Offset) / Skalierung. `rasterio.features.geometry_mask` erzeugt eine Schlagmaske. Filtern Sie, bevor Sie interpolieren und glätten.

## Abgabe

Notebook mit Zeitreihendiagramm, Tabelle der Kennwerte und Vergleich mit und ohne Maske.
