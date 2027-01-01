import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from gesti13 import *
th=np.linspace(0,2*np.pi,48,endpoint=False); Y=np.linspace(-48.6,-42,14); T=np.array([(1.96*np.cos(a),y,1.96*np.sin(a)) for a in th for y in Y]); CO=np.array([(r*np.cos(a),y,r*np.sin(a)) for a in th for r,y in ((3.58,-42.),(3.58,-41.),(3.,-42.))])
Zp=np.load('/home/claude/corso/mani/mh/pose13.npz'); M=PresaG(1); L=[]
for k in range(0,2499):
    i,j=tempo(k/2.); I=cop(float(i))[1]; B=sposta(BICV,I); d=float(B(T).min()); r=None
    if 1560<=k<=1660 or 690<=k<=780: P=M.base(ang_(Zp['v'][0][k],Zp['po'][0][k]))@Zp['R'][0][k].T+Zp['W'][0][k]; r=float(TUBO(P).min())
    L.append((k,d,r))
bad=[(k,round(d*10,1)) for k,d,r in L if d<-.02]; print('tazza contro tubo di mezzo',bad[:3],bad[-3:],len(bad)); print('mano contro tubo',[(k,round(r*10,1)) for k,d,r in L if r is not None and r<.1][:20])
