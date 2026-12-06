"""Verschneidung: Boden unter dem Schlag
Folie: VL 4, Verschneidung: Boden unter dem Schlag   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install geopandas
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl04_verschneidung_boden.py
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
boden = gpd.read_file(DATEN / "boden.gpkg")
ov = gpd.overlay(s, boden, how="intersection")
ov["ha"] = ov.area / 10_000
print(ov[ov.schlag_id == 2][["bodenart", "ha"]])
