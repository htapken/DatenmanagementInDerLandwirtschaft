import os, re, sys, shutil, json
from common import *
ROOT = os.path.join(HERE, '..')
TR = load_tr()
L = {
 'de': dict(vl='Vorlesung', skript='Skript', folien='Folien', hint='Sprechernotiz', lang='de', prefix='VL'),
 'en': dict(vl='Lecture', skript='Lecture notes', folien='Slides', hint='Speaker notes', lang='en', prefix='L'),
}
MON = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
MON_DE = {'Jan':'Jan','Feb':'Feb','Mär':'Mar','Apr':'Apr','Mai':'May','Jun':'Jun','Jul':'Jul','Aug':'Aug','Sep':'Sep','Okt':'Oct','Nov':'Nov','Dez':'Dec'}
def auto(s):
    m = re.fullmatch(r'(\d+)\.(\d+)\. (\d\d) Uhr', s)
    if m: return f'{MON[int(m.group(2))-1]} {int(m.group(1))}, {m.group(3)}:00'
    m = re.fullmatch(r'Schlag (\d+)', s)
    if m: return f'Field {m.group(1)}'
    m = re.fullmatch(r'Woche (\d+)', s)
    if m: return f'Week {m.group(1)}'
    if s in MON_DE: return MON_DE[s]
    m = re.fullmatch(r'(\d+) Schläge?', s)
    if m: return f'{m.group(1)} fields'
    return None
def t(s, lang):
    if lang == 'de' or not translatable(s): return s
    return TR.get(s) or auto(s) or s
def tl(s, lang):  # multi-line text, translate part by part
    return '\n'.join(t(x, lang) for x in s.split('\n'))
def guess_lang(code):
    c = '\n'.join(code)
    if re.search(r'\b(SELECT|CREATE TABLE|INSERT INTO|FROM|WHERE)\b', c) and not re.search(r'\bimport\b|def ', c): return 'sql'
    if re.search(r'^\s*<\?xml|<[A-Z]+ ', c): return 'xml'
    if re.search(r'\bimport\b|\bdef\b|print\(|=\s*pd\.|gpd\.', c): return 'python'
    if re.search(r'^\s*[\{\[]', c): return 'json'
    if re.search(r'^\$|docker|pip |curl', c): return 'bash'
    return 'text'
def esc(s): return s.replace('|', '\\|')
def table_md(rows, lang):
    out = []
    w = max(len(r) for r in rows)
    r0 = [esc(t(c, lang)).replace('\n', ' ') for c in rows[0]] + [''] * (w - len(rows[0]))
    out.append('| ' + ' | '.join(r0) + ' |'); out.append('|' + '---|' * w)
    for r in rows[1:]:
        r = [esc(t(c, lang)).replace('\n', ' ') for c in r] + [''] * (w - len(r))
        out.append('| ' + ' | '.join(r) + ' |')
    return '\n'.join(out)

