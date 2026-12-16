---
title: "Tutorial: evaluating tables with pandas"
---
**Principle from the slides:** data are checked first, then evaluated, and every cleaning is documented (L10). **Library:** `pandas` works with tables (DataFrames). **Data:** `daten/ertrag_schlag1.csv` from `dm-daten.zip` (combine yield file, 3,748 rows).

## Install

```bash
pip install pandas matplotlib
```

## 1. Read and look at it

```python
import pandas as pd
e = pd.read_csv("daten/ertrag_schlag1.csv", parse_dates=["zeit"])
print(e.shape)        # (3748, 6)
print(e.head())       # first rows
print(e.dtypes)       # data types
e.describe()          # mean, minimum, maximum per column
```

`parse_dates` turns the column `zeit` into real timestamps (here with UTC). Always check first the number of rows, data types and value ranges. The maximum of 296.1 dt/ha is implausible and deserves a closer look.

## 2. Check quality

```python
print(e.isna().sum().sum())            # missing values: 0
print(e.zeit.is_monotonic_increasing)  # time rises: True
print(e.zeit.duplicated().sum())       # duplicate timestamps: 0
print((e.ertrag_dt_ha == 0).sum())     # zero values: 40
```

These are the dimensions completeness, uniqueness and validity from L10 in four lines.

## 3. Filter and apply rules

Filters are Boolean conditions. Combine them with `&` (and) and `|` (or), each condition in parentheses:

```python
roh = e.copy()                                   # raw data stay unchanged
m = e[e.geschw_kmh >= 1.0]                       # remove standstill
m = m[m.ertrag_dt_ha.between(0, 200)]            # value range
print(len(roh), len(m), round(m.ertrag_dt_ha.mean(), 1))
```

Work on a copy and store the result in a new variable. Note how many rows each rule removes. That gives the quality report.

## 4. New columns and groups

```python
e["stunde"] = e.zeit.dt.floor("h")
je_stunde = e.groupby("stunde").agg(
    punkte=("ertrag_dt_ha", "size"),
    ertrag=("ertrag_dt_ha", "mean"))
print(je_stunde.round(1))
```

`groupby` combines rows into groups and `agg` computes key figures per group. It corresponds to `GROUP BY` in SQL.

## 5. Join tables and read from the database

```python
import pandas as pd
from sqlalchemy import create_engine
engine = create_engine("postgresql+psycopg://agrar:agrar@localhost:5432/agrar")
s = pd.read_sql("SELECT schlag_id, bezeichnung, flaeche_ha FROM schlag", engine)
h = pd.read_csv("daten/historie.csv")
print(h.columns.tolist())
```

With `pd.merge(a, b, on="schlag_id", how="left")` you join two tables like a `LEFT JOIN`. You see the column names of `historie.csv` with `h.columns`.

## 6. A simple chart

```python
import matplotlib.pyplot as plt
e.ertrag_dt_ha.plot.hist(bins=40)
plt.xlabel("Yield (dt/ha)")
plt.show()
```

A histogram shows zero values and outliers immediately. Always label axes with the unit.

## 7. Save

```python
m.to_parquet("ertrag_silber.parquet")   # compact, keeps data types (needs pyarrow)
m.to_csv("ertrag_bereinigt.csv", index=False)
```

## Typical pitfalls

- **`SettingWithCopyWarning`:** you are changing a partial view. Create a real copy with `.copy()`.
- **Filling gaps with 0:** `fillna(0)` distorts means. Gaps stay `NaN` until you decide deliberately (L10).
- **Time zone forgotten:** store times in UTC and convert to local time only for display.
- **Mixing up units:** 85 dt/ha are 8.5 t/ha. Write the unit into the column name.

**Next:** [Cleaning and smoothing time series](zeitreihen.html) · [Slides L10](../folien/vl10.html) · [Learning path, exercise 8](../lernpfade/pfad-08.html)
