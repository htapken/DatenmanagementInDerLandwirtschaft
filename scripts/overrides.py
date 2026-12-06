import re
"""Gezielte Ueberarbeitung einzelner Folien: (vl, Titelanfang) -> Funktion(body, lang) -> body; TOV: neuer Titel."""
def fig(n, alt_de, alt_en):
    return {'de': f'![](../../assets/figs/{n}-de.svg){{fig-alt="{alt_de}"}}', 'en': f'![](../../assets/figs/{n}-en.svg){{fig-alt="{alt_en}"}}'}
OVRF = {}; TOV = {}
def ov(vl, pref, de, en, title=None):
    OVRF[(vl, pref)] = lambda body, l, de=de, en=en: ['\n'.join(de if l == 'de' else en)]
    if title: TOV[(vl, pref)] = {'de': title[0], 'en': title[1]}
def ovf(vl, pref, f, title=None):
    OVRF[(vl, pref)] = f
    if title: TOV[(vl, pref)] = {'de': title[0], 'en': title[1]}

# ---- VL1 Folie 18: Big Data
ov(1, 'Die vier V',
 ["**Big Data** bezeichnet Datenbestände, die wegen ihrer Menge, Geschwindigkeit, Vielfalt und Unsicherheit mit klassischen Methoden schwer zu speichern und auszuwerten sind. Beschrieben werden sie durch die vier V:", "",
  "| V | Bedeutung | Beispiel Landwirtschaft | Aufwand im Betrieb |", "|---|---|---|---|",
  "| **Volume** | Datenmenge | Satellitenzeitreihen, Drohnen-Orthomosaike | selten das Problem |",
  "| **Velocity** | Datenstrom, Geschwindigkeit | Maschinentelemetrie, Sensoren im Minutentakt | mittel |",
  "| **Variety** | Vielfalt der Formate und Quellen | viele Hersteller, wenig Standardisierung | **groß** |",
  "| **Veracity** | Verlässlichkeit der Daten | Kalibrierung, Ausfälle, Drift, Eingabefehler | **groß** |", "",
  "In der Landwirtschaft liegt der größte Aufwand bei Variety und Veracity, nicht beim reinen Datenvolumen."],
 ["**Big data** means data sets that are hard to store and analyse with classical methods because of their volume, velocity, variety and uncertainty. They are described by the four Vs:", "",
  "| V | Meaning | Example in agriculture | Effort on the farm |", "|---|---|---|---|",
  "| **Volume** | amount of data | satellite time series, drone orthomosaics | rarely the problem |",
  "| **Velocity** | data stream, speed | machine telemetry, sensors every minute | medium |",
  "| **Variety** | variety of formats and sources | many manufacturers, little standardisation | **high** |",
  "| **Veracity** | reliability of the data | calibration, outages, drift, input errors | **high** |", "",
  "In agriculture the greatest effort lies in variety and veracity, not in the raw data volume."],
 ('Big Data und die vier V', 'Big data and the four Vs'))
# ---- VL1 Folie 20: Lebenszyklus als Grafik mit Nummern
F = fig('lebenszyklus', 'Datenlebenszyklus in acht nummerierten Stufen mit Rückkopplung', 'Data life cycle in eight numbered stages with feedback')
ov(1, 'Der Datenlebenszyklus', [F['de'], 'Jede Stufe braucht Verantwortliche, Regeln und Dokumentation. Fehler, die früh entstehen, wirken in allen späteren Stufen weiter.'],
   [F['en'], 'Every stage needs people in charge, rules and documentation. Errors that arise early affect all later stages.'])
