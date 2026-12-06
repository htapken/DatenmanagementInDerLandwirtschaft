"""Mapping auf eine Codeliste
Folie: VL 11, Mapping auf eine Codeliste   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install pandas
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl11_codeliste.py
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

ser = pd.Series(["WW", "W-Weizen", "Weizen (Winter)", "ZR", "Wiese", "Mais", "WW", "Gerste"])
mapping = {"WW": "Winterweizen", "W-Weizen": "Winterweizen", "Weizen (Winter)": "Winterweizen",
           "ZR": "Zuckerrüben", "Wiese": "Grünland", "Mais": "Silomais"}
gemappt = ser.map(mapping)
print(ser.nunique(), gemappt.nunique())            # 7 verschiedene Schreibweisen -> 4 Werte (5 mit Gerste)
print(ser[gemappt.isna()].tolist())                # nicht zugeordnet: ['Gerste'] -> Codeliste erweitern
