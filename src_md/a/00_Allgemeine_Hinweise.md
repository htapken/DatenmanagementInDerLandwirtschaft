Agrarsystemtechnologien, 4. Semester, Hochschule Osnabrück

## Beispielbetrieb

Alle Übungen nutzen den fiktiven „Hof Hasetal“: 12 Schläge mit je 13,5 ha im Raum Osnabrück. Alle Daten sind frei erfunden. Die Daten liegen im Ordner `daten` dieses Pakets, die Umgebung (Datenbank, Broker) im Ordner `umgebung`.

## Aufwand und Abgabe

Je Übung etwa 6 Stunden je Studierendem. Die Bearbeitung erfolgt in Zweiergruppen, die sich in Woche 1 bilden. Abgabe je Gruppe als Jupyter-Notebook (`.ipynb`) mit ausgeführten Zellen, Markdown-Erläuterungen und kurzer Begründung Ihrer Entscheidungen. SQL-Skripte als Textdatei beilegen. Das Notebook muss von oben nach unten ohne Fehler laufen. Beide Gruppenmitglieder nennen ihre Beiträge.

## Bewertung (je Übung und Gruppe 100 Punkte)

| Kriterium                                                                            | Punkte |
|--------------------------------------------------------------------------------------|--------|
| Fachliche Korrektheit der Ergebnisse                                                 | 50     |
| Nachvollziehbarkeit (Kommentare, Erläuterung, Begründung von Entscheidungen)         | 20     |
| Reproduzierbarkeit (läuft von oben nach unten, keine festen Pfade, Pakete angegeben) | 20     |
| Kritische Interpretation und Grenzen                                                 | 10     |

## Werkzeuge

Python 3.12 mit JupyterLab, pandas, numpy, matplotlib, geopandas, shapely, pyproj, rasterio, scipy, scikit-learn, pandera, paho-mqtt, psycopg, SQLAlchemy, fastapi und httpx. PostgreSQL 16 mit PostGIS 3 und Mosquitto 2 per Docker Compose (`umgebung/docker-compose.yml`). Eine Schritt-für-Schritt-Anleitung zur Einrichtung steht auf der Seite „Downloads“ unter „Hinweise für Programmieranfänger“.

## Zeitplan

Die Vorlesungszeit umfasst 14 Wochen. Neben der Vorlesung (90 Minuten) gibt es jede Woche einen eigenen Übungstermin von 90 Minuten, getrennt von der Vorlesung. Die Aufgaben werden wochenweise bearbeitet: Ausgabe in Woche x, Abgabe in Woche x+1, im Übungstermin der Folgewoche folgt die Besprechung. Die Bearbeitung erfolgt in Zweiergruppen.

| Übung            | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   | 10  |
|------------------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| Ausgabe in Woche | 2   | 3   | 4   | 5   | 6   | 7   | 9   | 10  | 11  | 13  |
| Abgabe in Woche  | 3   | 4   | 5   | 6   | 7   | 8   | 10  | 11  | 12  | 14  |

In Woche 1 bilden sich die Gruppen und die Umgebung wird eingerichtet. In den Wochen 8 und 12 gibt es keine Neuausgabe, der Übungstermin dient der Besprechung und für Fragen.

## Reihenfolge und Übersicht

Übung 1 legt die Datenbank an, Übung 3 baut darauf auf. Die Ergebnisse der Übungen 6 und 7 werden in Übung 10 weiterverwendet.

| Nr. | Thema                                 | zu VL  |
|-----|---------------------------------------|--------|
| 1   | Datenmodell, PostgreSQL, SQL          | 2      |
| 2   | Geodaten, CRS, Flächen                | 3      |
| 3   | PostGIS, Verschneidung, Raumindex     | 4      |
| 4   | ISO-XML, Maschinendaten               | 5      |
| 5   | MQTT, Zeitreihen                      | 6      |
| 6   | Wetter, Temperatursumme, Wasserbilanz | 7      |
| 7   | Sentinel-2, NDVI-Zeitreihe            | 8, 9   |
| 8   | Ertragsdaten bereinigen               | 10     |
| 9   | REST-API, OGC, Metadaten              | 11     |
| 10  | Mini-Projekt Pipeline mit Modell      | 12, 13 |
