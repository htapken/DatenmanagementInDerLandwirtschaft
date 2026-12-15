---
title: "Tutorial: GeoPandas, Shapely und pyproj"
---
**Prinzip aus den Folien:** Geodaten sind Tabellen mit einer Geometriespalte, und jede Rechnung braucht ein bekanntes, metrisches Koordinatensystem (VL 3 und 4). **Bibliotheken:** `pyproj` transformiert Koordinaten, `shapely` rechnet mit Geometrien, `geopandas` verbindet beides mit pandas.

## Installieren

```bash
pip install geopandas pyproj shapely pyogrio
```

## 1. Einen Punkt transformieren

`Transformer.from_crs` erzeugt eine Transformation zwischen zwei Systemen. Mit `always_xy=True` gilt immer die Reihenfolge Länge, Breite.

{{CODE:vl03_koordinatensysteme.py}}

## 2. Schläge laden und Fläche berechnen

Ein GeoDataFrame hat ein `crs`. `area` liefert Einheiten dieses Systems, also Quadratmeter nur in einem metrischen System.

{{CODE:vl01_schlaege_flaeche.py}}

## 3. Räumliche Fragen stellen

Prädikate wie `intersects` liefern wahr oder falsch, Operationen wie `buffer` liefern neue Geometrien.

{{CODE:vl04_schlaege_bach.py}}

## Typische Stolpersteine

- Fläche in EPSG:4326 berechnet: Ergebnis in Quadratgrad. Zuerst mit `to_crs(25832)` transformieren.
- Länge und Breite vertauscht: `always_xy=True` verwenden.
- Ungültige Geometrie: mit `is_valid` prüfen, mit `make_valid` reparieren.

**Weiter:** [Folien VL 3](../folien/vl03.html) · [Folien VL 4](../folien/vl04.html) · [Lernpfad Übung 2](../lernpfade/pfad-02.html)
