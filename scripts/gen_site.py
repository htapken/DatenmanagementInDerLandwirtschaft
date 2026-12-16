"""Startseite im Layout der Seite 'Datenbanken' + Topbar fuer Unterseiten."""
import os, re, glob, html
from common import *
import gen
ROOT = os.path.join(HERE, '..')
W = gen.write
REPO = 'https://github.com/htapken/DatenmanagementInDerLandwirtschaft'
ICONS = ['🌾', '🗄️', '🗺️', '🧭', '🚜', '📡', '🌦️', '🛰️', '🚁', '🧹', '🔌', '🤖', '🏗️', '⚖️']
# Vorlesung -> Uebung(en): aus gen_static.EX (zu VL)
EXVL = {1: None, 2: [1], 3: [2], 4: [3], 5: [4], 6: [5], 7: [6], 8: [7], 9: [7], 10: [8], 11: [9], 12: [10], 13: [10], 14: None}
def esc(s): return html.escape(s, quote=False)
def md_plain(s): return re.sub(r'[*`]', '', s)
def vl_info(i, lang):
    q = open(f'{ROOT}/{lang}/folien/vl{i+1:02d}.qmd').read()
    n = len(re.findall(r'^## ', q, flags=re.M)) + 1
    m = re.search(r'^## .*?\n\n((?:- .*\n)+)', q, flags=re.M)
    heads = []
    if m:
        for ln in m.group(1).splitlines():
            h = re.match(r'- \*\*(.+?)\*\*', ln)
            heads.append(md_plain(h.group(1) if h else ln[2:]).rstrip('.:'))
    return n, ', '.join(heads)
