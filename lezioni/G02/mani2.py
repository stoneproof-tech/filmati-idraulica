

if 'Man10' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/dita.py').read(),'dita.py','exec'),globals())
if 'presa10' not in globals() or 'adagia10' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/posa_mano.py').read(),'posa_mano.py','exec'),globals())
if 'silicone_b' not in globals(): silicone_b=lambda: mat('silicone_b',c=(.86,.86,.84),r=.28,sss=.3,coat=.3)[0]
CG2L=((-17,25,53),(0,1.5,2),44,10,(0,.8,1))
def ass2(X,Y,Z,p=(0,0,0)): M=np.eye(4); M[:3,0],M[:3,1],M[:3,2],M[:3,3]=X,Y,Z,p; return M
def orto(v,a): v=np.array(v,float); a=uni10(a); return uni10(v-a*(v@a))
def dritto2(i,K): return np.array([np.interp(i,[k[0] for k in K],[k[j] for k in K]) for j in range(1,len(K[0]))])
GDX,GSX=lambda x: np.array([x+25.,10.6,25.]),lambda x: np.array([x-8.,9.6,37.])
piatto2_=lambda Q: np.minimum(Q[:,1],Q[:,2])
_G2={}
def appoggiata2(L,nome='dietro la lama'):
    if nome not in _G2:
        g=np.array([-3,34,30,14, 0,38,30,14, 3,42,32,16, 6,46,36,18, 24,20,0,14,10],float); ct={'i':((-8.2,.02,4.6),(0,-1,0)),'m':((-9.3,.02,3.0),(0,-1,0)),'a':((-11.0,.02,2.6),(0,-1,0)),'t':((-8.6,.02,8.4),(.2,-1,0))}
        _G2[nome]=presa10(L,nome,ct,g,piatto2_,GSX(-12.),C=(-13.6,4.6,8.6),P=(.1,-1,-.1),D=(.70,-.34,-.62),w=(2,1,2),storta=.4,fermo=.02,prove=4)
    return _G2[nome]
# ---------------------------------------------------------------- il cutter, quasi sdraiato
YC2,ZC2=-.17,-.89
def cutter2(t,filo): Y=uni10(t); Z=-orto(filo,Y); M=ass2(np.cross(Y,Z),Y,Z); return M@tra(0,-YC2,-ZC2)
TA2=uni10((.80,.37,.47))
def presa_cutter2(R_):
    if 'cutter' not in _G2:
        Z=orto((.35,.85,.30),TA2); A=ass2(np.cross(TA2,Z),TA2,Z,-orto((.30,-1,.05),TA2)*.45); Ai=np.linalg.inv(A); RM=.95; ce=lambda y,f_: (lambda n: (np.array([0,y,0])+n*RM,-n))(np.array([math.cos(math.radians(f_)),0,math.sin(math.radians(f_))])); D=uni10((-.12,-.74,-.66)); P=orto((-.55,0,-.60),D); cr=np.array([0,8.6,0])-D*7.6-P*3.5; g=np.array([0,44,32,12, 3,52,42,16, 4,60,58,30, 5,62,62,34, 34,14,10,18,12],float)
        ct={k:(dopo10(A,p),A[:3,:3]@d) for k,(p,d) in {'i':ce(8.2,30),'t':ce(8.8,262),'m':ce(7.8,142)}.items()}; tu=tronco_(A[:3,3],TA2,RM-.04,3.8,15.); _G2['cutter']=presa10(R_,'cutter',ct,g,lambda Q: np.minimum(tu(Q),np.minimum(Q[:,1]+.1,Q[:,2]+.05)),(28.,18.,22.),C=dopo10(A,cr),P=A[:3,:3]@P,D=A[:3,:3]@D,w=(2,1,2),storta=.4,fermo=.02,prove=5)
    return _G2['cutter']
@ripresa
def g02_taglia():
    spigolo(CG2L); S=Sil2(vecchio=True); A_,c=attrezzo('cutter'); L,R_=Man10('left'),Man10('right'); XL=appoggiata2(L); XR=presa_cutter2(R_); M1,M2=cutter2(TA2,(.30,-1,.05)),cutter2(TA2,(.30,.05,-1))
    bu=mat('taglio2',c=(.02,.02,.016),r=.9)[0]; X=np.linspace(-26,26,240); gx=[S.sez(x)[-1][1] for x in X]; F=[(j,j+1,j+241,j+240) for j in range(239)]; T1=oggetto('taglio2',[tuple(v3(x,q+.02,.03)) for x,q in zip(X,gx)]+[tuple(v3(x,q-.035,.085)) for x,q in zip(X,gx)],F,bu); T2=oggetto('taglio2b',[tuple(v3(x,.03,q+.02)) for x,q in zip(X,gx)]+[tuple(v3(x,.085,q-.035)) for x,q in zip(X,gx)],F,bu); W=[]
    for o in (T1,T2): o['nome']='silicone'; n=len(o.data.vertices); V=np.empty(n*3,np.float32); o.data.vertices.foreach_get('co',V); W.append(V.reshape(-1,3))
    def segno(o,V,x): V=V.copy(); V[:,0]=np.minimum(V[:,0],x*K); o.data.vertices.foreach_set('co',V.ravel()); o.data.update(); o.hide_render=bool(x<=-25.9)
    def anim(f):
        i=f/1.25; a=dritto2(i,[(4.8,-17),(33.6,17)])[0]; b=dritto2(i,[(41.6,-17),(70.4,17)])[0]; r=cresce(i,34.,41.); al=math.sin(math.pi*fra1(i,34.,41.3))**.8; via=1-cresce(i,0.,2.6)+cresce(i,72.4,76.4); x=a if i<34 else (17-34*r if i<41.6 else b); p=np.array([x,.11,.06])*(1-r)+np.array([x,.06,.11])*r+np.array([.5,4.2,5.0])*al+np.array([7.,5.,12.])*via
        q=slerpT(M1,M2,r); q[:3,3]=0; Mq=q if 0<r<1 else (M1 if r<=0 else M2); Mq=Mq.copy(); Mq[:3,3]=(M1 if r<.5 else M2)[:3,3] if r in (0.,1.) else M1[:3,3]*(1-r)+M2[:3,3]*r; c.matrix_basis=W0@Matrix((tra(*p)@Mq).tolist()); R_.posa(XR[0],tra(*p)@XR[1],XR[2]+p*np.array([1.,.7,.6]))
        xl=min(x,17.); L.posa(XL[0]+APRE10*.25*al,tra(xl,1.6*al,1.5*al+8*via)@XL[1],XL[2]+np.array([xl*.9,0,8*via])); segno(T1,W[0],a if i>4.8 else -26.); segno(T2,W[1],b if i>41.6 else -26.)
    return dict(n=96,anim=anim,camp=8,lastra=60,mobili=A_.oggetti('a.cutter')+[T1,T2]+L.O+R_.O,fuori_no=('silicone','cutter','mano'),mar=.03,ricalco=False)
