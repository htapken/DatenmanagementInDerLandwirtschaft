---
title: "Tutorial: GeoPandas, Shapely and pyproj"
---
**Principle from the slides:** geodata are tables with a geometry column, and every calculation needs a known, metric coordinate system (L3 and L4). **Libraries:** `pyproj` transforms coordinates, `shapely` computes with geometries, `geopandas` combines both with pandas.

## Install

```bash
pip install geopandas pyproj shapely pyogrio
```

## 1. Transform a point

`Transformer.from_crs` creates a transformation between two systems. With `always_xy=True` the order is always longitude, latitude.

{{CODE:vl03_koordinatensysteme.py}}

## 2. Load fields and compute the area

A GeoDataFrame has a `crs`. `area` returns units of that system, i.e. square metres only in a metric system.

{{CODE:vl01_schlaege_flaeche.py}}

## 3. Ask spatial questions

Predicates such as `intersects` return true or false, operations such as `buffer` return new geometries.

{{CODE:vl04_schlaege_bach.py}}

## Typical pitfalls

- Area computed in EPSG:4326: result in square degrees. Transform first with `to_crs(25832)`.
- Longitude and latitude swapped: use `always_xy=True`.
- Invalid geometry: check with `is_valid`, repair with `make_valid`.

**Next:** [Slides L3](../folien/vl03.html) · [Slides L4](../folien/vl04.html) · [Learning path, exercise 2](../lernpfade/pfad-02.html)
