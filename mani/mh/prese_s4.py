# LE PRESE SULLA SONDA PER GABINETTO (F04): il manico nero (sinistra) e il pomolo della manovella (destra). Il pezzo tondo sta in piedi (asse y), al centro.   python3 prese_s4.py impu|pomo
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from prese_f4 import *
IMPU=cilindro(1.70,-8.,8.); POMO=unione(cilindro(1.50,-3.9,3.9),cilindro(.60,-9.,-3.9))
if __name__=='__main__':
    M=PresaG(1); M.prepara(); O=[]; C=sys.argv[1]; SD,fa,r=(IMPU,(.45,.35,.82),1.7) if C=='impu' else (POMO,(.42,-.16,.89),1.5)
    for ya in (35,60):
        for ro in (5,20):
            x0=rot((0,1,0),ya)@np.array([0,0,-1.]); zh=rot((0,1,0),ya)@np.array([1.,0,0]); R=mano(x0,zh); R=rot(R[:,2],-ro)@R; k=(8.5,0,-2.2-r); T=-R@np.array((8.7,0,-2.9-r)); NU=dict(NS); p=dict(AFF); p['conca']=(4,8); p['polso']=(0.,0.,0.)
            O.append(provaf(M,f'{C} {ya} {ro}',SD,R,T,p,NU,'pimag',fa=nz(np.array(fa)),kfa=2.5,palmo=.6,opp=.3,kn=.5,ancora=(k,np.zeros(3)),kan=.6))
    O=[o for o in O if o]; O.sort(key=lambda o:o[0]); pickle.dump(O,open(f'/tmp/preses4_{C}.pkl','wb')); print('MEGLIO',[o[1] for o in O[:3]])
