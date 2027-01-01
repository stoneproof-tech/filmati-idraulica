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
        A=np.array([5.,9.,60.]); B=np.array([.6,5.5,7.]); u=s5(fr_(t,T['entra'],T['sopra']+.55)); v=s5(fr_(t,T['sopra']-.15,T['giu']))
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
# IL CORPO (ordine dell'1/1/2027, 15:17: «le braccia nascono da un corpo»): un busto solo, due spalle a distanza vera, braccio e avambraccio sempre lunghi uguali. Il busto si china per arrivare in fondo alla vasca, poi si raddrizza.
SPALLE,OMERO,AVAMB=37.,33.,26.2; MEZZO=-18.5               # cm: fra una spalla e l'altra; dalla spalla al gomito; dal gomito al polso. MEZZO: dove sta il petto (x), in mezzo alle due vasche
BUSTO=[(0.0, 33.91, 156.32, 143.13, 142.15), (0.6, 37.09, 123.7, 141.82, 152.81), (1.0, 38.42, 102.03, 138.7, 160.42), (1.25, 38.44, 86.51, 133.68, 159.6), (1.5, 34.07, 71.84, 95.66, 159.57), (1.75, 28.38, 62.26, 57.0, 119.61), (2.0, 22.62, 56.25, 18.83, 62.27), (2.25, 14.81, 53.58, 26.82, 22.79), (3.1, 11.96, 52.5, 26.52, 22.79), (3.45, 13.06, 53.63, 27.13, 23.03), (3.8, 13.12, 57.41, 24.94, 23.88), (4.15, 13.75, 63.67, 77.36, 76.9), (4.5, 18.61, 65.88, 131.0, 130.99), (5.0, 26.25, 66.19, 130.87, 149.2), (5.4, 27.13, 64.99, 139.23, 144.41), (6.0, 32.7, 71.48, 140.17, 151.26), (6.6, 37.32, 81.93, 131.57, 133.21), (7.2, 37.09, 85.31, 129.48, 131.08), (7.8, 39.01, 83.17, 131.53, 137.49), (8.2, 43.37, 90.66, 146.3, 132.76), (8.6, 42.49, 113.89, 155.07, 144.96), (9.1, 39.68, 135.41, 155.34, 155.13)]      # secondi, altezza delle spalle, distanza (z), da che parte va il gomito destro e il sinistro (0 = in su, 90 = in fuori, 180 = in giù). Trovato da busto.py
from scipy.interpolate import PchipInterpolator as _P
_B=_P([b[0] for b in BUSTO],np.array([b[1:] for b in BUSTO]))
def spalla(lato,t): y,z,gd,gs=_B(min(max(t,0.),BUSTO[-1][0])); g=gd if lato=='right' else gs; return np.array([MEZZO+SPALLE/2 if lato=='right' else -(MEZZO-SPALLE/2),y,z]),g      # la sinistra è allo specchio: x cambiata di segno
def gomito(W,Sp,g):                                        # due ossa di lunghezza fissa: dove sta il gomito
    v=Sp-W; d=min(np.linalg.norm(v),OMERO+AVAMB-.15); l=nz(v); a=(AVAMB**2-OMERO**2+d*d)/(2*d); h=math.sqrt(max(0.,AVAMB**2-a*a)); su=np.array([0,1.,0]); su=nz(su-l*(su@l)); fu=np.array([1.,0,0]); fu=nz(fu-l*(fu@l)-su*(fu@su)); q=math.radians(g); return W+l*a+h*(math.cos(q)*su+math.sin(q)*fu),np.linalg.norm(v)
def braccio(M,lato,t,x0=(0,0)):                            # il polso, il gomito, la spalla. W=polso; E=gomito; S=verso la spalla; do=dorso
    d=dove(lato,t); R=d['K']@RG; W=d['K']@TG+d['pom']; Sp,g=spalla(lato,t); E,di=gomito(W,Sp,g); fa=nz(E-W); fl,de=polso_da(M,R.T@fa,x0); p=dita_(d['aperta']); p['polso']=(float(fl),float(de),0.); RT=M.matrici(p); j=M.oss.index('lowerarm02'); fv=R@(RT[0][j]@M.fa)
    d.update(R=R,p=p,W=W,E=W+fv*AVAMB,S=E+nz(Sp-E)*50.,Sp=Sp,tende=di/(OMERO+AVAMB),do=R@(RT[0][j]@np.array([0,0,1.])),polso=(fl,de)); return d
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
