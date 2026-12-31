















def _lez27(l):
    g=globals(); k='_lez27_'+l
    if k not in g: d={a:b for a,b in g.items() if not a.startswith(('_lez27_','_gm_'))}; d['R']=r=type('R_',(dict,),{'__missing__':lambda s_,k_: g['R'][k_]})(); d['ripresa']=lambda f: (r.__setitem__(f.__name__,f),f)[1]; exec(compile(open(f'/home/claude/corso/lezioni/{l}/riprese.py').read(),l,'exec'),d); g[k]=d
    return g[k]
SM27=bool(_ev27('SENZAMANI27'))
def Mano27(lato): return Man10(lato) if not SM27 else None
def OM27(*m): return [o for h in m if h for o in h.O]
# ---------- 1. LA CARTA SULLO SCARICO
_carta27=e08_carta
def mano_carta27(R):
    E=a27(-.45,0,-.893); LA=a27(.893,0,-.45); H=a27(1.35,75.0,28.75); Q=None if R is None else presa27(R,'carta',dict(t=(H-a27(0,.03,0),(0,1.,0)),i=(H+a27(0,.03,0)+LA*.25,(0,-1.,0)),m=(H+a27(0,.03,0)-LA*1.35+E*.1,(0,-1.,0))),E*.72+a27(0,-.62,0),a27(-.35,-.55,-.62),H+a27(3.4,4.2,4.6),scatola27(H+E*1.8,(2.5,.02,2.5)),(26,92,64),storta=.25)
    if Q: g_=Q[0].copy(); g_[8:16]=(-2,76,84,46,-4,80,86,48); T_=tra(*H)@rot(tuple(np.cross(a27(.594,0,.804),a27(0,1.,0))),6)@tra(*-H)@Q[1]; Q=(g_,T_,Q[2],g_+APRE10*np.r_[np.ones(8),np.zeros(8),np.ones(5)]*.9,tra(0,.4,0)@T_)
    def posa(i,P0):
        v=1-va27(i,.4,8.6); d=a27(17.,13.,21.)*v+a27(0,2.2,0)*(1-va27(i,6.5,11.8)); s=(P0-a27(1.35,0,28.75))@E; t=(P0-a27(1.35,0,28.75))@LA; w=va27(i,8.,11.8); f0,ka=math.radians(-14+14*w),math.radians(11.5-9.*w)+.010*math.sin(i*1.3)*(1-w); q=np.linspace(0,1,9)[None]*np.maximum(s,0)[:,None]; fi=f0+ka*q; h=np.where(s<0,s*math.cos(f0),np.trapezoid(np.cos(fi),q,axis=1)); y=np.where(s<0,-s*math.sin(f0),-np.trapezoid(np.sin(fi),q,axis=1)); X=(H+d)[None]+E[None]*h[:,None]+LA[None]*t[:,None]+a27(0,1,0)[None]*y[:,None]; X[:,1]=np.maximum(X[:,1],P0[:,1]); c=va27(i,12.4,14.); X=X*(1-c)+P0*c
        if R is not None: q_=va_con27(Q,tra(*d),Q[2]+d); q_=q_ if i<11.9 else esce27(R,q_,i,11.9,20.5,(17,15,22),L=(.62,.30,.72),R=3.5); mano27(R,q_,.6<i<20.4)
        return X
    return posa
@ripresa
def e08_carta():
    d=_carta27(); o=d['mobili'][0]; an=d['anim']; an(0.); n=len(o.data.vertices); V=np.empty(n*3,np.float32); o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3)/K; P0=np.c_[V[:,0],V[:,2],-V[:,1]].astype(float); R=Mano27('right'); posa=mano_carta27(R)
    def anim(f):
        i=f/1.25; o.hide_render=bool(i<.6)
        if i<22: X=posa(i,P0); o.data.vertices.foreach_set('co',(np.c_[X[:,0],-X[:,2],X[:,1]]*K).astype(np.float32).ravel()); o.data.update()
        else: an((i-22)*1.25+12.5); [setattr(q,'hide_render',True) for q in OM27(R)]
    return dict(n=78,anim=anim,camp=8,lastra=40,mobili=[o]+OM27(R),mar=.04,fuori_no=('mano','foglietto'))
# ---------- 2. LA TORCIA NELLO SCARICO: si guarda da sopra, dritto; in fondo al tubo c'è l'acqua del sifone
class Torcia27:
    def __init__(s,apre=30,tenera=.08): s.A,s.c=attrezzo('torcia'); s.O=[o for o in s.A.oggetti('a.torcia') if o.type=='MESH']; s.l=torcia_luce((0,60,0),(0,0,0),1.); s.l.data.spot_size=math.radians(apre); s.l.data.shadow_soft_size=tenera
    def posa(s,p,verso,forza=1.,luce=None):
        p=Vector(p); y=-(Vector(verso)-p).normalized(); x=Vector((0,0,1)).cross(y).normalized(); M=Matrix((x,y,x.cross(y))).transposed().to_4x4(); s.c.matrix_basis=W0@Matrix.Translation(p-y*6.)@M; q=Vector(luce) if luce else p-y*.8; s.l.location=v3(*q); s.l.rotation_euler=(v3(*verso)-v3(*q)).to_track_quat('-Z','Y').to_euler(); s.l.data.energy=max(.001,forza); return p+y*8.2,-y
