# UNA MANO SU QUALSIASI PEZZO (guanto, polsino, braccio, peli, manica): la stessa mano approvata il 1/1/2027, ma la posizione arriva da fuori (mani/mh/sifone13.py). Si usa dopo mani_mh.py
import presa_gen as PG, sifone13 as S13
def pom_gen(sdf,R,t):                                      # il pezzo visto dalla mano: distanza e verso
    def f(X): Y=np.asarray(X)@R.T+t; D=sdf(Y); G=PG.grad(sdf,Y); return D,G@R
    return f
_th=np.linspace(0,2*math.pi,100,endpoint=False)
PETTO=_nz((-.62,-.30,.72))                                 # dalla spalla verso il petto (come mano destra): la manica non finisce nel vuoto
def strada3(W,E,Sp,su,lung,passo):                         # polso -> gomito -> spalla -> petto, con le curve morbide
    f,g=_nz(E-W),_nz(Sp-E); L1=np.linalg.norm(E-W); L2=np.linalg.norm(Sp-E); Q=np.arange(0,lung,passo); fr=[]; d=[]
    def gira(a,b): an=math.acos(np.clip(a@b,-1,1)); ax=_nz(np.cross(a,b)) if 1e-3<an<math.pi-1e-3 else _nz(np.cross(a,[.3,.5,.8])); return lambda x: _rot(ax,math.degrees(an)*x) if x>1e-6 else np.eye(3)
    r1,r2=gira(f,g),gira(g,PETTO)
    for q in Q: a=TP.ss((su+q-L1+5.)/10.); b=TP.ss((su+q-L1-L2+4.)/9.); M=r2(b)@r1(a); fr.append(M); d.append(M@f)
    ce=[W+f*su]
    for k in range(1,len(Q)): ce.append(ce[-1]+(d[k]+d[k-1])/2*passo)
    return f,Q,np.array(ce),fr
def manica_base(W,E,Sp,do,su=15.4,lung=56.,passo=.36,giu=9.5,nt=100):      # la manica ferma, senza simulazione (per le prove)
    f,Q,ce,fr=strada3(W,E,Sp,su,lung,passo)
    ce=np.array(ce); n=int(round((lung+giu)/passo)); kf=np.minimum(np.round(np.linspace(0,len(Q)-1,n)).astype(int),len(Q)-1); kf[:7]=np.arange(7); rr=np.interp(su+Q,[6,10,14,17,22,26,30,40,60],[4.2,4.35,4.6,4.95,5.4,5.55,5.55,5.7,6.1]); z0=_nz(do-f*(do@f)); y0=np.cross(z0,f)
    V=np.array([ce[k]+np.outer(np.cos(_th)*rr[k],fr[k]@y0)+np.outer(np.sin(_th)*rr[k],fr[k]@z0) for k in kf]); ix=np.arange(n*nt).reshape(n,nt); j2=np.roll(np.arange(nt),-1); F=np.stack([ix[:-1],ix[1:],ix[1:][:,j2],ix[:-1][:,j2]],-1).reshape(-1,4); x=np.arange(n)*passo; rip=np.stack([np.repeat((5*np.cos(_th))[None],n,0),np.repeat(x[:,None],nt,1),np.repeat((5*np.sin(_th))[None],n,0)],-1).reshape(-1,3); return V.reshape(-1,3),F,rip,n,nt
