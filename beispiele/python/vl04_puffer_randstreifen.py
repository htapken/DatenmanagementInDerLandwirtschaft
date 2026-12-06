"""Puffer: Gewässerrandstreifen berechnen
Folie: VL 4, Puffer: Gewässerrandstreifen berechnen   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install geopandas
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl04_puffer_randstreifen.py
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

s = gpd.read_file(DATEN / "hof_hasetal.gpkg", layer="schlaege")
bach = gpd.read_file(DATEN / "gewaesser.gpkg")
buf = bach.buffer(20).iloc[0]                       # 20 m links und rechts vom Bach
bufgdf = gpd.GeoDataFrame(geometry=[buf], crs=25832)
rs = gpd.overlay(s, bufgdf, how="intersection")     # nur der Teil der Schläge im Streifen
rs["ha"] = (rs.area / 10_000).round(2)
print(rs[["schlag_id", "ha"]])
