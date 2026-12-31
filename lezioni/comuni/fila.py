






def _spazio_fila(q):
    g=globals(); k='_sp_'+q.split('.')[0]
    if k not in g: d={a:b for a,b in g.items() if not a.startswith('_sp_')}; exec(compile(open('/home/claude/corso/lezioni/comuni/'+q).read(),q,'exec'),d); g[k]=d
    return g[k]
def _dpi_fila(n):
    d=_spazio_fila('dpi.py')
    if 'testo12' not in d: d['testo12']=lambda *a,**k: bpy.data.objects.new('senza',None)
    if 'rum2' not in d: d['rum2']=_spazio_fila('parete.py')['rum2']
    return d[n]
def _solo_fila(tipo,tieni,lungo=0.):
    A,c=attrezzo(tipo); c.matrix_basis=W0; bpy.context.view_layer.update()
    for o in A.oggetti('a.'+tipo):
        if not tieni(o.material_slots[0].material.name.split('.')[0]): bpy.data.objects.remove(o); continue
        if not lungo: continue
        if o.matrix_basis.translation.y>4.5: o.matrix_basis=Matrix.Translation((0,lungo,0))@o.matrix_basis; continue
        o.data=o.data.copy(); V=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); V[:,1]+=np.where(V[:,1]>4.6,lungo,0); o.data.vertices.foreach_set('co',V.ravel()); o.data.update()
def fila_mazzetta(): _solo_fila('mazzetta',lambda m: m in ('acciaio_scuro','legno'))
def fila_scalpello(lungo=0.): _solo_fila('mazzetta',lambda m: m not in ('acciaio_scuro','legno'),lungo)
def fila_guanti():
    g=_dpi_fila('guanto_dpi')
    for s,x,a in ((1,-.95,.10),(-1,.95,-.10)): e=g((.12,.125,.135),(.03,.031,.034),s); e.matrix_world=Matrix.Translation((x,0,0))@Matrix.Rotation(a,4,'Z')@Matrix.Scale(.86,4)
def fila_bacinella(): return bacinella()
# ---------- pezzi fatti a mano, in cm: si attaccano a un oggetto vuoto che li comanda (come gli attrezzi) ----------
def rete_cm(nome,V,F,m,chi,ang=32,padre=None):
    o=oggetto(nome,V,F,m); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.set_sharp_from_angle(angle=math.radians(ang)); o['nome']=chi
    if padre is not None: o.parent=padre; o.matrix_parent_inverse=Matrix.Identity(4)
    return o
def corpo_cm(nome,L,m,chi,k=48,ang=32,padre=None):
    t=np.arange(k)*2*math.pi/k; V=[]; c,s_=np.cos(t),np.sin(t)
    for y,a,b,e in L: V+=[(a*np.sign(p)*abs(p)**(2/e),y,b*np.sign(q)*abs(q)**(2/e)) for p,q in zip(c,s_)]
    n=len(L); F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]+[tuple(range(k)),tuple((n-1)*k+j for j in range(k))]; return rete_cm(nome,V,F,m,chi,ang,padre)
def scatola_cm(nome,c,d,m,chi,sm=.1,padre=None,rot=None):
    o=scatola(nome,(0,0,0),tuple(d),m,sm); o['nome']=chi; o.parent=padre; o.matrix_parent_inverse=Matrix.Identity(4); o.matrix_basis=Matrix.Translation(c)@(rot or Matrix.Identity(4)); return o
