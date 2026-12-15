"""Praktikum-Seite, Lernpfade (Mikroaufgaben mit lokalem Fortschritt) und Tutorials (Deutsch)."""
import os, re, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_static as gs
from common import *
from lp_data import LP
ROOT = os.path.join(HERE, '..')
W = gs.W
esc = html.escape

def sheet(n):
    t = open(f'{ROOT}/src_md/a/Uebung_{n:02d}_Aufgaben.md', encoding='utf-8').read()
    goal = re.search(r'\*\*Lernziel:\*\*\s*(.+)', t).group(1).strip()
    ab = re.search(r'## Abgabe\s+(.+?)(?:\n##|\Z)', t, re.S)
    return goal, (ab.group(1).strip() if ab else '')

def praktikum():
    rows = []
    for n in range(1, 11):
        goal, ab = sheet(n)
        rows.append(f'| [{n}](../uebungen/uebung-{n:02d}.qmd) | **{gs.ueb_title(n, "de")}.** {goal} | {gs.UEB_VL[n]} | Wo. {gs.EX[n][1]} | Wo. {gs.EX[n][2]} | [Lernpfad](../lernpfade/pfad-{n:02d}.qmd) |')
    txt = '''---
title: "Praktikum"
lang: de
---

Das Praktikum begleitet die Vorlesung mit **zehn Übungsblättern**. Jede Woche gibt es einen 90-minütigen Übungstermin. Die Blätter werden wochenweise bearbeitet: **Ausgabe** in Woche x, **Abgabe** in Woche x+1, Besprechung im Übungstermin. Sie arbeiten in kleinen Gruppen mit der Python- und Datenbankumgebung aus dem Ordner `umgebung` (Docker Compose). Alle Daten sind synthetisch und stehen unter [Downloads](../downloads.qmd) bereit.

## So arbeiten Sie

1.  **Vorbereiten:** Lesen Sie das [Lernskript](../skript/index.qmd)-Kapitel zur Vorlesung und sehen Sie sich die Folien an.
2.  **Üben:** Gehen Sie den [Lernpfad](../lernpfade/index.qmd) zum Blatt durch. Er teilt das Blatt in kleine Mikroaufgaben mit Kontrollfrage und zeigt Ihren Fortschritt.
3.  **Nachschlagen:** Die [Tutorials](../tutorials/index.qmd) zeigen die verwendeten Bibliotheken mit lauffähigen Beispielen.
4.  **Fragen:** Der [AI-Tutor](../tutor.qmd) hilft sokratisch und gibt keine fertigen Lösungen.
5.  **Abgeben:** Geben Sie Ihre Lösung im vorgegebenen Format ab (siehe Tabelle und Blatt).

Hinweise zu Abgabeweg, Gruppengröße und Bewertung gibt die Lehrperson in der ersten Veranstaltung bekannt.

## Übersicht der Blätter

| Blatt | Thema und Lernziel | VL | Aus­gabe | Abgabe | Üben |
|---|---|---|---|---|---|
''' + '\n'.join(rows) + '''

## Was Sie abgeben

''' + '\n'.join(f'-   **Blatt {n}:** {sheet(n)[1]}' for n in range(1, 11)) + '''

## Gute wissenschaftliche Praxis

Quelltext und Berichte sind Ihre eigene Arbeit. Hilfsmittel (auch KI-Werkzeuge) kennzeichnen Sie. Zugangsdaten gehören nie in abgegebene Dateien. Verwenden Sie Platzhalter wie `DEIN_PASSWORT`.
'''
    W(f'{ROOT}/de/praktikum/index.qmd', txt)

