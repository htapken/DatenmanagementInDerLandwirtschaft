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
def items_md(sl, lang, slides):
    out = []; run = []
    def flush():
        if run: out.append('\n'.join('- ' + x for x in run)); run.clear()
    for it in sl['items']:
        if it['t'] != 'text': flush()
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
            rows = [[''] + list(it['ser'].keys())]
            for i, c in enumerate(it['cats']): rows.append([str(c)] + [f"{v:g}" if v is not None else '' for v in [s[i] for s in it['ser'].values()]])
            out.append(table_md(rows, lang))
    flush()
    return out
def vl_meta(i, lang):
    k = KEYS[i]; sl = SL[k]
    title = t(sl[0]['title'], lang).split('\n')[-1]
    title = re.sub(r'^(VL|L)\s*\d+:\s*', '', title)
    return k, sl, title
def slug(i): return f'vl{i+1:02d}'
def write(path, s):
    s = s.replace('**Date**\n\nPosition and orientation of the ellipsoid', '**Datum** (geodetic datum)\n\nPosition and orientation of the ellipsoid')
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, 'w').write(s)
def build_vl(i, lang):
    k, sl, title = vl_meta(i, lang); c = L[lang]
    sub = ''
    first = sl[0]
    texts = [x for it in first['items'] for x in (it['v'] if it['t'] == 'text' else [])]
    sub = ''
    num = i + 1
    # ---------- slides
    mod = 'Datenmanagement in der Landwirtschaft' if lang == 'de' else 'Data Management in Agriculture'
    sub = f'{c["vl"]} {num} · Modul {mod}' if lang == 'de' else f'{c["vl"]} {num} · Module {mod}'
    foot = ('Prof. Dr. Heiko Tapken · [📖 Lernskript](../skript/%s.html) · [Übersicht](../index.html)' if lang == 'de' else 'Prof. Dr. Heiko Tapken · [📖 Lecture notes](../skript/%s.html) · [Overview](../index.html)') % slug(i)
    s = [f'---\ntitle: "{title.replace(chr(34), chr(39))}"\nsubtitle: "{sub}"\nauthor: "Prof. Dr. Heiko Tapken · Hochschule Osnabrück · Fakultät IuI"\nlang: {lang}\nformat:\n  revealjs:\n    theme: [default, ../../assets/slides.scss]\n    width: 1280\n    height: 720\n    margin: 0\n    slide-number: c\n    footer: "{foot}"\n    scrollable: true\n    toc: false\n    code-line-numbers: false\n    link-external-newwindow: true\n  pptx:\n    reference-doc: ../../assets/hs-template.pptx\n    slide-level: 2\n---\n']
    skr = [f'---\ntitle: "{c["vl"]} {num}: {title.replace(chr(34), chr(39))}"\nlang: {lang}\n---\n',
           f'::: {{.callout-tip appearance="minimal"}}\n[{c["folien"]} (Reveal.js)](../folien/{slug(i)}.html){{.btn .btn-outline-primary .btn-sm}} [PPTX](../folien/{slug(i)}.pptx){{.btn .btn-outline-primary .btn-sm}} [PDF](../folien/downloads/{slug(i)}.pdf){{.btn .btn-outline-primary .btn-sm}}\n:::\n']
    for sl_ in sl[1:]:
        lay = sl_['layout']; ttl = t(sl_['title'], lang).replace('\n', ' ')
        body = items_md(sl_, lang, sl)
        notes = tl(sl_['notes'], lang) if sl_['notes'] else ''
        if lay == 'Abschnittsüberschrift':
            s.append(f'\n# {ttl}\n')
            if notes: s.append(f'::: notes\n{notes}\n:::\n')
            skr.append(f'\n## {ttl}\n')
            if notes: skr.append(notes + '\n')
            continue
        if not ttl.strip(): ttl = '·'
        s.append(f'\n## {ttl}\n')
        for b in body: s.append(b + '\n')
        if notes: s.append(f'::: notes\n{notes}\n:::\n')
        skr.append(f'\n### {ttl}\n')
        for b in body: skr.append(b + '\n')
        if notes: skr.append(f'*{notes}*\n' if False else notes + '\n')
    write(f'{ROOT}/{lang}/folien/{slug(i)}.qmd', '\n'.join(s))
    write(f'{ROOT}/{lang}/skript/{slug(i)}.qmd', '\n'.join(skr))
if __name__ == '__main__':
    for lang in sys.argv[1:] or ['de']:
        for i in range(14): build_vl(i, lang)
