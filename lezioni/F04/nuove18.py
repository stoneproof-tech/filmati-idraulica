


if 'Mano' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/mani.py').read(),'mani.py','exec'),globals())
if 'fila_attrezzi' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/fila.py').read(),'fila.py','exec'),globals())
dB4=lambda a: Vector((float(a[0]),-float(a[2]),float(a[1])))
va=lambda i,a,b: sm((i-a)/float(b-a))
def dolce4(P,passo=.12):
    from scipy.interpolate import CubicSpline; P=np.array(P,float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(0,t[-1],600); X=CubicSpline(t,P)(q); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))]; s=np.arange(0,l[-1],passo); return np.c_[[np.interp(s,l,X[:,k]) for k in range(X.shape[1])]].T
# ---------- la mano con il guanto di gomma giallo, lungo fino a metà braccio (lo stesso guanto che si vede nella fila degli attrezzi) ----------
GON4=(1.02,1.01,1.03,1.07,1.08,1.11,1.17,1.22,1.29,1.38,1.20,1.30,1.33,1.40,1.46,1.55)
def gomma_guanto4():
    m=bpy.data.materials.get('guanto_g4')
    if m: return m
    m,n=mat('guanto_g4',r=.40,coat=.12,sss=.05); at=lambda k_: n('ShaderNodeAttribute',attribute_name=k_); p=at('riposo4').outputs['Vector']; t=n('ShaderNodeTexNoise',{'Vector':p,'Scale':1.3,'Detail':5.}); f=n('ShaderNodeTexNoise',{'Vector':p,'Scale':16.,'Detail':3.})
    c=n('ShaderNodeMix',{0:t.outputs[0]},data_type='RGBA'); c.inputs[6].default_value=(.66,.36,.012,1); c.inputs[7].default_value=(.86,.56,.05,1); w=n('ShaderNodeMix',{0:f.outputs[0]},data_type='RGBA'); w.inputs[6].default_value=(.030,.052,.10,1); w.inputs[7].default_value=(.050,.085,.16,1)
    q=n('ShaderNodeMapRange',{'Value':at('manica4').outputs['Fac'],'From Min':.50,'From Max':.52}); x=n('ShaderNodeMix',{0:q.outputs[0]},data_type='RGBA'); n.t.links.new(c.outputs[2],x.inputs[6]); n.t.links.new(w.outputs[2],x.inputs[7]); n.su('Base Color',x.outputs[2]); r=n('ShaderNodeMix',{0:q.outputs[0],2:.40,3:.90},data_type='FLOAT'); n.su('Roughness',r.outputs[0]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.30,'Distance':.05}); b2=n('ShaderNodeBump',{'Height':f.outputs[0],'Strength':.12,'Distance':.012,'Normal':b.outputs[0]}); n.su('Normal',b2.outputs[0]); return m
class Mano4:
    def __init__(s,lato,manica=40.):
        s.H=H=Mano(lato,k=K,nome='mano_'+lato); s.mo=H.mo; s.O=H.O; s.dx=lato=='right'; s.manica=manica; s.gia=None; H.scrivi({},np.diag([K,K,K,1.])); me=s.mo.data; V=s._v(); n=len(H.S.V); m=len(H.S.orlo) if hasattr(H.S,'orlo') else len(H.orlo); s.n,s.m=n,m; at=me.attributes.new('riposo4','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',(V/K).astype(np.float32).ravel()); a=np.r_[np.zeros(n),np.repeat(np.where(np.arange(H.anelli)<10,0.,1.),m)]; w=me.attributes.new('manica4','FLOAT','POINT'); w.data.foreach_set('value',a.astype(np.float32)); me.materials.clear(); me.materials.append(gomma_guanto4())
    def _v(s): V=np.empty(len(s.mo.data.vertices)*3,np.float32); s.mo.data.vertices.foreach_get('co',V); return V.reshape(-1,3).astype(float)
    def presa(s,c,asse,r,braccio,gira=0.,stretta=1.,u0=None,gomito=None):
        k=tuple(np.round(np.r_[c,asse,r,braccio,gira,stretta,u0 or 0.,gomito if gomito is not None else (0,0,0)],3)); s.mo.matrix_world=Matrix.Identity(4)
        if k==s.gia: return s
        s.gia=k; H=s.H; a=np.array(asse,float); a/=np.linalg.norm(a); F=np.array(braccio,float); F/=np.linalg.norm(F); v=np.cross(a,F) if s.dx else np.cross(F,a); H.piega_braccio=tuple(dB4(np.array(gomito,float)/np.linalg.norm(gomito)) if gomito is not None else dB4(F)); H.presa(v3(*c),dB4(a),dB4(v),r,stretta,0.,u0,gira)
        V=s._v(); G=(1.03,1.0,1.02,1.10,1.36,1.44,1.38,1.49,1.42,1.54,1.47,1.60,1.55,1.68,1.72,1.84); n,m=s.n,s.m
        for j in range(H.anelli): R=V[n+j*m:n+(j+1)*m]; o=R.mean(0); V[n+j*m:n+(j+1)*m]=o+(R-o)*GON4[j]/G[j]
        a,b=V[-2*m:-m].mean(0),V[-m:].mean(0); d=(b-a)/np.linalg.norm(b-a); V[-m:]+=d*s.manica*K
        s.mo.data.vertices.foreach_set('co',V.astype(np.float32).ravel()); s.mo.data.update(); return s
    def sposta(s,v,R=None,perno=None):
        M=Matrix.Translation(v3(*v))
        if R is not None: p=v3(*perno); M=M@Matrix.Translation(p)@R@Matrix.Translation(-p)
        s.mo.matrix_world=M; return s
    def via(s,si=True): s.mo.hide_render=bool(si)
