
_N12['PRESE10']='/home/claude/corso/lezioni/D12/prese12.json'
unione12,tronco12,palmo12=[_N12[k] for k in ('unione_','tronco_','palmo_a')]
az12=lambda g,r=1.: np.array([math.sin(math.radians(g))*r,0,math.cos(math.radians(g))*r])
va12=lambda i,a,b: sm(max(0.,min(1.,(i-a)/(b-a))))
Y12=np.array([0,1.,0]); _Y0=(0,0,0); _YA=(0,1,0)
muri12=lambda P: np.minimum(P@NS12+DL12-.30,P@ND12+DR12-.30)
tubo12s=unione12(tronco12(_Y0,_YA,1.29,4.7,6.5),tronco12(_Y0,_YA,1.12,6.3,14.6),tronco12(_Y0,_YA,1.24,12.8,14.6),tronco12((0,14.3,0),(-.5,.707,-.5),1.24,-.2,2.6),tronco12((0,17,0),tuple(-NS12),1.24,1.2,9.))
tubo12g=unione12(tronco12(_Y0,_YA,1.29,-6.5,-4.7),tronco12(_Y0,_YA,1.12,-11.6,-6.3),tronco12(_Y0,_YA,1.25,-11.6,-9.8),tronco12((0,-11.3,0),(-.5,-.707,-.5),1.24,-.2,2.6),tronco12((0,-14,0),tuple(-NS12),1.24,1.2,4.2),tronco12((0,-14,0),tuple(-NS12),2.08,4.1,8.))
corpo12s=unione12(tronco12(_Y0,_YA,1.70,-4.35,4.35),tronco12(_Y0,_YA,2.02,-1.4,1.4),tronco12(_Y0,(1,0,0),1.75,.5,2.3),tronco12(_Y0,(1,0,0),2.82,2.75,4.05),tronco12(_Y0,(1,0,0),2.36,4.,9.9),tronco12(_Y0,(1,0,0),.62,9.8,11.5),tronco12(_Y0,(-.88,0,.475),1.24,1.2,2.72))
dado12s=lambda k,q=0.: tronco12(_Y0,_YA,2.06,min(k*3.0,k*4.92)+k*q,max(k*3.0,k*4.92)+k*q)
def vicino12(*F,muri=True): g=unione12(*F); return (lambda P: np.minimum(g(P),muri12(P))) if muri else g
def intorno12(m,nome,po,di,r,y,D,go,sdf,dist=8.2,ind=1.2,al=(0,0,0),g0=None,**k):
    ct={'t':(az12(po[0],r)+Y12*(y+po[1]),-az12(po[0]))}; ct.update({d:(az12(a,r)+Y12*(y+dy),-az12(a)) for d,(a,dy) in di.items()}); me=np.mean([az12(a) for a,_ in di.values()],0); P=az12(po[0])-me; P/=np.linalg.norm(P); D=np.array(D,float); D/=np.linalg.norm(D); k_=dict(tt=3.,fermo=.006,storta=.15); k_.update(k)
    return m.prendi(ct,palmo12(m,D,P,Y12*y+np.array(al,float)-D*dist-P*ind),sdf,go=np.array(go,float),g0=MOLLE12.copy() if g0 is None else g0,dice=nome,**k_)
