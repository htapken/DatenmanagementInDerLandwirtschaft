"""Zusaetzliche Beispiel- und Abbildungsfolien. Jeder Eintrag: (vl, 'Titelanfang der Folie, nach der eingefuegt wird', example?, {'de': (Titel, [Markdown]), 'en': (...)})"""
def img(n, alt): return lambda l: f'![]( ../../assets/figs/{n}-{l}.svg){{fig-alt="{alt}"}}'.replace('( ', '(')
def I(n, alt_de, alt_en):
    return {'de': f'![](../../assets/figs/{n}-de.svg){{fig-alt="{alt_de}"}}', 'en': f'![](../../assets/figs/{n}-en.svg){{fig-alt="{alt_en}"}}'}
X = []
def add(vl, after, ex, de, en): X.append((vl, after, ex, {'de': de, 'en': en}))

# ---- VL1
a = I('kreislauf', 'Kreislauf Messen, Entscheiden, Ausführen, Dokumentieren', 'Cycle measure, decide, execute, document')
add(1, 'Digital Farming ist', True,
    ('Beispiel: Düngung als Datenkreislauf', [a['de'], 'Messen: Bodenprobe und NDVI. Entscheiden: 120 kg N/ha. Ausführen: Düngerstreuer. Dokumentieren: Schlagkartei (444 kg KAS je ha).']),
    ('Example: fertilising as a data cycle', [a['en'], 'Measure: soil sample and NDVI. Decide: 120 kg N/ha. Execute: fertiliser spreader. Document: field register (444 kg CAN per ha).']))
add(1, 'Der Datenlebenszyklus', True,
    ('Beispiel: Lebenszyklus eines Düngedatums', ['| Stufe | Was passiert mit dem Düngedatum von Schlag 3? |', '|---|---|', '| 1 Erfassen | Der Streuer misst 120,4 kg N/ha je Position |', '| 2 Übertragen | Protokoll per USB-Stick oder Cloud |', '| 3 Speichern | Datei `protokoll_schlag3.csv`, Schlagkartei in der Datenbank |', '| 4 Bereinigen | Plausibilitätsprüfung der 1.129 Protokollpunkte |', '| 5 Integrieren | Zuordnung zu Schlag 3 über Schlag-ID und Koordinatensystem |', '| 6 Analysieren | Mittelwert, Abweichung vom Soll von 120 kg N/ha |', '| 7 Nutzen | Düngenachweis, Planung der nächsten Gabe |', '| 8 Archivieren | Aufbewahrungsfristen beachten, danach löschen |']),
    ('Example: life cycle of a fertilisation record', ['| Stage | What happens to the fertilisation record of field 3? |', '|---|---|', '| 1 Capture | The spreader measures 120.4 kg N/ha per position |', '| 2 Transfer | Log via USB stick or cloud |', '| 3 Store | File `protokoll_schlag3.csv`, field register in the database |', '| 4 Clean | Plausibility check of the 1,129 log points |', '| 5 Integrate | Assignment to field 3 via field ID and coordinate system |', '| 6 Analyse | Mean, deviation from the target of 120 kg N/ha |', '| 7 Use | Fertilisation evidence, planning of the next application |', '| 8 Archive | Observe retention periods, then delete |']))
# ---- VL2 (Modellierung)
_q = lambda de: ('SELECT s.bezeichnung, k.name AS kultur, s.flaeche_ha,\n       SUM(m.menge_kg_ha * b.n_gehalt_prozent / 100) AS n_kg_ha,\n       SUM(m.menge_kg_ha * b.n_gehalt_prozent / 100)\n         * s.flaeche_ha AS n_gesamt_kg\nFROM schlag s\nJOIN anbau a USING (schlag_id)\nJOIN kultur k USING (kultur_id)\nJOIN massnahme m USING (schlag_id)\nJOIN betriebsmittel b USING (mittel_id)\nWHERE s.schlag_id = 3 AND a.jahr = 2026\n  AND m.art = \'Düngung\'\nGROUP BY s.schlag_id, s.bezeichnung, k.name, s.flaeche_ha;')
add(2, 'Vom ER-Modell zur Tabelle', True,
    ('Beispiel: Eine Frage über fünf Tabellen', ['Frage: Wie viel Stickstoff hat Schlag 3 im Jahr 2026 insgesamt erhalten?', '```sql\n' + _q(1) + '\n```', '| bezeichnung | kultur | flaeche_ha | n_kg_ha | n_gesamt_kg |\n|---|---|---|---|---|\n| Schlag 3 | Silomais | 13,5 | 119,88 | 1.618,38 |', '444 kg KAS 27 mit 27 % Stickstoff ergeben 119,88 kg N/ha, auf 13,5 ha sind das 1.618,38 kg N.']),
    ('Example: one question across five tables', ['Question: how much nitrogen did field 3 receive in total in 2026?', '```sql\n' + _q(1) + '\n```', '| bezeichnung | kultur | flaeche_ha | n_kg_ha | n_gesamt_kg |\n|---|---|---|---|---|\n| Schlag 3 | Silage maize | 13.5 | 119.88 | 1,618.38 |', '444 kg CAN 27 with 27 % nitrogen give 119.88 kg N/ha, on 13.5 ha that is 1,618.38 kg N.']))
