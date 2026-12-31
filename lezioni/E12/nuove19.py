

# ---------- gli attrezzi e la spesa per richiudere ----------
def spatola_g19():
    D=mats_fila(); e=vuoto_cm('spatola_gomma'); e.matrix_basis=W0.copy(); go=mat('gomma_sg19',c=(.52,.10,.03),r=.62)[0]; k='spatola_gomma'; scatola_cm('sg_l',(0,2.3,0),(12.0,4.6,.55),go,k,.12,e); scatola_cm('sg_a',(0,5.2,0),(12.4,1.9,1.5),D['nero'],k,.3,e); corpo_cm('sg_m',[(5.6,1.5,.75,3),(7.4,1.25,1.05,2.4),(9.5,1.35,1.25,2.2),(13.5,1.55,1.35,2.2),(16.6,1.5,1.3,2.2),(18.2,1.2,1.05,2.1),(18.8,.6,.5,2)],D['nero'],k,40,40,e); return e
def due_legnetti19():
    for x in (-3.4,3.4): o,o0=legnetto19(); o.matrix_world=nel(tra(x,0,0))@o0
fila_attrezzi('e12_fila',['cazzuola','spatola_dentata',('spatola_gomma',spatola_g19),('spugna',None,{}),('livella',None,dict(lato='z')),('ventosa19',lambda: ventosa19(),dict(dritto=True,gira=78)),('legnetto19',due_legnetti19,dict(dritto=True)),('chiave10',lambda: chiave10(mats10()['ac'])),('tappo10',lambda: tappo19((0,.36,0)),dict(dritto=True))])
@ripresa
def e12_spesa():
    d=spesa19(); d['terra9'](((4,92,160),(0,23.5,2),42,14,(0,14,6))); d['sacco9']('sacco_malta',38,56,15,E_MAS19(d),-27,.6,-15,8,12,3); d['sacco9']('sacco_colla',23,34,9,d['E_COLLA'](),9,.6,-14,-3,12,8); d['scatola_st9']('stucco9',12.5,18.5,7,d['E_STUCCO'](),32,.6,-13,-12)
    B_,q=attrezzo('pistola_silicone'); q.matrix_basis=W0@Matrix.Translation((22,3.2,22))@Matrix.Rotation(math.radians(-10),4,'Y')@Matrix.Rotation(math.radians(-90),4,'Z'); na=mat('nastro_b19',c=(.05,.24,.52),r=.6)[0]; ca=mat('nastro_c19',c=(.46,.36,.24),r=.9)[0]; a=torn_s('nastro_carta',[(4.0,0),(5.6,0),(5.6,2.4),(4.0,2.4)],na,(-6,.6,24)); b=torn_s('nastro_carta',[(3.7,0),(4.0,0),(4.0,2.4),(3.7,2.4)],ca,(-6,.6,24)); return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
# ---------- si impasta: prima l'acqua, poi la polvere, e si gira con la cazzuola ----------
C12I=eval(_ev('CAM12I','((16,74,50),(.5,20,-1),42,12,(0,17,1))'))
@ripresa
def e12_impasta():
    d=spesa19(); d['terra9'](C12I); se=d['secchio9'](); M=d['Malta9'](); MA=mat('malta_i19',c=(.265,.25,.225),r=.42,coat=.16)[0]; M.o.data.materials.clear(); M.o.data.materials.append(MA); bpy.context.view_layer.update(); V=np.concatenate([np.array([tuple(o.matrix_world@v.co) for v in o.data.vertices]) for o in bpy.context.scene.objects if o.type=='MESH' and (o.get('nome') or '').startswith('secchio')])/K; V=np.c_[V[:,0],V[:,2],-V[:,1]]; yb=np.percentile(V[:,1],99.5); q=V[V[:,1]>yb-2.2]; rb=float(np.percentile(np.hypot(q[:,0],q[:,2]),90)); print('secchio: bordo',yb.round(2),'raggio',round(rb,2),flush=True)
    rg=np.random.default_rng(8); po=mat('polvere19',c=(.50,.485,.45),r=.98)[0]; P=[]
    for k in range(46): a,r=rg.uniform(0,6.283),10.4*math.sqrt(rg.uniform(0,1))*.98; P.append((a,r,rg.uniform(.35,.95),rg.uniform(.15,.95)))
    pa,pr=np.meshgrid(np.linspace(0,2*np.pi,150,endpoint=False),np.linspace(0,1,60)); px,pz=pr*11.9*np.cos(pa),pr*11.9*np.sin(pa); n1,n2,n3=rumf(px,pz,3.6,481),rumf(px,pz,1.2,482),rumf(px,pz,4.6,483); PH=3.9*np.clip(1-pr**2.0,0,1)**.75*(1+.16*n1)+.22*n2+.55*(1-pr)-.25; PO_=oggetto('polvere19',np.zeros((150*60,3)).tolist(),[(j*150+q,j*150+(q+1)%150,(j+1)*150+(q+1)%150,(j+1)*150+q) for j in range(59) for q in range(150)],po); PO_['nome']='polvere19'
    def polvere(k,giro):
        e=np.clip((1.25*k-.62-.30*n3-.22*np.cos(pa-giro))/.38,0,1); h=PH*(1-e)-1.1*e-1.2*max(0.,k-.8); ca,sa=math.cos(-.5*giro*k),math.sin(-.5*giro*k); PO_.data.vertices.foreach_set('co',(np.stack([px*ca-pz*sa,-(px*sa+pz*ca),16.15+h],-1)*K).reshape(-1,3).astype(np.float32).ravel()); PO_.data.update(); PO_.hide_render=k>=.99
    LU=crosta19([(0,0,0)]*len(P),.95,1.05,po,31,'polvere19'); A_,c=attrezzo('cazzuola'); OC=A_.oggetti('a.cazzuola'); R_,L=Man10('right',60.),Man10('left',60.); GO=np.array([56.,46.,10.]);
    gl=np.array([16.0,8.4,63.6,16.6, 7.0,27.0,52.2,7.6, .8,45.2,19.7,5.0, 4.7,38.0,41.8,24.4, 3.5,31.0,-25.8,15.5,5.1]); Tl=np.array([[.7363,.4497,-.5056,-12.6689],[-.5014,.8643,.0386,32.158],[.4543,.2251,.8619,4.0875],[0,0,0,1.]]); GL=np.array([-29.7,77.6,22.5])
    def moto(i):
        e=1-cresce(i,1.,8.); w=cresce(i,44.4,51.); a=2*math.pi*3.4*fra1(i,8.,44.)**1.05; k=fra1(i,8.,40.); s=.45+.55*math.sin(math.pi*min(1.,k*.5+.18)); p=np.array([-1.8+5.*s*math.cos(a),8.8,3.2+3.8*s*math.sin(a)])+np.array([8*e+7*w,30*e+27*w,-5*e-5*w]); de=np.array([.20+.05*math.cos(a+1.2),.90,-.31+.05*math.sin(a+1.2)]); q=math.radians(8.+24.*math.sin(a+.6)); return cazz19(p,de,(-math.sin(q),.10,math.cos(q))),p,a,k,e>.985 or w>.985,w,p+de/de[1]*(16.1-p[1])
    gomito=lambda p: GO+(p-np.array([-1.8,8.8,3.2]))*np.array([.5,.85,.5])
    g,T=presa_dritta19(R_,(0,25.4,3.6),1.55,[(moto(i)[0],gomito(moto(i)[1])) for i in np.arange(9.,45.,2.5)],assi=(-1,),dice='cazzuola che impasta')
    def anim(f):
        i=DI(f); M_,p,a,k,fu,w,su=moto(i); c.matrix_basis=W0@Matrix(M_); [setattr(o,'hide_render',fu) for o in OC]; R_.posa(g,M_@T,gomito(p)); R_.mo.hide_render=fu
        M.posa(a*.5,.55*min(1.,k*6)*(1-w),su[0]*K if k>0 and not fu else 0.,-su[2]*K if k>0 and not fu else 0.)
        polvere(k,a)
        for (o,_),(b_,rr,sz,t0) in zip(LU,P): kk=1-cresce(k,t0*.75,t0*.75+.22); b2=b_-a*.42*(1-.5*rr/12); o.hide_render=bool(kk<=.02); o.location=v3(rr*math.cos(b2),16.2+.1*sz+(3.4*max(0.,1-(rr/11.)**2)*(1-min(1.,k*1.6)) if k<.62 else 0.),rr*math.sin(b2)); o.scale=(sz*kk,)*2+(sz*kk*.62,)
        z=1-cresce(i,.6,7.)+cresce(i,46.,52.); q_=max(0.,(z-.25)/.75); vz=np.array([-24.*q_,5.*min(1.,z/.25)+9.*z,14.*q_]); L.posa(gl+APRE10*.6*min(1.,z*4),tra(*vz)@Tl,GL+vz); L.mo.hide_render=z>.985
    return dict(n=66,anim=anim,camp=8,lastra=56,mobili=OC+R_.O+L.O+[M.o,PO_]+[o for o,_ in LU],mar=.02,ricalco=False,fuori_no=('mano','cazzuola'))
