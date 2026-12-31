
_PST={}
def presa_leva10(L):
    if 'leva' not in _PST:
        D=uni10((.80,-.20,-.57)); P=orto10((.05,-.95,.20),D); g=np.array([0,14,16,8, 4,62,78,46, 6,68,82,48, 8,70,82,48, 20,26,4,26,30],float); go=np.array([-31.,-15.,27.])
        _PST['leva']=presa10(L,'levetta del quadro',{'i':((0,.02,.05),(0,-1,-.08))},g,lambda Q: np.minimum(Q[:,2]+1.25,np.where(Q[:,0]<-1.9,Q[:,2]+.35+1.2*(np.abs(Q[:,1]+.6)>1.6),9.)),go,C=-D*9.4-P*1.2,P=P,D=D,w=(2,3,3),storta=.6,fermo=.03,prove=4)
    return _PST['leva']
@ripresa
def e10_luci():
    d=a_parte18('quadro','comuni/quadro.py',funzioni=(('D12/riprese.py','testo12'),)); d['muro_q'](((13,155,44),(.8,149.2,6),47,9,(0,150,7)),1.35); Q=d['Quadro'](); L=Man10('left',60.); g,T,go=presa_leva10(L); p0=np.array(d['in_cm'](Q.L[1][1]))
    def anim(f):
        i=f/1.25; k=1-sm(fra(f,8,20)); Q.leva(1,k); a=math.radians(38-76*k); p=p0+np.array([0,.21*math.cos(a)-1.05*math.sin(a),.21*math.sin(a)+1.05*math.cos(a)]); e=1-cresce(i,1.,5.8)+cresce(i,17.,24.4); s=min(1.,e*7); w=np.array([-17.,-10.,12.])*e+np.array([0,.55,.30])*s
        if e>.985: L.via()
        else: L.posa(g,tra(*(p+w))@T,p+w+go)
    return dict(n=34,anim=anim,camp=10,lastra=72,mobili=[o for o in Q.L[1][0].children_recursive if o.type=='MESH']+L.O,mar=.03,fuori_no=('mano','inter_luci'),ricalco=False)
def prese_telo10(L,R_):
    if 'rotolo' not in _PST:
        R=2.7; ro=lambda Q: np.minimum(np.hypot(Q[:,0],Q[:,1]+R)-R,Q[:,1]+2*R-.35); D=uni10((.42,-.16,-.89)); P=orto10((.30,-.95,.05),D); q=lambda x,z: (np.array([x,-R+math.sqrt(max(.01,R*R-x*x)),z]),-uni10((x,math.sqrt(max(.01,R*R-x*x)),0))); g=np.array([-4,16,16,8, 0,16,16,8, 4,18,18,9, 8,22,22,11, 26,14,4,14,10],float)
        _PST['rotolo']=presa10(R_,'rotolo del telo',{'i':q(1.15,-9.6),'m':q(1.45,-7.6),'a':q(1.5,-5.6)},g,ro,(-2.,10.,36.),C=(-1.6,2.7,.8),P=P,D=D,w=(3,2,2),storta=.5,fermo=.02,prove=4)
        D=uni10((.30,-.10,-.95)); P=orto10((.02,-1.,.06),D); g=np.array([-6,10,12,6, 0,10,12,6, 4,12,12,6, 10,14,14,8, 34,10,4,12,8],float); pi_=lambda Q: Q[:,1]-.02; ct={k:((x,.02,z),(0,-1,0)) for k,x,z in (('i',4.4,-8.6),('m',1.9,-9.6),('a',-.4,-9.0),('p',-2.4,-7.2))}
        _PST['capo']=presa10(L,'capo del telo',ct,g,pi_,(-6.,13.,37.),C=(.2,2.5,.4),P=P,D=D,w=(3,2,2),storta=.5,fermo=.02,prove=4)
        g,T=R_.pugno(np.array([0,39.,0]),(-1,0,0),(0,.60,-.80),.80,u0=.7); g[16:21]=[19,20,5,39,44]; _PST['secchio']=(g,T,np.array([14.,76.,26.]))
    return _PST['rotolo'],_PST['capo'],_PST['secchio']
