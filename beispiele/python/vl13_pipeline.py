"""Pipeline: Bronze, Silber, Gold, wiederholbar (idempotent)
Folie: VL 13, Struktur der Pipeline   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install pandas
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl13_pipeline.py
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


import hashlib
import shutil

import pandas as pd

QUELLE = DATEN / "ertrag_schlag1.csv"
BASE = Path(__file__).with_name("lake")                 # Ausgabeordner neben dieser Datei
for ordner in ("bronze", "silber", "gold"):
    (BASE / ordner).mkdir(parents=True, exist_ok=True)


def sha(pfad):
    return hashlib.sha256(Path(pfad).read_bytes()).hexdigest()


def bronze(jahr):                                         # Rohdaten unverändert ablegen
    ziel = BASE / "bronze" / f"ertrag_{jahr}_schlag1.csv"
    if ziel.exists() and sha(ziel) == sha(QUELLE):
        return ziel, "übersprungen"
    shutil.copy(QUELLE, ziel)
    return ziel, "geschrieben"


def silber(rohdatei, jahr):                               # prüfen und bereinigen
    df = pd.read_csv(rohdatei, parse_dates=["zeit"])
    ok = df[(df.ertrag_dt_ha.between(1, 200)) & (df.geschw_kmh.between(1, 20))]
    ziel = BASE / "silber" / f"ertrag_{jahr}_schlag1.csv"
    ok.to_csv(ziel, index=False)
    return ziel, f"{len(ok)} von {len(df)} Zeilen"


def gold(silberdatei, jahr):                              # Kennzahlen
    df = pd.read_csv(silberdatei)
    ziel = BASE / "gold" / f"kennzahlen_{jahr}.csv"
    pd.DataFrame({"jahr": [jahr], "ertrag_mittel_dt_ha": [round(df.ertrag_dt_ha.mean(), 1)]}).to_csv(ziel, index=False)
    return ziel, f"Ertrag Ø {df.ertrag_dt_ha.mean():.1f} dt/ha"


def pipeline(jahr):
    r, a = bronze(jahr)
    s, b = silber(r, jahr)
    g, c = gold(s, jahr)
    print(f"bronze: {a} | silber: {b} | gold: {c}")


pipeline(2026)
pipeline(2026)        # zweiter Lauf: gleiches Ergebnis, keine Dubletten (idempotent)
