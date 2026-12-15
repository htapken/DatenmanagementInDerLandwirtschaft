---
title: "Tutorial: ISO-XML und Maschinenprotokolle (ElementTree, pandas)"
---
**Prinzip aus den Folien:** ISO-XML (`TASKDATA.XML`) transportiert Schläge und Aufträge zwischen Büro-Software und Terminal. Ein Maschinenprotokoll ist eine Zeitreihe mit Position (VL 5). **Bibliotheken:** `xml.etree.ElementTree` (Standardbibliothek), `pandas`, `geopandas`.

## Installieren

```bash
pip install pandas geopandas
```

## 1. TASKDATA.XML lesen

{{CODE:vl05_taskdata_lesen.py}}

## 2. Schläge als GeoDataFrame

{{CODE:vl05_isoxml_schlaege.py}}

## 3. Protokoll laden und GNSS-Sätze prüfen

{{CODE:vl05_protokoll_laden.py}}

{{CODE:vl05_nmea_parsen.py}}

## Typische Stolpersteine

- Breite und Länge vertauscht: Schlag liegt an der falschen Stelle der Erde.
- Fix-Qualität ignoriert: ungenaue Positionen bleiben im Datensatz.
- Rohdatei nicht archiviert: Importe können Informationen verlieren.

**Weiter:** [Folien VL 5](../folien/vl05.html) · [Lernpfad Übung 4](../lernpfade/pfad-04.html)
