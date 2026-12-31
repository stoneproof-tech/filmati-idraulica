

import sys; from clip import *; from bpy_extras.object_utils import world_to_camera_view as wcv
REG=[]; FERMA=[False]; _i=Vasca.__init__; _p=Vasca.passo
def _ini(s,*a,**k): _i(s,*a,**k); REG.append(s)
def _pas(s,*a,**k):
    if not FERMA[0]: _p(s,*a,**k)
Vasca.__init__=_ini; Vasca.passo=_pas
def riquadro(S,L,mar,omb):
    bpy.context.view_layer.update(); X=[];Y=[]
    for o in L:
        if o.hide_render or o.type!='MESH': continue
        C=[wcv(S,S.camera,o.matrix_world@Vector(c)) for c in o.bound_box]
        if all(q.z>.05 for q in C): X+=[q.x for q in C]; Y+=[q.y for q in C]; continue
        if not hasattr(o,'data') or not getattr(o.data,'vertices',None): return [0,1,0,1]
        V=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',V); M=np.array(S.camera.matrix_world.inverted()@o.matrix_world); P=V.reshape(-1,3)@M[:3,:3].T+M[:3,3]; de=-P[:,2]; ok=de>.15
        if ok.any() and not ok.all() and len(o.data.edges):
            E=np.empty(len(o.data.edges)*2,np.int32); o.data.edges.foreach_get('vertices',E); E=E.reshape(-1,2); E=E[ok[E[:,0]]!=ok[E[:,1]]]; a,b=P[E[:,0]],P[E[:,1]]; t=((.15-de[E[:,0]])/(de[E[:,1]]-de[E[:,0]]))[:,None]; P=np.r_[P[ok],a+(b-a)*t]
        else: P=P[ok]
        if len(P): k=S.camera.data.lens/S.camera.data.sensor_width; X+=list(np.clip(.5+np.percentile(P[:,0]/-P[:,2]*k,(0,100)),-.2,1.2)); Y+=list(np.clip(.5+np.percentile(P[:,1]/-P[:,2]*k,(0,100))*S.render.resolution_x/S.render.resolution_y,-.2,1.2))
    if not X: return None
    return [max(0,min(X)-mar-omb[0]),min(1,max(X)+mar+omb[1]),max(0,min(Y)-mar*1.6-omb[2]),min(1,max(Y)+mar*1.6+omb[3])]
uni=lambda a,b: b if a is None else a if b is None else [min(a[0],b[0]),max(a[1],b[1]),min(a[2],b[2]),max(a[3],b[3])]
def inter(a,b):
    if a is None or b is None: return None
    r=[max(a[0],b[0]),min(a[1],b[1]),max(a[2],b[2]),min(a[3],b[3])]; return r if r[1]>r[0] and r[3]>r[2] else None
def coperto(a,b):
    i=inter(a,b); return 0. if i is None else (i[1]-i[0])*(i[3]-i[2])/max(1e-9,(a[1]-a[0])*(a[3]-a[2]))
mor=lambda d,a,b:(lambda u:u*u*(3-2*u))(np.clip((d-a)/(b-a),0,1))
def uguale(z,X,s=3.):
    gg=lambda q: cv2.cvtColor(q,cv2.COLOR_BGR2GRAY).astype(np.float32); b=lambda q: cv2.blur(q,(9,9)); zg,xg=gg(z),gg(X); zh,xh=zg-cv2.GaussianBlur(zg,(0,0),3),xg-cv2.GaussianBlur(xg,(0,0),3)
    dl=cv2.blur(cv2.absdiff(cv2.GaussianBlur(z,(0,0),3),cv2.GaussianBlur(X,(0,0),3)).max(2),(5,5)).astype(np.float32); ez,ex,cr=b(zh*zh),b(xh*xh),b(zh*xh); a=np.clip(cr/(ex+1.),.35,1.15); r=np.sqrt(np.maximum(0,ez-2*a*cr+a*a*ex)); c=cr/np.sqrt((ez+.5)*(ex+.5))
    t=np.sqrt(ex)*mor(c,.45,.7); return (1-mor(dl-.10*t,.7,2.2))*(1-mor(r-.35*t,.7,1.8))
