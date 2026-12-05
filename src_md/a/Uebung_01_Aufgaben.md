**Lernziel:** Ein Betriebsdatenmodell entwerfen, in PostgreSQL umsetzen und mit SQL auswerten.

**Daten:** `hof_hasetal.gpkg` (Schläge mit Bezeichnung und Kultur 2026).

## Aufgaben

1.  Entwerfen Sie ein ER-Modell für den Betrieb mit Schlägen, Kulturen je Jahr, Betriebsmitteln und Maßnahmen (Aussaat, Düngung, Pflanzenschutz, Ernte). Zeichnen Sie das Modell und begründen Sie die Kardinalitäten.
2.  Setzen Sie das Modell als SQL-Schema um (Primär- und Fremdschlüssel, mindestens drei CHECK- oder UNIQUE-Bedingungen).
3.  Laden Sie die Schlaggrunddaten aus `hof_hasetal.gpkg` (Bezeichnung, Fläche, Kultur 2026) per Python in die Datenbank und tragen Sie die Betriebsmittel und Maßnahmen aus der Tabelle unten ein.
4.  Schreiben Sie SQL-Abfragen für: (a) Fläche je Kultur 2026, (b) Stickstoffdüngung je Schlag in kg N/ha und kg N gesamt, (c) Schläge ohne Düngung 2026, (d) kumulierte Stickstoffmenge je Schlag nach Datum.
5.  Testen Sie, dass ein ungültiger Datensatz (negative Menge) abgewiesen wird.

| Schlag | Datum      | Art            | Mittel             | Menge (kg Produkt/ha) |
|--------|------------|----------------|--------------------|-----------------------|
| 1      | 2026-03-10 | Düngung        | KAS 27 (27 % N)    | 250                   |
| 1      | 2026-04-20 | Düngung        | KAS 27             | 200                   |
| 1      | 2026-05-15 | Pflanzenschutz | Fungizid X         | 1                     |
| 2      | 2026-04-05 | Düngung        | Harnstoff (46 % N) | 150                   |
| 3      | 2026-05-12 | Düngung        | KAS 27             | 444                   |
| 4      | 2026-04-25 | Düngung        | KAS 27             | 300                   |

## Hilfen

Die Fläche lässt sich aus der Geometrie in einem metrischen Koordinatensystem berechnen. Der Stickstoffgehalt gehört zum Betriebsmittel, nicht zur Maßnahme. Für Aufgabe 4d hilft eine Fensterfunktion.

## Abgabe

ER-Diagramm (Bild), SQL-Schema, Ladeskript, Abfragen mit Ergebnissen.
