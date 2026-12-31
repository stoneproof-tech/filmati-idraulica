
import sys,os,json,subprocess,importlib.util as u
F='/home/claude/corso/blender_prova/fot/'; R='/home/claude/corso/lezioni/'
for L in sys.argv[1:]:
    p=R+L+'/scaletta.py'; s=u.spec_from_file_location('s_'+L,p); m=u.module_from_spec(s); s.loader.exec_module(m); S={}
    for c,l in m.CAPITOLI:
        for x in l: S.setdefault(x['img'],set()).update([x['i']] if x['t']=='V' else [x['a'],x['b']])
    for w in m.GIOCO['viste']+m.GIOCO['passi']:
        if w.get('img'): S.setdefault(w['img'],set()).add(w.get('i',w.get('im',0)))
    G={}
    for c,I in S.items():
        d=F+c+'/'
        if not os.path.exists(d+'nomi.json') or not (lambda q: isinstance(q,dict) and q.get('v2'))(json.load(open(d+'nomi.json'))): continue
        n=[i for i in sorted(I) if isinstance(i,int) and i%6 and not os.path.exists(d+f'm{i:04d}.png') and os.path.exists(d+f'{i:04d}.jpg')]
        if n: G[c]=n
    print(L,sum(map(len,G.values())),'mappe in',len(G),'riprese',flush=True)
    for c,n in G.items():
        k=c[:3].upper(); k=L if not os.path.isdir(R+k) else k
        for q in ([k] if k==L else [k,L]):
            r=subprocess.run([sys.executable,'/home/claude/corso/blender_prova/mappe_v.py',q,c+':'+','.join(map(str,n))],capture_output=True,text=True,cwd='/home/claude/corso/blender_prova')
            if r.returncode==0: break
        print(' ',c,n,'OK' if r.returncode==0 else 'ERRORE '+r.stderr[-200:].replace('\n',' '),flush=True)
