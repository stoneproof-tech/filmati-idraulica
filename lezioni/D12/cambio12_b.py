

PRE12b=os.environ.get('PRE12','/home/claude/corso/lezioni/D12/prese12b.json'); palmo12b,tronco12b,unione12b,passa12b=[_N12[k] for k in ('palmo_a','tronco_','unione_','passa10')]; PA12b=GAS12['passo']
def memo12b(nome,fa):
    if not hasattr(memo12b,'D'): memo12b.D=_js12.load(open(PRE12b)) if os.path.exists(PRE12b) else {}
    if nome not in memo12b.D: g,T=fa(); memo12b.D[nome]=[np.round(g,3).tolist(),np.round(T,5).tolist()]; os.environ.get('PRESE_SCRIVI') and (open(PRE12b+'.n','w').write(_js12.dumps(memo12b.D)),os.replace(PRE12b+'.n',PRE12b))
    g,T=memo12b.D[nome]; return np.array(g),np.array(T)
sn12b=lambda t: np.array([math.cos(math.radians(t)),0,math.sin(math.radians(t))])
Y12b=lambda y: np.array([0,y,0.])
va12b=lambda i,a,b: sm(max(0.,min(1.,(i-a)/(b-a))))
punto12b=lambda M,p: (M@np.r_[np.array(p,float),1.])[:3]
# ---------- gli ingombri, per le dita: a quanti centimetri sta un punto dai pezzi
MURI12b=lambda P: np.minimum(P@NS12+DL12,P@ND12+DR12)-.35
TUBI12b=unione12b(tronco12b((0,0,0),(0,1,0),1.28,4.66,14.4),tronco12b((0,0,0),(0,1,0),1.5,4.35,4.66),tronco12b((0,0,0),(0,-1,0),1.28,4.66,11.6),tronco12b((0,0,0),(0,-1,0),1.5,4.35,4.66),tronco12b((0,YS12,0),-NS12,1.3,1.2,9.),tronco12b((0,YI12,0),-NS12,1.3,1.2,4.2),tronco12b((0,YI12,0),-NS12,2.05,4.0,9.2),tronco12b((0,YI12+1.3,0),(-.6,-.55,-.6),1.3,-1.2,1.6),MURI12b)
CORPO12b=unione12b(tronco12b((0,0,0),(0,1,0),1.66,-4.15,4.15),tronco12b((0,0,0),(0,1,0),2.0,-1.25,1.25),tronco12b((0,0,0),(1,0,0),1.5,1.,2.1),tronco12b((0,0,0),(1,0,0),2.2,2.1,2.9),tronco12b((0,0,0),(1,0,0),2.78,2.95,4.02),tronco12b((0,0,0),(1,0,0),2.2,4.0,9.6),tronco12b((0,0,0),(1,0,0),.6,9.6,11.45),tronco12b((0,-.05,0),(-.88,0,.475),1.2,.5,2.72))
CART12b=lambda P: (lambda q: np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0))(np.abs(P-np.array([10.65,-5.9,0]))-np.array([1.45,4.7,.75]))
MAN12b=unione12b(*[tronco12b((a[0],0,k*a[1]),(b[0]-a[0],0,k*(b[1]-a[1])),.64,-.1,math.hypot(b[0]-a[0],b[1]-a[1])+.1) for k in (1,-1) for a,b in zip(((6.6,1.45),(8.6,1.86),(10.2,2.06),(12.2,2.14),(14.2,2.03),(16.,1.84)),((8.6,1.86),(10.2,2.06),(12.2,2.14),(14.2,2.03),(16.,1.84),(17.6,1.68)))],tronco12b((-2,0,0),(1,0,0),2.9,0,3.5),tronco12b((3,0,0),(1,0,0),1.7,0,3.8))
LEV12b=unione12b(*[tronco12b((0,-4.75,z),(1,0,0),.30,4.7,10.7) for z in (-.62,-.2,.2,.62)],tronco12b((0,-3.22,0),(1,0,0),.7,-.9,3.0),tronco12b((2.5,-3.4,0),(1.2,-1.2,0),.55,0,2.0))
def anello12b(M,k,r=1.88): I_=np.linalg.inv(M); s=tronco12b((0,0,0),(0,1,0),r,min(3.*k,4.92*k),max(3.*k,4.92*k)); return lambda P: s(P@I_[:3,:3].T+I_[:3,3])
PO12b=dict(tt=1.2,fermo=.006)
# ---------- le prese. Una presa Q = (pieghe, dove sta la mano, dove sta il gomito, pieghe da aperta, dove sta da aperta). Aperta: la stessa mano, ma ogni dito è staccato dal pezzo di «ap» cm: così entra ed esce senza toccare
def presa12b(m,nome,ct,T0,sdf,go,ap=1.3,go2=None,**q):
    go=np.array(go,float); g,T=memo12b(nome,lambda: m.prendi(ct,T0,sdf,go=go,dice=nome,**{**PO12b,**q})); L=lambda d: np.array(d,float)/np.linalg.norm(d)
    ga,Ta=memo12b(nome+'_ap',lambda: m.prendi({k:(np.array(c[0],float)-L(c[1])*ap,c[1]) for k,c in ct.items()},T,sdf,go=go,g0=g+APRE12*.7,dice=nome+'_ap',prove=1,tt=1.2,fermo=.05,storta=.6)); return g,T,go if go2 is None else np.array(go2,float),ga,Ta