def vuoto_cm(nome): e=bpy.data.objects.new(nome,None); bpy.context.scene.collection.objects.link(e); return e
def mats_fila():
    D={}; D['acc'],n=mat('acciaio_m10',c=(.56,.57,.58),m=1.,r=.30); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':2.2,'Detail':5.}); q=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.3,'From Max':.7,'To Min':.22,'To Max':.44}); n.su('Roughness',q.outputs[0])
    D['blu'],n=mat('vernice_m10',c=(.018,.085,.33),r=.34,coat=.25); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':3.,'Detail':3.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.10,'Distance':.02}); n.su('Normal',b.outputs[0])
    D['verde'],n=mat('plastv_m10',c=(.020,.20,.075),r=.40,coat=.1); D['nero'],n=mat('plastn_m10',c=(.022,.023,.025),r=.55)
    D['grana'],n=mat('grana_m10',c=(.10,.10,.105),m=.5,r=.55); g=n('ShaderNodeTexCoord').outputs['Object']; v=n('ShaderNodeTexVoronoi',{'Vector':g,'Scale':9.}); c=n('ShaderNodeValToRGB',{0:v.outputs['Distance']}); e=c.color_ramp.elements; e[0].position=.10; e[0].color=(.30,.30,.31,1); e[1].position=.45; e[1].color=(.035,.035,.038,1); n.su('Base Color',c.outputs[0]); b=n('ShaderNodeBump',{'Height':v.outputs['Distance'],'Strength':.9,'Distance':.10}); n.su('Normal',b.outputs[0]); return D
LSP_FILA=20.
def scalpello_piccolo_cm(D,padre):
    k='scalpello_piccolo'; a=corpo_cm('sp_lama',[(0,1.0,.05,8),(.10,1.0,.10,8),(.45,1.0,.17,8),(1.6,.99,.30,7),(3.0,.93,.44,6),(4.2,.80,.56,4),(5.0,.66,.62,3)],D['acc'],k,padre=padre); b=corpo_cm('sp_corpo',[(4.7,.67,.63,3.2),(5.0,.68,.68,2.8),(17.6,.68,.68,2.8),(17.75,.64,.64,2.8)],D['blu'],k,padre=padre); c=corpo_cm('sp_testa',[(17.7,.60,.60,2.6),(19.0,.62,.62,2.4),(19.6,.72,.72,2.),(19.9,.70,.70,2.),(LSP_FILA,.55,.55,2.)],D['acc'],k,padre=padre); return [a,b,c]
def dolce_cm(P,n=10):
    P=np.array(P,float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); return np.array([.5*((2*Q[i])+(Q[i+1]-Q[i-1])*t+(2*Q[i-1]-5*Q[i]+4*Q[i+1]-Q[i+2])*t*t+(3*Q[i]-Q[i-1]-3*Q[i+1]+Q[i+2])*t**3) for i in range(1,len(Q)-2) for t in np.linspace(0,1,n,endpoint=False)]+[P[-1]])
def raschietto_fughe_cm(D,padre):
    k='raschietto'; O=[scatola_cm('ra_grana',(0,.42,0),(5.0,.84,.22),D['grana'],k,.05,padre),scatola_cm('ra_lama',(0,1.25,0),(5.0,.90,.17),D['acc'],k,.03,padre),scatola_cm('ra_testa',(.55,2.05,0),(5.3,1.35,1.15),D['nero'],k,.28,padre)]
    for x in (-1.2,1.7):
        for s in (-1,1): O.append(rete_cm('ra_vite',[(x+.27*math.cos(t),2.0+.27*math.sin(t),s*z) for z in (.50,.66) for t in np.arange(20)*math.pi/10],[(j,(j+1)%20,20+(j+1)%20,20+j) for j in range(20)]+[tuple(range(20,40))],D['acc'],k,30,padre))
    P=np.array(dolce_cm([(2.0,2.2,0),(3.6,2.75,0),(5.2,3.75,0),(8.0,5.6,0),(12.0,8.05,0),(16.2,10.55,0)],10)); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; r=np.interp(l/l[-1],(0,.12,.25,.36,.50,.66,.80,.92,.975,1.),(.62,.72,.92,1.30,1.42,1.28,1.34,1.36,1.10,.45)); o=tubo([Vector(p) for p in P],list(r),32,D['verde'],'ra_manico'); O.append(o)
    i0,i1=[int(np.searchsorted(l/l[-1],q)) for q in (.44,.86)]; Q=P[i0:i1]; q=np.linspace(0,1,64); R_=np.array([np.interp(q,np.linspace(0,1,len(Q)),Q[:,j]) for j in range(3)]).T; r2=np.interp(np.interp(q,np.linspace(0,1,len(Q)),l[i0:i1])/l[-1],l/l[-1],r)+.05+.05*(np.sin(q*2*math.pi*9)>0)*(q>.03)*(q<.97); g=tubo([Vector(p) for p in R_],list(r2),32,D['nero'],'ra_gomma'); O.append(g)
    for w in (o,g):
        V=np.array([v.co[:] for v in w.data.vertices]); V[:,2]*=.82; w.data.vertices.foreach_set('co',V.astype(np.float32).ravel()); w.data.polygons.foreach_set('use_smooth',[True]*len(w.data.polygons)); w.data.update(); w['nome']=k; w.parent=padre; w.matrix_parent_inverse=Matrix.Identity(4)
    return O
