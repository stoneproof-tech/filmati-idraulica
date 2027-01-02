# LE MANI SOPRA IL LAVABO (E01): A = svitare il tappo, alzarlo, sfilare i capelli; B = premere il tappo, alzare la leva, abbassarla, premere di nuovo. cm, secondi; la sinistra è allo specchio (x cambiata di segno).
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from prese01 import *; from busto13 import ang
PR=pickle.load(open('/home/claude/corso/mani/mh/prese01.pkl','rb')); FPS_=24
ss=lambda u: (lambda u: u*u*(3-2*u))(min(1.,max(0.,u))); s5=lambda u: (lambda u: u**3*(10-15*u+6*u*u))(min(1.,max(0.,u))); fr_=lambda t,a,b: (t-a)/(b-a)
vet=lambda p: np.concatenate([np.array(p[k],float) for k in 'imagp']+[np.array(p.get('conca',(4,8)),float)])
APRI=dict(i=(3,-15,-9,-4),m=(-3,-15,-9,-4),a=(-1,-9,-6,-3),g=(-1,-8,-6,-3),p=(-3,15,0,-3,-6)); DA=np.r_[np.concatenate([np.array(APRI[k],float) for k in 'imagp']),0,0]
def presa(o,dy=(0,0,0)): return o[2],o[3]+np.array(dy,float),vet(o[4])
GT=presa(PR['tappo']); GC=presa(PR['ciuffo'][0]); GP=presa(PR['premi'],(0,.08,0)); GS_=presa(PR['su'],(0,-.16,0)); GG=presa(PR['giu'],(0,.20,0))
RIL=np.r_[6,18,22,10, 0,20,24,12, -5,24,26,14, -9,26,26,14, 22,-8,8,10,14, 4,8].astype(float)      # la mano che viaggia, rilassata
Y_=lambda g: rot((0,1,0),g)
def mesc(A,B,u):                                          # fra due pose (R,W,v)
    return slerpR(A[0],B[0],u),A[1]*(1-u)+B[1]*u,A[2]*(1-u)+B[2]*u
# ---------- A
YM=float(__import__('os').environ.get('YM','24')); AMP=27.; NS=4; TA=dict(entra=.25,giu=1.75,ch=2.05); ST=[]; _t=TA['ch']+.12
for _ in range(NS): ST.append((_t,_t+.62)); _t+=.62+.80
TA.update(su0=ST[-1][1]+.25); TA.update(su=TA['su0']+1.9); TA.update(l_ent=TA['su0']+1.1,l_pr=TA['su']+.75); TA.update(l_ch=TA['l_pr']+.35); TA.update(tira=TA['l_ch']+.15); TA.update(l_via=TA['tira']+2.0); TA.update(r_via0=TA['tira']+1.1); TA.update(r_via=TA['r_via0']+1.7); TA.update(fine=TA['r_via']+.1)
PH=np.array([.5,21.,12.]); AP=np.array([13.,20.,46.]); FAV=nz(np.array([.35,.60,.72])); KH=rot(FAV,float(__import__('os').environ.get('SUP','-72'))); PASSO_=.17      # dove si ferma il tappo alzato; da dove arriva la mano; di quanto si inclina il tappo; quanto sale a ogni giro
def capA(t):                                              # il tappo: angolo, centro, inclinazione
    g=sum(2*AMP*(.25*u+.75*s5(u)) for a,b in ST for u in (min(1.,max(0.,fr_(t,a,b))),)); y=PASSO_*g/360.
    if t<=TA['su0']: return Y_(g),np.array([0,y,0.])
    u=s5(fr_(t,TA['su0'],TA['su'])); w=s5(fr_(t,TA['su0']+.45,TA['su'])); p=np.array([0,y,0.]); q=np.array([PH[0]*w,p[1]+(PH[1]-p[1])*u,PH[2]*w]); K=slerpR(np.eye(3),KH,w)
    if t>TA['r_via0']: r=s5(fr_(t,TA['r_via0'],TA['r_via'])); q=q+np.array([21.*r,-3.*r+3.*math.sin(math.pi*r),38.*r])
    return K@Y_(g),q
