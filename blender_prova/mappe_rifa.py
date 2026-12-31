
import sys,glob,os,json
LZ,*RR=sys.argv[1:]; sys.argv=['giri.py',LZ,'niente']; exec(compile(open('/home/claude/corso/blender_prova/giri.py').read(),'giri.py','exec'),globals()); import json,cv2,numpy as np
FOT='/home/claude/corso/blender_prova/fot/'
for nome in RR:
    D=FOT+nome+'/'; J=json.load(open(D+'nomi.json')); F=sorted(int(os.path.basename(f)[1:5]) for f in glob.glob(D+'m[0-9]*.png'))
    if not F: print(nome,'senza mappe'); continue
    pulisci(); d=R[nome](); motore_clip(W,H,1); via=d.get('via_mappa',('schiuma','schiuma_getto','bolla_aria','getto','getto_b','goccia')); N_=list(J['nomi']); d['anim'](F[0]*PASSO); vivi={o['nome'] for o in bpy.data.objects if o.get('nome')}|{z[4] for M_ in globals().get('MURIT',{}).values() for z in getattr(M_,'Z',[])}
    N_+=sorted(vivi-set(N_)); os.makedirs('/tmp/mr',exist_ok=True); n=0
    for f in F:
        d['anim'](f*PASSO); bpy.context.view_layer.update(); A=maschera_di(N_,'/tmp/mr/',f,via); cv2.imwrite(D+f'm{f:04d}.png',A); n+=1
    J['nomi']=N_; json.dump(J,open(D+'nomi.json','w')); q={N_[v-1]:int((A==v).sum()) for v in np.unique(A) if 0<v<=len(N_)}; print(nome,n,'mappe',q,flush=True)