def spazzola_cm(D,padre):
    le=(globals().get('legno_c') or _spazio_fila('parete.py')['legno_c'])('legno_m10',(.30,.17,.08),(.50,.32,.17),0,.45,.15); k='spazzola'; O=[corpo_cm('sz_dorso',[(3.0,9.0,1.9,5),(3.2,9.2,2.1,5),(4.4,9.1,2.0,4),(4.9,8.5,1.5,3),(5.0,7.6,1.0,2.6)],le,k,64,40,padre)]; se=mat('setole_m10',c=(.085,.06,.04),r=.7)[0]; rg=np.random.default_rng(4); V=[];F=[]
    for i in range(26):
        for j in range(6):
            x,z=-8.4+16.8*i/25,-1.5+3.0*j/5; c=len(V); dx,dz=rg.normal(0,.22)+.35*(x/8.4),rg.normal(0,.2)+.30*(z/1.5)
            for y,r in ((3.1,.17),(1.5,.23),(rg.uniform(0,.15),.27)): u=(3.1-y)/3.1; V+=[(x+dx*u+r*math.cos(a),y,z+dz*u+r*math.sin(a)) for a in np.arange(7)*2*math.pi/7]
            F+=[(c+q*7+p,c+q*7+(p+1)%7,c+(q+1)*7+(p+1)%7,c+(q+1)*7+p) for q in (0,1) for p in range(7)]+[tuple(c+14+p for p in range(7))]
    O.append(rete_cm('sz_setole',V,F,se,k,60,padre)); return O
def _in_piedi_fila(fa):
    def f(): e=vuoto_cm('fila_p'); e.matrix_basis=W0.copy(); fa(mats_fila(),e)
    return f