def home(lang):
    import gen_static as gs
    de = lang == 'de'
    T = dict(
        mod='Agrarsystemtechnologien · 4. Semester · 5 ECTS' if de else 'Agricultural Systems Technology · 4th semester · 5 ECTS',
        title='Datenmanagement in der Landwirtschaft' if de else 'Data Management in Agriculture',
        lead=('Folien, Lernskripte und Übungen von Betriebs-, Geo-, Maschinen- und Sensordaten über Wetter und Satelliten bis zu Datenqualität, Analyse, Architekturen und Recht – mit durchgängigem Beispiel „Hof Hasetal“. Prof. Dr. Heiko Tapken, Hochschule Osnabrück.' if de else
              'Slides, lecture notes and exercises from farm, geo, machine and sensor data through weather and satellites to data quality, analytics, architectures and law – with the running example “Hof Hasetal”. Prof. Dr. Heiko Tapken, Osnabrück University of Applied Sciences.'),
        badges=(['🗄️ PostgreSQL 16 + PostGIS', '🌾 Beispiele: Hof Hasetal (synthetische Daten)', '📄 Folien · Lernskript · PDF', '👥 Übungen in Zweiergruppen', '🤖 AI-Tutor'] if de else
                ['🗄️ PostgreSQL 16 + PostGIS', '🌾 Examples: Hof Hasetal (synthetic data)', '📄 Slides · notes · PDF', '👥 Exercises in groups of two', '🤖 AI tutor']),
        plan='📅 Ablaufplan ansehen' if de else '📅 View schedule', tutor='🤖 AI-Tutor fragen' if de else '🤖 Ask the AI tutor',
        other='🇬🇧 English' if de else '🇩🇪 Deutsch', otherhref='../en/index.html' if de else '../de/index.html',
        lec='Vorlesung' if de else 'Lecture', wk='Woche' if de else 'Week', sl='Folien' if de else 'slides',
        l_sl='Folien' if de else 'Slides', l_sk='Lernskript' if de else 'Lecture notes', l_dl='Download', l_ex='Übung' if de else 'Exercise',
        open='▶ Öffnen' if de else '▶ Open', read='Lesen' if de else 'Read', sheet='Blatt' if de else 'Sheet')
    cards = []
    for i in range(14):
        n, heads = vl_info(i, lang)
        ex = EXVL[i + 1]
        if ex: tag = ' / '.join(f'{"Übung" if de else "Exercise"} {k}: {gs.ueb_title(k, lang)}' for k in ex)
        else: tag = ('Gruppenbildung, Umgebung einrichten' if de else 'Form groups, set up environment') if i == 0 else ('Prüfungsvorbereitung' if de else 'Exam preparation')
        exl = ''.join(f'<a class="btn" href="uebungen/uebung-{k:02d}.html">{T["sheet"]} {k}</a>' for k in ex) if ex else '<span style="color:var(--grau)">–</span>'
        cards.append(f'''<article class="card">
<div class="ch"><div class="ico">{ICONS[i]}</div><div><div class="kap">{T["lec"]} {i+1} · {T["wk"]} {i+1}</div><h2>{esc(gs.vl_title(i, lang))}</h2></div></div>
<p>{esc(heads)}</p>
<div class="tags"><span>{n} {T["sl"]}</span><span>{esc(tag)}</span></div>
<div class="links"><div class="lbl">{T["l_sl"]}</div><div class="lnk"><a class="btn pri" href="folien/vl{i+1:02d}.html">{T["open"]}</a></div>
<div class="lbl">{T["l_sk"]}</div><div class="lnk"><a class="btn" href="skript/vl{i+1:02d}.html">{T["read"]}</a></div>
<div class="lbl">{T["l_dl"]}</div><div class="lnk"><a class="btn" href="folien/downloads/vl{i+1:02d}.pdf" download="vl{i+1:02d}.pdf">⬇ PDF</a></div>
<div class="lbl">{T["l_ex"]}</div><div class="lnk">{exl}</div></div>
</article>''')
    rows = []
    for k in range(1, 11):
        v, a, b = gs.EX[k]
        rows.append(f'<tr><td><strong>{T["sheet"]} {k}</strong></td><td>{esc(gs.ueb_title(k, lang))}</td><td>{T["wk"]} {a} → {b}</td><td><a class="btn" href="uebungen/uebung-{k:02d}.html">{"Aufgaben" if de else "Tasks"}</a><a class="btn" href="uebungen/downloads/uebung-{k:02d}.pdf">⬇ PDF</a></td></tr>')
    th = ('Blatt', 'Thema', 'Ausgabe → Abgabe', '') if de else ('Sheet', 'Topic', 'Release → due', '')
    ue_h = 'Übungsblätter' if de else 'Exercise sheets'
    ue_hint = ('Ausgabe in Woche <em>x</em>, Abgabe in Woche <em>x</em>+1, Gruppen mit zwei Studierenden. Datenbasis und Umgebung: <a href="%s/tree/main/daten">daten/</a> · <a href="%s/tree/main/umgebung">umgebung/</a> (Docker Compose). <a href="uebungen/hinweise.html">Allgemeine Hinweise</a>.' % (REPO, REPO)) if de else \
              ('Release in week <em>x</em>, due in week <em>x</em>+1, groups of two students. Data and environment: <a href="%s/tree/main/daten">daten/</a> · <a href="%s/tree/main/umgebung">umgebung/</a> (Docker Compose). <a href="uebungen/hinweise.html">General notes</a>.' % (REPO, REPO))
    how = ('''<div><strong>Navigieren</strong><p><kbd>→</kbd> <kbd>Leertaste</kbd> weiter · <kbd>F</kbd> Vollbild · <kbd>O</kbd> Übersicht · <kbd>S</kbd> Sprechernotizen</p></div>
<div><strong>📄 Lernskript</strong><p>Alle Folien als eine lange Seite – zum Nachlesen, Durchsuchen (<kbd>Strg</kbd>+<kbd>F</kbd>) und Drucken.</p></div>
<div><strong>🤖 AI-Tutor</strong><p>Fragen zum Kurs und zu den Übungen – sokratisch, ohne fertige Lösungen. Wahlweise Anthropic, OpenAI, Google, Mistral oder ein lokales Modell (Ollama, LM Studio).</p></div>''' if de else
           '''<div><strong>Navigate</strong><p><kbd>→</kbd> <kbd>Space</kbd> next · <kbd>F</kbd> fullscreen · <kbd>O</kbd> overview · <kbd>S</kbd> speaker notes</p></div>
<div><strong>📄 Lecture notes</strong><p>All slides as one long page – for reading, searching (<kbd>Ctrl</kbd>+<kbd>F</kbd>) and printing.</p></div>
<div><strong>🤖 AI tutor</strong><p>Questions about the course and exercises – Socratic, no ready-made solutions. Works with Anthropic, OpenAI, Google, Mistral or a local model (Ollama, LM Studio).</p></div>''')
    how_h = 'So arbeiten Sie mit den Folien' if de else 'How to use the slides'
    fb_h = '✏️ Fehler gefunden? Eine Idee?' if de else '✏️ Found an error? An idea?'
    fb_p = 'Hinweise zu Folien und Übungen erscheinen als Issue im GitHub-Repository. Dafür brauchen Sie ein kostenloses GitHub-Konto – bitte keine persönlichen Daten eintragen.' if de else 'Feedback on slides and exercises goes in as an issue in the GitHub repository. You need a free GitHub account – please do not enter personal data.'
    fb_b = '✏️ Hinweis geben' if de else '✏️ Give feedback'
    foot = '© 2026 Prof.&nbsp;Dr.&nbsp;Heiko Tapken · Hochschule Osnabrück · Fakultät IuI · CC BY 4.0 · ' + ('alle Daten synthetisch' if de else 'all data synthetic')
    body = f'''---
title: "{T["title"]}"
lang: {lang}
pagetitle: "{T["title"]}"
format:
  html:
    page-layout: custom
    toc: false
    title-block-style: none
    code-copy: false
---

```{{=html}}
<style>#title-block-header{{display:none}}</style>
<header class="hero"><div class="wrap">
<div class="top"><a class="logo" href="https://www.hs-osnabrueck.de/"><img src="../assets/hs-logo.png" alt="Hochschule Osnabrück"></a><a class="btn" href="{T["otherhref"]}" style="margin-left:auto">{T["other"]}</a></div>
<p class="eyebrow">{T["mod"]}</p>
<h1>{T["title"]}</h1>
<p class="lead">{T["lead"]}</p>
<div class="badges">{''.join(f'<span>{esc(b)}</span>' for b in T["badges"])}</div>
<p><a class="btn hero-btn" href="plan.html">{T["plan"]}</a> <a class="btn hero-btn alt" href="tutor.html">{T["tutor"]}</a> <a class="btn hero-btn alt" href="downloads.html">💾 Downloads</a>{(' <a class="btn hero-btn alt" href="praktikum/index.html">🧪 Praktikum</a> <a class="btn hero-btn alt" href="lernpfade/index.html">🧭 Lernpfade</a> <a class="btn hero-btn alt" href="tutorials/index.html">📘 Tutorials</a>' if de else ' <a class="btn hero-btn alt" href="praktikum/index.html">🧪 Lab</a> <a class="btn hero-btn alt" href="lernpfade/index.html">🧭 Learning paths</a> <a class="btn hero-btn alt" href="tutorials/index.html">📘 Tutorials</a>')}</p>
</div></header>
<main class="wrap" style="padding-top:14px">
<section class="grid">
{chr(10).join(cards)}
</section>
<section class="uebs"><h3>{ue_h}</h3><p class="uhint">{ue_hint}</p>
<table><thead><tr>{''.join(f'<th>{x}</th>' for x in th)}</tr></thead><tbody>
{chr(10).join(rows)}
</tbody></table></section>
<section class="howto"><h3>{how_h}</h3><div class="how">{how}</div></section>
<section class="feedback"><div><h3>{fb_h}</h3><p>{fb_p}</p></div><a class="btn pri" href="{REPO}/issues/new/choose">{fb_b}</a></section>
</main>
```
'''
    W(f'{ROOT}/{lang}/index.qmd', body)

