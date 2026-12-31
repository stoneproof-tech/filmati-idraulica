
NF={'t.vaso':'vaso','t.sedile':'sedile','t.placca':'placca','fisso':'muro','muro':'muro','muro_lato':'muro','nm.s0':'scarico_wc','t.scarico':'scarico_wc','t.guarn':'manicotto','nm.colonna':'colonna','nm.cassetta':'cassetta','nm.risciacquo':'canotto_wc','t.canotto':'canotto_wc','nm.fcassetta':'tubo_fredda','telo':'telo'}
C_ALTO4=((13,124,112),(0,30,38.5),46,8,(0,34,40)); C_SEZ=((150,42,30),(0,24.5,28.5),66,10,(0,24,30)); L_ALTO=36.4; L_GIU=30.0
def rinomina(d): [o.__setitem__('nome',d[o['nome']]) for o in bpy.data.objects if o.get('nome') in d]
def bagno_f04(tipo='intero',cam=None,togli=('cas','telo')):
    Z=importa('F04',togli=togli,nomi=NF); luce_bagno(amb=.85); S=vaso_intero(Z) if tipo=='intero' else vaso_taglio(Z) if tipo=='taglio' else None
    if tipo=='intero': Z.mostra('t.sedile'); Z.muovi('t.sedile',asse=(1,0,0),perno=(0,41.0,20.0),ang=math.radians(-97))
    if tipo=='taglio': [Z.mostra(i,False) for i in Z.P if i.startswith('nm.')]
    rinomina(NF)
    if cam: cam_cm(*cam)
    return Z,S
def grigia(nome='acqua_wc',s=.50): return acqua(sporca=s,nome=nome,tinta=(.50,.47,.35))
CARTE=[(-5.5,45.5,3.6,3),(2.5,49.5,4.2,5),(6.2,40.5,3.4,8),(-2.0,36.0,3.9,11),(-7.2,38.0,2.6,14),(3.2,33.5,2.8,17)]
AFF=.42
def carte_su(y): L=[carta_bagnata(r*.125,k) for x,z,r,k in CARTE]; [setattr(o,'location',v3(x,y-r*AFF,z)) for o,(x,z,r,k) in zip(L,CARTE)]; [setattr(o,'rotation_euler',(.12*math.sin(k),.12*math.cos(k),k*3)) for o,(x,z,r,k) in zip(L,CARTE)]; [setattr(o,'scale',(o.scale.x,o.scale.y,o.scale.z*.50)) for o in L]; return L
@ripresa
def f04_pieno():
    Z,S=bagno_f04('intero',C_ALTO4); pelo_dentro(Z,[S.dentro],(0,L_ALTO,42),grigia()); carte_su(L_ALTO); return dict(n=1,anim=lambda f:None,camp=10,lastra=52,mobili=[])
@ripresa
def f04_placca():
    Z,S=bagno_f04('intero',((24,128,92),(0,101,0),44,7,(0,104,1))); return dict(n=1,anim=lambda f:None,camp=10,lastra=44,mobili=[])