# ---------------------------------------------------------------- strisce che si staccano: la parte libera va dalla linea dove si stacca fino alle dita
def curva2(P0,t0,E,te,a=.33,b=.30,n=60): P0,E=np.array(P0,float),np.array(E,float); d=np.linalg.norm(E-P0); A,B=P0+uni10(t0)*d*a,E-uni10(te)*d*b; s=np.linspace(0,1,n)[:,None]; return P0*(1-s)**3+3*A*s*(1-s)**2+3*B*s*s*(1-s)+E*s**3
def lungo2(C,s,t0=(1,0,0)):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; P=np.c_[[np.interp(s,d,C[:,j]) for j in range(3)]].T; T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; T=np.c_[[np.interp(s,d,T[:,j]) for j in range(3)]].T; T/=np.linalg.norm(T,axis=1)[:,None]; R=[np.array(Vector(t0).rotation_difference(Vector(t)).to_matrix()) for t in T]; return P,np.array(R),d[-1]
def presa_tira2(R_):
    if 'tira' not in _G2:
        g0=G_MOLLE.copy(); g0[0:4]=(0,36,26,12); g0[4:16]=[2,44,34,16,4,58,60,34,5,64,68,38]; g0[16:21]=(20,16,0,14,10); n=uni10((0,.72,.69)); ct={'t':(n*.62,-n),'i':(np.array([.3,0,0])-n*.02,n),'m':(np.array([-1.4,0,0])-n*.02,n)}; _G2['tira']=presa10(R_,'capo del cordone',ct,g0,None,(17.,16.,28.),C=(6.6,3.6,6.8),P=(-.35,-.25,-.55),D=(-.86,-.12,-.42),w=(3,1,2),storta=.4,fermo=.02,prove=4)
    return _G2['tira']
@ripresa
def g02_tira():
    spigolo(CG2L); S=Sil2(vecchio=True); XE=22.; R_=Man10('right'); se=[np.array(S.sez(x)) for x in S.X]
    XR=presa_tira2(R_)
    def anim(f):
        i=f/1.25; t=fra1(i,3.2,49.6); xp=11.6-28.6*t; L=XE-xp; u=min(1.,(L-10.4)/14.); d=uni10(np.array([.78,.50,.42])*(1-u)+np.array([.83,.35,.43])*u); P0=np.array([xp,0,0]); E=P0+d*L*.985; C=curva2(P0,(1,.03,.03),E,uni10(d+np.array([0,.06,.02])),.20,.34); m=(S.X>xp)&(S.X<=XE); s=np.where(m,S.X-xp,0.); P,R,tot=lungo2(C,s*1.0); Ee,Re,_=lungo2(C,np.array([L-1.7])); V=[]
        for k,x in enumerate(S.X):
            q=se[k]
            if x<=xp: V+=[v3(x,p,z) for p,z in q]
            elif x<=XE: Q=P[k]+np.outer(q[:,0],R[k][:,1])+np.outer(q[:,1],R[k][:,2]); V+=[v3(*a) for a in Q]
            else: V+=[v3(*(C[-1]))]*len(q)
        S.o.data.vertices.foreach_set('co',np.array([tuple(v) for v in V],np.float32).ravel()); S.o.data.update(); M=np.eye(4); M[:3,:3]=Re[0]; M[:3,3]=Ee[0]; R_.posa(XR[0],M@XR[1],Ee[0]+XR[2])
    return dict(n=68,anim=anim,camp=8,lastra=60,mobili=[S.o]+R_.O,fuori_no=('silicone','mano'),mar=.04,ricalco=False)