def sfuma(h,w,L,k=30):
    g=np.ones((h,w),np.float32)
    for i in range(min(k,h//2,w//2)):
        a=(i+1)/(k+1); a=a*a*(3-2*a)
        if L[0]: g[:,i]=np.minimum(g[:,i],a)
        if L[1]: g[:,-1-i]=np.minimum(g[:,-1-i],a)
        if L[2]: g[i]=np.minimum(g[i],a)
        if L[3]: g[-1-i]=np.minimum(g[-1-i],a)
    return g
def prepara_mappe(nome,D,n):
    S=bpy.context.scene; C=S.cycles; ids=sorted({o['nome'] for o in bpy.data.objects if 'nome' in o}); json.dump({'nomi':ids,'n':n,'v2':1},open(D+'nomi.json','w')); mid=bpy.data.materials.new('id'); q=N(mid); q.n.remove(q.b); oi=q('ShaderNodeObjectInfo'); em=q('ShaderNodeEmission',{'Color':oi.outputs['Color']}); q.t.links.new(em.outputs[0],q.o.inputs[0]); return ids,mid
def firma(fn,visti=None):
    import hashlib,types; visti=visti if visti is not None else {}; g=globals()
    def cod(c):
        if id(c) in visti: return
        visti[id(c)]=1; P.append(repr((c.co_code,c.co_names,[k for k in c.co_consts if not isinstance(k,types.CodeType)])))
        for k in c.co_consts: isinstance(k,types.CodeType) and cod(k)
        for n_ in c.co_names:
            v=g.get(n_)
            if isinstance(v,types.FunctionType) and '/lezioni/' in v.__code__.co_filename or isinstance(v,types.FunctionType) and v.__code__.co_filename in('base.py','taglio.py'): cod(v.__code__)
            elif isinstance(v,(int,float,str,tuple,list)) and len(repr(v))<4000: P.append(n_+repr(v))
    P=[]; cod(fn.__code__); return hashlib.md5('|'.join(P).encode()).hexdigest()
def firma2(fn):
    import types; V={}; R_=[]
    def giro_(f):
        if id(f) in V or not isinstance(f,types.FunctionType): return
        V[id(f)]=1; R_.append(firma(f)); [giro_(c.cell_contents) for c in (f.__closure__ or ()) if c.cell_contents is not None]; giro_(getattr(f,'__wrapped__',None)); [giro_(x) for x in list(f.__defaults__ or ())+list((f.__kwdefaults__ or {}).values())]
    giro_(fn); return '+'.join(R_)
def fermi_di(nome,C_={}):
    import re,glob
    if not C_: C_['t']=''.join(open(q).read() for q in glob.glob('/home/claude/corso/lezioni/*/scaletta.py')+['/home/claude/corso/ventosa/scaletta.py'] if os.path.exists(q))
    r=set()
    for m in re.finditer(r"'"+nome+r"',(?:i=|im=)?(\d+)(?:,(\d+))?",C_['t']): r.update(int(x) for x in m.groups() if x)
    return r
exec(compile(open('/home/claude/corso/blender_prova/ricalco.py').read(),'ricalco.py','exec'),globals())
if os.environ.get('VERO'): exec(compile(open('/home/claude/corso/blender_prova/ombra.py').read(),'ombra.py','exec'),globals()); aggancia_ombra(); exec(compile(open('/home/claude/corso/blender_prova/tagli.py').read(),'tagli.py','exec'),globals())
exec(compile(open('/home/claude/corso/blender_prova/inmezzo.py').read(),'inmezzo.py','exec'),globals())
exec(compile(open('/home/claude/corso/blender_prova/fuori.py').read(),'fuori.py','exec'),globals())
exec(compile(open('/home/claude/corso/blender_prova/controprova.py').read(),'controprova.py','exec'),globals())
exec(compile(open('/home/claude/corso/blender_prova/schermo.py').read(),'schermo.py','exec'),globals())
def gira(nome,dove=None,ricalco=True):
    if 'Tagli_' in globals() and not dove:
        try: r=gira_(nome,dove,ricalco)
        except Tagli_ as e: r=gira_a_pezzi(nome,e.args[0])
    else: r=gira_(nome,dove,ricalco)
    if not dove and not os.environ.get('SENZA_MEZZI'):
        try: a,b=usati_di(nome); os.path.exists(OUT+nome+'/mezzi') or (in_mezzo(nome,a,b,130,subito=True),open(OUT+nome+'/mezzi','w').write('1'))
        except Exception as e: import traceback; print(nome,'in mezzo non riuscito:',traceback.format_exc()[-400:],flush=True)
    if not dove and os.environ.get('VERO') and not os.environ.get('SENZA_CONTROPROVA') and not os.path.exists(OUT+nome+'/controprova.json'):
        try: controprova(nome)
        except Exception as e: import traceback; print(nome,'controprova non riuscita:',traceback.format_exc()[-600:],flush=True)
    if not dove and globals().get('ODORI_') and not os.environ.get('PALLINE') and not os.path.exists(OUT+nome+'/vapore'):
        try: esporta_odore(nome)
        except Exception as e: import traceback; print(nome,'velo non riuscito:',traceback.format_exc()[-500:],flush=True)
    return r
def esporta_odore(nome):
    from bpy_extras.object_utils import world_to_camera_view as w_; import subprocess
    O_=globals()['ODORI_']; pulisci(); O_.clear(); d=prendi(nome); n=math.ceil(d['n']/PASSO); S=bpy.context.scene; motore_clip(W,H,1); J=[]
    for j in range(2*n-1):
        d['anim'](j/2*PASSO); bpy.context.view_layer.update(); L=[]; c=S.camera
        for s in O_:
            for o,*_ in s.O:
                if o.get('c_e'): v=w_(S,c,o.matrix_world.translation); L.append((round(v.x,4),round(1-v.y,4),round(c.data.lens/c.data.sensor_width*o.scale[0]/max(.01,v.z),5),s.tipo))
        J.append(L)
    if not any(J): return
    import shutil; shutil.rmtree('/home/claude/corso/blender_prova/fot_palline/'+nome,ignore_errors=True)
    json.dump(J,open(OUT+nome+'/odore.json','w')); print(nome,'velo:',subprocess.run([sys.executable,'/home/claude/corso/fabbrica/vapore.py',nome],capture_output=True,text=True).stdout.strip()[-200:],flush=True)
def gira_(nome,dove=None,ricalco=True):
    REG.clear(); pulisci(); D=OUT+(dove or nome)+'/'; os.makedirs(D,exist_ok=True); fi=firma(R[nome]); riprendi=False
    f2=firma2(R[nome])
    if os.path.exists(D+'firma.txt') and open(D+'firma.txt').read()==fi and (not os.path.exists(D+'firma2.txt') or open(D+'firma2.txt').read()==f2):
        if os.path.exists(D+'fatto'): print(nome,'già fatta'); return
        riprendi=True
    else: [os.remove(D+q) for q in os.listdir(D) if os.path.isfile(D+q)]; open(D+'firma.txt','w').write(fi); open(D+'firma2.txt','w').write(f2)
    d=prendi(nome,True); n=min(math.ceil(d['n']/PASSO),int(os.environ.get('NMAX','99999'))); S=bpy.context.scene; motore_clip(W,H,d['camp']); C=S.cycles; t0=time.time(); ids,mid=prepara_mappe(nome,D,n)
    if not d.get('cycles'):
        try:
            L0=d.get('mobili'); L0=(L0(0) if callable(L0) else L0) or []
            if all(piatto1(o) for o in L0) and set(analisi(d)[1])<={'muro'} and tutta_piatta(d,n): gira_piatta(nome,d,n,D,ids); return
        except Exception as e: print(nome,'disegno svelto non riuscito:',repr(e)[:200],flush=True); pulisci(); d=prendi(nome); motore_clip(W,H,d['camp']); S=bpy.context.scene; C=S.cycles; ids,mid=prepara_mappe(nome,D,n)
    if d.get('schermo') and not os.environ.get('SENZA_SCHERMO'):
        try: gira_schermo(nome,d,n,D,ids); return
        except Exception as e: print(nome,'scritta composta non riuscita:',repr(e)[:300],flush=True); pulisci(); d=prendi(nome); motore_clip(W,H,d['camp']); S=bpy.context.scene; C=S.cycles; ids,mid=prepara_mappe(nome,D,n)
    via=d.get('via_mappa',('schiuma','schiuma_getto','bolla_aria','getto','getto_b','goccia'))
    maschera=lambda f: maschera_di(ids,D,f,via)
    mob=d.get('mobili'); sv=d.get('svelti',[]); prima=None; pia=None; rq0=None; area=0; m=0
    if d.get('esposizione'): S.view_settings.exposure=d['esposizione']
    def degrada(X):
        h,w=X.shape[:2]; y=cv2.resize(cv2.resize(X,(max(1,round(w*.75)),max(1,round(h*.75))),interpolation=cv2.INTER_AREA),(w,h),interpolation=cv2.INTER_LANCZOS4); return cv2.addWeighted(y,1.45,cv2.GaussianBlur(y,(0,0),1.2),-.45,0)
    ST=dict(rqI=None,ext=[0.,0.,0.,0.])
    def allarga(u):
        if u is None: return None
        e=ST['ext']; return taglia_bordo([max(0,u[0]-e[0]),min(1,u[1]+e[1]),max(0,u[2]-e[2]),min(1,u[3]+e[3])])
    def scatta(nomef,rq,prof=0):
        nonlocal prima,area,m
        x0,x1,y0,y1=max(0,int(rq[0]*W)//4*4),min(W,-(-math.ceil(rq[1]*W)//4)*4),max(0,int((1-rq[3])*H)//4*4),min(H,-(-math.ceil((1-rq[2])*H)//4)*4); a=(x1-x0)*(y1-y0)/(W*H); area+=a; m+=1; piena=int(nomef[:4]) in fermi and 'm' not in nomef; rx,ry=(W,H) if piena else (960,540); S.render.resolution_x,S.render.resolution_y=rx,ry; C.samples=d['camp']+4 if piena else max(5,round(d['camp']*.75)); C.adaptive_threshold=.05; C.denoising_quality,C.denoising_prefilter=('HIGH','ACCURATE') if piena else ('BALANCED','ACCURATE')
        S.render.use_border=True; S.render.use_crop_to_border=True; S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y=(x0+.2)/W,min(1,(x1+.2)/W),(H-y1+.2)/H,min(1,(H-y0+.2)/H); S.render.filepath=D+'pezzo.png'; bpy.ops.render.render(write_still=True); z=cv2.imread(D+'pezzo.png')
        if z.shape[:2]!=(y1-y0,x1-x0): z=cv2.resize(z,(x1-x0,y1-y0),interpolation=cv2.INTER_LANCZOS4)
        if not piena: z=cv2.addWeighted(z,1.45,cv2.GaussianBlur(z,(0,0),1.2),-.45,0)
        if os.environ.get('SALVA'): os.makedirs('/tmp/sal',exist_ok=True); np.savez('/tmp/sal/'+nomef[:-4]+'.npz',z=z,q=(x0,x1,y0,y1),piena=piena)
        g=sfuma(y1-y0,x1-x0,(x0>0,x1<W,y0>0,y1<H)); A=prima[y0:y1,x0:x1]; B=pia[y0:y1,x0:x1]; zf=z.astype(np.float32); Af=A.astype(np.float32); s=d.get('soglia',3.0); Ad,Bd=(A,B) if piena else (degrada(A),degrada(B))

        fuori=[]
        if prof<3 and not d.get('bordo'):
            w_=cv2.blur(cv2.absdiff(cv2.GaussianBlur(z,(0,0),3),cv2.GaussianBlur(Ad,(0,0),3)).max(2),(25,25)).astype(np.float32); h_,l_=w_.shape
            for k,(den,v) in enumerate(((x0>0 and l_>60,w_[:,8:26].mean(1) if l_>60 else None),(x1<W and l_>60,w_[:,-26:-8].mean(1) if l_>60 else None),(y1<H and h_>60,w_[-26:-8].mean(0) if h_>60 else None),(y0>0 and h_>60,w_[8:26].mean(0) if h_>60 else None))):
                if den and ((v>2.6).mean()>.12 or v.max()>6.5): fuori.append(k)
        m1=1-uguale(z,Ad,s)[...,None]; o=Af+(zf-Af)*m1; m2=uguale(z,Bd,s)[...,None]; o=o+(B.astype(np.float32)-o)*m2; g=g[...,None]; prima[y0:y1,x0:x1]=np.clip(Af*(1-g)+o*g+.5,0,255).astype(np.uint8); cv2.imwrite(D+'tmp.jpg',prima,[1,95]); os.replace(D+'tmp.jpg',D+nomef)
        r_=[x0/W,x1/W,1-y1/H,1-y0/H]
        for k in fuori:
            q=[.08,.08,.12,.12][k]; o_=34/W if k<2 else 34/H; j=[[max(0,r_[0]-q),r_[0]+o_,r_[2],r_[3]],[r_[1]-o_,min(1,r_[1]+q),r_[2],r_[3]],[r_[0],r_[1],max(0,r_[2]-q),r_[2]+o_],[r_[0],r_[1],r_[3]-o_,min(1,r_[3]+q)]][k]
            if prof==0: ST['ext'][k]=min(.30,ST['ext'][k]+q)
            i=ST['rqI']
            if i and coperto(j,[i[0]-.03,i[1]+.03,i[2]-.05,i[3]+.05])>.10: ST['rqI']=uni(i,j)
            scatta(nomef,j,prof+1)
    fermi=fermi_di(nome)|{0,n-1}
    def sfondo(prec,rqI):
        if rqI is None: return pia.copy()
        x0,x1,y0,y1=max(0,int(rqI[0]*W)),min(W,math.ceil(rqI[1]*W)),max(0,int((1-rqI[3])*H)),min(H,math.ceil((1-rqI[2])*H)); o=pia.copy()
        if x1-x0<4 or y1-y0<4: return o
        g=sfuma(y1-y0,x1-x0,(x0>0,x1<W,y0>0,y1<H),20)[...,None]; o[y0:y1,x0:x1]=np.clip(pia[y0:y1,x0:x1].astype(np.float32)*(1-g)+prec[y0:y1,x0:x1].astype(np.float32)*g+.5,0,255).astype(np.uint8); return o
    def taglia_bordo(u):
        if d.get('bordo') and u: b=d['bordo']; u=[max(u[0],b[0]),min(u[1],b[1]),max(u[2],b[2]),min(u[3],b[3])]
        return u if u and u[1]>u[0]+.01 and u[3]>u[2]+.01 else None
    def col_ricalco():
        nonlocal prima,pia,t0
        RC=Ricalco(d,n,D,mob); tp=time.time()
        if not RC.ok and RC.no=='la telecamera si muove' and 'Tagli_' in globals() and nome not in _PEZZI and not dove:
            G_=gruppi_di(d,n)
            if G_: raise Tagli_(G_)
        if not RC.ok: print(nome,'senza ricalco:',RC.no,flush=True); return False
        if not RC.mossi and not RC.forma and not RC.nati: print(nome,'senza ricalco: niente si muove',flush=True); return False
        d['anim'](0); S.render.resolution_x,S.render.resolution_y=W,H; C.samples=min(16,d.get('lastra',20)); C.adaptive_threshold=.03; C.denoising_quality='HIGH'; C.denoising_prefilter='ACCURATE'; S.render.use_border=False; S.render.filepath=D+'lastra.png'
        if not os.path.exists(D+'lastra.png'): bpy.ops.render.render(write_still=True)
        pia=cv2.imread(D+'lastra.png'); prima=pia.copy(); os.path.exists(D+'0000.jpg') or cv2.imwrite(D+'0000.jpg',pia,[1,95]); print(nome,'lastra',round(time.time()-t0,1),'s; con il ricalco, pezzi che si muovono',len(RC.mossi),flush=True); t0=time.time()
        V={0:pia}; veri=[0]; conto=dict(ric=0,no=0); q_=lambda f: D+f'{f:04d}.jpg'
        VO=set(int(x) for x in open(D+'veri_ora.txt').read().split()) if riprendi and os.path.exists(D+'veri_ora.txt') else set()
        def vero(f,a):
            nonlocal prima
            if f in VO and os.path.exists(q_(f)):
                g=cv2.imread(q_(f))
                if g is not None and g.shape==(H,W,3): V[f]=g; prima=g.copy(); veri.append(f); ST['rqI']=ST['rqI'] or RC.RQ[0]; return
            d['anim'](f*PASSO)
            if not _uguali(_stato(RC.O),RC.ST[f]): raise RuntimeError('la scena non torna uguale al fotogramma %d'%f)
            if getattr(RC,'to',None) is not None:
                [mp(g) for g in (a,f,0)]; d['anim'](f*PASSO); prima,q=quadro_vero(d,S,RC,f,a,V,pia,f in fermi,D+'pezzo.png'); conto['ar_v']=conto.get('ar_v',0.)+q; cv2.imwrite(q_(f),prima,[1,95]); V[f]=prima.copy(); veri.append(f); open(D+'veri_ora.txt','a').write(f'{f} '); return
            ST['rqI']=ST['rqI'] or RC.RQ[0]; rqI=ST['rqI']; prima=sfondo(V[a],rqI); u=allarga(uni(RC.RQ[f],inter(RC.RQ[a],rqI))); i=taglia_bordo(rqI)
            if f in fermi and i and (u is None or coperto(i,u)<.92): scatta(f'{f:04d}.jpg',i)
            if u: scatta(f'{f:04d}.jpg',u)
            else: cv2.imwrite(q_(f),prima,[1,95])
            V[f]=prima.copy(); veri.append(f); open(D+'veri_ora.txt','a').write(f'{f} ')
        def mp(g):
            if g in RC.X: return
            d['anim'](g*PASSO); RC.mappa(g)
            if (g+globals().get('SFASA_',0))%6==0 and not os.path.exists(D+f'm{g:04d}.png'): maschera(g)
        def riempi(a,b):
            if b-a<2: return True
            m=(a+b)//2; ok={}
            for f in sorted(range(a+1,b),key=lambda x: abs(x-m)):
                [mp(g) for g in (a,b,f,0)]; im,ma,bu=RC.ricava(f,a,b,V[a],V[b],pia)
                if ma>AREA_B or bu>AREA_H: conto['no']+=1; ok=None; break
                ok[f]=im
            if ok is not None: [cv2.imwrite(q_(f),im,[1,95]) for f,im in ok.items()]; conto['ric']+=len(ok); return True
            vero(m,a); x=riempi(a,m); y=riempi(m,b); return False
        PZ=os.environ.get('PEZZE','1')!='0'; RC.pezze=PZ; conto['pz']=0; conto['ar']=0.; conto['tr']=0.
        def pezza(f,im,inc): d['anim'](f*PASSO); o,q=calcola_incerti(d,S,RC,im,inc,D+'pezzo.png'); conto['ar']+=q; conto['pz']+=1; return o
        def riempi_pz(a,b):
            if b-a<2: return 0.
            X_={}; tot=0.; m=(a+b)//2; rq=RC.RQ[m] or [0,1,0,1]; ag=max(.02,(rq[1]-rq[0])*(rq[3]-rq[2]))
            for f in sorted(range(a+1,b),key=lambda x: abs(x-m)):
                [mp(g) for g in (a,b,f,0)]; im=RC.ricava_p(f,a,b,V[a],V[b],pia); q=float(cv2.dilate(RC.fuori.astype(np.uint8),np.ones((33,33),np.uint8)).mean()); tot+=q; X_[f]=(im,RC.fuori)
                if q>.62*ag and b-a>=2: conto['no']+=1; X_=None; break
            if X_ is None: vero(m,a); r1=riempi_pz(a,m); r2=riempi_pz(m,b); return max(.5,r1,r2)
            for f,(im,inc) in X_.items(): cv2.imwrite(q_(f),pezza(f,im,inc) if inc.any() else im,[1,95]); conto['ric']+=1
            return tot/(b-a-1)/ag
        F_=sorted(x for x in fermi if 0<=x<n); a=0; pm=4; bene=0; riprova=6; mp(0)
        while a<n-1:
            fine=min(x for x in F_ if x>a); k=min(pm,fine-a); k=k if fine-a-k!=1 or k<2 else k-1; b=a+k
            if riprendi and all(os.path.exists(q_(x)) for x in range(a,b+1)) and cv2.imread(q_(b)) is not None: V[b]=cv2.imread(q_(b))
            else:
                vero(b,a)
                if PZ:
                    if k>1: q=riempi_pz(a,b); pm=min(5,pm+1) if q<.18 else pm if q<.35 else max(2,pm-1)
                    else: pm=max(2,pm)
                elif k>1: ok=riempi(a,b); bene=bene+1 if ok else 0; pm=min(5,pm+1) if ok and bene>1 else pm if ok else max(1,pm//2); riprova=6 if ok else min(60,riprova*2)
                else:
                    bene+=1
                    if bene>=riprova: pm=2; bene=0
            [V.pop(x) for x in list(V) if x<b and x!=0]; [RC.X.pop(x) for x in list(RC.X) if x<b and x!=0]
            if b//10!=a//10: print(nome,b,'/',n,round((time.time()-t0)/b,1),'s a fotogramma; veri',len(veri),'ricavati',conto['ric'],'rifiutati',conto['no'],'pezze',conto['pz'],'area pezze',round(conto['ar'],2),flush=True)
            a=b
        for f in range(-globals().get('SFASA_',0)%6,n,6):
            if not os.path.exists(D+f'm{f:04d}.png'): d['anim'](f*PASSO); maschera(f)
        json.dump(sorted(set(veri)),open(D+'veri.json','w')); os.path.exists(D+'veri_ora.txt') and os.remove(D+'veri_ora.txt'); os.path.exists(D+'mappa.exr') and os.remove(D+'mappa.exr')
        open(D+'fatto','w').write(str(round(time.time()-t0))); print(nome,'FATTO',n,'fotogrammi in',round(time.time()-t0),'s; veri',len(set(veri)),'ricavati',conto['ric'],flush=True); return True
    if ricalco and not sv and not REG and n>=6 and (d.get('ricalco',True) or os.environ.get('RICALCO')=='1'):
        try:
            if col_ricalco(): return
        except Exception as e:
            import traceback; print(nome,'ricalco non riuscito:',traceback.format_exc()[-500:],flush=True)
        pulisci(); d=prendi(nome); motore_clip(W,H,d['camp']); S=bpy.context.scene; C=S.cycles; ids,mid=prepara_mappe(nome,D,n); mob=d.get('mobili'); riprendi=True
        if d.get('esposizione'): S.view_settings.exposure=d['esposizione']
    for f in range(n):
        h0=[v.h.copy() for v in REG]; d['anim'](f*PASSO); L=mob(f*PASSO) if callable(mob) else mob
        if f==0:
            S.render.resolution_x,S.render.resolution_y=W,H; C.samples=min(16,d.get('lastra',20)); C.adaptive_threshold=.03; C.denoising_quality='HIGH'; C.denoising_prefilter='ACCURATE'; S.render.use_border=False; S.render.filepath=D+'lastra.png'
            if not os.path.exists(D+'lastra.png'): bpy.ops.render.render(write_still=True)
            pia=cv2.imread(D+'lastra.png'); prima=pia.copy(); os.path.exists(D+'0000.jpg') or cv2.imwrite(D+'0000.jpg',pia,[1,95]); print(nome,'lastra',round(time.time()-t0,1),'s',flush=True); t0=time.time(); ST['rqI']=rq0=riquadro(S,L,d.get('mar',.03),d.get('ombra',(0,0,0,0))) if L else None; maschera(0); continue
        rq=riquadro(S,L,d.get('mar',.03),d.get('ombra',(0,0,0,0))) if L else [d['bordo'][i] for i in range(4)]; rqI=ST['rqI']; u=uni(rq,inter(rq0,rqI)) if rqI else uni(rq0,rq)
        if riprendi and os.path.exists(D+f'{f:04d}.jpg'):
            q=cv2.imread(D+f'{f:04d}.jpg')
            if q is not None and q.shape==(H,W,3) and (f%6 or os.path.exists(D+f'm{f:04d}.png')) and not (sv and any(a<=f-1<b for a,b in sv) and not os.path.exists(D+f'{f-1:04d}m.jpg')): prima=q; rq0=rq; continue
        u=allarga(u)
        if rqI: prima=sfondo(prima,rqI)
        if any(a<=f-1<b for a,b in sv):
            h1=[(v.h.copy(),v.v.copy()) for v in REG]; FERMA[0]=True
            for v,a,(c,_) in zip(REG,h0,h1): v.h=(a+c)/2
            if os.path.exists(D+f'{f-1:04d}m.jpg'): pass
            else: d['anim']((f-.5)*PASSO); scatta(f'{f-1:04d}m.jpg',u) if u else None
            for v,(c,x) in zip(REG,h1): v.h=c; v.v=x
            d['anim'](f*PASSO); FERMA[0]=False
        i_=taglia_bordo(rqI)
        if f in fermi and i_ and (u is None or coperto(i_,u)<.92): scatta(f'{f:04d}.jpg',i_)
        if u: scatta(f'{f:04d}.jpg',u)
        else: cv2.imwrite(D+f'{f:04d}.jpg',prima,[1,95])
        rq0=rq
        if f%6==0: maschera(f)
        if f%10==9: print(nome,f+1,'/',n,round((time.time()-t0)/max(1,m),1),'s a fotogramma, riquadro medio',round(area/max(1,m)*100),'%',flush=True)
    open(D+'fatto','w').write(str(round(time.time()-t0))); print(nome,'FATTO',n,'fotogrammi in',round(time.time()-t0),'s',flush=True)
exec(compile(open('/home/claude/corso/blender_prova/piatto.py').read(),'piatto.py','exec'),globals())
exec(compile(open('/home/claude/corso/blender_prova/maschera.py').read(),'maschera.py','exec'),globals())
exec(compile(open('/home/claude/corso/blender_prova/rilievo.py').read(),'rilievo.py','exec'),globals())
def carica(lez):
    sys.path.insert(0,'/home/claude/corso/fabbrica'); g=globals(); exec(open('/home/claude/corso/lezioni/comuni/base.py').read(),g); q=f'/home/claude/corso/lezioni/{lez}/riprese.py'; exec(compile(open(q).read(),q,'exec'),g)
def prova(nome,fs,w=640,camp=8):
    pulisci(); d=prendi(nome); S=bpy.context.scene; motore_clip(w,w*9//16,camp); I=[]; t=time.time(); h=w*9//16
    if d.get('esposizione'): S.view_settings.exposure=d['esposizione']
    mob=d.get('mobili'); q0=None
    for f in range(max(fs)+1):
        d['anim'](f*PASSO); L=mob(f*PASSO) if callable(mob) else mob; r=riquadro(S,L,d.get('mar',.03),d.get('ombra',(0,0,0,0))) if L else d.get('bordo')
        if f in fs:
            S.render.filepath=TMP+'pr_'+nome+'.png'; bpy.ops.render.render(write_still=True); z=cv2.imread(TMP+'pr_'+nome+'.png'); u=uni(q0,r)
            if u: cv2.rectangle(z,(int(u[0]*w),int((1-u[3])*h)),(int(u[1]*w)-1,int((1-u[2])*h)-1),(0,0,255),1)
            cv2.putText(z,f'{nome} {f}',(6,16),0,.5,(0,255,255),1); I.append(z)
        q0=r
    while len(I)%2: I.append(I[-1]*0)
    cv2.imwrite(TMP+f'prova_{nome}.jpg',np.vstack([np.hstack(I[i:i+2]) for i in range(0,len(I),2)]),[1,90]); print(nome,'prova',round(time.time()-t,1),'s; fotogrammi in tutto',math.ceil(d['n']/PASSO))
if __name__=='__main__':
    A=sys.argv[1:]; pr=A[0]=='prova'; A=A[1:] if pr else A
    if ':' in A[0]: lez,nn=A[0].split(':'); carica(lez); A=nn.split(',')+A[1:]
    if pr: prova(A[0],[int(x) for x in A[1].split(',')] if len(A)>1 else [0]); sys.exit()
    for x in A: gira(x)