import hashlib
def chart_md(it, lang):
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    cats = [str(t(str(c), lang)) for c in it['cats']]; ser = {t(k, lang): v for k, v in it['ser'].items()}
    h = hashlib.md5((lang + repr(cats) + repr(ser)).encode()).hexdigest()[:10]
    fn = f'chart-{lang}-{h}.svg'; path = os.path.join(ROOT, 'assets', 'charts', fn)
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11})
        fig, ax = plt.subplots(figsize=(11.5, 4.6)); n = len(cats); x = range(n)
        cols = ['#1F3864', '#00B0F0', '#C0504D', '#9BBB59', '#8064A2']
        if n > 14 or len(ser) > 1 and n > 8:
            for j, (k, v) in enumerate(ser.items()): ax.plot(x, [float('nan') if y is None else y for y in v], label=k, color=cols[j % 5], lw=1.8)
            step = max(1, n // 10); ax.set_xticks(list(x)[::step]); ax.set_xticklabels(cats[::step], rotation=0)
        else:
            w = 0.8 / len(ser)
            for j, (k, v) in enumerate(ser.items()): ax.bar([i + j * w - 0.4 + w / 2 for i in x], [0 if y is None else y for y in v], w, label=k, color=cols[j % 5])
            ax.set_xticks(list(x)); ax.set_xticklabels(cats, rotation=0 if n < 8 else 30, ha='center' if n < 8 else 'right')
        ax.spines[['top', 'right']].set_visible(False); ax.grid(axis='y', alpha=.3)
        if len(ser) > 1: ax.legend(frameon=False, ncol=min(len(ser), 4))
        fig.tight_layout(); fig.savefig(path, format='svg'); plt.close(fig)
    alt = ', '.join(ser.keys())
    return f'![](../../assets/charts/{fn}){{fig-alt="{alt}"}}'
def _interleave(items):
    # Kurze Bezeichner direkt vor gleich vielen Tabellen: jeder Bezeichner wird zur Ueberschrift seiner Tabelle
    res = []; i = 0
    def short(it): return it['t'] == 'text' and len(it['v']) == 1 and len(it['v'][0]) <= 40 and '\n' not in it['v'][0] and not re.fullmatch(r'[\d\s.]*', it['v'][0])
    while i < len(items):
        j = i
        while j < len(items) and short(items[j]): j += 1
        k = j
        while k < len(items) and items[k]['t'] == 'table': k += 1
        if j > i and (j - i) >= 2 and (k - j) == (j - i):
            for a in range(j - i): res.append({'t': 'caption', 'v': items[i + a]['v'][0]}); res.append(items[j + a])
            i = k
        else:
            res.append(items[i]); i += 1
    return res
def items_md(sl, lang, slides):
    out = []; run = []
    sl = dict(sl); sl['items'] = _interleave(sl['items'])
    def flush():
        if run: out.append('\n'.join('- ' + x for x in run)); run.clear()
    for it in sl['items']:
        if it['t'] != 'text': flush()
        if it['t'] == 'caption': out.append('**' + t(it['v'], lang) + '**'); continue
        if it['t'] == 'text':
            ps = it['v']
            if len(ps) == 1 and re.fullmatch(r'[\d\s.]*', ps[0]): continue
            if len(ps) == 1 and len(ps[0]) <= 70 and '\n' not in ps[0]:
                run.append(tl(ps[0], lang)); continue
            if len(ps) == 1: flush(); out.append(tl(ps[0], lang))
            else:
                head = t(ps[0], lang); rest = [tl(p, lang) for p in ps[1:]]
                if len(rest) == 1 and '\n' not in rest[0] and len(rest[0]) <= 110:
                    run.append(f'**{head}**: {rest[0]}')
                elif len(rest) > 1: flush(); out.append(f'**{head}**\n\n' + '\n'.join('- ' + r.replace('\n', ' ') for r in rest))
                else: flush(); out.append(f'**{head}**\n\n' + rest[0])
        elif it['t'] == 'code':
            ls = [l for p in it['v'] for l in p.split('\n')]
            out.append('```' + guess_lang(ls) + '\n' + '\n'.join(ls) + '\n```')
        elif it['t'] == 'table': out.append(table_md(it['v'], lang))
        elif it['t'] == 'chart':
            out.append(chart_md(it, lang))
    flush()
    return out
def vl_meta(i, lang):
    k = KEYS[i]; sl = SL[k]
    title = t(sl[0]['title'], lang).split('\n')[-1]
    title = re.sub(r'^(VL|L)\s*\d+:\s*', '', title)
    return k, sl, title
def slug(i): return f'vl{i+1:02d}'
TERMS = [
 ('Datenmodell in PostgreSQL und SQL-Abfragen', 'Datenbankschema in PostgreSQL und SQL-Abfragen'), ('Datenmodell in PostgreSQL umsetzen', 'Datenbankschema in PostgreSQL umsetzen'),
 ('Datenmodell in PostgreSQL.', 'Datenbankschema in PostgreSQL.'), ('Datenmodell, PostgreSQL, SQL', 'Datenbankschema, PostgreSQL, SQL'),
 ('Datenmodell für Betrieb, Schlag, Maßnahme entwerfen und SQL schreiben', 'ER-Modell für Betrieb, Schlag, Maßnahme entwerfen, Datenbankschema ableiten und SQL schreiben'),
 ('Das Schema in SQL (Auszug)', 'Das Datenbankschema in SQL (Auszug)'), ('Vom Sachverhalt zum Schema', 'Vom Sachverhalt zum Datenbankschema'),
 ('in ein Schema überführen', 'in ein Datenbankschema überführen'), ('direkt im Schema', 'direkt im Datenbankschema'), ('das vollständige Schema', 'das vollständige Datenbankschema'),
 ('Setzen Sie das Modell als SQL-Schema um', 'Setzen Sie das ER-Modell als Datenbankschema in SQL um'), ('SQL-Schema, Ladeskript', 'Datenbankschema (SQL), Ladeskript'),
 ('Data model in PostgreSQL and SQL queries', 'Database schema in PostgreSQL and SQL queries'), ('implement the data model in PostgreSQL', 'implement the database schema in PostgreSQL'),
 ('data model in PostgreSQL.', 'database schema in PostgreSQL.'), ('Data model, PostgreSQL, SQL', 'Database schema, PostgreSQL, SQL'),
 ('Design a data model for farm, field, action and write SQL', 'Design an ER model for farm, field, action, derive the database schema and write SQL'),
 ('The schema in SQL (excerpt)', 'The database schema in SQL (excerpt)'), ('From the situation to the schema', 'From the situation to the database schema'),
 ('into a schema', 'into a database schema'), ('directly in the schema', 'directly in the database schema'), ('full schema additionally', 'full database schema additionally'),
 ('checked by the schema', 'checked by the database schema'), ('Implement the model as an SQL schema', 'Implement the ER model as a database schema in SQL'), ('SQL schema, loading script', 'database schema (SQL), loading script'),
 ('Prüfung durch das Schema', 'Prüfung durch das Datenbankschema'), ('Schema für Messwerte', 'Datenbankschema für Messwerte'), ('Geometrie im Schema', 'Geometrie im Datenbankschema'), ('SRID im Schema', 'SRID im Datenbankschema'), ('gehören ins Schema', 'gehören ins Datenbankschema'), ('Empfänger, Schema,', 'Empfänger, Datenbankschema,'), ('alle Daten in ein Schema', 'alle Daten in ein Datenbankschema'), ('Schema for measured values', 'Database schema for measured values'), ('Geometry in the schema', 'Geometry in the database schema'), ('SRID in the schema', 'SRID in the database schema'), ('belong in the schema', 'belong in the database schema'), ('Receiver, schema,', 'Receiver, database schema,'), ('receiver, schema,', 'receiver, database schema,'), ('all data in one schema', 'all data in one database schema'), ('Design a farm data model, implement it in PostgreSQL', 'Design an ER model of the farm, derive the database schema, implement it in PostgreSQL'),
]

def write(path, s):
    s = s.replace('**Date**\n\nPosition and orientation of the ellipsoid', '**Datum** (geodetic datum)\n\nPosition and orientation of the ellipsoid')
    for a_, b_ in TERMS: s = s.replace(a_, b_)
    if '/vl02.qmd' in path: s = s.replace('n:m', 'N:M').replace('1:n', '1:N').replace('n:1', 'N:1').replace('N:M-Beziehung', 'N:M-Beziehung')
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, 'w').write(s)