# ---------- la molla della sonda: un filo avvolto che gira e avanza davvero, con la punta a ricciolo ----------
class Molla4:
    def __init__(s,massima=60.,r=.50,filo=.125,passo=.36,nome='molla_sonda'):
        s.r,s.filo,s.passo=r,filo,passo; s.n=int(massima/passo*12); s.k=6; k=s.k; m=cromo_sonda(); F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(s.n-1) for j in range(k)]; s.o=oggetto('molla4',[(0,0,0)]*(s.n*k),F,m); s.o['nome']=nome; s.mass=massima
        a=np.linspace(0,1,90); R_=np.interp(a,(0,.10,.24,.90,1.),(r,r*.45,.86,.86,.70)); z=np.interp(a,(0,.10,.24,1.),(0,.28,.62,2.35)); fi=np.interp(a,(0,.10,.24,1.),(0,.35,.80,3.15))*2*math.pi; s.c=tubo([Vector((q*math.cos(f),q*math.sin(f),h))*K for q,f,h in zip(R_,fi,z)],.150*K,10,m,'ricciolo4'); s.c['nome']=nome; s.O=[s.o,s.c]
    def posa(s,L,lungo,giro=0.):
        L=np.asarray(L,float); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]; via=lungo<.05; s.o.hide_render=s.c.hide_render=bool(via)
        if via: return
        q=np.minimum(np.linspace(0,s.mass,s.n),lungo); C=np.c_[[np.interp(q,l,L[:,j]) for j in range(3)]].T; t=np.gradient(L,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; T=np.c_[[np.interp(q,l,t[:,j]) for j in range(3)]].T; T/=np.linalg.norm(T,axis=1)[:,None]; D=np.array([1.,0,0]); N_=np.cross(D,T); N_/=np.linalg.norm(N_,axis=1)[:,None]; W=np.cross(T,N_)
        a=(q-lungo)/s.passo*2*math.pi+math.radians(giro); O=np.cos(a)[:,None]*N_+np.sin(a)[:,None]*W; E=C+s.r*O; th=np.arange(s.k)*2*math.pi/s.k; V=E[:,None]+s.filo*(np.cos(th)[None,:,None]*O[:,None]+np.sin(th)[None,:,None]*T[:,None]); V=V.reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
        c,u,n_,w=[(lambda v: Vector((v[0],-v[2],v[1])))(X[-1]) for X in (C,T,N_,W)]; M=Matrix((n_,w,u)).transposed().to_4x4(); M.translation=v3(*C[-1]); s.c.matrix_world=M@Matrix.Rotation(math.radians(giro),4,'Z'); s.punta=C[-1]
UV4=lambda P,z=2.2: np.c_[np.full(len(P),-z),np.asarray(P)[:,1],np.asarray(P)[:,0]]
PRO4=lambda n: 2.2-1.2*np.clip((np.arange(n)*.12-.6)/8.,0,1)**2*(3-2*np.clip((np.arange(n)*.12-.6)/8.,0,1))
# ---------- 1. f04_curva: la molla si ferma dove la curva sale, gira sul posto, scatta e passa ----------
FERMA4=[(33.9,21.75),(33.4,21.6),(30.5,20.75),(27.0,19.7),(23.6,18.65),(19.74,17.43)]
PASSA4=[(33.9,21.75),(33.4,21.6),(30.4,20.6),(27.0,19.35),(23.7,18.65),(21.2,19.2),(19.7,21.2),(18.7,23.6),(17.3,25.7),(15.2,26.9),(12.9,26.5),(11.3,24.5),(10.2,21.9),(8.8,19.5),(6.3,17.7),(2.6,16.8),(-2.6,16.5),(-6.5,16.6)]
def acqua_piena4(S,liv,fino_u=-2.2):
    acqua_vaso(S,liv,1.); m=np.maximum(S.zona,S.F.zona(S.man.quadri()+S.tub.quadri())); u=S.F.u0+(np.arange(S.F.w)+.5)*S.F.r; m=(m*(u>fino_u)[None,:]).astype(np.uint8); S.zona=m; S.F.mostra(S.F.livello(m,liv)); S.pelo2=S.c.pelo(liv,S.mp,.60,.86); return S
@ripresa
def f04_curva():
    Z,S=bagno_f04('taglio',C_SEZ); acqua_piena4(S,L_GIU); T=Tappo(S); lu=S.c.q[-1]; T.posa([(1+(1-u)/lu-x)*lu for (o_,x,q),u in zip(T.L,(-3.2,-7.4,-5.0,-9.2,-4.0,-6.3,-8.4,-2.4,-5.8))]); g,G=guaina(S); A0,B0=dolce4(FERMA4),dolce4(PASSA4); la=np.linalg.norm(np.diff(A0,axis=0),axis=1).sum(); M=Molla4(58.); LT=43.6
    def anim(f):
        i=f/1.25; k=va(i,18,22.5); giro=39.*i; lungo=la-2.35+4.6*va(i,18,24)+(LT-la-4.6+2.35)*va(i,23.5,49); tr=(1-va(i,17,18.5)); L=UV4(A0,PRO4(len(A0)))
        if k>0: n=len(B0); C=np.c_[[np.interp(np.arange(n),np.arange(len(A0)),A0[:,j],right=np.nan) for j in (0,1)]].T; fu=np.isnan(C[:,0]); C[fu]=B0[fu]; w=(k*np.clip(np.arange(n)/40.,0,1))[:,None]; w[fu]=1; L=UV4(C*(1-w)+B0*w,PRO4(n))
        e=tr*np.array([0,.10*math.sin(i*2.1),.13*math.sin(i*1.7+1)]); L=L+np.clip(np.arange(len(L))/90.,0,1)[:,None]*e; M.posa(L,lungo+tr*.10*math.sin(i*2.6),giro)
    return dict(n=63,anim=anim,camp=8,lastra=40,mobili=M.O,mar=.02,fuori_no=('sonda',))
# ---------- 2. f04_manovella: la sinistra tiene il manico nero, la destra tira su la manovella, e la molla rientra della stessa misura ----------
TIRA4=19.
def sonda_in_aria4(S,gradi,dove):
    G,A,giu,d=sonda_intera4(S); L,L2=forma4(S,47.); top=L[0]; M=Matrix.Translation(v3(*dove))@Matrix.Rotation(math.radians(gradi),4,'X')@Matrix.Translation(-top); [setattr(o,'matrix_world',M@o.matrix_world) for o in G]; C=A[0].parent
    cm=lambda p: np.array([p[0],p[2],-p[1]])/K
    def su(alto,an): giu(20.5-alto,an); C.matrix_world=M@C.matrix_world
    asse=cm(M.to_3x3()@d)*K; fine=cm(M@L[-1]); vf=cm((M@L[-1])-(M@L[-2])); vf/=np.linalg.norm(vf); return dict(G=G,A=A,C=C,su=su,asse=asse,cima=np.array(dove,float),fine=fine,vf=vf,M=M,O=G+A,e=lambda x,y,z: cm(C.matrix_world@Vector((x*K,y*K,z*K))))
def appesa4(p,v,lungo,giu=1.):
    a0=math.atan2(v[1],-v[2]); n=80; s=np.linspace(0,1,n); a=a0-giu*math.radians(100)*min(1.,(lungo/20.)**1.6)*s**1.25; h=lungo/(n-1); P=[np.array(p,float)]
    for q in a[:-1]: P.append(P[-1]+h*np.array([0,math.sin(q),-math.cos(q)]))
    return np.array(P)
CMV4=eval(os.environ.get('CMV4') or '((165,60,84),(0,56,84),51,11,(0,56,84))')
@ripresa
def f04_manovella():
    from types import SimpleNamespace; Z,_=bagno_f04('niente',CMV4); [Z.mostra(i,False) for i in Z.P if i.split('.')[0]=='t' and i!='t.placca']; S=SimpleNamespace(P=Piano((0,0,0),(0,0,1),(0,1,0),(-1,0,0))); Q=sonda_in_aria4(S,48.,(-2.2,64.,94.)); M=Molla4(24.); d=Q['asse']; AN=math.radians(90); Q['su'](1.5,AN)
    L_=Mano4('left').presa(Q['cima']-d*4.4,d,1.70,(-.40,-.62,.68)); R_=Mano4('right').presa(Q['e'](10.5,0,11.1),d,1.50,(.30,-.22,.92))
    def anim(f):
        i=f/1.25; k=va(i,5,42); Q['su'](1.5+TIRA4*k,AN); R_.sposta(d*TIRA4*k); l=TIRA4*(1-k); M.posa(appesa4(Q['fine']-Q['vf']*.3,Q['vf'],l+.3),l+.3)
    return dict(n=63,anim=anim,camp=8,lastra=52,mobili=Q['A']+M.O+R_.O,mar=.02,fuori_no=('mano','sonda','manovella4','asta4','molla_sonda'))
# ---------- 3. f04_mani: la ventosa con due mani. Il water è tagliato: si vede che cosa fanno le mani, e che cosa succede dentro ----------
CMA4=eval(os.environ.get('CMA4') or '((150,56,40),(0,39.5,35),42,10,(0,36,34))'); CORSA4=2.772
@ripresa
def f04_mani():
    Z,S=bagno_f04('taglio',CMA4); con_acqua_sez(S,L_GIU+1,21.5); T=Tappo(S); V=VentosaTaglio(S.P); a=math.radians(-V_A); ax=np.array([0,math.cos(a),math.sin(a)]); b0=np.array([0,V_V,V_U]); R_,L_=Mano4('right'),Mano4('left'); cR,cL=b0+ax*42.6,b0+ax*32.4; FR,FL=(.34,.20,.92),(-.34,.08,.94)
    def anim(f):
        i=f/1.25; q=f if i<31.9 else 0.; g=sm(fra(q,2,16))-1.25*sm(fra(q,18,28))+.25*sm(fra(q,30,39)); V.posa(V_U,V_V,V_A,g); r=sm(fra(q,4,18))-1.25*sm(fra(q,20,30))+.25*sm(fra(q,31,39.5)); liv=L_GIU+1-.35*g; acqua_vaso_posa(S,liv,21.2+2.2*r if r>0 else 21.2+4.6*r); a_,b_=V.maschera(S.F,liv); S.F.mostra(np.maximum(S.F.M*a_,b_)); T.posa(1.5*r,.10*r)
        for m,c,F,x,t0 in ((L_,cL,FL,-1.,32.),(R_,cR,FR,1.,33.5)): v=1-va(i,t0,t0+8.) if i>31.9 else 0.; st=.12+.88*va(i,t0+6.5,t0+10.) if i>31.9 else 1.; m.presa(c,ax,1.12,F,0.,st); m.sposta(np.array([x*9*v,15*v,34*v])-ax*CORSA4*g); m.via(v>.985)
    return dict(n=56,anim=anim,camp=8,lastra=40,mobili=lambda f:[V.o,V.h,S.F.o]+L_.O+R_.O,bordo=(.0,1,.0,1),mar=.03,fuori_no=('mano','ventosa_wc'))
@ripresa
def f04_intero2(): Z,S=bagno_f04('intero',CMA4); V=VentosaTaglio(S.P); V.posa(V_U,V_V,V_A,0.); return dict(n=1,anim=lambda f:None,camp=10,lastra=44)
# ---------- 4. f04_gira: una mano tiene fermo il tubo, l'altra gira la manovella verso destra. Vista dall'alto, come la vede chi lavora ----------
CGI4=eval(os.environ.get('CGI4') or '((-57,167,119),(-10.6,86,41.7),45,11,(-3,84,47))'); FUO4=11.5
@ripresa
def f04_gira():
    Z,S=bagno_f04('intero',CGI4); pelo_dentro(Z,[S.dentro],(0,L_GIU,42),grigia()); G,A,giu,d=sonda_intera4(S); C=A[0].parent; cm=lambda p: np.array([p[0],p[2],-p[1]])/K; top=cm(forma4(S,47.)[0][0]); ax=cm(d)*K; A0=math.radians(160); e=lambda: cm(C.matrix_world@Vector((10.5*K,0,11.1*K)))
    L_=Mano4('left').presa(top-ax*4.4,ax,1.70,(-.42,.10,.90)); giu(20.5-FUO4,A0); p0=e(); R_=Mano4('right').presa(p0,ax,1.50,(.46,.14,.88))
    def anim(f):
        i=f/1.25; giu(20.5-FUO4-9.*va(i,17,47),A0-2*math.pi*i/16.); R_.sposta(e()-p0)
    return dict(n=61,anim=anim,camp=8,lastra=52,mobili=A+R_.O,mar=.02,fuori_no=('mano','manovella4','asta4'))
# ---------- 5. f04_attrezzi: gli attrezzi in fila, su un telo, uno per volta ----------
def gira_tutto4(O,R): [setattr(o,'matrix_world',W0@R@W0.inverted()@o.matrix_world) for o in O if o.parent is None]
def guanti_fila4():
    for x,g,q in ((-7.4,7.,1),(7.4,-7.,-1)): A_,c=attrezzo('guanto9'); c.matrix_basis=W0@Matrix.Translation((x,0,0))@Matrix.Rotation(math.radians(g),4,'Y')@Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Diagonal((q,1,1,1))
def occhiali_fila4():
    n=84; t=np.arange(n)*2*math.pi/n; c,q=np.cos(t),np.sin(t); x=8.0*np.sign(c)*np.abs(c)**(2/2.7); y=4.0*np.sign(q)*np.abs(q)**(2/2.3); y=y+np.where(y<0,1.5*np.exp(-(x/1.8)**2),0); abb=lambda X: -.028*X*X
    L=[(.90,.9),(.96,1.0),(1.0,.75),(1.02,.0),(1.05,-1.5),(1.10,-2.5),(1.08,-2.9),(1.0,-2.7),(.96,-1.4),(.93,.0),(.90,.55)]; k=len(L); V=[(X*a,Y*a+4.5,z+abb(X*a)) for a,z in L for X,Y in zip(x,y)]; F=[(i*n+j,i*n+(j+1)%n,((i+1)%k)*n+(j+1)%n,((i+1)%k)*n+j) for i in range(k) for j in range(n)]
    e=vuoto_cm('occhiali_f'); e.matrix_basis=W0.copy(); rete_cm('om_corpo',V,F,mat('pvc_om',c=(.40,.52,.60),r=.26,coat=.4,sss=.1)[0],'occhiali',40,e); m=8; V=[(X*.92*r,Y*.92*r+4.5,.72+abb(X*.92*r)) for r in np.linspace(1/m,1,m) for X,Y in zip(x,y)]+[(0,4.5,.72)]; F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m-1) for j in range(n)]+[(m*n,j,(j+1)%n) for j in range(n)]; l=rete_cm('om_lente',V,F,chiaro('lente_om',(.60,.72,.82),.30),'occhiali',60,e); l.visible_shadow=False
    P=np.array([(8.5,-3.4),(9.6,-5.6),(9.8,-8.6),(8.0,-11.6),(4.2,-13.2),(0,-13.6),(-4.2,-13.2),(-8.0,-11.6),(-9.8,-8.6),(-9.6,-5.6),(-8.5,-3.4)]); P=dolce4(P,.35); T_=np.gradient(P,axis=0); T_/=np.linalg.norm(T_,axis=1)[:,None]; N_=np.c_[-T_[:,1],T_[:,0]]*.09; h=np.interp(np.arange(len(P)),(0,18,len(P)-19,len(P)-1),(4.5,1.35,1.35,4.5)); V=[]
    for (a,b),(u,w),y0 in zip(P,N_,h): V+=[(a+u,y0-1.2,b+w),(a+u,y0+1.2,b+w),(a-u,y0+1.2,b-w),(a-u,y0-1.2,b-w)]
    rete_cm('om_elastico',V,[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(len(P)-1) for j in range(4)],mat('elast_om',c=(.014,.014,.016),r=.85)[0],'occhiali',30,e)
