---
title: "Tutorial: raster data with rasterio"
---
**Principle from the slides:** a raster consists of cells with cell size, origin, NoData value and bands (L3). **Library:** `rasterio` reads and writes GeoTIFF and other raster formats, `numpy` computes with the cell values.

## Install

```bash
pip install rasterio numpy
```

## 1. Write a raster

The georeferencing sits in the transform (`from_origin`: upper-left corner and cell size) and in the CRS.

{{CODE:vl03_raster_schreiben.py}}

## 2. Read scenes and compute NDVI

Satellite scenes are stored as integers with scaling and offset. Only after the conversion does the NDVI give sensible values. Access through a STAC catalogue returns links that `rasterio` reads directly from the cloud.

{{CODE:vl08_stac_ndvi.py}}

## Typical pitfalls

- Offset and scaling forgotten: the NDVI is wrong (for example 0.57 instead of 0.80).
- NoData not masked: values such as −9999 distort means.
- Clouds not masked: means show the course of the clouds.

**Next:** [Slides L8](../folien/vl08.html) · [Learning path, exercise 7](../lernpfade/pfad-07.html)