# ---------- le prese
def presa_tubo12(S): return np.array([16.,71.59,77.58,41.61,15.21,67.84,80.92,44.03,-8.27,60.49,79.77,45.03,-14.,44.86,79.54,42.39,-36.2,-23.09,-37.86,62.,72.]),np.array([[.9367,-.35,0,-.7282],[0,0,-1.,9.7726],[.35,.9367,0,1.3986],[0,0,0,1.]]),np.array([-21.,-6.,28.])
def presa_calotta12(D): g,T=D.pugno((8.65,0,0),(-1,0,0),(.2,-.62,.75),2.50,u0=.9); return g,T,np.array([26.,-19.,27.])
def presa_pinza12(D):
    R=[[-.0968,.2882,.9527],[-.9953,-.0287,-.0924],[.0007,-.9571,.2897]]; M_=lambda a,b,c: np.r_[np.c_[np.array(R),[a,b,c]],[[0,0,0,1.]]]
    return (np.array([-11.95,-8.06,79.12,52.06,-14.3,-1.22,90.88,55.03,-9.47,-4.11,82.76,51.91,-.26,-9.76,59.93,48.71,14.15,-3.29,43.81,62.,68.91]),M_(10.9675,.8027,-4.2145)),(np.array([-8.77,-12.,59.9,57.07,-6.07,.63,72.43,68.,-2.5,-12.,66.5,48.69,5.14,-10.54,33.78,34.14,15.31,-8.82,44.84,62.,72.]),M_(11.294,.6554,-4.2949))
def presa_corpo12(S): return np.array([4.7,.39,64.9,31.66,7.8,9.78,85.49,46.3,-12.57,5.26,81.66,38.33,-7.27,-2.61,75.04,31.93,-21.85,8.93,-38.51,53.38,0.]),np.array([[.9202,-.2999,.2515,-1.8039],[.0488,-.5498,-.8339,-4.9364],[.3883,.7796,-.4913,3.5474],[0,0,0,1.]]),np.array([-17.,-22.,26.])
def presa_leva12(D):
    PL,d,p=punti_leva12(45.); q=np.array([21.,-3.,31.]); Z=np.array([0,0,1.]); le=lambda P: (lambda l: np.maximum(np.maximum(np.abs(l-7.7)-3.0,np.abs(P[:,1]+18.75)-.34),np.abs((P-PL)@np.cross(d,Y12))-.95))((P-PL)@d); ct={'i':(p(8.8,0)-Z*.97,Z),'m':(p(10.4,-.1)-Z*.97,Z),'t':(p(9.5,0)+Z*.97,-Z)}; De=np.array([-.35,-.60,-.62]); De/=np.linalg.norm(De); g0=np.r_[MOLLE12[0],60,30,18,MOLLE12[4],60,30,18,0,60,81,42,0,63,84,45,MOLLE12[16:]]
    g,T=D.prendi(ct,palmo12(D,De,np.array([-.10,-.35,.93]),p(9.5,0)-De*6.8+Z*1.6),vicino12(le,tubo12g),go=q,g0=g0,dice='leva',tt=2.4,fermo=.006,storta=.15,prove=2); return g,T,q
def punti_leva12(gr): t=math.radians(gr); d=np.array([math.cos(t)*NS12[0]+math.sin(t)*NS12[2],0,-math.sin(t)*NS12[0]+math.cos(t)*NS12[2]]); PL=np.array([0,YI12,0])-NS12*DL12+NS12*2.0; return PL,d,lambda s_,y: PL+d*s_+Y12*(-4.75+y)
def segue_leva12(Q,gr):
    g,T,go=Q; e=va12(gr,50,90); a=punti_leva12(45.)[2](8.9,0); b=punti_leva12(gr)[2](8.9-.5*e,0)+NS12*1.1*va12(gr,58,90); return g,tra12(*b)@rot12((0,1,0),-20)@tra12(*-a)@T,go+(b-a)*.62+np.array([1.,-1.,.5])*(gr-45)/45.
def presa_dado12(m,k):
    s_=1 if m.dx else -1; y=k*3.96; f=lambda a: a if s_<0 else -a; po=(f(25.),0.); di={'i':(f(213.),.35),'m':(f(199.),-.70)}; D=np.array([-s_*.62,-.10,-.76]); go=np.array([s_*21.,y-(5. if k>0 else 14.),27.]); sd=vicino12(tronco12((0,y,0),_YA,2.0,-.96,.96),corpo12s,tubo12s if k>0 else tubo12g); g0=MOLLE12.copy(); g0[8:16]=[0,60,80,42,0,64,82,44]; g,T=intorno12(m,f'dado{k}{"dx" if m.dx else "sx"}',po,di,1.98,y,D,go,sd,g0=g0,al=(0,1. if k>0 else -1.,0)); return g,T,go
