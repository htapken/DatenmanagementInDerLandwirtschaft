"""Praktikum-Seite, Lernpfade (Mikroaufgaben mit lokalem Fortschritt) und Tutorials (Deutsch und Englisch)."""
import os, re, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_static as gs
from common import *
from lp_data import LP as LP_DE
from lp_data_en import LP as LP_EN
from gen_site import sitenav
ROOT = os.path.join(HERE, '..')
W = gs.W
esc = html.escape

T = {
 'de': dict(
  back='← Übersicht', pr='Praktikum', lp='Lernpfade', tu='Tutorials', dl='Downloads',
  pr_eb='Übungen · 10 Blätter', pr_lead='Zehn Übungsblätter begleiten die Vorlesung. Dazu gibt es Lernpfade mit Mikroaufgaben, Tutorials je Bibliothek und den AI-Tutor.',
  how='So läuft das Praktikum',
  steps=('Vorbereiten', 'Kapitel im <a href="../skript/index.html">Lernskript</a> lesen, Folien ansehen.', 'Üben', 'Den <a href="../lernpfade/index.html">Lernpfad</a> zum Blatt in kleinen Modulen durchgehen.', 'Nachschlagen', '<a href="../tutorials/index.html">Tutorials</a> zeigen die Bibliotheken mit lauffähigem Code.', 'Abgeben', 'Lösung im Format der Tabelle abgeben. Fragen? Der <a href="../tutor.html">AI-Tutor</a> hilft ohne fertige Lösungen.'),
  note='Zehn Übungsblätter, wochenweise: <b>Ausgabe</b> in Woche x, <b>Abgabe</b> in Woche x+1, Besprechung im Übungstermin. Arbeitsumgebung (Docker Compose) und synthetische Daten stehen unter <a href="../downloads.html">Downloads</a>. Hinweise zu Abgabeweg, Gruppengröße und Bewertung gibt die Lehrperson in der ersten Veranstaltung bekannt.',
  sheet='Blatt', tovl='zu VL', out='Ausgabe Woche', due='Abgabe Woche', mods='Lernmodule', sub='Abgabe:', tasks='Aufgaben', pdf='⬇ PDF', pdfname='uebung', practice='Üben', path='Lernpfad', sheetlbl='Blatt',
  gwp='Gute wissenschaftliche Praxis', gwp_t='Quelltext und Berichte sind Ihre eigene Arbeit. Hilfsmittel (auch KI-Werkzeuge) kennzeichnen Sie. Zugangsdaten gehören nie in abgegebene Dateien, verwenden Sie Platzhalter wie <code>DEIN_PASSWORT</code>.',
  lp_eb='Mikroaufgaben · 10 Pfade', lp_lead='{tot} kleine Module zu den zehn Übungsblättern, mit Kontrollfragen und eigenem Fortschritt.',
  lp_prog='Ihr Gesamtfortschritt', lp_of='0 von {tot} Modulen', lp_note='Jedes Übungsblatt ist in kleine Module zerlegt. Ein Modul dauert 15 bis 50 Minuten: Ziel, ein paar Schritte, eine Kontrollfrage. Haken Sie ab, wenn Sie die Frage beantworten können. Der Fortschritt wird nur in Ihrem Browser gespeichert (kein Konto, keine Rangliste). Abzeichen: 🌱 erstes Modul · 🧭 halber Pfad · 🏁 Pfad abgeschlossen · 🌾 alle zehn Pfade.',
  lp_reset='Fortschritt zurücksetzen', pfad='Pfad', modules='Module', approx='ca.', of='0 von {n}', of_m='0 von {n} Modulen', modul='Modul', task='Aufgabe', inn='im', q='Kontrollfrage:', ans='Antwort anzeigen', goal='Lernziel:', tovl_long='Zur Vorlesung', skript='Lernskript', overview='Übersicht',
  tu_eb='Bibliotheken · lauffähiger Code', tu_lead='Fünfzehn Tutorials: Einrichtung von Umgebung und Datenbank, SQL und PostGIS sowie die Python-Bibliotheken des Moduls.', tu_note='Ein Tutorial zeigt das <b>Prinzip aus den Folien</b> mit einer <b>konkreten Bibliothek</b>: erst die Idee, dann lauffähiger Code mit Daten des Hofs Hasetal, dann typische Stolpersteine. Alle Beispiele stehen als Datei zum Download bereit. Platzhalter für Zugangsdaten (<code>DEIN_BENUTZER</code>, <code>DEIN_PASSWORT</code>) tragen Sie selbst ein.',
  tu_open='Öffnen', tu_kap='Tutorial', dlfile='Datei zum Download', allex='alle Beispiele', tutprefix='Tutorial: ', pyzip='dm-beispiele-python.zip', alt_logo='Hochschule Osnabrück'),
 'en': dict(
  back='← Overview', pr='Lab', lp='Learning paths', tu='Tutorials', dl='Downloads',
  pr_eb='Exercises · 10 sheets', pr_lead='Ten exercise sheets accompany the lectures. In addition there are learning paths with micro tasks, tutorials for each library and the AI tutor.',
  how='How the lab works',
  steps=('Prepare', 'Read the chapter in the <a href="../skript/index.html">lecture notes</a> and look at the slides.', 'Practise', 'Work through the <a href="../lernpfade/index.html">learning path</a> for the sheet in small modules.', 'Look things up', '<a href="../tutorials/index.html">Tutorials</a> show the libraries with runnable code.', 'Submit', 'Hand in your solution in the format given in the card. Questions? The <a href="../tutor.html">AI tutor</a> helps without ready-made solutions.'),
  note='Ten exercise sheets, week by week: <b>release</b> in week x, <b>due</b> in week x+1, discussion in the exercise session. The working environment (Docker Compose) and the synthetic data are under <a href="../downloads.html">Downloads</a>. The instructor announces how to submit, group size and grading in the first session.',
  sheet='Sheet', tovl='for L', out='Release week', due='Due week', mods='learning modules', sub='Submit:', tasks='Tasks', pdf='⬇ PDF', pdfname='uebung', practice='Practise', path='Learning path', sheetlbl='Sheet',
  gwp='Good scientific practice', gwp_t='Source code and reports are your own work. Mark any aids you used (including AI tools). Never put credentials into files you hand in; use placeholders such as <code>DEIN_PASSWORT</code> (as in the example files).',
  lp_eb='Micro tasks · 10 paths', lp_lead='{tot} small modules for the ten exercise sheets, with check questions and your own progress.',
  lp_prog='Your overall progress', lp_of='0 of {tot} modules', lp_note='Every exercise sheet is split into small modules. A module takes 15 to 50 minutes: a goal, a few steps and a check question. Tick it off when you can answer the question. Progress is stored in your browser only (no account, no ranking). Badges: 🌱 first module · 🧭 half a path · 🏁 path completed · 🌾 all ten paths.',
  lp_reset='Reset progress', pfad='Path', modules='modules', approx='approx.', of='0 of {n}', of_m='0 of {n} modules', modul='Module', task='Task', inn='in', q='Check question:', ans='Show answer', goal='Learning goal:', tovl_long='For lecture', skript='Lecture notes', overview='Overview',
  tu_eb='Libraries · runnable code', tu_lead='Fifteen tutorials: setting up environment and database, SQL and PostGIS, and the Python libraries of the module.', tu_note='A tutorial shows the <b>principle from the slides</b> with a <b>concrete library</b>: first the idea, then runnable code with Hof Hasetal data, then typical pitfalls. All examples are available as files to download. Fill in placeholders for credentials (<code>DEIN_BENUTZER</code>, <code>DEIN_PASSWORT</code>) yourself.',
  tu_open='Open', tu_kap='Tutorial', dlfile='File to download', allex='all examples', tutprefix='Tutorial: ', pyzip='dm-beispiele-python.zip', alt_logo='Hochschule Osnabrück'),
}

