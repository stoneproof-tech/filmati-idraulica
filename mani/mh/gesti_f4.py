# LA VENTOSA DEL WATER (F04), due mani sul manico: la destra in cima, la sinistra sotto (foto di riferimento: guanti gialli, ventosa nel water, bobvila.com «How to use a plunger»).
# cm, secondi; x destra, y alto dal pavimento, z verso chi lavora; la sinistra è allo specchio.
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from prese_f4 import *; from gesti04 import ss,s5,fr_,vet,misto,via_,RX,RY,RZ
PF=pickle.load(open('/home/claude/corso/mani/mh/prese_f4.pkl','rb')); GA,GB_=[(o[2],np.array(o[3],float),vet(o[4])) for o in (PF['alto'],PF['basso'])]
LIVP,LIVG=31.3,23.2                                         # l'acqua: prima (water pieno a metà), dopo (giusta)
T1=dict(ent=.2,sopra=1.7,acq=2.5,toc=3.5,dri=4.3, s_ent=2.3,s_vic=3.95,s_in=4.5,s_pr=4.95, giu0=5.6,giu1=6.7,su0=7.0,su1=7.35, col=8.3,per=.66, rotto=14.2, s_ap=15.2,s_via=15.6,s_fuori=17.0, via0=16.0,via1=17.1,fer=18.6,fuori=20.2,fine=21.6); NCOL=10
def schiaccio(t):
    T=T1; g=.10*ss(fr_(t,T['toc']+.4,T['dri']+.3))
    if t<T['giu0']: return g
    if t<T['col']: a=s5(fr_(t,T['giu0'],T['giu1'])); b=s5(fr_(t,T['su0'],T['su1'])); c=ss(fr_(t,T['su1']+.1,T['su1']+.7)); return .10+.85*a-(.95+.75)*b+.85*c
    k=(t-T['col'])/T['per']
    if k<NCOL: u=k-math.floor(k); a=s5(u/.50); b=s5((u-.53)/.45); s0=.10 if k<1 else -.70; return s0*(1-a)+.95*a-1.65*b
    return -.70+.80*ss(fr_(t,T['col']+NCOL*T['per'],T['col']+NCOL*T['per']+.3))-.10*ss(fr_(t,T['via0'],T['via0']+.3))
def ventosa(t):                                            # -> base, inclinazione verso chi lavora, inclinazione di lato, schiaccio
    T=T1; FU=(np.array([29.,50.,62.]),30.,-20.); SO=(np.array([4.5,45.5,45.]),31.,-17.); AC=(np.array([2.2,31.5,39.0]),32.,-17.); TO=(np.array([.5,25.6,35.5]),31.,-10.); DR=(BF,30.,0.); mi=lambda A,B,u: (A[0]*(1-u)+B[0]*u,A[1]*(1-u)+B[1]*u,A[2]*(1-u)+B[2]*u)
    ST=[(T['ent'],FU),(T['sopra'],SO),(T['acq'],AC),(T['toc'],TO),(T['dri'],DR)]; US=[(T['via0'],DR),(T['via1'],(BF+AXF*13+np.array([1.5,0,0]),30.,-6.)),(T['via1']+.75,(np.array([2.5,45.,45.]),33.,-10.)),(T['fer'],(np.array([2.5,46.,46.]),34.,-10.)),(T['fuori'],FU)]
    L=ST if t<T['via0'] else US
    if t<=L[0][0]: q=L[0][1]
    elif t>=L[-1][0]: q=L[-1][1]
    else:                                                  # passa per i suoi posti senza fermarsi (curva dolce), e si ferma solo in fondo
        from scipy.interpolate import PchipInterpolator; X=np.array([np.r_[w[0],w[1],w[2]] for _,w in L]); q=PchipInterpolator([a for a,_ in L],X)(t); u0,u1=L[0][0],L[1][0]
        if t<u1: e=s5(fr_(t,u0,u1))*.0+fr_(t,u0,u1); e=e*e*(3-2*e)*.5+e*.5
        q=(q[:3],q[3],q[4])
    return np.array(q[0],float),q[1],q[2],schiaccio(t)
def asta(t): b,i,l,g=ventosa(t); K=RZ(l)@RX(i); return K,b,-2.77*g,g
def conA(t,s=1):                                           # la mano sul manico: s=1 destra (in cima), -1 sinistra (allo specchio)
    K,b,dz,_=asta(t); Q=K@RX(30).T; G=GA if s>0 else GB_
    if s<0: S=np.diag([-1.,1,1]); Q=S@Q@S; b=b*np.array([-1.,1,1]); ax=S@K@np.array([0,1.,0])
    else: ax=K@np.array([0,1.,0])
    return Q@G[0],b+Q@(G[1]-BF)+ax*(dz+(SCO if s<0 else 0.)),G[2],0.
TEMPI=dict(V=T1)
SCO=2.6                                                     # la sinistra sta subito sotto la destra
LARGA=np.r_[4,12,14,6, 0,12,14,6, -4,12,14,6, -8,14,14,6, 12,-20,0,6,10, 2,4].astype(float); AXL=AXF*np.array([-1.,1,1])
def sinistra(t):                                           # arriva aperta dal basso, passa il manico, chiude le dita; alla fine apre e torna via
    T=T1
    if T['s_pr']<=t<=T['s_ap']: return conA(t,-1)
    R,W,v,_=conA(t,-1); f=R[:,0]; ap=LARGA*.8+v*.2; D=(R,W-f*1.2+np.array([.5,0,.6]),ap); B=(R,W-f*9.+np.array([1.5,-.5,3.]),ap); A=(RX(-12)@R,W+np.array([15.,-6.,34.]),LARGA*.5+v*.5)
    if t<T['s_vic']: return via_(A,B,fr_(t,T['s_ent'],T['s_vic']),2.)+(0.,)
    if t<T['s_in']: return via_(B,D,fr_(t,T['s_vic']-.12,T['s_in']))+(0.,)
    if t<T['s_pr']: return via_(D,(R,W,v),fr_(t,T['s_in'],T['s_pr']))+(0.,)
    if t<T['s_via']: return via_((R,W,v),D,fr_(t,T['s_ap'],T['s_via']))+(0.,)
    u=fr_(t,T['s_via'],T['s_fuori']); R0,W0_,v0,_=conA(T['s_via'],-1); f=R0[:,0]; D=(R0,W0_-f*1.2+np.array([.5,0,.6]),ap); B=(R0,W0_-f*9.+np.array([1.5,-.5,3.]),ap); A=(RX(-12)@R0,W0_+np.array([15.,-6.,36.]),LARGA*.5+v*.5); w=s5(u/.55); z=s5((u-.35)/.65); X=misto(D,B,w); R_,W_,v_=misto(X,A,z); return R_,W_,v_,0.
def mano_(che,h,t): return conA(t,1) if h==0 else sinistra(t)
def fuori_(che,h,t): return (t<T1['ent']-.02 or t>T1['fuori']+.02) if h==0 else (t<T1['s_ent']-.02 or t>T1['s_fuori']+.02)
if __name__=='__main__':
    M=PresaG(1); M.prepara(); S=np.diag([-1.,1,1]); from scipy.spatial import cKDTree
    R,W,v,_=conA(6.,1); A=M.S@(M.base(PF['alto'][4])@R.T+W); R,W,v,_=conA(6.,-1); B=(M.S@(M.base(PF['basso'][4])@R.T+W))*np.array([-1.,1,1]); d,_=cKDTree(A).query(B); print('distanza fra le due mani (cm):',d.min().round(2))
