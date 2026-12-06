"""SQL-Abfrage in einen DataFrame laden
Folie: VL 2, Python: Abfrage in einen DataFrame laden   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install pandas sqlalchemy "psycopg[binary]"; Datenbank mit 01_ddl.sql und 02_inserts.sql (Ordner beispiele/sql)
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl02_abfrage_dataframe.py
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

# --- Zugang zur Datenbank: HIER DEINE WERTE EINTRAGEN ---------------------------
DB_HOST = "localhost"
DB_PORT = 5432
DB_NAME = "DEINE_DATENBANK"      # z. B. "hasetal"
DB_USER = "DEIN_BENUTZER"        # Benutzername der Datenbank
DB_PASSWORD = "DEIN_PASSWORT"    # Passwort (nie in ein öffentliches Repository hochladen!)
# ---------------------------------------------------------------------------------


import pandas as pd
from sqlalchemy import create_engine

# Verbindung aufbauen (die Werte stehen oben bei DB_...)
engine = create_engine(
    f"postgresql+psycopg://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

df = pd.read_sql("""SELECT s.schlag_id, s.bezeichnung,
  s.flaeche_ha, k.name AS kultur
  FROM schlag s JOIN anbau a USING (schlag_id)
  JOIN kultur k USING (kultur_id)
  ORDER BY 1""", engine)
print(df.groupby("kultur")["flaeche_ha"].sum())
