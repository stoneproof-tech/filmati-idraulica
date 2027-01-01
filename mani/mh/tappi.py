# IL FILMATO DEI DUE TAPPI (ordine del 31/12, sì dell'1/1/2027): dove sta ogni mano in ogni momento. La presa è calcolata UNA volta sola; da quando la mano chiude a quando apre, tappo e mano sono un pezzo solo.
# Misure: cm (x destra, y alto, z verso chi guarda), secondi. Tutto «come mano destra»: la sinistra è allo specchio (x cambiata di segno).
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from braccia import *
import pickle
FPS_=24
T=dict(entra=.35,sopra=1.35,giu=2.25,chiude0=2.20,chiude=2.65,tira=3.00,su=5.10,porta=5.20,posa=7.30,apre0=7.55,apre=7.95,via0=7.75,via=9.00,fine=10.6)
RIT=dict(right=0.,left=.13)                                # la sinistra parte un attimo dopo: nessuno muove le due mani come un soldatino
RG,TG,PG=(lambda o: (o[2],o[3],o[4]))(pickle.load(open('/home/claude/corso/mani/mh/presa.pkl','rb')))
ss=lambda u: (lambda u: u*u*(3-2*u))(min(1.,max(0.,u))); s5=lambda u: (lambda u: u**3*(10-15*u+6*u*u))(min(1.,max(0.,u))); fr_=lambda t,a,b: (t-a)/(b-a)
def slerpR(A,B,u):
    D=A.T@B; c=np.clip((np.trace(D)-1)/2,-1,1); a=math.degrees(math.acos(c))
    if a<1e-4: return A
    w=np.array([D[2,1]-D[1,2],D[0,2]-D[2,0],D[1,0]-D[0,1]]); return A@rot(w,a*u)
def slv(a,b,u): a,b=nz(a),nz(b); w=np.cross(a,b); n=np.linalg.norm(w); return a if n<1e-6 else rot(w,math.degrees(math.atan2(n,a@b))*u)@a
KY=lambda ps,al=0,be=0: rot((1,0,0),al)@rot((0,0,1),be)@rot((0,1,0),ps)
CHI=dict(right=dict(K0=KY(10),Km=KY(-15,15,-12),K1=KY(-8),f0=(.26,.80,.54),fm=(.06,.05,1.),f1=(.05,.22,.97),s0=(-.10,-.05,1.),sm=(-.02,-.10,1.),s1=(-.02,-.12,1.),x=0.),
         left=dict(K0=KY(5),Km=KY(-25,18,-12),K1=KY(-14),f0=(.20,.80,.56),fm=(.0,.05,1.),f1=(-.02,.22,.97),s0=(-.12,-.05,1.),sm=(-.12,-.10,1.),s1=(-.12,-.12,1.),x=39.))
P0=np.array([0.,-17.16,0.]); PM=np.array([0.,11.1,1.8]); P1=np.array([0.,5.01,27.2])
APRI=dict(i=(3,-15,-9,-4),m=(-3,-15,-9,-4),a=(-1,-9,-6,-3),g=(-1,-8,-6,-3),p=(-3,15,0,-3,-6))      # di quanto si aprono le dita per lasciare il pomello
def dita_(q):                                              # q=0 presa, q=1 mano aperta
    p={}
    for k in 'imagp': p[k]=tuple(np.array(PG[k],float)+q*np.array(APRI[k],float))
    p['conca']=PG.get('conca',(4,8)); return p