FATTI_FILA={'scalpello_piccolo':(_in_piedi_fila(scalpello_piccolo_cm),dict(lato='z',gira=180)),'raschietto_fughe':(_in_piedi_fila(raschietto_fughe_cm),dict(lato='z',gira=-90)),'spazzola':(_in_piedi_fila(spazzola_cm),dict(lato='z',gira=90)),'metro_lungo':(lambda: attrezzo('metro')[1].__setattr__('matrix_basis',W0.copy()),{}),'mazzetta':(fila_mazzetta,dict(lato='z',gira=90)),'scalpello':(fila_scalpello,dict(lato='z',gira=180)),'secchio':(lambda: secchio('#26282b'),dict(dritto=True)),'bacinella':(fila_bacinella,dict(dritto=True)),'occhiali':(lambda: _dpi_fila('occhiali_dpi')(),dict(dritto=True)),'maschera':(lambda: _dpi_fila('maschera_dpi')(),dict(dritto=True)),'mascherina':(lambda: _dpi_fila('maschera_dpi')(),dict(dritto=True)),'cuffie':(lambda: _dpi_fila('cuffie_dpi')(),dict(dritto=True)),'guanti':(fila_guanti,dict(dritto=True))}
DRITTI_FILA={'spray','spray_fughe','spruzzino','flacone','flacone_rosso','teflon_rotolo','manometro_prova'}
POSE_FILA={'brocca':dict(lato='x',dritto=True,gira=-20,pende=-24.),'flacone':dict(lato='-y',dritto=True),'flacone_rosso':dict(lato='-y',dritto=True),'spazzola_ferro':dict(lato='x',gira=180)}
class Pezzo_fila:
    def __init__(s,voce):
        nome,fa,op=(voce,None,{}) if isinstance(voce,str) else (tuple(voce)+({},))[:3]; op=dict(op)
        if fa is None and nome in FATTI_FILA: fa,o2=FATTI_FILA[nome]; op={**o2,**op}
        op={**POSE_FILA.get(nome,{}),**op}
        prima=set(bpy.data.objects); 
        if fa is None: _,c=attrezzo(nome); c.matrix_basis=W0
        else: fa()
        s.nome=nome; N_=[o for o in bpy.data.objects if o not in prima]; s.c=bpy.data.objects.new('fila_'+nome,None); bpy.context.scene.collection.objects.link(s.c); bpy.context.view_layer.update()
        for o in N_:
            if o.parent is None or o.parent not in N_: M=o.matrix_world.copy(); o.parent=s.c; o.matrix_parent_inverse=Matrix.Identity(4); o.matrix_world=M
        s.O=[o for o in N_ if o.type in ('MESH','CURVE','FONT') and not o.hide_render]; [o.__setitem__('nome',nome) for o in s.O]; s.dritto=op.get('dritto',nome in DRITTI_FILA); P0=s.punti(Matrix.Identity(4)); d=P0.max(0)-P0.min(0); R=Matrix.Identity(4); la=op.get('lato'); X=lambda g: Matrix.Rotation(math.radians(g),4,'X'); Z_=lambda g: Matrix.Rotation(math.radians(g),4,'Z'); Y=lambda g: Matrix.Rotation(math.radians(g),4,'Y')
        if la: R={'x':Z_(90),'-x':Z_(-90),'y':R,'-y':X(180),'z':X(-90),'-z':X(90)}[la]@Z_(op.get('pende',0.))
        elif not s.dritto:
            if d[1]>max(d[0],d[2])*1.1: R=X(-90)
            elif d[1]>min(d[0],d[2])*2.2: R=X(-90) if d[2]<d[0] else Z_(90)
        Q=P0@np.array(R.to_3x3()).T; e=Q.max(0)-Q.min(0); g=op.get('gira')
        if g is None:
            g=0
            if not s.dritto and max(e[0],e[2])>1.35*min(e[0],e[2]): v=(Q.max(0)+Q.min(0))/2; g=(90 if v[0]<0 else -90) if e[0]>e[2] else (180 if v[2]<0 else 0)
        s.R=Matrix.Scale(op.get('scala',1.),4)@Y(g)@R; Q=s.punti(s.R); a,b=Q.min(0),Q.max(0); s.w,s.h,s.d=float(b[0]-a[0]),float(b[1]-a[1]),float(b[2]-a[2]); s.R=Matrix.Translation((-(a[0]+b[0])/2,-a[1],-(a[2]+b[2])/2))@s.R; s.P=(Q-np.array([(a[0]+b[0])/2,a[1],(a[2]+b[2])/2]))[::max(1,len(Q)//900)]; s.x=s.z=0.; s.y=0.; s.ang=op.get('tilt',-11 if s.dritto and s.h>.55*max(s.w,s.d) else 17)
    def punti(s,M):
        s.c.matrix_world=W0@M@W0.inverted(); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); P=[]
        for q in s.O: e=q.evaluated_get(dg); me=e.to_mesh(); a=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',a); W_=np.array(q.matrix_world); P.append(a.reshape(-1,3)@W_[:3,:3].T+W_[:3,3]); e.to_mesh_clear()
        P=np.concatenate(P)/K; return np.c_[P[:,0],P[:,2],-P[:,1]]
    def M(s,k): z=s.d/2; return Matrix.Translation((s.x,s.y+3.*k,s.z))@Matrix.Translation((0,0,z))@Matrix.Rotation(math.radians(s.ang*k),4,'X')@Matrix.Translation((0,0,-z))
    def alza(s,k): s.c.matrix_world=W0@s.M(k)@s.R@W0.inverted()
    def dove(s,k): return s.P@np.array(s.M(k).to_3x3()).T+np.array(s.M(k).translation)
def _telo_fila(x0,x1,z0,z1,m,seme=3):
    nx,nz=int((x1-x0)/.9)+1,int((z1-z0)/.9)+1; X,Z=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(z0,z1,nz)); rg=np.random.default_rng(seme); q=lambda g: cv2.resize(rg.normal(0,1,(max(3,int((z1-z0)/g)+2),max(3,int((x1-x0)/g)+2))).astype(np.float32),(nx,nz),interpolation=cv2.INTER_CUBIC); b=np.minimum(np.minimum(X-x0,x1-X),np.minimum(Z-z0,z1-Z)); w=np.exp(-(b/3.2)**2); H=.10+.035*np.clip(q(9.),-1.5,1.5)+w*(.16+.22*np.clip(q(11.),-1,2))+.10*np.clip(1-b/1.2,0,1); X=X+w*.8*q(14.); Z=Z+w*.8*q(14.); I=np.arange(nx*nz).reshape(nz,nx); o=oggetto('telo',np.stack([X*K,-Z*K,H*K],-1).reshape(-1,3).tolist(),np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4).tolist(),m); o['nome']='telo'; s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.008; s.offset=-1
    for k in (1.1,): L=[(x0+k,z0+k),(x1-k,z0+k),(x1-k,z1-k),(x0+k,z1-k),(x0+k,z0+k)]
    return o
