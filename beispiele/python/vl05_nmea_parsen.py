"""NMEA-Satz parsen und prüfen
Folie: VL 5, NMEA-Satz parsen und prüfen   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: nur Python (keine zusätzlichen Pakete)
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl05_nmea_parsen.py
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


import functools
import operator

# Ein GGA-Satz eines GNSS-Empfängers. Die Prüfsumme nach * ist hier passend berechnet.
body = "GPGGA,100001.00,5217.5565,N,00803.0894,E,4,12,0.8,60.1,M,45.5,M,,"
x = functools.reduce(operator.xor, map(ord, body))
s = f"${body}*{x:02X}"
print(s)

body, check = s[1:].split("*")
x = functools.reduce(operator.xor, map(ord, body))      # XOR aller Zeichen zwischen $ und *
ok = f"{x:02X}" == check
f = body.split(",")
lat = int(f[2][:2]) + float(f[2][2:]) / 60              # Grad + Minuten / 60
lon = int(f[4][:3]) + float(f[4][3:]) / 60
print(ok, round(lat, 6), round(lon, 6), f[6], f[7], f[8])   # Prüfsumme, Breite, Länge, Qualität, Satelliten, HDOP
