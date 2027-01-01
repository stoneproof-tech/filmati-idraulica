# LA PRESA: tre dita (pollice, indice, medio) sul pomello, trovata con il calcolo. Sistema del pomello: cm, y in alto, zero = la cima del pomello; x a destra, z verso chi guarda.
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from mh import *
from scipy.optimize import least_squares
PROF=np.array([(0,0),(.55,0),(.85,-.25),(.85,-.70),(.45,-1.0),(.40,-2.2),(1.0,-4.4),(1.0,-4.9),(0,-4.9)],float)      # il pomello misurato nella scena (raggio, altezza)
def sdf_pom(P):                                            # distanza dal pomello (cm), con il verso
    r=np.hypot(P[...,0],P[...,2]); q=np.stack([r,P[...,1]],-1); A=PROF[:-1]; B=PROF[1:]; ab=B-A; t=np.clip(((q[...,None,:]-A)*ab).sum(-1)/(ab**2).sum(-1),0,1); c=A+t[...,None]*ab; d=np.linalg.norm(q[...,None,:]-c,axis=-1); k=d.argmin(-1); D=np.take_along_axis(d,k[...,None],-1)[...,0]
    y=P[...,1]; ys=np.interp(-y,-PROF[1:-1,1],PROF[1:-1,0]); ins=(y<0)&(y>-4.9)&(r<ys)
    return np.where(ins,-D,D)
