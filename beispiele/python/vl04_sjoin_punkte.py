"""sjoin: Punkte und Polygone verbinden
Folie: VL 4, sjoin: Punkte und Polygone verbinden   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install geopandas pandas
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl04_sjoin_punkte.py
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

s = gpd.read_file(DATEN / "hof_hasetal.gpkg", layer="schlaege")
p = pd.read_csv(DATEN / "proben.csv")                       # 60 Bodenproben
pts = gpd.GeoDataFrame(p, geometry=gpd.points_from_xy(p.x, p.y), crs=25832)
j = gpd.sjoin(pts, s[["schlag_id", "geometry"]], how="left", predicate="within")
print(j["schlag_id"].notna().sum(), j["schlag_id"].isna().sum())   # Proben in / außerhalb von Schlägen
print(j.groupby("schlag_id").size().to_dict())