@ripresa
def e12_giusta():
    d=spesa19()['c09_prova'](); an=d['anim']; c=next(o for o in bpy.context.scene.objects if o.type=='EMPTY' and any((q.get('nome')=='cazzuola') for q in o.children_recursive)); R_=Man10('right',60.); I_=W0.inverted(); PO=[]; GO=None
    for i in (0,10,16,20,24,30,38): an(i*1.25); M=np.array(I_@c.matrix_basis); GO=(M@np.array([0,25.4,3.6,1.]))[:3]+np.array([16.,16.,44.]) if GO is None else GO; PO.append((M,GO))
    g,T=presa_sbieca19(R_,(0,25.4,3.6),1.55,PO,dice='cazzuola di taglio')
    def anim(f): an(f); M=np.array(I_@c.matrix_basis); R_.posa(g,M@T,GO)
    d.update(anim=anim,mobili=d['mobili']+R_.O,fuori_no=('cazzuola','malta_c9','mano'),ricalco=False); return d
# ---------- si riempie: una mano tiene ferma la piletta, l'altra spinge la malta sotto il tubo ----------
C12R=eval(_ev('CAM12R','((19,62,72),(4,-6,1.5),45,13,(4,-6,0))'))
def tappo19(p=(XP,-3.25,0),giu=False):
    m=mat('tappo19',c=(.03,.03,.032),r=.5)[0]; a=torn_s('tappo10',[(0,-.35),(5.0,-.35),(5.6,.15),(5.4,.55),(1.1,.75),(0,.75)],m,p); b=tubo_s([(p[0]+1.25*math.cos(t),p[1]+(.93 if giu else 1.0+1.05*math.sin(t)),p[2]+(1.05*math.sin(t) if giu else 0.)) for t in np.linspace(-.55,math.pi+.55,24)],.17,.05,mat('anello_t19',c=(.60,.61,.62),m=1.,r=.3)[0],'tappo10',.05,12,cavo=False); [q.__setitem__('nome','tappo10') for q in (a,b)]; bpy.context.view_layer.update(); return [a,b]

