# le zone cliccabili delle due riprese di sopra (lavello): i due tappi e l'acqua che scende piano
import time
exec(open('/home/claude/corso/blender_prova/maschera.py').read()) if 'maschera_di' not in globals() else None
NOMI_={'mh_guanto':'guanto','mh_orlo':'guanto','mh_fodera':'guanto','mh_braccio':'braccio','mh_peli':'braccio','mh_manica':'manica'}
for quale in ('k1','tappi'):
    D_=OUT+'s13_m_'+quale+'/'; os.makedirs(D_,exist_ok=True); REG.clear(); pulisci()
    if quale=='tappi': exec(compile(open('/home/claude/corso/lezioni/E04/mani_mh.py').read(),'mani_mh.py','exec'),globals()); avvolgi_vero(R,'E04'); d=prendi('e04_tappi'); S_=(0,48,96,150,200,253)
    else: d=prendi('e04_k1'); S_=(0,25,50)
    motore_clip(320,180,1); f_=lambda k: k*PASSO if quale=='k1' else k
    d['anim'](f_(S_[0])); ids=sorted({str(o['nome']) for o in bpy.data.objects if o.get('nome')}|{'guanto','manica','braccio'}); json.dump(ids,open(D_+'nomi.json','w'))
    for k in S_:
        d['anim'](f_(k))
        for o in bpy.data.objects:
            q=NOMI_.get(o.name.split('.')[0])
            if q: o['nome']=q
        kk=k*2 if quale=='k1' else k; A=maschera_di(ids,D_,kk); print('MASCHERA',quale,k,{ids[v-1]:int(n) for v,n in zip(*np.unique(A,return_counts=True)) if v},flush=True)