def sheet(n, lang='de'):
    d = f'{ROOT}/src_md/a' if lang == 'de' else f'{ROOT}/i18n/ex'
    t = open(f'{d}/Uebung_{n:02d}_Aufgaben.md', encoding='utf-8').read()
    goal = re.search(r'\*\*(?:Lernziel|Learning goal):\*\*\s*(.+)', t).group(1).strip()
    ab = re.search(r'## (?:Abgabe|Submission)\s+(.+?)(?:\n##|\Z)', t, re.S)
    return goal, (ab.group(1).strip() if ab else '')

def shell(lang, title, eyebrow, lead, buttons, body):
    L = T[lang]
    btn = ' '.join(f'<a class="btn hero-btn{" alt" if i else ""}" href="{h}">{t}</a>' for i, (t, h) in enumerate(buttons))
    return f'''---
title: "{title}"
lang: {lang}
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
{sitenav(lang, '../')}
<header class="hero green"><div class="wrap">
<div class="top"><a class="logo" href="https://www.hs-osnabrueck.de/"><img src="../../assets/hs-logo.png" alt="Hochschule Osnabrück"></a><a class="btn" href="../index.html" style="margin-left:auto">{L['back']}</a></div>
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

def praktikum(lang):
    L = T[lang]; LP = LP_DE if lang == 'de' else LP_EN
    cards = []
    for n in range(1, 11):
        goal, ab = sheet(n, lang)
        v = gs.UEB_VL[n]; e = gs.EX[n]
        cards.append(f'''<article class="card g">
