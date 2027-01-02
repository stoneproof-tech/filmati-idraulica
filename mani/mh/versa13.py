# ogni fotogramma (24 al secondo) di chi versa la bacinella nel water: mani, polsi, gomiti, spalle -> posew.npz; e dove sta la bacinella.   python3 versa13.py file.pkl numero
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); import corpo_w as CW; from corpo_w import *; from scipy.interpolate import CubicSpline; from busto13 import M
NW=168
if __name__=='__main__':
    L=pickle.load(open(sys.argv[1],'rb')); c,N,dz,x=L[int(sys.argv[2])]; g=G0+x[:3]*GS; X=x[3:].reshape(n,6)*SC; cs=CubicSpline(TI,X,axis=0); A={k:[[],[]] for k in ('R','W','v','po','E','Sp','do','te')}; B=[]
    for k in range(NW):
        i=k/2.; q=cs(min(i,TI[-1])); H=mani(i,g,O[N],dz); S=spalle(q); M_,a_=dove3(i,*g); B.append(M_)
        for h in (0,1):
            R,W,v=H[h]; v=np.concatenate([np.array(v[k],float) for k in 'imagp']+[np.array(v['conca'],float)]); E,di=gomito3(W,S[h],q[4+h]); a=ang(R.T@nz(E-W),(0,0)); RT=M.matrici(ang_(v,a)); do=R@(RT[0][M.oss.index('lowerarm02')]@np.array([0,0,1.]))
            for nm,w in zip(('R','W','v','po','E','Sp','do','te'),(R,W,v,a,E,S[h],do,di/(OMERO+AVAMB))): A[nm][h].append(w)
    A={k:np.array(w) for k,w in A.items()}; np.savez('/home/claude/corso/mani/mh/posew.npz',t=np.arange(NW)/2.,B=np.array(B),g=g,N=N,dz=np.array(dz),busto=np.array([cs(k/2.)[:4] for k in range(NW)]),**A); d,ax=None,None
    print('presa',N,dz,'bacinella',g); [print('mano',h,'gomito al massimo',round(float(np.linalg.norm(np.diff(A['E'][h],axis=0),axis=1).max()*24)),'cm/s; mano',round(float(np.linalg.norm(np.diff(A['W'][h],axis=0),axis=1).max()*24)),'cm/s; polso da',A['po'][h].min(0).round(),'a',A['po'][h].max(0).round(),'teso',A['te'][h].max().round(2)) for h in (0,1)]
