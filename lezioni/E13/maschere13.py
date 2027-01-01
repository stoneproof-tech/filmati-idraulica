# le zone cliccabili del filmato del sifone: SOLI=… NOME=s13_masc python3 giri.py E13 esegui …/maschere13.py
exec(compile(open('/home/claude/corso/lezioni/E13/mh13.py').read(),'mh13.py','exec'),_U4); R['e13_mh']=_U4['R']['e13_mh']; avvolgi_vero(R,'E13')
import time
exec(open('/home/claude/corso/blender_prova/maschera.py').read()) if 'maschera_di' not in globals() else None
S_=[int(x) for x in os.environ['SOLI'].split(',')]; D_=OUT+os.environ['NOME']+'/'; os.makedirs(D_,exist_ok=True); pulisci(); d=prendi('e13_mh'); motore_clip(320,180,1); t0=time.time()
d['anim'](S_[0]); ids=sorted({str(o['nome']) for o in bpy.data.objects if o.get('nome')}|{'guanto','manica','braccio'})
NOMI_={'mh_guanto':'guanto','mh_orlo':'guanto','mh_fodera':'guanto','mh_braccio':'braccio','mh_peli':'braccio','mh_manica':'manica'}
json.dump(ids,open(D_+'nomi.json','w')); print(ids,flush=True)
for k in S_:
    if os.path.exists(D_+f'm{k:04d}.png'): continue
    d['anim'](k)
    for o in bpy.data.objects:
        q=NOMI_.get(o.name.split('.')[0]); 
        if q: o['nome']=q
    Dt=D_+f'p{os.getpid()}_'; A=maschera_di(ids,Dt,k); os.replace(Dt+f'm{k:04d}.png',D_+f'm{k:04d}.png'); print('MASCHERA',k,round(time.time()-t0),{ids[v-1]:int(n) for v,n in zip(*np.unique(A,return_counts=True)) if v},flush=True)
