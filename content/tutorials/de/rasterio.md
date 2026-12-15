---
title: "Tutorial: Rasterdaten mit rasterio"
---
**Prinzip aus den Folien:** Ein Raster besteht aus Zellen mit Zellgröße, Ursprung, NoData-Wert und Bändern (VL 3). **Bibliothek:** `rasterio` liest und schreibt GeoTIFF und andere Rasterformate, `numpy` rechnet mit den Zellwerten.

## Installieren

```bash
pip install rasterio numpy
```

## 1. Ein Raster schreiben

Die Georeferenzierung steckt in der Transformation (`from_origin`: obere linke Ecke und Zellgröße) und im CRS.

{{CODE:vl03_raster_schreiben.py}}

## 2. Szenen lesen und NDVI berechnen

Satellitenszenen werden als Ganzzahlen mit Skalierung und Offset gespeichert. Erst nach der Umrechnung ergibt der NDVI sinnvolle Werte. Der Zugriff über einen STAC-Katalog liefert Links, die `rasterio` direkt aus der Cloud liest.

{{CODE:vl08_stac_ndvi.py}}

## Typische Stolpersteine

- Offset und Skalierung vergessen: NDVI wird falsch (zum Beispiel 0,57 statt 0,80).
- NoData nicht maskiert: Werte wie −9999 verfälschen Mittelwerte.
- Wolken nicht maskiert: Mittelwerte zeigen den Wolkenverlauf.

**Weiter:** [Folien VL 8](../folien/vl08.html) · [Lernpfad Übung 7](../lernpfade/pfad-07.html)
