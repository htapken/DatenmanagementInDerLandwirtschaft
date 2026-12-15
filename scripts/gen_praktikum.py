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

def shell(title, eyebrow, lead, buttons, body):
    btn = ' '.join(f'<a class="btn hero-btn{" alt" if i else ""}" href="{h}">{t}</a>' for i, (t, h) in enumerate(buttons))
    return f'''---
title: "{title}"
lang: de
pagetitle: "{title}"
format:
  html:
    page-layout: custom
    toc: false
    title-block-style: none
    code-copy: false
---

```{{=html}}
<style>#title-block-header{{display:none}}</style>
<link rel="stylesheet" href="../../assets/lernpfade.css">
<header class="hero green"><div class="wrap">
<div class="top"><a class="logo" href="https://www.hs-osnabrueck.de/"><img src="../../assets/hs-logo.png" alt="Hochschule Osnabrück"></a><a class="btn" href="../index.html" style="margin-left:auto">← Übersicht</a></div>
<p class="eyebrow">{eyebrow}</p>
<h1>{title}</h1>
<p class="lead">{lead}</p>
<p>{btn}</p>
</div></header>
<main class="wrap" style="padding-top:14px">
{body}
</main>
```
'''

def praktikum():
    cards = []
    for n in range(1, 11):
        goal, ab = sheet(n)
        v = gs.UEB_VL[n]; e = gs.EX[n]
        cards.append(f'''<article class="card g">
<div class="ch"><div class="ico">{n}</div><div><div class="kap">Blatt {n} · zu VL {v}</div><h2>{esc(gs.ueb_title(n, "de"))}</h2></div></div>
<p>{esc(goal)}</p>
<div class="tags"><span>Ausgabe Woche {e[1]}</span><span>Abgabe Woche {e[2]}</span><span>{len(LP[n])} Lernmodule</span></div>
<p style="font-size:.85rem"><b>Abgabe:</b> {esc(re.sub(r"[`*]", "", ab))}</p>
<div class="links" style="grid-template-columns:90px 1fr"><div class="lbl">Blatt</div><div class="lnk"><a class="btn pri" href="../uebungen/uebung-{n:02d}.html">Aufgaben</a> <a class="btn" href="../uebungen/downloads/uebung-{n:02d}.pdf" download>⬇ PDF</a></div>
<div class="lbl">Üben</div><div class="lnk"><a class="btn" href="../lernpfade/pfad-{n:02d}.html">Lernpfad</a></div></div>
</article>''')
    steps = '''<div class="steps"><div><b>Vorbereiten</b>Kapitel im <a href="../skript/index.html">Lernskript</a> lesen, Folien ansehen.</div><div><b>Üben</b>Den <a href="../lernpfade/index.html">Lernpfad</a> zum Blatt in kleinen Modulen durchgehen.</div><div><b>Nachschlagen</b><a href="../tutorials/index.html">Tutorials</a> zeigen die Bibliotheken mit lauffähigem Code.</div><div><b>Abgeben</b>Lösung im Format der Tabelle abgeben. Fragen? Der <a href="../tutor.html">AI-Tutor</a> hilft ohne fertige Lösungen.</div></div>'''
    body = f'''<section class="sec" style="margin-top:22px"><h3>So läuft das Praktikum</h3>{steps}</section>
<div class="note">Zehn Übungsblätter, wochenweise: <b>Ausgabe</b> in Woche x, <b>Abgabe</b> in Woche x+1, Besprechung im Übungstermin. Arbeitsumgebung (Docker Compose) und synthetische Daten stehen unter <a href="../downloads.html">Downloads</a>. Hinweise zu Abgabeweg, Gruppengröße und Bewertung gibt die Lehrperson in der ersten Veranstaltung bekannt.</div>
<section class="grid g3" style="margin-top:0">{chr(10).join(cards)}</section>
<section class="sec"><h3>Gute wissenschaftliche Praxis</h3><p style="margin:0">Quelltext und Berichte sind Ihre eigene Arbeit. Hilfsmittel (auch KI-Werkzeuge) kennzeichnen Sie. Zugangsdaten gehören nie in abgegebene Dateien, verwenden Sie Platzhalter wie <code>DEIN_PASSWORT</code>.</p></section>'''
    W(f'{ROOT}/de/praktikum/index.qmd', shell('Praktikum', 'Übungen · 10 Blätter', 'Zehn Übungsblätter begleiten die Vorlesung. Dazu gibt es Lernpfade mit Mikroaufgaben, Tutorials je Bibliothek und den AI-Tutor.', [('🧭 Lernpfade', '../lernpfade/index.html'), ('📘 Tutorials', '../tutorials/index.html'), ('💾 Downloads', '../downloads.html')], body))