# ---- VL1 Folie 23
def f23(body, l):
    body = list(body)
    for k, b in enumerate(body):
        m_ = re.search(r'(^|\n)(Frage:|Question:)', b)
        if m_:
            body[k] = b[:m_.start() + len(m_.group(1))] + ('Frage: Soll, Ist und Kartei weichen leicht ab. Welcher Wert gilt für den Nachweis, und wer entscheidet das?\n\nHerkunft der Zahlen: Auftrag und Maschinenprotokoll (`TASKDATA.XML`, `protokoll_schlag3.csv`) stammen aus Übung 4, die Schlagkartei aus Übung 1. Alle Daten sind synthetisch.' if l == 'de' else
                       'Question: target, actual and register differ slightly. Which value counts as evidence, and who decides?\n\nWhere the numbers come from: order and machine log (`TASKDATA.XML`, `protokoll_schlag3.csv`) are from exercise 4, the field register from exercise 1. All data are synthetic.')
    return body
ovf(1, 'Fallbeispiel Düngung', f23)
# ---- VL1 Folie 30: Hofkarte
def f30(body, l):
    F = fig('hofkarte', 'Karte der zwölf Schläge', 'Map of the twelve fields')[l]
    tab = body[0]; rest = [b for b in body[1:]]
    return ['::: {.columns}', '::: {.column width="52%"}', F, ':::', '::: {.column width="48%"}', tab, '', *rest, ':::', ':::']
ovf(1, 'Beispielbetrieb', f30)
# ---- VL1 Folie 35 und VL6: Sensorbilder mit Ausreisser
def fsens(body, l):
    body = list(body); body[0] = fig('sensoren', 'Drei Sensorkurven mit Ausreißer, Ausfall und festhängendem Wert', 'Three sensor curves with outlier, outage and stuck value')[l]; return body
ovf(1, 'Beispiel: Drei Sensoren', fsens); ovf(6, 'Drei Sensoren, drei Fehlerbilder', fsens)
# ---- VL1 Folie 36: Temperatursumme
ov(1, 'Beispiel: Temperatursumme',
 ["| Tag | Tmax °C | Tmin °C | Mittel °C | Beitrag (Gradtage) | Summe |", "|---|---|---|---|---|---|", "| 1 | 14 | 4 | 9 | 4 | 4 |", "| 2 | 18 | 8 | 13 | 8 | 12 |", "| 3 | 9 | 1 | 5 | 0 | 12 |", "| 4 | 6 | −2 | 2 | 0 | 12 |", "| 5 | 20 | 10 | 15 | 10 | 22 |", "",
  "**So wird gerechnet** (Basistemperatur im Beispiel 5 °C)", "",
  "- **Mittel** = (Tmax + Tmin) / 2, an Tag 1: (14 + 4) / 2 = 9",
  "- **Beitrag** = die Wärme, die der Tag zur Entwicklung beiträgt: Mittel − Basis, mindestens 0. An Tag 1: 9 − 5 = 4. Kalte Tage geben 0, nie einen negativen Wert (Tag 3 und 4).",
  "- **Summe** = laufende Summe der Beiträge, nach fünf Tagen 22 Gradtage", "",
  "Anwendung: Vorhersage von Entwicklungsstadien und Erntezeitpunkt (VL 7)."],
 ["| Day | Tmax °C | Tmin °C | Mean °C | Contribution (degree days) | Sum |", "|---|---|---|---|---|---|", "| 1 | 14 | 4 | 9 | 4 | 4 |", "| 2 | 18 | 8 | 13 | 8 | 12 |", "| 3 | 9 | 1 | 5 | 0 | 12 |", "| 4 | 6 | −2 | 2 | 0 | 12 |", "| 5 | 20 | 10 | 15 | 10 | 22 |", "",
  "**How it is calculated** (base temperature 5 °C in the example)", "",
  "- **Mean** = (Tmax + Tmin) / 2, on day 1: (14 + 4) / 2 = 9",
  "- **Contribution** = the warmth the day adds to development: mean − base, at least 0. Day 1: 9 − 5 = 4. Cold days give 0, never a negative value (days 3 and 4).",
  "- **Sum** = running sum of the contributions, 22 degree days after five days", "",
  "Use: predicting development stages and harvest date (L 7)."])