# ---------------------------------------------------------------- il nastro di carta: la destra porta il rotolo, la sinistra lo schiaccia subito dietro
def rotolo2(m):
    o=torn_s('nastro_carta',[(3.75,-1.3),(4.55,-1.3),(4.62,-1.24),(4.62,1.24),(4.55,1.3),(3.75,1.3)],m,(0,0,0),n=96); a=torn_s('nastro_carta',[(3.55,-1.28),(3.75,-1.28),(3.75,1.28),(3.55,1.28)],mat('anima2',c=(.50,.36,.21),r=.9)[0],(0,0,0),n=96); a.parent=o; return o
MURO2=np.eye(4); PIAT2=ass2((1,0,0),(0,0,-1),(0,1,0))
def prese_nastro2(L,R_):
    if 'rotolo m' not in _G2:

        c=np.array([0,0,4.62]); ro=lambda Q: np.where(np.abs(Q[:,1])>1.3,np.hypot(np.maximum(np.hypot(Q[:,0],Q[:,2]-4.62)-4.62,3.55-np.hypot(Q[:,0],Q[:,2]-4.62)).clip(0),np.abs(Q[:,1])-1.3),np.maximum(np.hypot(Q[:,0],Q[:,2]-4.62)-4.62,3.55-np.hypot(Q[:,0],Q[:,2]-4.62)))
        for k,s_ in (('m',1.),('p',-1.)):
            sd=lambda Q,s_=s_: np.minimum(ro(Q),np.minimum(Q[:,2],s_*Q[:,1]+2.15)); q=lambda f_,r,y: c+np.array([math.cos(math.radians(f_))*r,s_*y,math.sin(math.radians(f_))*r]); v=lambda f_: np.array([math.cos(math.radians(f_)),0,math.sin(math.radians(f_))])

            ct={'t':(q(28,3.55,.35),v(28)),'i':(q(12,4.62,.25),-v(12)),'m':(q(36,4.62,.0),-v(36))} if s_>0 else {'t':(q(30,3.55,.35),v(30)),'i':(q(50,4.62,.25),-v(50)),'m':(q(26,4.62,.0),-v(26))}
            D=uni10((-.42,-.78*s_,-.44)); P=orto((-.80,.10*s_,-.52),D); g=np.array([0,40,34,14, 0,42,36,16, 2,46,42,20, 4,50,48,26, 30,22,6,20,14],float)
            _G2['rotolo '+k]=presa10(R_,'rotolo '+k,ct,g,sd,(27.,20.,21.) if s_>0 else (22.,-31.7,12.6),C=q(26,4.62,0)-D*8.2-P*3.0,P=P,D=D,w=(3,2,2),storta=.4,fermo=.02,prove=4)

            g=np.array([-2,34,22,8, 0,34,22,8, 3,34,24,9, 8,48,50,28, 16,22,0,22,14],float); xs=(-10.8,-8.7,-6.8) if s_>0 else (-8.4,-10.5,-12.4); D=uni10((.35,-.80*s_,-.48)); P=orto((.25,-.2*s_,-.90),D); ct={k_:((x_,.25*s_*(k_=='i')-.2*s_*(k_=='m'),.02),(.05,0,-1)) for k_,x_ in zip('ima',xs)}
            _G2['schiaccia '+k]=presa10(L,'schiaccia '+k,ct,g,sd,(-15.,22.8,32.) if s_>0 else (-12.,-37.7,13.),C=np.array([xs[1],0,0])-D*8.6-P*2.2,P=P,D=D,w=(2,2,2),storta=.4,fermo=.02,prove=4)
    return _G2
@ripresa
def g02_nastro():
    spigolo(CG2L); L,R_=Man10('left',60.),Man10('right',60.); PN=prese_nastro2(L,R_); a,ma=nastro2('muro'); b,mb=nastro2('piatto'); ro=rotolo2(a.material_slots[0].material); YA=2.25; Mr=ro.matrix_world.copy()
    def anim(f):
        i=f/1.25; k1,k2=cresce(i,3.2,20.8),cresce(i,25.6,43.2); k1,k2=.15*fra1(i,3.2,20.8)+.85*k1,.15*fra1(i,25.6,43.2)+.85*k2; ma(k1); mb(k2); primo=i<23.2; k=k1 if primo else k2; B=tra(0,YA,.10) if primo else tra(0,.10,YA)@PIAT2; x=-40.+80.*k; M=tra(x,0,0)@B; rl=math.degrees(80.*k/4.62)
        ro.matrix_world=nel(M@tra(0,0,4.62)@rot((0,1,0),rl))@Mr; e=(cresce(i,20.8,23.) if primo else 1-cresce(i,23.4,25.4)); off=np.array([10.*e,3.*e,14.*e]); fu=(i<3.0) or abs(i-23.2)<.35 or i>43.4
        q_='m' if primo else 'p'; XX=con10(M,PN['rotolo '+q_]); R_.posa(XX[0],tra(*off)@XX[1],XX[2]+off); XX=con10(M,PN['schiaccia '+q_]); L.posa(XX[0],tra(*off)@XX[1],XX[2]+off); ro.matrix_world=nel(tra(*off))@ro.matrix_world
        [setattr(o,'hide_render',fu) for o in [ro,*ro.children]]; fu and (R_.via(),L.via())
    return dict(n=62,anim=anim,camp=8,lastra=60,mobili=[a,b,ro,*ro.children]+L.O+R_.O,fuori_no=('nastro_carta','mano'),mar=.03,ricalco=False)