def dove(lato,t):                                          # -> dizionario: K, pom (cima del pomello, o dove sarebbe), aperta, fa, sp, tieni, acqua
    c=CHI[lato]; t=t-RIT[lato]; X=np.array([c['x'],0,0]); lat=.7*math.sin(t*1.7+(1. if lato=='left' else 0.))*.35
    if t<T['tira']:                                        # arriva: da sotto il quadro, sopra la vasca, giù dritta sul pomello
        A=np.array([5.,9.,64.]); B=np.array([.6,5.5,7.]); u=s5(fr_(t,T['entra'],T['sopra']+.55)); v=s5(fr_(t,T['sopra']-.15,T['giu']))
        pom=A*(1-u)+B*u; pom=pom*(1-v)+P0*v if v>0 else pom; pom[1]+=2.2*math.sin(math.pi*u)*(1-v); kh=ss((pom[1]+17.2)/22.); K=slerpR(c['K0'],slerpR(c['Km'],KY(0,8,-6),.5),kh); q=1-ss(fr_(t,T['chiude0'],T['chiude'])); g=ss(kh*1.02); tieni=False
        fa=slv(c['f0'],c['fm'],g); sp=slv(c['s0'],c['sm'],g)
    elif t<T['porta']:                                     # il tappo si stacca piano, poi sale dritto
        u=fr_(t,T['tira'],T['su']); u=s5(u)*.985+.015*ss(u*6); pom=P0*(1-u)+PM*u; pom[2]=1.8*ss((u-.45)/.55); kh=ss((pom[1]+17.2)/26.); K=slerpR(c['K0'],c['Km'],ss((pom[1]+13.5)/24.)); g=kh; fa=slv(c['f0'],c['fm'],g); sp=slv(c['s0'],c['sm'],g); q=0.; tieni=True
    else:
        u=s5(fr_(t,T['porta'],T['posa']-.15)); w=s5(fr_(t,T['porta']+.75,T['posa'])); pom=np.array([0,PM[1]+(P1[1]-PM[1])*w+1.2*math.sin(math.pi*u)*(1-w),PM[2]+(P1[2]-PM[2])*u]); K=slerpR(c['Km'],c['K1'],s5(fr_(t,T['porta']+.25,T['posa']-.25))); fa=slv(c['fm'],c['f1'],u); sp=slv(c['sm'],c['s1'],u); q=ss(fr_(t,T['apre0'],T['apre'])); tieni=t<T['apre0']
        r=s5(fr_(t,T['via0'],T['via'])); al=ss(fr_(t,T['via0'],T['via0']+.45))
        if r>0 or al>0: pom=pom+np.array([4.*r,5.5*al-3.*r,44.*r]); K=slerpR(K,c['Km'],.5*r)
    if not tieni: hh=pom[1]-(P0[1] if t<T['tira'] else P1[1]); pom=pom+np.array([0,1.*q,0]); q=q*(.5+.35*ss((hh-2.)/5.))      # vicino al pezzo le dita si aprono poco e la mano si alza un poco: così non toccano il cestello
    fuori=t<T['entra']-.05 or t>T['via']+.02
    return dict(K=K,pom=pom+X*1.,aperta=q,fa=nz(fa),sp=nz(sp),tieni=tieni,fuori=fuori)
def tappo(lato,t):                                         # il tappo: fermo nello scarico, poi legato alla mano, poi fermo sul piano. -> K, pom
    d=dove(lato,t); tt=t-RIT[lato]
    if tt<T['tira']: return CHI[lato]['K0'],P0+np.array([CHI[lato]['x'],0,0])
    if tt<T['apre0']: return d['K'],d['pom']
    return CHI[lato]['K1'],P1+np.array([CHI[lato]['x'],0,0])
def braccio(M,lato,t,x0=(0,0)):                            # il polso, il gomito, la spalla. W=polso; E=gomito; S=verso la spalla; do=dorso
    d=dove(lato,t); R=d['K']@RG; fl,de=polso_da(M,R.T@d['fa'],x0); W=d['K']@TG+d['pom']; p=dita_(d['aperta']); p['polso']=(float(fl),float(de),0.); RT=M.matrici(p); j=M.oss.index('lowerarm02'); fv=R@(RT[0][j]@M.fa); d.update(R=R,p=p,W=W,E=W+fv*26.2,S=W+fv*26.2+d['sp']*50.,do=R@(RT[0][j]@np.array([0,0,1.])),polso=(fl,de)); return d
def tempi(): return np.arange(0,T['fine'],1/FPS_)
if __name__=='__main__':
    M=Mano(1); np.set_printoptions(precision=1,suppress=True); BORDO=np.array([20.2,.3])
    for lato in ('right','left'):
        x0=(0,0); pr=None; s=np.array([1. if lato=='right' else -1.,1,1]); mx=0; lb=9
        for t in np.arange(0,T['fine'],1/12):
            d=braccio(M,lato,t,x0); x0=d['polso']; W,E,S=d['W'],d['E'],d['S']
            # quanto passa sopra il bordo della vasca e sopra il piano: asse del braccio meno il suo raggio
            li=9.
            for A,B,ra in ((W,W+(E-W)*.40,lambda q: 3.3+2.0*q),(W+(E-W)*.40,E,lambda q: 4.9),(E,S,lambda q: 5.4)):
                for q in np.linspace(0,1,12):
                    P=A+(B-A)*q
                    if P[2]>20.2: li=min(li,P[1]-.3-ra(q)) if P[2]<33 else li
                    elif P[1]<9: li=min(li,np.hypot(P[2]-20.2,P[1]-.3)-ra(q))
            v=0 if pr is None else np.linalg.norm(W-pr)*12; pr=W; lb=min(lb,li if not d['fuori'] else 9)
            if abs(t*12-round(t*12))<1e-6 and int(round(t*12))%3==0: print(lato,f'{t:5.2f}','aperta',round(d['aperta'],2),'pom',d['pom']*s,'polso',np.array(d['polso']),'W',W*s,'vel',round(v),'cm/s | schermo mano',np.round(schermo((d['pom'])*s)[:2],2),'gomito',np.round(schermo(E*s)[:2],2),'| dal bordo',round(li,1))
        print(lato,'passa più vicino al bordo a',round(lb,1),'cm')
