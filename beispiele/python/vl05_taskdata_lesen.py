"""TASKDATA.XML mit Python einlesen
Folie: VL 5, TASKDATA.XML mit Python einlesen   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: nur Python (keine zusätzlichen Pakete)
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl05_taskdata_lesen.py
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
from collections import Counter

root = ET.parse(DATEN / "TASKDATA.XML").getroot()
print(Counter(ch.tag for ch in root))        # welche Elemente kommen wie oft vor?
print(len(list(root.iter("PNT"))))           # Anzahl der Grenzpunkte