# ---------------------------------------------------------------- via il nastro, subito: si prende il capo a destra, e si tira in fuori a metà
def presa_capo2(R_):
    if 'capo nastro' not in _G2:
        g0=G_MOLLE.copy(); g0[0:4]=(0,38,28,12); g0[4:16]=[2,44,34,16,4,60,64,36,5,66,70,40]; g0[16:21]=(20,16,0,14,10); z=np.array([0,0,1.]); ct={'t':(z*.06+np.array([.2,.3,0]),-z),'i':(-z*.06+np.array([.3,.5,0]),z),'m':(-z*.06+np.array([.1,-1.1,0]),z)}; _G2['capo nastro']=presa10(R_,'capo del nastro',ct,g0,None,(17.,2.,29.),C=(7.0,1.0,5.6),P=(-.40,.05,-.42),D=(-.90,.12,-.34),w=(3,1,2),storta=.4,fermo=.02,prove=4)
    return _G2['capo nastro']
@ripresa
def g02_via():
    spigolo(CG2L); a,ma=nastro2('muro'); m=a.material_slots[0].material; b,_=nastro2('piatto'); [bpy.data.objects.remove(o) for o in (a,b)]; S=Sil2(-40,40); R_=Man10('right'); XE,YA,N,W_=21.,2.25,170,1.3; X=np.linspace(-40,XE,N); F=[(j,j+1,j+1+N,j+N) for j in range(N-1)]; NA=[]
    for nome in ('nastro_carta','nastro_carta_b'): o=oggetto(nome,[(0,0,0)]*(2*N),F,m); o['nome']='nastro_carta'; s_=o.modifiers.new('s','SOLIDIFY'); s_.thickness=.0025; NA.append(o)
    XR=presa_capo2(R_)
    def stacca(o,B,k,da,db,alza=1.):
        xp=XE-.3-(XE-12.3)*alza-53.5*k; xq=max(xp,-40.); L=XE-xq; u=min(1.,max(0.,L-9.)/14.); d=uni10(np.array(da)*(1-u)+np.array(db)*u); P0=np.array([xq,0,.0]); E=P0+d*L*.985; C=curva2(P0,(1,0,.02),E,uni10(d+np.array([0,-.05,.05])),.16,.30); via=max(0.,-40.-xp)*np.array([.55,.5,1.1]); m_=X>xq; P,R,_=lungo2(C,np.where(m_,X-xq,0.)); V=[]
        for s in (-W_,W_):
            for j in range(N): p=P[j]+R[j][:,1]*s if m_[j] else np.array([X[j],s,0.]); V.append(v3(*dopo10(B,p+via)))
        o.data.vertices.foreach_set('co',np.array([tuple(v) for v in V],np.float32).ravel()); o.data.update(); Pe,Re,_=lungo2(C,np.array([L-1.1])); M=np.eye(4); M[:3,:3]=Re[0]; M[:3,3]=Pe[0]+via; return B@M
    def anim(f):
        i=f/1.25; k1=.10*fra1(i,2.6,20.8)+.90*cresce(i,2.,20.8); k2=.10*fra1(i,23.,40.4)+.90*cresce(i,22.8,40.4); B1,B2=tra(0,YA,.09),tra(0,.09,YA)@PIAT2; M1=stacca(NA[0],B1,k1,(.66,.44,.60),(.84,.34,.42)); M2=stacca(NA[1],B2,k2,(.66,-.40,.62),(.80,-.40,.42),cresce(i,21.4,23.2)); NA[0].hide_render=i>20.6; NA[1].hide_render=i>40.2; M=M1 if i<21. else M2; e=0. if i<21 else 1-cresce(i,21.,22.6); o_=np.array([12.,3.,16.])*e; T=tra(*o_)@M@XR[1]; p=dopo10(M,(0,0,0))+o_; R_.posa(XR[0]+APRE10*.6*min(1.,e*4),T,p+np.array([15.,-1.+max(0.,5-p[1]),27.])); (i>40.3 or 20.7<i<21.2) and R_.via()
    return dict(n=58,anim=anim,camp=8,lastra=64,mobili=NA+R_.O,fuori_no=('nastro_carta','mano'),mar=.04,ricalco=False)
# ---------------------------------------------------------------- la spatolina bagnata: pollice da una parte, due dita dall'altra
DU2=uni10((.60,.05,.80)); DN2=orto((.80,0,-.60),DU2)
def presa_spatolina2(R_):
    du,dn=DU2,DN2
    if 'spatolina' not in _G2:
        g0=np.array([0,40,30,14, 2,44,34,16, 4,50,42,22, 6,56,50,28, 24,18,0,16,12],float); q=lambda v,y: np.array([0,y,0])+du*v; ct={'i':(q(6.3,.55)+dn*.23,-dn),'m':(q(7.6,-.65)+dn*.23,-dn),'t':(q(7.2,.1)-dn*.23,dn)}; lam=lambda Q: np.maximum(np.abs(Q@dn)-.22,np.maximum(np.abs(Q[:,1])-1.3,np.abs(Q@du-6.)-5.6)); _G2['spatolina']=presa10(R_,'spatolina',ct,g0,lambda Q: np.minimum(lam(Q),np.minimum(Q[:,1]+2.0,Q[:,2]-.0)),(27.,8.,22.),C=q(13.6,1.8)+dn*1.6,P=-dn*.86+np.array([0,-.38,0])+du*.1,D=-du*.93-np.array([0,.22,0]),w=(3,2,2),storta=.4,fermo=.02,prove=4)
    return _G2['spatolina']