YT27=51.4
def torcia_dove27(i): v=1-va27(i,.6,10.5)+va27(i,37.,46.); g=.30*math.sin(i*.31)*va27(i,12.,16.); return a27(5.4+17*v+g,83.5+3.*v,30.6+17*v),a27(.3+.4*g+8*v,60.,26.+6*v),va27(i,2.,9.)*(1-va27(i,38.,44.))
@ripresa
def e08_torcia():
    Z=bagno_e01(_cv27('CAM27T','((.35,134,28.2),(.35,72.9,26.1),84,12,(0,66,26))')); Z.mostra('piletta.capelli',False); m=mat('acqua_f27',c=(.045,.050,.040),r=.02,spec=.8,coat=.6)[0]; w=torn9('acqua',[(.001,YT27),(1.47,YT27),(1.52,YT27+.06)],m); posa9(w,Matrix.Translation((0,0,26))); T=Torcia27(26,.10); R=Mano27('right')
    for q_ in Z.oggetti('piletta'):
        if q_.name=='piletta.001': q_.hide_render=True
    def anim(f):
        i=f/1.25; p,ve,k=torcia_dove27(i); c,as_=T.posa(tuple(p),tuple(ve),95.*k,luce=tuple(p*.6+a27(1.0,84.,27.6)*.4)); si=.8<i<45.8; [setattr(o,'hide_render',not si) for o in T.O]
        if R: mano_torcia27(R,a27(*c),a27(*as_),si)
    return dict(n=60,anim=anim,camp=12,lastra=60,mobili=T.O+OM27(R),mar=.03,fuori_no=('mano','torcia'))
def mano_torcia27(R,c,as_,si=True):
    if not hasattr(R,'_to27'): R._to27=R.pugno(c,as_,np.cross(as_,a27(.80,-.05,.60)),1.45); R._c27=np.array(c,float); R._a27=np.array(as_,float)
    v=np.cross(R._a27,as_); X=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); M=np.eye(4); M[:3,:3]=np.eye(3)+X+X@X/(1+float(R._a27@as_)); M[:3,3]=np.array(c)-M[:3,:3]@R._c27; T=M@R._to27[1]; R.posa(R._to27[0],T,np.array(c)+a27(27,3.,21)) if si else None; [setattr(o,'hide_render',not si) for o in R.O]
# ---------- 3. LA GOMMA DELLA VALVOLA: quella nera, sotto il corpo
def fermo_mette27(cam):
    g=globals(); prima,g['C9']=g['C9'],cam; d=_mette27(); g['C9']=prima; bpy.context.view_layer.update(); d['anim'](62*1.25); V=[o for o in bpy.data.objects if o.get('nome') in ('valvola','coperchio_valvola','gomma_valvola','membrana') and o.type=='MESH']; B={o.name:o.matrix_world.copy() for o in V}; d['anim'](40*1.25); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.get('nome') in ('mano','carta')]; [setattr(o,'hide_render',False) for o in V]; rubinetti27(True)
    return V,B
MV27=MT9@Matrix.Translation((XA9,HA9,0))@gx9(-90,'Y')
class Schiuma27:
    def __init__(s,P,N,r=(.045,.13),seme=4,m=None):
        rg=np.random.default_rng(seme); m=m or mat('schiuma27',c=(.93,.94,.95),r=.16,sss=.25,coat=.4)[0]; s.L=[]
        for p,n in zip(P,N):
            q=rg.uniform(*r)*(1. if rg.uniform()<.8 else 1.5); o=sfera_('schiuma27',q,m); o['nome']='schiuma27'; s.L.append((o,Vector(np.array(p)+np.array(n)*q*.35+rg.normal(0,.07,3))))
        s.O=[o for o,_ in s.L]
    def posa(s,q,M):
        for k,(o,p) in enumerate(s.L): o.matrix_world=W0@M@Matrix.Translation(p); o.hide_render=bool(k>=q*len(s.L))
def sfera_(nome,r,m): V,F=tornio([(r*K*math.sin(a),-r*K*math.cos(a)) for a in np.linspace(.02,math.pi-.02,9)],12); return oggetto(nome,[(x,y,z) for x,y,z in V],F,m)
CB27=_cv27('CAM27G','((20,88,112),(3,57,50),66,9,(2,57,52))')
def dritta27(p,y): y=a27(*y)/np.linalg.norm(y); x=a27(1,0,0)-y*y[0]; x/=np.linalg.norm(x); M=np.eye(4); M[:3,:3]=np.c_[x,y,np.cross(x,y)]; M[:3,3]=p; return Matrix(M.tolist())
VB27=dritta27((2.,57.,52.),(-.05,-.75,-.66))
# ---- la valvola in mano, capovolta, e l'indice bagnato che gira sulla gomma
CHIUSE27=np.array([0,0,0,0,-2,54,62,36,-2,60,68,38,-4,64,70,40,0,0,0,0,0],float)
def valvola_sdf27(P):
    r=np.hypot(P[:,0],P[:,2]); y=P[:,1]; c=lambda R,a,b: (lambda u,v: np.hypot(np.maximum(u,0),np.maximum(v,0))+np.minimum(np.maximum(u,v),0))(r-R,np.abs(y-(a+b)/2)-(b-a)/2); return np.minimum(c(3.4,-3.75,2.45),c(4.0,1.15,5.05))
def mani_bagna27(L,R,i):
    V=np.array(VB27); q=lambda g,y,r: (a27(r*math.cos(math.radians(g)),y,r*math.sin(math.radians(g))),-a27(math.cos(math.radians(g)),0,math.sin(math.radians(g)))); I_=np.linalg.inv(V); w=lambda v: I_[:3,:3]@a27(*v); W=lambda p: (I_@np.r_[a27(*p),1])[:3]
    QL=presa27(L,'bagna_sin',dict(t=q(292,-.7,3.4),i=q(68,-1.6,3.4),m=q(62,.3,3.4),a=q(66,2.3,4.0)),w((.25,.10,-.96)),w((.96,0,.25)),q(184,.3,5.0)[0],valvola_sdf27,W((-16,43,84)),storta=.35)
    QR=presa27(R,'bagna_des',dict(i=(a27(1.75,-3.15,0),a27(0,1,0))),w((-.60,.55,-.58)),w((-.15,-.80,-.58)),a27(1.75,-3.15,0)+w((5.2,-5.0,5.0)),valvola_sdf27,W((25,34,76)),storta=.3,g0=CHIUSE27)
    g=QR[0].copy(); g[4:16]=CHIUSE27[4:16]; k=va27(i,9.,34.5); t=math.radians(-60+350*k); d=V[:3,:3]@a27(1.32*math.cos(t)-1.75,.42,1.32*math.sin(t)); e=1-va27(i,1.,8.4)+va27(i,34.5,41.); v=a27(20,-9,22)*e**1.1+V[:3,:3]@a27(0,-1.5,0)*(1-va27(i,7.4,9.4)+va27(i,34.2,35.8)); T=tra(*(d+v))@V; mano27(R,(g,T@QR[1],(V@np.r_[QR[2],1])[:3]+d*.5+v,g,T@QR[1]),.9<i<40.8)
    Q=va_con27(QL,V,(V@np.r_[QL[2],1])[:3]); mano27(L,vivo27(Q,i,1.,.6))