# ---- VL3
a = I('hofkarte', 'Karte des Hof Hasetal mit zwölf Schlägen und Bach', 'Map of Hof Hasetal with twelve fields and stream')
add(3, 'Der Hof Hasetal im Raum', True,
    ('Beispiel: Der Hof in ETRS89 / UTM 32N', [a['de'], 'EPSG:25832: Rechtswert etwa 435.000 m, Hochwert etwa 5.794.000 m. Zwölf Schläge à 13,5 ha, der Bach quert die Schläge 1, 2, 7 und 8.']),
    ('Example: the farm in ETRS89 / UTM 32N', [a['en'], 'EPSG:25832: easting about 435,000 m, northing about 5,794,000 m. Twelve fields of 13.5 ha, the stream crosses fields 1, 2, 7 and 8.']))
add(3, 'Fläche von Schlag 1 in', True,
    ('Beispiel: 2 m Versatz der Schlaggrenze', ['Annahme: Schlag 1 ist quadratisch (13,5 ha, Seitenlänge etwa 367 m).', '| Fall | Seitenlänge | Fläche |\n|---|---|---|\n| Grenze korrekt | 367,4 m | 13,50 ha |\n| Grenze 2 m nach innen versetzt | 363,4 m | 13,21 ha |\n| Unterschied | | 0,29 ha (−2,2 %) |', 'Ein kleiner Lagefehler verändert die Fläche, auf der Förderung, Düngebedarf und Ertrag je Hektar berechnet werden.']),
    ('Example: 2 m offset of the field boundary', ['Assumption: field 1 is square (13.5 ha, side length about 367 m).', '| Case | Side length | Area |\n|---|---|---|\n| Boundary correct | 367.4 m | 13.50 ha |\n| Boundary shifted 2 m inwards | 363.4 m | 13.21 ha |\n| Difference | | 0.29 ha (−2.2 %) |', 'A small positional error changes the area on which subsidies, fertiliser demand and yield per hectare are calculated.']))
# ---- VL4
add(4, 'Abstand zum Bach je Schlag', True,
    ('Beispiel: Randstreifen-Prüfung am Bach', ['Annahme für das Beispiel: Prüfung bei weniger als 20 m Abstand zum Bach.', '| Schlag | Kultur | Abstand zum Bach | Prüfung nötig |\n|---|---|---|---|\n| 1, 2, 7, 8 | Weizen, Rüben, Mais, Grünland | 0 m (Bach quert) | ja |\n| 6 | Zuckerrüben | 12,6 m | ja |\n| 3 | Silomais | 136,8 m | nein |\n| 5 | Winterweizen | 153,3 m | nein |\n| 4, 9–12 | verschiedene | 273 bis 687 m | nein |', '**5 von 12 Schlägen** (67,5 ha) sind betroffen. Die Antwort liefert eine Abstandsabfrage, kein Augenmaß.']),
    ('Example: buffer-strip check at the stream', ['Assumption for the example: check required below 20 m distance to the stream.', '| Field | Crop | Distance to stream | Check needed |\n|---|---|---|---|\n| 1, 2, 7, 8 | wheat, beet, maize, grassland | 0 m (stream crosses) | yes |\n| 6 | Sugar beet | 12.6 m | yes |\n| 3 | Silage maize | 136.8 m | no |\n| 5 | Winter wheat | 153.3 m | no |\n| 4, 9–12 | various | 273 to 687 m | no |', '**5 of 12 fields** (67.5 ha) are affected. A distance query gives the answer, not a visual guess.']))
