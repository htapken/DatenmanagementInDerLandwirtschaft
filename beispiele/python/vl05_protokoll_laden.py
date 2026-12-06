"""Protokoll laden und georeferenzieren
Folie: VL 5, Protokoll laden und georeferenzieren   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install pandas geopandas
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl05_protokoll_laden.py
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
import pandas as pd

p = pd.read_csv(DATEN / "protokoll_schlag3.csv", parse_dates=["zeit"])
g = gpd.GeoDataFrame(p, geometry=gpd.points_from_xy(p.lon, p.lat),
                     crs=4326).to_crs(25832)
print(len(g), g.zeit.iloc[0], g.zeit.iloc[-1])
print("Mittel Ausbringmenge:", round(g.menge_kg_ha.mean(), 1), "kg/ha")
