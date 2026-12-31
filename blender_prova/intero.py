import re


TOLTI,CAMB,NUOVI,APERTI=[],[],[],[]
def _avv(nome):
    f=globals()[nome]
    def g_(*a,**k):
        prima={o:o.hide_render for o in bpy.data.objects}; slot={(o,i):(s.link,s.material) for o in prima if o.type=='MESH' for i,s in enumerate(o.material_slots)}; r=f(*a,**k)
        for o,h in prima.items():
            if o.hide_render and not h and not (k.get('fondello') is False and o.get('nome') in('sifone.fondello','sifone.acqua')): TOLTI.append(o)
        for (o,i),(l,m) in slot.items():
            if o.material_slots[i].material is not m: CAMB.append((o,i,l,m))
        NUOVI.extend(o for o in bpy.data.objects if o not in prima and o.type in('MESH','CURVE'))
        if nome=='apri_muro': APERTI.append(a[0])
        return r
    return g_

PIANI,MURI=[],[]
if 'Piano' in globals():
    _pi=Piano.__init__
    def _pi2(s,*a,**k): _pi(s,*a,**k); PIANI.append(s)
    Piano.__init__=_pi2
if 'MuroT' in globals():
    _mu=MuroT.__init__
    def _mu2(s,*a,**k): _mu(s,*a,**k); MURI.append(s)
    MuroT.__init__=_mu2
def specchia_():
    n=0; bpy.context.view_layer.update()
    for o in list(bpy.data.objects):
        if o.type!='MESH' or o.hide_render or len(o.data.vertices)<8 or o.get('nome') in('stanza','muro','cielo'): continue
        A_=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',A_); M=np.array(o.matrix_world); B_=A_.reshape(-1,3)@M[:3,:3].T+M[:3,3]
        for P in PIANI:
            u,v,d=P.dentro(B_)
            if -.07<d.min()<.07 and d.max()>.15:
                nn=P.asse(P.d).normalized(); p0=Vector(tuple(P(0,0,0))); R_=Matrix.Identity(4)
                for i in range(3):
                    for j in range(3): R_[i][j]-=2*nn[i]*nn[j]
                q=o.copy(); q.parent=None; bpy.context.scene.collection.objects.link(q); q.matrix_world=Matrix.Translation(p0)@R_@Matrix.Translation(-p0)@o.matrix_world; n+=1; break
    return n
for _n in ('taglia_a_meta','sifone_taglio','wc_taglio','apri_muro','apri_fronte'):
    if _n in globals(): globals()[_n]=_avv(_n)
class _Nulla:
    def __init__(s,o): s.__dict__['o']=o
    def __call__(s,*a,**k): return s
    def __getattr__(s,n):
        if n.startswith('__'): raise AttributeError(n)
        return s
    def __iter__(s): return iter(())
    def __float__(s): return 0.
    def __bool__(s): return False
class _Finta:
    def __init__(s,*a,**k): s.__dict__['o']=bpy.data.objects.new('vuoto',bpy.data.meshes.new('v')); bpy.context.scene.collection.objects.link(s.o); s.o['nome']='acqua'; s.o.hide_render=True
    def __getattr__(s,n):
        if n.startswith('__'): raise AttributeError(n)
        return _Nulla(s.o)
if 'AcquaT' in globals(): AcquaT=_Finta
FX.AcquaF=_Finta
def segna_vista(n,v):
    import fcntl; f='/home/claude/corso/coda/viste.json'; q=open(f+'.lucchetto','w'); fcntl.flock(q,fcntl.LOCK_EX); X=json.load(open(f)) if os.path.exists(f) else {}; X[n]=v; json.dump(X,open(f+'_','w'),indent=0); os.replace(f+'_',f); q.close()
def piatta_(d):
    try: m=d.get('mobili'); L0=(m(0) if callable(m) else m) or []; return all(piatto1(o) for o in L0) and set(analisi(d)[1])<={'muro'} and tutta_piatta(d,max(1,math.ceil(d['n']/PASSO)))
    except Exception as e: return False