OVR = {
 'Roter Faden': {
  'de': ["| Schritt | Vorlesung | Leitfrage |", "|---|---|---|"] + [f"| **{a}** | {b} | {c} |" for a,b,c in [("Modellieren","VL 2","Wie strukturiere ich Daten?"),("Verorten","VL 3–4","Wo ist es, in welchem Bezugssystem?"),("Erfassen","VL 5–9","Woher kommen die Daten?"),("Prüfen","VL 10","Kann ich den Daten trauen?"),("Verbinden","VL 11","Wie passen die Daten zusammen?"),("Auswerten","VL 12","Was folgt daraus, wie sicher?"),("Betreiben","VL 13","Läuft das dauerhaft?"),("Verantworten","VL 14","Wer darf was, mit welchen Folgen?")]] + ["", "Heute (VL 1): Überblick über Quellen, Lebenszyklus und Akteure."],
  'en': ["| Step | Lecture | Key question |", "|---|---|---|"] + [f"| **{a}** | {b} | {c} |" for a,b,c in [("Model","L 2","How do I structure data?"),("Locate","L 3–4","Where is it, in which reference system?"),("Capture","L 5–9","Where does the data come from?"),("Check","L 10","Can I trust the data?"),("Connect","L 11","How do the data fit together?"),("Analyse","L 12","What follows, how certain?"),("Operate","L 13","Does it run permanently?"),("Take responsibility","L 14","Who may do what, with what consequences?")]] + ["", "Today (L 1): overview of sources, life cycle and actors."]},
 'Beispiel Winterweizen': {
  'de': ["| Quelle | Takt | Beispiele im Jahresverlauf (Okt–Aug) |", "|---|---|---|", "| **Wetter** | stündlich bis täglich | laufend |", "| **Satellit (Sentinel-2)** | etwa alle 5 Tage | Wolken verursachen Lücken |", "| **Bodensensoren** | Minutentakt | laufend |", "| **Maschinen** | pro Arbeitsgang | Aussaat, Düngung (2×), PSM, Ernte |", "| **Betrieb und Behörde** | einzelne Ereignisse | Planung, Antrag, Dokumentation |", "", "Schlag 1 (Winterweizen): fünf Quellen, fünf Takte, fünf Formate. PSM = Pflanzenschutzmaßnahme."],
  'en': ["| Source | Rhythm | Examples through the year (Oct–Aug) |", "|---|---|---|", "| **Weather** | hourly to daily | continuous |", "| **Satellite (Sentinel-2)** | about every 5 days | clouds cause gaps |", "| **Soil sensors** | every minute | continuous |", "| **Machines** | per operation | sowing, fertilising (2×), plant protection, harvest |", "| **Farm and authority** | single events | planning, application, documentation |", "", "Field 1 (winter wheat): five sources, five rhythms, five formats."]},
 'Datenqualität: sechs': {
  'de': ["| Dimension | Leitfrage | Beispiel |", "|---|---|---|"] + [f"| **{a}** | {b} | {c} |" for a,b,c in [("Vollständigkeit","Fehlen Werte oder Zeiträume?","Sensorausfall über das Wochenende"),("Genauigkeit","Stimmt der Wert mit der Wirklichkeit überein?","falsche Kalibrierung der Ertragsmessung"),("Konsistenz","Widersprechen sich Datensätze?","Fläche in Kartei und aus Geometrie weichen ab"),("Aktualität","Wie alt ist der Wert?","Bodenkarte aus den 1970er Jahren"),("Eindeutigkeit","Gibt es Dubletten?","Schlag in zwei Systemen mit verschiedenen IDs"),("Validität","Entspricht der Wert Format und Bereich?","Wassergehalt von 140 %")]],
  'en': ["| Dimension | Key question | Example |", "|---|---|---|"] + [f"| **{a}** | {b} | {c} |" for a,b,c in [("Completeness","Are values or periods missing?","sensor outage over the weekend"),("Accuracy","Does the value match reality?","wrong calibration of the yield monitor"),("Consistency","Do records contradict each other?","area in the register differs from the geometry"),("Timeliness","How old is the value?","soil map from the 1970s"),("Uniqueness","Are there duplicates?","field in two systems with different IDs"),("Validity","Does the value meet format and range?","water content of 140 %")]]},
 'Beispielbetrieb': {
  'de': ["| Kultur 2026 | Schläge | Fläche |", "|---|---|---|", "| Winterweizen | 1–3 | 40,5 ha |", "| Zuckerrüben | 4–6 | 40,5 ha |", "| Silomais | 7–9 | 40,5 ha |", "| Grünland | 10–12 | 40,5 ha |", "", "12 Schläge à 13,5 ha, zusammen 162 ha. Daten des Hofs: Geodaten und Boden (VL 3, 4), Maschinenprotokolle (VL 5), Bodensensoren (VL 6), Wetter und Satellit (VL 7–9), Ertragsdaten (VL 10)."],
  'en': ["| Crop 2026 | Fields | Area |", "|---|---|---|", "| Winter wheat | 1–3 | 40.5 ha |", "| Sugar beet | 4–6 | 40.5 ha |", "| Silage maize | 7–9 | 40.5 ha |", "| Grassland | 10–12 | 40.5 ha |", "", "12 fields of 13.5 ha, 162 ha in total. Farm data: geodata and soil (L 3, 4), machine logs (L 5), soil sensors (L 6), weather and satellite (L 7–9), yield data (L 10)."]},
}