# ---- VL5
a = I('gnss', 'Spuren mit und ohne Positionsfehler', 'Passes with and without position error')
add(5, 'Beispiel: Überlappung durch Positionsfehler', True,
    ('Beispiel: 2 m Fehler, 24 m Arbeitsbreite', [a['de'], '2 m von 24 m sind **8,3 %**: Auf der Überlappung wird doppelt gedüngt, in der Lücke gar nicht.']),
    ('Example: 2 m error, 24 m working width', [a['en'], '2 m of 24 m is **8.3 %**: the overlap is fertilised twice, the gap not at all.']))
# ---- VL6
a = I('mqtt', 'Weg einer Messung vom Sensor zum Dashboard', 'Path of a measurement from sensor to dashboard')
add(6, 'IoT-Architektur für einen', True,
    ('Beispiel: Weg einer Bodenfeuchte-Messung', [a['de'], '```json\n{"ts": "2026-05-12T08:00:00Z", "wert": 27.4, "einheit": "Vol-%"}\n```']),
    ('Example: path of a soil moisture value', [a['en'], '```json\n{"ts": "2026-05-12T08:00:00Z", "value": 27.4, "unit": "vol-%"}\n```']))
# ---- VL7
a = I('wetter', 'Niederschlag und Temperatursumme April bis Juli', 'Rainfall and growing degree days April to July')
add(7, 'Temperatursumme: Rechenregel', True,
    ('Beispiel: Wetter April bis Juli 2026', [a['de'], '122 Tage: **212,9 mm** Niederschlag und **1.813 °C·d** Temperatursumme (Tagesmittel aus Tmax und Tmin, Basis 0 °C).']),
    ('Example: weather April to July 2026', [a['en'], '122 days: **212.9 mm** rainfall and **1,813 °C·d** growing degree days (daily mean of Tmax and Tmin, base 0 °C).']))
# ---- VL8
a = I('baender', 'Rotband, Nahinfrarotband und NDVI der Szene vom 12. April', 'Red band, near-infrared band and NDVI of the 12 April scene')
add(8, 'NDVI: Rechenbeispiel', True,
    ('Beispiel: Aus zwei Bändern ein Index', [a['de'], 'Die helle Fläche links oben ist eine Wolke. Ohne Wolkenmaske würde sie den Schlagmittelwert verfälschen.']),
    ('Example: two bands make one index', [a['en'], 'The bright area at the top left is a cloud. Without a cloud mask it would distort the field mean.']))
# ---- VL9
a = I('rasterstufen', 'Dasselbe Feld in drei Auflösungen', 'The same field at three resolutions')
add(9, 'Pixelzahl eines 13,5-ha', True,
    ('Beispiel: Dieselbe Fläche in drei Auflösungen', [a['de'], '13,5 ha = 135.000 m²: bei 10 m **1.350 Pixel**, bei 3 m **15.000 Pixel**, bei 0,1 m **13,5 Millionen Pixel**. Mehr Auflösung bedeutet mehr Detail, aber auch mehr Speicher und Rechenzeit.']),
    ('Example: the same area at three resolutions', [a['en'], '13.5 ha = 135,000 m²: at 10 m **1,350 pixels**, at 3 m **15,000 pixels**, at 0.1 m **13.5 million pixels**. More resolution means more detail, but also more storage and computing time.']))
# ---- VL10
add(10, 'Wie viele Punkte entfernt', True,
    ('Beispiel: Drei Punkte, drei Entscheidungen', ['Ertragsdatei Schlag 1 (3.748 Punkte, Mittel 85,0 dt/ha, Median 87,3 dt/ha):', '| Punkt | Wert | Befund | Entscheidung |\n|---|---|---|---|\n| A | 296,1 dt/ha | physikalisch unmöglich | entfernen |\n| B | 0,0 dt/ha bei 6 km/h | Messung ohne Erntegut | entfernen, Regel dokumentieren |\n| C | Feuchte 17,9 % | hoch, aber plausibel | behalten, markieren |', 'Der Mittelwert wird durch A und B nach unten bzw. oben verzogen, der Median kaum.']),
    ('Example: three points, three decisions', ['Yield file field 1 (3,748 points, mean 85.0 dt/ha, median 87.3 dt/ha):', '| Point | Value | Finding | Decision |\n|---|---|---|---|\n| A | 296.1 dt/ha | physically impossible | remove |\n| B | 0.0 dt/ha at 6 km/h | measurement without crop | remove, document the rule |\n| C | moisture 17.9 % | high, but plausible | keep, flag |', 'A and B pull the mean, the median hardly moves.']))
