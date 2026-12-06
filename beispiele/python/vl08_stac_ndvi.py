"""Szenen suchen (STAC) und NDVI berechnen
Folie: VL 8, Szenen suchen und NDVI für einen Schlag berechnen   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install pystac-client rasterio geopandas numpy; Internetzugang (sonst werden die Beispielszenen aus daten/szenen verwendet)
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl08_stac_ndvi.py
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


import geopandas as gpd
import numpy as np
import rasterio
from rasterio.mask import mask

s = gpd.read_file(DATEN / "hof_hasetal.gpkg", layer="schlaege")
schlag1 = s[s.schlag_id == 1]
bbox = tuple(schlag1.to_crs(4326).total_bounds)     # west, süd, ost, nord


def ndvi_aus(red, nir):
    return (nir - red) / (nir + red)


try:
    from pystac_client import Client
    cat = Client.open("https://earth-search.aws.element84.com/v1")
    items = cat.search(collections=["sentinel-2-l2a"], bbox=bbox,
                       datetime="2026-04-01/2026-07-31",
                       query={"eo:cloud_cover": {"lt": 30}}).item_collection()
    print(len(items), "Szenen gefunden (Wolkenbedeckung unter 30 %)")
    # Lesen der Bänder B04 (Rot) und B08 (NIR) wie unten, nur mit href aus items[0].assets["red"].href
except Exception as e:
    print("STAC-Katalog nicht erreichbar (", type(e).__name__, "), nutze Beispielszenen aus daten/szenen")

for tif in sorted((DATEN / "szenen").glob("s2_20260412.tif")):
    with rasterio.open(tif) as src:
        g = schlag1.to_crs(src.crs).geometry
        arr, _ = mask(src, g, crop=True, filled=False)     # nur Pixel im Schlag
    red, nir = arr[0].astype("float32"), arr[1].astype("float32")
    print(tif.name, "NDVI Schlag 1:", round(float(ndvi_aus(red, nir).mean()), 3))