OVR.update({
 'Organisation des Moduls': {
  'de': ["| Kennzahl | Wert |", "|---|---|", "| **Vorlesungen** | 14 à 90 Minuten |", "| **Übungstermine** | 14 à 90 Minuten |", "| **Übungsaufgaben** | 10, in Zweiergruppen |", "| **ECTS-Punkte** | 5 |", "| **Arbeitsaufwand** | 150 h pro Studierendem |", "", "| Arbeitsanteil | Stunden (geplant) |", "|---|---|", "| Vorlesungen (14 × 90 min) | 21 h |", "| Vor- und Nachbereitung | 21 h |", "| Übungen: 14 Übungstermine (21 h) und Bearbeitung in Zweiergruppen (39 h) | 60 h |", "| Prüfungsleistung und Vorbereitung | 48 h |"],
  'en': ["| Key figure | Value |", "|---|---|", "| **Lectures** | 14 of 90 minutes |", "| **Exercise sessions** | 14 of 90 minutes |", "| **Exercises** | 10, in groups of two |", "| **ECTS credits** | 5 |", "| **Workload** | 150 h per student |", "", "| Share of work | Hours (planned) |", "|---|---|", "| Lectures (14 × 90 min) | 21 h |", "| Preparation and follow-up | 21 h |", "| Exercises: 14 sessions (21 h) and work in groups of two (39 h) | 60 h |", "| Assessment and preparation | 48 h |"]},
 'Übungsbetrieb': {
  'de': ["| Phase | Zeitpunkt | Inhalt |", "|---|---|---|", "| **Ausgabe** | Woche x | Aufgabenblatt und Daten stehen bereit. Einstieg im Übungstermin. |", "| **Bearbeitung** | Zweiergruppen | Im Übungstermin und selbstständig, mit Betreuung. |", "| **Abgabe** | Woche x+1 | Ein Notebook je Gruppe, beide Namen und Beiträge. |", "| **Besprechung** | Übungstermin x+1 | Musterlösung, typische Fehler, offene Fragen. |", "", "| Regel | Festlegung |", "|---|---|", "| Übungstermin | wöchentlich 90 Minuten, getrennt von der Vorlesung (14 Termine) |", "| Gruppen | 2 Studierende, Bildung in Woche 1 |"],
  'en': ["| Phase | When | Content |", "|---|---|---|", "| **Release** | week x | Worksheet and data are available. Start in the exercise session. |", "| **Working** | groups of two | In the session and independently, with support. |", "| **Submission** | week x+1 | One notebook per group, both names and contributions. |", "| **Review** | session x+1 | Sample solution, typical errors, open questions. |", "", "| Rule | Setting |", "|---|---|", "| Exercise session | weekly 90 minutes, separate from the lecture (14 sessions) |", "| Groups | 2 students, formed in week 1 |"]},
 'Vom Betrieb zur Einzelpflanze': {
  'de': ["| Ebene | Typische Daten | Beispiel |", "|---|---|---|", "| **Betrieb** | Bilanzen, Jahreswerte | 1 Datensatz je Jahr |", "| **Schlag** | Schlagkartei, eine Kultur je Jahr | Hof Hasetal: 12 Schläge |", "| **Teilfläche** | Zonen, Applikationskarten, Raster | Sentinel-2: 100 Pixel je ha |", "| **Einzelpflanze, Einzeltier** | Kamera, Drohne, Sensorhalsband | Zentimeter bis Einzelobjekt |", "", "**Beispiel Satellit:** Ein Sentinel-2-Pixel (10 m × 10 m) deckt 100 m² ab, ein Hektar hat also 100 Pixel. Ein Schlag mit 13,5 ha besteht aus etwa 1.350 Pixeln je Spektralband.", "", "Folge: Je feiner die Auflösung, desto wichtiger werden Koordinatensystem, Positionsgenauigkeit und Qualitätsprüfung (VL 3, 5, 10)."],
  'en': ["| Level | Typical data | Example |", "|---|---|---|", "| **Farm** | balance sheets, annual values | 1 record per year |", "| **Field** | field register, one crop per year | Hof Hasetal: 12 fields |", "| **Sub-field** | zones, application maps, rasters | Sentinel-2: 100 pixels per ha |", "| **Single plant, single animal** | camera, drone, sensor collar | centimetres to single object |", "", "**Satellite example:** A Sentinel-2 pixel (10 m × 10 m) covers 100 m², so one hectare has 100 pixels. A 13.5 ha field consists of about 1,350 pixels per spectral band.", "", "Consequence: the finer the resolution, the more important coordinate system, positioning accuracy and quality checks become (L 3, 5, 10)."]},
 'Fallbeispiel Düngung': {
  'de': ["| Schritt | Format | Inhalt |", "|---|---|---|", "| **1 Auftrag** | ISO-XML | Soll: 120 kg N/ha auf Schlag 3 (Silomais) |", "| **2 Maschine** | Protokoll | 1.129 Punkte, 24 m Arbeitsbreite, im Mittel 10 km/h |", "| **3 Auswertung** | Python | Ø 120,4 kg N/ha, 14,3 % der Punkte weichen über 10 % vom Soll ab, gesamt etwa 1.625 kg N |", "| **4 Schlagkartei** | SQL | 444 kg KAS 27 je ha, das sind 119,88 kg N/ha |", "| **5 Nachweis** | Dokumentation | Düngung belegen, Abweichungen erklären |", "", "Frage: Soll, Ist und Kartei weichen leicht ab. Welcher Wert gilt für den Nachweis, und wer entscheidet das? Daten aus Übung 1 und Übung 4 (synthetisch)."],
  'en': ["| Step | Format | Content |", "|---|---|---|", "| **1 Order** | ISO-XML | Target: 120 kg N/ha on field 3 (silage maize) |", "| **2 Machine** | log | 1,129 points, 24 m working width, 10 km/h on average |", "| **3 Analysis** | Python | mean 120.4 kg N/ha, 14.3 % of points deviate more than 10 % from target, total about 1,625 kg N |", "| **4 Field register** | SQL | 444 kg CAN 27 per ha, i.e. 119.88 kg N/ha |", "| **5 Evidence** | documentation | prove fertilisation, explain deviations |", "", "Question: target, actual and register differ slightly. Which value counts as evidence, and who decides? Data from exercise 1 and exercise 4 (synthetic)."]},
})