def cammina12(m,k,Q,amp=22.,su=.8):
    s_=1 if m.dx else -1; f=lambda a: a if s_<0 else -a; y=k*3.96; sd=vicino12(tronco12((0,y,0),_YA,1.95,-.96,.96),corpo12s,tubo12s if k>0 else tubo12g); C=[]
    def onda(p): p%=1.; return (k*(-amp+4*amp*p),0.) if p<.5 else (k*(amp-4*amp*(p-.5)),su*math.sin(math.pi*(p-.5)*2))
    for j in range(8):
        (a,la),(b,lb)=onda(j/8),onda(j/8+.5); q=lambda z,dy,l: (az12(z,1.98+l)+Y12*(y+dy),-az12(z)); C.append(m.prendi({'t':q(f(25.)+b,0.,lb),'i':q(f(213.)+a,.35,la),'m':q(f(199.)+a,-.70,la)},Q[1],sd,go=Q[2],g0=Q[0],ferma=True,prove=1,dita=.8)[0])
    return C
# ---------- i movimenti di una mano: Q = (pieghe, dove, gomito)
def lon12(Q,v,k=1.25): T=Q[1].copy(); v=np.array(v,float); T[:3,3]+=v; return Q[0],T,np.array(Q[2],float)+v*k
def largo12(m,Q,u,pie=None,poll=1.): g,T,go=Q; T=T.copy(); T[:3,3]-=(T[:3,:3]@m.H.P)*.5*u+(T[:3,:3]@m.H.D)*1.2*u; return (g if pie is None else pie)+APRE12*u*np.r_[np.ones(16),np.full(3,poll),np.ones(2)],T,go
def con12(M,Q,k=1.): g,T,go=Q; M=np.array(M,float); return g,M@T,(M@np.r_[go,1])[:3]*k+np.array(go,float)*(1-k)
TESA12=np.array([7,6,12,7, 1,7,14,8, -5,9,16,9, -11,13,19,11, 4,-6,0,6,6],float)
def dita12(Q,u,poll=1.): v=np.r_[np.full(16,u),np.full(3,u*poll),np.full(2,u)]; return Q[0]*(1-v)+TESA12*v
def entra12(m,Q,i,a,b,v,chiude=2.2,tesa=1.,dritta=6.,lato=0.,fuori=(0,0,0),poll=1.): u=va12(i,a,a+(b-a)*.80); w=va12(i,a+(b-a)*.35,b); ap=1-va12(i,b-chiude*.40,b+chiude*.60); return largo12(m,lon12(Q,np.array(v,float)*(1-u)-(Q[1][:3,:3]@m.H.D)*dritta*(1-w)-(Q[1][:3,:3]@m.H.P)*lato*ap+np.array(fuori,float)*ap),ap,dita12(Q,.92*ap*tesa,poll),poll)
def esce12(m,Q,i,a,b,v,tesa=1.,fuori=(0,0,0),poll=1.): ap=va12(i,a-.8,a+1.4); u=va12(i,a+1.2,b); w=va12(i,a+.3,a+(b-a)*.6); return largo12(m,lon12(Q,np.array(v,float)*u**1.1-(Q[1][:3,:3]@m.H.D)*5.*w+np.array(fuori,float)*ap),ap,dita12(Q,.7*ap*tesa,poll),poll)
def passa12(m,A,B,i,a,b,va,vb,tesa=.85,arco=(0,0,0)):
    k=min(1.,max(0.,(i-a)/(b-a))); oa,ob=va12(k,0,.24),1-va12(k,.76,1.); sa,sb=va12(k,.08,.34)*(1-va12(k,.34,.74)),va12(k,.30,.70)*(1-va12(k,.70,.94)); e=va12(k,.20,.84); T=_N12['slerpT'](A[1],B[1],e); T[:3,3]+=np.array(va,float)*sa+np.array(vb,float)*sb+np.array(arco,float)*math.sin(math.pi*e); ap=min(oa,ob)*tesa; g=A[0]*(1-e)+B[0]*e; H_=TESA12.copy(); H_[16:19]=g[16:19]*.7+TESA12[16:19]*.3; return g*(1-ap)+H_*ap,T,np.array(A[2],float)*(1-e)+np.array(B[2],float)*e
