"""Erzeugt beispiele/sql/*.sql (DDL, Inserts, Befehle aus den Folien). Aufruf: python3 scripts/build_sql.py"""
import os, re, glob, random
import geopandas as gpd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f'{ROOT}/beispiele/sql'; os.makedirs(OUT, exist_ok=True)
HDR = "-- Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken, Hochschule Osnabrück\n-- Beispieldatenbank Hof Hasetal (fiktiv, alle Daten synthetisch), PostgreSQL 16 mit PostGIS\n"
def w(name, s): open(f'{OUT}/{name}', 'w', encoding='utf-8').write(s)

w('01_ddl.sql', HDR + '''-- 01_ddl.sql: Datenbankschema (DDL) der Beispieldatenbank
-- Ausführen:  psql -h localhost -U DEIN_BENUTZER -d DEINE_DATENBANK -f 01_ddl.sql
CREATE EXTENSION IF NOT EXISTS postgis;

DROP TABLE IF EXISTS messung_abgelehnt, messung, massnahme, betriebsmittel, anbau, schlag, kultur, betrieb, boden, gewaesser CASCADE;

CREATE TABLE betrieb (betrieb_id SERIAL PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE kultur  (kultur_id  SERIAL PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE schlag (
  schlag_id   INT PRIMARY KEY,
  betrieb_id  INT NOT NULL REFERENCES betrieb(betrieb_id),
  bezeichnung TEXT NOT NULL UNIQUE,
  flaeche_ha  NUMERIC(8,2) NOT NULL CHECK (flaeche_ha > 0),
  geom        geometry(Polygon, 25832)          -- ab Vorlesung 4
);
CREATE TABLE anbau (
  anbau_id  SERIAL PRIMARY KEY,
  schlag_id INT NOT NULL REFERENCES schlag(schlag_id),
  jahr      INT NOT NULL CHECK (jahr BETWEEN 2000 AND 2100),
  kultur_id INT NOT NULL REFERENCES kultur(kultur_id),
  UNIQUE (schlag_id, jahr)
);
CREATE TABLE betriebsmittel (
  mittel_id        SERIAL PRIMARY KEY,
  name             TEXT NOT NULL UNIQUE,
  typ              TEXT NOT NULL CHECK (typ IN ('Dünger','Pflanzenschutzmittel','Saatgut')),
  n_gehalt_prozent NUMERIC(4,1) CHECK (n_gehalt_prozent BETWEEN 0 AND 100)
);
CREATE TABLE massnahme (
  massnahme_id SERIAL PRIMARY KEY,
  schlag_id    INT  NOT NULL REFERENCES schlag(schlag_id),
  datum        DATE NOT NULL,
  art          TEXT NOT NULL CHECK (art IN ('Aussaat','Düngung','Pflanzenschutz','Ernte')),
  mittel_id    INT  REFERENCES betriebsmittel(mittel_id),
  menge_kg_ha  NUMERIC(8,2) CHECK (menge_kg_ha >= 0)
);
CREATE INDEX ON massnahme (schlag_id, datum);

CREATE TABLE gewaesser (name TEXT, geom geometry(LineString, 25832));
CREATE TABLE boden (bodenart TEXT, geom geometry(Polygon, 25832));
CREATE INDEX schlag_geom_idx ON schlag USING GIST (geom);
CREATE INDEX boden_geom_idx  ON boden  USING GIST (geom);
CREATE INDEX gew_geom_idx    ON gewaesser USING GIST (geom);

-- Vorlesung 6: Bodenfeuchte-Messwerte
CREATE TABLE messung (
  sensor_id TEXT        NOT NULL,
  ts        TIMESTAMPTZ NOT NULL,
  vwc       DOUBLE PRECISION CHECK (vwc BETWEEN 0 AND 0.7),
  temp_c    DOUBLE PRECISION,
  PRIMARY KEY (sensor_id, ts)
);
CREATE TABLE messung_abgelehnt (
  id        SERIAL PRIMARY KEY,
  empfangen TIMESTAMPTZ NOT NULL DEFAULT now(),
  topic     TEXT,
  payload   TEXT,
  grund     TEXT
);
''')