# ---- VL1 Folie 37: NDVI
def f37(body, l):
    chart = body[0]
    if l == 'de':
        tab = ["| Oberfläche | Rot | NIR | NDVI | Deutung |", "|---|---|---|---|---|", "| dichter Bestand | 0,05 | 0,45 | 0,80 | gesunde, dichte Vegetation |", "| lückiger Bestand | 0,10 | 0,30 | 0,50 | lückige oder junge Vegetation |", "| offener Boden | 0,25 | 0,30 | 0,09 | kaum Vegetation |", "| Wasser | 0,04 | 0,02 | −0,33 | negativ: Wasser verschluckt Nahinfrarot |", "",
               "**Rot und NIR** sind Reflexionsgrade (0 bis 1): Anteil des Lichts, der im roten bzw. nahinfraroten Band zurückgeworfen wird. **NDVI** = (NIR − Rot) / (NIR + Rot), Werte von −1 bis +1. Grüne Pflanzen schlucken Rot und werfen Nahinfrarot stark zurück, deshalb steigt der NDVI mit der Vegetationsdichte.", "",
               "Beispiel dichter Bestand: (0,45 − 0,05) / (0,45 + 0,05) = 0,40 / 0,50 = 0,80. Das Diagramm zeigt die vier NDVI-Werte. Beispielwerte, keine Messungen."]
    else:
        tab = ["| Surface | Red | NIR | NDVI | Interpretation |", "|---|---|---|---|---|", "| dense crop | 0.05 | 0.45 | 0.80 | healthy, dense vegetation |", "| patchy crop | 0.10 | 0.30 | 0.50 | patchy or young vegetation |", "| bare soil | 0.25 | 0.30 | 0.09 | hardly any vegetation |", "| water | 0.04 | 0.02 | −0.33 | negative: water absorbs near infrared |", "",
               "**Red and NIR** are reflectances (0 to 1): the share of light reflected in the red or near-infrared band. **NDVI** = (NIR − Red) / (NIR + Red), values from −1 to +1. Green plants absorb red and reflect near infrared strongly, so NDVI rises with vegetation density.", "",
               "Example dense crop: (0.45 − 0.05) / (0.45 + 0.05) = 0.40 / 0.50 = 0.80. The chart shows the four NDVI values. Example values, not measurements."]
    return [chart, '\n'.join(tab)]
ovf(1, 'Beispiel: NDVI aus', f37)
# ---- VL2 Folie 34: relational und Dokument
ov(2, 'Dieselbe Messung',
 ['::: {.columns}', '::: {.column width="46%"}', '**Relational: eine Zeile der Tabelle `messwert`**', '', '| sensor_id | ts | vwc | temp_c |', '|---|---|---|---|', '| schlag3_30cm | 2026-05-01 00:00 | 0,30 | 12,1 |', ':::', '::: {.column width="54%"}', '**Dokument: dieselbe Messung als JSON**', '', '```json\n{\n  "sensor": "schlag3_30cm",\n  "ts": "2026-05-01T00:00:00Z",\n  "vwc": 0.30,\n  "temp_c": 12.1,\n  "geraet": {"typ": "Bodensonde", "firmware": "2.1"}\n}\n```', ':::', ':::', '',
  '- **Relational**: feste Spalten mit Datentypen, die Prüfung leistet das Datenbankschema (NOT NULL, CHECK). Die Gerätedaten stehen in einer eigenen Tabelle.',
  '- **Dokument**: die Struktur darf je Dokument abweichen, Geräteangaben sind verschachtelt. Die Prüfung muss die Anwendung leisten.',
  '- **Faustregel**: feste, stark verknüpfte Daten relational, wechselnde Strukturen als Dokument.'],
 ['::: {.columns}', '::: {.column width="46%"}', '**Relational: one row of the table `messwert`**', '', '| sensor_id | ts | vwc | temp_c |', '|---|---|---|---|', '| schlag3_30cm | 2026-05-01 00:00 | 0.30 | 12.1 |', ':::', '::: {.column width="54%"}', '**Document: the same measurement as JSON**', '', '```json\n{\n  "sensor": "schlag3_30cm",\n  "ts": "2026-05-01T00:00:00Z",\n  "vwc": 0.30,\n  "temp_c": 12.1,\n  "device": {"type": "soil probe", "firmware": "2.1"}\n}\n```', ':::', ':::', '',
  '- **Relational**: fixed columns with data types, checking is done by the database schema (NOT NULL, CHECK). Device data live in a table of their own.',
  '- **Document**: the structure may differ per document, device data are nested. The application has to do the checking.',
  '- **Rule of thumb**: fixed, strongly linked data relational, changing structures as documents.'])