OVR.update({
 'Digital Farming ist': {
  'de': ["| Schritt | Beispiele |", "|---|---|", "| **Messen** | Sensoren, Satelliten, Wetter, Bodenproben |", "| **Entscheiden** | Analyse, Modelle, Beratung |", "| **Ausführen** | Maschinen, Applikationskarten, Teilflächen-Steuerung |", "| **Dokumentieren** | Schlagkartei, Nachweise, Auswertung |", "", "Rückkopplung: Ergebnisse verbessern die nächste Messung.", "", "Jeder Schritt erzeugt Daten, die zum nächsten Schritt passen müssen. Der Wert entsteht erst, wenn die Daten zusammengeführt, geprüft und verwendet werden."],
  'en': ["| Step | Examples |", "|---|---|", "| **Measure** | sensors, satellites, weather, soil samples |", "| **Decide** | analysis, models, advice |", "| **Execute** | machines, application maps, site-specific control |", "| **Document** | field register, evidence, evaluation |", "", "Feedback: results improve the next measurement.", "", "Every step produces data that must fit the next step. Value only arises when the data are combined, checked and used."]},
})

_J = lambda a,b,c,d,e,f,h: ["::: {.columns}", "::: {.column width=\"30%\"}", f"**{a}**", "", "| schlag_id | bezeichnung |", "|---|---|", "| 1 | Schlag 1 |", "| 2 | Schlag 2 |", ":::", "::: {.column width=\"36%\"}", f"**{b}**", "", "| schlag_id | jahr | kultur_id |", "|---|---|---|", "| 1 | 2026 | 1 |", "| 2 | 2026 | 2 |", ":::", "::: {.column width=\"30%\"}", f"**{c}**", "", "| kultur_id | name |", "|---|---|", f"| 1 | {d} |", f"| 2 | {e} |", ":::", ":::", "", "```sql", "FROM schlag s", "JOIN anbau a USING (schlag_id)", "JOIN kultur k USING (kultur_id)", "```", "", f"**{f}**", "", "| bezeichnung | jahr | name |", "|---|---|---|", f"| Schlag 1 | 2026 | {d} |", f"| Schlag 2 | 2026 | {e} |", "", h]
OVR.update({'JOIN: Tabellen': {
 'de': _J('schlag','anbau','kultur','Winterweizen','Zuckerrüben','Ergebnis','Der JOIN folgt den Fremdschlüsseln: schlag_id verbindet schlag und anbau, kultur_id verbindet anbau und kultur.'),
 'en': [x.replace('bezeichnung','name').replace('| jahr |','| year |') for x in _J('schlag','anbau','kultur','Winter wheat','Sugar beet','Result','The JOIN follows the foreign keys: schlag_id connects schlag and anbau, kultur_id connects anbau and kultur.')]}})
