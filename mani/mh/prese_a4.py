# LE PRESE PER PREPARARE IL WATER (F04): il bordo dell'asciugamano fra pollice e dita; il manico della brocca.   python3 prese_a4.py asciu|brocca -> /tmp/presea4_X.pkl
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from prese_f4 import *
def LEMBO(P): q=np.abs(np.asarray(P)-np.array([0,0,-10.9]))-np.array([11.,.12,11.]); return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-.22
# la brocca: 2 litri. Assi suoi: y in alto, il manico sta a +x, il becco a -x. Base in (0,0,0)
RBR=lambda y: 5.4+.05*y; HBR=17.; MAN=(11.5,7.2,14.6)      # il manico: a che distanza dal centro, da dove a dove
def BROCCA(P): r=np.hypot(P[...,0],P[...,2]); co=np.maximum(r-RBR(np.clip(P[...,1],0,HBR)),np.maximum(-P[...,1],P[...,1]-HBR)); return co
MANICO_B=unione(cilindro(.95,4.6,16.4,(0,1,0),(MAN[0],0,0)),cilindro(.85,5.5,12.5,(1,0,0),(0,16.3,0)),cilindro(.85,5.0,12.5,(1,0,0),(0,4.6,0)))
if __name__=='__main__':
    M=PresaG(1); M.prepara(); O=[]; C=sys.argv[1]
    if C=='asciu':
        for ya in (-10,15):
            for pe in (20,45):
                x0=rot((0,1,0),ya)@rot((1,0,0),-pe)@np.array([0,0,-1.]); zh=rot((0,1,0),ya)@np.array([-1.,0,0]); R=mano(x0,zh); k=(16.0,0.,-3.0); pu=np.array([0,0,-2.6]); T=pu-R@np.array(k); NU=dict(i=(6,48,34,14),m=(2,50,36,16),a=(-2,50,40,18),g=(-6,48,42,20),p=(34,-10,8,10,12)); p=dict(NU); p['conca']=(4,8); p['polso']=(12.,0.,0.)
                O.append(provaf(M,f'asciu {ya} {pe}',LEMBO,R,T,p,NU,'pim',fa=nz(np.array([.30,.45,.84])),kfa=2.,palmo=0.,opp=1.2,kn=.5,ancora=(k,pu),kan=.5))
    if C=='brocca':
        PC=np.array([MAN[0],10.6,0]); G_=unione(MANICO_B,BROCCA)
        for ya in (15,35):
            for ro in (12,28):
                x0=rot((0,1,0),ya)@np.array([0,0,-1.]); zh=np.array([0,1.,0]); R=mano(x0,zh); R=rot(R[:,1],0)@R; k=(8.5,0,-2.4); R=rot((1,0,0),-ro)@R; T=PC-R@np.array((8.7,0,-3.2)); NU=dict(NS); p=dict(AFF); p['conca']=(4,8); p['polso']=(0.,0.,0.)
                O.append(provaf(M,f'brocca {ya} {ro}',G_,R,T,p,NU,'pimag',fa=nz(np.array([.45,.10,.88])),kfa=2.5,palmo=.5,opp=.3,kn=.5,ancora=(k,PC),kan=.5))
    O=[o for o in O if o]; O.sort(key=lambda o:o[0]); pickle.dump(O,open(f'/tmp/presea4_{C}.pkl','wb')); print('MEGLIO',[o[1] for o in O[:3]])