def suldado12b(m,nome,k,M,tt,ti,D,P,c,go,ht=0.,hi=.45,hm=-.75,r=1.95,T0=None,**w_):
    y=3.96*k; w=lambda t,h: (punto12b(M,Y12b(y+h)+sn12b(t)*r),-(M[:3,:3]@sn12b(t)))
    return presa12b(m,nome,dict(t=w(tt,ht),i=w(ti[0],hi),m=w(ti[1],hm)),palmo12b(m,np.array(D,float),np.array(P,float),np.array(c,float)+punto12b(M,Y12b(y))) if T0 is None else T0,unione12b(anello12b(M,k),TUBI12b,CORPO12b),go,**{**dict(storta=.2),**w_})
def corsa12b(m,nome,k,M,Q,tt,ti,verso,amp=20.,su=.8,ht=0.,hi=.45,hm=-.75,r=1.95):
    y=3.96*k; C=[]; sd=unione12b(anello12b(M,k),TUBI12b,CORPO12b)
    def onda(p): p%=1.; return (verso*(-amp+4*amp*p),0.) if p<.5 else (verso*(amp-4*amp*(p-.5)),su*math.sin(math.pi*(p-.5)*2))
    for j in range(8):
        (a,la),(b,lb)=onda(j/8),onda(j/8+.5); w=lambda t,h,l: (punto12b(M,Y12b(y+h)+sn12b(t)*(r+l)),-(M[:3,:3]@sn12b(t))); C.append(memo12b(f'{nome}{j}',lambda: m.prendi(dict(t=w(tt+b,ht,lb),i=w(ti[0]+a,hi,la),m=w(ti[1]+a,hm,la)),Q[1],sd,go=Q[2],g0=Q[0],ferma=True,prove=1,dita=.8,tt=1.2))[0])
    return C
def calotta12b(m):
    q=lambda t,x: (np.array([x,2.22*math.sin(math.radians(t)),2.22*math.cos(math.radians(t))]),-np.array([0,math.sin(math.radians(t)),math.cos(math.radians(t))]))
    return presa12b(m,'calotta',{k:q(a,x) for k,a,x in zip('timap',(-10,75,110,150,185),(6.8,5.6,5.2,5.6,6.6))},palmo12b(m,np.array([-1,0,-.15]),np.array([0,-.5,-.86]),np.array([10.6,2.4,2.4])),unione12b(CORPO12b,CART12b,MURI12b),(34,-14,26),go2=(29,-14,35),storta=.15)
def pugno12b(m):
    ct=dict(t=(np.array([9.2,-.2,2.75]),np.array([0,.1,-1.]))); ct.update({k:(np.array([x,.45,-2.57+abs(x-12.2)*.05]),np.array([0,-.7,.7])) for k,x in zip('imap',(10.0,11.9,13.7,15.4))}); return memo12b('pinza',lambda: m.prendi(ct,palmo12b(m,np.array([-.5,.82,.25]),np.array([0,.3,-.95]),np.array([12.6,-2.2,3.2])),MAN12b,go=np.array([26,-28,-2.]),dice='pinza',storta=.8,polso=20,**PO12b))
