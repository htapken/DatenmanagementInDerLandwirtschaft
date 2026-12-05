**Lernziel:** Wetterdaten aggregieren und daraus agrarmeteorologische Kenngrößen berechnen.

**Daten:** `wetter_tag.csv` (Tmax, Tmin, Niederschlag, 122 Tage April bis Juli 2026, synthetisch), `wetter_stunden.csv` (Stundenwerte, UTC) und `stationen.csv` (vier Stationen). Optional können Sie den Ablauf mit echten DWD-Daten wiederholen, zum Beispiel über Bright Sky oder DWD Open Data.

## Aufgaben

1.  Laden Sie `wetter_tag.csv`. Berechnen Sie Tagesmittel, Temperatursumme (Basis 5 °C) und die kumulierte Temperatursumme.
2.  Berechnen Sie die Referenzverdunstung ET0 nach Hargreaves (Breite 52,3° N) und die klimatische Wasserbilanz (KWB) je Tag und kumuliert.
3.  Fassen Sie die Werte zu Monatswerten zusammen (Temperatur, Niederschlag, ET0, Gradtage, KWB). Geben Sie auch die Summen für Mai bis Juli an.
4.  Zählen Sie Sommertage (Tmax ≥ 25 °C), Heiße Tage (Tmax ≥ 30 °C), Frosttage (Tmin \< 0 °C) und Trockentage (Niederschlag \< 1 mm).
5.  Aggregieren Sie `wetter_stunden.csv` (UTC) zu Tageswerten und bilden Sie zusätzlich Tagessummen des Niederschlags im Fenster 06 bis 06 UTC. Erklären Sie den Unterschied.
6.  Übertragen Sie den Niederschlag von vier Stationen (`stationen.csv`) mit inverser Distanzgewichtung (Exponent 2) auf den Schlag und vergleichen Sie mit der nächsten Station und dem Mittelwert.

## Hilfen

Beiträge der Temperatursumme dürfen nicht negativ sein. Die Formel für die astronomische Strahlung steht im Vorlesungsskript (VL 7). `resample("D")` arbeitet in der Zeitzone des Index.

## Abgabe

Notebook mit Monatstabelle, Diagramm der kumulierten Wasserbilanz und kurzer Interpretation.