def _tela_fila(c):
    m,n=mat('tela_fila',c=c,r=.93); g=n('ShaderNodeNewGeometry').outputs['Position']; s=n('ShaderNodeSeparateXYZ',{0:g}); si=lambda k: n('ShaderNodeMath',{0:n('ShaderNodeMath',{0:s.outputs[k],1:165.},operation='MULTIPLY').outputs[0]},operation='SINE').outputs[0]; tr=n('ShaderNodeMath',{0:si(0),1:si(1)},operation='MULTIPLY'); t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':.55,'Detail':6.}); r=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=r.color_ramp.elements; e[0].position=.32; e[0].color=(*[x*.84 for x in c],1); e[1].position=.68; e[1].color=(*[min(1,x*1.06) for x in c],1); n.su('Base Color',r.outputs[0]); b=n('ShaderNodeBump',{'Height':tr.outputs[0],'Strength':.16,'Distance':.012}); n.su('Normal',b.outputs[0]); return m
def disponi_fila(P,aria=3.6,fra=4.5,rapporto=1.50):
    bassi=[p for p in P if p.h<=9.5]; alti=[p for p in P if p.h>9.5]
    def prova(m):
        RR=[P] if m==len(P) else [r for r in (bassi[:m]+alti,bassi[m:]) if r]; W=max(sum(p.w for p in r)+aria*(len(r)-1) for r in RR); D=sum(max(p.d for p in r) for r in RR)+fra*(len(RR)-1); w=[sum(p.w for p in r)+aria*(len(r)-1) for r in RR]; return max(W,D*rapporto)*(1+(.30*abs(w[0]-w[1])/(w[0]+w[1]) if len(w)>1 else 0.)),W,D,RR
    b=min((prova(m) for m in list(range(0 if alti else 1,len(bassi)))+[len(P)]),key=lambda q:q[0]); _,W,D,RR=b; z=-D/2
    for r in RR:
        d=max(p.d for p in r); w=sum(p.w for p in r); a=min(9.,(W-w)/max(1,len(r)-1)) if len(r)>1 else 0.; x=-(w+a*(len(r)-1))/2
        for p in r: p.x=x+p.w/2; p.z=z+d/2; p.y=.20; x+=p.w+a
        z+=d+fra
    return W,D
