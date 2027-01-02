# LE PRESE DELLA VENTOSA: il manico (tutta la mano), lo straccio premuto nello scarico (pugno morbido), lo straccio spinto nel troppopieno (punta delle dita).   python3 prese04.py manico|preme|buco  -> /tmp/prese04_X.pkl
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from lavello4 import *
TI_=float(os.environ.get('TI','12')); YM_=float(os.environ.get('YM4','23'))                                                    # a che altezza sta il centro della mano sul manico, con la ventosa appoggiata in fondo
AX_=np.array([0,math.cos(math.radians(TI_)),math.sin(math.radians(TI_))]); B4=np.array([0,-18.5,0]); MAN4=cilindro(1.27,5.,48.,tuple(AX_),tuple(B4)); CM4=B4+AX_*((YM_+18.5)/AX_[1])      # il manico pende un poco verso chi lavora; CM4: il centro della mano sul manico
STR4=ellisse((0,-15.9,0),(4.7,3.0,4.7))                    # lo straccio bagnato appallottolato sopra lo scarico
BUCO4=ellisse((0,-4.3,-14.8),(3.6,1.55,3.4)); SPI4=ellisse((0,-4.2,-18.2),(3.5,1.7,1.6))                # lo straccio piccolo davanti al troppopieno
RUB_=(np.array([-15.7,13.3,-22.8]),np.array([-13.9,23.3,-22.3]),np.array([-14.35,20.6,-22.45])); RUB4=cilindro(.55,0.,float(np.linalg.norm(RUB_[1]-RUB_[0])),tuple(RUB_[1]-RUB_[0]),tuple(RUB_[0]))      # la leva del rubinetto della cucina, chiusa; il posto dove si prende
SPX=np.array([-1.,1,1]); RUS_=[q*SPX for q in RUB_]; RUS4=cilindro(.55,0.,float(np.linalg.norm(RUS_[1]-RUS_[0])),tuple(RUS_[1]-RUS_[0]),tuple(RUS_[0]))
def mano(xh,zh): xh=nz(xh); zh=nz(np.array(zh,float)-xh*(np.array(zh,float)@xh)); return np.c_[xh,np.cross(zh,xh),zh]
def prova(M,nome,sdf,R,T,p,NU,dita,**k):
    try: co,R1,T1,p1,x=M.risolvi_g(sdf,R,T,vettore(p),NU,dita=dita,giri=k.pop('giri',60),gu=.17,evita=acc_d,**k)
    except Exception as e: print('no',nome,repr(e)[:90],flush=True); return None
    q=M.controlla(sdf,R1,T1,p1); RT=M.matrici(p1); f=R1@RT[0][M.oss.index('lowerarm01')]@M.fa; P=M.S[M.pelle_]@(M.base(p1)@R1.T+T1); print(nome,round(co,2),{a:round(float(v),1) for a,v in q.items()},'acc',round(float(acc_d(P).min()),1),'W',T1,'dita',R1[:,0],'dorso',R1[:,2],'f',f,'bordo',round(luce4(T1,f),1),'polso',np.array(p1['polso'])[:2],flush=True); return (co,nome,R1,T1,p1,q)