def topbar():
    for lang in ('de', 'en'):
        de = lang == 'de'
        for depth in (1, 2):
            up = '../' * depth; back = ('index.html' if depth == 1 else '../index.html')
            other = f'{up}{"en" if de else "de"}/index.html'
            W(f'{ROOT}/assets/topbar-{lang}-d{depth}.html',
              f'<div class="hs-topbar"><a class="hs-brand" href="https://www.hs-osnabrueck.de/"><img src="{up}assets/hs-logo.png" alt="Hochschule Osnabrück"></a>'
              f'<span class="hs-links"><a class="hs-back" href="{back}">{"← Übersicht" if de else "← Overview"}</a><a href="{other}">{"🇬🇧 English" if de else "🇩🇪 Deutsch"}</a></span></div>\n')
def inject():
    """Topbar in alle reinen HTML-Seiten (nicht Startseite, nicht Folien vlNN)."""
    for f in glob.glob(f'{ROOT}/de/**/*.qmd', recursive=True) + glob.glob(f'{ROOT}/en/**/*.qmd', recursive=True):
        rel = os.path.relpath(f, ROOT).split(os.sep)
        lang = rel[0]
        if len(rel) == 2 and rel[1] == 'index.qmd': continue
        if len(rel) == 3 and rel[1] in ('praktikum', 'lernpfade', 'tutorials') and rel[2] == 'index.qmd': continue
        if len(rel) == 3 and rel[1] == 'folien' and rel[2].startswith('vl'): continue
        depth = len(rel) - 1
        s = open(f).read()
        if 'include-before-body' in s: continue
        m = re.match(r'---\n(.*?)\n---\n', s, flags=re.S)
        fm = m.group(1)
        blk = f'format:\n  html:\n    include-before-body: {"../" * depth}assets/topbar-{lang}-d{depth}.html'
        fm = re.sub(r'^format: html$', blk, fm, flags=re.M) if re.search(r'^format: html$', fm, flags=re.M) else fm + '\n' + blk
        open(f, 'w').write('---\n' + fm + '\n---\n' + s[m.end():])