TAPPO=[(30.4,18.4,5.3,1),(25.6,17.6,5.2,2),(27.8,19.6,5.0,3),(23.2,19.4,4.8,4),(32.6,20.8,4.2,5),(28.2,17.0,3.9,6),(24.6,19.0,4.2,7),(30.8,20.4,4.0,8),(26.6,17.6,4.6,9)]
class Tappo:
    def __init__(s,S):
        s.S=S; s.L=[]; [s.L.append((carta_bagnata(r*.1,k+30),)+s.rel(u,v)) for u,v,r,k in TAPPO]; s.E=bpy.data.objects.new('strizza',None); bpy.context.scene.collection.objects.link(s.E); s.V=[]
        for o,_,_ in s.L: a=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',a); s.V.append(a.reshape(-1,3)*np.array(o.scale)); o.parent=s.E
        s.posa(0)
    def strizza(s,i,o,p,y,off,d):
        c=s.S.c; P=s.S.P
        if y<=1: k_=c.k(min(1,max(0,y))); nn=c.N[k_]; posto=float(c.b[k_])-.35
        else: nn=(0,1); posto=4.75
        n=np.array(P.asse(P.u)*float(nn[0])+P.asse(P.v)*float(nn[1])); h=(s.V[i]@np.array(o.rotation_euler.to_matrix()).T)@n/K; k=min(1,posto/max(.1,float(h.max())+off,-float(h.min())-off)); w=min(1,max(0,d/7)); w=w*w*(3-2*w); k=1-(1-k)*w
        if k>.995: o.matrix_parent_inverse=Matrix(); return
        A=np.eye(4); A[:3,:3]-=(1-k)*np.outer(n,n); ax=Vector(p)-Vector(n)*(off*K); o.matrix_parent_inverse=Matrix.Translation(ax)@Matrix(A.tolist())@Matrix.Translation(-ax)
    def rel(s,u,v): c=s.S.c; x=c.dove(u,v); i=c.k(x); d=np.array([u,v])-c.C[i]; return x,float(d@c.N[i])
    def posa(s,dx,giri=0.,sparsi=None):
        c=s.S.c; lu=c.q[-1]
        for i,(o,x,q) in enumerate(s.L):
            d=dx[i] if hasattr(dx,'__len__') else dx; y=x+d/lu; o.hide_render=bool(y>1.35)
            off=q*(1-.4*min(1,max(0,d)/12)) if y<=1 else q*.2
            if y<=1: p,t=c.in_(y,off,.7)
            else: p=s.S.P(1-(y-1)*lu,18.3+off,.7)
            o.location=p; o.rotation_euler=(i*2+giri*(1+.3*i),i*3.1+giri*.7,i*1.3); s.strizza(i,o,p,y,off,d)
def con_acqua_sez(S,liv,liv2=None):
    acqua_vaso(S,liv); acqua_vaso_posa(S,liv,liv2); return S
@ripresa
def f04_dentro():
    Z,S=bagno_f04('taglio',C_SEZ); con_acqua_sez(S,L_ALTO,21.5); T=Tappo(S); return dict(n=1,anim=lambda f:None,camp=10,lastra=52,mobili=[])
@ripresa
def f04_muro():
    Z,S=bagno_f04('niente',((62,92,205),(46,52,-6),40,9,(50,40,0))); Z.mostra('muro',False); [setattr(o,'hide_render',True) for i in ('nm.cassetta','nm.risciacquo','nm.fcassetta','t.placca') for o in Z.oggetti(i)]; m,_=mat('intonaco4',c=(.42,.36,.30),r=.95); nm(scatola('retro',v3(20,120,-19),(40,.6,30),m),'muro'); return dict(n=1,anim=lambda f:None,camp=10,lastra=44,mobili=[])
@ripresa
def f04_stracci():
    Z,S=bagno_f04('intero',((40,96,158),(0,13,40),43,8,(0,10,50))); pelo_dentro(Z,[S.dentro],(0,L_ALTO,42),grigia()); D=np.load(QUI+'panno.npz'); P=D['P'][30]; z0=float(D['zf']); K_=[((-19,33),(.72,.9),1.7,'#2f79b8'),((-9,62),(1.0,.7),.5,'#c9c2ae'),((12,61),(.95,.7),2.7,'#2f79b8'),((20,32),(.72,.9),1.4,'#c9c2ae')]; T=[]
    for (x,z),(a,b),r,col in K_: t,_,_=panno_ogg(col); q=P.copy(); q[:,2]=(np.maximum(q[:,2],z0+.03)-z0)*.62; forma(t,[q],0); t.scale=(a,b,.8); t.rotation_euler=(0,0,r); t['nome']='straccio'; T.append(t)
    def anim(f):
        for i,(t,((x,z),_,r,_c)) in enumerate(zip(T,K_)): k=sm(fra(f,3+i*9,24+i*9)); t.location=v3(x*mix(2.6,1,k)+(1-k)*6,.2+5*math.sin(math.pi*k)*(1-k),z+mix(58,0,k)); t.rotation_euler=(0,0,r+1.2*(1-k))
    return dict(n=60,anim=anim,camp=8,lastra=40,mobili=T,mar=.03)