# ---- VL11
a = I('fair', 'Die vier FAIR-Prinzipien', 'The four FAIR principles')
add(11, 'FAIR-Prinzipien', False,
    ('FAIR auf einen Blick', [a['de']]), ('FAIR at a glance', [a['en']]))
a = I('api', 'Anfrage und Antwort einer REST-Schnittstelle', 'Request and response of a REST interface')
add(11, 'Schnittstelle mit FastAPI', True,
    ('Beispiel: Schlag über die Schnittstelle', [a['de'], '```json\n{"schlag_id": 3, "bezeichnung": "Schlag 3", "kultur": "Silomais", "flaeche_ha": 13.5}\n```']),
    ('Example: a field via the interface', [a['en'], '```json\n{"schlag_id": 3, "bezeichnung": "Schlag 3", "kultur": "Silage maize", "flaeche_ha": 13.5}\n```']))
# ---- VL12
add(12, 'Kennzahlen: RMSE', True,
    ('Beispiel: Basismodelle als Maßstab', ['Ertragshistorie des Hofs (12 Schläge × 10 Jahre, synthetisch):', '| Basismodell | RMSE |\n|---|---|\n| Immer der Gesamtmittelwert | 8,2 dt/ha |\n| Mittelwert je Schlag | 4,5 dt/ha |', 'Ein Modell mit RMSE 4,0 dt/ha ist nur wenig besser als der Schlagmittelwert. Erst der Vergleich zeigt den Wert.']),
    ('Example: baseline models as yardstick', ['Yield history of the farm (12 fields × 10 years, synthetic):', '| Baseline model | RMSE |\n|---|---|\n| Always the overall mean | 8.2 dt/ha |\n| Mean per field | 4.5 dt/ha |', 'A model with RMSE 4.0 dt/ha is only slightly better than the field mean. Only the comparison shows the value.']))
# ---- VL13
a = I('pipeline', 'Medaillon-Muster Bronze, Silber, Gold', 'Medallion pattern bronze, silver, gold')
add(13, 'Mehrstufige Datenhaltung', True,
    ('Beispiel: Protokoll in drei Stufen', [a['de'], '**Bronze**: 1.129 Zeilen unverändert · **Silber**: geprüft und georeferenziert · **Gold**: Ø 120,4 kg N/ha je Schlag.']),
    ('Example: a log in three stages', [a['en'], '**Bronze**: 1,129 rows unchanged · **Silver**: checked and georeferenced · **Gold**: mean 120.4 kg N/ha per field.']))
a = I('zwilling', 'Regelkreis eines Schlag-Zwillings', 'Control loop of a field twin')
add(13, 'Ablauf eines Zwillings', True,
    ('Beispiel: Bodenwasser-Zwilling für Schlag 3', [a['de'], 'Wetter und Sensor füttern das Eimermodell. Der Abgleich mit der Messung hält den Zwilling nahe an der Wirklichkeit.']),
    ('Example: soil water twin for field 3', [a['en'], 'Weather and sensor feed the bucket model. Calibration against the measurement keeps the twin close to reality.']))
# ---- VL14
a = I('akteure', 'Betrieb und vier Datenpartner', 'Farm and four data partners')
add(14, 'Fall: Lohnunternehmer', True,
    ('Beispiel: Wer sieht welche Daten?', [a['de'], '| Partner | Zweck | Grundlage |\n|---|---|---|\n| Lohnunternehmer | Auftrag ausführen | Auftragsvertrag |\n| Hersteller, Cloud | Wartung, Auswertung | Vertrag, Data Act |\n| Berater | Düngeplanung | Vereinbarung |\n| Behörde | Antrag, Kontrolle | Fachrecht |']),
    ('Example: who sees which data?', [a['en'], '| Partner | Purpose | Basis |\n|---|---|---|\n| Contractor | carry out the job | service contract |\n| Maker, cloud | maintenance, analysis | contract, Data Act |\n| Advisor | fertiliser planning | agreement |\n| Authority | application, inspection | specialist law |']))

a = I('schema', 'Relationales Schema mit Primär- und Fremdschlüsseln', 'Relational schema with primary and foreign keys')
add(2, 'ER-Diagramm des Hof', False,
    ('Vom ER-Diagramm zu Tabellen: Schlüssel', [a['de']]),
    ('From ER diagram to tables: keys', [a['en']]))