# <<< BAGNA
@ripresa
def e08_bagna():
    V,B=fermo_mette27(CB27); L,R=Mano27('left'),Mano27('right'); I=(W0@MV27@W9i).inverted(); A=np.radians(np.linspace(-52,298,120)); rg=np.random.default_rng(3); r=rg.uniform(1.98,2.28,120); S=Schiuma27(np.c_[r*np.cos(A),-3.19+0*A,r*np.sin(A)],np.tile((0,-1.,0),(120,1)))
    def anim(f):
        i=f/1.25; [setattr(o,'matrix_world',W0@VB27@W9i@I@B[o.name]) for o in V]; S.posa(va27(i,9.,34.5),VB27); (mani_bagna27(L,R,i) if L else None)
    return dict(n=54,anim=anim,camp=10,lastra=52,mobili=V+S.O+OM27(L,R),mar=.03,fuori_no=('mano','schiuma27','valvola','gomma_valvola'))
# ---------- 4. LA BACINELLA NEL WATER: due mani la tengono dai lati corti, e l'acqua esce da un angolo. L'acqua che cade è quella già calcolata per F04 (f04_sec)
BET27=48.
LAB27=a27(-15.1*.93,7.75,-12.0*.93)
class AcquaBac27:
    def __init__(s,m,liv=4.2,n=88): s.n,s.liv=n,liv; s.o=oggetto('acqua_in27',[(0,0,0)]*(n+1),[(n,(i+1)%n,i) for i in range(n)],m); s.o['nome']='acqua'
    def dentro(s,Q): y=np.clip(Q[:,1],0,8); r=4.2; q=np.c_[np.abs(Q[:,0])-(11.7+.31*y-r),np.abs(Q[:,2])-(8.8+.31*y-r)]; return (np.hypot(np.maximum(q[:,0],0),np.maximum(q[:,1],0))+np.minimum(q.max(1),0)-r<0)&(Q[:,1]>.45)&(Q[:,1]<7.9)
    def posa(s,M,cala=0.):
        I=np.linalg.inv(M); le=min((M@a27(0,s.liv,0,1))[1],(M@np.r_[LAB27,1])[1]-.10)-cala; G=np.array([(x,y,z,1.) for y in (.7,1.5,2.5,4,5.5,7.2) for x in np.linspace(-13,13,14) for z in np.linspace(-10,10,11)]); G=G[s.dentro(G)]; W=G@M.T; k=int(np.argmin(np.abs(W[:,1]-le)+.02*np.abs(G[:,0]+G[:,2]))); c=W[k,:3].copy(); s.o.hide_render=bool(abs(c[1]-le)>1.2)
        if s.o.hide_render: return
        c[1]=le; th=np.arange(s.n)*2*math.pi/s.n; D=np.c_[np.cos(th),0*th,np.sin(th)]; a,b=np.zeros(s.n),np.full(s.n,60.)
        for _ in range(22): m=(a+b)/2; ok=s.dentro((np.c_[c+D*m[:,None],np.ones(s.n)]@I.T)[:,:3]); a=np.where(ok,m,a); b=np.where(ok,b,m)
        P=np.r_[c+D*a[:,None],[c]]; s.o.data.vertices.foreach_set('co',(np.c_[P[:,0],-P[:,2],P[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
def versa_dove27(i,sec): e=va27(i,0,12); u=va27(i,(sec-22)/1.25,(sec-4)/1.25); a=(2+13*e+74*min(1.,max(0.,(i-12.4)/38.)))*(1-.93*u); q=a27(46-32.3*e+34*u,70-9.3*e+14*u,44); return tra(*q)@rot((0,0,1),a)@rot((0,1,0),90-BET27)@tra(*(-LAB27)),a
SPV27=eval(os.environ.get('SPV27','(.08,0,0)'))
def mani_versa27(R,L,M,a):
    Q=presa27(R,'bacinella37',{},(0,0,1),(1,0,0),(0,0,0),None,(28,27,66)); Q=va_con27(Q,tra(*SPV27),Q[2]); X=np.array(M)@np.array(tra(0,0,-24)); k=a/90.
    for m,q in ((R,Q),(L,specchio27(Q))):
        q=va_con27(q,X); h=q[1][:3,3]; e=(np.array(M)[:3,:3]@np.array([.12*(1 if m is R else -1),.30,.95]))*30.; e2=np.array([20.,-3.,22.]); d=e*(1-.5*k)+e2*(.5*k); mano27(m,(q[0],q[1],h+d,q[3],q[4]))
# <<< VERSA
def gialli27(*MA):
    for m in MA:
        H=m.H; H.gialla=True; n,r=len(H.S.V),len(H.orlo); a=H.mo.data.attributes
        for nm,v in (('manica',.2),('manica_v',1.)):
            if nm in a: A=np.empty(len(a[nm].data),np.float32); a[nm].data.foreach_get('value',A); A[n:n+10*r]=v; a[nm].data.foreach_set('value',A)
        if getattr(H,'ph',None): H.ph['q']=12.2+(H.ph['q']-5.05)*.58
AZZ27=(.0423,.3663,.4621)
@ripresa
def e04_versa(): return e08_versa.__wrapped__(True) if hasattr(e08_versa,'__wrapped__') else e08_versa(True)
@ripresa
def e08_versa(lavello=False):
    D=_lez27('F04'); Z,S=D['bagno_f04']('intero',_cv27('CAM27V',repr(D['CSE9']))); w=FX.AcquaF('f04_sec',D['acqua'](sporca=.34,nome='acqua_v',tinta=(.50,.47,.35))); prima=set(bpy.data.objects); bacinella18(); bpy.context.view_layer.update(); BO=[o for o in bpy.data.objects if o not in prima and o.type=='MESH' and not o.hide_render]; C=np.concatenate([np.array([tuple(o.matrix_world@Vector(c)) for c in o.bound_box]) for o in BO]); lo,hi=C.min(0),C.max(0); T0=Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2]))
    for o in BO: o['nome']='bacinella'; o['m27']=[float(v) for r in (T0@o.matrix_world) for v in r]; o.parent=None
    IN=AcquaBac27(D['grigia']('acqua_in27',.45)); R,L=Mano27('right'),Mano27('left'); SEC,PASSO=D['SEC'],D['PASSO']; n=math.ceil(SEC/PASSO)
    if lavello:
        gialli27(R,L); az=mat('bac_azz27',c=AZZ27,r=.33,coat=.3)[0]
        for o in BO:
            for k in o.material_slots: k.link='OBJECT'; k.material=az
    def anim(f):
        i=f/1.25; w.posa(min(round(f/PASSO),n-1)); M,a=versa_dove27(i,SEC); X=Matrix(np.array(W0)@M@np.linalg.inv(np.array(W0)))
        for o in BO: v=o['m27']; o.matrix_world=X@Matrix([list(v[4*j:4*j+4]) for j in range(4)])
        IN.posa(M); IN.o.hide_render=bool(IN.o.hide_render or i>50.6); (mani_versa27(R,L,M,a) if R else None)
    return dict(n=SEC,anim=anim,camp=8,lastra=40,mobili=[w.o,IN.o]+BO+OM27(R,L),mar=.02,fuori_no=('mano','bacinella'))
# ---------- 5. LE MISURE SUL FOGLIO: la mano scrive con la penna (gli aiuti sono quelli di a10_lista, A10/nuove27.py)
RIGHE27=(('Tubo: 3,2 = da 32',8.,19.),('Fino al muro: 21 + 6 = 27',22.,34.),('Buco: 4,7 = da 40',37.,47.),('Sopra: 20 liberi',50.,59.))
_SCRIVE27='''
def scrive_misure27(righe):
    exec(compile(open('/home/claude/corso/lezioni/O01/vere.py').read(),'O01/vere.py','exec'),globals()); tavolo_vero(C_DOC,tazza=False); C=Foglio(15.,21.,0,3.,1.2,ppc=60,seme=4,nome='foglio9',ruga=.5); W=C.ppc; B=quadretti(C.vuoto((249,248,243)),W); d_=ImageDraw.Draw(B); d_.text((1.2*W,.75*W),'Valvola: le misure',font=car('mano',int(1.25*W)),fill=(24,28,34)); d_.line((1.2*W,2.5*W,11.6*W,2.45*W),fill=(24,28,34),width=5)
    G=[W_(a*1.25,b*1.25,1.2,3.1+1.75*k,t,1.15) for k,(t,a,b) in enumerate(righe)]; ini,fin=righe[0][1],righe[-1][2]; inquadra(angoli(C,(.5,.3,14.6,10.6)),(.05,.83,.56),marg=(.05,.05)); PE=Penna(); MA={'right':mano27('right',True,manica=60.)}; g,Tp=PR27['pen_b']
    def foglio(f): I=B.copy(); disegna_gesti(I,G,f,W); return I
    def anim(f):
        i=f/1.25; C.mostra(foglio(f),round(f*2)); (x,y),su=penna_su_gesti(G,f); v=1-S27((i+.5)/(ini-.5))+S27((i-fin-1.)/6.); p=np.array(C.dove(x*W,y*W))+np.array((0,su,0))+np.array((22.,7.,26.))*v; M=penna_M27(p,(.465,.743,.481),(.80,-.58,.15)); PE.p.matrix_world=nel27(M); T=M@tr27((0,3.5,0))@Tp; mani_in_scena27(MA,[('right',g,T,verso27(T,(.55,.10,.83),24.))] if v<.985 else []); [setattr(o,'hide_render',v>=.985) for o in PE.O]
    return dict(n=int((fin+9)*1.25),anim=anim,camp=10,lastra=44,mobili=[C.o]+PE.O+MA['right'].O,mar=.02,fuori_no=('mano','penna9'),**solo_bozza27(schermo=dict(o=C.o,img=foglio)))
'''
@ripresa
def e08_scrive(): D=_lez27('A10'); exec(compile(_SCRIVE27,'scrive27','exec'),D); return D['scrive_misure27'](RIGHE27)
# ---------- 6. IL SIFONE A U, al posto di quello a bicchiere: due ghiere sulla curva
def tubo_c27(nome,P,r,m): return nm(tubo([v3(*p) for p in P],r*K,40,m,nome),nome)
def arco27(y,z,r,a0,a1,n=20): return [(0,y+r*math.sin(t),z+r*math.cos(t)) for t in np.radians(np.linspace(a0,a1,n))]
def sifone_u27(m=None):
    m=m or bianco9(); g=lambda n,y,z,giu=False: posa9(SV9['ghiera_32'](n,m,0.),Matrix.Translation((0,y,z))@(gx9(180,'X') if giu else Matrix.Identity(4))); g('sifone.ghiera_alta',59.5,26); g('sifone.ghiera_curva',47.4,26); g('sifone.ghiera_curva',47.4,17.4)
    tubo_c27('sifone.tubo_alto',[(0,60.6,26),(0,55,26),(0,49,26)],1.6,m); tubo_c27('sifone.curva',[(0,48.6,26),(0,46,26)]+arco27(44.2,21.7,4.3,0,-180,30)+[(0,46,17.4),(0,48.6,17.4)],1.75,m); tubo_c27('sifone.tubo',[(0,48.2,17.4),(0,49.6,17.4)]+arco27(YA9-3.4,14.0,3.4,0,90,16)+[(0,YA9,9),(0,YA9,-4)],1.6,m); [posa9(torn9('sifone.curva',[(1.7,-.5),(2.02,-.5),(2.1,-.2),(2.02,.1),(1.7,.1)],m),Matrix.Translation((0,47.0,z))) for z in (26,17.4)]
@ripresa
def e08_u():
    S=Stanza9(_cv27('CAM27N','((58,34,82),(0,50.5,15),48,9,(0,50,18))'),tubo_vecchio=False); [S.Z.mostra(k,False) for k in SIF9]; [setattr(o,'hide_render',True) for o in (S.gh,S.gc)]; posa9(gomma_m9(True),AZ9(0)); sifone_u27(); return dict(n=1,anim=lambda f:None,camp=10,lastra=52)
# ---------- 7. DENTRO UN MOBILE: due fori nel fianco (l'aria), e la valvola al suo posto
@ripresa
def e08_mobile():
    fermo_mette27(_cv27('CAM27M','((46,58,112),(-3,46,14),36,10,(0,56,16))')); m,n=mat('lam27',c=(.62,.585,.53),r=.42); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeMapping',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':(9.,9.,.35)}).outputs[0],'Scale':3.,'Detail':6.}); r_=n('ShaderNodeValToRGB',{0:t.outputs[0]}); r_.color_ramp.elements[0].color=(.36,.27,.18,1); r_.color_ramp.elements[1].color=(.50,.39,.27,1); n.su('Base Color',r_.outputs[0]); P=lambda k,*q: bl9(k,*q,m,.08)
    si=P('fianco',-29.,-27.2,8.,69.,.3,42.); P('fianco',27.2,29.,8.,69.,.3,42.); P('mobile',-27.2,27.2,8.,9.8,.3,42.); P('mobile',-27.2,27.2,2.,8.,38.,39.8); d=P('anta',0,28.6,10.,68.6,0,1.8); d.matrix_world=W0@Matrix.Translation((29.,0,42.2))@gx9(-76,'Y')@W9i@d.matrix_world
    for y in (59.,19.): x=torn9('t',[(0,-6),(2.6,-6),(2.6,6),(0,6)],m); posa9(x,Matrix.Translation((-28.,y,14.))@gx9(90,'Z')); bpy.context.view_layer.update(); G9['scava'](si,[x])
    return dict(n=1,anim=lambda f:None,camp=10,lastra=56)