@ripresa
def g02_liscia():
    spigolo(CG2L); nastro2('muro'); nastro2('piatto'); S=Sil2(-34,34); o=spatolina2(); R_=Man10('right'); _b=lambda v: (v[0],-v[2],v[1]); _u=np.cross(DN2,DU2); Mo=Matrix(np.block([[np.c_[_b(_u if _u[1]>0 else -_u),[-q_ for q_ in _b(DU2)],[-q_ for q_ in _b(DN2)]],np.zeros((3,1))],[np.zeros((1,3)),np.ones((1,1))]]).tolist())
    XR=presa_spatolina2(R_)
    def anim(f):
        i=f/1.25; t=fra1(i,6.4,52.8); e=1-cresce(i,1.6,5.4)+cresce(i,53.2,60.); x=-22.+56.*t; S.posa(liscio=(lambda u: 1. if u<x-.2 and (i>6.4 or u<-22.) else 0.)); p=np.array([x+.2+3.*e,2.05+4*e,.16+10*e]); o.matrix_world=Matrix.Translation(v3(*p))@Mo; R_.posa(XR[0],tra(*p)@XR[1],np.array([x+27.,9.,19.])+np.array([3.,4.,10.])*e)
    return dict(n=78,anim=anim,camp=8,lastra=64,mobili=[S.o,o]+R_.O,fuori_no=('silicone','spatolina','mano'),mar=.03,ricalco=False)
# ---------------------------------------------------------------- la pistola: è quella di g02_cartuccia, con la cartuccia blu. La destra tira il grilletto e la trascina verso destra, la sinistra la sostiene a metà
@ripresa
def g02_stendi():
    spigolo(CG2S); nastro2('muro'); nastro2('piatto'); S=Sil2(-34,34); C=Cart10(); pi=Pist10(); L,R_=Man10('left'),Man10('right'); P=prese_cart10(L,R_,pi); bf=1.40-.75; lu=YSH-(bf+C.XT); Yg=uni10((.72,.50,.48)); Zg=orto((.30,-1.,.10),Yg); G0=ass2(np.cross(Yg,Zg),Yg,Zg); L.manica=60.; R_.manica=60.
    w=orto((-.36,-.05,.93),Yg); ce=G0[:3,:3]@np.array([0,19.5,0]); gl,TL=L.pugno(ce,-Yg,np.cross(w,-Yg),2.75); [setattr(o,'hide_render',True) for o in (C.punta,C.pb,C.bolla,C.velo,C.rotto,C.dentro)]; C.bec.hide_render=False; MUT=C.corpo+[C.filetto,C.bec]+pi.O
    def anim(f):
        i=f/1.25; t=fra1(i,6.4,67.2); e=1-cresce(i,.4,5.4)+cresce(i,68.6,75.); x=-23.+57.*t; S.posa(0,(x+34.)/68.,liscio=0.); G=tra(*(np.array([x+.15,.94,.91])+np.array([5.,5.,9.])*e))@G0@tra(0,-lu,0); k=((i-5.6)%8.6)/8.6; gr=(cresce(k,0.,.22)*(1-cresce(k,.84,1.)))*(5.6<i<67.6); asta=YSH+20.6-1.6*t
        pi.metti(G,asta,0.,gr); C.metti(G@GC_,bx=bf,bg=BG2); [setattr(o,'hide_render',True) for o in (C.punta,C.pb,C.bolla,C.velo,C.rotto,C.dentro)]; g=P['gr0'][0]*(1-gr)+P['gr1']*gr; R_.posa(g,G@P['gr0'][1],dopo10(G,(4.,62.,13.))); D_=G@np.linalg.inv(G0); L.posa(gl,D_@TL,dopo10(D_,ce)+w*26.+np.array([-1.,-1.,0.]))
    return dict(n=96,anim=anim,camp=8,lastra=64,mobili=[S.o]+MUT+L.O+R_.O,fuori_no=('silicone','pistola_silicone','mano','cartuccia10','grilletto10'),mar=.03,ricalco=False)
BG2=-360.
CG2S=((-18,30,62),(4.5,6.2,3),38,11,(0,.8,1))
# ---------------------------------------------------------------- la carta nella fessura: se esce asciutta, si può fare il silicone nuovo
YPF=7.6
def presa_foglietto2(R_):
    if 'foglietto' not in _G2:
        g0=G_MOLLE.copy(); g0[0:4]=(0,42,24,12); g0[4:16]=[2,50,32,16,4,66,80,42,5,70,86,46]; g0[16:21]=(14,16,0,14,10); z=np.array([0,0,1.]); y=YPF; ct={'t':(z*.05+np.array([.3,y,0]),-z),'i':(-z*.05+np.array([-.1,y,0]),z),'m':(-z*.05+np.array([1.5,y+.5,0]),z)}
        mu=lambda Q: (Q[:,2]+math.tan(math.radians(33))*(Q[:,1]-y)+2.35)*math.cos(math.radians(33))
        _G2['foglietto']=presa10(R_,'foglietto',ct,g0,lambda Q: np.where(Q[:,1]<.2,9.,mu(Q)),(24.,37.,-4.),C=(5.0,y+8.0,2.6),P=(-.34,-.18,.55),D=(-.46,-.84,-.28),w=(2,1,3),storta=.5,fermo=.02,prove=4)
    return _G2['foglietto']
def foglio2(p,giu,inc,AL,n):
    v=np.linspace(0,AL,n); u=np.clip((v-max(.0,-p[1])-.2)/3.0,0,1); th=np.radians(inc*(u*u*(3-2*u))); d=np.r_[0,np.diff(v)]; return v,np.cumsum(d*np.cos(th)),np.cumsum(d*np.sin(th)),th