CHI19=[(15.,47,20,36,40,14,30,50),(22.,13,.2,2.,40,14,30,50),(25.4,17,-3.6,5.6,66,66,10,58),(27.4,19,-5.0,6.6,70,72,0,60),(29.6,19,-8.4,3.6,70,70,0,60),(31.8,26,-5.0,6.6,70,72,0,60),(34.2,26,-8.4,3.6,70,70,0,60),(36.6,12.8,-5.0,6.8,70,72,0,60),(39.2,12.8,-8.2,4.0,70,70,0,60),(43.,4,-3.,10.5,35,20,22,54),(47.5,-7,-3.,9.8,38,20,30,50),(51.5,-10,-3.1,4.2,78,19,38,50),(54.,-2,3.5,12.,55,20,38,50),(56.8,11,5,-2.,20,20,10,54),(59.4,3,-3.,-10.,-8,20,-12,50),(64.4,-10,-3.,-9.,-8,20,-12,50),(67.,2,1.5,-9.5,0,20,-8,50),(69.4,9,-3.,-5.,5,18,-4,50),(75.,21,-3.,-4.5,10,18,2,50),(77.4,22,-1.2,-.5,30,18,20,50),(79.,21,-2.9,.8,40,18,28,50),(85.,9,-2.9,1.5,40,18,28,50),(92.,39,22,36,40,18,28,50)]
def moto_riempi19(i):
    T=[k[0] for k in CHI19]; j=max(0,min(len(T)-2,int(np.searchsorted(T,i,'right'))-1)); a,b=CHI19[j],CHI19[j+1]; u=cresce(i,a[0],b[0])
    def pos(k): f,e=math.radians(k[4]),math.radians(k[5]); return cazz19((k[1]+XP,k[2],k[3]),(math.cos(e)*math.cos(f),math.sin(e),math.cos(e)*math.sin(f)),(-.05*math.cos(f),1,-.05*math.sin(f)))
    f,e=[math.radians(a[q]*(1-u)+b[q]*u) for q in (6,7)]; return slerpT(pos(a),pos(b),u),40.*np.array([math.cos(e)*math.cos(f),math.sin(e),math.cos(e)*math.sin(f)])
def sinistra_riempi19(L): return np.array([-5,3,12,8, 0,4,13,8, 5,5,13,9, 10,7,14,10, 32,6,0,6,8],float),palmo_a(L,np.array([.86,-.03,-.50]),np.array([.02,-1.,.02]),np.array([XP-3.0,-.15,1.8])),np.array([XP-29.,38.,26.])
def tempi_riempi19(x,z,n):
    ip=lambda q,P: np.interp(q,[p[0] for p in P],[p[1] for p in P]); a=(np.degrees(np.arctan2(z,x))-20)%360+20+5*n; w=np.clip((x-6.)/2.5,0,1)
    T1=ip(x+.9*n,[(5,38.8),(12.8,37.6),(16,30.4),(19,28.),(22.5,31.),(26,32.6),(34,35.)])+1.4*(z<0); G1=ip(a,[(20,42.6),(60,43.4),(100,45.4),(140,48.),(185,51.4),(206,52.6),(214,64.6),(250,62.4),(280,60.4),(310,59.2),(345,43.2),(380,42.6)])
    s=np.clip((z+1.)/2.,0,1); T2=ip(x+.8*n,[(6,68.8),(10,69.4),(16,70.8),(22,72.8),(30,75.2),(35,76.)])*(1-s)+ip(x+.8*n,[(6,85.),(14,83.),(22,80.6),(28,79.),(35,78.)])*s
    return T1*w+G1*(1-w),T2*w+(G1+2.8)*(1-w)
@ripresa
def e12_riempi():
    B=Buca19(cam=C12R,nuova=True,letto=True,righe=True); via_calcinacci(); o,X,Z,H,b=B.O['_M']; bpy.context.view_layer.update(); tappo19(giu=True); gr=(H<b-.12)&buca19(X,Z); n1,n2=rum10(X,Z,6,31),rum10(X,Z,1.6,32); x=X-XP; r=np.hypot(x,Z); H1=b+.08*n1+.05*n2+.04*np.sin(X*1.1+Z*.35)+.36*np.exp(-(np.abs(x-9.4)/2.4)**4-(np.abs(Z)/2.2)**4); H1=np.where(r<7.02,np.minimum(H1,-4.2),H1); HM=np.maximum(H,-6.75+.30*n1+.16*n2)
    T1,T2=[cv2.GaussianBlur(q.astype(np.float32),(0,0),1.6).astype(float) for q in tempi_riempi19(x,Z,n1)]; m=malta_m19(); ny,nx=X.shape; I=np.arange(ny*nx).reshape(ny,nx); k_=gr[:-1,:-1]|gr[1:,1:]|gr[1:,:-1]|gr[:-1,1:]; k_&=r[:-1,:-1]>5.4; M=oggetto('malta10',np.stack([X*K,-Z*K,(H-.6)*K],-1).reshape(-1,3).tolist(),np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1)[k_].tolist(),m); M['nome']='malta10'; MU=Mucchio19()
    A_,c=attrezzo('cazzuola'); OC=A_.oggetti('a.cazzuola'); R_,L=Man10('right',60.),Man10('left',60.); gl,Tl,GL=sinistra_riempi19(L); ma_=lambda M_: (M_@np.array([0,25.4,3.6,1.]))[:3]; g,T=presa_sbieca19(R_,(0,25.4,3.6),1.55,[(M_,ma_(M_)+q) for M_,q in (moto_riempi19(i) for i in (22.,25.4,29.6,34.2,43.,47.5,51.5,59.4,64.4,69.4,75.,80.,85.))],dice='cazzuola che riempie',obl=(42,50)); liscia=lambda q: (lambda s: s*s*(3-2*s))(np.clip(q,0,1))
    def anim(f):
        i=DI(f); Q,go=moto_riempi19(i); k1,k2=liscia((i-T1)/4.),liscia((i-T2)/3.6); hp=(2.5+.5*n2)*np.exp(-((x-18.5)/3.4)**2-((Z-5.1)/1.7)**2)*cresce(i,24.8,26.2)*(1-cresce(i,28.,31.5)); ce=lambda j: (moto_riempi19(j)[0]@np.array([0,8.,0,1.]))[:3]; v=(ce(i+.4)-ce(i-.4))[[0,2]]; vv=float(np.hypot(*v)); on=float((41.5<i<52.) or (58.8<i<65.) or (69.<i<75.5) or (78.6<i<85.4))*min(1.,vv/.5); q=ce(i)[[0,2]]+v/(vv+1e-6)*4.6; go_=.55*np.exp(-(((X-q[0])/2.3)**2+((Z-q[1])/2.6)**2))*on
        Y=H*(1-k1)+HM*k1; Y=Y*(1-k2)+H1*k2+hp+go_*k1; M.data.vertices.foreach_set('co',(np.stack([X,-Z,np.where((k1>0)|(hp>.06),Y,H-.6)],-1)*K).reshape(-1,3).astype(np.float32).ravel()); M.data.update()
        ca=fra1(i,23.4,25.4); q_=Q.copy(); q_[:3,3]-=q_[:3,1]*4.*ca+np.array([0,3.2*ca*ca,0]); MU.posa(q_,(1-cresce(i,24.6,26.)) if i<26. else 0.)
        fu=i<15.2 or i>91.8; c.matrix_basis=W0@Matrix(Q); [setattr(o_,'hide_render',fu) for o_ in OC]; R_.posa(g,Q@T,ma_(Q)+go); R_.mo.hide_render=fu; MU.o.hide_render=fu or MU.o.hide_render
        e=1-cresce(i,.8,8.); w=np.array([-22.,14.,12.])*e; L.posa(gl+APRE10*.4*e,tra(*w)@Tl,GL+w); L.mo.hide_render=e>.985
    return dict(n=117,anim=anim,camp=8,lastra=60,mobili=OC+R_.O+L.O+[M,MU.o],mar=.02,ricalco=False,fuori_no=('mano','cazzuola','malta10'))
