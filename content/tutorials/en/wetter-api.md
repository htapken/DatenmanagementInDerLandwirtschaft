---
title: "Tutorial: fetching and aggregating weather data (requests, pandas)"
---
**Principle from the slides:** weather data come through REST interfaces and must be harmonised in time and space before analysis (L7). **Libraries:** `requests` calls the API, `pandas` aggregates, `numpy` computes.

## Install

```bash
pip install requests pandas numpy
```

## 1. Fetch via a REST API

The example call uses the freely available Bright Sky API of the DWD. Without network access the exercise runs with the supplied files.

{{CODE:vl07_rest_wetter.py}}

## 2. Reference evaporation after Hargreaves

{{CODE:vl07_hargreaves.py}}

## 3. From station to field (IDW)

{{CODE:vl07_idw.py}}

## Typical pitfalls

- Time zone ignored: rain ends up on the wrong day.
- Aggregation window not documented: daily totals are not comparable.
- Station value equated with the field: a station only estimates the field.

**Next:** [Slides L7](../folien/vl07.html) · [Learning path, exercise 6](../lernpfade/pfad-06.html)