if __name__=='__main__':
    M=PresaG(1); M.prepara(); O=[]; C=sys.argv[1]
    if C=='manico':
        for ya in eval(os.environ.get('YA','(0,30)')):        # il dorso guarda a destra; quanto la mano è girata attorno al manico
            for inc in eval(os.environ.get('INC','(-25,-45)')):
                xh=rot((0,1,0),ya)@np.array([0,math.sin(math.radians(-inc)),-math.cos(math.radians(inc))]); zh=rot((0,1,0),ya)@np.array([1.,0,0]); R=mano(xh,zh); p=dict(AFF); p['conca']=(4,8); p['polso']=(0.,-10.,0.); T=CM4-R@np.array([8.4,0,-2.7]); NU=dict(NS); O.append(prova(M,f'manico {ya} {inc}',MAN4,R,T,p,NU,'pimag',fa=nz(np.array([.35,-.14,.93])),kfa=float(os.environ.get('KFA','3')),palmo=.8,opp=.3,kn=.7,ancora=((8.4,0,-2.7),CM4),kan=.5))
    if C=='preme':
        for pi in (20,40,60):
            for ro in (0,20):
                zh=np.array([0,1.,0]); xh=np.array([0,0,-1.]); R=rot((1,0,0),-pi)@np.c_[xh,np.cross(zh,xh),zh]@rot((1,0,0),ro); NU=dict(i=(8,34,38,22),m=(1,38,40,24),a=(-6,38,38,22),g=(-13,34,34,20),p=(36,-10,10,14,18)); p=dict(NU); p['conca']=(5,9); p['polso']=(0.,0.,0.); T=np.array([0,-14.5,0])-R@np.array([9.5,0,-3.6]); O.append(prova(M,f'preme {pi} {ro}',STR4,R,T,p,NU,'pimag',fa=nz(np.array([.25,.80,.55])),kfa=2.0,palmo=.35,kn=.6))
    if C=='buco':                                           # lo straccio piccolo fra le dita (sopra) e il pollice (sotto): le punte non arrivano dietro, così si può infilare
        for pi in (30,42):
            for ro in (0,15):
                for di in ('pima','pim'):
                    xh=np.array([0,-math.sin(math.radians(pi)),-math.cos(math.radians(pi))]); zh=rot((0,0,1),-ro)@np.array([0,1.,0]); R=mano(xh,zh); NU=dict(i=(4,38,24,10),m=(0,40,26,11),a=(-5,42,28,12),g=(-10,50,40,20),p=(46,-12,8,10,14)); p=dict(NU); p['conca']=(4,8); p['polso']=(0.,0.,0.); k=(16.6,.3,-5.2); pu=np.array([0,-2.7,-14.6]); T=pu-R@np.array(k); O.append(prova(M,f'buco {pi} {ro} {di}',BUCO4,R,T,p,NU,di,fa=nz(np.array([.25,.38,.90])),kfa=4.,opp=1.2,kn=.9,ancora=(k,pu),kan=1.5,giri=45))
    if C=='spinge':                                         # tre polpastrelli spingono lo straccio dentro il buco: le dita guardano la parete
        for pi in (28,40):
            for ro in (0,20):
                xh=np.array([0,-math.sin(math.radians(pi)),-math.cos(math.radians(pi))]); zh=rot((0,0,1),-ro)@np.array([0,1.,0]); R=mano(xh,zh); NU=dict(i=(4,24,26,14),m=(0,26,28,15),a=(-4,24,28,15),g=(-9,34,36,20),p=(24,-6,10,20,26)); p=dict(NU); p['conca']=(4,8); p['polso']=(0.,0.,0.); T=np.array([0,-4.0,-16.4])-R@np.array([16.6,0.,-3.4]); O.append(prova(M,f'spinge {pi} {ro}',SPI4,R,T,p,NU,'ima',fa=nz(np.array([.25,.38,.90])),kfa=4.,kn=.8,ancora=((16.8,.5,-3.6),(0,-4.0,-16.4)),kan=1.2))
    if C=='rub':                                            # la leva del rubinetto: la mano sinistra (allo specchio) la spinge di lato con due dita quasi dritte; il palmo guarda la leva
        for ya in (10,30):
            for el in (10,28):
                xh=rot((0,1,0),ya)@np.array([0,math.sin(math.radians(el)),-math.cos(math.radians(el))]); zh=rot((0,1,0),ya)@np.array([1.,.1,0]); R=mano(xh,zh); NU=dict(i=(3,18,16,9),m=(-3,44,44,24),a=(-6,54,54,30),g=(-9,56,54,30),p=(34,-10,8,16,22)); p=dict(NU); p['conca']=(4,8); p['polso']=(0.,0.,0.); k=(16.4,2.2,-2.6); pu=RUS_[2]+np.array([.55,0,0]); T=pu-R@np.array(k); O.append(prova(M,f'rub {ya} {el}',RUS4,R,T,p,NU,'i',fa=nz(np.array([.30,.05,.92])),kfa=1.6,kn=.9,ancora=(k,pu),kan=1.0,giri=50))
    O=[o for o in O if o]; O.sort(key=lambda o:o[0]); pickle.dump(O,open(f'/tmp/prese04_{C}.pkl','wb')); print('MEGLIO',[o[1] for o in O[:3]])
