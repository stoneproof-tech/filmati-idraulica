




exec(compile(open('/home/claude/corso/lezioni/O04/mani18.py').read(),'mani18.py','exec'),globals())
class Due18(Pizzico18):
    solo=True
    def pizzico(s,r,da=None):
        k=round(r,2)
        if da is None and k not in s._p: s.solo=False; g=Pizzico18.pizzico(s,r); s._p.pop(k,None); s.solo=True; return Pizzico18.pizzico(s,r,g)
        return Pizzico18.pizzico(s,r,da)
    def due(s,g):
        if not s.solo: return Pizzico18.due(s,g)
        R=s.pugno((78,82,48),g[:5]); R.update({f+x:rot4('x',-a) for f,q in (('index-finger',g[5:8]),('middle-finger',MEDIO18)) for x,a in zip(('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal'),q)}); (a,ta,va),(b,tb,vb)=[s.polpastrello(R,d) for d in ('thumb','index-finger')]; L=np.linalg.norm(b-a); u=(b-a)/L; t=ta+tb; t-=u*(t@u); t/=np.linalg.norm(t); c=(a+b)/2
        M=s.S.posa(R); q=lambda *N: np.array([M[s.S.nomi.index(x)][:3,3]*100 for x in N])-c; P=q('thumb-metacarpal','thumb-phalanx-proximal','thumb-phalanx-distal','thumb-tip'); I=q('index-finger-phalanx-proximal','index-finger-phalanx-intermediate','index-finger-phalanx-distal','index-finger-tip')
        def lato(Q,h): k=-(Q@t); w=Q@u; o=np.argsort(k); return float(np.interp(h,k[o],w[o]))
        stretto=sum(max(0.,AMPIO18-(lato(I,h)-lato(P,h)))**2 for h in (1.0,1.6,2.2,2.8))
        return R,c,u,t,L,(va@u,vb@u,-1.+.5*stretto,0.,ta@tb)
AMPIO18=3.5
MEDIO18=(88,98,60)
ASSE_T=(.996,.087,0); DITO_T=dita18(ASSE_T,(.09,-.17,1.)); BRA_T=(.62,.16,.77); PUN_T=.50
PASSO18=.15; SU18=.75; G18=25.
chiave18=lambda an: Vector((math.cos(math.radians(-38+.42*(an-60)))*.96,.28,-math.sin(math.radians(-38+.42*(an-60)))*.96)).normalized()
gira18=lambda g: Vector((math.cos(math.radians(g)),0,-math.sin(math.radians(g))))
tra18=lambda i,a,b: sm(min(1.,max(0.,fra(i,a,b))))
def prese18(i,T,da,a):
    if i<=T[0][0]: return da,0.,0.
    for k,(x,y) in enumerate(T):
        if i<=y: e=tra18(i,x,y); return da+(a-da)*e,(k+e)*(a-da),0.
        if k+1<len(T) and i<T[k+1][0]: u=(i-y)/(T[k+1][0]-y); return a+(da-a)*tra18(u,.12,.88),(k+1)*(a-da),math.sin(math.pi*u)**.6
    return a,len(T)*(a-da),0.
def in_cm18(Z,n): return Z.Pre[n].inverted()@Z.P[n].matrix_basis
def verso18(M): v=M.to_3x3()@Vector((1,0,0)); return math.degrees(math.atan2(-v.z,v.x))
def vicino18(a,b): return b+(a-b+180)%360-180
C_SIN18=((-21,121,47),(5.4,92.6,7.4),42,7,(0,96,6.5))
def gomito18(an,neutro=75.,az=-14.,su=.46,segue=.5): q=math.radians(az+segue*(an-neutro)); k=math.sqrt(1-su*su); return (k*math.cos(q),su,-k*math.sin(q))
_lav18=lavabo_scena
def lavabo_scena(cam=None,via=0,forza=1.0,nome='D02'):
    Z=_lav18(cam,via,forza,nome); q=quota(3.5,7.8,99.0) or 85.; Z.E['mix.placchetta']=posa_cm(3.5,q+.135,7.8,25,0)
    if via>0: Z.metti('mix.placchetta',Z.E['mix.placchetta'])
    return Z
