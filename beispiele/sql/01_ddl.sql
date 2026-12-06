-- Lizenz: CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück (https://creativecommons.org/licenses/by/4.0/)
-- Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken, Hochschule Osnabrück
-- Beispieldatenbank Hof Hasetal (fiktiv, alle Daten synthetisch), PostgreSQL 16 mit PostGIS
-- 01_ddl.sql: Datenbankschema (DDL) der Beispieldatenbank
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