def lernpfade():
    tot = sum(len(v) for v in LP.values())
    cards = []
    for n in range(1, 11):
        goal, _ = sheet(n); mods = LP[n]; mins = sum(m[1] for m in mods)
        cards.append(f'<a class="lp-card" href="pfad-{n:02d}.html" data-pfad="{n}" data-n="{len(mods)}"><div class="lp-h">Pfad {n}</div><div class="lp-t">{esc(gs.ueb_title(n, "de"))}</div><div class="lp-m">{len(mods)} Module · ca. {mins} min</div><div class="lp-bar"><i></i></div><div class="lp-s">0 von {len(mods)}</div></a>')
    body = f'''<section class="sec" style="margin-top:22px"><div id="lp-total" class="lp-total" data-total="{tot}"><b>Ihr Gesamtfortschritt</b><div class="lp-bar big"><i></i></div><div class="lp-s">0 von {tot} Modulen</div><div id="lp-badges" class="lp-badges"></div></div></section>
<div class="note">Jedes Übungsblatt ist in kleine Module zerlegt. Ein Modul dauert 15 bis 50 Minuten: Ziel, ein paar Schritte, eine Kontrollfrage. Haken Sie ab, wenn Sie die Frage beantworten können. Der Fortschritt wird nur in Ihrem Browser gespeichert (kein Konto, keine Rangliste). Abzeichen: 🌱 erstes Modul · 🧭 halber Pfad · 🏁 Pfad abgeschlossen · 🌾 alle zehn Pfade.</div>
<div class="lp-grid">{''.join(cards)}</div>
<p><button id="lp-reset" class="lp-btn">Fortschritt zurücksetzen</button></p>
<script src="../../assets/lernpfade.js"></script>'''
    idx = shell('Lernpfade', 'Mikroaufgaben · 10 Pfade', f'{tot} kleine Module zu den zehn Übungsblättern, mit Kontrollfragen und eigenem Fortschritt.', [('🧪 Praktikum', '../praktikum/index.html'), ('📘 Tutorials', '../tutorials/index.html')], body)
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
    ic = {'geopandas':'🗺️','rasterio':'🛰️','sql-python':'🗄️','mqtt':'📡','wetter-api':'🌦️','zeitreihen':'📈','fastapi':'🔌','scikit-learn':'🤖','iso-xml':'🚜'}
    cs = ''.join(f'<article class="card g"><div class="ch"><div class="ico">{ic.get(n, "📘")}</div><div><div class="kap">Tutorial</div><h2>{esc(t.replace("Tutorial: ", ""))}</h2></div></div><a class="btn pri" href="{n}.html">Öffnen</a></article>' for n, t in items)
    body = f'<div class="note" style="margin-top:22px">Ein Tutorial zeigt das <b>Prinzip aus den Folien</b> mit einer <b>konkreten Bibliothek</b>: erst die Idee, dann lauffähiger Code mit Daten des Hofs Hasetal, dann typische Stolpersteine. Alle Beispiele stehen als Datei zum Download bereit. Platzhalter für Zugangsdaten (<code>DEIN_BENUTZER</code>, <code>DEIN_PASSWORT</code>) tragen Sie selbst ein.</div><section class="grid g3" style="margin-top:0">{cs}</section>'
    idx = shell('Tutorials', 'Bibliotheken · lauffähiger Code', 'Neun Tutorials zu den Python-Bibliotheken des Moduls.', [('🧪 Praktikum', '../praktikum/index.html'), ('🧭 Lernpfade', '../lernpfade/index.html'), ('💾 Downloads', '../downloads.html')], body)
    W(f'{ROOT}/de/tutorials/index.qmd', idx)

if __name__ == '__main__':
    praktikum(); lernpfade(); tutorials()