def gomp12b(M): a=M[:3,0]; return punto12b(M,(12.5,0,0))+(M[:3,:3]@np.array([18,-24,0.]))*.62+np.array([7,-24,17.+9*max(0.,a[0])])*.38+np.array([0,0,5.*max(0.,a[0])])
def tiene12b(m,nome,k,tt,ti,D,P,c,go,ht,hd,pi=None):
    def su(t,h): r=1.98 if abs(h)<.9 else 1.98-(abs(h)-.9)*.32 if abs(h)<1.9 else 1.66; return Y12b(h)+sn12b(t)*r,-sn12b(t)
    ct=dict(t=su(tt,ht)); ct.update({d:su(t,h) for d,t,h in zip('ima',ti,hd)}); pi and ct.update(p=(Y12b(pi[1])+sn12b(pi[0])*pi[2],-sn12b(pi[0]))); I_=np.eye(4)
    return presa12b(m,nome,ct,palmo12b(m,np.array(D,float),np.array(P,float),np.array(c,float)),unione12b(TUBI12b,CORPO12b,anello12b(I_,1,2.),anello12b(I_,-1,2.),tronco12b((0,3.96*k-.62,0),(0,1,0),3.35,0,1.24)),go,storta=.2)
OGL12b=np.array([16,8,23.])
def leva12b(m,C):
    C.leva(90); ML=C.ML.copy(); w=lambda p,d: (punto12b(ML,p),ML[:3,:3]@np.array(d,float)); gc=MOLLE12.copy(); gc[:16]=[0,40,50,28, 0,46,58,32, 0,52,66,38, 0,56,68,40]; I_=np.linalg.inv(ML); lev=lambda Q: LEV12b(Q@I_[:3,:3].T+I_[:3,3])
    Q=presa12b(m,'leva',dict(t=w((8.3,-4.45,.1),(0,-1,0)),i=w((7.9,-5.05,0),(0,1,0)),m=w((6.3,-5.05,0),(0,1,0))),palmo12b(m,ML[:3,:3]@np.array([-.3,.1,-1]),ML[:3,:3]@np.array([-1,.35,0]),punto12b(ML,(9.8,-5.8,3.4))),unione12b(TUBI12b,lev),punto12b(ML,(8,-4.75,0))+np.array([21,-3,20.]),ap=1.5,g0=gc,storta=.3); return va12c(Q,tra12(*(ML[:3,0]*-.9)),Q[2]),ML
# ---------- i movimenti di una mano
def va12c(Q,M,go=None): M=np.array(M,float); return Q[0],M@Q[1],Q[2] if go is None else np.array(go,float),Q[3],M@Q[4]
def giro12b(Q,a,y=0.,kg=.25): return va12c(Q,tra12(0,y,0)@rot12((0,1,0),a),punto12b(tra12(0,y,0)@rot12((0,1,0),a*kg),Q[2]))
def misto12b(A,B,w): return A[0]*(1-w)+B[0]*w,slerp12(A[1],B[1],w),A[2]*(1-w)+B[2]*w,A[3]*(1-w)+B[3]*w,slerp12(A[4],B[4],w)
def largo12b(m,Q,u,v=(0,0,0),dr=0.):
    T=slerp12(Q[1],Q[4],u); v=np.array(v,float); T[:3,3]+=v-(Q[1][:3,:3]@m.H.D)*dr; return Q[0]*(1-u)+Q[3]*u,T,Q[2]+v-(Q[1][:3,:3]@m.H.D)*dr*.6
LA12b=np.array([-.97,-.05,.22])
def sfila12b(m,Q,o,w,L=LA12b,R=4.9,Z=1.2,giro=0.,M=None):
    M=np.eye(4) if M is None else M; T=slerp12(Q[1],Q[4],o); T=M@rot12((0,1,0),giro*va12b(w,0,.45))@np.linalg.inv(M)@T; d=np.array(L,float)*R*va12b(w,.12,1.)+np.array([0,0,Z])*va12b(w,.42,1.); T[:3,3]+=d; return Q[0]*(1-o)+Q[3]*o,T,Q[2]+d*.7
