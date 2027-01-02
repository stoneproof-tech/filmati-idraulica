# LA VENTOSA (E04), tutta di seguito: la sinistra preme lo straccio nello scarico della vasca di sinistra e lo tiene; la destra spinge l'altro straccio nel troppopieno, poi prende la ventosa, la mette inclinata, la raddrizza, spinge piano, tira forte, dieci colpi, la toglie; alla fine si tolgono gli stracci.
# cm, secondi; x destra, y alto, z verso chi guarda; la sinistra è allo specchio (x cambiata di segno).
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from prese04 import *; from busto13 import ang
PR=pickle.load(open('/home/claude/corso/mani/mh/prese04.pkl','rb')); FPS_=24
ss=lambda u: (lambda u: u*u*(3-2*u))(min(1.,max(0.,u))); s5=lambda u: (lambda u: u**3*(10-15*u+6*u*u))(min(1.,max(0.,u))); fr_=lambda t,a,b: (t-a)/(b-a)
vet=lambda p: np.concatenate([np.array(p[k],float) for k in 'imagp']+[np.array(p.get('conca',(4,8)),float)])
APRI=dict(i=(3,-15,-9,-4),m=(-3,-15,-9,-4),a=(-1,-9,-6,-3),g=(-1,-8,-6,-3),p=(-3,15,0,-3,-6)); DA=np.r_[np.concatenate([np.array(APRI[k],float) for k in 'imagp']),0,0]
presa=lambda o: (o[2],np.array(o[3],float),vet(o[4])); GM,GP,GB,GS=[presa(PR[k]) for k in ('manico','preme','buco','spinge')]; RX=lambda g: rot((1,0,0),g); RY=lambda g: rot((0,1,0),g); RZ=lambda g: rot((0,0,1),g)
RIL=np.r_[6,18,22,10, 0,20,24,12, -5,24,26,14, -9,26,26,14, 22,-8,8,10,14, 4,8].astype(float)
XS=np.array([39.,0,0]); LIV4=-9.5                          # dove sta la vasca di sinistra per la mano sinistra; a che altezza sta l'acqua
TC=dict(l_ent=.3,l_su=1.7,l_toc=2.75,l_pre=3.35, s_ent=3.9,s_vic=5.35,s_in=6.0,s_dep=6.45,s_apre=6.8,p_vic=7.35,p1=7.65,p_ind=7.95,p2=8.25,s_via=8.5,s_fuori=9.8, v_ent=10.3,v_acq=11.7,v_toc=12.5,v_dri=13.4, giu0=14.0,giu1=15.0,su0=15.3,su1=15.62, col=16.6,per=.62, via0=23.6,via1=24.7,v_fuori=26.0, sca0=24.4,sca1=29.8, l_su0=30.2,l_su1=31.4,l_fuori=32.7, sin1=35.6, r_ent=31.8,r_vic=33.2,r_pr=33.6,r_tira=34.1,r_fuori=35.5, fine=35.6)
NCOL=10
def misto(A,B,u): return slerpR(A[0],B[0],u),A[1]*(1-u)+B[1]*u,A[2]*(1-u)+B[2]*u
def via_(A,B,u,su=0.,av=0.): R,W,v=misto(A,B,s5(u)); m=math.sin(math.pi*min(1,max(0,u))); return R,W+np.array([0,su*m,av*m]),v
spo=lambda G,d,K=None: ((G[0] if K is None else K@G[0]),G[1]+np.array(d,float),G[2])
def schiaccio(t):                                          # quanto la gomma è schiacciata (1 = tutta giù, negativo = tirata su)
    T=TC; g=.10*ss(fr_(t,T['v_toc']+.5,T['v_dri']+.2))
    if t<T['giu0']: return g
    if t<T['col']:
        a=s5(fr_(t,T['giu0'],T['giu1'])); b=s5(fr_(t,T['su0'],T['su1'])); c=ss(fr_(t,T['su1']+.1,T['su1']+.7)); return .10+(.92-.10)*a-(.92+.75)*b+(.75+.10)*c
    k=(t-T['col'])/T['per']
    if k<NCOL: u=k-math.floor(k); a=s5(u/.52); b=s5((u-.55)/.43); s0=.10 if k<1 else -.70; return s0*(1-a)+.90*a-(.90+.70)*b
    return -.70+.80*ss(fr_(t,T['col']+NCOL*T['per'],T['col']+NCOL*T['per']+.35))-.60*ss(fr_(t,T['via0'],T['via0']+.25))+.50*ss(fr_(t,T['via0']+.25,T['via0']+.45))
