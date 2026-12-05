import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
SL = json.load(open(os.path.join(HERE, 'slides.json')))
KEYS = list(SL.keys())

def is_code_like(s): return False

def walk_strings(sl):
    """yield translatable strings of one slide in a stable order"""
    yield sl['title']
    for it in sl['items']:
        if it['t'] == 'text':
            for p in it['v']:
                for part in p.split('\n'): yield part
        elif it['t'] == 'table':
            for r in it['v']:
                for c in r: yield c
        elif it['t'] == 'chart':
            for c in it['cats']: yield str(c)
            for n in it['ser']: yield n
    yield sl['notes']

def translatable(s):
    s = s.strip()
    return bool(s) and bool(re.search(r'[A-Za-zÄÖÜäöüß]{2,}', s))

def load_tr():
    tr = {}
    d = os.path.join(HERE, '..', 'i18n')
    for f in sorted(os.listdir(d)):
        if f.endswith('.json') and not f.startswith('_'): tr.update(json.load(open(os.path.join(d, f))))
    return tr
