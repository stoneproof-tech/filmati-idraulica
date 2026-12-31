


exec(compile(open('/home/claude/corso/lezioni/comuni/pezzi.py').read(),'pezzi.py','exec'),globals())
nome_=os.environ['PEZZO']; D_=f'/home/claude/corso/pezzi3d/{nome_}/'; os.makedirs(D_,exist_ok=True); NG=int(os.environ.get('GIRI','30')); NP=4; pulisci(); Q=PEZZI[nome_](); sfondo_studio(Q['pavimento'],Q['cam']); S=bpy.context.scene; PV=os.environ.get('PROVA'); w_,h_=(640,360) if PV else (1008,567) if nome_ in('sifone','sifone_cucina') else (896,504)
motore_clip(w_,h_,int(os.environ.get('CAMP','10' if PV else '12'))); C=S.cycles; C.denoising_quality='HIGH' if not PV else 'BALANCED'; bpy.context.view_layer.update(); P_=Q['parti']; B0={o:o.matrix_world.copy() for p in P_ for o in p['o']}; B0.update({o:o.matrix_world.copy() for o in Q['fermi']}); [setattr(o,'parent',None) for o in B0]; I0=W0.inverted(); Bc={o:I0@m for o,m in B0.items()}
CE=Matrix.Translation([-x for x in Q['centro']]); TC=Matrix.Translation((0,Q['centro'][1],0))
def stato(ap,ang):
    G=TC@Matrix.Rotation(math.radians(ang),4,'Y')@Q['base']@CE
    for p,a in zip(P_,ap):
        a_=a*a*(3-2*a); M=Matrix.Translation([x*a_ for x in p['via']]); g=p.get('gira')
        if g: c=Matrix.Translation(p.get('c') or Q['assi'][p['asse']]); M=M@c@Matrix.Rotation(g*2*math.pi*a_,4,p['asse'].upper())@c.inverted()
        for o in p['o']: o.matrix_world=W0@G@M@Bc[o]
    for o in Q['fermi']: o.matrix_world=W0@G@Bc[o]
def inquadra(u):
    c1,c2=Q['cam'],Q['cam2']; m_=lambda x,y: tuple(p+(q-p)*u for p,q in zip(x,y)); cam_cm(m_(c1[0],c2[0]),m_(c1[1],c2[1]),1/(1/c1[2]+(1/c2[2]-1/c1[2])*u),c1[3],m_(c1[4],c2[4])); r=riquadro(S,list(B0),0,(0,0,0,0)); return min(r[0]-.03,.97-r[1],r[2]-.05,.95-r[3])
def camera_(ap):
    if not Q.get('cam2'): return
    a,b=0.,1.
    if inquadra(0.)>=0: return
    for _ in range(8):
        c=(a+b)/2
        if inquadra(c)>=0: b=c
        else: a=c
    inquadra(b)
n_=len(P_); L=[(f'a{i:02d}',[0.]*n_,360.*i/NG) for i in range(NG)]+[(f'b{i:02d}',[1.]*n_,360.*i/NG) for i in range(NG)]+[(f'p{k:02d}_{q}',[1. if j<k-1 else (q/NP if j==k-1 else 0.) for j in range(n_)],0.) for k in range(1,n_+1) for q in range(1,NP+1) if not (k==n_ and q==NP)]
if PV: L=[x for x in L if x[0] in PV.split(',')]
TT=[o for o in B0]; ids=sorted({o['nome'] for o in bpy.data.objects if 'nome' in o}); json.dump(dict(nomi=ids,parti=[p['id'] for p in P_],fermo=Q['fermo'],ng=NG,np=NP,w=w_,h=h_),open(D_+'nomi.json','w')); K_=[]; LAR_=float(os.environ.get('LARGO_OMBRA','.10' if nome_=='sifone' else '.17'))
def scatto_(file,b=None):
    S.render.use_border=bool(b); S.render.use_crop_to_border=False
    if b: S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y=b
    S.render.filepath=file; bpy.ops.render.render(write_still=True); return cv2.imread(file)
RQ={}; SOLOR=bool(os.environ.get('RIQUADRI'))
if not PV and not SOLOR:
    if not os.path.exists(D_+'vuoto.png'): [setattr(o,'hide_render',True) for o in TT]; scatto_(D_+'vuoto.png'); [setattr(o,'hide_render',False) for o in TT]
    vuoto=cv2.imread(D_+'vuoto.png')
for nm,ap,ang in L:
    f=D_+nm+'.jpg'
    if not PV and not SOLOR and os.path.exists(f): continue
    t=time.time(); stato(ap,ang); bpy.context.view_layer.update()
    if nm[0]=='a': stato(ap,0.); camera_(ap); stato(ap,ang)
    elif nm[0]=='b': stato(ap,0.); camera_(ap); stato(ap,ang)
    else: camera_(ap)
    bpy.context.view_layer.update(); r=riquadro(S,TT,.02,(0,0,0,0)); b=(max(0,r[0]-LAR_),min(1,r[1]+(LAR_ if nome_=="sifone" else LAR_*1.3)),max(0,r[2]-.20),min(1,r[3]+.02))
    RQ[nm]=[round(float(q),5) for q in b]
    if SOLOR: continue
    z=scatto_(D_+'t.png',b)
    if PV: cv2.putText(z,nm,(8,20),0,.6,(0,255,255),2); K_.append(z); print(nm,round(time.time()-t,1),flush=True); continue
    x0,x1,y0,y1=int(b[0]*w_)+2,int(b[1]*w_)-2,int((1-b[3])*h_)+2,int((1-b[2])*h_)-2; g=sfuma(y1-y0,x1-x0,(x0>4,x1<w_-4,y0>4,y1<h_-4),26)[...,None]; o=vuoto.astype(np.float32).copy(); o[y0:y1,x0:x1]=o[y0:y1,x0:x1]*(1-g)+z[y0:y1,x0:x1].astype(np.float32)*g; cv2.imwrite(D_+'t.jpg',np.clip(o+.5,0,255).astype(np.uint8),[1,95]); os.replace(D_+'t.jpg',f)
    if nm[0]!='p' or nm.endswith(f'_{NP}'): A=maschera_di(ids,D_,0,()); cv2.imwrite(D_+'m_'+nm+'.png',A)
    print(nm,round(time.time()-t,1),flush=True)
if SOLOR: json.dump(RQ,open(D_+'riq.json','w'))
if PV:
    while len(K_)%2: K_.append(K_[0]*0)
    cv2.imwrite('/tmp/gp.jpg',np.vstack([np.hstack(K_[i:i+2]) for i in range(0,len(K_),2)]),[1,90])
print('PEZZO',nome_,'finito',flush=True)