def ventosa(t):                                            # -> base (centro del bordo della coppa), inclinazione del manico (verso chi lavora, di lato), inclinazione della coppa, schiaccio, scorrimento del manico lungo il suo asse
    T=TC; FU=(np.array([27.,8.,46.]),12.,-26.); AC=(np.array([1.5,-6.5,4.]),22.,-20.); TO=(np.array([-1.0,-15.2,1.0]),20.,-22.); DR=(np.array([0,-18.5,0]),12.,0.); SU=(np.array([1.5,-3.5,4.]),20.,-18.); mi=lambda A,B,u: (A[0]*(1-u)+B[0]*u,A[1]*(1-u)+B[1]*u,A[2]*(1-u)+B[2]*u)
    if t<T['v_acq']: u=s5(fr_(t,T['v_ent'],T['v_acq'])); b,i,l=mi(FU,AC,u); b=b+np.array([0,5.*math.sin(math.pi*u),0]); c=1.
    elif t<T['v_toc']: b,i,l=mi(AC,TO,s5(fr_(t,T['v_acq']-.0,T['v_toc']))); c=1.
    elif t<T['via0']: u=s5(fr_(t,T['v_toc'],T['v_dri'])); b,i,l=mi(TO,DR,u); c=1-ss(u*1.02)
    else: u=s5(fr_(t,T['via0']+.2,T['via1'])); b,i,l=mi(DR,SU,u); c=ss(u*2.2); w=s5(fr_(t,T['via1'],T['v_fuori'])); b2,i2,l2=mi(SU,FU,w); b,i,l=(b2+np.array([0,5.*math.sin(math.pi*w),0]),i2,l2) if w>0 else (b,i,l)
    g=schiaccio(t); return b,i,l,i*c,l*c,g,(-2.47*max(0,g)+.54*max(0,-g))
