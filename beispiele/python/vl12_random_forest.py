"""Random Forest mit gruppierter Kreuzvalidierung
Folie: VL 12, Random Forest mit gruppierter Kreuzvalidierung   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install pandas scikit-learn
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl12_random_forest.py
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
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import GroupKFold, cross_val_predict

h = pd.read_csv(DATEN / "historie.csv")
df = h.rename(columns={"gdd_mai_jul": "gdd", "kwb_mai_jul": "kwb",
                       "ertrag_dt_ha": "ertrag", "schlag_id": "schlag"})
X = df[["ndvi_max", "gdd", "kwb", "bodenpunkte"]]
model = RandomForestRegressor(n_estimators=300, min_samples_leaf=3, random_state=0)
# GroupKFold: ein Schlag steht nie gleichzeitig im Training und im Test
pred = cross_val_predict(model, X, df.ertrag, cv=GroupKFold(n_splits=5), groups=df.schlag)
rmse = mean_squared_error(df.ertrag, pred) ** 0.5
print("RMSE", round(rmse, 2), "dt/ha, R²", round(r2_score(df.ertrag, pred), 2))
