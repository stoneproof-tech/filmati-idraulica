
import sys,glob,os,json,subprocess
if len(sys.argv)<2:
    F='/home/claude/corso/blender_prova/fot/'; S={}
    for L in os.environ['LEZ'].split(','):
        t=open(f'/home/claude/corso/nuovo/lezioni/{L}/dati.js').read(); i=t.index('"pezzi"'); j=t.index('[',i); P,_=json.JSONDecoder().raw_decode(t[j:])
        for p in P:
            for i in ([p['i']] if p['t']=='V' else [p['al']]):
                d=F+p['img']+'/'
                if isinstance(i,(int,float)) and os.path.exists(d+'nomi.json') and int(i)%6 and not os.path.exists(d+f'm{int(i):04d}.png') and json.load(open(d+'nomi.json')).get('v2'): S.setdefault(p['img'],set()).add(int(i))
    G={}
    for k,v in S.items(): G.setdefault(k[:3].upper(),[]).append(k+':'+','.join(map(str,sorted(v))))
    print(sum(len(v) for v in S.values()),'mappe in',len(S),'riprese',flush=True)
    for L,A in G.items():
        for a in A: r=subprocess.run([sys.executable,__file__,L,a],capture_output=True,text=True); print(L,a,'OK' if r.returncode==0 else 'ERRORE '+r.stderr[-300:],flush=True)
    sys.exit()
LZ,*RR=sys.argv[1:]; sys.argv=['giri.py',LZ,'niente']; exec(compile(open('/home/claude/corso/blender_prova/giri.py').read(),'giri.py','exec'),globals()); import json
for z in RR:
    nome,fs=z.split(':'); D='/home/claude/corso/blender_prova/fot/'+nome+'/'; J=json.load(open(D+'nomi.json')); pulisci(); d=R[nome](); motore_clip(W,H,1); ids=J['nomi']; via=d.get('via_mappa',('schiuma','schiuma_getto','bolla_aria','getto','getto_b','goccia'))
    for f in map(int,fs.split(',')): d['anim'](f*PASSO); bpy.context.view_layer.update(); maschera_di(ids,D,f,via)
