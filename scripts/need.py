# list strings of one VL that still need translation -> writes i18n/_todo_VLxx.json (list of German strings)
import sys, json
from common import *
tr = load_tr()
k = KEYS[int(sys.argv[1]) - 1]
seen = []
for sl in SL[k]:
    for s in walk_strings(sl):
        if translatable(s) and s not in tr and s not in seen: seen.append(s)
json.dump(seen, open(f'_todo.json', 'w'), ensure_ascii=False, indent=0)
print(k, len(seen), sum(map(len, seen)))