def manico10(se,k):
    for q in se.children: q.matrix_parent_inverse=Matrix.Identity(4); q.matrix_basis=Matrix.Translation((0,0,2.48))@Matrix.Rotation(math.radians(-110*k),4,'X')@Matrix.Translation((0,0,-2.48))
@ripresa
def e10_telo():
    luce_stanza('apartment',330,.62,[('finestra',(-13,-9,15),(0,0,0),(8,8),2500,(1,.985,.95)),('riempi',(12,-16,11),(0,0,1),(8,8),820,(.95,.975,1))]); bl('pavimento',-240,240,-3,0,-120,260,rovere18(),0); bl('parete',-240,240,0,260,-126,-120,M_PARETE((.80,.74,.62)),0); bl('zoccolino',-240,240,0,8,-120,-118.4,mat('zocc18',c=(.80,.79,.75),r=.4,coat=.2)[0],.3)
    T_=Telo18(-78,-66,158,132,_tela_fila((.60,.61,.60)),'telo10'); c=secchio('#26282b'); [o.__setitem__('nome','secchio') for o in (c,*c.children_recursive)]; cam_cm((-34,150,214),(3,4,-6),42,11,(4,0,0))
    L,R_=Man10('left',80.),Man10('right',80.); XR,XL,XS=prese_telo10(L,R_); CO=(c,*c.children_recursive); B=np.array([6.,.45,2.]); RY=rot((0,1,0),28.6); ZR,ZL=30.,46.
    def anim(f):
        i=f/1.25; q=sm(fra(i,4,27)); T_.posa(q); S=T_.L*q; R=math.sqrt(1.6**2+T_.sp*(T_.L-S)/math.pi); x=T_.x0+S
        e=1-cresce(i,.6,3.8) if i<10 else cresce(i,26.6,29.6); p=np.array([x-.6,.12+2*R,ZR])+np.array([-9.*e if i<10 else 14.*e,16.*e,62.*e]); eb=1-cresce(i,27.4,35.6); lascia=cresce(i,37.4,38.8); v=cresce(i,38.4,42.6); b=B+np.array([64.*eb,34.*eb+15.*(1-cresce(i,33.6,37.)),30.*eb]); giu=min(1.,max(0.,(i-38.6)/3.))
        c.matrix_world=Matrix.Translation(v3(*b))@Matrix.Rotation(.5,4,'Z')@Matrix.Rotation(.05*math.sin(i*.9)*(1-cresce(i,33.,37.)),4,'Y'); manico10(c,1-giu*giu); [setattr(o,'hide_render',bool(i<27.5)) for o in CO]
        if i<27.5+2.: R_.posa(XR[0]+APRE10*.4*min(1.,e*4),tra(*p)@XR[1],p+XR[2]) if e<.985 else R_.via()
        else:
            w=np.array([26.,46.,44.])*v+np.array([0,1.0,-1.4])*lascia*(1-v); M=tra(*(b+w))@RY; R_.posa(XS[0]+APRE10*.95*lascia,M@XS[1],b+w+RY[:3,:3]@XS[2]) if v<.985 else R_.via()
        el=1-cresce(i,6.2,10.2)+cresce(i,16.6,21.); pl=np.array([T_.x0+9.,.34,ZL])+np.array([-10.,18.,58.])*el; L.posa(XL[0]+APRE10*.4*min(1.,el*4),tra(*pl)@XL[1],pl+XL[2]) if el<.985 else L.via()
    return dict(n=55,anim=anim,camp=8,lastra=56,mobili=[T_.o,*CO]+L.O+R_.O,mar=.02,fuori_no=('telo10','secchio','mano'),ricalco=False)