# ---------- 8. LA SPESA: i pezzi sul banco, e la scatola della valvola. Nessuna marca
_taglia27=e08_taglia
def tubo_intero27(d):
    L=[o for o in bpy.data.objects if o.get('nome')=='tubo_valvola' and o.type=='MESH']; b=bianco9(); U=tubo_v9('tubo_valvola',0,LU9,b,mat('pp_bd9',c=(.52,.52,.51),r=.5)[0],1.6,1.42); posa9(U,MB9@X9()); T=[o for o in L if max(v.co.z for v in o.data.vertices)/K>20]; an=d['anim']
    def anim(f):
        an(f); i=f/1.25; U.hide_render=bool(i>=26.5)
        for o in T: o.hide_render=bool(i<26.5)
    return dict(d,anim=anim,mobili=list(d['mobili'])+[U])
@ripresa
def e08_taglia(): return tubo_intero27(_taglia27())
def scatola_valvola27(x,z,g=0.,y=0.):
    B=[bl9('scatola27',-4.6,4.6,0,12.4,-4.6,4.6,mat('cartone_b27',c=(.72,.73,.72),r=.62)[0],.05),bl9('scatola27',-4.62,4.62,9.7,12.41,-4.62,4.62,mat('cartone_v27',c=(.035,.16,.21),r=.55)[0],.05)]; M=Matrix.Translation((x,y,z))@gx9(g,'Y'); T=[]
    for t,h,yy,c in (('VALVOLA',1.05,11.45,(.92,.92,.90)),('antigorgoglio',.92,10.3,(.92,.92,.90)),('per lavabo',.80,8.6,(.05,.06,.07)),('32',1.7,6.9,(.05,.06,.07)),('A',3.3,3.1,(.45,.03,.02))): o=testo_su(t,h,c,'scatola27'); o.matrix_world=W0@M@Matrix.Translation((0,yy,4.64))@W9i@Matrix.Rotation(math.pi/2,4,'X'); T.append(o)
    a=torn9('scatola27',[(2.25,0),(2.45,0),(2.45,.03),(2.25,.03)],mat('cartone_a27',c=(.45,.03,.02),r=.55)[0]); posa9(a,M@Matrix.Translation((0,3.1,4.62))@gx9(90,'X'))
    for o in B: o.matrix_world=W0@M@W9i@o.matrix_world
    return B+T+[a]