def stracci_fila4():
    D=np.load(QUI+'panno.npz'); P=D['P'][30]; z0=float(D['zf'])
    for x,z,a,b,r,col in ((-7.6,-1.5,.60,.70,1.7,'#2f79b8'),(7.8,1.8,.66,.56,.55,'#c9c2ae')): t,_,_=panno_ogg(col); q=P.copy(); q[:,2]=(np.maximum(q[:,2],z0+.03)-z0)*.62; forma(t,[q],0); t.scale=(a,b,.8); t.rotation_euler=(0,0,r); t.location=v3(x,.1,z)
def sacco_fila4():
    L=[(0,.10),(5.,.12),(8.8,.35),(11.2,2.2),(12.0,6.),(11.8,11.),(11.2,16.),(10.9,20.),(11.1,21.6),(11.9,22.3),(12.8,21.6),(13.1,19.6),(12.9,17.2)]; L=dolce4(L,.55); L[0]=(0,.10); L[:,0]=np.maximum(0,L[:,0]); n=150; t=np.arange(n)*2*math.pi/n; V=[]; f=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]
    for (r,h),q in zip(L,f): w=min(1.,r/9.); rr_=np.array([r*(1+w*(.085*rum(1.5*math.cos(a),1.5*math.sin(a),q*.055,2)+.030*rum(3.2*math.cos(a),3.2*math.sin(a),q*.09+5,2))) for a in t]); hh=np.array([h+w*min(1.,h/14.)*(.9*rum(1.6*math.cos(a)+9,1.6*math.sin(a),q*.05)) for a in t]); V+=list(zip(rr_*np.cos(t),hh,rr_*np.sin(t)))
    m,nd=mat('sacco4',c=(.014,.015,.017),r=.27,coat=.30,spec=.5); p=nd('ShaderNodeTexCoord').outputs['Object']; w=nd('ShaderNodeTexNoise',{'Vector':p,'Scale':.55,'Detail':6.,'Distortion':1.4}); b=nd('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.55,'Distance':.5}); nd.su('Normal',b.outputs[0]); e=vuoto_cm('sacco_f'); e.matrix_basis=W0.copy(); o=oggetto('sacco4',V,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(L)-1) for j in range(n)],m); o.parent=e; o.matrix_parent_inverse=Matrix.Identity(4)
def brocca_fila4(): A_,c=attrezzo('brocca'); c.matrix_basis=W0; [setattr(o,'hide_render',True) for o in A_.oggetti('a.brocca') if o.type=='MESH' and o.material_slots and o.material_slots[0].material.name.startswith('acqua')]
def secchio_fila4(): secchio('#2f6fb0')
def ventosa_fila4(): o=ventosa_wc(); bpy.context.view_layer.update(); gira_tutto4([o],Matrix.Rotation(math.radians(-7.6),4,'X'))
def sonda_fila4():
    from types import SimpleNamespace; S=SimpleNamespace(P=Piano((0,0,0),(0,0,1),(0,1,0),(-1,0,0))); G,A,giu,d=sonda_intera4(S); giu(20.5-1.5,math.radians(90)); q=np.array(FINE4,float); v=np.array((-math.cos(PUN4),math.sin(PUN4))); M=Molla4(9.); M.posa(UV4(np.array([q-.3*v+v*s for s in np.arange(0,9.,.12)])),6.2,40.); bpy.context.view_layer.update()
    a=np.array([0.,d.z,-d.y]); a/=np.linalg.norm(a); p=np.array([0.,-a[2],a[1]]); B=np.c_[a,p,[1.,0,0]]; R=np.eye(4); R[:3,:3]=np.c_[[-1.,0,0],[0,0,1.],[0,1.,0]]@B.T; C=A[0].parent; [setattr(o,'matrix_world',W0@Matrix(R.tolist())@W0.inverted()@o.matrix_world) for o in G+[C]+M.O]
fila_attrezzi('f04_attrezzi',[('guanti',guanti_fila4,dict(dritto=True)),('occhiali',occhiali_fila4,dict(dritto=True,tilt=17)),('straccio',stracci_fila4,dict(dritto=True)),('sacco',sacco_fila4,dict(dritto=True)),('brocca',brocca_fila4),('secchio',secchio_fila4,dict(dritto=True)),'cacciavite_taglio',('ventosa_wc',ventosa_fila4,dict(gira=0)),('sonda',sonda_fila4,dict(dritto=True))])
# ---------- 6. f04_brocca, rifatta: la mano prende l'acqua con la brocca e la versa nel secchio. Gli stracci sono già per terra ----------
STRACCI4=(((-19,33),(.72,.9),1.7,'#2f79b8'),((-9,62),(1.0,.7),.5,'#c9c2ae'),((12,61),(.95,.7),2.7,'#2f79b8'),((20,32),(.72,.9),1.4,'#c9c2ae'))
def straccio4(x,z,a,b,r,col): D=np.load(QUI+'panno.npz'); P=D['P'][30]; z0=float(D['zf']); t,_,_=panno_ogg(col); q=P.copy(); q[:,2]=(np.maximum(q[:,2],z0+.03)-z0)*.62; forma(t,[q],0); t.scale=(a,b,.8); t.rotation_euler=(0,0,r); t.location=v3(x,.2,z); t['nome']='straccio'; return t
def stracci_posati4(L=STRACCI4): return [straccio4(x,z,a,b,r,col) for (x,z),(a,b),r,col in L]
class Getto4:
    def __init__(s,m,n=14,q=34): s.n,s.q=n,q; s.o=oggetto('getto_b4',[(0,0,0)]*(n*q),[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(q-1) for j in range(n)]+[tuple(range(n))[::-1],tuple((q-1)*n+j for j in range(n))],m); s.o['nome']='acqua'
    def posa(s,l,fondo,testa,coda,i):
        s.o.hide_render=bool(testa-coda<.04)
        if s.o.hide_render: return
        v0=np.array([-26.,-22.]); H=l[1]-fondo; T_=(v0[1]+math.sqrt(v0[1]**2+2*981*H))/981.; t=np.linspace(coda,testa,s.q)*T_; X=l[0]+v0[0]*t; Y=l[1]+v0[1]*t-490.5*t*t; Z_=l[2]+0*t; r=1.25*(1-.45*t/T_)*np.clip(np.minimum(t-t[0],t[-1]-t)/(.10*T_)+.25,0,1)**.5; a=np.arange(s.n)*2*math.pi/s.n
        w=1+.14*np.sin(3*a[None]+t[:,None]*60-i*1.9)+.07*np.sin(5*a[None]-t[:,None]*90+i*2.7); V=np.stack([X[:,None]+r[:,None]*w*np.cos(a)[None]*.75,np.broadcast_to(Y[:,None],w.shape),Z_[:,None]+r[:,None]*w*np.sin(a)[None]*1.9],-1).reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
CBR4=eval(os.environ.get('CBR4') or '((-16,132,127),(15.5,22.5,45),38,8,(4,34,42))'); SEB4=(47.,47.)

def via_brocca4(u,liv,k):
    P=[(0.,(88.,66.,14.) if k==0 else (54.,51.,20.)),(8.,(8.,liv+5.6,-30.)),(13.,(7.,liv+1.5,-56.) if k==0 else (6.2,liv+2.2,-55.)),*(((15.6,(6.4,liv+10.5,-40.)),) if k else ()),(19.5,(10.,liv+25.,34.)),(26.5,(54.,48.,34.)),(31.,(48.5,32.5,-60.)),(34.5,(48.5,32.5,-74.)),(40.,(54.,51.,20.) if k==0 else (112.,72.,20.))]
    for (a,A_),(b,B_) in zip(P,P[1:]):
        if u<=b or b==40.: q=(u-a)/(b-a); w=q*q if b==15.6 else 1-(1-q)**2 if a==15.6 else sm(q); return np.array(A_)*(1-w)+np.array(B_)*w
@ripresa
def f04_brocca():
    Z,S=bagno_f04('intero',CBR4); am=grigia(); w=pelo_dentro(Z,[S.dentro],(0,L_ALTO,42),am); G=carte_su(L_ALTO); stracci_posati4(); XS,ZS=SEB4; se=secchio('#a3231b'); se.matrix_world=Matrix.Translation(v3(XS,0,ZS))@Matrix.Rotation(-.5,4,'Z'); A_,c=attrezzo('brocca'); O=A_.oggetti('a.brocca'); J=Getto4(am)
    V,F=tornio([(.001,0.),(.5,0.),(1.,0.)],56); ws=oggetto('acqua_se',V,F,am); ws['nome']='acqua'; bpy.context.view_layer.update(); piena=min((o for o in O if o.type=='MESH' and o.material_slots and o.material_slots[0].material.name.startswith('acqua')),key=lambda o:len(o.data.vertices),default=None)
    base=lambda x,y,ro,dz=0.: W0@Matrix.Translation((x,y,ZS-1.-dz))@Matrix.Rotation(math.pi,4,'Y')@Matrix.Rotation(math.radians(ro),4,'Z'); c.matrix_basis=W0; bpy.context.view_layer.update()
    ma=min((o for o in O if o.type=='MESH' and o is not piena),key=lambda o: np.ptp([(o.matrix_world@Vector(q)).y for q in o.bound_box])); B=np.empty(len(ma.data.vertices)*3,np.float32); ma.data.vertices.foreach_get('co',B); W_=np.array(ma.matrix_world); B=B.reshape(-1,3)@W_[:3,:3].T+W_[:3,3]; B=np.c_[B[:,0],B[:,2]]/K; aj=np.array([.884,.468]); nj=np.array([-.468,.884]); h=B@nj; q=B[h>h.max()-1.5]; hc=nj*(h.max()-.8)+aj*float((q@aj).mean())
    R_=Mano4('right'); print('manico brocca',hc.round(1),'lungo',np.ptp(q@aj).round(1),flush=True)
    def mano(x,y,ro,dz=0.):
        R3=(Matrix.Rotation(math.pi,3,'Y')@Matrix.Rotation(math.radians(ro),3,'Z')); g3=lambda v: np.array(R3@Vector((v[0],v[1],0.))); a3=g3(aj); n3=g3(-nj); al=math.radians(10); R_.presa(g3(hc)+np.array([x,y,ZS-1.-dz]),a3,.85,-n3*math.sin(al)+np.array([0,0,math.cos(al)]),0.,1.,None,(.30,.12,.95))
    def anim(f):
        i=min(79.99,f/1.25); k=int(i//40); u=i-40*k; y0=mix(L_ALTO,L_GIU,k/2); liv=y0-(L_ALTO-L_GIU)/2*va(u,8.,14.5); pelo_dentro(Z,[S.dentro],(0,liv,42),am,vecchio=w); x,y,ro=via_brocca4(u,liv,k)
        for o,(cx,cz,r,q) in zip(G,CARTE): o.location=v3(cx*(1-.05*(L_ALTO-liv)),liv-r*AFF,42+(cz-42)*(1-.05*(L_ALTO-liv)))
        dz=3.2*va(u,2.,8.)*(1-va(u,17.,24.)) if k else 0.; M=base(x,y,ro,dz); c.matrix_basis=M; mano(x,y,ro,dz)
        if piena is not None: piena.hide_render=not(12.<=u<32.5)
        hs=1.2+5.2*(k+va(u,31.,36.)); ws.hide_render=hs<1.3; ws.matrix_world=Matrix.Translation(v3(XS,hs,ZS))@Matrix.Diagonal((.93+.0125*hs,.93+.0125*hs,1,1)); J.posa(np.array([x-.4,y+.7,ZS-1.]),hs,va(u,29.4,31.4),va(u,34.,36.),i)
    return dict(n=100,anim=anim,camp=8,lastra=44,mobili=O+[w,ws,J.o]+G+R_.O,mar=.02,fuori_no=('mano','brocca'))
# ---------- 7. f04_asciuga: la mano asciuga l'acqua per terra (0-34). Alla fine del lavoro le due mani tolgono gli stracci (36-64). Il water si vede solo in basso: va bene sia prima (pieno) sia dopo (libero) ----------
CAS4=eval(os.environ.get('CAS4') or '((26,78,152),(6,3,58),47,9,(4,6,50))')
def strada4(P,i):
    if i<=P[0][0]: return np.array(P[0][1],float)
    for (a,A_),(b,B_) in zip(P,P[1:]):
        if i<=b: w=sm((i-a)/float(b-a)); return np.array(A_,float)*(1-w)+np.array(B_,float)*w
    return np.array(P[-1][1],float)
STRACCI7=(((-25.5,33),(.72,.9),1.7,'#2f79b8'),((-9,65.5),(1.0,.7),.5,'#c9c2ae'),((12.5,64.5),(.95,.7),2.7,'#2f79b8'),((23.8,32),(.72,.9),1.4,'#c9c2ae'))
class Bagnato4:
    def __init__(s,c):
        m=bpy.data.materials.new('bagnato4'); m.use_nodes=True; q=m.node_tree; q.nodes.clear(); b=q.nodes.new('ShaderNodeBsdfTransparent'); b.inputs[0].default_value=(.47,.47,.49,1); u=q.nodes.new('ShaderNodeOutputMaterial'); q.links.new(b.outputs[0],u.inputs[0]); fo=(1.30,.86,.25)
        s.sotto=PozzaT((c[0],.03,c[2]),5,m,forma=fo,alto=.012); s.sopra=PozzaT(tuple(c),5,acqua(sporca=.07,nome='acqua_pozza',tinta=(.50,.47,.35)),forma=fo,alto=.26); s.O=[s.sotto.o,s.sopra.o]; C=bpy.data.collections.new('solo_pozza4'); C.objects.link(s.sopra.o)
        for x in (34.,42.5):
            l=bpy.data.lights.new('riflesso4','AREA'); l.shape='RECTANGLE'; l.size,l.size_y=.62,1.9; l.energy=float(os.environ.get('RIF4') or 60.); l.color=(.93,.97,1.); o=bpy.data.objects.new('riflesso4',l); o.location=v3(x,45,4); o.rotation_euler=(v3(x,45,60)-v3(x,45,4)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); o.visible_camera=False; o.light_linking.receiver_collection=C
    def posa(s,r): s.sotto.posa(r); s.sopra.posa(r)
@ripresa
def f04_asciuga():
    Z,S=bagno_f04('intero',CAS4); T=stracci_posati4(STRACCI7); PC=np.array([33.,.05,57.]); w=Bagnato4(PC); m_=straccio4(0,0,.92,.70,.9,'#dcd8cc'); H0=np.array([0,3.1,0.])
    R_=Pugno9('right').presa(H0,(-1,0,-.15),1.3,(.62,.36,.70),pol=POL9); L_=Pugno9('left').presa(H0,(1,0,-.15),1.3,(-.62,.36,.70),pol=POL9)
    KR=[(36,(68,18,86)),(42.5,(23.8,0,32)),(44,(23.8,0,32)),(52,(14.,2.0,63.)),(53.5,(14.,2.0,63.)),(62,(72,20,88))]; KL=[(36,(-62,18,82)),(42.5,(-25.5,0,33)),(44,(-25.5,0,33)),(52,(-10.,2.0,64.)),(53.5,(-10.,2.0,64.)),(62,(-68,20,84))]
    def anim(f):
        i=f/1.25; t=min(1.,max(0.,fra(i,7.,28.))); e=1-va(i,1,7)+va(i,28.5,34); R=10.*(1-t)**.85; a=-2.3+2*math.pi*2.4*t; p=np.array([PC[0]+1.15*R*math.cos(a)+38*e,15*e,PC[2]+.72*R*math.sin(a)+24*e]); p[1]+=1.5*sm((38-p[0])/8.); w.posa(11.5*(1-sm(fra(i,8.,27.))))
        uno=i<35.; m_.hide_render=not(uno and e<.985); m_.location=v3(p[0],p[1]+.2,p[2]); m_.rotation_euler=(0,0,.9+.18*math.sin(a))
        gi=5.*math.sin(math.pi*min(1.,max(0.,fra(i,44,52)))); r=strada4(KR,i); l=strada4(KL,i); r[0]=r[0]+gi if not 44<i<52 else 23.8+(14.-23.8)*sm((fra(i,44,52)-.30)/.70)+gi; l[0]=l[0]-gi if not 44<i<52 else -25.5+(-10.+25.5)*sm((fra(i,44,52)-.30)/.70)-gi; R_.sposta(p if uno else r); R_.via((uno and e>.985) or i>61.5 or 34.<i<36.2); L_.sposta(l); L_.via(uno or i<36.2 or i>61.5)
        for k,(o,((x,z),_,_,_)) in enumerate(zip(T,STRACCI7)):
            d=np.array([x,0.,z]); q=l if k<2 else r
            if k in(0,3) and i>43.9: d=q
            elif k in(1,2) and i>53.4: d=d+q-np.array((KL if k==1 else KR)[4][1])
            o.location=v3(d[0],d[1]+.2,d[2]); o.hide_render=bool(i>61.5); o.scale.z=.8-.48*va(i,46.5,51.5) if k in(1,2) else .8
    return dict(n=82,anim=anim,camp=8,lastra=48,mobili=lambda f: [m_]+w.O+R_.O if f<44 else T+R_.O+L_.O,mar=.02,fuori_no=('mano','straccio'))
