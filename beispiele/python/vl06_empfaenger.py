"""MQTT-Empfänger: validieren und idempotent speichern
Folie: VL 6, Empfänger: validieren und idempotent speichern   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
Voraussetzung: pip install "psycopg[binary]"; Datenbank mit 01_ddl.sql (Ordner beispiele/sql). Ohne MQTT-Broker lauffähig: die Nachrichten werden hier simuliert.
Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
Aufruf:        python vl06_empfaenger.py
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


import json
from types import SimpleNamespace

import psycopg

# Verbindung aufbauen (die Werte stehen oben bei DB_...)
con = psycopg.connect(host=DB_HOST, port=DB_PORT, dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD, autocommit=True)


def ablehnen(topic, text, grund):
    con.execute("INSERT INTO messung_abgelehnt(topic, payload, grund) VALUES (%s, %s, %s)", (topic, text, grund))
    print("abgelehnt:", grund)


def on_message(client, userdata, msg):
    """Wird bei jeder MQTT-Nachricht aufgerufen (hier mit simulierten Nachrichten)."""
    text = msg.payload.decode(errors="replace")
    try:
        d = json.loads(text)
        t = msg.topic.split("/")                     # hof/hasetal/schlag3/bodenfeuchte/30cm
        sensor = f"{t[2]}_{t[4]}"
        cur = con.execute("INSERT INTO messung(sensor_id, ts, vwc, temp_c) VALUES (%s, %s, %s, %s) "
                    "ON CONFLICT (sensor_id, ts) DO NOTHING",       # zweite Lieferung = kein Fehler
                    (sensor, d["ts"], d["vwc"], d.get("temp_c")))
        print("gespeichert:" if cur.rowcount else "schon vorhanden, übersprungen:", sensor, d["ts"])
    except (json.JSONDecodeError, KeyError, IndexError):
        ablehnen(msg.topic, text, "ungültiges Format")
    except psycopg.errors.CheckViolation:
        ablehnen(msg.topic, text, "Wert außerhalb des Bereichs")


# Simulierte Nachrichten: gut, doppelt, Ausreißer, kaputt
T = "hof/hasetal/schlag3/bodenfeuchte/30cm"
for payload in ['{"ts": "2026-06-01T00:00:00Z", "vwc": 0.31, "temp_c": 12.1}',
                '{"ts": "2026-06-01T00:00:00Z", "vwc": 0.31, "temp_c": 12.1}',
                '{"ts": "2026-06-01T00:10:00Z", "vwc": 1.9}',
                '{kaputt']:
    on_message(None, None, SimpleNamespace(topic=T, payload=payload.encode()))
# Mit echtem Broker: import paho.mqtt.client as mqtt; c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
#   c.on_message = on_message; c.connect("localhost", 1883); c.subscribe("hof/hasetal/#"); c.loop_forever()
