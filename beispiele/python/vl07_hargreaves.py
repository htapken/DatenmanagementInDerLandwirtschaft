"""Referenzverdunstung nach Hargreaves
Folie: VL 7, Referenzverdunstung nach Hargreaves   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: nur Python (keine zusätzlichen Pakete)
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl07_hargreaves.py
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


import math


def ra_mm(lat, doy):                 # extraterrestrische Strahlung in mm/Tag
    phi = math.radians(lat)
    dr = 1 + 0.033 * math.cos(2 * math.pi * doy / 365)
    dec = 0.409 * math.sin(2 * math.pi * doy / 365 - 1.39)
    ws = math.acos(-math.tan(phi) * math.tan(dec))
    s1 = ws * math.sin(phi) * math.sin(dec)
    s2 = math.cos(phi) * math.cos(dec) * math.sin(ws)
    ra = 24 * 60 / math.pi * 0.0820 * dr * (s1 + s2)
    return ra * 0.408                # in mm/Tag


tmax, tmin, doy = 24.0, 11.0, 150    # Beispieltag: 30. Mai
tmean = (tmax + tmin) / 2
et0 = 0.0023 * (tmean + 17.8) * math.sqrt(tmax - tmin) * ra_mm(52.3, doy)
print(round(et0, 2), "mm/Tag Referenzverdunstung")