@ripresa
def d02_placchetta():
    Z=lavabo_scena(((-13,93.5,46),(4.4,96.9,8),56,7,(0,97.8,7.4))); A,c=attrezzo('cacciavite_taglio'); N='mix.placchetta'; MW=Z.MW[N]; H=Pugno18('right',1.12); H2=Due18('right'); a_=Vector((.960,.085,.265)).normalized(); X_=(Vector((0,1,0))-a_*a_.y).normalized(); R=Matrix((X_,a_,X_.cross(a_))).transposed().to_4x4(); AT=A.oggetti('a.cacciavite_taglio')

    sin_=Vector((-.55,97.85,7.42)); al=lambda g: Matrix.Translation(sin_)@Matrix.Rotation(-math.radians(g),4,'Y')@Matrix.Translation(-sin_)@MW

    M0=al(3.2); p0,q0,_=M0.decompose(); PA=[p0,p0+Vector((.9,-1.0,5.5)),p0+Vector((0.,-1.8,15.)),p0+Vector((16.,.6,18.)),p0+Vector((30.,4.,14.))]; IN=MW.to_3x3().inverted(); as_=IN@Vector(ASSE_T).normalized(); di_=IN@Vector(DITO_T).normalized()
    def curva(t):
        Q=[Vector(x) for x in PA]
        while len(Q)>1: Q=[x.lerp(y,t) for x,y in zip(Q,Q[1:])]
        return Q[0]
    def anim(f):
        i=f/1.25; v=tra18(i,1.2,8.2); e=tra18(i,8.2,10.); w=tra18(i,10.2,14.6)*(1-tra18(i,17.,18.6)); u=tra18(i,16.2,21.6); g=(11.5*e+20*tra18(i,10.2,14.6))*(1-tra18(i,16.6,18.6))+3.2*tra18(i,16.6,18.6); x=.66-.28*e; ta=Vector((x,97.85,7.39+.38*math.sin(math.radians(28*w)))); d=(1-v)*20+23*u; Q=Matrix.Translation(ta+a_*d)@R@Matrix.Rotation(math.radians(28*w),4,'Y'); c.matrix_basis=W0@Q
        if i<28: Z.metti(N,al(g))
        else: t=tra18(i,28,41); Z.metti(N,Matrix.Translation(curva(t))@q0.to_matrix().to_4x4() if i<41 else Z.E[N])
        H.tiene(ta+a_*(d+14.6),-a_,(.10,.86,.50),Vector((.74,.22,.64)).normalized(),lungo=60.); fuori=i<1.3 or i>21.5; H.H.mo.hide_render=fuori; [setattr(o,'hide_render',fuori) for o in AT]
        m=in_cm18(Z,N); r3=m.to_3x3(); via=1-tra18(i,22.,27.); H2.tieni(m@Vector((0,PUN_T,0)),r3@as_,r3@di_,.56,BRA_T,via=tuple(Vector((21,4,12))*via),apre=1-tra18(i,26.2,27.8),lungo=60.); H2.H.mo.hide_render=i<22.3 or i>40.9
    return dict(n=58,anim=anim,camp=10,lastra=48,mobili=lambda f:(AT+H.O if f<28 else H2.O)+Z.oggetti(N),mar=.03,fuori_no=('mano','cacciavite_taglio'))
@ripresa
def d02_leva():
    Z=lavabo_scena(C_SIN18,via=1); Z.svita('mix.grano',.8); H=Pizzico18('right'); N='mix.leva'; IN=Z.MW[N].inverted(); lo=IN@Vector((0,99.30,11.6)); asse=IN.to_3x3()@Vector((0,-1,.10)); dito=IN.to_3x3()@Vector((-1,.06,0))
    def anim(f):
        i=f/1.25; Z.viaggio(N,tra18(i,5.2,33.2),Z.E[N],9.0,9.0); M=in_cm18(Z,N); m=M.to_3x3(); via=1-tra18(i,.4,4.6); vb=tra18(i,35.,40.6); ap=max(1-tra18(i,3.6,5.1),tra18(i,33.4,35.)); H.tieni(M@lo,m@asse,m@dito,.62,(.42,.30,.86),via=tuple(Vector((18,8,18))*via+Vector((15,7,17))*vb),apre=ap,lungo=60.); H.H.mo.hide_render=i<.3 or i>40.7
    return dict(n=52,anim=anim,camp=10,lastra=48,mobili=Z.oggetti(N)+H.O,mar=.035,fuori_no=('mano',))
