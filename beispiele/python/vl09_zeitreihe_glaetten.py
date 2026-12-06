"""Zeitreihe bereinigen, interpolieren, glätten
Folie: VL 9, Bereinigen, interpolieren, glätten   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install pandas scipy
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl09_zeitreihe_glaetten.py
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
from scipy.signal import savgol_filter

d = pd.read_csv(DATEN / "ndvi_schlag1.csv", parse_dates=["datum"])
d.loc[d.wolke == 1, "ndvi_mittel"] = float("nan")          # Wolkenszenen sind keine Beobachtung
s = d.set_index("datum")["ndvi_mittel"]
tage = pd.date_range(s.index.min(), s.index.max(), freq="D")

med = s.rolling(3, center=True, min_periods=1).median()
s[(s - med).abs() > 0.15] = float("nan")                   # Ausreißer entfernen
daily = s.reindex(tage).interpolate("time")                # Tagesraster, Lücken füllen
mean7 = daily.rolling(7, center=True, min_periods=1).mean()   # gleitender Mittelwert
sg = savgol_filter(daily.values, 31, 3)                    # Savitzky-Golay
print(pd.DataFrame({"daily": daily, "mean7": mean7, "savgol": sg}, index=tage).iloc[::20].round(3))
