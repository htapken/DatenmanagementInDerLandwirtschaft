import sys,json
from common import *
tr=load_tr(); k=KEYS[int(sys.argv[1])-1]; seen=[]
for sl in SL[k]:
    for s in walk_strings(sl):
        if translatable(s) and s not in tr and s not in seen: seen.append(s)
json.dump(seen,open('_todo.json','w'),ensure_ascii=False)
for i,s in enumerate(seen): print(i,s.replace('\n',' ⏎ '))
