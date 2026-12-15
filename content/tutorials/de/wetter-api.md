---
title: "Tutorial: Wetterdaten abrufen und aggregieren (requests, pandas)"
---
**Prinzip aus den Folien:** Wetterdaten kommen über REST-Schnittstellen und müssen vor der Auswertung zeitlich und räumlich vereinheitlicht werden (VL 7). **Bibliotheken:** `requests` ruft die API auf, `pandas` aggregiert, `numpy` rechnet.

## Installieren

```bash
pip install requests pandas numpy
```

## 1. Abruf über eine REST-API

Der Beispielaufruf nutzt die frei verfügbare Bright-Sky-API des DWD. Ohne Netzzugang läuft die Übung mit den mitgelieferten Dateien.

{{CODE:vl07_rest_wetter.py}}

## 2. Referenzverdunstung nach Hargreaves

{{CODE:vl07_hargreaves.py}}

## 3. Von der Station zum Schlag (IDW)

{{CODE:vl07_idw.py}}

## Typische Stolpersteine

- Zeitzone ignoriert: Niederschlag landet am falschen Tag.
- Aggregationsfenster nicht dokumentiert: Tagessummen sind nicht vergleichbar.
- Station mit Schlagwert gleichgesetzt: eine Station schätzt den Schlag nur.

**Weiter:** [Folien VL 7](../folien/vl07.html) · [Lernpfad Übung 6](../lernpfade/pfad-06.html)
