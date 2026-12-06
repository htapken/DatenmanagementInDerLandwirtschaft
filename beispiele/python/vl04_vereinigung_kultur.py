"""Vereinigung: Flächen je Kultur zusammenfassen
Folie: VL 4, Vereinigung: Flächen je Kultur zusammenfassen   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install geopandas
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl04_vereinigung_kultur.py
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
dis = s.dissolve(by="kultur_2026", aggfunc={"schlag_id": "count"})
dis["ha"] = (dis.area / 10_000).round(2)
print(dis[["schlag_id", "ha"]])
