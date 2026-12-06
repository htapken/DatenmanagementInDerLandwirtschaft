"""Geometrie in Python: ein Schlag als Shapely-Objekt
Folie: VL 3, Geometrie in Python   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install geopandas
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl03_geometrie_schlag.py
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
g = s.geometry.iloc[0]                 # Schlag 1
print(g.geom_type, len(g.exterior.coords))
print(g.area, g.length)                # Fläche in m², Umfang in m
print(g.centroid.coords[0])            # Schwerpunkt
print(g.is_valid)
