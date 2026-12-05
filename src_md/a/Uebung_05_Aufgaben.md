**Lernziel:** Einen Datenstrom robust empfangen, validieren, speichern und auf typische Sensorfehler prüfen.

**Daten:** `sensor_sim.py` (Simulator, veröffentlicht drei Bodenfeuchtesensoren im Zeitraffer).

## Aufgaben

1.  Starten Sie den MQTT-Broker (Mosquitto). Das Image `eclipse-mosquitto:2` nimmt ohne Konfigurationsdatei nur lokale Verbindungen im Container an. Binden Sie deshalb die mitgelieferte `mosquitto.conf` ein (`listener 1883`, `allow_anonymous true`, nur für die Übung).
2.  Legen Sie die Tabellen `messung` (Primärschlüssel Sensor und Zeit, Wertebereich per CHECK) und `messung_abgelehnt` an.
3.  Schreiben Sie einen Empfänger, der alle Nachrichten unter `hof/hasetal/#` liest und in `messung` speichert. Er muss mit defekten Nachrichten, Werten außerhalb des Bereichs und doppelt gesendeten Nachrichten (Idempotenz) umgehen, ohne abzustürzen. Abgelehnte Nachrichten werden mit Grund protokolliert.
4.  Starten Sie den Simulator und lassen Sie die Daten einlaufen.
5.  Werten Sie mit SQL aus: (a) Tagesmittel der Bodenfeuchte je Sensor, (b) Lücken von mehr als 30 Minuten, (c) festhängende Sensoren (12 aufeinanderfolgende Messungen mit identischem Wert).
6.  Beschreiben Sie je Sensor, welcher Fehler vorliegt und wie ein Betreiber ihn automatisch erkennen und melden könnte.

## Hilfen

Starten Sie zuerst den Empfänger, dann den Simulator. Für (b) und (c) helfen Fensterfunktionen (`LAG`, `MIN` und `MAX` mit `OVER`). Speichern Sie Zeiten als `TIMESTAMPTZ`.

## Abgabe

Schema, Empfänger, SQL-Abfragen, Ergebnisse und die Fehlerbeschreibung.