# ---- VL2 Folie 6: drei Ebenen (Datenmodell und Datenschema)
ov(2, 'Vom Sachverhalt zum Modell',
 ["| Ebene | Frage | Datenmodell (Beschreibungsmittel) | Datenschema (Ergebnis für den Hof) |", "|---|---|---|---|",
  "| **Konzeptionell** | Was gibt es, wie hängt es zusammen? | ER-Modell | ER-Schema: Schlag gehört zu Betrieb, pro Jahr eine Kultur |",
  "| **Logisch** | Wie sieht das in Tabellen aus? | relationales Modell | schlag(schlag_id, betrieb_id, bezeichnung, flaeche_ha) |",
  "| **Physisch** | Wie speichert das System es? | Speicherstrukturen | flaeche_ha NUMERIC(8,2), Index auf (schlag_id, datum) |", "",
  "**Datenmodell** = Beschreibungsmittel (z. B. ER-Modell, relationales Modell, Dokumentenmodell). **Datenschema** = die mit einem Datenmodell beschriebene Struktur einer konkreten Datenbank, hier die Hof Hasetal Datenbank. Ein Datenbankschema ist also kein Datenmodell.", "",
  "Erst das konzeptionelle Schema klären, dann die Tabellen, zuletzt die Technik. Fehler im Konzept sind später am teuersten."],
 ["| Level | Question | Data model (means of description) | Database schema (result for the farm) |", "|---|---|---|---|",
  "| **Conceptual** | What exists, how is it related? | ER model | ER schema: a field belongs to a farm, one crop per year |",
  "| **Logical** | What does it look like in tables? | relational model | schlag(schlag_id, betrieb_id, bezeichnung, flaeche_ha) |",
  "| **Physical** | How does the system store it? | storage structures | flaeche_ha NUMERIC(8,2), index on (schlag_id, datum) |", "",
  "**Data model** = means of description (e.g. ER model, relational model, document model). **Database schema** = the structure of a concrete database described with a data model, here the Hof Hasetal database. A database schema is therefore not a data model.", "",
  "Clarify the conceptual schema first, then the tables, the technology last. Errors in the concept are the most expensive later."],
 ('Vom Sachverhalt zum Modell: drei Ebenen', 'From the situation to the model: three levels'))


