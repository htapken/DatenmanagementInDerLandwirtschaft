"""Schläge aus ISO-XML als GeoDataFrame
Folie: VL 5, Schläge aus ISO-XML als GeoDataFrame   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install geopandas
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl05_isoxml_schlaege.py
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


import xml.etree.ElementTree as ET

import geopandas as gpd
from shapely.geometry import Polygon

root = ET.parse(DATEN / "TASKDATA.XML").getroot()
zeilen = []
for pfd in root.findall("PFD"):
    pts = [(float(p.get("D")), float(p.get("C")))
           for p in pfd.iter("PNT")]        # (Länge, Breite)
    zeilen.append({"pfd_id": pfd.get("A"),
                   "flaeche_m2_xml": int(pfd.get("D")),
                   "geometry": Polygon(pts)})
felder = gpd.GeoDataFrame(zeilen, crs=4326).to_crs(25832)
felder["flaeche_m2_geom"] = felder.area.round()
print(felder[["pfd_id", "flaeche_m2_xml", "flaeche_m2_geom"]].head())