def entra12b(m,Q,i,a,b,v,**k): u=va12b(i,a,b-1.5); g,T,go=sfila12b(m,Q,1-va12b(i,b-1.,b),1-va12b(i,b-2.9,b-.6),**k); d=np.array(v,float)*(1-u); T=T.copy(); T[:3,3]+=d; return g,T,go+d
def esce12b(m,Q,i,a,b,v,**k): g,T,go=sfila12b(m,Q,va12b(i,a,a+1.),va12b(i,a+.6,a+2.9),**k); d=np.array(v,float)*va12b(i,a+1.7,b)**1.15; T=T.copy(); T[:3,3]+=d; return g,T,go+d
def passa12c(m,A,B,t,n,arco=(0,0,0),ka={},kb={}):
    gA,TA,oA=sfila12b(m,A,va12b(t,0,1.),va12b(t,.5,2.6),**ka); gB,TB,oB=sfila12b(m,B,1-va12b(t,n-1.,n),1-va12b(t,n-2.6,n-.5),**kb); e=va12b(t,1.5,n-1.5); T=slerp12(TA,TB,e); d=np.array(arco,float)*math.sin(math.pi*e); T[:3,3]+=d; return gA*(1-e)+gB*e,T,oA*(1-e)+oB*e+d*.6
def vivo12b(Q,i,s,k=1.):
    w=np.array([math.sin(i*.23+s+.9*j)*.7+math.sin(i*.11+2*s+1.7*j)*.6 for j in range(21)])*k; w[[0,4,8,12]]*=.3; return (Q[0]+w,Q[1],Q[2]+k*np.array([.45*math.sin(i*.19+s),.40*math.sin(i*.14+1.6*s),.50*math.sin(i*.17+2.3*s)]),*Q[3:])
def scossa12b(i,L): return tuple(sum(a*math.exp(-(i-t0)/8.)*math.sin((i-t0)*w) for t0,a in L if i>t0) for w,L in ((.95,[(t,q[0]) for t,q in L]),(.80,[(t,q[1]) for t,q in L])))
def mette12b(m,Q,vede=True):
    if vede: m.posa(*Q[:3])
    [setattr(o,'hide_render',not vede) for o in m.O]
def curva12b(i,K):
    K=np.array(K,float); t=K[:,0]; V=K[:,1:]; i=min(max(i,t[0]),t[-1]); j=min(len(t)-2,int(np.searchsorted(t,i,side='right')-1)); m_=[np.zeros(V.shape[1])]+[(V[q+1]-V[q-1])/(t[q+1]-t[q-1]) for q in range(1,len(t)-1)]+[np.zeros(V.shape[1])]; h=t[j+1]-t[j]; s=(i-t[j])/h; return V[j]*(2*s**3-3*s*s+1)+m_[j]*h*(s**3-2*s*s+s)+V[j+1]*(-2*s**3+3*s*s)+m_[j+1]*h*(s**3-s*s)
