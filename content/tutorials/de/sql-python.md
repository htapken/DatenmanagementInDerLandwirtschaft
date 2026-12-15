---
title: "Tutorial: PostgreSQL aus Python (SQLAlchemy, pandas)"
---
**Prinzip aus den Folien:** Die Datenbank rechnet, Python holt das Ergebnis ab (VL 2). **Bibliotheken:** `sqlalchemy` baut die Verbindung auf, `psycopg` ist der Treiber, `pandas.read_sql` lädt Abfrageergebnisse als DataFrame.

## Installieren

```bash
pip install sqlalchemy "psycopg[binary]" pandas
```

## Verbindung mit Platzhaltern

Benutzer, Passwort und Datenbankname sind Platzhalter. Tragen Sie Ihre eigenen Werte ein oder lesen Sie sie aus Umgebungsvariablen. Passwörter gehören nie in veröffentlichten Quelltext.

{{CODE:vl02_abfrage_dataframe.py}}

## Typische Stolpersteine

- Verbindung scheitert: läuft der Datenbankserver (Docker Compose), stimmen Host, Port, Benutzer?
- Parameter nie per String-Verkettung einbauen, sondern als Parameter übergeben (Schutz vor SQL-Injektion).
- Zeiten als `TIMESTAMPTZ` speichern.

**Weiter:** [Folien VL 2](../folien/vl02.html) · [Lernpfad Übung 1](../lernpfade/pfad-01.html)