@ripresa
def e08_spesa():
    exec(compile(open('/home/claude/corso/lezioni/comuni/tavolo.py').read(),'tavolo.py','exec'),globals()) if 'testo_su' not in globals() else None
    globals()['C9T'],pr=_cv27('CAM27P',repr(C9T)),C9T; d=tubo_intero27(_taglia27()); d['anim'](0.); globals()['C9T']=pr; bpy.context.view_layer.update(); piccoli=[o for o in bpy.data.objects if o.get('nome')=='tacca' and o.type=='MESH' and max((o.matrix_world@Vector(c)).z for c in o.bound_box)<5.*K]; [setattr(o,'hide_render',True) for o in piccoli+[o for o in bpy.data.objects if o.get('nome') in ('sifone.ghiera_tubo','rosone')]]; scatola_valvola27(*_cv27('SCA27','(31.,-17.,-24.)')); return dict(n=1,anim=lambda f:None,camp=10,lastra=56)
# ---------- 9. DOPO IL LAVORO SI RIAPRONO I DUE RUBINETTI: il tubo nuovo e la valvola ci sono. Le mani e il cacciavite sono quelli di D02 (nuove18.py, _arresto_mani)
def riapri27(lato):
    D=_lez27('D02'); S=Stanza9(C9,tubo_vecchio=False); T=TuboV9(); T.posa(MT9); posa9(gomma_m9(False),AZ9(0)); V=ValvS9(); V.posa(MV27); S.sifone(0,0,0,0.,YS9,0.); z=ZB9-.078; posa9(S.gh,AZ9(z,ys9(z))); posa9(S.gc,AZ9(z,ys9(z))); vecchio={k:D.get(k) for k in ('importa','luce_bagno')}; D['importa']=lambda *a,**k: S.Z; D['luce_bagno']=lambda *a,**k: None; rubinetti27(True); altro='f' if lato=='c' else 'c'
    try: d=D['_arresto_mani'](lato)
    finally: D.update({k:v for k,v in vecchio.items() if v})
    tubetto27(); return d