@ripresa
def e12_tappo():
    O=sala19(C19V,gomma=False,toppa=True,segni=False); nuova19(O); TA=tappo19(); T0=[q.matrix_world.copy() for q in TA]; R_=Man10('right',60.); GO=np.array([25.,45.,22.]); c=np.array([XP,-1.25,0.]); g0=G_MOLLE.copy(); g0[8:16]=[0,46,60,34,0,52,66,36]
    g,T=R_.prendi({'t':(c+np.array([.1,-.1,.22]),(0,0,-1)),'i':(c+np.array([0.,-.1,-.22]),(0,0,1)),'m':(c+np.array([-.9,-.25,-.24]),(.2,0,1))},palmo_a(R_,(-.42,-.88,-.12),(-.25,-.05,-1),c+np.array([4.2,7.4,1.0])),lambda Q: np.where(np.hypot(Q[:,0]-XP,Q[:,2])<5.4,Q[:,1]+2.6,Q[:,1]+3.4),go=GO,g0=g0,dice='anello del tappo',prove=4)
    def anim(f): i=DI(f); e=1-cresce(i,.8,7.); v=cresce(i,9.,20.); M=tra(16*v*v,20*v,15*v*v)@rot((0,0,1),-14*v,tuple(c)); [setattr(q,'matrix_world',nel(M)@m) for q,m in zip(TA,T0)]; [setattr(q,'hide_render',v>.985) for q in TA]; w=np.array([14*e,14*e,13*e]); R_.posa(g+APRE10*.8*(1-cresce(i,6.4,8.8)),tra(*w)@M@T,GO+M[:3,3]*np.array([1,.8,1])+w); R_.mo.hide_render=v>.985
    return dict(n=30,anim=anim,camp=8,lastra=64,mobili=TA+R_.O,mar=.03,ricalco=False,fuori_no=('mano','tappo10'))
