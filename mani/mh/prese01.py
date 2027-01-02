# LE ALTRE PRESE DEL LAVABO: premere il tappo con due dita, alzare la leva, sfilare i capelli. -> /tmp/prese01_X.pkl    python3 prese01.py premi|leva|ciuffo
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from lavabo13 import *
LEVA0,LEVA1=np.array([0,25.5,-19.5]),np.array([0,25.1,-11.3])      # la leva del miscelatore: dal perno alla punta (cm)
def leva_sdf(al=0.):                                       # una barra piatta, larga 1,8 e spessa circa 0,8; al: di quanto è alzata (gradi)
    a=LEVA0; b=LEVA0+rot((1,0,0),-al)@(LEVA1-LEVA0) if al else LEVA1; d=nz(b-a); L=np.linalg.norm(b-a); x=np.array([1.,0,0]); n=np.cross(d,x); m=(a+b)/2
    def f(P): v=np.asarray(P,float)-m; q=np.stack([np.abs(v@x)-.62,np.abs(v@n)-.16,np.abs(v@d)-L/2+.25],-1); return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-.25
    return f
def prova(M,nome,sdf,R,T,p,NU,dita,**k):
    try: co,R1,T1,p1,x=M.risolvi_g(sdf,R,T,vettore(p),NU,dita=dita,giri=60,gu=.17,**k)
    except Exception as e: print('no',nome,repr(e)[:90],flush=True); return None
    q=M.controlla(sdf,R1,T1,p1); RT=M.matrici(p1); f=R1@RT[0][M.oss.index('lowerarm01')]@M.fa; P=M.S[M.pelle_]@(M.base(p1)@R1.T+T1); print(nome,round(co,2),{a:round(float(v),1) for a,v in q.items()},'cer',round(float(ceramica(P).min()),2),'W',T1,'dita',R1[:,0],'dorso',R1[:,2],'f',f,'bordo',round(luce_bordo(T1,f),1),'polso',np.array(p1['polso'])[:2],flush=True); return (co,nome,R1,T1,p1,q)
if __name__=='__main__':
    M=PresaG(1); M.prepara(); O=[]; C=sys.argv[1]
    def mano(xh,zh): xh=nz(xh); zh=nz(np.array(zh,float)-xh*(np.array(zh,float)@xh)); return np.c_[xh,np.cross(zh,xh),zh]
    if C=='premi':
        NU=dict(i=(3,38,22,8),m=(-2,36,22,8),a=(-5,62,66,34),g=(-8,66,68,36),p=(26,-14,10,22,30)); p=dict(NU); p['conca']=(4,8); p['polso']=(0.,0.,0.)
        for gi in (-25,-45):
            for lat in (0.,.35):
                R=mano((-lat,math.sin(math.radians(gi)),-math.cos(math.radians(gi))),(0,1.,-.1)); T=np.array([0,.5,0.])-R@np.array([16.5,.8,-4.5]); O.append(prova(M,f'premi {gi} {lat}',TAP,R,T,p,NU,'im',fa=nz(np.array([.3,.75,.7])),kfa=1.5,evita=ceramica,ancora=((16.5,.8,-4.5),(0,.6,0)),kan=1.2))
    if C in('su','giu'):                                    # la leva si alza con due dita da sotto (palmo in su) e si abbassa con due dita da sopra
        SD=leva_sdf(); NU=dict(i=(3,30,24,10),m=(-2,30,24,10),a=(-5,52,56,28),g=(-8,56,58,30),p=(26,-10,8,14,20)); p=dict(NU); p['conca']=(4,8); p['polso']=(0.,0.,0.)
        for ro in ((20,-15) if C=='su' else (0,25)):
            for el in ((5,25) if C=='su' else (-20,-40)):
                e=math.radians(el); zh=rot((0,0,1),-ro)@np.array([0,-1. if C=='su' else 1.,0]); R=mano((-.15 if C=='su' else -.2,math.sin(e),-math.cos(e)),zh); pu=LEVA1+np.array([0,-.42 if C=='su' else .42,-1.2]); k=(16.0,.8,-4.2); T=pu-R@np.array(k); O.append(prova(M,f'{C} {ro} {el}',SD,R,T,p,NU,'im',fa=nz(np.array([.3,-.25,.95]) if C=='su' else np.array([.3,.35,.95])),kfa=1.5,ancora=(k,pu),kan=1.0,kn=.9))
    if C=='ciuffo':                                         # la mano sinistra (allo specchio) chiude le dita attorno ai capelli, sotto il tappo: le dita guardano in giù, il gomito sta più in alto del polso
        CI=cilindro(1.0,-11.,-1.2); NU=AFF; p=dict(NU); p['conca']=(4,8); p['polso']=(0.,0.,0.)
        for ya in (10,35):
            for su in (-25,-45):
                xh=rot((0,1,0),ya)@np.array([0,math.sin(math.radians(su)),-math.cos(math.radians(su))]); zh=rot((0,1,0),ya)@np.array([1.,0,0]); R=mano(xh,zh); T=np.array([0,-6.0,0])-R@np.array([8.6,0,-2.6]); O.append(prova(M,f'ciuffo {ya} {su}',CI,R,T,p,NU,'pimag',fa=nz(np.array([.3,.35,.9])),kfa=1.2,palmo=.4,opp=.5))
    O=[o for o in O if o]; O.sort(key=lambda o:o[0]); pickle.dump(O,open(f'/tmp/prese01_{C}.pkl','wb'))