@ripresa
def d02_scarica():
    Z=importa('D02',togli=('asciugamano','lavabo.acqua','lavabo.mulinello')); luce_bagno(); cam_cm(*C_APRE); J=getto_vasca(); H=Pizzico18('left'); I_=W0.inverted(); M0=Z.MW['mix.leva'].copy()
    def anim(f):
        i=f/1.25; t=tra18(i,5.,11.4); leva_alza(Z,t); fo=sm(fra(f,9,12))*(1-.93*sm(fra(f,22,46))); fo=fo if f<50 else 0; getto_vasca_posa(J,f,fo,testa=min(1,max(.03,fra(f,9,12))),coda=0 if f<47 else sm(fra(f,47,50)))
        bpy.context.view_layer.update(); T=(I_@Z.P['mix.leva'].matrix_world)@M0.inverted(); R=T.to_3x3(); via=1-tra18(i,1.9,4.7); vb=tra18(i,12.6,19.2); ap=max(1-tra18(i,3.9,5.1),tra18(i,11.6,12.8)); H.tieni(T@Vector((-.15,99.40,13.0)),R@Vector((0,-1,-.12)),R@Vector((1,.02,-.22)),.60,(-.72,.34,.60),via=tuple(Vector((-22,12,10))*via+Vector((-24,14,12))*vb),apre=ap,lungo=60.); H.H.mo.hide_render=i<1.9 or i>19.1
    return dict(n=60,anim=anim,camp=10,lastra=48,mobili=lambda f:(Z.oggetti('mix.leva') if f<17 else [])+(H.O if f<26 else [])+[J[0][0]]+J[1],mar=.025,svelti=[(6,10)],fuori_no=('mano',))
@ripresa
def d02_calotta():
    Z=lavabo_scena(C_SIN18,via=2); H=Pizzico18('right'); N='mix.calotta'; MW=Z.MW[N]; T=[(5,11.4),(15.4,21.6),(25.4,31.2)]; A0,A1=24.,86.; GI=3*(A1-A0)/360.; lo=MW.inverted()@Vector((0,96.0,5)); M1=MW@Matrix.Translation((0,PASSO18*GI,0))@Matrix.Rotation(GI*2*math.pi,4,'Y'); AR=Z.E[N]@Matrix.Rotation(math.radians(190.),4,'Y'); v0=verso18(M1); Z.svita('mix.ghiera',1,giri=G18/360.,corsa=0.)
    def anim(f):
        i=f/1.25; an,g,ap=prese18(i,T,A0,A1)
        if i<31.3: Z.svita(N,1,giri=g/360.,corsa=PASSO18*g/360.); ax=an
        else: Z.viaggio(N,tra18(i,31.4,48.4),AR,6.5,6.5,da=M1); ax=A1+vicino18(verso18(in_cm18(Z,N))-v0,0.)
        c=in_cm18(Z,N)@lo; su=1.3*ap if 5<i<31 else 0.; via=1-tra18(i,.4,4.6); vb=tra18(i,50.4,56.6); ap=max(ap,1-tra18(i,3.4,5.),tra18(i,48.6,50.4)); H.tieni(c+Vector((0,su,0)),gira18(ax),(0,-1,0),2.80,gomito18(ax),via=tuple(Vector((21,15,9))*via+Vector((14,20,8))*vb),apre=ap,lungo=60.); H.H.mo.hide_render=i<.3 or i>56.7
    return dict(n=72,anim=anim,camp=10,lastra=48,mobili=Z.oggetti('mix.calotta')+H.O,mar=.035,fuori_no=('mano',))
def corpo18(H,fu=0.):
    H.pz=-3.9; H.pa=120; H.piega_braccio=tuple(d9(Vector((-.97,-.01,.20)).normalized())); H.presa(v3(-24*fu,89.75+3*fu,5+9*fu),d9((0,1,0)),d9((-.927,0,-.375)),2.73,stretta=1-.6*min(1.,fu*5),via=1.5*min(1.,fu*5)); allunga9(H,60.)