vivo12=lambda i,s: np.array([.30*math.sin(i*.31+s)+.18*math.sin(i*.57+2*s),.26*math.sin(i*.26+1.3*s)+.12*math.sin(i*.63+s),.30*math.sin(i*.36+.7*s)])
def gomito12(Q,v): return Q[0],Q[1],np.array(Q[2],float)+v
def mette_mano12(m,Q,vede=True):
    if vede: m.posa(*Q)
    [setattr(o,'hide_render',not vede) for o in m.O]
passo12=lambda u,r=.16: (lambda u,v: v*u*u/(2*r) if u<r else 1-v*(1-u)**2/(2*r) if u>1-r else v*(u-r/2))(min(1.,max(0.,u)),1/(1-r))
class Gocce12:
    def __init__(s,L): s.L=L; s.O=[goccia_mesh('goccia12') for _ in L]; [o.__setitem__('nome','acqua') for o in s.O]
    def posa(s,i):
        for o,(t0,p,r) in zip(s.O,s.L):
            t=(i-t0)/12.; y=p[1]-490*max(0.,t)**2; o.hide_render=not(-.6<=t and y>-34)
            if o.hide_render: continue
            c=min(1.,(t+.6)/.6) if t<0 else 1.; v=980*max(0.,t); l=max(1.,.55*v/60./(2.2*r)); o.location=v3(p[0],y-(.0 if t>0 else 0),p[2]); o.scale=(r*K*c*(1. if l<1.5 else .8),r*K*c*(1. if l<1.5 else .8),r*K*c*l)
