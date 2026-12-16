---
title: "Tutorial: ISO-XML and machine logs (ElementTree, pandas)"
---
**Principle from the slides:** ISO-XML (`TASKDATA.XML`) transports fields and tasks between office software and terminal. A machine log is a time series with position (L5). **Libraries:** `xml.etree.ElementTree` (standard library), `pandas`, `geopandas`.

## Install

```bash
pip install pandas geopandas
```

## 1. Read TASKDATA.XML

{{CODE:vl05_taskdata_lesen.py}}

## 2. Fields as a GeoDataFrame

{{CODE:vl05_isoxml_schlaege.py}}

## 3. Load the log and check GNSS sentences

{{CODE:vl05_protokoll_laden.py}}

{{CODE:vl05_nmea_parsen.py}}

## Typical pitfalls

- Latitude and longitude swapped: the field lies in the wrong place on Earth.
- Fix quality ignored: inaccurate positions stay in the dataset.
- Raw file not archived: imports can lose information.

**Next:** [Slides L5](../folien/vl05.html) · [Learning path, exercise 4](../lernpfade/pfad-04.html)