import extras, overrides, dl_map

OVR.update({
 'ER-Modell: die Bausteine': {
  'de': ["| Baustein | Symbol (Elmasri/Navathe) | Beispiel Hof Hasetal |", "|---|---|---|", "| Entität | Rechteck (schwach: Doppelrechteck) | Schlag, Kultur, Maßnahme, Betriebsmittel |", "| Attribut | Oval, Schlüssel unterstrichen, Teilschlüssel gestrichelt | bezeichnung, flaeche_ha, datum, menge_kg_ha |", "| Beziehung | Raute (identifizierend: Doppelraute) | Betrieb besitzt Schlag |", "| Kardinalität | 1, N, M an der Verbindungslinie | 1:N (Betrieb–Schlag), N:M (Schlag–Kultur) |", "", "Faustregel: Entitäten sind die Substantive, Beziehungen die Verben im Gespräch mit dem Landwirt. Notation: Elmasri/Navathe, Grundlagen von Datenbanksystemen."],
  'en': ["| Building block | Symbol (Elmasri/Navathe) | Example Hof Hasetal |", "|---|---|---|", "| Entity | rectangle (weak: double rectangle) | field, crop, operation, input |", "| Attribute | oval, key underlined, partial key dashed | bezeichnung, flaeche_ha, datum, menge_kg_ha |", "| Relationship | diamond (identifying: double diamond) | farm owns field |", "| Cardinality | 1, N, M on the connecting line | 1:N (farm–field), N:M (field–crop) |", "", "Rule of thumb: entities are the nouns, relationships the verbs in the talk with the farmer. Notation: Elmasri/Navathe, Fundamentals of Database Systems."]},
 'Ergebnis der Normalisierung': {
  'de': ['![](../../assets/figs/normalisiert-de.svg){fig-alt="Drei normalisierte Tabellen mit Primär- und Fremdschlüsseln"}', 'Der N-Gehalt von KAS 27 steht jetzt einmal. Eine Änderung betrifft eine Zeile, alle Maßnahmen sehen sofort den neuen Wert.'],
  'en': ['![](../../assets/figs/normalisiert-en.svg){fig-alt="Three normalised tables with primary and foreign keys"}', 'The N content of CAN 27 now appears once. A change affects one row; all actions immediately see the new value.']},
 'ER-Diagramm des Hof': {
  'de': ["![](../../assets/figs/er-elmasri-de.svg){fig-alt=\"ER-Diagramm des Hof Hasetal in der Notation nach Elmasri und Navathe\"}"],
  'en': ["![](../../assets/figs/er-elmasri-en.svg){fig-alt=\"ER diagram of Hof Hasetal in Elmasri and Navathe notation\"}"]},
})
def build_vl(i, lang):
    sec_k = 0
    k, sl, title = vl_meta(i, lang); c = L[lang]
    sub = ''
    first = sl[0]
    texts = [x for it in first['items'] for x in (it['v'] if it['t'] == 'text' else [])]
    sub = ''
    num = i + 1
    # ---------- slides
    mod = 'Datenmanagement in der Landwirtschaft' if lang == 'de' else 'Data Management in Agriculture'
    sub = f'{c["vl"]} {num} · Modul {mod}' if lang == 'de' else f'{c["vl"]} {num} · Module {mod}'
    foot = ('Prof. Dr. Heiko Tapken · [📖 Lernskript](../skript/%s.html) · [Übersicht](../index.html) · [💾 SQL-Paket](../../downloads/dm-sql-paket.zip) · [Downloads](../downloads.html)' if lang == 'de' else 'Prof. Dr. Heiko Tapken · [📖 Lecture notes](../skript/%s.html) · [Overview](../index.html) · [💾 SQL package](../../downloads/dm-sql-paket.zip) · [Downloads](../downloads.html)') % slug(i)
    s = [f'---\ntitle: "{title.replace(chr(34), chr(39))}"\nsubtitle: "{sub}"\nauthor: "Prof. Dr. Heiko Tapken · Hochschule Osnabrück · Fakultät IuI"\nlang: {lang}\nformat:\n  revealjs:\n    theme: [default, ../../assets/slides.scss]\n    width: 1280\n    height: 720\n    margin: 0\n    slide-number: c\n    footer: "{foot}"\n    scrollable: false\n    include-after-body:\n      - ../../assets/fit.html\n      - ../../assets/slidekeys.html\n    include-in-header:\n      - text: |\n          <style>.reveal .slides section#title-slide::before {{ background-image: url(../../assets/titel/vl{i+1:02d}-{lang}.svg) !important; background-size: cover !important; }} .reveal .slides section.level1.s1::before {{ background-image: url(../../assets/kapitel/vl{i+1:02d}-s1.svg) !important; background-size: cover !important; }} .reveal .slides section.level1.s2::before {{ background-image: url(../../assets/kapitel/vl{i+1:02d}-s2.svg) !important; background-size: cover !important; }} .reveal .slides section.level1.s3::before {{ background-image: url(../../assets/kapitel/vl{i+1:02d}-s3.svg) !important; background-size: cover !important; }} .reveal .slides section.level1.s4::before {{ background-image: url(../../assets/kapitel/vl{i+1:02d}-s4.svg) !important; background-size: cover !important; }} </style>\n    toc: false\n    code-line-numbers: false\n    link-external-newwindow: true\n  pptx:\n    reference-doc: ../../assets/hs-template.pptx\n    slide-level: 2\n---\n']
    skr = [f'---\ntitle: "{c["vl"]} {num}: {title.replace(chr(34), chr(39))}"\nlang: {lang}\n---\n',
           f'::: {{.callout-tip appearance="minimal"}}\n[{c["folien"]} (Reveal.js)](../folien/{slug(i)}.html){{.btn .btn-outline-primary .btn-sm}} [PDF](../folien/downloads/{slug(i)}.pdf){{.btn .btn-outline-primary .btn-sm download="{slug(i)}.pdf"}}\n:::\n']
    for sl_ in sl[1:]:
        lay = sl_['layout']; ttl = t(sl_['title'], lang).replace('\n', ' ')
        if i == 1 and sl_['title'].startswith('Vom ER-Modell zur Tabelle'): ttl += ' (vereinfacht)' if lang == 'de' else ' (simplified)'
        body = items_md(sl_, lang, sl)
        if i == 13 and sl_['title'].startswith('Übersicht: zehn'):
            body = [re.sub(r'\| ([^|]*) \| ([^|]*) \|$', lambda m: '| ' + m.group(1) + ' → ' + m.group(2) + ' |', ln) if (ln.startswith('| ') and not ln.startswith('|---')) else (ln.replace('---|---|', '---|', 1) if ln.startswith('|---') else ln) for ln in b.split('\n')] if False else body
            body = ['\n'.join(re.sub(r'\| ([^|]*) \| ([^|]*) \|$', lambda m: '| ' + m.group(1) + ' → ' + m.group(2) + ' |', ln) if (ln.startswith('| ') and not ln.startswith('|---')) else (ln[:-4] if ln.startswith('|---') else ln) for ln in b.split('\n')) for b in body]
        if i in (0, 1):
            for kk, vv in OVR.items():
                if sl_['title'].startswith(kk): body = ['\n'.join(vv[lang])]
        for (ovl, ovp), ovf_ in overrides.OVRF.items():
            if ovl == i + 1 and sl_['title'].startswith(ovp):
                body = ovf_(body, lang)
                if (ovl, ovp) in overrides.TOV: ttl = overrides.TOV[(ovl, ovp)][lang]
        notes = tl(sl_['notes'], lang) if sl_['notes'] else ''
        if lay == 'Abschnittsüberschrift':
            sec_k += 1
            s.append(f'\n# {ttl} {{.s{sec_k}}}\n')
            if notes: s.append(f'::: notes\n{notes}\n:::\n')
            skr.append(f'\n## {ttl}\n')
            if notes: skr.append(notes + '\n')
            continue
        if not ttl.strip(): ttl = '·'
        cls = ' {.example}' if re.match(r'(Beispiel|Fallbeispiel|Rechenbeispiel|Example|Case example|Worked example|Calculation example|Fall:|Case:)', ttl) else ''
        s.append(f'\n## {ttl}{cls}\n')
        for b in body: s.append(b + '\n')
        dlh = ''
        for (dv, dp, dpy, djv) in dl_map.M:
            if dv == i + 1 and sl_['title'].startswith(dp):
                lbl = 'Lauffähiges Beispiel zum Download' if lang == 'de' else 'Runnable example to download'
                dlh = (f'\n```{{=html}}\n<p class="dl">💾 {lbl}: <a href="../../beispiele/python/{dpy}.py" download>Python</a> · '
                       f'<a href="../../beispiele/java/{djv}.java" download>Java</a> · <a href="../../downloads/dm-daten.zip">{"Daten" if lang == "de" else "data"}</a></p>\n```\n')
        if dlh: s.append(dlh)
        if notes: s.append(f'::: notes\n{notes}\n:::\n')
        skr.append(f'\n### {ttl}\n')
        for b in body: skr.append(b + '\n')
        if dlh: skr.append(dlh)
        if notes: skr.append(f'*{notes}*\n' if False else notes + '\n')
        for (xv, xa, xe, xd) in extras.X:
            if xv == i + 1 and sl_['title'].startswith(xa):
                xt, xb = xd[lang]
                s.append(f'\n## {xt}' + (' {.example}' if xe else '') + '\n'); skr.append(f'\n### {xt}\n')
                for b in xb: s.append(b + '\n'); skr.append(b + '\n')
    s_txt, skr_txt = '\n'.join(s), '\n'.join(skr)
    for a_, b_ in overrides.TEXTFIX.get((i + 1, lang), []):
        s_txt = s_txt.replace(a_, b_); skr_txt = skr_txt.replace(a_, b_)
    write(f'{ROOT}/{lang}/folien/{slug(i)}.qmd', s_txt)
    _pf = f'{ROOT}/content/skript/{lang}/vl{i+1:02d}.md'
    if os.path.exists(_pf):
        _prose = open(_pf, encoding='utf-8').read()
        _ex = [u for u, v in UEB_VL_G.items() if v == i + 1] if 'UEB_VL_G' in globals() else []
        _head = skr[0] + skr[1]
        if lang == 'de':
            _head += f'\n::: {{.callout-note appearance="minimal"}}\n**Lernskript:** Dieses Kapitel erklärt die Inhalte der Vorlesung im Zusammenhang. Die Folien dazu: [{slug(i)}](../folien/{slug(i)}.html). Üben: [Praktikum](../praktikum/index.html) · [Lernpfade](../lernpfade/index.html).\n:::\n\n'
        else:
            _head += f'\n::: {{.callout-note appearance="minimal"}}\n**Lecture notes:** This chapter explains the content of the lecture in context. The slides: [{slug(i)}](../folien/{slug(i)}.html). Practise: [Lab](../praktikum/index.html) · [Learning paths](../lernpfade/index.html).\n:::\n\n'
        skr_txt = _head + _prose
    write(f'{ROOT}/{lang}/skript/{slug(i)}.qmd', skr_txt)
if __name__ == '__main__':
    for lang in sys.argv[1:] or ['de']:
        for i in range(14): build_vl(i, lang)
