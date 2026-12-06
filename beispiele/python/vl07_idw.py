"""IDW: Niederschlag zwischen Stationen interpolieren
Folie: VL 7, IDW in Python   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install numpy
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl07_idw.py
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


import numpy as np

d = np.array([3.0, 5.0, 8.0, 12.0])    # Abstände der vier Stationen in km
v = np.array([4.0, 7.0, 10.0, 2.0])    # Niederschlag dort in mm
w = 1 / d**2                           # Gewicht: je näher, desto größer
print(round((w * v).sum() / w.sum(), 2))   # 5.15
