# LE PRESE PER IL WATER INTASATO: il manico della ventosa con due mani: una sopra (il palmo sulla cima), una sotto.   python3 prese_f4.py alto|basso  -> /tmp/presef4_X.pkl.  cm: x destra, y alto dal pavimento, z verso chi lavora (il muro è a 0)
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from lavello4 import *; from prese04 import mano
AXF=np.array([0,math.cos(math.radians(30)),math.sin(math.radians(30))]); BF=np.array([0,24.6,34.9]); LF=48.3
MANF=unione(cilindro(1.12,7.,LF-.6,tuple(AXF),tuple(BF)),cilindro(.75,LF-1.,LF,tuple(AXF),tuple(BF)))
def provaf(M,nome,sdf,R,T,p,NU,dita,**k):
    try: co,R1,T1,p1,x=M.risolvi_g(sdf,R,T,vettore(p),NU,dita=dita,giri=k.pop('giri',55),gu=.17,**k)
    except Exception as e: print('no',nome,repr(e)[:90],flush=True); return None
    q=M.controlla(sdf,R1,T1,p1); RT=M.matrici(p1); f=R1@RT[0][M.oss.index('lowerarm01')]@M.fa; print(nome,round(co,2),{a:round(float(v),1) for a,v in q.items()},'W',T1,'f',f,'angolo',round(math.degrees(math.acos(np.clip(f@AXF,-1,1)))),'polso',np.array(p1['polso'])[:2],flush=True); return (co,nome,R1,T1,p1,q)
if __name__=='__main__':
    M=PresaG(1); M.prepara(); O=[]; C=sys.argv[1]
    if C=='alto':
        for gi in (20,45):                                 # il palmo sulla cima, le dita che scendono attorno al manico
            for pe in (0,20):
                a=rot((0,1,0),gi)@np.array([0,0,-1.]); zh=rot((1,0,0),-pe)@AXF; R=mano(a-zh*(a@zh),zh); k=(7.6,.2,-1.9); pu=BF+AXF*LF; T=pu-R@np.array(k); NU=dict(i=(6,46,52,28),m=(0,50,54,30),a=(-6,50,52,30),g=(-12,46,48,28),p=(38,-6,14,18,24)); p=dict(NU); p['conca']=(6,10); p['polso']=(-20.,0.,0.); O.append(provaf(M,f'alto {gi} {pe}',MANF,R,T,p,NU,'pimag',fa=nz(np.array([.45,.12,.85])),kfa=2.5,palmo=1.0,opp=.3,kn=.5,ancora=(k,pu),kan=1.2))
    if C=='basso':
        PC=BF+AXF*33.
        for ya in (30,55):
            for ro in (8,22):                             # ro: di quanto il manico attraversa il palmo di traverso
                x0=rot((0,1,0),ya)@np.array([0,0,-1.]); zh=rot((0,1,0),ya)@np.array([1.,0,0]); x0=nz(x0-AXF*(x0@AXF)); R=mano(x0,zh); R=rot(R[:,2],-ro)@R; k=(8.4,0,-3.0); T=PC-R@np.array((8.6,0,-3.9)); NU=dict(NS); p=dict(AFF); p['conca']=(4,8); p['polso']=(0.,-10.,0.); O.append(provaf(M,f'basso {ya} {ro}',MANF,R,T,p,NU,'pimag',fa=nz(np.array([.55,.15,.82])),kfa=2.5,palmo=.5,opp=.3,kn=.5,ancora=(k,PC),kan=.5))
    O=[o for o in O if o]; O.sort(key=lambda o:o[0]); pickle.dump(O,open(f'/tmp/presef4_{C}.pkl','wb')); print('MEGLIO',[o[1] for o in O[:3]])
