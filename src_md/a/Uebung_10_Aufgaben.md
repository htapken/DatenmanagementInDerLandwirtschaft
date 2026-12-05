**Lernziel:** Eine reproduzierbare, idempotente Pipeline bauen, die Wetter-, Satelliten- und Schlagdaten zu Merkmalen verbindet, ein Ertragsmodell validiert und eine Prognose mit Bericht liefert.

**Szenario:** Winterweizen auf allen zwölf Schlägen des Hof Hasetal, Saison 2026. Bearbeitungszeit: eine Woche (Projektaufgabe, Funktionen aus den Übungen 6 und 7 werden wiederverwendet). Eingaben: `wetter_tag.csv` (Übung 6), der Szenenstapel `szenen/*.tif` (Übung 7), `bodenpunkte.csv`, `hof_hasetal.gpkg` und `historie.csv` (10 Jahre, 12 Schläge, 120 Zeilen mit NDVI-Maximum, Temperatursumme und Wasserbilanz von Mai bis Juli, Bodenpunkten und Ertrag).

## Aufgaben

1.  **Bronze:** Kopieren Sie die Eingabedateien unverändert nach `data/bronze`. Eine bereits vorhandene Datei mit gleichem Hash wird nicht überschrieben.
2.  **Silber:** Berechnen Sie aus dem Wetter die Temperatursumme und die klimatische Wasserbilanz für Mai bis Juli 2026 und aus den Szenen (mit Wolkenmaske, Anteil gültiger Pixel mindestens 80 %, Glättung) das NDVI-Maximum je Schlag. Fügen Sie die Bodenpunkte hinzu und speichern Sie die Merkmalstabelle als Parquet-Datei.
3.  **Gold:** Validieren Sie drei Modelle (Mittelwert, lineare Regression, Random Forest) auf der Historie mit Gruppierung nach Schlag (`GroupKFold`, 5 Folds). Trainieren Sie die Modelle auf der gesamten Historie und prognostizieren Sie die Erträge 2026. Prüfen Sie, wie weit die Merkmale 2026 von der Historie abweichen (z-Wert des Mittels gegen Mittel und Standardabweichung der Historie).
4.  **Idempotenz:** Führen Sie die Pipeline zweimal aus. Beim zweiten Lauf darf nichts neu berechnet werden.
5.  **Bericht:** Schreiben Sie die Kennzahlen der Modelle (RMSE, R²) und den Hinweis zur Extrapolation in eine JSON-Datei.
6.  **Interpretation:** Vergleichen Sie die Prognosen mit der Historie. Welche Modelle sind glaubwürdig, welche Warnzeichen erkennen Sie?

## Hilfen

Verwenden Sie Funktionen aus den Übungen 6 und 7 wieder. Geben Sie Pfade relativ zum Projektordner an. Berichten Sie auch, was Sie nicht prüfen konnten.

## Abgabe

Pipeline-Skript, die beiden Lauf-Protokolle, Merkmals- und Prognosetabelle, Bericht und eine Seite Dokumentation (Annahmen, Prüfungen, Grenzen). Die Übung eignet sich als Prüfungsleistung (Projektarbeit).
