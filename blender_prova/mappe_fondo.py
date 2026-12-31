

import sys,glob,os,json
LZ,*RR=sys.argv[1:]; sys.argv=['giri.py',LZ,'niente']; exec(compile(open('/home/claude/corso/blender_prova/giri.py').read(),'giri.py','exec'),globals()); import json,cv2,numpy as np
FOT='/home/claude/corso/blender_prova/fot/'
def num(c): return sorted(int(os.path.basename(f)[1:5]) for f in glob.glob(FOT+c+'/m[0-9]*.png'))
for z in RR:
    nome,_,gem=z.partition('='); D=FOT+nome+'/'; J=json.load(open(D+'nomi.json')); F=num(nome)
    if not F: print(nome,'senza mappe'); continue
    vecchie={f:cv2.imread(D+f'm{f:04d}.png',0) for f in F}; pulisci(); d=R[nome](); motore_clip(W,H,1); via=d.get('via_mappa',('schiuma','schiuma_getto','bolla_aria','getto','getto_b','goccia')); G=np.full((180,320),-1,int); FO=np.zeros((180,320),bool)
    for f in sorted({F[0],F[len(F)//2],F[-1]}):
        try: d['anim'](f*PASSO)
        except FileNotFoundError as e: print('  (l’acqua calcolata non c’è più: per lo sfondo non serve)',flush=True)
        bpy.context.view_layer.update(); os.makedirs('/tmp/mf',exist_ok=True); A=maschera_di(J['nomi'],'/tmp/mf/',f,via); q=(A==0); FO|=q; k=q&(G<0); G[k]=vecchie[f][k]
    n=0
    def pulita(M): 
        b=(G>=0)&(M==G)&(M>0); M=M.copy(); M[b]=0; M[M>len(J['nomi'])]=0; return M,int(b.sum())
    for f in F:
        M,b=pulita(vecchie[f]); n+=b; cv2.imwrite(D+f'm{f:04d}.png',M)
    print(nome,'fondo',round(float(FO.mean()),3),'mappe',len(F),'tolti',n,flush=True)
    for g in [x for x in gem.split(',') if x]:
        nn=json.load(open(FOT+g+'/nomi.json'))['nomi']; t=0
        for f in num(g):
            M=cv2.imread(FOT+g+f'/m{f:04d}.png',0); b=(G>=0)&(M==G)&(M>0)&FO; M[b]=0; M[M>len(nn)]=0; t+=int(b.sum()); cv2.imwrite(FOT+g+f'/m{f:04d}.png',M)
        print('  gemella',g,'tolti',t,flush=True)