def tempo_fila(k): return 12*k,12*k+6,12*k+12
def _monta_fila(nome):
    L,dove,telo,piastrella,da,mm,aria=FILE_FILA[nome]
    P=[Pezzo_fila(v) for v in L]; W,D=disponi_fila(P,aria); g=max(1.,max(W,D*1.5)/90.); luci=lambda Q: [(n_,tuple(x*g for x in p),q,tuple(x*g for x in w),e*g*g,c) for n_,p,q,w,e,c in Q]
    if dove=='tavolo':
        T=_spazio_fila('tavolo.py'); luce_stanza('apartment',325,.75,luci([('finestra',(-9,-3,8),(0,0,0),(5,5),900,(1,.985,.95)),('riempi',(8,-8,7),(0,0,0),(6,6),260,(.95,.97,1)),('dietro',(2,9,6),(0,0,0),(7,2.4),260,(1,.96,.90))])); lx=max(190.,W*1.7+90); lz=max(150.,D*1.8+90); o=scatola('tavolo',v3(0,-1.6,-2),(lx*K,lz*K,.32),T['rovere_doghe'](),.03); o['nome']='tavolo'
    else:
        luce_stanza('apartment',330,.60,luci([('finestra',(-8,-7,14),(0,0,0),(6,6),1900,(1,.985,.95)),('riempi',(11,-9,9),(0,0,0),(8,8),700,(.95,.975,1))])); q=20.7; nx,nz=int((W*.8+D*.7+70)/q)+1,int((D*1.1+W*.5+70)/q)+1; gr=smalto_fila(piastrella); st=mat('fuga_fila',c=(.62,.60,.56),r=.9)[0]; o=scatola('fughe',v3(0,-.65,0),(2*nx*q*K,2*nz*q*K,.1),st); o['nome']='pavimento'
        for i in range(-nx,nx):
            for j in range(-nz,nz): t=scatola('piastrella',v3((i+.5)*q+4,-.55,(j+.5)*q+3),((q-.35)*K,(q-.35)*K,.11),gr,.009); t['nome']='pavimento'
    _telo_fila(-W/2-6,W/2+6,-D/2-6,D/2+6,_tela_fila(telo)); cam_cm((0,80,60),(0,0,0),mm,11); C=[tuple(p_) for p in P for k in (0.,1.) for p_ in p.dove(k)[::6]]; C+=[(x,0,z) for x in (-W/2-2,W/2+2) for z in (-D/2-1.5,D/2+1.5)]; _,T_=_spazio_fila('tavolo.py')['inquadra'](C,da,mm,11,(.035,.05)); [p.alza(0.) for p in P]; n=12*len(P)+1
    def alto(i,k): u=(i-12*k)/12.; return 0. if u<=0 or u>=1 else sm(u/.33) if u<.33 else 1. if u<=.67 else 1-sm((u-.67)/.33)
    def anim(f): i=f/1.25; [p.alza(alto(i,k)) for k,p in enumerate(P)]
    def mossi(f): k=min(len(P)-1,max(0,int(f/1.25//12))); u=f/1.25-12*k; return P[k].O+(P[k-1].O if k and u<2.5 else [])+(P[k+1].O if k+1<len(P) and u>10.5 else [])
    return dict(n=n*1.25,anim=anim,camp=10,lastra=64,mobili=mossi,mar=.02,fuori_no=tuple(p.nome for p in P))
FILE_FILA={}
def fila_attrezzi(nome,L,dove='pavimento',telo=(.60,.565,.49),piastrella=(.52,.50,.47),da=(.03,.83,.56),mm=50,aria=3.6):
    FILE_FILA[nome]=(list(L),dove,telo,piastrella,da,mm,aria); come=lambda v: v if isinstance(v,str) else (v[0],getattr(getattr(v[1],'__code__',None),'co_code',b'').hex()[:80],repr(v[2:])); d={}; exec(compile(f"def {nome}():\n    {'fila: '+repr(([come(v) for v in L],dove,telo,piastrella,da,mm,aria))!r}\n    return _monta_fila({nome!r})",'fila_'+nome,'exec'),globals(),d); return ripresa(d[nome])
def smalto_fila(c):
    m,n=mat('smalto_fila',c=c,r=.14,coat=.3,spec=.5); q=n('ShaderNodeMapRange',{'Value':n('ShaderNodeObjectInfo').outputs['Random'],'To Min':.90,'To Max':1.07}); h=n('ShaderNodeHueSaturation',{'Color':(*c,1),'Value':1.}); n.t.links.new(q.outputs[0],h.inputs['Value']); n.su('Base Color',h.outputs[0]); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':1.4,'Detail':2.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.08,'Distance':.04}); n.su('Normal',b.outputs[0]); return m