<div class="ch"><div class="ico">{n}</div><div><div class="kap">{L['sheet']} {n} · {L['tovl']} {v}</div><h2>{esc(gs.ueb_title(n, lang))}</h2></div></div>
<p>{esc(goal)}</p>
<div class="tags"><span>{L['out']} {e[1]}</span><span>{L['due']} {e[2]}</span><span>{len(LP[n])} {L['mods']}</span></div>
<p style="font-size:.85rem"><b>{L['sub']}</b> {esc(re.sub(r"[`*]", "", ab))}</p>
<div class="links" style="grid-template-columns:90px 1fr"><div class="lbl">{L['sheetlbl']}</div><div class="lnk"><a class="btn pri" href="../uebungen/uebung-{n:02d}.html">{L['tasks']}</a> <a class="btn" href="../uebungen/downloads/uebung-{n:02d}.pdf" download>{L['pdf']}</a></div>
<div class="lbl">{L['practice']}</div><div class="lnk"><a class="btn" href="../lernpfade/pfad-{n:02d}.html">{L['path']}</a></div></div>
</article>''')
    s = L['steps']
    steps = '<div class="steps">' + ''.join(f'<div><b>{s[i]}</b>{s[i+1]}</div>' for i in range(0, 8, 2)) + '</div>'
    body = f'''<section class="sec" style="margin-top:22px"><h3>{L['how']}</h3>{steps}</section>
<div class="note">{L['note']}</div>
<section class="grid g3" style="margin-top:0">{chr(10).join(cards)}</section>
<section class="sec"><h3>{L['gwp']}</h3><p style="margin:0">{L['gwp_t']}</p></section>'''
    W(f'{ROOT}/{lang}/praktikum/index.qmd', shell(lang, L['pr'], L['pr_eb'], L['pr_lead'], [(f"🧭 {L['lp']}", '../lernpfade/index.html'), (f"📘 {L['tu']}", '../tutorials/index.html'), (f"💾 {L['dl']}", '../downloads.html')], body))

def lernpfade(lang):
    L = T[lang]; LP = LP_DE if lang == 'de' else LP_EN
    tot = sum(len(v) for v in LP.values())
    cards = []
    for n in range(1, 11):
        mods = LP[n]; mins = sum(m[1] for m in mods)
        cards.append(f'<a class="lp-card" href="pfad-{n:02d}.html" data-pfad="{n}" data-n="{len(mods)}"><div class="lp-h">{L["pfad"]} {n}</div><div class="lp-t">{esc(gs.ueb_title(n, lang))}</div><div class="lp-m">{len(mods)} {L["modules"]} · {L["approx"]} {mins} min</div><div class="lp-bar"><i></i></div><div class="lp-s">{L["of"].format(n=len(mods))}</div></a>')
    body = f'''<section class="sec" style="margin-top:22px"><div id="lp-total" class="lp-total" data-total="{tot}"><b>{L['lp_prog']}</b><div class="lp-bar big"><i></i></div><div class="lp-s">{L['lp_of'].format(tot=tot)}</div><div id="lp-badges" class="lp-badges"></div></div></section>
<div class="note">{L['lp_note']}</div>
<div class="lp-grid">{''.join(cards)}</div>
<p><button id="lp-reset" class="lp-btn">{L['lp_reset']}</button></p>
<script src="../../assets/lernpfade.js"></script>'''
    W(f'{ROOT}/{lang}/lernpfade/index.qmd', shell(lang, L['lp'], L['lp_eb'], L['lp_lead'].format(tot=tot), [(f"🧪 {L['pr']}", '../praktikum/index.html'), (f"📘 {L['tu']}", '../tutorials/index.html')], body))
    for n in range(1, 11):
        goal, ab = sheet(n, lang); mods = LP[n]
        parts = []
        for k, (ti, mi, tasks, steps, q, a) in enumerate(mods, 1):
            mid = f'{n}-{k}'
            parts.append(f'''<section class="lp-mod" data-id="{mid}">