@ripresa
def e10_foglietto():
    spigolo(((-12,17,33),(0,2.6,.6),46,10,(0,.8,.6))); R_=Man10('right'); FE=.34
    for o in bpy.context.scene.objects:
        if o.get('nome')=='piatto': o.location.y-=FE*K
    bu=mat('fessura2',c=(.006,.006,.005),r=1.)[0]; bl('fessura2',-60,60,-3.2,-2.6,-.4,FE+.4,bu,0); m=mat('foglietto10',c=(.93,.93,.91),r=.85)[0]; nx,ny=9,46; LA,AL=3.4,8.7; F=[(j*nx+k,j*nx+k+1,(j+1)*nx+k+1,(j+1)*nx+k) for j in range(ny-1) for k in range(nx-1)]; o=oggetto('foglietto10',[(0,0,0)]*(nx*ny),F,m); o['nome']='foglietto10'; s_=o.modifiers.new('s','SOLIDIFY'); s_.thickness=.0018
    XR=presa_foglietto2(R_); u=np.linspace(-.5,.5,nx)*LA; v=np.linspace(0,AL,ny)
    def anim(f):
        i=f/1.25; giu=cresce(i,1.,9.)-cresce(i,26.,33.6); sx=-7.+11.*cresce(i,9.6,25.4); e=cresce(i,29.,35.6); p=np.array([sx+3.*e,3.4*(1-giu)-2.4*giu+1.4*e,FE*.5+.02+2.8*(1-giu)+4.6*e]); M=tra(*p)@rot((0,0,1),-5*math.sin(math.pi*fra1(i,9.6,25.4))); v,cy,cz,th=foglio2(p,giu,33.,AL,ny); k_=int(np.argmin(np.abs(v-YPF)))
        V=[v3(*dopo10(M,(a,cy[j],cz[j]+.04*math.sin(a*1.2)))) for j in range(ny) for a in u]; o.data.vertices.foreach_set('co',np.array([tuple(q) for q in V],np.float32).ravel()); o.data.update(); H_=M@tra(0,cy[k_],cz[k_])@rot((1,0,0),math.degrees(th[k_]))@tra(0,-YPF,0); R_.posa(XR[0],H_@XR[1],np.array([p[0]+25.,37.+.5*p[1],14.+.4*p[2]]))
    return dict(n=46,anim=anim,camp=10,lastra=64,mobili=[o]+R_.O,fuori_no=('foglietto10','mano','piastrelle','piatto'),mar=.03,ricalco=False)
# ---------------------------------------------------------------- si raschia, e poi l'alcol
def spatola2(ta,filo): Y=uni10(ta); X=orto(filo,Y); return ass2(X,Y,np.cross(X,Y))
def panno_corner2(R_):
    if 'panno' not in _G2:
        go=np.array([25.,20.,17.]); g0=np.array([-5,30,16,8, 0,32,16,8, 4,32,18,9, 8,30,20,10, 14,16,0,14,10],float); ct={k:(np.array(p),(0,-1,0)) for k,p in dict(i=(-2.3,.80,-1.7),m=(-2.9,.80,.1),a=(-2.6,.80,1.9),p=(-1.5,.75,3.4),t=(1.0,.75,-2.9)).items()}
        _G2['panno']=R_.prendi(ct,palmo_a(R_,(-.90,-.38,-.20),(-.38,-.92,.05),np.array([5.6,4.3,1.6])),lambda Q: Q[:,1]-.02,go=go,g0=g0,dice='panno',prove=4,tt=1.2)+(go,)
    return _G2['panno']