h = gpd.read_file(f'{ROOT}/daten/hof_hasetal.gpkg', layer='schlaege'); b = gpd.read_file(f'{ROOT}/daten/boden.gpkg'); g = gpd.read_file(f'{ROOT}/daten/gewaesser.gpkg')
wkt = lambda geom: geom.wkt if False else __import__('shapely').wkt.dumps(geom, rounding_precision=1)
kult = ['Winterweizen', 'Zuckerrüben', 'Silomais', 'Grünland']
ins = HDR + "-- 02_inserts.sql: Beispieldaten (nach 01_ddl.sql ausführen)\nINSERT INTO betrieb(name) VALUES ('Hof Hasetal');\nINSERT INTO kultur(name) VALUES " + ", ".join(f"('{k}')" for k in kult) + ";\n"
ins += "INSERT INTO schlag(schlag_id, betrieb_id, bezeichnung, flaeche_ha, geom) VALUES\n" + ",\n".join(f"  ({int(r.schlag_id)}, 1, '{r.bezeichnung}', {r.geometry.area / 1e4:.2f}, ST_GeomFromText('{wkt(r.geometry)}', 25832))" for r in h.itertuples()) + ";\n"
ins += "INSERT INTO anbau(schlag_id, jahr, kultur_id) VALUES\n" + ",\n".join(f"  ({int(r.schlag_id)}, 2026, {kult.index(r.kultur_2026) + 1})" for r in h.itertuples()) + ";\n"
ins += """INSERT INTO betriebsmittel(name, typ, n_gehalt_prozent) VALUES
  ('KAS 27', 'Dünger', 27.0), ('Harnstoff', 'Dünger', 46.0), ('Fungizid X', 'Pflanzenschutzmittel', NULL);
INSERT INTO massnahme(schlag_id, datum, art, mittel_id, menge_kg_ha) VALUES
  (1, '2026-03-10', 'Düngung', 1, 250), (1, '2026-04-20', 'Düngung', 1, 200), (1, '2026-05-15', 'Pflanzenschutz', 3, 1),
  (2, '2026-04-05', 'Düngung', 2, 150), (3, '2026-05-12', 'Düngung', 1, 444), (4, '2026-04-25', 'Düngung', 1, 300);
"""
ins += "INSERT INTO gewaesser(name, geom) VALUES\n" + ",\n".join(f"  ('{r.name}', ST_GeomFromText('{wkt(r.geometry)}', 25832))" for r in g.itertuples()) + ";\n"
ins += "INSERT INTO boden(bodenart, geom) VALUES\n" + ",\n".join(f"  ('{r.bodenart}', ST_GeomFromText('{wkt(r.geometry)}', 25832))" for r in b.itertuples()) + ";\n"
w('02_inserts.sql', ins)

# Messwerte (gleiche Simulation wie daten/sensor_sim.py, ohne MQTT)
from datetime import datetime, timedelta, timezone
random.seed(1); vwc = {1: .30, 2: .28, 3: .33}; start = datetime(2026, 5, 1, tzinfo=timezone.utc); rows = []; rej = []
for i in range(600):
    ts = start + timedelta(minutes=10 * i)
    for s in (1, 2, 3):
        vwc[s] = min(.5, max(.1, vwc[s] + random.gauss(-.0003, .002)))
        if s == 2 and 200 <= i < 260: continue
        wv = vwc[s]
        if s == 3 and i >= 400: wv = .331
        if s == 1 and i == 300: wv = 1.9
        t = round(12 + random.gauss(0, .3), 1)
        (rej if wv > .7 else rows).append((f'schlag{s}_30cm', ts.isoformat(), round(wv, 4), t))