@ripresa
def e12_gomma(): return gomma19(True)
# ---------- il letto di malta per il piatto, con due strisce libere per i legnetti ----------
class Letto12(Letto11):
    def __init__(s):
        super().__init__()
        for x,y,z in LEG19: s.H=np.where((np.abs(s.X-x)<3.0+.25*rumf(s.X,s.Z,1.6,441))&(np.abs(s.Z-z)<16.2),-3.85,s.H)
        s.g=None; s.schiaccia(0.,9.); P=np.array([(-40,-31),(29,-31),(29,-15.5),(-40,-15.5),(-40,0),(29,0),(29,15.5),(-40,15.5),(-40,31),(29,31)],float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; s.P,s.d=P,d; q=np.linspace(0,d[-1],260); C=np.c_[np.interp(q,d,P[:,0]),np.interp(q,d,P[:,1])]; T_=np.full_like(s.X,9.); n1=rumf(s.X,s.Z,5.,442)
        for j,(x,z) in enumerate(C): m_=(np.abs(s.X-x)<5.5+.6*n1)&(np.abs(s.Z-z)<8.6+.5*n1); T_=np.where(m_,np.minimum(T_,j/259),T_)
        s.T=np.where(T_>1.5,1.,T_)
    def dove(s,t): return float(np.interp(t*s.d[-1],s.d,s.P[:,0])),float(np.interp(t*s.d[-1],s.d,s.P[:,1]))
    def stende(s,t): k=np.clip((t-s.T)/.035,0,1); H=s.H*k+(-3.9)*(1-k)+.55*np.exp(-((t-s.T-.012)/.012)**2)*(k>0)*(s.H>-3.7); s.o.data.vertices.foreach_set('co',(np.stack([s.X,-s.Z,H],-1)*K).reshape(-1,3).astype(np.float32).ravel()); s.o.data.update(); s.g=None
C12S=eval(_ev('CAM12S','((10,96,84),(-4,-8,2),36,12,(-4,-4,0))'))
@ripresa
def e12_stendi():
    O=posto19(True); cam_cm(*C12S); LT=Letto12(); LT.stende(0.); [setattr(o,'matrix_world',nel(tra(*q))@o0) for q in LEG19 for o,o0 in [legnetto19()]]; A_,c=attrezzo('cazzuola'); OC=A_.oggetti('a.cazzuola'); R_=Man10('right',110.); dd=np.array([.72,.17,.66]); dd/=np.linalg.norm(dd); GO=np.array([7.,23.,49.]); ma_=lambda M: (M@np.array([0,25.4,3.6,1.]))[:3]
    def moto(i):
        t=fra1(i,7.,79.); x,z=LT.dove(t); L=[LT.dove(min(1.,max(0.,t+q)))[0]-LT.dove(min(1.,max(0.,t+q-.004)))[0] for q in np.linspace(-.03,.03,9)]; s=float(np.mean(np.sign(L))); x=float(np.clip(x,-37.,28.2))
        su=lambda q: 1-sm((abs(q)-9.5)/4.); salta=4.4*max(su(x+35.),su(x-25.))*(1-sm((abs(z)-17.)/6.)); p=np.array([x,0.,z])-8.*dd; p[1]=-2.35+.15*math.sin(i*1.1)+salta+1.2*math.exp(-((x-XP)**2+z*z)/70.); v=1-cresce(i,.8,7.)+cresce(i,79.4,86.); return cazz19(p+np.array([12.,24.,44.])*v,dd,np.array([-.17*s,1.,-.10])),t,v
    g,T=presa_sbieca19(R_,(0,25.4,3.6),1.55,[(moto(i)[0],ma_(moto(i)[0])+GO) for i in (10.,20.,22.5,30.)],dice='cazzuola che stende')
    def anim(f): i=DI(f); Q,t,v=moto(i); LT.stende(t if i>7 else -.1); c.matrix_basis=W0@Matrix(Q); fu=v>.985; [setattr(o,'hide_render',fu) for o in OC]; R_.posa(g,Q@T,ma_(Q)+GO); R_.mo.hide_render=fu
    return dict(n=109,anim=anim,camp=8,lastra=64,mobili=OC+R_.O+[LT.o],mar=.02,ricalco=False,fuori_no=('mano','cazzuola'))
@ripresa
def e12_posa(): return piatto19(True)
@ripresa
def e12_sfila(): return ventose19(True)
# ---------- in piano: uno tiene la livella, l'altra mano preme il lato alto ----------
C12L=eval(_ev('CAM12L','((22,70,138),(-5,0,14),44,13,(-2,2,34))'))
def presa_livx19(m,x0,go,dice):
    bx=lambda Q: np.max(np.abs(Q-np.array([0,2.5,0]))-np.array([20.3,2.6,1.25]),1); s=-1 if m.dx else 1; g0=G_MOLLE.copy(); g0[[1,5,9,13]]=[48,52,54,56]; return m.prendi({'i':((x0+1.9*s,3.4,-1.27),(0,0,1)),'m':((x0,3.0,-1.27),(0,0,1)),'a':((x0-1.9*s,3.3,-1.27),(0,0,1)),'t':((x0+.9*s,3.2,1.27),(0,0,-1))},palmo_a(m,np.array([.10*s,-.42,-.89]),np.array([0,-.90,.43]),np.array([x0,7.7,1.0])),bx,go=np.array(go,float),g0=g0,dice=dice,tt=1.2)
PIANA19=np.array([-3,4,8,5, 0,4,8,5, 3,5,9,6, 6,7,10,7, 18,6,0,8,8],float)
PR19=((18.,25.),(4.,31.))
class Bolla19:
    def __init__(s,lv,OL):
        bpy.context.view_layer.update(); I_=lv.matrix_world.inverted(); s.L=[]
        for o in OL:
            if o.type=='MESH' and any('bianco' in (w.material.name if w.material else '') for w in o.material_slots):
                Q=np.array([tuple(I_@o.matrix_world@Vector(c)) for c in o.bound_box])
                if abs(Q[:,0].mean())<2.5 and np.ptp(Q[:,0])<4 and Q[:,1].min()>2.6: R_=I_@o.matrix_world; o.parent=None; s.L.append((o,R_))
        s.lv=lv; print('bolla',[o.name for o,_ in s.L],flush=True)
    def metti(s,x): [setattr(o,'matrix_world',s.lv.matrix_basis@Matrix.Translation((x,0,0))@R) for o,R in s.L]
def piano19(vicino=False):
    O=posto19(True); D=O['_D']; P=piatto_intero10(D['pi']); bpy.context.view_layer.update(); P0=P.matrix_world.copy(); LT=Letto12(); LT.schiaccia(0.,0.); cam_cm(*(C12B if vicino else C12L)); L,R_=Man10('left',60.),Man10('right',60.); OL,lv=livella19(); BO=Bolla19(lv,OL); GL=np.array([-22.,34.,58.]); g,T=presa_livx19(L,-13.,GL,'livella davanti'); L1=tra(2.,1.52,40.2); L2=tra(-44.2,1.52,12.)@rot((0,1,0),-90)
    GR=np.array([62.,36.,78.]); al=lambda x,z: float(alto_piatto(np.array([x]),np.array([z]))[0])+.12; PR=[(PIANA19,palmo_a(R_,D_,np.array([0,-1.,0]),np.array([x,al(x,z),z])),GR+np.array([(x-18)*.6,0,0])) for (x,z),D_ in zip(PR19,(np.array([-.62,-.06,-.78]),np.array([-.40,-.06,-.92])))]
    spinta=lambda i,t0: sum(math.sin(math.pi*min(1.,max(0.,(i-t0-4*k)/3.6))) for k in range(3))
    scende=lambda i,t0: 1-.42*cresce(i,t0+.6,t0+2.4)-.33*cresce(i,t0+4.6,t0+6.4)-.25*cresce(i,t0+8.6,t0+10.4)
    def anim(f):
        i=DI(f)
        if vicino: tL,t1,t2=-9.,8.,None
        else: tL,t1,t2=.8,15.,39.
        a1=.95*scende(i,t1); a2=.95*scende(i,t2) if t2 else 0.; PM=rot((0,0,1),a1,(-45,-3.4,0))@rot((1,0,0),-a2,(0,-3.4,-41)); P.matrix_world=nel(PM)@P0; LT.schiaccia(a2,.0)
        e=1-cresce(i,tL,tL+8.); u=cresce(i,29.,38.) if t2 else 0.; arco=np.array([-6*math.sin(math.pi*u),12.*math.sin(math.pi*u),5*math.sin(math.pi*u)]); w=np.array([-16.,16.,30.])*e+arco; ML=tra(*w)@PM@slerpT(L1,L2,u); lv.matrix_basis=W0@Matrix(ML); go=(slerpT(L1,L2,u)@np.r_[GL,1])[:3]+w; L.posa(g,ML@T,go); fu=e>.985; [setattr(o,'hide_render',fu) for o in OL]; L.mo.hide_render=fu
        BO.metti(1.85*min(1.,a1*1.6)*(1-u)+1.85*min(1.,a2*1.6)*u*(1 if u>.5 else 0))
        v=1-cresce(i,t1-7.,t1-.4)+cresce(i,(t2 or t1)+13.,(t2 or t1)+20.); q=cresce(i,29.,37.5) if t2 else 0.; ba=max(0.,1-spinta(i,t1)) if t1<i<t1+12 else 0.; ba+=max(0.,1-spinta(i,t2)) if t2 and t2<i<t2+12 else 0.; A,B=PR; Tm=slerpT(A[1],B[1],q); al_=1.1*ba+5.5*math.sin(math.pi*q); wr=np.array([26*v,14*v+al_,30*v]); R_.posa(A[0]+APRE10*.35*min(1.,v*3+math.sin(math.pi*q)),tra(*wr)@PM@Tm,A[2]*(1-q)+B[2]*q+wr); R_.mo.hide_render=v>.985
    return dict(n=79 if t2_(vicino) else 42,anim=anim,camp=8,lastra=72,mobili=OL+L.O+R_.O+[P,LT.o],mar=.02,ricalco=False,fuori_no=('mano','livella','piatto'))
def t2_(vicino): return not vicino
C12B=eval(_ev('CAM12B','((7.5,24,79),(5.2,2.6,37.5),58,14,(2,5,40))'))
@ripresa
def e12_livella(): return piano19()
@ripresa
def e12_bolla(): return piano19(True)
# ---------- le tre prove, con il pavimento richiuso: il cemento intorno resta asciutto ----------
def prova19():
    S=casa10(C10C,doccia=False,sotto=False,vuoto=False); murata18(); m=pp19(); [setattr(w,'material',m) for k in ('corpo','dado') for o in (S.P[k],*S.P[k].children) for w in o.material_slots]; S.P['griglia'].hide_render=True; return S
@ripresa
def e12_prova1():
    S=prova19(); TD=Tubo19(6.4,go=(-46.,34.,20.),via=(-24.,26.,-6.)); o,posa=getto10(S.D,XP-.05,-.4,TD.y,-7.,.58); acqua_tubo(S.D,.85); torn_s('acqua_sif',[(3.72,HL-.2),(5.27,HL-.2),(5.27,HL+.75),(3.72,HL+.75)],S.D['aq'],(XP,0,0),da=0.,a=math.pi)
    def anim(f): i=DI(f); o.hide_render=not 5.5<i<52.5; posa(f); TD.posa(1-cresce(i,-.5,5.2)+cresce(i,52.6,58.6))
    return dict(n=75,anim=anim,camp=10,lastra=96,mobili=[o]+TD.O,mar=.02,ricalco=False,fuori_no=('mano','tubo_doccia'))
@ripresa
def e12_prova2():
    S=prova19(); torn_s('tappo10',[(0,-.35),(5.0,-.35),(5.6,.15),(5.4,.55),(1.1,.75),(0,.75)],mat('tappo10',c=(.03,.03,.032),r=.5)[0],(XP,0,0),da=0.,a=math.pi)['nome']='tappo10'; liv=.62; x0,x1=-43.3,33.3; V=[tuple(v3(x,liv,z)) for z in (-39.4,-.04) for x in (x0,x1)]; F=[(0,1,3,2)]; XX=np.linspace(x0,x1,90); k=len(V); yy=[min(liv,float(alto_piatto(np.array([x]),np.array([-.03]))[0])+.02) for x in XX]; V+=[tuple(v3(x,liv,-.03)) for x in XX]+[tuple(v3(x,y,-.03)) for x,y in zip(XX,yy)]; F+=[(k+i,k+i+1,k+90+i+1,k+90+i) for i in range(89)]; w=oggetto('acqua',V,F,S.D['aq'],False); w['nome']='acqua'; return dict(n=1,anim=lambda f:None,camp=22,lastra=96)
@ripresa
def e12_prova3():
    S=prova19(); d=a_parte18('doccia19b','comuni/parete.py','comuni/borsa.py','comuni/doccia.py'); Z=importa('G01',solo=('doccetta',)); bpy.context.view_layer.update(); c,n,a,b,R=d['faccia_ugelli'](Z); OD=Z.oggetti('doccetta'); V=np.concatenate([np.array([tuple(o.matrix_world@v.co) for v in o.data.vertices]) for o in OD])/K; V=np.c_[V[:,0],V[:,2],-V[:,1]]; far=V[np.argmax(np.linalg.norm(V-c,axis=1))]; Pd=np.array([26.5,12.5,-12.]); di=np.array([35.2,.6,-12.])-Pd; di/=np.linalg.norm(di)
    unit=lambda v: np.array(v,float)/np.linalg.norm(v); h=unit((far-c)-n*((far-c)@n)); H_=unit(np.array([-.72,.40,.10])-di*(np.array([-.72,.40,.10])@di)); A=np.c_[n,h,np.cross(n,h)]; B=np.c_[di,H_,np.cross(di,H_)]; Q=np.eye(4); Q[:3,:3]=B@A.T; Q[:3,3]=Pd-Q[:3,:3]@c; [setattr(o,'matrix_world',nel(Q)@o.matrix_world) for o in OD if o.parent is None or o.parent not in OD]; bpy.context.view_layer.update()
    lu=float(np.linalg.norm(far-c)); MT=mat19(np.cross(-H_,di),-H_,di,Pd+H_*lu); GO=Pd+H_*lu*.7+np.array([-34.,26.,26.]); L=Man10('left',60.); g,T=presa_dritta19(L,(0,lu*.36,0),1.30,[(MT,GO)],dice='doccetta'); L.posa(g,MT@T,GO)
    BU=d['rosa'](np.zeros(3),np.array([0,0,1.]),np.array([1.,0,0]),np.array([0,1.,0]),R*.86,((0,1),(.33,6),(.63,12),(.90,16))); ax=unit(np.cross(di,(0,0,1))); ay=np.cross(di,ax); P_=[Pd+ax*p[0]+ay*p[1]+di*.2 for p in BU]; J=d['GettiD'](P_,[(di+.02*(p-Pd))*210. for p in P_],[.055]*len(P_),fondo=1.2,seme=3); return dict(n=64,anim=lambda f: J.posa(f,1.),camp=8,lastra=96,mobili=[J.o],mar=.02)
# ---------- lo stucco nelle fughe: la spatola di gomma lo spinge dentro, la spugna pulisce ----------
C12T=eval(_ev('CAM12T','((60,64,70),(48.5,-2,9.5),46,13,(47,0,12))'))
PA19=[((38.6,19.6),(58.4,19.9)),((38.5,10.6),(58.6,10.3)),((38.4,1.3),(58.2,.9))]
PB19=[PA19[0],PA19[1][::-1],PA19[2]]
class Stucco19:
    def __init__(s,sm_):
        s.X,s.Z=np.meshgrid(np.arange(35.45,62.6,.12),np.arange(-6.6,27.6,.12)); X,Z=s.X,s.Z; fu=((np.abs(Z-20.80)<.27)&(X<61.8))|((np.abs(X-56.22)<.27)&(Z>-.1)&(Z<21.1))|((np.abs(Z-.19)<.27)&(X<61.8)); s.fu=fu; n1,n2=rumf(X,Z,2.2,451),rumf(X*.35,Z,.9,452)
        s.A=np.where(fu,-.035+.012*n2,np.where(.55*n1+.6*n2>-.22,.016+.030*np.clip(.5+n1*.6+n2*.5,0,1.4),-.3)); s.B=np.where(fu,-.075+.006*n2,-.3); s.Ta,s.Tb=np.full_like(X,9.),np.full_like(X,9.); s.n=n1
        for j,((x0,z0),(x1,z1)) in enumerate(PA19):
            for h in np.linspace(0,1,90):
                x,z=x0+(x1-x0)*h,z0+(z1-z0)*h; m=(np.abs(X-x)<.5)&(np.abs(Z-z)<6.0+.3*n1); s.Ta=np.where(m,np.minimum(s.Ta,(j+h)/3.),s.Ta)
        for h in np.linspace(0,1,420): x,z=sm_(h); m=np.hypot(X-x,(Z-z)*.72)<4.0; s.Tb=np.where(m,np.minimum(s.Tb,h),s.Tb)
        s.Tb=np.where(s.Tb>2,np.where(s.Ta<2,1.,9.),s.Tb); ny,nx=X.shape; I=np.arange(ny*nx).reshape(ny,nx); m,n=mat('stucco19',c=(.71,.70,.665),r=.60,coat=.06); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeNewGeometry').outputs['Position'],'Scale':26.,'Detail':5.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.4,'Distance':.015}); n.su('Normal',b.outputs[0]); s.o=oggetto('stucco19',np.zeros((nx*ny,3)).tolist(),np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4).tolist(),m); s.o['nome']='stucco_m'
    def metti(s,a,b,p=None,v=(1,0),k=0.):
        H=np.where(s.Ta<=a,s.A,-1.02); H=np.where((s.Tb<=b)&(s.Ta<=a),s.B,H)
        if p is not None and k>0: u=(s.X-p[0])*v[0]+(s.Z-p[1])*v[1]; w=-(s.X-p[0])*v[1]+(s.Z-p[1])*v[0]; g=(1.25+.35*s.n)*k*np.exp(-((u-1.5)/1.05)**2)*np.clip((5.6+.6*s.n-np.abs(w))/1.6,0,1); H=np.where(g>.07,np.maximum(H,g),H)
        s.o.data.vertices.foreach_set('co',(np.stack([s.X,-s.Z,H],-1)*K).reshape(-1,3).astype(np.float32).ravel()); s.o.data.update()
@ripresa
def e12_stucco():
    O=stanza_m10(C12T,intera=True,stucco=False); cam_cm(*C12T)
    def giro(h): h=min(1.,max(0.,h)); j=min(2,int(h*3)); u=h*3-j; (x0,z0),(x1,z1)=PB19[j]; x,z=x0+(x1-x0)*u,z0+(z1-z0)*u; (a,b)=(PB19[j+1][0] if j<2 and u>.86 else (x,z)); q=max(0.,(u-.86)/.14); x,z=x*(1-q)+a*q,z*(1-q)+b*q; t=2*math.pi*h*11; return x+1.7*math.cos(t),z+1.7*math.sin(t)
    S=Stucco19(giro); e_=spatola_g19(); OS=[o for o in e_.children_recursive if o.type=='MESH'] or [o for o in bpy.context.scene.objects if o.get('nome')=='spatola_gomma']; R_,Q_=Man10('right',60.),Man10('right',60.); DG=np.array([25.3,31.5,41.]); GJ=[np.array([(p0[0]+p1[0])/2,0,(p0[1]+p1[1])/2])+DG for p0,p1 in PA19]
    A_,sp=attrezzo('spugna'); OP=A_.oggetti('a.spugna')
    def lama(j): v=np.array(PA19[j][1])-np.array(PA19[j][0]); v=v/np.linalg.norm(v); Y=np.array([v[0]*.62,.785,v[1]*.62]); X_=np.array([0,0,1.]); Z_=np.cross(X_,Y); Z_/=np.linalg.norm(Z_); X_=np.cross(Y,Z_); return mat19(X_,Y,Z_,(0,0,0)),v
    LA=[lama(j) for j in range(3)]; best=None
    for s_ in (1,-1):
        for a in range(0,360,15):
            g_,T_=R_.pugno((0,13.4,0),(0,s_,0),(math.cos(math.radians(a)),0,math.sin(math.radians(a))),1.42,u0=.7); c=[]
            for (M,v),(p0,p1),GO in zip(LA,PA19,GJ): X_=tra((p0[0]+p1[0])/2,0,(p0[1]+p1[1])/2)@M@T_; b=R_.gomito(X_,GO); c.append(math.degrees(math.acos(max(-1,min(1,float(X_[:3,1]@b))))))
            if best is None or max(c)<best[0]: best=(max(c),g_,T_,s_,a,[round(x) for x in c])
    print('spatola di gomma: polso',best[5],'verso',best[3:5],flush=True); g,T=best[1:3]; gq=np.array([-4,14,18,8, 0,14,18,8, 4,15,18,8, 8,17,18,9, 26,10,0,14,10],float); Tq=palmo_a(Q_,np.array([-.50,-.10,-.86]),np.array([0,-1.,.02]),np.array([.4,3.05,1.6])); TE=[(8.,17.),(21.,30.),(34.,43.)]
    def anim(f):
        i=DI(f); a=0.; p=None; k=0.
        for j,((p0,p1),(t0,t1)) in enumerate(zip(PA19,TE)):
            if i<t0 and p is None:
                if j==0: p,M,v=np.array([p0[0],0,p0[1]],float),LA[0][0],LA[0][1]; k=1.; break
                u=cresce(i,TE[j-1][1],t0); q0,q1=PA19[j-1][1],p0; p=np.array([q0[0]*(1-u)+q1[0]*u,(3.2 if j==1 else 5.)*math.sin(math.pi*u),q0[1]*(1-u)+q1[1]*u]); M=slerpT(LA[j-1][0],LA[j][0],u); v=LA[j][1] if u>.5 else LA[j-1][1]; k=(1-.30*j); a=j/3.; break
            if i<=t1 and p is None: u=fra1(i,t0,t1); u=u*u*(3-2*u)*.4+u*.6; p=np.array([p0[0]+(p1[0]-p0[0])*u,0,p0[1]+(p1[1]-p0[1])*u]); M,v=LA[j]; k=1-.30*(j+u); a=(j+u)/3.; break
        if p is None: p1=PA19[2][1]; p,M,v=np.array([p1[0],0,p1[1]],float),LA[2][0],LA[2][1]; a=1.; k=0.
        b=fra1(i,54.,78.); fermo=np.array([p[0],p[2]]); z=1-cresce(i,1.,7.6)+cresce(i,43.4,49.5); w=np.array([20*z,17*z,30*z]); S.metti(a if i>8 else -1.,b if i>54 else -1.,fermo if i<43.2 else None,v,k); X_=tra(*(p+np.array([0,.02,0])+w))@M; e_.matrix_basis=W0@Matrix(X_); fu=z>.985; [setattr(o,'hide_render',fu) for o in OS]; R_.posa(g,X_@T,np.array([48.5+(p[0]-48.5)*.75,p[1],10.+(p[2]-10.)*.85])+DG+w); R_.mo.hide_render=fu
        x,zz=giro(b); y=1-cresce(i,47.6,54.)+cresce(i,78.,84.); wq=np.array([24*y,14*y,30*y]); X_=tra(x+wq[0],.02+wq[1],zz+wq[2])@rot((0,1,0),-28); sp.matrix_basis=W0@Matrix(X_); fu=y>.985; [setattr(o,'hide_render',fu) for o in OP]; Q_.posa(gq,tra(x+wq[0],.02+wq[1],zz+wq[2])@Tq,np.array([72.,34.,72.])+np.array([(x-47)*.6,0,(zz-10)*.6])+wq); Q_.mo.hide_render=fu
    return dict(n=109,anim=anim,camp=8,lastra=60,mobili=OS+R_.O+OP+Q_.O+[S.o],mar=.02,ricalco=False,fuori_no=('mano','spatola_gomma','spugna'))
# ---------- le macerie: i pezzi di mattonella sono grigi anche dentro, come quelli rotti in E11 ----------
@ripresa
def e12_sacco():
    d=e11_sacco(); m=bpy.data.materials.get('biscotto11'); grigio19(m) if m else None; sm_=next((q for q in bpy.data.materials if q.name.startswith('pavim10')),m); G=[(-3.6,-2.6),(1.2,-3.9),(4.4,-1.0),(3.6,2.9),(-1.4,3.7)]; k=len(G); q=oggetto('macerie',[(x*K,-z*K,y*K) for y in (0,1.0) for x,z in G],[tuple(range(k)),tuple(range(k,2*k))[::-1]]+[(j,(j+1)%k,k+(j+1)%k,k+j) for j in range(k)],m,False); q.data.materials.append(sm_); q.data.polygons[1].material_index=1; bm=bmesh.new(); bm.from_mesh(q.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(q.data); bm.free(); q['nome']='sacco2'; bpy.context.view_layer.update(); q0=q.matrix_world.copy()
    R_=Man10('right',60.); bx=lambda Q: np.max(np.abs(Q-np.array([0,.5,0]))-np.array([4.0,.5,3.4]),1); GO=np.array([38.,15.,26.]); g0=np.array([-5,4,8,5, 0,3,8,5, 5,5,9,6, 10,8,10,7, 14,20,0,22,20],float); g,T=R_.prendi({'t':((2.2,1.02,.5),(0,-1,0)),'i':((1.6,-.02,-1.7),(0,1,0)),'m':((1.0,-.02,.2),(0,1,0)),'a':((1.6,-.02,2.0),(0,1,0))},palmo_a(R_,np.array([-1.,-.06,-.05]),np.array([-.06,1.,.04]),np.array([9.0,-1.2,.2])),bx,go=GO,g0=g0,dice='pezzo di mattonella',tt=1.4); A=np.array([83.,41.,13.]); r0=rot((0,0,1),-14)@rot((0,1,0),24)
    def anim(f): i=DI(f); e=1-cresce(i,0.,11.); w=np.array([34*e,14*e,22*e]); t=max(0.,i-13.)/10.; y=min(11.4,480*t*t*.5*1.6); fi=y>=11.4; M=tra(*(A+w))@r0; ca=tra(-1.5*min(1.,y/11.4),-y,0)@M@rot((0,0,1),-52*min(1.,y/11.4)); q.matrix_world=nel(ca)@q0; v=cresce(i,15.,24.); ap=cresce(i,11.8,13.6); R_.posa(g+APRE10*.9*ap,tra(30*v,12*v,20*v)@M@T,A+w+GO+np.array([30*v,12*v,20*v])); R_.mo.hide_render=v>.985
    d.update(n=33,anim=anim,camp=8,lastra=80,mobili=[q]+R_.O,mar=.02,ricalco=False,fuori_no=('mano','sacco2')); return d
@ripresa
def e12_cliente():
    d=a_parte18('telefono19','comuni/mano_telefono.py'); T='Finito. Le tre prove sono a posto. La doccia si usa da stasera.'; return d['chat_mano'](76,'Signor Piero',((-20,'sx','Allora, posso fare la doccia?'),(44,'dx',T),(58,'sx','Grazie! E il soffitto di sotto?')),((4,43,T,0),))
