"""Regeln als Code prüfen mit pandera
Folie: VL 10, Regeln als Code prüfen mit pandera   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install pandas pandera
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl10_pandera_regeln.py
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
import pandera.pandas as pa

df = pd.read_csv(DATEN / "ertrag_schlag1.csv", parse_dates=["zeit"])
schema = pa.DataFrameSchema({
    "zeit": pa.Column(nullable=False),
    "ertrag_dt_ha": pa.Column(float, pa.Check.in_range(0, 200)),
    "geschw_kmh": pa.Column(float, pa.Check.in_range(1, 20))})
try:
    schema.validate(df, lazy=True)             # lazy=True: alle Verstöße sammeln
    print("alle Regeln erfüllt")
except pa.errors.SchemaErrors as e:
    print(e.failure_cases[["column", "check", "failure_case"]].groupby(["column", "check"]).size())
