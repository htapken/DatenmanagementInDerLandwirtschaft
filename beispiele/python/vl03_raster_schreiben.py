"""Raster schreiben und lesen mit rasterio
Folie: VL 3, Raster schreiben und lesen   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install rasterio numpy
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl03_raster_schreiben.py
"""
from pathlib import Path


def finde_daten():
    """Sucht den Ordner 'daten' neben dieser Datei oder in einem übergeordneten Ordner."""
    ich = Path(__file__).resolve()
    for p in ich.parents:
        if (p / "daten").is_dir():
            return p / "daten"
    raise SystemExit("Ordner 'daten' nicht gefunden. Bitte das ZIP komplett entpacken.")


DATEN = finde_daten()


import numpy as np
import rasterio
from rasterio.transform import from_origin

# Ein kleines Beispielraster: 47 Zeilen, 34 Spalten, Zellgröße 10 m
grid = np.random.default_rng(1).normal(85, 8, (47, 34)).astype("float32")
prof = dict(driver="GTiff", height=47, width=34, count=1,
            dtype="float32", crs="EPSG:25832", nodata=-9999,
            transform=from_origin(434980, 5794460, 10, 10))   # linke obere Ecke, Zellgröße
ziel = Path(__file__).with_name("ertrag_10m.tif")
with rasterio.open(ziel, "w", **prof) as dst:
    dst.write(grid, 1)
with rasterio.open(ziel) as src:
    print(src.crs.to_epsg(), src.width, src.height, src.res)