def manoA(t):                                             # la destra: R, W, v, aperta
    th=-AMP+YM; q=0.
    if t<TA['giu']+.05:
        u=s5(fr_(t,TA['entra'],TA['entra']+1.15)); v=s5(fr_(t,TA['entra']+.75,TA['giu'])); B=np.array([.8,5.,5.]); p=AP*(1-u)+B*u; p=p*(1-v); p[1]+=2.*math.sin(math.pi*u)*(1-v); K=Y_(th)@slerpR(rot((1,0,0),14.),np.eye(3),max(u*.6,v)); q=1-ss(fr_(t,TA['giu']-.10,TA['ch'])); p[1]+=.7*q; vv=GT[2]+DA*q*(.45+.4*(1-v)); return K@GT[0],K@GT[1]+p,vv,q
    for k,(a,b) in enumerate(ST):
        if t<=b or k==len(ST)-1:
            u=min(1.,max(0.,fr_(t,a,b))); d=2*AMP*(.25*u+.75*s5(u)); q=1-ss(fr_(t,TA['giu']-.10,TA['ch'])); th=-AMP+YM+d; break
        a2=ST[k+1][0]
        if t<a2: w=fr_(t,b,a2); q=min(ss(w/.24),ss((1-w)/.26)); th=AMP+YM-2*AMP*s5((w-.16)/.66); break
    Kc,pc=capA(t); g=math.degrees(math.atan2(Kc[0,2],Kc[0,0])) if t<=TA['su0'] else None; al=.75*q
    if t<=TA['su0']: K=Y_(th); return K@GT[0],K@GT[1]+pc+np.array([0,al,0]),GT[2]+DA*q*.42,q
    Ku,_=capA(TA['su0']); D=Kc@Ku.T; K=D@Y_(AMP+YM); return K@GT[0],K@GT[1]+pc,GT[2],0.
SPEC_=np.diag([-1.,1.,1.])
KYA=lambda: capA(TA['su0'])[0]
def ciocca(Kc,pc,s):                                      # la ciocca: esce dritta dal gambo del tappo, poi pende. s: cm dal tappo. -> centri, orientamenti
    s=np.asarray(s,float); g=np.linspace(0,14.,57); Ku=KYA() if Kc[1,1]<.9999 else Kc; Q=[slerpR(Kc,Ku,ss((x-3.9)/2.6)) for x in g]; T=np.array([q@np.array([0,-1.,0]) for q in Q]); C=np.r_[np.zeros((1,3)),np.cumsum((T[1:]+T[:-1])/2*(g[1]-g[0]),0)]+pc; return np.stack([np.interp(s,g,C[:,k]) for k in range(3)],-1),Q,g
def ciuffoA(t):                                           # i capelli: legati al tappo finché la sinistra non li tira; poi con la sinistra. -> spostamento (cm, sistema vero)
    if t<=TA['tira']: return np.zeros(3)
    a=fr_(t,TA['tira'],TA['l_via']); u=s5(min(1,a*1.9)); v=s5(max(0,(a-.25)/.75)); return np.array([-3.*u-22.*v,-7.*u+9.*v,3.5*u+36.*v])
def manoAs(t):                                            # la sinistra (allo specchio): prende i capelli sotto il tappo fermo in PH
    Kc,pc=capA(min(max(t,TA['su']),TA['r_via0'])); c=ciocca(Kc,pc,7.6)[0]*np.array([-1.,1,1])+np.array([0,6.,0]); R0,W0_,v0=GC; K=Y_(float(__import__('os').environ.get('YS','0'))); qz=np.zeros(3)
    u=s5(fr_(t,TA['l_ent'],TA['l_pr'])); q=1-ss(fr_(t,TA['l_pr']-.05,TA['l_ch'])); A_=np.array([14.,6.,38.]); p=A_*(1-u); p=p+np.array([2.2,0,1.6])*q*(1-.0); v=v0*(1-q)+(v0*.35+RIL*.65)*q
    d=ciuffoA(t)*np.array([-1.,1,1]); return K@R0,K@W0_+c+qz+p+d,v,q
# ---------- B
TB=dict(entra=.2,pr=1.45,giu=1.75,via=2.05,lev=3.45,alza=3.60,alz=4.05,las=4.30,fuori=5.5,rien=8.6,lev2=10.2,abb=10.35,abb1=10.75,las2=10.95,pr2=12.15,pr2g=12.45,via2=12.8,fuori2=14.2,fine=14.3)
AL_=24.                                                   # di quanto si alza la leva (gradi)
def levaB(t): return AL_*(s5(fr_(t,TB['alza'],TB['alz']))-s5(fr_(t,TB['abb'],TB['abb1'])))
def capB(t):                                              # il tappo premuto: 0 = aperto, -.62 = chiuso; mentre si preme scende un po' di più
    a=ss(fr_(t,TB['pr'],TB['giu'])); b=ss(fr_(t,TB['giu'],TB['giu']+.15)); c=ss(fr_(t,TB['pr2'],TB['pr2g'])); d=ss(fr_(t,TB['pr2g'],TB['pr2g']+.18)); return -.80*a+.18*b-.18*c+.80*d