# ---------------------------------------------------------------- 1. si chiude l'acqua, e si allentano i due dadi con la pinza
@ripresa
def d12_allenta():
    C=Cambio12(vecchio=True); Z=Pinza12(); D,S=guanto12('right'),guanto12('left'); QL=presa_leva12(D); (gz,Tz),(gz1,Tz1)=presa_pinza12(D); QT=presa_tubo12(S); QB=presa_corpo12(S); G=Gocce12([(35.5,(1.35,-4.95,1.25),.17),(39.,(.2,-4.95,1.8),.15),(43.,(1.2,-4.95,1.4),.19),(45.5,(-.6,-4.95,1.75),.16),(49.,(1.0,-4.95,1.5),.17),(53.5,(1.3,-4.95,1.3),.15),(59.,(.4,-4.95,1.8),.17),(66.,(1.2,-4.95,1.4),.15)])
    NG=1/6.; st=lambda i,a,b: passo12((i-a)/(b-a))
    def pinza(i):
        if i<50.5:
            a=3-60*(st(i,32.6,37.6)-va12(i,38.6,41.4)+st(i,42.8,47.8)); e=1-va12(i,24.4,31.2); ap=4.5*((1-va12(i,31.4,32.4))*(1-.7*va12(e,.15,.6))+va12(i,37.7,38.6)-va12(i,41.5,42.5)+va12(i,47.9,48.8)); return 'sotto',a,ap,1.7*math.sin(math.pi*va12(i,38.2,41.9))**.7+3.*e,np.array([17.,-19.,24.])*e**1.1
        return None
    def anim(f):
        i=f/1.25; gs=NG*(st(i,32.6,37.6)+st(i,42.8,47.8)); gu=NG*(st(i,56.4,61.4)+st(i,66.6,71.6)); C.dado('sotto',gs); C.dado('sopra',gu); lv=90*st(i,9.4,17.6); C.leva(lv)

        if i<49.2: q,a,ap,via,en=pinza(i); M=Z.posa(q,a,C.dado and gs*GAS12['passo'],ap,via,0.,en)
        elif i<56.2: u=va12(i,49.2,55.4); w=math.sin(math.pi*u); us=va12(u,.30,.92); ap=4.5*(1-va12(i,55.3,56.2)); M=Z.posa('sotto',-57+43*w,gs*GAS12['passo'],ap,5.5*w**.8,7.92*us+gs*GAS12['passo']*us,np.array([7.5,-1.5,6.5])*w)
        else: a=-57+60*(st(i,56.4,61.4)-va12(i,62.4,65.2)+st(i,66.6,71.6)); e=va12(i,72.6,79.4); ap=4.5*(va12(i,61.5,62.4)-va12(i,65.3,66.3)+va12(i,71.7,72.6)*(1-.7*e)); M=Z.posa('sopra',a,gu*GAS12['passo'],ap,1.7*math.sin(math.pi*va12(i,62.1,65.6))**.7+4.5*va12(i,72.6,74.8)+2*e,0.,np.array([16.,-21.,22.])*e**1.25)
        vz=24.6<i<79.3; [setattr(o,'hide_render',not vz) for o in Z.O]

        if i<24.2: Q=segue_leva12(QL,lv); Q=entra12(D,Q,i,.8,8.8,(18.,2.,15.),2.2,.35,5.) if i<12 else esce12(D,Q,i,18.,24.,(18.,-7.,17.),.35,(1.2,.6,1.2)); mette_mano12(D,Q,.9<i<23.9)
        else:
            th=math.degrees(math.atan2(M[0,0],M[2,0])); y=M[1,3]; en_=M[:3,3]-np.array([0,y,0]); go=np.array([19.5+.055*th,y-(17. if y<0 else 16.5),25.-.03*th])+en_*1.0; mette_mano12(D,(gz+(gz1-gz)*min(1.,ap/4.5),M@(Tz+(Tz1-Tz)*min(1.,ap/4.5)),go),vz)

        if i<48.2: Q=entra12(S,QT,i,16.6,24.8,(-22.,-9.,25.),2.4,.7,5.,.8,(0,-.6,0),.2)
        elif i<54.8: Q=passa12(S,QT,QB,i,48.2,54.8,(-2.2,0,1.2),(-3.4,-.6,1.),.8,(-2.6,0,4.))
        else: Q=QB if i<72. else esce12(S,QB,i,72.6,80.4,(-21.,-20.,27.))
        ca=lambda a,b: va12(i,a-.6,a+.8)*(1-va12(i,b-.6,b+.8)); sf=ca(32.6,37.6)+ca(42.8,47.8)+ca(56.4,61.4)+ca(66.6,71.6); mette_mano12(S,gomito12(Q,vivo12(i,1.)+np.array([-.7,-.5,.6])*sf),17.2<i<79.6); G.posa(i)
    return dict(n=104,anim=anim,camp=12,lastra=48,ricalco=False,mobili=C.oggetti()+Z.O+D.O+S.O+G.O,fuori_no=('mano','pinza','leva_gialla','dado_sopra','dado_sotto','riduttore_vecchio','calotta_vecchio','guarn_vecchio','vite_riduttore'),mar=.04)