<div class="lp-mh"><label class="lp-chk"><input type="checkbox" class="lp-cb" data-id="{mid}"><span></span></label><h3>{L['modul']} {k}: {esc(ti)}</h3><span class="lp-min">{mi} min</span></div>
<p class="lp-ref">{L['task']} {esc(tasks)} {L['inn']} <a href="../uebungen/uebung-{n:02d}.html">{L['sheet']} {n}</a></p>
<ol>{''.join(f"<li>{esc(s).replace('`', '')}</li>" for s in steps)}</ol>
<div class="lp-q"><b>{L['q']}</b> {esc(q)}</div>
<details><summary>{L['ans']}</summary><p>{esc(a)}</p></details>
</section>''')
        prev = f'<a href="pfad-{n-1:02d}.html">← {L["pfad"]} {n-1}</a>' if n > 1 else ''
        nxt = f'<a href="pfad-{n+1:02d}.html">{L["pfad"]} {n+1} →</a>' if n < 10 else ''
        vl = gs.UEB_VL[n]; vl1 = vl if isinstance(vl, int) else int(str(vl).split(',')[0])
        page = f'''---
title: "{L['pfad']} {n}: {gs.ueb_title(n, lang)}"
lang: {lang}
toc: false
---

**{L['goal']}** {goal}

{L['tovl_long']} {vl}: [{L['skript']}](../skript/vl{vl1:02d}.qmd) · [{L['tu']}](../tutorials/index.qmd) · [AI-Tutor](../tutor.qmd)

```{{=html}}
<link rel="stylesheet" href="../../assets/lernpfade.css">
<div class="lp-path" data-pfad="{n}" data-n="{len(mods)}"><div class="lp-bar big"><i></i></div><div class="lp-s">{L['of_m'].format(n=len(mods))}</div><div class="lp-badges" id="lp-badges"></div></div>
{''.join(parts)}
<p class="lp-nav"><a href="index.html">{L['overview']}</a> {prev} {nxt}</p>
<script src="../../assets/lernpfade.js"></script>
```
'''
        W(f'{ROOT}/{lang}/lernpfade/pfad-{n:02d}.qmd', page)

def code_of(fn):
    src = open(f'{ROOT}/beispiele/python/{fn}', encoding='utf-8').read()
    m = re.search(r'DATEN = finde_daten\(\)\n+', src)
    body = src[m.end():] if m else src
    return body.strip('\n')

def tutorials(lang):
    L = T[lang]
    d = f'{ROOT}/content/tutorials/{lang}'
    items = []
    ORDER = ['docker-compose.md','python-umgebung.md','git.md','sql-grundlagen.md','postgis.md','pandas.md']
    files = sorted(os.listdir(d), key=lambda x: (ORDER.index(x) if x in ORDER else 99, x))
    for fn in files:
        t = open(f'{d}/{fn}', encoding='utf-8').read()
        t = re.sub(r'\{\{CODE:([\w.]+)\}\}', lambda m: f'```python\n{code_of(m.group(1))}\n```\n\n{L["dlfile"]}: [`{m.group(1)}`](../../beispiele/python/{m.group(1)}) · {L["allex"]}: [{L["pyzip"]}](../../downloads/dm-beispiele-python.zip)', t)
        t = t.replace('---\n', f'---\nlang: {lang}\n', 1)
        name = fn[:-3]
        title = re.search(r'title: "(.+?)"', t).group(1)
        W(f'{ROOT}/{lang}/tutorials/{name}.qmd', t)
        items.append((name, title))
    ic = {'geopandas':'🗺️','rasterio':'🛰️','sql-python':'🗄️','mqtt':'📡','wetter-api':'🌦️','zeitreihen':'📈','fastapi':'🔌','scikit-learn':'🤖','iso-xml':'🚜','docker-compose':'🐳','python-umgebung':'🐍','git':'🔀','sql-grundlagen':'🗄️','postgis':'📍','pandas':'🐼'}
    cs = ''.join(f'<article class="card g"><div class="ch"><div class="ico">{ic.get(n, "📘")}</div><div><div class="kap">{L["tu_kap"]}</div><h2>{esc(t.replace(L["tutprefix"], ""))}</h2></div></div><a class="btn pri" href="{n}.html">{L["tu_open"]}</a></article>' for n, t in items)
    body = f'<div class="note" style="margin-top:22px">{L["tu_note"]}</div><section class="grid g3" style="margin-top:0">{cs}</section>'
    W(f'{ROOT}/{lang}/tutorials/index.qmd', shell(lang, L['tu'], L['tu_eb'], L['tu_lead'], [(f"🧪 {L['pr']}", '../praktikum/index.html'), (f"🧭 {L['lp']}", '../lernpfade/index.html'), (f"💾 {L['dl']}", '../downloads.html')], body))

if __name__ == '__main__':
    for lg in ('de', 'en'):
        praktikum(lg); lernpfade(lg); tutorials(lg)