class ManoPezzo(ManoVera):
    def __init__(s,lato): super().__init__(lato); s.st=None
    def metti(s,q,sdf=None,manica=None,seme=None):         # q: R (mano->scena), W (polso), p (angoli, con il polso), E, Sp — per la sinistra tutto allo specchio. sdf: il pezzo che si tocca, nello stesso sistema
        s.togli(); M,G=s.M,s.G; R,W_,p=q['R'],q['W'],q['p']; G.pom=pom_gen(sdf,R,W_) if sdf else None; G.giu=R.T@np.array([0,-1.,0]); G.fl=s.verso(); P,F,rip,qq=G.fai(p,s.seme,contatto=sdf is not None); sp=np.array([-1.,1,1]) if s.sx else np.ones(3); w=lambda X: (np.asarray(X)@R.T+W_)*sp
        def giro_f(F): F=np.asarray(F); return np.array([[i for i in f if i>=0][::-1]+[-1]*int((f<0).sum()) for f in F]) if s.sx else F
        gi,fo,pe,st=s.materiali(); n=len(G.R); pal=np.clip(-GU.normali(G.R,G.F)[:,2]*1.6-.15,0,1); pal=np.r_[pal,np.zeros(len(P)-n)]; g=np.c_[rip[:,2],rip[:,0],rip[:,1]]; S1,F2=s.sudd(F,len(P)); P2=S1@P
        if sdf:
            for _ in range(3): D_,G_=G.pom(P2); P2=P2+np.clip(.002-D_,0,.12)[:,None]*G_
            Pf=GU.fuori(P2,F2,G.pom); dq=Pf-P2; nq=np.linalg.norm(dq,axis=1,keepdims=True); P2=P2+dq*np.minimum(1.,.28/np.maximum(nq,1e-9))      # mai più di 3 mm: se la mano sta ancora arrivando, la gomma non si deforma
        s.P2=w(P2); s.O=[_ogg('mh_guanto',w(P2),giro_f(F2),gi,[('rip_gv','FLOAT_VECTOR',S1@g),('solco_gv','FLOAT',np.zeros(len(P2))),('palmo_gv','FLOAT',S1@pal)])]
        bo,bf=G.bordo_g; br=np.c_[np.tile(rip[G.idx[-1],2],12),np.tile(rip[G.idx[-1],0],12),np.tile(rip[G.idx[-1],1],12)]; s.O.append(_ogg('mh_orlo',w(bo),giro_f(bf),gi,[('rip_gv','FLOAT_VECTOR',br),('solco_gv','FLOAT',np.zeros(len(bo))),('palmo_gv','FLOAT',np.zeros(len(bo)))],sub=1)); de,df=G.dentro; s.O.append(_ogg('mh_fodera',w(de),giro_f(df),fo,sub=1))
        u=M.R@M.fa; f_=[f for f in M.F if u[f].min()>3.0 and u[f].max()<22.5]; us=np.unique(f_); nu=np.full(len(M.R),-1); nu[us]=np.arange(len(us)); rp=np.c_[M.R[us,1],u[us],M.R[us,2]]*.1; an=np.abs(np.arctan2(M.R[us,1],-M.R[us,2]))/math.pi; x_=np.clip((u[us]-13.2)/1.9,0,1); x_=x_*x_*(3-2*x_); fx=G.fr[-1]@G.u0; c_=np.outer(G.PE[us]@fx,fx); ce=(G.PE[us]-c_).mean(0); PB=c_+ce+(G.PE[us]-c_-ce)*(1-.17*x_-.12*np.clip((u[us]-15.)/4.,0,1))[:,None]      # dentro la manica il braccio continua, un poco più sottile: così non si vede finire e non buca la stoffa
        s.O.append(_ogg('mh_braccio',w(PB),giro_f(nu[np.array(f_)]),pe,[('riposo4','FLOAT_VECTOR',rp),('giro4','FLOAT',an)],sub=1)); pv,pf=peli_mh(M,G.PE,G.fr[-1]@G.u0,seme=s.seme); s.O.append(_ogg('mh_peli',w(pv),giro_f(pf),mat_pelo()))
        if sdf: Wd=M.S@M.W; DS=G.pom(G.PE)[0]; D2=G.pom(P2)[0]; s.mis={k:(round(float(DS[Wd[:,M.i[k]].sum(1)>.6].min())*10,2),round(float(D2[(S1@np.r_[G.dita[k],np.zeros(len(P)-n)])>.6].min())*10,2)) for k in 'pimag'}
        if manica is False: return s.O
        fv=R@(G.fr[-1]@G.u0); do=R@(G.RT[0][M.oss.index('lowerarm02')]@np.array([0,0,1.])); V,Fm,rm,nn,nt=manica if manica is not None else manica_base(W_,W_+fv*26.2,q['Sp'],do); NV=GU.normali(V,Fm); rg=np.random.default_rng(s.seme); a_=np.arctan2(rm[:,2],rm[:,0]); x_=rm[:,1]; H=np.zeros(len(V))
        for _ in range(13):
            q_=rg.uniform(11,46); a0=rg.uniform(0,6.28); dl=(a_-a0+math.pi)%(2*math.pi)-math.pi; W_2=math.radians(rg.uniform(45,115)); en=np.where(np.abs(dl)<W_2,np.maximum(0,np.cos(dl/W_2*math.pi/2))**1.2,0); y_=x_-q_-math.tan(math.radians(rg.uniform(-50,50)))*5.*np.sin(dl)*.8; lw=rg.uniform(.45,1.1); H+=rg.uniform(.10,.24)*en*(np.exp(-((y_-lw)/lw)**2)+.7*np.exp(-((y_+lw)/lw)**2)-1.05*np.exp(-(np.abs(y_)/(lw*.36))**1.4))
        V=V+NV*(H*np.clip((x_-10.5)/2.5,0,1))[:,None]*(1 if (NV*(V-V.reshape(nn,nt,3).mean(1).repeat(nt,0))).sum()>0 else -1); o=_ogg('mh_manica',V*sp,giro_f(Fm),st,[('riposo4','FLOAT_VECTOR',rm*.1)],sub=1); so_=o.modifiers.new('sp','SOLIDIFY'); so_.thickness=.011; so_.offset=0.; s.O.append(o); return s.O
