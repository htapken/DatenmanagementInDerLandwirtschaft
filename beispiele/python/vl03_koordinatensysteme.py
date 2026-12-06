"""Ein Punkt in vier Koordinatensystemen
Folie: VL 3, Ein Punkt in vier Koordinatensystemen   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install pyproj
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl03_koordinatensysteme.py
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


from pyproj import Transformer

# always_xy=True: Reihenfolge immer Länge, Breite (bzw. Rechtswert, Hochwert)
for epsg in (4326, 25832, 3857, 3035):
    t = Transformer.from_crs(4326, epsg, always_xy=True)
    print(epsg, t.transform(8.0472, 52.2799))      # Länge, Breite von Osnabrück-Nähe