TAGLI_=set(open('/home/claude/corso/coda/tagli.txt').read().split())
VERO_=set(re.findall(r"'(\w+)':\('",(lambda q: q[q.index('VERO={'):].split('\n')[0] if 'VERO={' in q else '')(open(f'/home/claude/corso/lezioni/{LEZ}/scaletta.py').read()))) if os.path.exists(f'/home/claude/corso/lezioni/{LEZ}/scaletta.py') else set()
nomi_=[x for x in os.environ.get('INTERI','').split(',') if x] or [k for k in R if k.startswith(LEZ.lower()+'_')]
for n_ in nomi_:
    D_=OUT+n_+'/'
    if not os.path.exists(D_+'0000.jpg'): continue
    if n_ in VERO_: segna_vista(n_,'taglio'); continue
    if os.path.exists(D_+'intero.jpg') and not os.environ.get('RIFAI') and os.path.getmtime(D_+'intero.jpg')>=os.path.getmtime(D_+'0000.jpg'): segna_vista(n_,'taglio'); continue
    TOLTI.clear(); CAMB.clear(); NUOVI.clear(); APERTI.clear(); PIANI.clear(); MURI.clear(); pulisci()
    try: d=prendi(n_,True)
    except Exception as e: print(n_,'non si apre',repr(e)[:200]); continue
    if not (TOLTI or CAMB or APERTI) and PIANI and n_ not in TAGLI_ and not piatta_(d): print(n_,'usa un piano di taglio: se è una vista tagliata, scriverla in coda/tagli.txt',flush=True)
    if not (TOLTI or CAMB or APERTI) and PIANI and n_ in TAGLI_:
        if MURI: segna_vista(n_,'taglio'); print(n_,'il muro è tagliato: serve VERO nella scaletta',flush=True); continue
        S=bpy.context.scene; motore_clip(W,H,d['camp']); C=S.cycles; d['anim'](0); m_=specchia_()
        if m_:
            segna_vista(n_,'taglio')
            if d.get('esposizione'): S.view_settings.exposure=d['esposizione']
            S.render.resolution_x,S.render.resolution_y=W,H; C.samples=min(18,d.get('lastra',20)); C.adaptive_threshold=.03; C.denoising_quality='HIGH'; C.denoising_prefilter='ACCURATE'; S.render.use_border=False; S.render.filepath=D_+'intero.png'; t=time.time(); bpy.ops.render.render(write_still=True); z=cv2.imread(D_+'intero.png'); os.remove(D_+'intero.png'); cv2.imwrite(D_+'intero.jpg',z,[1,95]); print(n_,'INTERO (metà rispecchiate:',m_,')',round(time.time()-t),'s',flush=True); continue
    if not (TOLTI or CAMB or APERTI): v_='disegno' if piatta_(d) else '3d'; segna_vista(n_,v_); print(n_,'non è una vista tagliata:',v_); continue
    segna_vista(n_,'taglio')
    S=bpy.context.scene; motore_clip(W,H,d['camp']); C=S.cycles; d['anim'](0)
    if d.get('esposizione'): S.view_settings.exposure=d['esposizione']
    for o in NUOVI: o.hide_render=True
    for o in APERTI: o.modifiers.remove(o.modifiers['buco'])
    for o in TOLTI: o.hide_render=False
    for o,i,l,m in CAMB: o.material_slots[i].link=l; o.material_slots[i].material=m
    if PIANI and n_ in TAGLI_: specchia_()
    S.render.resolution_x,S.render.resolution_y=W,H; C.samples=min(18,d.get('lastra',20)); C.adaptive_threshold=.03; C.denoising_quality='HIGH'; C.denoising_prefilter='ACCURATE'; S.render.use_border=False; S.render.filepath=D_+'intero.png'; t=time.time(); bpy.ops.render.render(write_still=True); z=cv2.imread(D_+'intero.png'); os.remove(D_+'intero.png'); cv2.imwrite(D_+'intero.jpg',z,[1,95]); print(n_,'INTERO fatto',round(time.time()-t),'s; pezzi rimessi',len(TOLTI),'materiali',len(CAMB),'tolti',len(NUOVI),flush=True)
