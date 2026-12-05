import sys,json,re
todo=json.load(open('_todo.json')); d={}
for l in sys.stdin.read().split('\n'):
    m=re.match(r'(\d+) (.*)$',l)
    if m: d[int(m.group(1))]=m.group(2).replace(' ⏎ ','\n')
miss=[i for i in range(len(todo)) if i not in d]
bad=[i for i in d if i>=len(todo)]
if bad: print('BAD',bad); sys.exit(1)
out={todo[i]:d[i] for i in d}
json.dump(out,open(f'../i18n/{sys.argv[1]}.json','w'),ensure_ascii=False,indent=0)
print('ok',len(out),'fehlend (bleiben/auto):',len(miss),[todo[i][:25] for i in miss][:12])