@ripresa
def e08_riapri_c(): return riapri27('c')
@ripresa
def e08_riapri_f(): return riapri27('f')
# ---------- 11. IL TUBO VECCHIO SI SPOGLIA: la sinistra lo tiene, la destra sfila la ghiera (con la gomma a cono) e poi il rosone. Dietro, il buco nel muro; i rubinetti sono chiusi
# ---- il tubo vecchio in mano: la sinistra lo tiene, la destra sfila la ghiera con la sua gomma, poi il rosone. Il posto del tubo: x lungo il tubo (zero = metà; a sinistra il capo del muro, a destra quello del sifone)
MSPO27=np.array(tra(2.5,54.,52.)@rot((0,1,0),-9)@rot((0,0,1),4))
def cil27(x0,x1,r): return lambda P: (lambda u,v: np.hypot(np.maximum(u,0),np.maximum(v,0))+np.minimum(np.maximum(u,v),0))(np.hypot(P[:,1],P[:,2])-r,np.abs(P[:,0]-(x0+x1)/2)-(x1-x0)/2)
def spoglia_dove27(i):
    g=9.6+7.2*va27(i,8.2,13.4); r=-2.2+19.*va27(i,24.4,32.6); return g,r,a27(17,-17,14)*va27(i,13.,18.2)**1.1,a27(17,-17,14)*va27(i,32.2,37.6)**1.1
def mani_spoglia27(L,R,i):
    q=lambda x,g,r: (a27(x,r*math.sin(math.radians(g)),r*math.cos(math.radians(g))),-a27(0,math.sin(math.radians(g)),math.cos(math.radians(g)))); I_=np.linalg.inv(MS27); w=lambda v: I_[:3,:3]@a27(*v); W=lambda p: (I_@np.r_[a27(*p),1])[:3]; V=lambda Q: (MS27@np.r_[Q[2],1])[:3]
    QL=presa27(L,'spoglia_sin',dict(t=q(-6.6,20,1.6),i=q(-6.4,205,1.6),m=q(-8.6,210,1.6),a=q(-10.7,214,1.6)),w((.42,.10,-.90)),w((.30,.80,-.10)),a27(-9.6,-3.1,1.6),cil27(-13.5,13.5,1.6),W((-20,38,82)),storta=.35)
    st=lambda *f: (lambda P: np.min([h(P) for h in f],0)); tu=cil27(-30,3.9,1.6)
    Q1=presa27(R,'spoglia_gh',dict(t=q(.2,322,2.63),i=q(-.35,112,2.63),m=q(1.0,120,2.63)),w((-.38,.42,-.82)),w((-.10,-.85,-.52)),a27(2.0,1.2,5.2),st(cil27(-.95,.95,2.63),tu),W((26,36,82)),storta=.35)
    Q2=presa27(R,'spoglia_ro',dict(t=q(.05,322,3.95),i=q(.0,128,3.95),m=q(.1,100,3.95)),w((-.38,.42,-.82)),w((-.10,-.85,-.52)),a27(2.4,2.0,6.0),st(cil27(-.05,.30,3.95),cil27(.2,1.,2.6),tu),W((26,36,82)),storta=.35)
    g,r,v1,v2=spoglia_dove27(i); mano27(L,vivo27(va_con27(QL,MSPO27,V(QL)),i,1.,.7)); A=i<18.6; Q,x,v=(Q1,g,v1) if A else (Q2,r,v2); d=MS27[:3,:3]@a27(x,0,0); q_=va_con27(Q,tra(*(d+v))@MS27,V(Q)+d*.6+v)
    if A and i<8.2: q_=entra27(R,q_,i,.9,8.,(17,-16,18),L=(.45,-.05,.89),R=5.)
    if not A and i<24.4: q_=entra27(R,q_,i,18.7,24.2,(17,-16,18),L=(.45,-.05,.89),R=5.)
    mano27(R,q_,(1.<i<18.1) or (18.8<i<37.5)); return g,r,v1,v2
# <<< SPOGLIA
CS27=_cv27('CAM27P','((14,74,122),(4.2,54.4,50),66,9,(2.5,54,52))')
@ripresa
def e08_spoglia():
    S=Stanza9(CS27); [S.Z.mostra(i,False) for i in (*SIF9,'sifone.rosone')]; rubinetti27(True); ro=rosone9(); L,R=Mano27('left'),Mano27('right'); A=Matrix(MS27.tolist()); T=lambda *v: Matrix.Translation(tuple(float(q) for q in v)); posa9(S.tu,A@T(-9.1,0,0)@gx9(-90,'Z'))
    def anim(f):
        i=f/1.25; g,r,v1,v2=mani_spoglia27(L,R,i) if L else spoglia_dove27(i); posa9(S.gh,T(*v1)@A@T(g-.2,0,0)@gx9(90,'Z')); posa9(S.gc,T(*v1)@A@T(g+.75,0,0)@gx9(90,'Z')); posa9(ro,T(*v2)@A@T(r,0,0)@gx9(-90,'Z')); [setattr(o,'hide_render',bool(i>18.1)) for o in (S.gh,S.gc)]; ro.hide_render=bool(i>37.5)
    return dict(n=52,anim=anim,camp=10,lastra=52,mobili=[S.gh,S.gc,ro]+OM27(L,R),mar=.03,fuori_no=NO9)