def asta(t): b,i,l,ic,lc,g,dz=ventosa(t); K=RZ(l)@RX(i); return K,b,dz,RZ(lc)@RX(ic),g
def conV(t): K,b,dz,_,_=asta(t); Q=K@RX(12).T; return Q@GM[0],b+Q@(GM[1]-B4)+K@np.array([0,dz+1.7,0]),GM[2]
def manoD(t):                                              # la destra
    T=TC; dep=np.array([0,0,-.15]); FB=(RX(-8)@GB[0],GB[1]+np.array([15.,13.,42.]),GB[2]); VB=spo(GB,(0,2.2,7.)); I=spo(GB,(0,0,2.2)); D=(GB[0],GB[1]+dep,GB[2])
    if t<T['s_vic']: return via_(FB,VB,fr_(t,T['s_ent'],T['s_vic']),2.)+(0.,)
    if t<T['s_in']: return via_(VB,I,fr_(t,T['s_vic'],T['s_in']))+(0.,)
    if t<T['s_dep']: return via_(I,D,fr_(t,T['s_in'],T['s_dep']))+(0.,)
    O=(D[0],D[1]+np.array([0,.9,1.2]),D[2]+DA*.6); S=lambda z,y=0.: spo(GS,(0,y,z))
    if t<T['s_apre']: u=fr_(t,T['s_dep']+.05,T['s_apre']); return via_(D,O,u)+(ss(u),)
    Sv=S(3.4,1.2)
    if t<T['p_vic']: return via_(O,Sv,fr_(t,T['s_apre'],T['p_vic']),1.2,1.5)+(1.,)
    if t<T['p1']: return via_(Sv,S(-.25),fr_(t,T['p_vic'],T['p1']))+(1.,)
    if t<T['p_ind']: return via_(S(-.25),S(2.4,.3),fr_(t,T['p1']+.05,T['p_ind']))+(1.,)
    if t<T['p2']: return via_(S(2.4,.3),S(-.55),fr_(t,T['p_ind'],T['p2']))+(1.,)
    F=(RX(-10)@GS[0],GS[1]+np.array([15.,12.,44.]),RIL)
    if t<(T['s_fuori']+T['v_ent'])/2: return via_(S(-.55),F,fr_(t,T['s_via'],T['s_fuori']),3.)+(1.,)
    if t<(T['v_fuori']+T['r_ent'])/2: return conV(t)+(0.,)
    Df=(D[0],D[1]+np.array([0,.9,1.2]),D[2]+DA*.6); E_=(RX(-10)@GB[0],GB[1]+np.array([15.,13.,44.]),RIL); Vb=(GB[0],GB[1]+np.array([0,2.4,5.]),D[2]+DA*.6)
    if t<T['r_vic']: u=fr_(t,T['r_ent'],T['r_vic']); return (via_(E_,Vb,u/.72,2.) if u<.72 else via_(Vb,Df,(u-.72)/.28))+(1.,)
    if t<T['r_pr']: u=fr_(t,T['r_vic'],T['r_pr']); return via_(Df,D,u)+(1-ss(u),)
    if t<T['r_tira']: return via_(D,(GB[0],GB[1]+np.array([0,1.8,4.5]),GB[2]),fr_(t,T['r_pr']+.1,T['r_tira']))+(0.,)
    return via_((GB[0],GB[1]+np.array([0,1.8,4.5]),GB[2]),(RX(-10)@GB[0],GB[1]+np.array([16.,13.,45.]),GB[2]),fr_(t,T['r_tira'],T['r_fuori']),3.)+(0.,)
def manoS(t):                                              # la sinistra (allo specchio): lo straccio grande
    T=TC; G=spo(GP,XS); A=(RX(22)@GP[0],GP[1]+XS+np.array([9.,23.,48.]),GP[2]); B=(RX(8)@GP[0],GP[1]+XS+np.array([.5,15.5,5.]),GP[2]); C=spo(GP,XS+np.array([0,1.5,0]))
    if t<T['l_su0']-.2:
        if t<T['l_toc']:
            u=s5(fr_(t,T['l_ent'],T['l_su']+.5)); w=s5(fr_(t,T['l_su']-.25,T['l_toc'])); X=misto(A,B,u); R,W,v=misto(X,C,w); return R,W+np.array([0,2.5*math.sin(math.pi*u)*(1-w),0]),v,0.
        u=fr_(t,T['l_toc'],T['l_pre']); R,W,v=misto(C,G,s5(u)); spinta=.10*math.sin((t-T['l_pre'])*1.9)*ss(fr_(t,T['l_pre'],T['l_pre']+1)); return R,W+np.array([0,spinta*.5,0]),v,0.
    u=s5(fr_(t,T['l_su0'],T['l_su1']+.3)); w=s5(fr_(t,T['l_su1']-.1,T['l_fuori'])); X=misto(G,B,u); R,W,v=misto(X,A,w); return R,W+np.array([0,2.5*math.sin(math.pi*w),0]),v,0.
