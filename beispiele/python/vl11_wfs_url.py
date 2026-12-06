"""WFS-Abfrage: GetFeature-URL bauen
Folie: VL 11, WFS-Abfrage: GetFeature-URL bauen   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install geopandas; Hinweis: example.org ist ein Platzhalter, die URL wird nur gebaut und angezeigt
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl11_wfs_url.py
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


import urllib.parse

q = urllib.parse.urlencode({
    "service": "WFS", "version": "2.0.0",
    "request": "GetFeature",
    "typeNames": "agrar:schlaege",
    "outputFormat": "application/json",
    "srsName": "EPSG:25832", "count": 5})
url = "https://example.org/geoserver/wfs?" + q      # Platzhalter-Server
print(url)
# Mit einem echten WFS-Server (URL ersetzen):
#   import geopandas as gpd
#   schlaege = gpd.read_file(url)