class Presa(Mano):
    def __init__(s,sub=2):
        super().__init__(sub); W=s.S@s.W; s.WS=W; s.falange={k:np.where(W[:,s.i[k][2]]>.55)[0] for k in s.i}; s.dito={k:np.where(W[:,s.i[k]].sum(1)>.6)[0] for k in s.i}; s.pol={}
        for k in s.i:                                      # il centro del polpastrello, a riposo: sotto la terza falange, dalla parte dove si piega
            j=s.i[k][2]; a,b=s.te[j],s.co[j]; d=nz(b-a); p=nz(np.cross(s.ax[k]['piano'],d)); c=a+(b-a)*(.50 if k!='p' else .46); I=s.falange[k]; v=s.R[I]-c; al=v@d; pr=v@p; la=np.linalg.norm(v-np.outer(al,d)-np.outer(pr,p),axis=1); o=(pr>0)&(np.abs(al)<.22)&(la<.22); q=I[o]; s.pol[k]=(q,j,p,d)
        s.palle={}                                         # ogni dito come una fila di palle (centro, raggio, osso): servono a non far passare un dito dentro l'altro
        for k in s.i:
            L=[]
            for n_,j in enumerate(s.i[k]):
                a,b=s.te[j],s.co[j]; l=np.linalg.norm(b-a); d=(b-a)/l; I=np.where(W[:,s.i[k]].sum(1)>.55)[0]; v=s.R[I]-a; al=v@d; rr=np.linalg.norm(v-np.outer(al,d),axis=1)
                for u in ((.35,.62,.9) if n_==0 else (.2,.5,.8)):
                    q=(np.abs(al-u*l)<.16)&(rr<1.7)
                    if q.sum()<6: continue
                    X=s.R[I][q]; c=(X.max(0)+X.min(0))/2; L.append((c,float(np.linalg.norm(X-c-np.outer((X-c)@d,d),axis=1).mean()),j))
            j=s.i[k][2]; I=s.falange[k]; d=nz(s.co[j]-s.te[j]); al=(s.R[I]-s.te[j])@d; q=al>al.max()-1.1; X=s.R[I][q&(al<al.max()-.55)]; c=(X.max(0)+X.min(0))/2; L.append((c,float(np.linalg.norm(X-c-np.outer((X-c)@d,d),axis=1).mean()),j)); s.palle[k]=(np.array([a for a,_,_ in L]),np.array([b for _,b,_ in L]),np.array([c for _,_,c in L]))
    def risolvi(s,R0,t0,x0,forze,nat,cam=None,fa=None,gu=.035,giri=60,verb=0):      # R0,t0: da dove si parte; x0: angoli; nat: angoli naturali; fa: verso dell'avambraccio nella scena (dal polso al gomito)
        K=('p','i','m'); IK=[s.falange[k][::2] for k in K]; SK=[s.S[I] for I in IK]; SP=[s.S[s.pol[k][0]] for k in K]; pal=np.where(s.WS[:,[s.oss.index('wrist')]+[s.oss.index(f'metacarpal{j}') for j in (1,2,3,4)]].sum(1)>.7)[0][::40]; al=np.concatenate([s.dito['a'],s.dito['g']])[::12]; SA=s.S[np.r_[pal,al]]
        Ra=np.radians
        def apri(x): p=dict(i=x[6:10],m=x[10:14],a=x[14:18],g=x[18:22],p=x[22:27],polso=(x[27],x[28],0.),conca=(4,8)); return rotv(x[:3])@R0,t0+x[3:6],p
        def res(x):
            R,t,p=apri(x); RT=s.matrici(p); B=s.base(p,RT); B=B@R.T+t; e=[]; az=[]
            for k,S1,S2 in zip(K,SK,SP):
                P=S1@B; d=sdf_pom(P); e+=list(np.minimum(d-gu,0)[np.argsort(d)[:14]]*9.)      # niente dentro
                m=np.sort(d)[:6].mean(); e.append((m-gu)*14.)                      # ma si tocca
                c=(S2@B).mean(0); r=math.hypot(c[0],c[2]); j=s.pol[k][1]; n=R@RT[0][j]@s.pol[k][2]; ra=np.array([c[0]/r,0,c[2]/r]); e.append((c[1]+.50)*2.2); e.append((r-.85-gu)*3.); az.append(ra); q=n+ra; q=q*np.array([1,.55,1]); e+=list(q*1.3)      # il polpastrello guarda l'asse; può essere un poco inclinato
            e.append((az[0]@nz(az[1]+az[2])+1)*1.6); e.append(max(0,az[1]@az[2]-math.cos(Ra(62)))*4.); e.append(max(0,math.cos(Ra(100))-az[1]@az[2])*2.)
            ce={k:np.einsum('nij,nj->ni',RT[0][J],c)+RT[1][J] for k,(c,_,J) in s.palle.items()}
            for a,b in (('i','m'),('m','a'),('a','g'),('p','i'),('p','m')): v=np.linalg.norm(ce[a][:,None]-ce[b][None],axis=-1)-s.palle[a][1][:,None]-s.palle[b][1][None]-.29; e+=list(np.sort(v.ravel())[:5].clip(max=0)*6.)
            P=SA@B; e+=list(np.minimum(sdf_pom(P)-.5,0)*3.); lo=np.where(np.hypot(P[:,0],P[:,2])>3.6,-1.15,-3.0); e+=list(np.minimum(P[:,1]-lo,0)*3.)      # anulare e mignolo sopra il fondo della vasca
            for k,sg in (('i',(9,16,14,12)),('m',(8,16,14,12)),('a',(9,16,16,14)),('g',(10,16,16,14)),('p',(16,16,16,14,16))): e+=list((np.array(p[k])-np.array(nat[k]))/np.array(sg)*.30)
            for k in 'imag': e.append((p[k][3]-.62*p[k][2]-3)/12*.30); e.append(min(0,p[k][2]-4)/6); e.append(min(0,p[k][3]-0)/5)
            for a,b in (('m','a'),('a','g')): e+=list((np.array(p[a])[1:]-np.array(p[b])[1:])/22*.25)
            e.append(max(0,p['p'][3]-45)/8); e.append(max(0,p['p'][4]-55)/8); e.append(min(0,p['p'][4]+12)/6); e.append(min(0,p['p'][3]+8)/6)
            e+=[(x[27]+8)/22*PP[0],(x[28]-4)/15*.55]
            if cam is not None: c=R.T@nz(cam); e+=[min(0,c[1]-VIS[0])*VIS[2],max(0,c[2]-VIS[1])*VIS[2]]      # chi guarda deve vedere pollice e indice, non il dorso
            if fa is not None: j=s.oss.index('lowerarm01'); f=R@RT[0][j]@s.fa; e+=list((f-fa)*forze)
            return np.array(e)
        z=least_squares(res,x0,x_scale=np.r_[np.full(3,.15),np.full(3,.6),np.full(21,8.),8.,8.],max_nfev=giri,method='trf',loss='linear'); R,t,p=apri(z.x); return z.cost,R,t,p,z.x
PP=[.55]                                                   # quanto conta il polso comodo
VIS=[.62,.45,2.0]                                          # quanto si deve vedere il lato del pollice, quanto poco il dorso, quanto conta
NAT=dict(i=(4,42,34,18),m=(-1,44,38,22),a=(-3,40,34,20),g=(-6,36,30,18),p=(8,-12,0,14,22))
def orient(m,ro,ya):                                       # m: di quanto la mano guarda in giù; ro: di quanto il pollice sta in alto; ya: da che parte
    B=np.array([[0,-1,0],[0,0,1],[-1,0,0]],float); return rot((0,1,0),ya)@rot((1,0,0),-m)@B@rot((1,0,0),ro)