# ---------------------------------------------------------------- 2. si svita con le dita, e il vecchio viene via
@ripresa
def d12_svita():
    C=Cambio12(vecchio=True); C.leva(90); D,S=guanto12('right'),guanto12('left'); QC=presa_calotta12(D); Q1,Q2=presa_dado12(S,-1),presa_dado12(S,1); W1,W2=cammina12(S,-1,Q1),cammina12(S,1,Q2); PA=GAS12['passo']; G=Gocce12([(24.,(1.2,-6.0,1.3),.16),(29.,(.3,-6.2,1.6),.18),(61.5,(.3,-4.5,1.2),.19),(63.,(1.6,-5.,5.5),.17),(65.,(2.7,-5.2,8.),.19),(68.,(2.9,-5.2,8.5),.16)])
    def giri(i,i0):
        a=52*(passo12((i-i0)/4.)+passo12((i-i0-6)/4.)); r=min(7.,max(0.,i-i0-11)); m=-1+2*(va12(i,i0,i0+4)-va12(i,i0+4,i0+6)+va12(i,i0+6,i0+10))-va12(i,i0+10,i0+11); ap=(math.sin(math.pi*va12(i,i0+4,i0+6)) if i0+4<i<i0+6 else 0.)+(.6*math.sin(math.pi*va12(i,i0+10,i0+11)) if i0+10<i<i0+11 else 0.); k=va12(i,i0+10.8,i0+12)*(1-va12(i,i0+17,i0+18)); return 1/3.+(a+1444/7.*r)/360,m,ap,k,((i-i0-11)/3.2)%1.
    def anim(f):
        i=f/1.25; gs,ms,ps,ks,fs=giri(i,10.); gu,mu,pu,ku,fu=giri(i,38.); gi=va12(i,28.3,32.6); qs=gs*PA+(C.FONDO-gs*PA)*gi**1.3; qu=gu*PA+(3.1-gu*PA)*va12(i,56.3,60.); qu=qu*(1-va12(i,71.4,75.)); C.dado('sotto',gs,qs); C.dado('sopra',gu,qu)

        a,b=va12(i,60.6,65.4),va12(i,71.,78.2); p=np.array([2.7*a**1.6,-.5*max(0.,a-.45)*1.8,8.2*a])+np.array([26.,-13.,27.])*b**1.35; M=tra12(*p)@rot12((1,0,0),34*va12(i,62.,66.5)+8*b)@rot12((0,1,0),-10*va12(i,62.5,67.)); M=M@rot12((0,1,0),.9*math.sin(i*1.05)*va12(i,10,12)*(1-va12(i,56,58))); C.corpo('vecchio',M if i<78.6 else False)
        Q=entra12(D,QC,i,.8,8.8,(19.,-13.,23.),2.6,.46,5.,1.0,(2.6,0,0),.2) if i<12 else con12(M,QC,.92); mette_mano12(D,gomito12(Q,vivo12(i,2.)),1.2<i<78.6)

        def su_dado(Q,W,k,m,ap,kw,fa,q,giro_=True):
            g=Q[0]; j=int(fa*8)%8; w=fa*8%1; g=g*(1-kw)+(W[j]*(1-w)+W[(j+1)%8]*w)*kw; z=(8. if k<0 else 21.)*(1-.7*kw)+k*26*m+k*6*math.sin(2*math.pi*fa)*kw if giro_ else 0.; Y=tra12(0,k*q,0); R=Y@rot12((0,1,0),z); go=(Y@rot12((0,1,0),.30*z if z>0 else .05*z)@np.r_[Q[2],1])[:3]; return largo12(S,(g,R@Q[1],go),ap)
        if i<33.2: q=su_dado(Q1,W1,-1,ms,ps,ks,fs,qs if gi<=0 else qs-.95*gi); q=entra12(S,q,i,2.4,9.4,(-20.,-15.,25.),2.,.45,6.,.7) if i<10.8 else q; Qs=largo12(S,q,va12(i,32.2,33.2)) if i>32 else q
        elif i<38.: a0=largo12(S,su_dado(Q1,W1,-1,0.,0.,0.,0.,C.FONDO-.95),1.); b0=su_dado(Q2,W2,1,-1.,0.,0.,0.,gu*PA); Qs=_N12['passa10']((i-33.2)/4.8,a0,b0,(-7.,1.,10.),.7)
        else: Qs=su_dado(Q2,W2,1,mu,pu,ku,fu,qu); Qs=esce12(S,Qs,i,75.4,83.4,(-24.,-15.,29.),.5) if i>74.4 else Qs
        mette_mano12(S,Qs,2.8<i<82.6); G.posa(i)
    return dict(n=107,anim=anim,camp=12,lastra=48,ricalco=False,mobili=C.oggetti()+D.O+S.O+G.O,fuori_no=('mano','dado_sopra','dado_sotto','riduttore_vecchio','calotta_vecchio','guarn_vecchio','vite_riduttore','leva_gialla'),mar=.04)
