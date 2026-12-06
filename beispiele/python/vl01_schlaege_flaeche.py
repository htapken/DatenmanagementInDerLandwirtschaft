"""Schläge laden und Fläche berechnen
Folie: VL 1, Beispiel: Schläge laden, Fläche berechnen   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install geopandas
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl01_schlaege_flaeche.py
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
print(s.crs.to_epsg(), len(s))             # 25832 12
s["flaeche_ha"] = s.area / 10_000          # Fläche in m² geteilt durch 10.000 = Hektar
print(s[["bezeichnung", "kultur_2026", "flaeche_ha"]].head(3))
