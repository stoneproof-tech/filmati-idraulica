# controllo: in tutta la ripresa la mano (e il guanto) attraversa un pezzo?   python3 attra13.py [DA A]
import sys; from gesti13 import *; np.set_printoptions(precision=1,suppress=True)
def controlla(Z,da=0,a=10**9,M=None,passo=1,parla=True,mani=(0,1)):
    M=M or PresaG(1); hasattr(M,'prepara') and not hasattr(M,'ssf_') and M.prepara(); G=Gesti13(M); out=[]; S_=np.array([-1.,1,1])
    for k in range(da,min(a,len(Z['t'])),passo):
        t=k/2.; i,j=tempo(t); i=float(i); I=cop(i)[1]; B=sposta(BIC,I); O=sposta(ORLO,mat4(np.eye(3),(0,0,bacinella(i))))
        for h in mani:
            R,W,v=Z['R'][h][k],Z['W'][h][k],Z['v'][h][k]; P=M.base(vet(v) if len(v)==27 else ang_(v,Z['po'][h][k]))@R.T+W; Q=P*S_ if h else P
            if Q[:,2].min()>30 and Q[:,1].max()<-60 and False: continue
            d=[float(F(P if (h and sim) else Q).min()) for F,sim in ((B,0),(CORPO,0),(USCd,0),(PESCA,0),(O,1))]; out.append((k,h,*d))
    return np.array(out)
if __name__=='__main__':
    Z=np.load('pose13.npz'); A=controlla(Z,*(int(x) for x in sys.argv[1:3])); N=('tazza','corpo','uscita','tubo','bacinella')
    for h in (0,1):
        a=A[A[:,1]==h]
        for n,c in zip(N,range(2,7)):
            m=a[:,c]<.06; e=np.flatnonzero(np.diff(np.r_[0,m,0])); print(('destra','sinistra')[h],n,[(int(a[x,0]),int(a[y-1,0]),round(float(a[x:y,c].min()*10),1)) for x,y in zip(e[::2],e[1::2])],'mm')
