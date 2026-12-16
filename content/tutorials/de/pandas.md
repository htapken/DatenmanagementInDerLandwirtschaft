---
title: "Tutorial: Tabellen mit pandas auswerten"
---
**Prinzip aus den Folien:** Daten werden zuerst geprüft, dann ausgewertet, und jede Bereinigung wird dokumentiert (VL 10). **Bibliothek:** `pandas` arbeitet mit Tabellen (DataFrames). **Daten:** `daten/ertrag_schlag1.csv` aus `dm-daten.zip` (Mähdrescher-Ertragsdatei, 3.748 Zeilen).

## Installieren

```bash
pip install pandas matplotlib
```

## 1. Einlesen und ansehen

```python
import pandas as pd
e = pd.read_csv("daten/ertrag_schlag1.csv", parse_dates=["zeit"])
print(e.shape)        # (3748, 6)
print(e.head())       # erste Zeilen
print(e.dtypes)       # Datentypen
e.describe()          # Mittel, Minimum, Maximum je Spalte
```

`parse_dates` macht aus der Spalte `zeit` echte Zeitstempel (hier mit UTC). Prüfen Sie immer zuerst Zahl der Zeilen, Datentypen und Wertebereiche. Der Höchstwert von 296,1 dt/ha ist unplausibel und gehört genauer angesehen.

## 2. Qualität prüfen

```python
print(e.isna().sum().sum())            # fehlende Werte: 0
print(e.zeit.is_monotonic_increasing)  # Zeit steigt: True
print(e.zeit.duplicated().sum())       # doppelte Zeitstempel: 0
print((e.ertrag_dt_ha == 0).sum())     # Nullwerte: 40
```

Das sind die Dimensionen Vollständigkeit, Eindeutigkeit und Validität aus VL 10 in vier Zeilen.

## 3. Filtern und Regeln anwenden

Filter sind boolesche Bedingungen. Verknüpfen Sie sie mit `&` (und) sowie `|` (oder), jede Bedingung in Klammern:

```python
roh = e.copy()                                   # Rohdaten bleiben unverändert
m = e[e.geschw_kmh >= 1.0]                       # Stillstand entfernen
m = m[m.ertrag_dt_ha.between(0, 200)]            # Wertebereich
print(len(roh), len(m), round(m.ertrag_dt_ha.mean(), 1))
```

Arbeiten Sie auf einer Kopie und legen Sie das Ergebnis in einer neuen Variablen ab. Notieren Sie, wie viele Zeilen jede Regel entfernt. Das ergibt den Qualitätsbericht.

## 4. Neue Spalten und Gruppen

```python
e["stunde"] = e.zeit.dt.floor("h")
je_stunde = e.groupby("stunde").agg(
    punkte=("ertrag_dt_ha", "size"),
    ertrag=("ertrag_dt_ha", "mean"))
print(je_stunde.round(1))
```

`groupby` fasst Zeilen zu Gruppen zusammen und `agg` berechnet je Gruppe Kennzahlen. Es entspricht dem `GROUP BY` aus SQL.

## 5. Tabellen verbinden und aus der Datenbank lesen

```python
import pandas as pd
from sqlalchemy import create_engine
engine = create_engine("postgresql+psycopg://agrar:agrar@localhost:5432/agrar")
s = pd.read_sql("SELECT schlag_id, bezeichnung, flaeche_ha FROM schlag", engine)
h = pd.read_csv("daten/historie.csv")
print(h.columns.tolist())
```

Mit `pd.merge(a, b, on="schlag_id", how="left")` verbinden Sie zwei Tabellen wie einen `LEFT JOIN`. Die Spaltennamen von `historie.csv` sehen Sie mit `h.columns`.

## 6. Eine einfache Grafik

```python
import matplotlib.pyplot as plt
e.ertrag_dt_ha.plot.hist(bins=40)
plt.xlabel("Ertrag (dt/ha)")
plt.show()
```

Ein Histogramm zeigt Nullwerte und Ausreißer sofort. Beschriften Sie Achsen immer mit der Einheit.

## 7. Speichern

```python
m.to_parquet("ertrag_silber.parquet")   # kompakt, behält Datentypen (benötigt pyarrow)
m.to_csv("ertrag_bereinigt.csv", index=False)
```

## Typische Stolpersteine

- **`SettingWithCopyWarning`:** Sie ändern eine Teilansicht. Mit `.copy()` eine echte Kopie anlegen.
- **Lücken mit 0 füllen:** `fillna(0)` verfälscht Mittelwerte. Lücken bleiben `NaN`, bis Sie bewusst entscheiden (VL 10).
- **Zeitzone vergessen:** Speichern Sie Zeiten in UTC und rechnen Sie nur zur Anzeige in Ortszeit.
- **Verwechslung von Einheiten:** 85 dt/ha sind 8,5 t/ha. Schreiben Sie die Einheit in den Spaltennamen.

**Weiter:** [Zeitreihen bereinigen und glätten](zeitreihen.html) · [Folien VL 10](../folien/vl10.html) · [Lernpfad Übung 8](../lernpfade/pfad-08.html)