@ripresa
def g02_pulisci():
    spigolo(CG2L); ve,_=mat('resto2',c=(.45,.40,.28),r=.7); rg=np.random.default_rng(5); RS=[]
    for j in range(46): x=rg.uniform(-17,17); m=j%2; o=palline([tuple(v3(x+rg.normal(0,.3),(.02 if m else rg.uniform(.2,.9)),(rg.uniform(.2,.9) if m else .02))) for _ in range(5)],[rg.uniform(.05,.14)*K for _ in range(5)],ve,'resti2',8,6); RS.append((x,m,o))
    A_,c=attrezzo('spatola'); B_,p=attrezzo('panno'); R_=Man10('right'); s=.8; T1,T2=spatola2((.80,.55,.22),(0,.02,1.)),spatola2((.80,.20,.56),(0,1.,.02)); P1,P2=np.array([0,.33,.16+3.5*s]),np.array([0,.16+3.5*s,.31]); w=np.array([.62,.05,.78]); H=[]; OA,OB=A_.oggetti('a.spatola'),B_.oggetti('a.panno'); XP_=panno_corner2(R_)
    for M in (T1,T2): Y=M[:3,1]; g,T=R_.pugno(Y*14.6*s,-Y,np.cross(-Y,orto(w,Y)),1.06,u0=.7); H.append(T)
    def anim(f):
        i=f/1.25; a=dritto2(i,[(4.8,17.),(19.5,-17.)])[0]; b=dritto2(i,[(23.2,17.),(37.4,-17.)])[0]; r=cresce(i,19.6,23.); al=math.sin(math.pi*fra1(i,19.6,23.2))**.8; e=1-cresce(i,.4,4.)+cresce(i,37.6,42.); x=a if i<19.55 else (-17.+34.*r if i<23.2 else b); q=P1*(1-r)+P2*r+np.array([x,0,0])+np.array([.8,4.5,5.5])*al+np.array([9.,7.,14.])*e; M=slerpT(T1,T2,r); M[:3,3]=0; T=slerpT(H[0],H[1],r); fa=i<42.4
        [setattr(o,'hide_render',bool(i>4.8 and (x0>a if m else x0>b)) if (m or i>23.) else False) for x0,m,o in RS]; [setattr(o,'hide_render',not fa) for o in OA]; [setattr(o,'hide_render',fa) for o in OB]
        if fa: c.matrix_basis=W0@Matrix((tra(*q)@M).tolist())@Matrix.Scale(s,4); R_.posa(g,tra(*q)@T,GDX(q[0]+T[0,3]+1.)); return
        t=.15*fra1(i,45.,69.4)+.85*cresce(i,45.,69.4); e=1-cresce(i,42.4,43.9)+cresce(i,70.,73.8); U=tra(14.5-29.*t+.5*math.sin(i*1.5)*(45<i<69)+12.*e,1.05+7.*e,1.05+14.*e)@rot((1,0,0),42); p.matrix_basis=W0@Matrix((U@tra(-.4,.03,.4)).tolist())@Matrix.Rotation(math.radians(28),4,'Y')@Matrix.Diagonal((.64,.22,.64,1.)); R_.posa(XP_[0],U@XP_[1],np.array([U[0,3]+17.,9.+U[1,3]*.6,33.+U[2,3]*.5])); fu=i>73.6; fu and (R_.via(),[setattr(o,'hide_render',True) for o in OB])
    return dict(n=98,anim=anim,camp=8,lastra=60,mobili=OA+OB+[o for *_,o in RS]+R_.O,fuori_no=('spatola','panno','resti2','mano'),mar=.03,ricalco=False)
# ---------------------------------------------------------------- l'antimuffa: si spruzza, si aspetta, si toglie con la spugna bagnata
def presa_spruzzo2(R_):
    if 'spruzzino' not in _G2:
        bo=lambda Q: np.where(Q[:,1]>-3.4,np.hypot(np.maximum(np.abs(Q[:,0])-.35,0),np.maximum(np.abs(Q[:,2]-7.2)-1.0,0))-1.15,np.hypot(np.maximum(np.abs(Q[:,0])-(1.2+.55*np.minimum(-3.4-Q[:,1],3.)),0),np.maximum(np.abs(Q[:,2]-7.2)-1.3,0))-1.4); gr=lambda Q: np.where((Q[:,1]>-3.3)&(Q[:,1]<1.2),np.max(np.abs(Q-np.array([0,-1.,3.5]))-np.array([.5,2.3,.95]),1),9.)
        g=np.array([0,34,58,30, 0,42,62,32, 2,60,60,34, 4,64,62,36, 30,20,4,16,12],float); ct={'i':((-.1,-.6,2.5),(0,0,1)),'m':((-.1,-2.4,2.6),(0,0,1)),'t':((-1.5,1.0,6.0),(1,0,0))}; _G2['spruzzino']=presa10(R_,'spruzzino',ct,g,lambda Q: np.minimum(bo(Q),gr(Q)),(9.,-9.,34.),C=(3.5,-2.0,9.4),P=(-.94,0,-.34),D=(-.20,.06,-.98),w=(3,2,2),storta=.4,fermo=.02,prove=5)
        ct={'i':((-2.0,2.67,2.7),(0,-1,0)),'m':((-2.7,2.67,.8),(0,-1,0)),'a':((-2.4,2.67,-1.1),(0,-1,0)),'p':((-1.5,2.67,-2.9),(0,-1,0)),'t':((1.2,2.67,3.2),(0,-1,0))}; g=np.array([-3,30,18,9, 0,32,18,9, 3,32,20,10, 6,32,22,12, 20,18,0,16,12],float); _G2['spugna']=presa10(R_,'spugna',ct,g,lambda Q: np.minimum(np.max(np.abs(Q-np.array([0,1.2,0]))-np.array([3.5,1.45,5.46]),1),(Q[:,1]+1.81-np.abs(Q[:,2]))*.7071),(20.,26.,6.),C=(5.2,6.6,.6),P=(-.36,-.93,.06),D=(-.90,-.38,-.10),w=(2,2,2),storta=.4,fermo=.02,prove=4)
    return _G2['spruzzino'],_G2['spugna']
def schiaccia2(o,m,k):
    n=len(o.data.vertices); V=np.empty(n*3,np.float32); o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); a=2 if m else 1; s=1. if m else -1.; V[:,a]=V[:,a]*k+s*.0010; o.data.vertices.foreach_set('co',V.ravel()); o.data.update()