GR_=presa(PR['rub']); TD=dict(ent=.2,toc=1.6,apre=1.85,aperto=2.45,via=2.65,fuori=4.0, ent2=5.6,toc2=7.0,chiu=7.25,chiuso=7.85,via2=8.05,fuori2=9.4,fine=9.5); APE=21.      # LA PROVA: la sinistra spinge la leva del rubinetto con l'indice
def levaD(t): return APE*(s5(fr_(t,TD['apre'],TD['aperto']))-s5(fr_(t,TD['chiu'],TD['chiuso'])))
def manoR(t):
    th=levaD(t); K=RZ(th); G=(K@GR_[0],K@(GR_[1]-RUS_[0])+RUS_[0],GR_[2]); A=(GR_[0],GR_[1]+np.array([3.,-6.,44.]),RIL); B=(GR_[0],GR_[1]+np.array([2.4,-.6,2.5]),GR_[2]*.8+RIL*.2)
    if t<TD['toc']: m=TD['ent']+(TD['toc']-TD['ent'])*.78; return (via_(A,B,fr_(t,TD['ent'],m),2.5) if t<m else via_(B,G,fr_(t,m,TD['toc'])))+(0.,)
    if t<TD['via']: return G+(0.,)
    return via_(G,(G[0],G[1]+np.array([6.,-7.,46.]),RIL),fr_(t,TD['via'],TD['fuori']),3.)+(0.,)
def manoRd(t):                                             # poi la destra la richiude, spingendo dall'altra parte
    Q=RZ(-levaD(t)-2*math.degrees(math.atan2(1.8,10.))); G=(Q@GR_[0],Q@(GR_[1]-RUS_[0])+RUB_[0],GR_[2]); sp=np.array([16.,-3.,44.]); A=(GR_[0],G[1]+sp,RIL); B=(G[0],G[1]+Q@np.array([2.6,0,0])+np.array([0,.4,2.]),GR_[2]*.8+RIL*.2)
    if t<TD['toc2']: m=TD['ent2']+(TD['toc2']-TD['ent2'])*.78; return (via_(A,B,fr_(t,TD['ent2'],m),2.5) if t<m else via_(B,G,fr_(t,m,TD['toc2'])))+(0.,)
    if t<TD['via2']: return G+(0.,)
    return via_(G,(GR_[0],G[1]+sp+np.array([2.,-2.,2.]),RIL),fr_(t,TD['via2'],TD['fuori2']),3.)+(0.,)
TEMPI=dict(C=TC,D=TD)
def mano_(che,h,t): return (manoR(t) if h else manoRd(t)) if che=='D' else manoD(t) if h==0 else manoS(t)
def fuori_(che,h,t):
    T=TC
    if che=='D': return (t<TD['ent']-.02 or t>TD['fuori']) if h else (t<TD['ent2']-.02 or t>TD['fuori2'])
    if h: return t<T['l_ent']-.02 or t>T['l_fuori']
    return t<T['s_ent']-.02 or T['s_fuori']<t<T['v_ent'] or T['v_fuori']<t<T['r_ent'] or t>T['r_fuori']
if __name__=='__main__':
    M=PresaG(1); M.prepara()
    for h in (0,1):
        pr=None; mv=[]; F=acc_d if h==0 else (lambda P: acc_d(np.asarray(P)-XS)); mi=[]
        for k in range(int(TC['fine']*24)):
            t=k/24.
            if fuori_('C',h,t): pr=None; continue
            R,W,v,q=mano_('C',h,t)
            if pr is not None: mv.append((np.linalg.norm(W-pr)*24,t))
            pr=W
            if k%3==0: p=dict(i=v[:4],m=v[4:8],a=v[8:12],g=v[12:16],p=v[16:21],conca=v[21:23],polso=(0,0,0)); P=M.S[M.pelle_]@(M.base(p)@R.T+W); m_=M.S[M.pelle_]@M.base(p); P=P[m_[:,0]>-1.]; mi.append((float(F(P).min()),round(t,2)))
        print('ds'[h],'velocità massima',[round(x,1) for x in max(mv)],'più vicino all acciaio',[(round(a,2),b) for a,b in sorted(mi)[:6]])
