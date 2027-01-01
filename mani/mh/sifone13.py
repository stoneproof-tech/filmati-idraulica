# LE PRESE DEL FILMATO DEL SIFONE (cm: x destra, y alto, z verso chi guarda). La mano sinistra si calcola allo specchio (x cambiata di segno).
import sys,pickle; sys.path.insert(0,'/home/claude/corso/mani/mh'); from presa_gen import *; import tappi as TP; from braccia import polso_da
SPALLE,OMERO,AVAMB=37.,33.,26.2
BIC=giri([(0,-41.9),(4.42,-41.9),(4.42,-45.1),(3.52,-45.45),(3.42,-49.),(3.26,-50.),(2.49,-51.),(1.7,-51.6),(0,-51.6)])
CORPO=giri([(0,-32.2),(3.32,-32.2),(3.32,-34.5),(3.46,-34.5),(3.46,-36.),(3.58,-40.5),(3.58,-42.),(0,-42.)])
USC=unione(cilindro(3.0,-20.,-1.,(1,0,0),(0,-36.9,0)),cilindro(3.42,-7.4,-4.2,(1,0,0),(0,-36.9,0)))      # l'uscita: va a destra; per la mano sinistra (specchio) è dalla parte delle x negative
USCd=unione(cilindro(3.0,1.,20.,(1,0,0),(0,-36.9,0)),cilindro(3.42,4.2,7.4,(1,0,0),(0,-36.9,0)))
SOPRA=unione(cilindro(2.7,-33.,-27.,(0,1,0)),cilindro(2.3,0.,40.,(1,0,0),(0,-30.4,0)))                    # la T e il tubo che va a sinistra (specchio: x positive)
SOPRAd=unione(cilindro(2.7,-33.,-27.,(0,1,0)),cilindro(2.3,-40.,0.,(1,0,0),(0,-30.4,0)))
R0=np.array([[0,0,1.],[0,1,0],[-1,0,0]]); AP=dict(i=(7,0,0,0),m=(1,0,0,0),a=(-5,0,0,0),g=(-12,0,0,0),p=(30,0,10,10,10),polso=(0,2,0),conca=(4,8))
NF=dict(i=(8,22,48,36),m=(2,26,54,40),a=(-4,28,50,36),g=(-10,24,46,34),p=(30,0,15,22,20))      # bottiglia tenuta, dalla foto vera: le nocche quasi distese, le dita piegate a metà
def braccio_a(M,R,W,Sp,g=None):                            # il gomito migliore per questa mano: -> gomito, polso (flessione, deviazione), verso
    best=None
    for q in (range(70,186,10) if g is None else (g,)):
        E,d=TP.gomito(W,Sp,q); fa=nz(E-W); a=polso_da(M,R.T@fa,(0,0)); c=(a[0]/38)**2+((a[1]-0)/18)**2+.25*((q-135)/60)**2+max(0,d/(OMERO+AVAMB)-.97)*40+max(0,-66-E[1])**2*.06+max(0,E[0]-21.)**2*.05
        if best is None or c<best[0]: best=(c,E,a,fa,q,d/(OMERO+AVAMB))
    return best
def presa(M,sdf,c,Sp,nat=NF,dz=6.2,ya=range(-20,101,20),evita=None,parla='',verso=None,dita='pimag',palmo=1.,r=6.,giri_=40,inc=0.):
    O=[]
    for a in ya:
        Ry=rot((0,1,0),a)@rot((1,0,0),inc); R=Ry@R0; T0=np.array(c,float)+Ry@np.array([r+3.,0,dz]); T=appoggia_palmo(M,sdf,R,T0,Ry@np.array([-1.,0,0])); b=braccio_a(M,R,T,Sp); p=chiudi(M,sdf,R,T,AP,dita='imagp'); p['polso']=(float(np.clip(b[2][0],-35,35)),float(np.clip(b[2][1],-16,16)),0.)
        co,R1,T1,p1,x=M.risolvi_g(sdf,R,T,vettore(p),nat,dita=dita,palmo=palmo,opp=.6,giri=giri_,evita=evita,fa=b[3],kfa=1.2); b1=braccio_a(M,R1,T1,Sp); q=M.controlla(sdf,R1,T1,p1); e=round(float((evita(M.S@(M.base(p1)@R1.T+T1))).min()),2) if evita else 9; O.append((co+b1[0],a,R1,T1,p1,q,b1,e)); print(parla,a,'costo',round(co,2),'braccio',round(b1[0],2),q,'resto',e,'polso',b1[2],'gomito',b1[1],'W',T1,flush=True)
    O.sort(key=lambda o:o[0]); return O