@ripresa
def d02_ghiera():
    Z=lavabo_scena(C_SIN18,via=3); A,c=attrezzo('chiave_rullino'); R_=Pugno18('right',1.15); L_=Mano9('left'); H=Pizzico18('right'); N='mix.ghiera'; MW=Z.MW[N]; CH=A.oggetti('a.chiave_rullino'); HC=95.65; lo=MW.inverted()@Vector((0,96.1,5))
    T=[(49.4,53.),(55.8,59.4),(62.2,65.8),(68.6,72.2)]; A0,A1=15.,75.; G0=150.; GI=(G0+4*(A1-A0))/360.; M1=MW@Matrix.Translation((0,PASSO18*GI,0))@Matrix.Rotation(GI*2*math.pi+math.radians(G18),4,'Y'); AR=Z.E[N]@Matrix.Rotation(math.radians(0.),4,'Y'); v0=verso18(M1); AR=AR@Matrix.Rotation(math.radians(60.*round((vicino18(v0-verso18(AR),0.))/60.)),4,'Y')
    def anim(f):
        i=f/1.25; ch=2.5<i<45.4; [setattr(o,'hide_render',not ch) for o in CH]
        a=tra18(i,6.4,17.6); b=tra18(i,17.8,25.4); d=tra18(i,26,37.6); an=55+60*a-60*b+90*d; g=60*a+90*d; fu=tra18(i,38.6,45.2); su=1.5*math.sin(math.pi*min(1,max(0,fra(i,17.8,25.4))))+15*fu
        c.matrix_basis=W0@Matrix.Translation((0,HC+PASSO18*g/360.+su,5))@Matrix.Rotation(math.radians(an),4,'Y')
        t=math.radians(an); h=Vector((-math.cos(t),0,math.sin(t))); p=Vector((0,HC+PASSO18*g/360.+su,5))+h*16.6; ve=Vector((0,.93,.0))+Vector((h.z,0,-h.x))*.36; R_.tiene(p,h,ve,chiave18(an),lungo=70.)
        corpo18(L_,fu)
        for o in (R_.H.mo,L_.mo): o.hide_render=not ch
        an,q,ap=prese18(i,T,A0,A1); g+=q
        if i<72.3: Z.svita(N,1,giri=(G18+g)/360.,corsa=PASSO18*g/360.); ax=an
        else: Z.viaggio(N,tra18(i,72.4,82.4),Matrix.Translation((0,SU18,0))@AR,6.,6.,da=M1); ax=A1+vicino18(verso18(in_cm18(Z,N))-v0,0.)
        k=in_cm18(Z,N)@lo
        if i>82.4: Z.metti(N,Matrix.Translation((0,SU18*(1-min(1.,(i-82.4)/.9)**2),0))@AR)
        via=1-tra18(i,46.2,49.2); vb=tra18(i,83.4,85.8); s_=1.2*ap if 49<i<72 else 0.; ap=max(ap,1-tra18(i,48.4,49.4),tra18(i,82.4,83.4)); H.tieni(k+Vector((0,s_,0)),gira18(ax),(0,-1,0),2.18,gomito18(ax,50.,-20.),via=tuple(Vector((22,15,9))*via+Vector((17,24,9))*vb),apre=ap,lungo=60.); H.H.mo.hide_render=i<46.1 or i>85.9
    return dict(n=108,anim=anim,camp=10,lastra=48,mobili=lambda f:(CH+R_.O+[L_.mo] if f<57 else H.O)+Z.oggetti('mix.ghiera'),mar=.03,fuori_no=('mano','chiave_rullino'))
@ripresa
def d02_cartuccia():
    Z=lavabo_scena(C_SIN18,via=4); N='mix.cartuccia'; H=Pizzico18('right'); M0=Z.MW[N]; n_=Vector((-.44,.10,.89)).normalized(); X_=Vector((.896,0,.443)); M1=Matrix((X_,-n_,X_.cross(-n_))).transposed().to_4x4(); M1.translation=(3.2,101.0,15.5); IN=M0.inverted(); lo=IN@Vector((0,97.45,5)); asse=IN.to_3x3()@gira18(90.); giu=IN.to_3x3()@Vector((0,-1,0))
    def anim(f):
        i=f/1.25; a=tra18(i,5.2,17.2); b=tra18(i,17.2,32.6)
        if b<=0: Z.metti(N,Matrix.Translation((0,7.0*a,0))@M0)
        else: p,q,_=(Matrix.Translation((0,7.0,0))@M0).decompose(); P,Q,_=M1.decompose(); Z.metti(N,Matrix.Translation(p.lerp(P,b)+Vector((0,1.2*math.sin(math.pi*b),0)))@q.slerp(Q,b).to_matrix().to_4x4())
        M=in_cm18(Z,N); m=M.to_3x3(); via=1-tra18(i,.4,4.4); H.tieni(M@lo,m@asse,m@giu,.44,(Vector(gomito18(90.))*(1-b)+Vector((.80,.58,.16))*b).normalized(),via=tuple(Vector((21,15,9))*via),apre=1-tra18(i,3.6,5.2),lungo=60.); H.H.mo.hide_render=i<.3
    return dict(n=48,anim=anim,camp=10,lastra=48,mobili=Z.oggetti('mix.cartuccia')+H.O,mar=.035,fuori_no=('mano',))