@ripresa
def f04_brocca():
    Z,S=bagno_f04('intero',C_ALTO4); am=grigia(); w=pelo_dentro(Z,[S.dentro],(0,L_ALTO,42),am); G=carte_su(L_ALTO); A_,c=attrezzo('brocca'); N1=50
    def anim(f):
        k=min(1,int(f//N1)); u=f-k*N1; giu=sm(fra(u,2,15)); im=sm(fra(u,15,22)); al=sm(fra(u,23,35)); via=sm(fra(u,34,49)); y0=mix(L_ALTO,L_GIU,k/2); liv=y0-(L_ALTO-L_GIU)/2*sm(fra(u,16,26)); pelo_dentro(Z,[S.dentro],(0,liv,42),am,vecchio=w)
        for o,(x,z,r,q) in zip(G,CARTE): o.location=v3(x*(1-.05*(L_ALTO-liv)),liv-r*AFF,42+(z-42)*(1-.05*(L_ALTO-liv)))
        x=mix(48,7,giu)+44*via; y=mix(64,liv+4.6,giu)-3.4*im*(1-al)+20*al+10*via; ro=mix(-12,-30,giu)-26*im+92*al; c.matrix_basis=W0@Matrix.Translation((x,y,43))@Matrix.Rotation(math.radians(180),4,'Y')@Matrix.Rotation(math.radians(ro),4,'Z')
    return dict(n=2*N1,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.brocca')+[w]+G,mar=.03)
V_U,V_V,V_A=34.9,24.6,-30.
def lungo(a,s): a=math.radians(a); return -math.sin(a)*s,math.cos(a)*s
@ripresa
def f04_ventosa():
    Z,S=bagno_f04('taglio',C_SEZ); con_acqua_sez(S,L_GIU,21.5); T=Tappo(S); V=VentosaTaglio(S.P)
    def anim(f):
        t=sm(fra(f,3,34)); du,dv=lungo(V_A,34*(1-t)); V.posa(V_U+du,V_V+dv,V_A); liv=L_GIU+1.0*sm(fra(f,18,34)); acqua_vaso_posa(S,liv,21.5); a,b=V.maschera(S.F,liv,sm(fra(f,20,36))); S.F.mostra(np.maximum(S.F.M*a,b))
    return dict(n=44,anim=anim,camp=8,lastra=36,mobili=lambda f:[V.o,V.h,S.F.o] if 14<f<37 else [V.o,V.h],bordo=(.0,1,.0,1),mar=.03)
@ripresa
def f04_colpo():
    Z,S=bagno_f04('taglio',C_SEZ); con_acqua_sez(S,L_GIU+1,21.5); T=Tappo(S); V=VentosaTaglio(S.P); N_=40
    def anim(f):
        f=f%N_; g=sm(fra(f,2,16))-1.25*sm(fra(f,18,28))+.25*sm(fra(f,30,39)); V.posa(V_U,V_V,V_A,g); r=sm(fra(f,4,18))-1.25*sm(fra(f,20,30))+.25*sm(fra(f,31,39.5)); liv=L_GIU+1-.35*g; l2=21.2+2.2*r if r>0 else 21.2+4.6*r; acqua_vaso_posa(S,liv,l2); a,b=V.maschera(S.F,liv); S.F.mostra(np.maximum(S.F.M*a,b)); T.posa(1.5*r,.10*r)
    return dict(n=N_,anim=anim,camp=8,lastra=36,mobili=lambda f:[V.o,V.h,S.F.o],bordo=(.05,.95,.0,1),mar=.03)
LIB=dict(n=104,rompe=5,via=(6,30))
def campo_vaso(S,u,v,d): d=np.abs(d); q=np.maximum(S.c.campo(u,v,d),v-39.4); [q.__setitem__(slice(None),np.maximum(q,k.campo(u,v,d))) for k in ((S.man,S.tub) if hasattr(S,'tub') else ())]; return q
def acqua_libero():
    Z,S=bagno_f04('taglio'); acqua_vaso(S,L_GIU+1); P=S.P; n=math.ceil(LIB['n']/PASSO); fl=FX.Flusso('f04_lib',(-1.46,-6.2,1.15),(.16,1.56,4.25),dx=.038,passi=2*n-1,assesta=6,ss=4,flip=.90,nmax=700000); fl.forma(solido_taglio(P,lambda u,v,d: campo_vaso(S,u,v,d)))
    V,F=tornio(VWC_E+[(.001,1.03),(.001,-.52)],40,True); 
    def pose(k): t=sm(fra(k/2*PASSO,*LIB['via'])); du,dv=lungo(V_A,46*t); M=P.posa(V_U+du,V_V+dv,V_A); M.col[0]*=-1; return M
    fl.corpo((np.array(V),[tuple(f) for f in F]),pose,spess=.004)
    def dove(B): u,v,d=P.dentro(B); return ((u>26.9)&(v<L_GIU+1))|((u<=26.9)&(u>18.6)&(v<22.0))
    fl.riempi((-1.46,-6.2,1.15),(0,1.56,4.25),dove); tb=2*LIB['rompe']/PASSO; a,b=P(33.5,11,16),P(23.0,24,-1); lo=tuple(min(a[i],b[i]) for i in range(3)); hi=tuple(max(a[i],b[i]) for i in range(3)); fl.freno(lo,hi,3000.,-1e6,tb); fl.freno(lo,hi,3.5,tb,1e6); a,b=P(-15.9,10,16),P(-13.2,26,-1); fl.buco(tuple(min(a[i],b[i]) for i in range(3)),tuple(max(a[i],b[i]) for i in range(3)))
    fl.lancia(); os.environ.get('SOLO') or pelli_taglio('f04_lib',S.F,np.maximum(S.F.zona(S.c.quadri(0,1)),S.F.zona(S.man.quadri()+S.tub.quadri())))
R_ACQUA['f04_lib']=acqua_libero
@ripresa
def f04_libero():
    Z,S=bagno_f04('taglio',C_SEZ); acqua_vaso(S,L_GIU+1); S.pelo.hide_render=True; T=Tappo(S); V=VentosaTaglio(S.P); w=AcquaT('f04_lib',S.F,acqua_tagliata_l('acqua_dietro',.8)); r0=LIB['rompe']
    def corsa(i,f): t=max(0,(f-r0-i*1.2)/24); return min(95,70*t*t/(t+.35)*1.6)
    def anim(f):
        t=sm(fra(f,*LIB['via'])); du,dv=lungo(V_A,46*t+30*sm(fra(f,18,36))); V.posa(V_U+du,V_V+dv,V_A,-.25*(1-sm(fra(f,6,14)))); a,b=V.maschera(S.F,L_GIU+1,1-sm(fra(f,5,11))); w.posa(min(round(f/PASSO),math.ceil(LIB['n']/PASSO)-1)); S.F.mostra(np.maximum(S.F.M*(a if t<.98 else 1),b)); T.posa([corsa(i,f) for i in (4,3,5,1,6,2,0,7,2)],f*.09 if f>r0 else 0)
    return dict(n=LIB['n'],anim=anim,camp=8,lastra=36,mobili=lambda f:[S.F.o,w.w.o]+[o for o in (V.o,V.h) if o],bordo=(.0,1,.0,1),mar=.02)
def macchinina():
    ro,_=mat('plastica_auto',c=(.80,.32,.01),r=.22,coat=.6); ne,_=mat('nero_auto',c=(.02,.02,.022),r=.5); ve,_=mat('vetro_auto',c=(.05,.08,.10),r=.08,coat=1); C=scatola('auto',(0,0,.13),(.70,.30,.13),ro,.045); T=scatola('tetto',(-.03,0,.235),(.36,.25,.12),ve,.05); T2=scatola('tetto2',(-.03,0,.285),(.30,.23,.035),ro,.016); L=[T,T2]
    for x in(-.21,.22):
        for y in(-.15,.15): V,F=tornio([(.001,-.035),(.06,-.035),(.078,-.022),(.078,.022),(.06,.035),(.001,.035)],28); r=oggetto('ruota',V,F,ne); r.rotation_euler=(math.pi/2,0,0); r.location=(x,y,.078); L.append(r)
    for q in L: q.parent=C; q.matrix_parent_inverse=Matrix.Translation((0,0,-.13)); q['nome']='giocattolo'
    C['nome']='giocattolo'; return C,L
AUTO=1.45
def posa_auto(S,C,x,extra=0.):
    extra+=180; p,t=S.c.in_(x,-1.6,.6); a=math.atan2(t[1],t[0]); C.matrix_world=Matrix.Translation(p)@(S.P.posa(0,0,math.degrees(a)+extra).to_3x3().to_4x4())@Matrix.Diagonal((AUTO,-AUTO,AUTO,1))
XA=.60
@ripresa
def f04_oggetto():
    Z,S=bagno_f04('taglio',C_SEZ); con_acqua_sez(S,L_GIU,21.5); C,L=macchinina(); posa_auto(S,C,S.c.dove(26.4,17.2)); return dict(n=1,anim=lambda f:None,camp=10,lastra=52,mobili=[])
FINE4=(33.4,21.6); LEAN4=math.radians(-80.); RB4=5.4; PUN4=math.radians(-16.)
def forma4(S,lungo=50.,z=2.2):
    q0=np.array(FINE4,float); f1=PUN4; n=26; la=RB4*abs(f1-LEAN4); X=[q0]; h=la/n
    for k in range(n): f=f1+(LEAN4-f1)*(k+.5)/n; X.append(X[-1]-h*np.array((-math.cos(f),math.sin(f))))
    for k in range(12): X.append(X[-1]-lungo/12*np.array((-math.cos(LEAN4),math.sin(LEAN4))))
    X=X[::-1]; return [S.P(float(a),float(b),z) for a,b in X],[S.P(float(a),float(b),z) for a,b in X[11:]]
def guaina(S,lungo=78.):
    m,_=mat('guaina_g',c=(.62,.63,.64),m=1.,r=.22); g,_=mat('guaina_r',c=(.75,.10,.05),r=.4); L,L2=forma4(S,lungo); o=tubo(L,.085,24,m,'guaina'); q=tubo(L2,.125,24,g,'guaina2'); o['nome']='sonda'; q['nome']='guaina2'; return L,[o,q]
def strada_molla(S,fino):
    c=S.c; q0=np.array(FINE4,float); d=np.array((-math.cos(PUN4),math.sin(PUN4))); i0,i1=c.k(c.dove(28.6,17.6)),c.k(fino); X=np.array([q0-.6*d,q0+1.3*d,q0+2.6*d]+[c.C[i] for i in range(i0,max(i0+2,i1+1),3)]+[c.C[i1]])
    for _ in range(4): X=np.concatenate([X[:1],np.stack([.75*X[:-1]+.25*X[1:],.25*X[:-1]+.75*X[1:]],1).reshape(-1,2),X[-1:]])
    return [S.P(float(a),float(b),2.2) for a,b in X]
@ripresa
def f04_sonda():
    Z,S=bagno_f04('taglio',C_SEZ); con_acqua_sez(S,L_GIU,21.5); C,L=macchinina(); xo=S.c.dove(26.4,17.2); posa_auto(S,C,xo); g,G=guaina(S); M=Molla(strada_molla(S,xo-.015),nome='molla_sonda')
    def anim(f): M.punta(min(1,max(0,fra(f,5,62)))); q=min(1,max(0,fra(f,60,66))); posa_auto(S,C,xo+.004*math.sin(f*.8)*q,3*math.sin(f*.9)*q)
    return dict(n=76,anim=anim,camp=8,lastra=36,mobili=[M.o,C]+L,mar=.03)
@ripresa
def f04_tira():
    Z,S=bagno_f04('taglio',C_SEZ); con_acqua_sez(S,L_GIU,21.5); C,L=macchinina(); xo=S.c.dove(26.4,17.2); posa_auto(S,C,xo); g,G=guaina(S); St=strada_molla(S,xo-.015); M=Molla(St,nome='molla_sonda'); x0=S.c.dove(*FINE4); l2=[21.5]; MW0=[o.matrix_world.copy() for o in G]
    def anim(f):
        t=sm(fra(f,4,40)); M.punta(max(.0,1-t)); u=sm(fra(f,42,66)); x=mix(xo,x0+.02,t); acqua_vaso_posa(S,mix(L_GIU,23.6,sm(fra(f,30,60))),mix(21.5,23.4,sm(fra(f,14,40)))); d=S.P(60*0,0)*0; sp=S.P.asse(S.P.u)*(2.0*u)+S.P.asse(S.P.v)*(3.6*u); posa_auto(S,C,x); C.matrix_world=Matrix.Translation(sp)@C.matrix_world
        for o,m0 in zip(G,MW0): o.matrix_world=Matrix.Translation(sp)@m0
        M.o.matrix_world=Matrix.Translation(sp)
    return dict(n=70,anim=anim,camp=8,lastra=36,mobili=lambda f:[M.o,C]+L+(G if f>40 else [])+[S.F.o],bordo=(.0,1,.0,1),mar=.03)
# ---------- visto da sopra, con l'acqua calcolata: il vaso ha davvero la curva, il livello si ferma da solo ----------
def flusso_alto(nome,n,liv,alto=4.3,**k):
    Z,S=bagno_f04('intero'); P=S.P; fl=FX.Flusso(nome,(-1.62,-6.35,1.15),(1.62,-.95,alto),dx=.05,passi=2*n-1,assesta=8,ss=4,flip=k.get('flip',.90),nmax=1100000)
    fl.forma(lambda B: (lambda q: campo_vaso(S,*q))([x.astype(np.float32) for x in P.dentro(B)])*K); fl.riempi((-1.62,-6.35,1.15),(1.62,-.95,alto),lambda B: (lambda q: (q[0]>26.9)&(q[1]<liv)|(q[0]<=26.9)&(q[0]>18.6)&(q[1]<min(liv,23.0)))(P.dentro(B))); a,b=P(11.4,12,16),P(9.4,30,-16); fl.buco(tuple(min(a[i],b[i]) for i in range(3)),tuple(max(a[i],b[i]) for i in range(3))); return Z,S,fl
SCE=100
def acqua_scende():
    n=math.ceil(SCE/PASSO); Z,S,fl=flusso_alto('f04_sce',n,L_ALTO); P=S.P; a,b=P(33.0,10,16),P(23.0,24,-16); lo=tuple(min(a[i],b[i]) for i in range(3)); hi=tuple(max(a[i],b[i]) for i in range(3)); fl.freno(lo,hi,3000.,-1e6,14); fl.freno(lo,hi,5.0,14,1e6); fl.giro(0,-3.5,1.0,2.0,3.9,2.4,da=14,fino=95); fl.lancia(); os.environ.get('SOLO') or FX.pelli('f04_sce')
R_ACQUA['f04_sce']=acqua_scende
@ripresa
def f04_scende():
    Z,S=bagno_f04('intero',C_ALTO4); w=FX.AcquaF('f04_sce',grigia('acqua_sce',.34)); G=carte_su(L_ALTO)
    def anim(f):
        k=min(round(f/PASSO),math.ceil(SCE/PASSO)-1); w.posa(k)
        for i,(o,(x,z,r,q)) in enumerate(zip(G,CARTE)): t=max(0,fra(f,12+i*3,46+i*5)); e=min(1,t)**1.6; a=math.atan2(z-40,x)+e*(3.5+i*.6); ra=math.hypot(x,z-40)*(1-e); y=mix(L_ALTO,20,e**1.2); o.location=v3(ra*math.cos(a),y-r*AFF,mix(40,33,e)+ra*math.sin(a)); o.hide_render=t>=1; o.rotation_euler=(.12*math.sin(q)+e*1.4,.12*math.cos(q)+e*.8,q*3+e*4)
    return dict(n=SCE,anim=anim,camp=8,lastra=40,mobili=[w.o]+G,mar=.02)
SEC=96
def acqua_secchio():
    n=math.ceil(SEC/PASSO); Z,S,fl=flusso_alto('f04_sec',n,23.2,6.3); fl.fonte(tuple(v3(13.0,59.8,44)),.26,(-6.4,.6,-1.6),da=24,a=2*n-52,apre=10,agita=.06); fl.lancia(); os.environ.get('SOLO') or FX.pelli('f04_sec')
R_ACQUA['f04_sec']=acqua_secchio
@ripresa
def f04_secchio():
    Z,S=bagno_f04('intero',((13,132,128),(2,36,40),43,8,(0,36,42))); w=FX.AcquaF('f04_sec',acqua(sporca=.05,nome='acqua_v')); s=secchio('#2f6fb0'); O=[s]+list(s.children_recursive); n=math.ceil(SEC/PASSO)
    def anim(f):
        k=round(f/PASSO); w.posa(min(k,n-1)); e=sm(fra(f,0,12)); u=sm(fra(f,SEC-22,SEC-4)); a=math.radians(-(20+58*e)*(1-u*.8)-0); q=v3(mix(46,13.7,e)+34*u,mix(70,60.7,e)+14*u,44); R_=Matrix.Rotation(-math.radians((20+66*e)*(1-.85*u)),4,'Y'); s.matrix_world=Matrix.Translation(q)@R_@Matrix.Translation((1.30,0,-2.55))
    return dict(n=SEC,anim=anim,camp=8,lastra=40,mobili=[w.o]+O,mar=.02)
SCI=112
def acqua_sciacquo():
    n=math.ceil(SCI/PASSO); Z,S,fl=flusso_alto('f04_sci',n,23.2); c=S.c; i=c.k(.045)
    for j in range(16): th=2*math.pi*j/16+.1; u,v,d=c.anello(i,th,-1.15); cu,cv=c.C[i]; e=np.array([u-cu,d]); e/=np.linalg.norm(e); p=S.P(u,v,d); ve=S.P.asse(S.P.u)*(-1.6*e[0]-2.2*e[1])+S.P.asse(S.P.d)*(-1.6*e[1]+2.2*e[0]); fl.fonte(tuple(p),.082,(ve.x,ve.y,-6.0),da=10,a=2*n-86,apre=12,agita=.10)
    fl.lancia(); os.environ.get('SOLO') or FX.pelli('f04_sci')
R_ACQUA['f04_sci']=acqua_sciacquo
@ripresa
def f04_sciacquo():
    Z,S=bagno_f04('intero',C_ALTO4); w=FX.AcquaF('f04_sci',acqua(sporca=.05,nome='acqua_v')); n=math.ceil(SCI/PASSO)
    def anim(f): w.posa(min(round(f/PASSO),n-1))
    return dict(n=SCI,anim=anim,camp=8,lastra=40,mobili=[w.o],mar=.02)
@ripresa
def f04_intero(): Z,S=bagno_f04('intero',C_SEZ); return dict(n=1,anim=lambda f:None,camp=10,lastra=44)
# ---------- 26/12: «la sonda per gabinetto, come funziona, spiegalo meglio»: la sonda tutta intera, dalla manovella alla punta ----------
C_INT=None
def sonda_intera4(S):
    P=S.P; m,_=mat('guaina_g',c=(.62,.63,.64),m=1.,r=.22); g,_=mat('guaina_r',c=(.75,.10,.05),r=.4); ne,_=mat('impu4',c=(.03,.03,.033),r=.55); gi,_=mat('pomolo4',c=(.80,.42,.03),r=.42,coat=.2)
    L,L2=forma4(S,47.); o=tubo(L,.085,24,m,'sonda'); q=tubo(L2,.125,24,g,'guaina2'); d=(L[0]-L[1]).normalized(); top=L[0]; im=tubo([top-d*1.1,top+d*.25],.17,24,ne,'impugnatura4')
    for x,n in ((o,'sonda'),(q,'guaina2'),(im,'impugnatura4')): x['nome']=n
    a=Vector((0,1,0)) if abs(d.y)<.9 else Vector((1,0,0)); e1=d.cross(a).normalized(); e2=d.cross(e1).normalized(); C=bpy.data.objects.new('manovella4',None); bpy.context.scene.collection.objects.link(C); A=[tubo([Vector((0,0,-3.6)),Vector((0,0,.0))],.055,16,m,'asta4'),tubo(curva([Vector((0,0,-.05)),Vector((0,0,.55)),Vector((1.05,0,.55)),Vector((1.05,0,1.3))],.03,.22),.06,16,m,'manovella4'),tubo([Vector((1.05,0,.72)),Vector((1.05,0,1.5))],.15,24,gi,'manovella4')]
    for x,n in zip(A,('asta4','manovella4','manovella4')): x['nome']=n; x.parent=C
    B=Matrix((e1,e2,d)).transposed().to_4x4()
    def giu(k,an,sp=Vector((0,0,0))): C.matrix_world=Matrix.Translation(top+sp+d*(2.05-k*K))@B@Matrix.Rotation(an,4,'Z')
    giu(0,0); return [o,q,im],A,giu,d
@ripresa
def f04_intera():
    Z,S=bagno_f04('taglio',C_SEZ); P=S.P; con_acqua_sez(S,L_GIU,21.5); C,L=macchinina(); xo=S.c.dove(26.4,17.2); posa_auto(S,C,xo); G,A,giu,d=sonda_intera4(S); St=strada_molla(S,xo-.015); M=Molla(St,nome='molla_sonda'); MW0=[o.matrix_world.copy() for o in G]; lun=sum((b-a).length for a,b in zip(St,St[1:]))/K; bpy.context.view_layer.update()
    ca=bpy.context.scene.camera; c=P(44,54,0); n_=(P(0,0,1)-P(0,0,0)).normalized(); 
    if (ca.location-c).dot(n_)<0: n_=-n_
    ca.location=c+n_*26.5+(P(0,1,0)-P(0,0,0)).normalized()*3.2+(P(1,0,0)-P(0,0,0)).normalized()*2.0; ca.rotation_euler=(c-ca.location).to_track_quat('-Z','Y').to_euler(); ca.data.lens=50; ca.data.dof.focus_distance=(ca.location-P(36,27,0)).length
    def anim(f):
        a=1-sm(fra(f,2,24)); sp=d*(5.6*a); k=min(1,max(0,fra(f,34,92))); [setattr(o,'matrix_world',Matrix.Translation(sp)@m0) for o,m0 in zip(G,MW0)]; giu(lun*k,-2*math.pi*4.0*k,sp); M.punta(k); M.o.hide_render=bool(k<=0)
        q=min(1,max(0,fra(f,90,97))); posa_auto(S,C,xo+.004*math.sin(f*.8)*q,3*math.sin(f*.9)*q)
    return dict(n=104,anim=anim,camp=8,lastra=52,mobili=G+A+[M.o,C]+L,fuori_no=('sonda','guaina2','impugnatura4','asta4','manovella4'),mar=.03)
@ripresa
def f04_doccia():
    exec(compile(open('/home/claude/corso/lezioni/E06/riprese.py').read(),'/home/claude/corso/lezioni/E06/riprese.py','exec'),globals()); exec(compile(open('/home/claude/corso/lezioni/comuni/doccia.py').read(),'doccia.py','exec'),globals()); Z=doccia(D6_ALTO,flac=False); w,V=acqua_piatto(5.9,acqua(sporca=.10,nome='acqua_pul',tinta=(.86,.93,.96)),190); r=np.hypot(V[:,0],V[:,2]-47); th=np.arctan2(V[:,2]-47,V[:,0]); rg=np.random.default_rng(5); P=[(rg.uniform(-16,16),74+rg.uniform(-2,2),34+rg.uniform(-13,13)) for _ in range(38)]; G=GettiD(P,[(rg.normal(0,6),-60,rg.normal(0,6)) for _ in P],r=.13,fondo=4.2,seme=3)
    def anim(f):
        t=sm(fra(f,8,26)); y=3.10+.42*t+t*(.07*np.sin(r*.95+f*.95+1.2*np.sin(th*2+f*.11))+.05*np.sin(V[:,0]*.9-f*.7)*np.cos(V[:,2]*.8+f*.5))-.35*np.exp(-(r/3.2)**2); w.data.vertices.foreach_set('co',np.stack([V[:,0]*K,-V[:,2]*K,y*K],1).astype(np.float32).ravel()); w.data.update(); w.hide_render=bool(t<=.02); G.posa(f,1.,da=4)
    return dict(n=64,anim=anim,camp=8,lastra=44,mobili=[w,G.o],bordo=(.0,1,.0,1),mar=.02)
# ---------- 26/12, sera: le scene delle 18 domande (mani, molla che gira, attrezzi in fila) ----------
exec(compile(open('/home/claude/corso/lezioni/F04/nuove18.py').read(),'nuove18.py','exec'),globals())
# ---------- 27/12, notte: le mani che fanno tutto (secchio, sciacquone, sonda, sacco) ----------
exec(compile(open('/home/claude/corso/lezioni/F04/nuove19.py').read(),'nuove19.py','exec'),globals())