m = HDR + "-- 03_inserts_messung.sql: simulierte Bodenfeuchte, 3 Sensoren, 100 Stunden (Ausreißer, Ausfall, festhängend wie in Vorlesung 6)\n"
m += "INSERT INTO messung(sensor_id, ts, vwc, temp_c) VALUES\n" + ",\n".join(f"  ('{a}', '{b}', {c}, {d})" for a, b, c, d in rows) + ";\n"
m += "INSERT INTO messung_abgelehnt(topic, payload, grund) VALUES\n" + ",\n".join(f"  ('hof/hasetal/{a.replace('_30cm', '')}/bodenfeuchte/30cm', '{{\"ts\": \"{b}\", \"vwc\": {c}}}', 'vwc außerhalb 0..0,7')" for a, b, c, d in rej) + ";\n"
w('03_inserts_messung.sql', m)

# SQL aus den Folien je Vorlesung
for f in sorted(glob.glob(f'{ROOT}/de/folien/vl*.qmd')):
    vl = f[-6:-4]; t = open(f).read(); out = HDR + f"-- 10_vl{vl}_befehle.sql: alle SQL-Befehle aus den Folien von Vorlesung {int(vl)}\n-- Reihenfolge: 01_ddl.sql, 02_inserts.sql (und für VL 6: 03_inserts_messung.sql)\n"; n = 0
    for mm in re.finditer(r'^## (.*?)\n(.*?)(?=\n## |\n# |\Z)', t, re.S | re.M):
        title = re.sub(r'\{.*?\}', '', mm.group(1)).strip()
        for blk in re.findall(r'```sql\n(.*?)```', mm.group(2), re.S):
            n += 1; blk = blk.strip('\n')
            out += f"\n-- ---------------------------------------------------------\n-- Folie: {title}\n"
            lines = blk.split('\n')
            if lines[0].startswith('Frage:'): out += '-- ' + lines[0] + '\n'; lines = lines[1:]
            body = '\n'.join(lines)
            if re.match(r'\s*FROM', body): body = '-- (Fragment, kein vollständiger Befehl)\n' + '\n'.join('-- ' + l for l in lines)
            elif re.match(r'\s*CREATE TABLE', body): body = '-- (steht bereits in 01_ddl.sql)\n' + '\n'.join('-- ' + l for l in lines)
            elif re.search(r'^ERROR:', body, re.M): body = '-- (zeigt absichtlich Fehlermeldungen; zum Ausprobieren die Kommentarzeichen entfernen)\n' + '\n'.join('-- ' + l for l in lines)
            out += body + '\n'
    if n: w(f'10_vl{vl}_befehle.sql', out)
w('00_LIESMICH.txt', """Beispieldatenbank Hof Hasetal (fiktiv, alle Daten synthetisch)
=================================================================
Inhalt
  01_ddl.sql                 Datenbankschema (DDL): CREATE TABLE ...
  02_inserts.sql             Beispieldaten (12 Schläge mit Geometrie, Anbau, Betriebsmittel, Maßnahmen, Gewässer, Boden)
  03_inserts_messung.sql     simulierte Bodenfeuchte-Messwerte (Vorlesung 6)
  10_vlNN_befehle.sql        alle SQL-Befehle aus den Folien der Vorlesung NN

So geht es (Terminal, PostgreSQL mit PostGIS ist installiert)
  1. Datenbank anlegen:   createdb -h localhost -U DEIN_BENUTZER hasetal
  2. Schema anlegen:      psql -h localhost -U DEIN_BENUTZER -d hasetal -f 01_ddl.sql
  3. Daten laden:         psql -h localhost -U DEIN_BENUTZER -d hasetal -f 02_inserts.sql
                          psql -h localhost -U DEIN_BENUTZER -d hasetal -f 03_inserts_messung.sql
  4. Befehle ausprobieren: psql -h localhost -U DEIN_BENUTZER -d hasetal -f 10_vl02_befehle.sql
Statt DEIN_BENUTZER setzt du den Benutzernamen deiner Datenbank ein, das Passwort fragt psql ab.
Wer das Docker-Setup aus dem Ordner umgebung/ benutzt, startet es dort mit  docker compose up -d.

English: Example database Hof Hasetal (fictitious, all data synthetic). Run the files in the order 01, 02, 03 with psql; replace DEIN_BENUTZER by your database user name. The files 10_vlNN_befehle.sql hold all SQL commands from the slides of lecture NN.
""")
print(sorted(os.listdir(OUT)))