# ---------- 12. GLI ATTREZZI IN FILA, CON IL DITO CHE LI INDICA (serve a tutte le lezioni: fila_dito27(nome, lista come per fila_attrezzi, fermi))
# ---- LA FILA CON IL DITO: gli attrezzi stanno fermi sul telo, e l'indice di una mano li tocca uno per volta, nell'ordine della lista. L'attrezzo k si tocca a 12k+6. fermi: i numeri k in cui, a 12k, la mano è fuori dal quadro (lì la voce parla e l'immagine è ferma); fra un fermo e l'altro il dito passa da un attrezzo al prossimo
PUNTA27=np.array([2,16,14,8,-2,52,60,34,-2,58,66,36,-4,62,68,38,24,44,12,34,24],float)
def tocco27(Q,x,z,w,d):
    a=np.hypot((Q[:,0]-x)/max(w,1.),(Q[:,2]-z)/max(d,1.)); k=a<.20; A=Q[k]; alto=Q[:,1].max()
    if len(A) and A[:,1].max()>.55*alto: return A[int(np.argmax(A[:,1]-.25*np.hypot(A[:,0]-x,A[:,2]-z)))]
    B=Q[Q[:,1]>.86*alto]; return B[int(np.argmin(np.hypot(B[:,0]-x,B[:,2]-(z+d/2))))]
