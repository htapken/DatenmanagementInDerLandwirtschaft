"""Zonalstatistik: Höhe je Schlag aus einem Raster
Folie: VL 4, Zonalstatistik: Höhe je Schlag aus einem Raster   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install rasterstats geopandas
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl04_zonalstatistik.py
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
from rasterstats import zonal_stats

st = zonal_stats(str(DATEN / "hof_hasetal.gpkg"), str(DATEN / "dgm10.tif"),
                 layer="schlaege", stats=["mean", "min", "max"])
s = gpd.read_file(DATEN / "hof_hasetal.gpkg", layer="schlaege")
for schlag, z in zip(s.schlag_id, st):
    print(schlag, round(z["mean"], 1), round(z["min"], 1), round(z["max"], 1))