NS=dict(i=(5,48,72,38),m=(1,56,74,40),a=(-4,60,72,40),g=(-9,56,66,38),p=(36,4,16,26,28))      # il manico sottile dello scovolino, preso con tutta la mano
MANICO=cilindro(.76,-5.,5.)                                # il manico: asse y, metà = zero
CARTA=giri([(0,-5.2),(4.55,-5.2),(4.95,-4.),(4.95,4.),(4.5,5.2),(0,5.2)])      # il tampone di carta attorno al tubo
ORLO=estruso([(16.4,-72.6),(16.8,-72.3),(17.8,-61.65),(18.45,-61.65),(18.6,-61.4),(18.45,-61.1),(17.7,-61.1),(17.5,-61.3),(16.5,-71.9),(16.1,-72.25)],-13.,16.)      # la parete destra della bacinella con il suo orlo
NO=dict(i=(5,24,34,20),m=(1,28,38,22),a=(-4,28,36,22),g=(-9,24,32,20),p=(34,-8,12,22,26))
PAV=lambda P: np.asarray(P)[...,1]+72.6                    # il fondo del mobile
def orlo(M,Sp,zc=(4.,8.),inc=(25,38),parla='orlo',vol=(0.,)):
    O=[]
    for i_ in inc:
        for z in zc:
            for v in vol:
                xh=np.array([0.,-math.sin(math.radians(i_)),-math.cos(math.radians(i_))]); R=rot((0,1,0),v)@np.c_[xh,np.cross((1.,0,0),xh),(1.,0,0)]; T=np.array([18.2,-65.,z-4.])-R@np.array([15.5,0,0]); T=appoggia_palmo(M,ORLO,R,T+[3.5,0,0],(-1.,0,0),fin=7.)+np.array([.9,0,0]); b=braccio_a(M,R,T,Sp); p=chiudi(M,ORLO,R,T,AP,dita='imagp'); p['polso']=(float(np.clip(b[2][0],-35,35)),float(np.clip(b[2][1],-16,16)),0.)
                co,R1,T1,p1,x=M.risolvi_g(ORLO,R,T,vettore(p),NO,dita='pimag',palmo=0.,opp=1.2,giri=40,evita=PAV,fa=b[3],kfa=1.5,knat=.9,kn=.3); b1=braccio_a(M,R1,T1,Sp); q=M.controlla(ORLO,R1,T1,p1); O.append((co+b1[0],(i_,z),R1,T1,p1,q,b1,0)); print(parla,i_,z,'costo',round(co,2),'braccio',round(b1[0],2),q,'polso',b1[2],'gomito',b1[1],'W',T1,{k:np.array(w) for k,w in p1.items() if k in 'pimag'},flush=True)
    O.sort(key=lambda o:o[0]); return O
if __name__=='__main__':
    import os; np.set_printoptions(precision=1,suppress=True); M=PresaG(1); F='/home/claude/corso/mani/mh/prese13.pkl'; G=pickle.load(open(F,'rb')) if os.path.exists(F) else {}; che=sys.argv[1:]
    if 'bic' in che: G['bic']=presa(M,BIC,(0,-46.4,0),np.array([18.5,-41.,58.]),evita=CORPO,parla='bic'); pickle.dump(G,open(F,'wb'))
    if 'corpo' in che: G['corpo']=presa(M,CORPO,(0,-37.6,0),np.array([18.5,-41.,58.]),evita=unione(USC,SOPRA,BIC),parla='corpo'); pickle.dump(G,open(F,'wb'))
    if 'scov' in che: G['scov']=presa(M,MANICO,(0,0,0),np.array([18.5,-41.,58.])-np.array([0,-46,0]),nat=NS,dz=7.4,ya=(20,40),r=1.,parla='scov',palmo=.8); pickle.dump(G,open(F,'wb'))
    if 'carta' in che: G['carta']=presa(M,CARTA,(0,0,0),np.array([18.5,5.,58.]),parla='carta',ya=(0,20,40)); pickle.dump(G,open(F,'wb'))
    if 'orlo' in che: G['orlo']=orlo(M,np.array([18.5,-42.,68.])); pickle.dump(G,open(F,'wb'))