def dito_dove27(i,T,fermi,fondo):
    n=len(T); k=int(min(n-1,max(0,i//12))); a=k
    while a not in fermi and a>0: a-=1
    b=k+1
    while b<n and b not in fermi: b+=1
    fu=lambda p: a27(p[0]*.55+7.,11.,fondo+24.); su=a27(0,1.5,0); N=[(12*a+.7,fu(T[a]))]
    for j in range(a,b): N+=[(12*j+5.0,T[j]+su),(12*j+5.9,T[j]),(12*j+7.5,T[j]),(12*j+8.4,T[j]+su)]+([(12*j+10.7,(T[j]+T[j+1])/2+a27(0,2.6+.07*np.linalg.norm(T[j+1]-T[j]),0)+a27(0,max(T[j][1],T[j+1][1])-(T[j][1]+T[j+1][1])/2,0))] if j+1<b else [])
    N.append((12*b-.5,fu(T[b-1]))); t=[q[0] for q in N]
    if not t[0]<i<t[-1]: return N[0][1],False
    P=np.array([q[1] for q in N]); j=int(np.searchsorted(t,i,'right'))-1; u=sm((i-t[j])/(t[j+1]-t[j])); return P[j]*(1-u)+P[j+1]*u,True
def mano_dito27(R,p,vede=True):
    Q=presa27(R,'indica',dict(i=(a27(0,0,0),a27(0,-1,0))),a27(-.10,-.27,-.957),a27(0,-.962,.27),a27(1.5,3.6,9.2),lambda P: P[:,1],(13,17,36),storta=.4,g0=PUNTA27)
    g=Q[0].copy(); g[4:]=PUNTA27[4:]; r=rot((0,1,0),float(np.clip(-p[0]*.42,-24,24))); M=tra(*p)@r; mano27(R,(g,M@Q[1],p+(r@np.r_[Q[2],1])[:3]*a27(1.,1.,1.)),vede)
# <<< DITO
def gruppo27(*L,aria=2.4):
    def f():
        P=[Pezzo_fila(a) for a in L]; x=-(sum(p.w for p in P)+aria*(len(P)-1))/2
        for p in P: p.x=x+p.w/2; x+=p.w+aria; p.z=-p.d/2; p.y=0.; p.alza(0.); [o.__setitem__('nome27',p.nome) for o in p.O]
    return f
_GR27=lambda n,*L,**k: (n,gruppo27(*L),dict(dritto=True,**k))
def fila_dito27(nome,L,fermi=None,**k):
    fila_attrezzi(nome,L,**k); F=tuple(range(len(L))) if fermi is None else tuple(fermi); come=lambda v: v if isinstance(v,str) else (v[0],getattr(getattr(v[1],'__code__',None),'co_code',b'').hex()[:80],repr(v[2:])); d={}; exec(compile(f"def {nome}():\n    {'dito: '+repr(([come(v) for v in L],F,sorted(k.items())))!r}\n    return _monta_dito27({nome!r},{F!r})",'dito_'+nome,'exec'),globals(),d); return ripresa(d[nome])
def _monta_dito27(nome,fermi):
    d=_monta_fila(nome); an=d['anim']; P=dict(zip(an.__code__.co_freevars,[c.cell_contents for c in an.__closure__]))['P']; an(0.); bpy.context.view_layer.update(); T=np.array([tocco27(p.dove(0.),p.x,p.z+p.d/2,p.w,p.d) for p in P]); fondo=max(p.z+p.d for p in P)+6.; R=Man10('right',95.) if not SM27 else None; NO=[]
    for o in bpy.data.objects:
        if 'nome27' in o: o['nome']=o['nome27']; NO.append(o['nome27'])
    def anim(f): p,v=dito_dove27(f/1.25,T,fermi,fondo); R and mano_dito27(R,p,v)
    return dict(n=d['n'],anim=anim,camp=10,lastra=64,mobili=OM27(R),mar=.03,fuori_no=tuple(p.nome for p in P)+tuple(dict.fromkeys(NO))+('mano',))
def foglio_fila27():
    w,h,q=15.,21.,40; I=np.ones((int(h*q),int(w*q),4),np.float32); I[...,:3]=(.93,.925,.90); r=np.arange(0,int(h*q),q//2); c=np.arange(0,int(w*q),q//2); I[r,:,:3]=(.62,.72,.82); I[:,c,:3]=(.62,.72,.82); im=bpy.data.images.new('quadretti27',I.shape[1],I.shape[0]); im.pixels.foreach_set(I.ravel()); im.update(); im.pack(); m,n=mat('foglio27',r=.85,sss=.05); t=n('ShaderNodeTexImage'); t.image=im; n.su('Base Color',t.outputs[0]); nx,nz=24,32; u,v=np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,nz)); y=.05+.10*np.sin(3.1*u+.4)*np.sin(2.2*v+.9)**2+1.5*np.clip((u+(1-v))-1.45,0,1)**2*2.2; me=bpy.data.meshes.new('foglio27'); X=((u-.5)*w).ravel(); Z=((v-.5)*h).ravel(); I_=np.arange(nx*nz).reshape(nz,nx); F=np.stack([I_[:-1,:-1],I_[1:,:-1],I_[1:,1:],I_[:-1,1:]],-1).reshape(-1,4); me.from_pydata((np.c_[X,-Z,y.ravel()]*K).tolist(),[],F.tolist()); L=me.uv_layers.new(name='UVMap'); li=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',li); L.data.foreach_set('uv',np.c_[u.ravel(),1-v.ravel()][li].astype(np.float32).ravel()); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(F)); o=bpy.data.objects.new('foglio27',me); bpy.context.scene.collection.objects.link(o); s_=o.modifiers.new('s','SOLIDIFY'); s_.thickness=.0025; s_.offset=1; return None
def tacche27(): le=legno('legno9','#b98a55'); [cavalletto9(x,le) for x in (-2.2,2.2)]
def aceto27():
    if 'aceto5_cm' in globals(): _in_piedi_fila(aceto5_cm)()
    else: _lez27('F01')['aceto18']()
fila_dito27('e08_attrezzi',['guanti','occhiali',('bacinella',bacinella18,dict(dritto=True)),'straccio','cacciavite_taglio','metro',_GR27('foglio_matita',('foglio9',foglio_fila27,dict(dritto=True)),'matita'),'tagliatubi',_GR27('legni_carta',('tacca',tacche27,dict(dritto=True)),'tela_abrasiva'),'spruzzino',_GR27('aceto_panno',('aceto',aceto27,dict(dritto=True)),'panno'),_GR27('carta_torcia','carta','torcia')],fermi=(0,2,4,7,9,11))
# ---------- 13. SI INFILANO I PEZZI SUL TUBO NUOVO, con le mani che vengono da chi guarda, da sinistra e da destra in basso (prende il posto di e08_taglia 66-88)
# ---- si infilano i pezzi sul tubo nuovo: la sinistra la ghiera e la gomma a cono (dalla parte corta), la destra il rosone (dalla parte del muro). I pezzi: x lungo il tubo. Le mani vengono da chi guarda, in basso
YI27,XI27=14.,-19.
RY27=lambda g: np.array(rot((0,1,0),g))
def infila_dove27(i):
    def porta(p0,g0,x1,g1,fuori,t0,t1,t2,alto): k=va27(i,t0,t1); u=va27(i,t1-.6,t2); a=a27(*p0); b=a27(x1+fuori,YI27,0); p=a*(1-k)+b*k+a27(0,alto*math.sin(math.pi*k),0); p[0]-=fuori*u; return np.array(tra(*p))@RY27(g0+(g1-g0)*k)
    return porta((-25.6,2.63,-.5),26.,XI27+3.75,0.,-7.4,9.,16.,21.,1.5),porta((-20.6,2.12,6.5),30.,XI27+2.3,0.,-6.4,30.,36.,40.,1.5),porta((24.7,3.96,2.2),180.,XI27+23.4,180.,9.6,55.,62.,67.,1.5)
def mani_infila27(L,R,i):
    q=lambda x,g,r: (a27(x,r*math.sin(math.radians(g)),r*math.cos(math.radians(g))),-a27(0,math.sin(math.radians(g)),math.cos(math.radians(g)))); st=lambda *f: (lambda P: np.min([h(P) for h in f],0)); M1,M2,M3=infila_dove27(i); ta=lambda P: P[:,1]+2.7
    Q1=presa27(L,'infila_gh',dict(t=q(.0,338,2.63),i=q(.40,122,2.63),m=q(-.95,130,2.63)),a27(.40,-.16,-.90),a27(.05,-.97,.20),a27(-1.8,4.6,4.6),st(cil27(-1.0,.8,2.63),ta),(-20,9,31),storta=.35)
    Q2=presa27(L,'infila_gc',dict(t=q(.0,338,2.12),i=q(.10,112,2.12),m=q(-.2,150,2.12)),a27(.40,-.16,-.90),a27(.05,-.97,.20),a27(-1.4,4.2,4.4),st(cil27(-.4,.4,2.12),lambda P: P[:,1]+2.2),(-20,9,31),storta=.35)
    Q3=presa27(R,'infila_ro',dict(t=q(.0,338,3.95),i=q(-.30,118,3.90),m=q(.25,138,3.95)),a27(-.40,-.16,-.90),a27(-.05,-.97,.20),a27(1.8,6.0,5.2),st(cil27(-.35,.05,3.95),cil27(-1.,-.3,2.6),lambda P: P[:,1]+4.0),(22,10,32),storta=.35)
    def mano(m,Q,M,go,i0,i1,i2,i3,v,L_):
        T=M@Q[1]; h=M[:3,3]; q_=(Q[0],T,h+go,Q[3],M@Q[4])
        if i<i1: q_=entra27(m,q_,i,i0,i1,v,L=L_,R=4.5)
        elif i>i2: q_=esce27(m,q_,i,i2,i3,v,L=L_,R=4.5)
        return q_
    if i<46.:
        if i<25.5: Q_=mano(L,Q1,M1,a27(-20,9,31),.8,8.2,21.4,30.5,(-20,3,22),(-.45,.45,.77)); mano27(L,Q_,.9<i)
        else: Q_=mano(L,Q2,M2,a27(-20,9,31),20.5,29.4,40.4,46.,(-20,3,22),(-.45,.45,.77)); mano27(L,Q_,i<45.8)
    else: mano27(L,None,False)
    if 46.6<i<73.8: mano27(R,mano(R,Q3,M3@RY27(180),a27(22,10,32),46.6,54.6,67.4,74.,(20,3,22),(.45,.45,.77)))
    else: mano27(R,None,False)
    return M1,M2,M3
# <<< INFILA
@ripresa
def e08_infila():
    d=tubo_intero27(_taglia27()); d['anim'](66*1.25); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.get('nome')=='mano']; P=lambda n: [o for o in bpy.data.objects if o.get('nome')==n and o.type=='MESH' and not o.hide_render][0]; gh,gc,ro=P('sifone.ghiera_tubo'),P('gomma_cono8'),P('rosone'); L,R=Mano27('left'),Mano27('right')
    def anim(f):
        i=f/1.25; M=mani_infila27(L,R,i) if L else infila_dove27(i); [posa9(o,Matrix(m.tolist())@X9()) for o,m in zip((gh,gc,ro),M)]
    return dict(n=94,anim=anim,camp=8,lastra=56,mobili=[gh,gc,ro]+OM27(L,R),mar=.03,ricalco=False,fuori_no=NO9)