def _lev(G,al,c=LEVA0): K=rot((1,0,0),-al); return K@G[0],K@(G[1]-c)+c,G[2]
def _tra(A,B,u,su=0.,av=0.): R,W,v=mesc(A,B,s5(u)); m=math.sin(math.pi*min(1,max(0,u))); return R,W+np.array([0,su*m,av*m]),v
def manoB(t):
    F=(rot((1,0,0),10)@GP[0],GP[1]+np.array([12.,22.,44.]),RIL); S=(GP[0],GP[1]+np.array([0,3.5,1.5]),GP[2]*.7+RIL*.3); pz=lambda G,y: (G[0],G[1]+np.array([0,y,0]),G[2])
    if t<TB['pr']: a=TB['entra']; m=a+(TB['pr']-a)*.72; return (_tra(F,S,fr_(t,a,m),2.) if t<m else _tra(S,pz(GP,0),fr_(t,m,TB['pr'])))+(0.,)
    if t<TB['giu']+.10: return pz(GP,capB(t))+(0.,)
    Su0=(GS_[0],GS_[1]+np.array([0,-2.2,2.5]),GS_[2]*.8+RIL*.2)
    if t<TB['lev']:
        m=TB['lev']-.38; A=pz(GP,capB(TB['giu']+.10)); return (_tra(A,Su0,fr_(t,TB['giu']+.10,m),3.5,9.) if t<m else _tra(Su0,_lev(GS_,0),fr_(t,m,TB['lev'])))+(0.,)
    if t<TB['las']: return _lev(GS_,levaB(t))+(0.,)
    L=_lev(GS_,AL_); Fu=(L[0],L[1]+np.array([13.,-3.,44.]),RIL)
    if t<TB['rien']: return _tra(L,Fu,fr_(t,TB['las'],TB['fuori']),-1.5)+(0.,)
    Gh=_lev(GG,AL_); F2=(Gh[0],Gh[1]+np.array([12.,-2.,42.]),RIL); Gs=(Gh[0],Gh[1]+np.array([0,3.,2.]),Gh[2]*.75+RIL*.25)
    if t<TB['lev2']: a=TB['rien']; m=TB['lev2']-.40; return (_tra(F2,Gs,fr_(t,a,m),2.) if t<m else _tra(Gs,Gh,fr_(t,m,TB['lev2'])))+(0.,)
    if t<TB['las2']: return _lev(GG,levaB(t))+(0.,)
    A=_lev(GG,0); S2=(GP[0],GP[1]+np.array([0,2.6,1.0]),GP[2])
    if t<TB['pr2']: m=TB['pr2']-.35; return (_tra(A,S2,fr_(t,TB['las2'],m),3.,10.) if t<m else _tra(S2,pz(GP,capB(TB['pr2'])),fr_(t,m,TB['pr2'])))+(0.,)
    if t<TB['via2']: return pz(GP,capB(t))+(0.,)
    return _tra(pz(GP,0.),F,fr_(t,TB['via2'],TB['fuori2']),3.)+(0.,)
TEMPI=dict(A=TA,B=TB); CAPO=np.array([3.,66.,50.])
def fuoriA(h,t): return (t<TA['entra']-.02 or t>TA['r_via']) if h==0 else (t<TA['l_ent']-.02 or t>TA['l_via'])
def fuoriB(h,t): return True if h else (t<TB['entra']-.02 or TB['fuori']<t<TB['rien'] or t>TB['fuori2'])
def mano_(che,h,t): return (manoA(t) if h==0 else manoAs(t)) if che=='A' else (manoB(t) if h==0 else manoAs(TA['l_ent']))
def fuori_(che,h,t): return fuoriA(h,t) if che=='A' else fuoriB(h,t)
if __name__=='__main__':
    print({k:round(v,2) for k,v in TA.items()}); M=PresaG(1); M.prepara()
    for che in 'AB':
        for h in (0,1):
            pr=None; mv=0
            for k in range(int(TEMPI[che]['fine']*24)):
                t=k/24.
                if fuori_(che,h,t): pr=None; continue
                R,W,v,q=mano_(che,h,t)
                if pr is not None: d=np.linalg.norm(W-pr)*24; mv=max(mv,d)
                pr=W
            print(che,'ds'[h],'velocità massima del polso',round(mv),'cm/s')
