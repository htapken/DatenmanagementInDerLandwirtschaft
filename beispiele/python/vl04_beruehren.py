"""Berühren ist nicht Überlappen
Folie: VL 4, Berühren ist nicht Überlappen   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install shapely
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl04_beruehren.py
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


from shapely.geometry import box

q1 = box(0, 0, 100, 100)
q2 = box(100, 0, 200, 100)      # teilt nur eine Kante mit q1
print(q1.intersects(q2), q1.touches(q2), q1.overlaps(q2))      # True True False
print(q1.intersection(q2).geom_type, q1.intersection(q2).area)  # LineString 0.0