def lernpfade():
    tot = sum(len(v) for v in LP.values())
    cards = []
    for n in range(1, 11):
        goal, _ = sheet(n); mods = LP[n]; mins = sum(m[1] for m in mods)
        cards.append(f'<a class="lp-card" href="pfad-{n:02d}.html" data-pfad="{n}" data-n="{len(mods)}"><div class="lp-h">Pfad {n}</div><div class="lp-t">{esc(gs.ueb_title(n, "de"))}</div><div class="lp-m">{len(mods)} Module · ca. {mins} min</div><div class="lp-bar"><i></i></div><div class="lp-s">0 von {len(mods)}</div></a>')
    idx = f'''---
title: "Lernpfade"
lang: de
toc: false
---

Jedes Übungsblatt ist in **kleine Module** zerlegt (insgesamt {tot}). Ein Modul dauert 15 bis 50 Minuten und besteht aus einem Ziel, ein paar Schritten und einer Kontrollfrage. Sie haken ein Modul ab, wenn Sie die Frage beantworten können. Der Fortschritt wird nur in Ihrem Browser gespeichert (kein Konto, keine Rangliste).

```{{=html}}
<link rel="stylesheet" href="../../assets/lernpfade.css">
<div id="lp-total" class="lp-total" data-total="{tot}"><div class="lp-bar big"><i></i></div><div class="lp-s">0 von {tot} Modulen</div><div id="lp-badges" class="lp-badges"></div></div>
<div class="lp-grid">{''.join(cards)}</div>
<p><button id="lp-reset" class="lp-btn">Fortschritt zurücksetzen</button></p>
<script src="../../assets/lernpfade.js"></script>
```

## Abzeichen

Abzeichen sind eine Erinnerung an das, was Sie geschafft haben: 🌱 erstes Modul, 🧭 halber Pfad, 🏁 Pfad abgeschlossen und 🌾 alle zehn Pfade.

Die Aufgabentexte der Blätter bleiben maßgeblich. Die Lernpfade ersetzen sie nicht, sie strukturieren die Bearbeitung.
'''
    W(f'{ROOT}/de/lernpfade/index.qmd', idx)
    for n in range(1, 11):
        goal, ab = sheet(n); mods = LP[n]
        parts = []
        for k, (ti, mi, tasks, steps, q, a) in enumerate(mods, 1):
            mid = f'{n}-{k}'
            parts.append(f'''<section class="lp-mod" data-id="{mid}">
<div class="lp-mh"><label class="lp-chk"><input type="checkbox" class="lp-cb" data-id="{mid}"><span></span></label><h3>Modul {k}: {esc(ti)}</h3><span class="lp-min">{mi} min</span></div>
<p class="lp-ref">Aufgabe {esc(tasks)} im <a href="../uebungen/uebung-{n:02d}.html">Blatt {n}</a></p>
<ol>{''.join(f"<li>{esc(s).replace('`', '')}</li>" for s in steps)}</ol>
<div class="lp-q"><b>Kontrollfrage:</b> {esc(q)}</div>
<details><summary>Antwort anzeigen</summary><p>{esc(a)}</p></details>
</section>''')
        prev = f'<a href="pfad-{n-1:02d}.html">← Pfad {n-1}</a>' if n > 1 else ''
        nxt = f'<a href="pfad-{n+1:02d}.html">Pfad {n+1} →</a>' if n < 10 else ''
        page = f'''---
title: "Pfad {n}: {gs.ueb_title(n, "de")}"
lang: de
toc: false
---

**Lernziel:** {goal}

Zur Vorlesung {gs.UEB_VL[n]}: [Lernskript](../skript/vl{(gs.UEB_VL[n] if isinstance(gs.UEB_VL[n], int) else 8):02d}.qmd) · [Tutorials](../tutorials/index.qmd) · [AI-Tutor](../tutor.qmd)

```{{=html}}
<link rel="stylesheet" href="../../assets/lernpfade.css">
<div class="lp-path" data-pfad="{n}" data-n="{len(mods)}"><div class="lp-bar big"><i></i></div><div class="lp-s">0 von {len(mods)} Modulen</div><div class="lp-badges" id="lp-badges"></div></div>
{''.join(parts)}
<p class="lp-nav"><a href="index.html">Übersicht</a> {prev} {nxt}</p>
<script src="../../assets/lernpfade.js"></script>
```
'''
        W(f'{ROOT}/de/lernpfade/pfad-{n:02d}.qmd', page)

def code_of(fn):
    src = open(f'{ROOT}/beispiele/python/{fn}', encoding='utf-8').read()
    m = re.search(r'DATEN = finde_daten\(\)\n+', src)
    body = src[m.end():] if m else src
    return body.strip('\n')

def tutorials():
    d = f'{ROOT}/content/tutorials/de'
    items = []
    for fn in sorted(os.listdir(d)):
        t = open(f'{d}/{fn}', encoding='utf-8').read()
        t = re.sub(r'\{\{CODE:([\w.]+)\}\}', lambda m: f'```python\n{code_of(m.group(1))}\n```\n\nDatei zum Download: [`{m.group(1)}`](../../beispiele/python/{m.group(1)}) · alle Beispiele: [dm-beispiele-python.zip](../../downloads/dm-beispiele-python.zip)', t)
        t = t.replace('---\n', '---\nlang: de\n', 1)
        name = fn[:-3]
        title = re.search(r'title: "(.+?)"', t).group(1)
        W(f'{ROOT}/de/tutorials/{name}.qmd', t)
        items.append((name, title))
    idx = '''---
title: "Tutorials"
lang: de
---

Ein Tutorial zeigt das **Prinzip aus den Folien** mit einer **konkreten Bibliothek**: erst die Idee, dann lauffähiger Code mit Daten des Hofs Hasetal, dann typische Stolpersteine. Alle Beispiele stehen als Datei zum Download bereit (Python, getestet). Platzhalter für Zugangsdaten (`DEIN_BENUTZER`, `DEIN_PASSWORT`) tragen Sie selbst ein.

''' + '\n'.join(f'-   [{t.replace("Tutorial: ", "")}]({n}.qmd)' for n, t in items) + '\n'
    W(f'{ROOT}/de/tutorials/index.qmd', idx)

if __name__ == '__main__':
    praktikum(); lernpfade(); tutorials()