# ---------- le stoffe: il panno sullo scarico, e quello intorno al dito
class Panno18:
    def __init__(s,nw,ns,m,nome,sp,verso=1,dove=0.):
        I=np.arange(nw*ns).reshape(nw,ns); F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4); s.o=oggetto(nome,[(i*.01,j*.01,0) for i in range(nw) for j in range(ns)],(F if verso>0 else F[:,::-1]).tolist(),m); s.o['nome']=nome; q=s.o.modifiers.new('s','SOLIDIFY'); q.thickness=sp*K; q.offset=dove
    def metti(s,P): P=np.asarray(P,float).reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[P[:,0],-P[:,2],P[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
def micro18(c,nome):
    m,n=mat(nome,c=c,r=.97,sss=.04); g=n('ShaderNodeTexCoord').outputs['Object']; t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':26.,'Detail':5.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.75,'Distance':.02}); n.su('Normal',b.outputs[0]); h=n('ShaderNodeHueSaturation',{'Color':(*c,1),'Value':1.}); q=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.3,'From Max':.7,'To Min':.72,'To Max':1.22}); n.t.links.new(q.outputs[0],h.inputs['Value']); n.su('Base Color',h.outputs[0]); return m
def pacchetto18(lx,lz,strati,sp,seme=1,ns=30):
    P=[]; r=sp*.5; rg=np.random.default_rng(seme)
    for j in range(strati):
        y=sp*.5+j*sp; d=lz/2-r-rg.uniform(0,.30); q=np.linspace(-d,d,16); P+=[(z,y) for z in (q if j%2==0 else q[::-1])]
        if j<strati-1: s=1 if j%2==0 else -1; P+=[(s*(d+r*math.sin(a)),y+r-r*math.cos(a)) for a in np.linspace(0,math.pi,7)[1:-1]]
    P=np.array(P); X=np.linspace(-lx/2,lx/2,ns); G=np.stack([np.broadcast_to(X,(len(P),ns)),np.repeat(P[:,1:],ns,1),np.repeat(P[:,:1],ns,1)],-1).copy(); G[...,0]+=.16*np.sin(P[:,1]*5.)[:,None]*np.sign(X)[None]*(np.abs(X)>lx*.45); return G
def fondo18(x0,x1,z0,z1,passo,alto,salta):
    X=np.arange(x0,x1+.01,passo); Z=np.arange(z0,z1+.01,passo); Y=np.array([[quota(float(x),float(z),alto,salta) or -1. for z in Z] for x in X]); n=max(1,int(round(1.3/passo))); W=np.pad(Y,n,mode='edge'); W=np.max([np.roll(np.roll(W,a,0),b,1) for a in range(-n,n+1) for b in range(-n,n+1) if a*a+b*b<=n*n],0)
    for _ in range(4): W=(W+np.roll(W,1,0)+np.roll(W,-1,0)+np.roll(W,1,1)+np.roll(W,-1,1))/5
    W=np.maximum(W[n:-n,n:-n],Y)
    def h(x,z):
        u=np.clip((np.asarray(x)-x0)/passo,0,len(X)-1.001); v=np.clip((np.asarray(z)-z0)/passo,0,len(Z)-1.001); a=u.astype(int); b=v.astype(int); p,q=u-a,v-b; return W[a,b]*(1-p)*(1-q)+W[a+1,b]*p*(1-q)+W[a,b+1]*(1-p)*q+W[a+1,b+1]*p*q
    return h
@ripresa
def d02_panno():
    Z=importa('D02',togli=('asciugamano','lavabo.acqua','lavabo.mulinello','panno_piletta')); luce_bagno(); cam_cm((-23,125,64),(3.0,76,25),47,6,(0,74,26)); h=fondo18(-17,20,9,41,1.,84.,('piletta.capelli','piletta.codolo')); m=micro18((.045,.17,.38),'micro_d02'); G=pacchetto18(17.,13.,3,.34,2); PA=Panno18(G.shape[0],G.shape[1],m,'straccio',.34); H=Pizzico18('right')
    X,Y,Q=G[...,0],G[...,1],G[...,2]; de=math.atan2(5.7,7.6); be=math.radians(0.); yw=de-be; cy,sy=math.cos(yw),math.sin(yw); fu=Vector((math.cos(be),0,math.sin(be))); ro=X*math.cos(de)+Q*math.sin(de); rc=math.hypot(7.6,5.7); an=math.radians(36.); ri=ro-(rc-4.2); piega=np.where(ri>-1.5,(np.maximum(ri+1.5,0)**2)/(2*3.0)*(ri<1.5)+(ri>=1.5)*ri,0.)*math.tan(an)
    k=np.argmin((ro-(rc-.9))**2+(X*math.sin(de)-Q*math.cos(de))**2+4*(Y-.6)**2); r_,s_=np.unravel_index(k,Y.shape)
    def anim(f):
        i=f/1.25; a=tra18(i,.8,13.5); b=tra18(i,11.,21.5); cx=.2+24.*(1-a); cz=25.8+5.*(1-a); x=cx+X*cy+Q*sy; z=cz-X*sy+Q*cy; tiene=1-tra18(i,23.6,27.); pend=(.06+.20*a)*(1-b)
        piano=74.2+(1-a)*25.+(1-b)*3.2-7.*b+pend*ro-.010*(1-b)*np.minimum(0,ro-3.)**2; sotto=h(x,z)+.05; y=np.logaddexp(sotto*4.,piano*4.)/4.+piega*tiene+Y; PA.metti(np.stack([x,y,z],-1)); PA.o.hide_render=i<.9
        ap=tra18(i,22.2,23.8); via=tra18(i,23.8,33.5); an_=math.atan(math.tan(an)+pend); p=Vector((float(x[r_,s_]),float(y[r_,s_]),float(z[r_,s_]))); H.tieni(p,fu*math.sin(an_)+Vector((0,-math.cos(an_),0)),-fu*math.cos(an_)+Vector((0,-math.sin(an_),0)),.80,(.50,.62,.60),via=tuple((-fu*math.sin(an_)+Vector((0,math.cos(an_),0)))*.62*ap+fu*5*tra18(i,23.8,27.6)+Vector((0,2.6,0))*tra18(i,24.0,26.4)+Vector((8,24,4))*tra18(i,24.8,33.5)),apre=ap,lungo=70.); H.H.mo.hide_render=i<.9 or i>33.6
    return dict(n=50,anim=anim,camp=8,lastra=48,mobili=[PA.o]+H.O,mar=.04,fuori_no=('mano','straccio'))
INDICE18={'index-finger':(0.,7.,9.,6.),'middle-finger':(-1.,74.,92.,52.),'ring-finger':(-3.,78.,94.,52.),'pinky-finger':(-6.,80.,94.,50.),'thumb':(26.,22.,4.,30.,34.)}
def fascia18(m,nome,r0=1.02,lungo=5.2,seme=4):
    rg=np.random.default_rng(seme); nt,ns=72,46; T=np.linspace(0,2*math.pi,nt); S=np.linspace(0,1,ns); O=[]; ph=rg.uniform(0,6.28,6)
    def giro(t,s_): return lungo*s_*(1+.10*math.sin(2*t+ph[0])*s_**4+.05*math.sin(5*t+ph[1])*s_**4)
    P=np.zeros((ns,nt,3))
    for a,s_ in enumerate(S):
        for b,t in enumerate(T):
            y=giro(t,s_); q=min(1.,y/r0); r=r0*math.sqrt(max(0.,1-(1-q)**2)) if y<r0 else r0; u=(t/(2*math.pi)+y/1.7)%1.; r+=.20+.075*(1-u)**3*min(1.,y/.8)+.030*math.sin(7*t+ph[2]+y*1.1)*min(1.,y/1.5)+.045*math.sin(3*t+ph[3]-y*1.9)*min(1.,y/2.)+.10*max(0.,y-3.6)*(.5+.5*math.sin(4*t+ph[4])); P[a,b]=(r*math.cos(t),y-.20,r*math.sin(t))
    PA=Panno18(ns,nt,m,nome,.12,-1); PA.metti(P); O.append(PA.o)
    n1,n2=22,12; C=np.zeros((n1,n2,3)); t0=.6
    for a in range(n1):
        for b in range(n2):
            u=a/(n1-1); w=(b/(n2-1)-.5); t=t0+w*1.5/(1+.35*u); d=1.27+.05+2.6*math.sin(min(1.,u*1.15)*math.pi*.55); y=3.1+2.0*math.sin(min(1.,u*1.3)*math.pi*.62)-3.0*u**2.2+.22*math.sin(w*9+u*5)*u; C[a,b]=(d*math.cos(t),y,d*math.sin(t))
    PB=Panno18(n1,n2,m,nome,.12,1); PB.metti(C); O.append(PB.o); return O
@ripresa
def d02_sede():
    Z=lavabo_scena(((-7.8,122,23.5),(-.2,92.6,5.2),62,8,(0,92,5)),via=5); Z.mostra('mix.calcare'); H=mano_sb('right'); m=micro18((.42,.56,.62),'micro_dito'); FA=fascia18(m,'panno'); J=_punti_sb(H,INDICE18); pu=np.array(J('index-finger-tip')); ba=np.array(J('index-finger-phalanx-proximal')); a_=(ba-pu)/np.linalg.norm(ba-pu); X_,g_=_pelle_sb(H,INDICE18); ch=pu-a_*float(((X_-pu)@(-a_))[g_=='index-finger'].max())
    o=Z.oggetti('mix.calcare')[0]; m=o.material_slots[0].material.copy(); o.material_slots[0].link='OBJECT'; o.material_slots[0].material=m; k=N(m); v=k.o.inputs[0].links[0].from_socket; tr=k('ShaderNodeBsdfTransparent'); mx=k('ShaderNodeMixShader',{0:0.0}); k.t.links.new(v,mx.inputs[1]); k.t.links.new(tr.outputs[0],mx.inputs[2]); k.t.links.new(mx.outputs[0],k.o.inputs[0])
    def anim(f):
        i=f/1.25; g=max(0.,min(1.,fra(i,9.6,40.)))*4*2*math.pi; r=.72*tra18(i,9.,12.)*(1-tra18(i,38.,41.)); gi=1-tra18(i,3.8,9.2)*(1-tra18(i,40.5,46.)); la=1-tra18(i,.8,6.)*(1-tra18(i,44.,51.)); p=Vector((r*math.cos(g)+13*la,91.50+.03*math.sin(g*3)*(r>.1)+15*gi+4*la,5-r*math.sin(g)+3*la))
        w=r/.72*.075; su=Vector((-w*math.cos(g),1,w*math.sin(g))).normalized(); sp=math.radians(14*math.sin(g)); fw=(Vector((0,0,1))-su*su.z).normalized(); M=Matrix.Translation(p)@Matrix((su.cross(fw),su,fw)).transposed().to_4x4()@Matrix.Rotation(sp,4,'Y'); [posa9(x,M) for x in FA]
        metti_sb(H,INDICE18,ch,tuple(p),tuple(-su),(math.cos(sp)*-.86,0,-.5+math.sin(sp)*.8),(.66,.70,.27),60.); fu_=i<.8 or i>51.2; [setattr(x,'hide_render',fu_) for x in FA+[H.mo]]; mx.inputs[0].default_value=tra18(i,13.,38.)
    return dict(n=66,anim=anim,camp=10,lastra=48,mobili=FA+[H.mo,o],mar=.035,fuori_no=('mano','panno'))
# ---------- i due rubinetti sotto il lavabo, con le due mani (27/12): la sinistra tiene fermo il rubinetto, la destra gira il cacciavite di un quarto. Le prese sono quelle già trovate nella F01 (stesso rubinetto): cambia solo il posto ----------
def _dita_ar():
    g=globals(); k='_DITA_AR'
    if k not in g: d={a:b for a,b in g.items() if not a.startswith('_')}; exec(compile(open('/home/claude/corso/lezioni/comuni/dita.py').read(),'dita.py','exec'),d); g[k]=d
    return g[k]
PRESE_AR={'tiene':([4.78,30.642,42.538,25.245,-5.906,43.13,42.254,22.13,-.11,62.,79.936,44.107,-.002,66.,83.929,46.118,-9.027,26.601,-9.917,12.931,-2.752],[[.80186,-.53435,-.26738,52.33163],[-.56383,-.52853,-.63463,75.09734],[.19779,.65964,-.72509,5.81441],[0,0,0,1]]),
 'gira':([-16.,42.43,32.783,18.942,-14.222,52.04,50.532,25.654,-9.411,62.594,49.106,19.905,-1.392,44.,61.642,34.597,11.48,23.371,-3.543,15.155,.437],[[.01318,-.41534,.90957,56.71227],[.975,-.19647,-.10384,74.29801],[.22184,.8882,.40236,23.30651],[0,0,0,1]])}
CAM_AR=((-27,17,72),(1.6,.2,9.),68,7)
CAM_ARF=((-14,17,72),(2.4,.2,9.),68,7)
def _arresto_mani(lato):
    fr=lato=='f'; x=7.5 if fr else -7.5; k='arresto_'+lato; Z=importa('D02',togli=('asciugamano','specchio','mensola')); luce_bagno(); area('torcia',v3(x*2.4,88,52),v3(x,55,3),(3,3),260,(1,.98,.95)); s_=-1. if fr else 1.; da,ve,mm,fs=eval(os.environ.get('CAMAR','CAM_ARF' if fr else 'CAM_AR')); cam_cm((x+s_*da[0],55+da[1],da[2]),(x+s_*ve[0],55+ve[1],ve[2]),mm,fs,(x,55,7)); A,c=attrezzo('cacciavite_taglio'); AT=A.oggetti('a.cacciavite_taglio')
    D=_dita_ar(); tra,rot,q_=D['tra'],D['rot'],lambda i,a,b: sm(min(1.,max(0.,(i-a)/(b-a)))); L,R_=D['Man10']('right' if fr else 'left'),D['Man10']('left' if fr else 'right'); S=tra(x-58.,-17.,0); gl,Tl=[np.array(v,float) for v in PRESE_AR['tiene']]; gr,Tr=[np.array(v,float) for v in PRESE_AR['gira']]; ap_=np.array(D['APRE10'],float)
    if fr:
        sp=np.ones(21); sp[[0,4,8,12,16,18]]=-1; M_=np.diag([-1.,1,1,1]); sx=lambda T: tra(58,0,0)@M_@tra(-58,0,0)@T@M_; gl,gr,ap_=gl*sp,gr*sp,ap_*sp; Tl,Tr=sx(Tl),sx(Tr)
    Tl=tra(0,-1.2,0)@S@Tl; Tr=S@Tr; ax=(x,55.,0.); Gl=np.array([x-38.*s_,57.,30.]); Gr=np.array([x+26.*s_,39.,74.]); a0=float(os.environ.get('A0AR','9')); a0=90-a0 if fr else a0
    def anim(f):
        i=f/1.25; a=90*q_(i,15.,29.); e=1-q_(i,.6,8.2)+q_(i,34.,44.6); ap=1-q_(i,6.6,10.)*(1-q_(i,32.,35.)); v=np.array([-34.*s_,-3.,14.])*e+np.array([0,0,.7*ap]); L.posa(gl+ap_*.9*ap,tra(*v)@Tl,Gl+v); L.H.mo.hide_render=bool(e>.985)
        e=1-q_(i,1.8,12.4)+q_(i,32.4,44.6); w=np.array([24.*s_,-24.,40.])*e; w[2]+=2.6*min(1.,e*7); R_.posa(gr,tra(*w)@rot((0,0,1),a0-a,ax)@Tr,Gr+w); c.matrix_basis=W0@Matrix((tra(*w)@tra(x,55.,5.72)@rot((1,0,0),90)@rot((0,1,0),a)).tolist()); Z.muovi(k+'.comando',giri=-.25*q_(i,15.,29.)); R_.H.mo.hide_render=bool(e>.985); [setattr(o,'hide_render',bool(e>.985)) for o in AT]
    return dict(n=58,anim=anim,camp=10,lastra=48,mobili=AT+Z.oggetti(k+'.comando')+L.O+R_.O,mar=.03,fuori_no=('mano','cacciavite_taglio',k+'.comando'))
@ripresa
def d02_arresto_c(): return _arresto_mani('c')
@ripresa
def d02_arresto_f(): return _arresto_mani('f')
# ---------- la vite piccola: pollice e indice tengono la brugola per la piega, e la girano in quattro prese (27/12; gli stessi fermi di prima: 0, 13, 46, 60) ----------
CAM_GR=((29,104,40),(1.0,97.6,9.6),62,7,(0,97.8,8))
PRES_GR=tuple((14.2+3.78*k,16.9+3.78*k) for k in range(8)); AM_GR=45.
@ripresa
def d02_grano():
    Z=lavabo_scena(eval(os.environ.get('CAMGR2','CAM_GR')),via=1); A,c=attrezzo('brugola'); AT=A.oggetti('a.brugola'); H=Pizzico18('left'); q_=lambda i,a,b: sm(min(1.,max(0.,(i-a)/(b-a)))); AM=AM_GR; FZ=float(os.environ.get('FZGR','15.1')); TOT=len(PRES_GR)*AM/180.
    def anim(f):
        i=f/1.25; v=1-q_(i,.8,12.)+q_(i,48.4,59.4); gi=0.; an=-AM
        for k,(a,b) in enumerate(PRES_GR):
            e=q_(i,a,b); gi+=AM/180.*e
            if i>=a: an=-AM+2*AM*e
            if k<len(PRES_GR)-1 and b<i<PRES_GR[k+1][0]: an=AM-2*AM*q_(i,b+.25,PRES_GR[k+1][0]-.25)
        ap=max([math.sin(math.pi*(i-b)/(PRES_GR[k+1][0]-b)) for k,(_,b) in enumerate(PRES_GR[:-1]) if b<i<PRES_GR[k+1][0]]+[0.]); w=Vector((-15.,-9.,17.))*v; w.z+=5.*min(1.,v*7); an=an if i<46.5 else AM; p0=Vector((0,97.85,7.0)); L=Matrix.Translation((9.0,-2.6,0)); c.matrix_basis=W0@Matrix.Translation(w)@Matrix.Translation(p0)@Matrix.Rotation(gi*2*math.pi,4,'Z')@Matrix.Rotation(math.radians(-90),4,'Y')@L; Z.svita('mix.grano',.8*gi/TOT)
        t=math.radians(float(os.environ.get('T0GR','-90'))+an); as_=Vector((-math.cos(t),-math.sin(t),0)); H.tieni(w+Vector((0,97.85,FZ)),as_,Vector((.42,.16,-1)),.20,Vector((-.72,-.20,.66)),apre=.55*ap,lungo=70.); fu=v>.985; H.H.mo.hide_render=fu; [setattr(o,'hide_render',fu) for o in AT]
    return dict(n=76,anim=anim,camp=10,lastra=48,mobili=AT+H.O,mar=.03,fuori_no=('mano','brugola','mix.grano'))
