# UNA MANICA GIÀ CALCOLATA, riportata su un'altra posa quasi uguale: ogni punto della stoffa tiene il suo posto rispetto al braccio.   python3 riporta13.py left DA A SORGENTE.npz ESCE.npz "formula della sorgente in k"
import sys,os,math,numpy as np; sys.path.insert(0,'/home/claude/corso/mani/mh'); from tappi import *
LATO,DA,A_,SO,ES,FO=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5],sys.argv[6]; h=0 if LATO=='right' else 1
src=open('/home/claude/corso/lezioni/E13/mani13.py').read(); _nz,_rot,TP=nz,rot,type('T',(),dict(ss=staticmethod(ss))); exec(src[src.index('PETTO='):src.index('def manica_base(')])
Z=np.load('/home/claude/corso/mani/mh/pose13.npz'); P=lambda k: (Z['W'][h][k],Z['E'][h][k],Z['Sp'][h][k],Z['do'][h][k])
S=np.load(SO); I=np.cumsum(S['I'].astype(np.int64),axis=0)%65536; k0=int(S['k0']); ma,mi=S['ma'],S['mi']; V_=lambda k: I[k-k0]/65535.*(ma-mi)+mi+Z['W'][h][k]
def telaio(k): W,E,Sp,do=P(k); f,Q,c,fr=strada3(W,E,Sp,0.,78.,.35); z0=nz(do-f*(do@f)); y0=np.cross(z0,f); fr=np.array(fr); return np.array(c),fr@y0,fr@z0,fr@f
C={}
def locale(k):                                            # dove sta ogni punto, visto dal braccio: quale tratto (con la frazione) e di quanto è staccato
    if k in C: return C[k]
    c,y,z,t=telaio(k); V=V_(k); j=np.empty(len(V),int)
    for a in range(0,len(V),2000): d=((V[a:a+2000,None]-c[None])**2).sum(-1); j[a:a+2000]=d.argmin(1)
    w=V-c[j]; r=(j,(w*y[j]).sum(1),(w*z[j]).sum(1),(w*t[j]).sum(1)); C.clear(); C[k]=r; return r
O=[]
for k in range(DA,A_):
    q=eval(FO,dict(k=k,min=min,max=max,abs=abs)); q0=int(q); c,y,z,t=telaio(k); j,a,b,e=locale(q0); O.append(c[j]+a[:,None]*y[j]+b[:,None]*z[j]+e[:,None]*t[j])
    if k%40==0: print(k,'da',q0,flush=True)
O=np.array(O,np.float32); O=O-np.array([P(k)[0] for k in range(DA,A_)])[:,None].astype(np.float32)
# liscia nel tempo: toglie i piccoli scatti di quando un punto cambia tratto
O[1:-1]=(O[:-2]+2*O[1:-1]+O[2:])/4; mi=O.min((0,1)); ma=O.max((0,1)); J=np.round((O-mi)/(ma-mi)*65535).astype(np.uint16); dI=J.copy(); dI[1:]=J[1:]-J[:-1]; np.savez_compressed(ES,I=dI,mi=mi,ma=ma,F=S['F'],rip=S['rip'],n=S['n'],nt=S['nt'],k0=DA,nf=len(J)); v=np.linalg.norm(np.diff(O,axis=0),axis=-1); print('fatto',J.shape,round(os.path.getsize(ES)/1e6,1),'MB; scatto massimo fra due fotogrammi',round(float(v.max()),2),'cm, medio',round(float(v.mean()),3))
