"""Abruf einer REST-API: Wetterdaten von Bright Sky
Folie: VL 7, Abruf über eine REST-API   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install requests pandas; Internetzugang (sonst werden die Beispieldaten aus daten/ verwendet)
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl07_rest_wetter.py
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


import pandas as pd
import requests

try:
    r = requests.get("https://api.brightsky.dev/weather",
                     params={"lat": 52.28, "lon": 8.05,
                             "date": "2026-05-01", "last_date": "2026-05-31"}, timeout=15)
    r.raise_for_status()                                 # bei Fehler (404, 500 ...) abbrechen
    df = pd.DataFrame(r.json()["weather"])
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    print("Daten von der API:", len(df), "Stundenwerte")
except Exception as e:                                   # kein Netz oder API nicht erreichbar
    print("API nicht erreichbar (", type(e).__name__, "), verwende Beispieldaten aus daten/")
    df = pd.read_csv(DATEN / "wetter_stunden.csv")
    print(len(df), "Stundenwerte")
print(df.head())
