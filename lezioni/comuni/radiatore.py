
def quadri_p(P,Q,m,d=0.,nome='taglio',contorno=False):
    V=[];F=[]
    for q in Q: i=len(V); V+=list(q); F.append(tuple(range(i,i+len(q))))
    A=np.array(V,float); o=oggetto(nome,P.molti(A[:,0],A[:,1],np.full(len(A),d)).tolist(),F,m,False); o['nome']=nome
    if not contorno: o['liscio']=1
    return o
def stanzaR(cam,nome='I05',via=(),luce=1.):
    Z=importa(nome,togli=('cas','telo','bacinella','rad.fango','rad.aria'),nomi={'muro':'muro_casa','muro_lato':'muro_casa','pavimento':'pavimento'}); luce_bagno(forza=luce); [Z.mostra(i,False) for i in via if i in Z.P]; cam_cm(*cam); return Z
class RadS:
    L=1.52; H=4.2
    def __init__(s,P,x=0.,y=0.,k=1.,n=8,attacchi=True,nome='rad_t'):
        s.P,s.x,s.y,s.k,s.n=P,x,y,k,n; s.q=lambda Q: [(x+a*k,y+b*k) for a,b in Q]; T=tinta_taglio; m=T('rad1',(.84,.84,.83)); w=s.w=n*s.L/2; s.C={}
        for i in range(n): xc=-w+s.L*(i+.5); polig(P,s.q([(a+xc,b) for a,b in sagoma(-s.H,s.H,s.L/2-.05,.30,6)]),m,.030,nome)
        polig(P,s.q([(-w,s.H-1.05),(w,s.H-1.05),(w,s.H-.15),(-w,s.H-.15)]),m,.028,nome); polig(P,s.q([(-w,-s.H+.15),(w,-s.H+.15),(w,-s.H+1.05),(-w,-s.H+1.05)]),m,.028,nome)
        if attacchi:
            cr=T('ni1',(.66,.68,.70)); y0=s.H-.6; [polig(P,s.q([(w,b-.42),(w+.9,b-.42),(w+.9,b+.42),(w,b+.42)]),cr,.010,nm) for b,nm in ((y0,'valv_t'),(-y0,'det_t'))]; polig(P,s.q([(-w-.55,y0-.30),(-w,y0-.30),(-w,y0+.30),(-w-.55,y0+.30)]),cr,.010,'sfiato_t'); polig(P,s.q([(-w-.95,y0-.12),(-w-.55,y0-.12),(-w-.55,y0+.12),(-w-.95,y0+.12)]),T('ott1',(.80,.58,.20)),.009,'sfiato_t')
    def celle(s,nb=16):
        w,H,C=s.w,s.H,[]; E=np.linspace(-H+.95,H-.95,nb+1)
        for i in range(s.n):
            xc=-w+s.L*(i+.5)
            for a,b in zip(E,E[1:]): C.append((i,((a+b)/2+H)/(2*H),[(xc-.30,a-.01),(xc+.30,a-.01),(xc+.30,b+.01),(xc-.30,b+.01)]))
            for y0,y1 in ((-H+.32,-H+.64),(-H+.64,-H+.96),(H-.96,H-.64),(H-.64,H-.32)): C.append((i,((y0+y1)/2+H)/(2*H),[(max(-w+.12,xc-s.L/2-.01),y0-.01),(min(w-.0,xc+s.L/2+.01),y0-.01),(min(w,xc+s.L/2+.01),y1+.01),(max(-w+.12,xc-s.L/2-.01),y1+.01)]))
        return C
    def stato(s,f,d=.020):
        G={}
        for i,u,Q in s.celle():
            t=f(i,u); c=(.80,.86,.90) if t=='aria' else (.28,.17,.09) if t=='fango' else (.10,.09,.09) if t=='nera' else colore_t(round(max(0,min(1,t))*16)/16.); G.setdefault((c,'aria_t' if t=='aria' else 'fango_r' if t in('fango','nera') else 'acqua'),[]).append(s.q(Q))
        return [quadri_p(s.P,Q,tinta_taglio('rt_%.2f_%.2f_%.2f'%c,c),d,nm) for (c,nm),Q in G.items()]
def cambia(S,j): [setattr(o,'hide_render',i!=j) for i,L in enumerate(S) for o in L]
SCIAMI=[]; SC_F=[0]
class Sciame:
    def __init__(s,P,L,n,r,m,d=-.02,nome='acqua',seme=3,largo=.1):
        L=np.array(L,float); q=np.r_[0,np.cumsum(np.hypot(*(L[1:]-L[:-1]).T))]; s.L,s.S=L,q; rg=np.random.default_rng(seme); s.B=[]; s.reg=None; s.epi=None; SCIAMI.append(s)
        for i in range(n): o=polig(P,cerchio_p(0,0,r*rg.uniform(.75,1.2),10),m,d,nome); s.B.append((o,o.matrix_world.copy(),(i+rg.uniform(-.3,.3))/n,rg.uniform(-largo,largo),rg.uniform(-largo,largo)))
        s.o=[b[0] for b in s.B]
    def posa(s,t,acceso=True,da=0.,a=1.):
        if s.reg is not None: s.reg.append((SC_F[0],float(t),bool(acceso)))
        fino,g_=9.,1.
        for t0,t1,ini,fin,v,dt in s.epi or ():
            if acceso and ini and t0-1e-6<=t<=t1+1e-6: fino=(t-t0)*v+.004
            if not acceso and fin and t1<t<t1+5.5*dt: acceso=True; g_=max(.05,1-(t-t1)/(5.5*dt)); fino=(t1-t0)*v if ini else 9.
        for o,m0,u0,dx,dy in s.B: u=(t+u0)%1; o.hide_render=not(acceso and da<=u<=a and u<=fino); g=u*s.S[-1]; m=Matrix.Translation(v3(float(np.interp(g,s.S,s.L[:,0]))+dx,float(np.interp(g,s.S,s.L[:,1]))+dy,0))@m0; o.matrix_world=m@Matrix.Scale(g_,4) if g_<1 else m
def sciami_avvio(d):
    for s in SCIAMI: s.reg=[]; s.epi=None
    n=int(d['n'])
    for f in range(n): SC_F[0]=f; d['anim'](f)
    for s in SCIAMI:
        R_=sorted({f:(t,on) for f,t,on in s.reg}.items()); s.reg=None
        if len(R_)<3 or any(b[1][0]<a[1][0]-1e-9 for a,b in zip(R_,R_[1:])): continue
        E=[]; run=None
        for f,(t,on) in R_:
            if on: run=[f,t,f,t] if run is None else [run[0],run[1],f,t]
            elif run: E.append(run); run=None
        if run: E.append(run)
        dt=(R_[-1][1][0]-R_[0][1][0])/max(1,R_[-1][0]-R_[0][0])
        if dt<=0: continue
        s.epi=[(ta,tb,fa>R_[0][0],fb<R_[-1][0],max(1.,1/max(1e-3,.45*(tb-ta))) if fb>fa else 99.,dt) for fa,ta,fb,tb in E]
    SC_F[0]=0; d['anim'](0)