FN12b=('mano','pinza','leva_gialla','dado_sopra','dado_sotto','riduttore_nuovo','calotta_nuovo','guarn_nuovo','vite_riduttore','cartellino')
GG12b,GS12b=100/360.,125/360.
# ---------------------------------------------------------------- 3. il riduttore nuovo
QA12b=2.0
@ripresa
def d12_nuovo():
    C=Cambio12(vecchio=False,nuovo=True); C.leva(90); D,S=guanto12('right'),guanto12('left'); QC=calotta12b(D); q1=4.8*PA12b; q2,q3=GG12b*PA12b,GS12b*PA12b; Mg,Ms=tra12(0,-q1,0),tra12(0,q1,0)
    T1,T2=(108,(-35,-42)),(105,(-30,-36)); G1b,G2b=(-21,-22,36),(-20,-16,37); Q1=suldado12b(S,'giu',-1,Mg,*T1,(.8,.3,-.5),(.5,0,.86),(-4.0,-1.2,-.6),(-22,-22,32),go2=G1b); Q2=suldado12b(S,'su',1,Ms,*T2,(.75,.45,-.5),(.5,0,.86),(-3.9,-1.6,-.4),(-22,-16,32),go2=G2b); DZ=8.
    J1,J2=giro12b(Q1,DZ),giro12b(Q2,DZ); W1=corsa12b(S,'giuc',-1,Mg,J1,T1[0]-DZ,[t-DZ for t in T1[1]],-1); W2=corsa12b(S,'suc',1,Ms,J2,T2[0]-DZ,[t-DZ for t in T2[1]],1)
    M3=tra12(0,q3+.1,0); Q3=suldado12b(S,'sufine',1,M3,*T2,None,None,None,(-22,-16,32),T0=tra12(0,q3+.1-q1,0)@Q2[1],g0=Q2[0],go2=G2b,prove=1)

    F_=C.FONDO; M0=lambda q: C.dado('sotto',4.8,q)@rot12((0,1,0),4.8*360); GB=np.array([-17,-13,42.]); QF=[suldado12b(S,'basso',-1,M0(F_),112,(-15,-20),(.5,-.45,-.74),(.78,.05,.62),(-3.9,1.3,1.2),(-18,-13,36),storta=.6,go2=GB)]; T3=lambda w: (112+(T1[0]-112)*w,(-15+(T1[1][0]+15)*w,-20+(T1[1][1]+20)*w)); QQ=[F_,5.2,3.2,q1]
    for w,q in ((1/3.,5.2),(2/3.,3.2)): A=np.linalg.inv(M0(F_))@QF[0][1]; B=np.linalg.inv(Mg)@Q1[1]; QF.append(suldado12b(S,f'alza{round(3*w)}',-1,M0(q),*T3(w),None,None,None,np.array([-18,-13,36])*(1-w)+np.array([-22,-22,32])*w,T0=M0(q)@slerp12(A,B,w),g0=QF[0][0]*(1-w)+Q1[0]*w,storta=.6,prove=1,go2=GB*(1-w)+np.array(G1b)*w))
    QF.append(Q1); R0=[va12c(Q,np.linalg.inv(M0(q)),Q[2]) for Q,q in zip(QF,QQ)]
    def alza(q): x=float(np.interp(-q,[-v for v in QQ],range(4))); j=min(2,int(x)); return (lambda Q: va12c(Q,M0(q),Q[2]))(misto12b(R0[j],R0[j+1],x-j))
    I1,V1,R1=24.4,30.2,41.2; I2,R2=53.8,64.8; RG=(4.8-GG12b)*360-100.; RS=(4.8-GS12b)*360-50.
    def gsotto(i): return 4.8-(50*va12b(i,I1,I1+4)+RG*min(1.,max(0.,(i-V1)/(R1-V1)))+50*va12b(i,R1+2,R1+6.4))/360
    def gsopra(i): return 4.8-(RS*min(1.,max(0.,(i-I2)/(R2-I2)))+50*va12b(i,R2+2,R2+6.4))/360
    def corre(Q,W,k,fa): j=int(fa*8)%8; w=fa*8%1; return (Q[0]*(1-k)+(W[j]*(1-w)+W[(j+1)%8]*w)*k,*Q[1:])
    VIAC=[(1.,37,-11,30,-12,-22),(5.,15.5,-3.4,12.5,-9,-11),(8.6,4.6,0,3.3,0,0),(12.4,0,0,0,0,0)]
    def anim(f):
        i=f/1.25; gb,ga=gsotto(i),gsopra(i); qg=F_+(q1-F_)*va12b(i,20.2,I1) if i<I1 else gb*PA12b; qs=QA12b*va12b(i,6.5,9.)+(q1-QA12b)*va12b(i,12.4,14.1) if i<I2 else ga*PA12b

        x,y,z,az,ay=curva12b(i,VIAC); M=tra12(x,y,z)@rot12((0,1,0),ay)@rot12((0,0,1),az); vz=i>.9; t=i-12.4; do=(9*math.sin(math.pi*min(1.,max(0.,(i-1)/11.)))*.6,0.) if t<0 else (-5*math.exp(-t/7.)*math.sin(t*.95),3*math.exp(-t/9.)*math.sin(t*.8)); C.corpo('nuovo',M if vz else False,do)
        Q=vivo12b(va12c(QC,M,QC[2]+np.array([x,y,z])*.9),i,1.); Q=esce12b(D,Q,i,71.4,78.6,(13.,-13.,28.),L=(.93,0,.36),R=6.,Z=4.) if i>71 else Q; mette12b(D,Q,vz and i<78.5)

        kA,kG=dict(giro=50-DZ),dict(giro=22.,M=M0(F_),L=(-.80,.42,.42),R=5.5)
        if i<14.2: Q=giro12b(Q2,DZ,qs-q1); Q=entra12b(S,Q,i,.6,6.5,(-12.,-12.,24.),**kA) if i<7 else Q
        elif i<20.2: Q=passa12c(S,giro12b(Q2,DZ),alza(F_),i-14.2,6.,(-2.,0,5.),kA,kG)
        elif i<I1: Q=alza(qg)
        elif i<R1+6.6:
            k=va12b(i,V1-.6,V1+.6)*(1-va12b(i,R1-.4,R1+.6)); fa=((i-V1)/3.3)%1.; a=50*va12b(i,I1,I1+4)-(50-DZ)*va12b(i,I1+4,V1)-DZ*va12b(i,R1,R1+2)+50*va12b(i,R1+2,R1+6.4)+4*math.sin(2*math.pi*fa)*k; o=math.sin(math.pi*va12b(i,I1+4,V1))+.8*math.sin(math.pi*va12b(i,R1,R1+2)); Q=largo12b(S,giro12b(corre(Q1,W1,k,fa),a,q1-gb*PA12b),.8*o)
        elif i<I2: Q=passa12c(S,giro12b(Q1,50.,q1-q2),giro12b(Q2,DZ),i-R1-6.6,I2-R1-6.6,(-2.,0,4.5),{},kA)
        else:
            k=va12b(i,I2-.4,I2+.8)*(1-va12b(i,R2-.4,R2+.6)); fa=((i-I2)/3.3)%1.; a=DZ+(50-DZ)*va12b(i,R2,R2+2)-50*va12b(i,R2+2,R2+6.4)-4*math.sin(2*math.pi*fa)*k; o=.8*math.sin(math.pi*va12b(i,R2,R2+2)); w=va12b(-ga*PA12b,-.75,-q3-.1); Q=misto12b(corre(giro12b(Q2,0.,ga*PA12b-q1),W2,k,fa),giro12b(Q3,0.,ga*PA12b-q3-.1),w); Q=largo12b(S,giro12b(Q,a),o) if i<71.6 else esce12b(S,giro12b(Q,a),i,71.6,79.2,(-13.,-15.,28.),giro=48.)
        C.dado('sotto',gb,qg); C.dado('sopra',ga,qs); mette12b(S,Q,.7<i<79.1)
    return dict(n=101,anim=anim,camp=12,lastra=48,ricalco=False,mobili=C.oggetti()+D.O+S.O,fuori_no=FN12b,mar=.04)
