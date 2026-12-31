
import json,sys
for f in sys.argv[1:]:
    s=json.load(open(f'/home/claude/corso/app/scenari/{f}.json')); print('=====',f,s.get('titolo'),'|',s.get('sottotitolo')); print('ATT',s.get('attenzione')); print('VAR',{k:list(v.get('opzioni',{})) for k,v in (s.get('varianti') or {}).items()})
    for i,p in enumerate(s['passi']):
        if isinstance(p,str): print('#',p); continue
        if not p: continue
        r=f"{i} {p.get('a')} {p.get('su','')} | {p.get('t','')} | {p.get('x','') or p.get('d','')}"
        for k,n in (('p','PERCHÉ'),('e','ERRORE'),('k','NOTA'),('con','CON')):
            if p.get(k): r+=f" | {n}: {p[k]}"
        if p.get('op'): r+=' | OP: '+' / '.join(o if isinstance(o,str) else o.get('testo','')+('*' if o.get('giusta') or o.get('giusta_se') else '')+' → '+o.get('spiega','') for o in p['op'])
        print(r[:900])
    F=s.get('finale') or {}; print('ERRORI',F.get('errori')); print('TEMPO',F.get('tempo'),'PREZZO',F.get('prezzo'),'CUR',F.get('curiosita')); print('COLL',s.get('collaudo')); print('MAT',[(m['nome'],m.get('scegli'),m.get('prezzo')) for m in s.get('materiali') or []])