@ripresa
def e10_antimuffa():
    CA=((-20,30,64),(1.0,4.2,3.0),44,11,(0,.8,1)); spigolo(CA); R_=Man10('right',60.); rg=np.random.default_rng(11); mu=[mat('muffa1%d'%k,c=c,r=.95)[0] for k,c in enumerate(((.012,.013,.010),(.030,.032,.022),(.050,.048,.030)))]; MU=[]
    ce=[-13.6,-11,-7.6,-4.,-.5,3.5,7.,9.8,11.5]
    for j in range(190):
        x=float(np.clip(rg.choice(ce)+rg.normal(0,1.2),-15,13.5)); m=j%2; d=abs(rg.normal(0,.62))+.05; n=int(rg.integers(3,8)); r=[rg.uniform(.03,.12)*(1 if d<1. else .6) for _ in range(n)]; L=[(x+rg.normal(0,.16),d+rg.normal(0,.10)) for _ in range(n)]; o=palline([tuple(v3(a,.012,max(.03,b)) if m else v3(a,max(.03,b),.012)) for a,b in L],[q*K for q in r],mu[j%3],'muffa10',10,6); schiaccia2(o,m,.06); o['nome']='muffa10'; o.visible_shadow=False; MU.append((x,o))
    ba,n=mat('bagnato10',c=(.90,.94,.95),r=.03,spec=.7); n.su('Transmission Weight',.9); sc=mat('schiuma10',c=(.93,.94,.93),r=.5,sss=.1)[0]; GO=[]
    for j in range(260):
        x=rg.uniform(-16,15); m=j%2; d=abs(rg.normal(0,1.7)); r=rg.uniform(.05,.17); o=palline([tuple(v3(x,.0,d+.05) if m else v3(x,d+.05,.0))],[r*K],ba if j%4 else sc,'gocce10',10,6); schiaccia2(o,m,.42 if j%4 else .22); GO.append((x,o))
    A_,sp=attrezzo('spruzzino'); OS=A_.oggetti('a.spruzzino'); [o.__setitem__('nome','antimuffa10') for o in OS]; B_,sg=attrezzo('spugna'); OB=B_.oggetti('a.spugna'); nb=[goccia_mesh() for _ in range(420)]; [o.__setitem__('nome','spruzzo10') for o in nb]; bx=rg.normal(0,1,(420,2)); bt=rg.uniform(0,1,420); bs=rg.uniform(.45,1.25,420)
    XS,XG=presa_spruzzo2(R_); COL=[(6.4,-11.5),(14.2,-4.),(22.0,3.5),(29.8,10.5)]
    def anim(f):
        i=f/1.25; uno=i<41.5; [setattr(o,'hide_render',False) for o in OS]; [setattr(o,'hide_render',uno) for o in OB]
        if uno:
            xk=dritto2(i,[(4.,-11.5),(9.4,-11.5),(13.2,-4.),(17.2,-4.),(21.,3.5),(25.,3.5),(28.8,10.5),(33.,10.5)])[0]; e=cresce(i,33.8,39.6)+0.; k=max([cresce(i,t,t+1.3)*(1-cresce(i,t+2.6,t+4.2)) for t,_ in COL]); M=tra(xk+7.+14.*e,14.4+9.*e+.25*k,17.+16.*e)@rot((0,1,0),21)@rot((1,0,0),-36); sp.matrix_basis=W0@Matrix(M.tolist()); gg=XS[0].copy(); gg[1:3]+=np.array([7.,9.])*k; gg[5:7]+=np.array([7.,9.])*k; R_.posa(gg,M@XS[1],dopo10(M,XS[2])+np.array([3.,-4.,3.])); bo=dopo10(M,(0,1.9,.9)); fu=e>.985; fu and (R_.via(),[setattr(o,'hide_render',True) for o in OS])
            for j,o in enumerate(nb):
                vis=False
                for t,x in COL:
                    a=(i-t-.5)/2.4; q=(a*1.6-bt[j]*.6)
                    if 0<q<1 and a>0: vis=True; ar=np.array([x+bx[j,0]*2.4,max(.1,1.0+bx[j,1]*1.5),.35]); P_=bo*(1-q)+ar*q; o.location=v3(*P_); o.scale=((.0046+.0030*q)*bs[j],)*3; o.rotation_euler=(0,0,0)
                o.hide_render=not vis
            for x,o in GO: o.hide_render=not any(i>t+1.6 and abs(x-c)<5.6 for t,c in COL)
            for x,o in MU: o.hide_render=False
        else:
            [setattr(o,'hide_render',True) for o in nb]; sp.matrix_basis=W0@Matrix((tra(-20.6,16.0,8.4)@rot((0,1,0),-24)@tra(0,0,-7.2)).tolist()); t=.15*fra1(i,46.,72.)+.85*cresce(i,46.,72.); e=1-cresce(i,41.5,43.8)+cresce(i,72.6,78.6); x=16.5-29.2*t; U=tra(x+.35*math.sin(i*1.6)*(46<i<72)+14.*e,1.95+8.*e,1.95+15.*e)@rot((1,0,0),45)@rot((0,1,0),90)@tra(0,-.05,0); Uh=tra(U[0,3],U[1,3],U[2,3])@rot((1,0,0),45); sg.matrix_basis=W0@Matrix(U.tolist())@Matrix.Diagonal((.66,.62,.86,1.)); R_.posa(XG[0],Uh@tra(0,-.95,0)@XG[1],np.array([U[0,3]+18.,9.+U[1,3]*.6,34.+U[2,3]*.5])); fu=e>.985; fu and (R_.via(),[setattr(o,'hide_render',True) for o in OB])
            for x0,o in GO: o.hide_render=x0>x-3.5*(x<17)
            for x0,o in MU: o.hide_render=x0>x-2.5*(x<17)
    return dict(n=101,anim=anim,camp=10,lastra=64,mobili=OS+OB+nb+[o for _,o in GO]+[o for _,o in MU]+R_.O,fuori_no=('muffa10','antimuffa10','spugna','mano','gocce10','spruzzo10'),mar=.03,ricalco=False)
