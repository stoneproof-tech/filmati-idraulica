# LA PRESA SU QUALSIASI PEZZO. Il pezzo è una funzione «distanza» (cm, positiva fuori). Si trova come mettere la mano e piegare le dita perché i polpastrelli (e, se serve, il palmo) tocchino, senza entrare, con il braccio che va verso il suo corpo.
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from presa import *
def grad(sdf,P,e=2e-3): G=np.stack([sdf(P+np.eye(3)[k]*e)-sdf(P-np.eye(3)[k]*e) for k in range(3)],-1); return G/(np.linalg.norm(G,axis=-1,keepdims=True)+1e-9)
def cilindro(r,y0=-1e3,y1=1e3,asse=(0,1,0),c=(0,0,0)):     # un cilindro: raggio, da dove a dove lungo l'asse
    a=nz(asse); c=np.array(c,float)
    def f(P): v=np.asarray(P,float)-c; h=v@a; q=np.linalg.norm(v-h[...,None]*a,axis=-1)-r; k=np.maximum(y0-h,h-y1); return np.where((q>0)&(k>0),np.hypot(np.maximum(q,0),np.maximum(k,0)),np.maximum(q,k))
    return f
def giri(PR,y0=None,y1=None):                              # un pezzo tornito: profilo (raggio, altezza) chiuso sull'asse
    PR=np.array(PR,float); A,B=PR[:-1],PR[1:]; ab=B-A; L=(ab**2).sum(-1); ys=PR[:,1]; o=np.argsort(ys)
    def f(P):
        P=np.asarray(P,float); q=np.stack([np.hypot(P[...,0],P[...,2]),P[...,1]],-1); t=np.clip(((q[...,None,:]-A)*ab).sum(-1)/L,0,1); d=np.linalg.norm(q[...,None,:]-A-t[...,None]*ab,axis=-1).min(-1); r=q[...,0]; y=q[...,1]; n=np.zeros(r.shape,int)
        for (x0,y0_),(x1,y1_) in zip(A,B): m=((y0_<=y)&(y<y1_))|((y1_<=y)&(y<y0_)); xs=x0+(y-y0_)*(x1-x0)/(y1_-y0_ if y1_!=y0_ else 1.); n+=m&(r<xs)
        return np.where(n%2==1,-d,d)
    return f
def estruso(PL,z0,z1):                                     # un profilo chiuso (x,y) tirato lungo z
    A=np.array(PL,float); B=np.roll(A,-1,0); ab=B-A; L=(ab**2).sum(-1)
    def f(P):
        P=np.asarray(P,float); q=P[...,:2]; t=np.clip(((q[...,None,:]-A)*ab).sum(-1)/L,0,1); d=np.linalg.norm(q[...,None,:]-A-t[...,None]*ab,axis=-1).min(-1); x,y=q[...,0],q[...,1]; n=np.zeros(x.shape,int)
        for (ax,ay),(bx,by) in zip(A,B):
            if ay==by: continue
            m=((ay<=y)&(y<by))|((by<=y)&(y<ay)); n+=m&(x<ax+(y-ay)*(bx-ax)/(by-ay))
        d=np.where(n%2==1,-d,d); k=np.maximum(z0-P[...,2],P[...,2]-z1); return np.where((d>0)&(k>0),np.hypot(np.maximum(d,0),np.maximum(k,0)),np.maximum(d,k))
    return f
def lastra(p,n,sp): p=np.array(p,float); n=nz(n); return lambda P: np.abs((np.asarray(P,float)-p)@n)-sp/2
def unione(*F): return lambda P: np.minimum.reduce([f(P) for f in F])
def sposta(f,M): Mi=np.linalg.inv(M); return lambda P: f(np.asarray(P,float)@Mi[:3,:3].T+Mi[:3,3])
def LIM(x0):                                               # i limiti delle articolazioni (gradi): oltre, una mano vera non ci va
    lo=np.r_[np.full(3,-1.2),np.full(3,-6.),-6,-15,0,-4, -7,-15,0,-4, -10,-15,0,-4, -17,-15,0,-4, -5,-42,-15,-10,-18, -42,-18,-4]; hi=np.r_[np.full(3,1.2),np.full(3,6.),15,90,104,68, 7,90,104,68, 6,90,104,68, 4,90,104,68, 58,32,45,55,68, 42,20,12]; x0[:]=np.clip(x0,lo+1e-3,hi-1e-3); return lo,hi
