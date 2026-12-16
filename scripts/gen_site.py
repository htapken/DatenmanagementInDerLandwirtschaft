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

_NAVCACHE = {}
def _tut_titles(lang):
    d = f'{ROOT}/content/tutorials/{lang}'
    order = ['docker-compose.md', 'python-umgebung.md', 'git.md', 'sql-grundlagen.md', 'postgis.md', 'pandas.md']
    out = []
    for fn in sorted(os.listdir(d), key=lambda x: (order.index(x) if x in order else 99, x)):
        t = re.search(r'title: "(.+?)"', open(f'{d}/{fn}', encoding='utf-8').read()).group(1)
        out.append((fn[:-3], re.sub(r'^(Tutorial|Tutorial:)\s*:?\s*', '', t)))
    return out
NAVJS = """<script>(function(){var n=document.currentScript.previousElementSibling,p=location.pathname;
var h=document.getElementById('quarto-header');if(h&&h.parentNode)h.parentNode.insertBefore(n,h.nextSibling);else document.body.insertBefore(n,document.body.firstChild);
n.querySelectorAll('.nv[data-m]').forEach(function(a){var m=a.getAttribute('data-m').split(',');
 if(m.some(function(x){return x==='/'?/\\/(de|en)\\/(index\\.html)?$/.test(p):p.indexOf(x)>=0;}))a.classList.add('cur');});
n.querySelectorAll('.dd>button').forEach(function(b){b.addEventListener('click',function(e){e.stopPropagation();var d=b.parentNode,o=d.classList.contains('open');n.querySelectorAll('.dd.open').forEach(function(x){x.classList.remove('open');});if(!o)d.classList.add('open');});});
document.addEventListener('click',function(){n.querySelectorAll('.dd.open').forEach(function(x){x.classList.remove('open');});});})();</script>"""
def sitenav(lang, prefix):
    key = (lang, prefix)
    if key in _NAVCACHE: return _NAVCACHE[key]
    import gen_static as gs
    de = lang == 'de'; P = prefix
    def dd(label, match, items, head=None):
        li = ''.join(f'<a href="{P}{h}">{esc(t)}</a>' for t, h in ([head] if head else []) + items)
        return f'<div class="dd"><button type="button" class="nv" data-m="{match}">{label}<i></i></button><div class="ddm">{li}</div></div>'
    vl = [(f'{"VL" if de else "L"} {i+1} · {gs.vl_title(i, lang)}', f'folien/vl{i+1:02d}.html') for i in range(14)]
    sk = [(f'{i+1}. {gs.vl_title(i, lang)}', f'skript/vl{i+1:02d}.html') for i in range(14)]
    ub = [(f'{"Blatt" if de else "Sheet"} {k} · {gs.ueb_title(k, lang)}', f'uebungen/uebung-{k:02d}.html') for k in range(1, 11)] + [('Allgemeine Hinweise' if de else 'General notes', 'uebungen/hinweise.html')]
    lp = [(f'{"Lernpfad" if de else "Path"} {k} · {gs.ueb_title(k, lang)}', f'lernpfade/pfad-{k:02d}.html') for k in range(1, 11)]
    tu = [(t, f'tutorials/{n}.html') for n, t in _tut_titles(lang)]
    L = (dict(brand='Datenmanagement', start='Start', vl='Vorlesung', sk='Lernskript', pr='Praktikum', lp='Lernpfade', tu='Tutorials', plan='Ablaufplan', dl='Downloads', tutor='KI-Tutor', other='EN', aria='Navigation',
              h_sk=('Übersicht', 'skript/index.html'), h_pr=('Überblick', 'praktikum/index.html'), h_lp=('Überblick', 'lernpfade/index.html'), h_tu=('Übersicht', 'tutorials/index.html'), h_vl=('Alle Vorlesungen', 'index.html#vorlesungen')) if de else
         dict(brand='Data Management', start='Start', vl='Lectures', sk='Lecture notes', pr='Lab', lp='Learning paths', tu='Tutorials', plan='Schedule', dl='Downloads', tutor='AI tutor', other='DE', aria='Site navigation',
              h_sk=('Overview', 'skript/index.html'), h_pr=('Overview', 'praktikum/index.html'), h_lp=('Overview', 'lernpfade/index.html'), h_tu=('Overview', 'tutorials/index.html'), h_vl=('All lectures', 'index.html#vorlesungen')))
    other = f'{P}../{"en" if de else "de"}/index.html'
    h = (f'<nav class="appnav" aria-label="{L["aria"]}"><div class="appnav-in"><a class="brand" href="{P}index.html">{L["brand"]}</a><div class="appnav-m">'
         f'<a class="nv" data-m="/" href="{P}index.html">{L["start"]}</a>'
         + dd(L['vl'], '/folien/', vl, L['h_vl']) + dd(L['sk'], '/skript/', sk, L['h_sk']) + dd(L['pr'], '/praktikum/,/uebungen/', ub, L['h_pr'])
         + dd(L['lp'], '/lernpfade/', lp, L['h_lp']) + dd(L['tu'], '/tutorials/', tu, L['h_tu'])
         + f'<a class="nv" data-m="/plan.html" href="{P}plan.html">{L["plan"]}</a><a class="nv" data-m="/downloads.html" href="{P}downloads.html">{L["dl"]}</a></div>'
         f'<a class="lang" href="{other}">{L["other"]}</a><a class="tutor-pill" href="{P}tutor.html">🎓 {L["tutor"]}</a></div></nav>{NAVJS}\n')
    _NAVCACHE[key] = h
    return h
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
        open='▶ Öffnen' if de else '▶ Open', read='Lesen' if de else 'Read', sheet='Blatt' if de else 'Sheet', l_lp='Lernpfad' if de else 'Learning path')
    cards = []
    for i in range(14):
        n, heads = vl_info(i, lang)
        ex = EXVL[i + 1]
        if ex: tag = ' / '.join(f'{"Übung" if de else "Exercise"} {k}: {gs.ueb_title(k, lang)}' for k in ex)
        else: tag = ('Gruppenbildung, Umgebung einrichten' if de else 'Form groups, set up environment') if i == 0 else ('Prüfungsvorbereitung' if de else 'Exam preparation')
        exl = ''.join(f'<a class="btn" href="uebungen/uebung-{k:02d}.html">{T["sheet"]} {k}</a>' for k in ex) if ex else '<span style="color:var(--grau)">–</span>'
        lpl = (f'<div class="lbl">{T["l_lp"]}</div><div class="lnk">' + ''.join(f'<a class="btn" href="lernpfade/pfad-{k:02d}.html">🧭 {k}</a>' for k in ex) + '</div>') if ex else ''
        cards.append(f'''<article class="card" id="vl{i+1}">
<div class="ch"><div class="ico">{ICONS[i]}</div><div><div class="kap">{T["lec"]} {i+1} · {T["wk"]} {i+1}</div><h2>{esc(gs.vl_title(i, lang))}</h2></div></div>
<p>{esc(heads)}</p>
<div class="tags"><span>{n} {T["sl"]}</span><span>{esc(tag)}</span></div>
<div class="links"><div class="lbl">{T["l_sl"]}</div><div class="lnk"><a class="btn pri" href="folien/vl{i+1:02d}.html">{T["open"]}</a></div>
<div class="lbl">{T["l_sk"]}</div><div class="lnk"><a class="btn" href="skript/vl{i+1:02d}.html">{T["read"]}</a></div>
<div class="lbl">{T["l_dl"]}</div><div class="lnk"><a class="btn" href="folien/downloads/vl{i+1:02d}.pdf" download="vl{i+1:02d}.pdf">⬇ PDF</a></div>
<div class="lbl">{T["l_ex"]}</div><div class="lnk">{exl}</div>{lpl}</div>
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
    from lp_data import LP as _LP
    ntu = len(os.listdir(f'{ROOT}/content/tutorials/{lang}'))
    nmod = sum(len(v) for v in _LP.values())
    AR = ([('📖', 'Lernskript', '14 zusammenhängende Kapitel zum Nachlesen, mit Merksätzen und Kontrollfragen.', 'skript/index.html', 'Kapitel lesen'),
           ('🧪', 'Praktikum', '10 Übungsblätter in Zweiergruppen mit Aufgaben, Abgabe und Terminplan.', 'praktikum/index.html', 'Zum Praktikum'),
           ('🧭', 'Lernpfade', f'{nmod} Mikroaufgaben in 10 Pfaden als Vorbereitung auf die Blätter, freiwillig.', 'lernpfade/index.html', 'Pfade ansehen'),
           ('📘', 'Tutorials', f'{ntu} Anleitungen: Umgebung, Docker Compose, SQL, PostGIS und Python-Bibliotheken.', 'tutorials/index.html', 'Tutorials öffnen')] if de else
          [('📖', 'Lecture notes', '14 connected chapters for reading, with key points and check questions.', 'skript/index.html', 'Read chapters'),
           ('🧪', 'Lab', '10 exercise sheets in groups of two with tasks, submission and schedule.', 'praktikum/index.html', 'Go to the lab'),
           ('🧭', 'Learning paths', f'{nmod} micro tasks in 10 paths to prepare for the sheets, optional.', 'lernpfade/index.html', 'View paths'),
           ('📘', 'Tutorials', f'{ntu} guides: environment, Docker Compose, SQL, PostGIS and Python libraries.', 'tutorials/index.html', 'Open tutorials')])
    areas_h = 'Vier Bereiche' if de else 'Four areas'
    areas_html = ''.join(f'<a class="area" href="{h}"><span class="ai">{i}</span><b>{esc(t)}</b><span>{esc(d)}</span><em>{esc(b)} →</em></a>' for i, t, d, h, b in AR)
    lpr = '\n'.join(f'<tr><td><strong>{"Lernpfad" if de else "Path"} {k}</strong></td><td>{esc(gs.ueb_title(k, lang))}</td><td>{len(_LP[k])} {"Module" if de else "modules"} · {sum(m[1] for m in _LP[k])} min</td><td><a class="btn" href="lernpfade/pfad-{k:02d}.html">{"Öffnen" if de else "Open"}</a><a class="btn" href="uebungen/uebung-{k:02d}.html">{"Blatt" if de else "Sheet"} {k}</a></td></tr>' for k in range(1, 11))
    lp_h = 'Lernpfade' if de else 'Learning paths'
    lp_hint = 'Freiwillige Mikroaufgaben zu jedem Übungsblatt. Der Fortschritt bleibt nur in Ihrem Browser gespeichert.' if de else 'Optional micro tasks for every exercise sheet. Progress is stored only in your browser.'
    secnav = ([('Bereiche', '#bereiche'), ('Vorlesungen', '#vorlesungen'), ('Übungsblätter', '#uebungen'), ('Lernpfade', '#lernpfade'), ('Hilfe', '#hilfe')] if de else
              [('Areas', '#bereiche'), ('Lectures', '#vorlesungen'), ('Exercise sheets', '#uebungen'), ('Learning paths', '#lernpfade'), ('Help', '#hilfe')])
    secnav_html = '<div class="secnav">' + ''.join(f'<a href="{h}">{t}</a>' for t, h in secnav) + '</div>'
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
{sitenav(lang, '')}
<header class="hero"><div class="wrap">
<div class="top"><a class="logo" href="https://www.hs-osnabrueck.de/"><img src="../assets/hs-logo.png" alt="Hochschule Osnabrück"></a></div>
<p class="eyebrow">{T["mod"]}</p>
<h1>{T["title"]}</h1>
<p class="lead">{T["lead"]}</p>
<div class="badges">{''.join(f'<span>{esc(b)}</span>' for b in T["badges"])}</div>
<p><a class="btn hero-btn" href="plan.html">{T["plan"]}</a> <a class="btn hero-btn alt" href="tutor.html">{T["tutor"]}</a> <a class="btn hero-btn alt" href="downloads.html">💾 Downloads</a></p>
</div></header>
<main class="wrap" style="padding-top:14px">
{secnav_html}
<section class="areas" id="bereiche"><h3>{areas_h}</h3><div class="areagrid">{areas_html}</div></section>
<section class="grid" id="vorlesungen">
{chr(10).join(cards)}
</section>
<section class="uebs" id="uebungen"><h3>{ue_h}</h3><p class="uhint">{ue_hint}</p>
<table><thead><tr>{''.join(f'<th>{x}</th>' for x in th)}</tr></thead><tbody>
{chr(10).join(rows)}
</tbody></table></section>
<section class="uebs" id="lernpfade"><h3>{lp_h}</h3><p class="uhint">{lp_hint}</p>
<table><tbody>
{lpr}
</tbody></table></section>
<section class="howto" id="hilfe"><h3>{how_h}</h3><div class="how">{how}</div></section>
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
              sitenav(lang, '' if depth == 1 else '../') + f'<div class="hs-topbar"><a class="hs-brand" href="https://www.hs-osnabrueck.de/"><img src="{up}assets/hs-logo.png" alt="Hochschule Osnabrück"></a>'
              f'</div>\n')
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
