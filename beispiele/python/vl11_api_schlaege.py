"""Schnittstelle mit FastAPI
Folie: VL 11, Schnittstelle mit FastAPI   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install fastapi uvicorn geopandas
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl11_api_schlaege.py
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


import json

import geopandas as gpd
import uvicorn
from fastapi import FastAPI, HTTPException

S = gpd.read_file(DATEN / "hof_hasetal.gpkg", layer="schlaege")
app = FastAPI(title="Hof Hasetal API", version="1.0")


@app.get("/schlaege/{schlag_id}")
def schlag(schlag_id: int):
    r = S[S.schlag_id == schlag_id]
    if r.empty:
        raise HTTPException(404, "Schlag nicht gefunden")
    return json.loads(r.to_crs(4326).to_json())["features"][0]


if __name__ == "__main__":
    # Starten, dann im Browser http://127.0.0.1:8000/schlaege/3 öffnen (Beenden mit Strg+C).
    uvicorn.run(app, host="127.0.0.1", port=8000)