def appoggia_palmo(M,sdf,R,t,verso,gu=.12,fin=8.):         # porta la mano contro il pezzo lungo «verso» finché il palmo tocca
    M.prepara(); m=np.where(M.WS[:,[M.oss.index('wrist')]+[M.oss.index(f'metacarpal{j}') for j in (1,2,3,4)]].sum(1)>.6)[0][::11]; P=M.S[m]@M.base(dict(i=(6,5,5,3),m=(1,5,5,3),a=(-4,5,5,3),g=(-10,5,5,3),p=(25,0,10,10,10),conca=(4,8))); v=nz(verso); a,b=0.,fin; t=np.array(t,float)-v*fin/2
    for _ in range(24): c=(a+b)/2; a,b=(c,b) if sdf(P@R.T+t+v*c).min()>gu else (a,c)
    return t+v*a
class PresaG(Presa):
    def prepara(s):
        if hasattr(s,'pelle_'): return
        W=s.WS; i=s.oss.index; s.pelle_=np.where(W[:,i('lowerarm01')]+W[:,i('upperarm02')]<.3)[0][::4]; s.SPE=s.S[s.pelle_]; pal=W[:,[i('wrist')]+[i(f'metacarpal{j}') for j in (1,2,3,4)]].sum(1)>.6; N=np.cross(s.R[s.F[:,1]]-s.R[s.F[:,0]],s.R[s.F[:,2]]-s.R[s.F[:,0]]); nn=np.zeros_like(s.R); [np.add.at(nn,s.F[:,k],N) for k in range(4)]; nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9
        s.palmo_=np.where(pal&(nn[:,2]<-.75)&(s.R[:,0]>3.)&(s.R[:,0]<9.))[0][::25]; s.SPA=s.S[s.palmo_]; s.SPO={k:s.S[s.pol[k][0]] for k in s.i}; s.nn=nn; s.SFA={k:s.S[s.falange[k][::3]] for k in s.i}
    def risolvi_g(s,sdf,R0,t0,x0,nat,dita='pima',palmo=0.,gu=.12,fa=None,kfa=1.5,vis=None,kvis=1.,ancora=None,kan=.5,opp=None,giri=50,pesi=None,libere=.35,evita=None,knat=.30,kn=1.1):
        # dita: quali toccano. palmo: quanto si vuole il palmo appoggiato (0 = no). fa: verso dell'avambraccio, dal polso al gomito. vis: (verso di chi guarda) – si preferisce vedere il lato del pollice. ancora: (punto della mano a riposo, punto del pezzo). opp: il pollice sta dalla parte opposta (peso)
        s.prepara(); Ra=np.radians; pesi=pesi or {}
        def apri(x): return rotv(x[:3])@R0,t0+x[3:6],dict(i=x[6:10],m=x[10:14],a=x[14:18],g=x[18:22],p=x[22:27],polso=(x[27],x[28],0.),conca=(4+x[29],8+1.6*x[29]))
        def res(x):
            R,t,p=apri(x); RT=s.matrici(p); B=s.base(p,RT)@R.T+t; e=[]; P=s.SPE@B; d=sdf(P); q=np.minimum(d-gu,0); e+=list(np.sort(q)[:60]*12.)
            if evita is not None: q=np.minimum(evita(P)-gu-.05,0); e+=list(np.sort(q)[:40]*9.)
            C={};NO={}
            for k in s.i:
                Q=s.SPO[k]@B; c=Q.mean(0); dq=np.sort(sdf(Q)); j=s.pol[k][1]; n=R@RT[0][j]@s.pol[k][2]; C[k]=c; NO[k]=n
                if k in dita: w=pesi.get(k,1.); g=grad(sdf,c[None])[0]; e.append(((dq[:8].mean() if kn>.6 or k=='p' else float(np.sort(sdf(s.SFA[k]@B))[:4].mean()))-gu)*9.*w); e+=list((n+g)*(kn if k!='p' else max(kn,.8))*w)
                elif libere: e.append(max(0,.5-dq[0])*2.)
            if palmo: h=np.sort(np.maximum(sdf(s.SPA@B)-gu,0)); e+=list(h[:max(6,len(h)//3)]*palmo)
            if opp and 'p' in dita: o=nz(sum(NO[k] for k in dita if k!='p')); e.append((NO['p']@o+1)*opp)
            ce={k:np.einsum('nij,nj->ni',RT[0][J],c)+RT[1][J] for k,(c,_,J) in s.palle.items()}
            for a,b in (('i','m'),('m','a'),('a','g'),('p','i'),('p','m'),('p','a')): v=np.linalg.norm(ce[a][:,None]-ce[b][None],axis=-1)-s.palle[a][1][:,None]-s.palle[b][1][None]-.29; e+=list(np.sort(v.ravel())[:5].clip(max=0)*6.)
            for k,sg in (('i',(8,18,18,14)),('m',(7,18,18,14)),('a',(8,18,18,14)),('g',(9,18,18,14)),('p',(16,16,16,14,16))): e+=list((np.array(p[k])-np.array(nat[k]))/np.array(sg)*knat)
            for k in 'imag': e.append((p[k][3]-.62*p[k][2]-3)/12*.30); e.append(min(0,p[k][2]-3)/5); e.append(min(0,p[k][3]+2)/5); e.append(max(0,p[k][1]-88)/5); e.append(max(0,p[k][2]-100)/5); e.append(min(0,p[k][1]+15)/5)
            for a,b in (('i','m'),('m','a'),('a','g')): e+=list((np.array(p[a])[1:]-np.array(p[b])[1:])/22*.22)
            e.append(max(0,p['p'][3]-50)/8); e.append(max(0,p['p'][4]-65)/8); e.append(min(0,p['p'][4]+15)/6); e.append(min(0,p['p'][3]+8)/6); e.append(max(0,p['p'][0]-55)/8); e.append(x[29]/8*.4)
            e+=[x[27]/25*.55,(x[28]-2)/14*.55,max(0,abs(x[27])-38)/5,max(0,abs(x[28])-18)/4]
            if fa is not None: j=s.oss.index('lowerarm01'); f=R@RT[0][j]@s.fa; e+=list((f-nz(fa))*kfa)
            if vis is not None: c=R.T@nz(vis); e+=[min(0,c[1]-.1)*kvis,max(0,-.75-c[2])*kvis]
            if ancora is not None: e+=list((R@np.array(ancora[0],float)+t-np.array(ancora[1],float))*kan)
            return np.array(e)
        z=least_squares(res,x0,x_scale=np.r_[np.full(3,.15),np.full(3,.6),np.full(21,8.),8.,8.,4.],bounds=LIM(x0),max_nfev=giri,method='trf'); R,t,p=apri(z.x); return z.cost,R,t,p,z.x
    def controlla(s,sdf,R,t,p):                            # le misure: mm dal pezzo per ogni dito e per il palmo, e di quanto si entra
        s.prepara(); P=s.S@(s.base(p)@R.T+t); d=sdf(P); o={k:round(float(d[s.dito[k]].min())*10,2) for k in s.i}; o['palmo']=round(float(d[s.palmo_].min())*10,2); m=(s.WS[:,s.oss.index('lowerarm01')]<.3); o['minimo']=round(float(d[m].min())*10,2); ce={}
        RT=s.matrici(p); ce={k:np.einsum('nij,nj->ni',RT[0][J],c)+RT[1][J] for k,(c,_,J) in s.palle.items()}; o['fra le dita']=round(min(float((np.linalg.norm(ce[a][:,None]-ce[b][None],axis=-1)-s.palle[a][1][:,None]-s.palle[b][1][None]).min()) for a,b in (('i','m'),('m','a'),('a','g'),('p','i'),('p','m'),('p','a')))*10,1); return o
AFF=dict(i=(2,50,55,32),m=(0,54,58,34),a=(-2,54,56,34),g=(-5,52,52,32),p=(30,-8,10,15,22))      # mano che avvolge (bottiglia)
def x0_(nat,polso=(0,2),co=0.): return np.r_[np.zeros(6),np.concatenate([np.array(nat[k],float) for k in 'imagp']),polso,co]
def chiudi(M,sdf,R,t,p0,dita='imag',gu=.12,passo=2.,mx=(88,100,62),pollice=True,apre=None):      # le dita si chiudono da sole finché toccano: prima tutta la catena, poi, quando una falange è ferma, solo quelle dopo (come fa una mano vera)
    M.prepara(); p={k:(list(v) if k in M.i else v) for k,v in p0.items()}; WS=M.WS
    if not hasattr(M,'sf_'): M.sf_={k:[np.where(WS[:,M.i[k][j]]>.5)[0][::4] for j in range(3)] for k in M.i}; M.ssf_={k:[M.S[I] for I in M.sf_[k]] for k in M.i}
    def dist(k): RT=M.matrici(p); B=M.base(p,RT)@R.T+t; return [float(sdf(S@B).min()) for S in M.ssf_[k]]
    for k in dita:
        if k=='p': continue
        a=p[k][0]; p[k]=[a,-4.,2.,1.]; fer=[False]*3
        for _ in range(140):
            d=dist(k)
            if d[2]<=gu or (d[1]<=gu and p[k][3]>=mx[2]): break
            if d[0]<=gu: fer[0]=True
            if d[1]<=gu: fer[0]=fer[1]=True
            if not fer[0] and p[k][1]<mx[0]: p[k][1]+=passo; p[k][2]+=passo*.80; p[k][3]+=passo*.45
            elif not fer[1] and p[k][2]<mx[1]: p[k][2]+=passo; p[k][3]+=passo*.5
            elif p[k][3]<mx[2]: p[k][3]+=passo
            else: break
    if pollice and 'p' in dita:
        best=None; q0=list(p['p'])
        for a in (15,25,35,45,52):
            for c_ in (0,12,24):
                for b in range(-34,16,3):
                    for f2 in (4,16,30):
                        p['p']=[a,float(b),c_,f2,f2*1.0+4]; RT=M.matrici(p); B=M.base(p,RT)@R.T+t; d=[float(sdf(S@B).min()) for S in M.ssf_['p']]; Q=M.SPO['p']@B; c=Q.mean(0); n=R@RT[0][M.i['p'][2]]@M.pol['p'][2]; g=grad(sdf,c[None])[0]; dp=float(np.sort(sdf(Q))[:8].mean())
                        ce={h:np.einsum('nij,nj->ni',RT[0][J],cc)+RT[1][J] for h,(cc,_,J) in M.palle.items()}; ur=sum(float(np.minimum(np.linalg.norm(ce['p'][:,None]-ce[h][None],axis=-1)-M.palle['p'][1][:,None]-M.palle[h][1][None]-.29,0).min())**2 for h in 'im')
                        e=(dp-gu)**2*6+8*max(0,gu-min(d))**2+.5*(1+n@g)+ur*6+((a-32)/40)**2*.25+((c_-10)/25)**2*.1+((b+8)/30)**2*.12+((f2-14)/25)**2*.1+(apre(c) if apre else 0)
                        if best is None or e<best[0]: best=(e,list(p['p']))
        p['p']=best[1]
    return {k:(tuple(v) if k in M.i else v) for k,v in p.items()}
def vettore(p,co=0.): return np.r_[np.zeros(6),np.concatenate([np.array(p[k],float) for k in 'imagp']),p.get('polso',(0,2,0))[0],p.get('polso',(0,2,0))[1],co]