# ---------------------------------------------------------------- 4. la pinza stringe, e si riapre l'acqua
@ripresa
def d12_stringe():
    C=Cambio12(vecchio=False,nuovo=True); C.leva(90); Z=Pinza12(); D,S=guanto12('right'),guanto12('left'); gz,Tz=pugno12b(D); QL,ML0=leva12b(D,C); pl=punto12b(ML0,(8,-4.75,0))
    TB=tiene12b(S,'tieneB',-1,80,(-70,-75,-80),(.9,-.05,-.45),(.45,0,.89),(-4.6,1.8,-.4),(-24,-8,30),1.6,(2.3,.8,-.8)); TA=tiene12b(S,'tieneA',1,82,(-70,-75,-80),(.9,.0,-.45),(.45,0,.89),(-4.6,1.2,-.4),(-24,-14,30),1.25,(1.5,0.,-1.5),(248,-3.4,2.2))
    K=(8.6,17.6,30.4,39.4); L_=4.6; APZ=6.; st=lambda i,k: va12b(i,K[k],K[k]+L_)
    def pinza(i):
        ap=lambda a,b: APZ*(va12b(i,a,a+.9)-va12b(i,b-1.,b-.1))
        if i<K[1]+L_: e=1-va12b(i,1.,7.2); a=20+45*st(i,0)-60*va12b(i,K[0]+L_+.6,K[1]-1.2)+45*st(i,1); return 'sotto',a,(ap(K[0]+L_,K[1]) if i>K[0]+L_ else APZ*(1-va12b(i,7.3,8.3))),2.6*math.sin(math.pi*va12b(i,K[0]+L_+.3,K[1]-.9))**.7+3.*va12b(e,0,.4),0.,np.array([15.,-20.,21.])*e**1.15
        if i<K[2]: u=va12b(i,K[1]+L_+.5,K[2]-1.); w=math.sin(math.pi*u); return 'sotto',50+15*va12b(u,.1,.75)+10*w**2,ap(K[1]+L_,K[2]),5.*w**.7,7.92*va12b(u,.22,.80),np.array([3.5,0,8.5])*w
        e=va12b(i,K[3]+L_+.8,K[3]+L_+7.4); a=65-45*st(i,2)+60*va12b(i,K[2]+L_+.6,K[3]-1.2)-45*st(i,3); return 'sopra',a,(ap(K[2]+L_,K[3]) if i<K[3]+.1 else APZ*va12b(i,K[3]+L_,K[3]+L_+.9)),2.6*math.sin(math.pi*va12b(i,K[2]+L_+.3,K[3]-.9))**.7+5.*va12b(i,K[3]+L_+.5,K[3]+L_+3.),0.,np.array([17.,-20.,22.])*e**1.3
    IP=K[3]+L_+7.3; IL,FL=IP+8.4,IP+21.; FI=FL+7.
    SC=[(6.4,(1.6,-1.2)),(8.4,(-1.8,1.6)),(K[1]-.2,(1.4,-1.4)),(K[2]-.4,(2.2,1.8)),(K[3]-.2,(-1.6,1.4)),(K[3]+L_+.6,(1.8,-1.6))]
    def anim(f):
        i=f/1.25; gb=GG12b-(st(i,0)+st(i,1))/8; ga=GS12b-(st(i,2)+st(i,3))/8; C.dado('sotto',gb); C.dado('sopra',ga); lv=90*(1-va12b(i,IL,FL)); C.leva(lv); C.corpo('nuovo',None,scossa12b(i,SC))

        vz=1.1<i<IP; [setattr(o,'hide_render',not vz) for o in Z.O]
        if i<IP: q,a,ap,via,su_,en=pinza(i); M=Z.posa(q,a,(gb if q=='sotto' else ga)*PA12b,ap,via,su_,en); mette12b(D,(gz+np.array([0,-6,-4,0]*4+[-3,-6,0,-4,-4],float)*min(1.,ap/APZ),M@Tz,gomp12b(M)),vz)

        else: p=punto12b(C.ML,(8,-4.75,0)); Q=va12c(QL,tra12(*p)@rot12((0,1,0),(lv-90)*.14)@tra12(*-pl),p+OGL12b); Q=entra12b(D,Q,i,IP+.8,IL-.6,(12.,3.,21.),L=(.75,.1,.65),R=8.) if i<IL else esce12b(D,Q,i,FL+.6,FI,(14.,1.,21.),L=(.8,.1,.6),R=8.) if i>FL+.3 else Q; mette12b(D,Q,IP+.9<i<FI-.1)

        Q=vivo12b(TB,i,2.) if i<K[1]+L_+1. else passa12c(S,vivo12b(TB,i,2.),vivo12b(TA,i,2.),i-K[1]-L_-1.,4.4,(0,0,0),dict(R=.6,Z=0.),dict(R=.6,Z=0.)) if i<K[1]+L_+5.4 else vivo12b(TA,i,2.)
        Q=entra12b(S,Q,i,.6,7.2,(-12.,-9.,27.),L=(-1,0,.06),R=5.2,Z=4.) if i<7.4 else esce12b(S,Q,i,K[3]+L_+1.4,K[3]+L_+8.8,(-13.,-13.,30.),L=(-1,0,.06),R=5.2,Z=4.) if i>K[3]+L_+1.3 else Q; mette12b(S,Q,.7<i<K[3]+L_+8.7)
    return dict(n=int((FI+36)*1.25),anim=anim,camp=12,lastra=48,ricalco=False,mobili=C.oggetti()+Z.O+D.O+S.O,fuori_no=FN12b,mar=.04)
