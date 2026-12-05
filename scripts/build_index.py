"""Erzeugt den Suchindex für den AI-Tutor (assets/tutor-index-{de,en}.json).
Quellen: Folien/Notizen (slides.json + Übersetzung) und die öffentlichen Aufgabenblätter.
Lösungen werden NIE aufgenommen."""
import json, os, re, glob, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen
from common import *

def build(lang):
    chunks = []
    for i, k in enumerate(KEYS):
        vtitle = gen.t(SL[k][0]['title'].split('\n')[-1], lang)
        vtitle = re.sub(r'^(VL|L)\s*\d+:\s*', '', vtitle)
        for sl in SL[k][1:]:
            parts = items_text(sl, lang)
            notes = gen.tl(sl['notes'], lang) if sl['notes'] else ''
            import re as _re
            notes = _re.split(r'(M\u00f6gliche L\u00f6sung|L\u00f6sung:|Antworten:|Possible solution|Solution:|Answers:)', notes)[0]  # keep solutions out of the tutor
            text = (parts + ' ' + notes).strip()
            if len(text) < 40: continue
            chunks.append({'id': f'vl{i+1:02d}-{sl["n"]}', 'src': f'{gen.L[lang]["vl"]} {i+1}: {vtitle}',
                           'title': gen.t(sl['title'], lang), 'text': text[:1800],
                           'url': f'{lang}/skript/vl{i+1:02d}.html'})
    ex = os.path.join(ROOT, lang, 'uebungen')
    for f in sorted(glob.glob(ex + '/uebung-*.qmd')):
        txt = open(f).read()
        txt = re.sub(r'^---.*?---', '', txt, flags=re.S).strip()
        m = re.search(r'title:\s*"?(.+?)"?\n', open(f).read())
        chunks.append({'id': os.path.basename(f), 'src': 'Übung' if lang == 'de' else 'Exercise',
                       'title': m.group(1) if m else os.path.basename(f), 'text': txt[:2500],
                       'url': f'{lang}/uebungen/{os.path.basename(f)[:-4]}.html'})
    json.dump(chunks, open(os.path.join(ROOT, 'assets', f'tutor-index-{lang}.json'), 'w'), ensure_ascii=False)
    print(lang, len(chunks), 'Chunks')

ROOT = os.path.join(HERE, '..')
def items_text(sl, lang):
    out = []
    for it in sl['items']:
        if it['t'] == 'text': out += [gen.t(p, lang) for q in it['v'] for p in q.split('\n')]
        elif it['t'] == 'table': out += [' | '.join(gen.t(c, lang) for c in r) for r in it['v']]
        elif it['t'] == 'code': out += [l for q in it['v'] for l in q.split('\n')]
    return ' '.join(out)

if __name__ == '__main__':
    for lang in ('de', 'en'): build(lang)
