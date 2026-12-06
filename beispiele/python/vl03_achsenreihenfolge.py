"""Achsenreihenfolge: Länge oder Breite zuerst?
Folie: VL 3, Achsenreihenfolge   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install pyproj
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl03_achsenreihenfolge.py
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


from pyproj import Geod

richtig = (8.05, 52.28)   # Länge, Breite
falsch = (52.28, 8.05)    # vertauscht: liegt irgendwo in Asien
geod = Geod(ellps="WGS84")
_, _, d = geod.inv(*richtig, *falsch)
print(round(d / 1000), "km Abstand durch vertauschte Achsen")   # 6331