# Textkorrekturen je Vorlesung/Sprache (Zahlen an die ausgelieferten Daten angepasst, siehe daten/proben.csv, dgm10.tif)
TEXTFIX = {
 (4, 'de'): [
  ('**43 im Schlag**: 17 außerhalb', '**38 im Schlag**: 22 außerhalb'),
  ('Schlag 9: 6 Proben, Schlag 12: 1 Probe', 'Schlag 6: 6 Proben, Schlag 9: 1 Probe'),
  ('43 Proben liegen in Schlägen, 17 dazwischen', '38 Proben liegen in Schlägen, 22 dazwischen'),
  ('Schlag 9 hat sechs Proben, Schlag 12 nur eine', 'Schlag 6 hat sechs Proben, Schlag 9 nur eine'),
  ('# 43 17', '# 38 22'),
  ('(seed 7)', '(seed 42)'),
  ('| 1 | 2 |\n| 2 | 5 |\n| 9 | 6 |\n| 12 | 1 |\n| alle 12 zusammen | 43 |', '| 1 | 3 |\n| 2 | 2 |\n| 6 | 6 |\n| 9 | 1 |\n| alle 12 zusammen | 38 |'),
  ('Verteilung der 43 Proben auf die Schläge 1 bis 12 (Schlag 12 hat nur eine)', 'Verteilung der 38 Proben auf die Schläge 1 bis 12 (Schlag 9 hat nur eine)'),
  ('(Seed 7)', '(Seed 42)'),
  ('| 1 | 53,8 | 52,1 | 55,5 |\n| 4 | 61,1 | 59,3 | 63,0 |\n| 7 | 65,8 | 60,3 | 71,5 |\n| 8 | 67,1 | 63,4 | 71,6 |\n| 12 | 68,0 | 66,2 | 71,1 |',
   '| 1 | 58,1 | 56,4 | 59,8 |\n| 4 | 63,5 | 61,9 | 65,3 |\n| 7 | 61,5 | 59,5 | 64,0 |\n| 8 | 62,8 | 61,7 | 64,2 |\n| 9 | 54,2 | 52,7 | 55,7 |'),
  ('**Schlag 1**: niedrigster Schlag, Mittel 53,8 m', '**Schlag 9**: niedrigster Schlag, Mittel 54,2 m'),
  ('**Schlag 12**: höchster Schlag, Mittel 68,0 m', '**Schlag 4**: höchster Schlag, Mittel 63,5 m'),
  ('Die Kuppe liegt im Nordosten, dort ist die Höhe am größten. Die Schläge 7, 8, 11 und 12 liegen an der Kuppe, Schlag 1 am niedrigsten Punkt.', 'Das Gelände steigt sanft an und hat einen flachen Hügel. Schlag 9 liegt am niedrigsten, Schlag 4 am höchsten.'),
  ('(Ebene mit einer Kuppe)', '(sanftes Gefälle mit einem flachen Hügel)'),
  ('maximal 2,8 %', 'maximal 6,2 %'),
  ('Die Schläge 7 (2,8 %) und 11 (2,5 %) sind am steilsten.', 'Die Schläge 3 (6,2 %) und 4 (6,1 %) sind am steilsten.'),
 ],
 (4, 'en'): [
  ('**43 inside a field**: 17 outside', '**38 inside a field**: 22 outside'),
  ('Field 9: 6 samples, field 12: 1 sample', 'Field 6: 6 samples, field 9: 1 sample'),
  ('43 samples lie in fields, 17 in between', '38 samples lie in fields, 22 in between'),
  ('field 9 has six samples, field 12 only one', 'field 6 has six samples, field 9 only one'),
  ('# 43 17', '# 38 22'),
  ('(seed 7)', '(seed 42)'),
  ('| 1 | 2 |\n| 2 | 5 |\n| 9 | 6 |\n| 12 | 1 |\n| all 12 together | 43 |', '| 1 | 3 |\n| 2 | 2 |\n| 6 | 6 |\n| 9 | 1 |\n| all 12 together | 38 |'),
  ('Distribution of the 43 samples over fields 1 to 12 (field 12 has only one)', 'Distribution of the 38 samples over fields 1 to 12 (field 9 has only one)'),
  ('| 1 | 53,8 | 52,1 | 55,5 |\n| 4 | 61,1 | 59,3 | 63,0 |\n| 7 | 65,8 | 60,3 | 71,5 |\n| 8 | 67,1 | 63,4 | 71,6 |\n| 12 | 68,0 | 66,2 | 71,1 |',
   '| 1 | 58.1 | 56.4 | 59.8 |\n| 4 | 63.5 | 61.9 | 65.3 |\n| 7 | 61.5 | 59.5 | 64.0 |\n| 8 | 62.8 | 61.7 | 64.2 |\n| 9 | 54.2 | 52.7 | 55.7 |'),
  ('**Field 1**: lowest field, mean 53.8 m', '**Field 9**: lowest field, mean 54.2 m'),
  ('**Field 12**: highest field, mean 68.0 m', '**Field 4**: highest field, mean 63.5 m'),
  ('(maximum 2.8 %)', '(maximum 6.2 %)'),
  ('Fields 7 (2.8 %) and 11 (2.5 %) are steepest.', 'Fields 3 (6.2 %) and 4 (6.1 %) are steepest.'),
 ],
}
