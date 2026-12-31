

CK_=((.30,-7.7,7.3),(-.95,.80,.42),41.5)
KL0_,KL1_=-1.62,-1.905
def sopra(liv=None,tappi=True):
    B=cucina_piena(cesti=(True,True),bolle=False,extra=(getto,)); luce_cucina_n(); camera(CK_[0],CK_[1],CK_[2],9,(-1.0,1.2,.3))
    for c in B.cesti: nomina(c,'cestello'); c.location=(c.location.x,0,B.zf+.095)
    m,_=mat('frontale_u',c=(.60,.57,.52),r=.45); B.fr=[]
    for x in (-9.0,-4.65,-.30,4.05,8.4): o=scatola('frontale',(x,-2.96,-1.09),(4.32,.16,1.34),m,.02); o['nome']='mobile'; B.fr.append(o)
    for v in B.V.values():
        if liv is None: v.o.hide_render=True
        else: v.posa(liv)
    return B
def k1():
    B=sopra(KL0_); getto_posa.da=None; getto_posa(B,0.,-1.8,0.)
    def anim(f):
        i=f/1.25; u=min(1.,i/46.); l=KL0_+(KL1_-KL0_)*u**1.15
        for v in B.V.values(): v.posa(l); v.o.hide_render=u>=1.
    anim(0); return dict(n=51*PASSO-.2,anim=anim,camp=8,lastra=36,mobili=lambda f:[v.o for v in B.V.values()],mar=.02,fuori_no=('acqua',))
R['e04_k1']=k1
# ---------- la mano apre il rubinetto (presa vera: foto f1, la mano di fianco alla leva)
KT_=dict(entra=6.,prende=26.,tira=32.,aperto=44.,lascia=50.,via=70.,fine=96.)
def k2(solo_acqua=False):
    B=sopra(None); T_=KT_; getto_posa.da=T_['tira']*1.25+4; le=next(o for o in bpy.data.objects if o.name.split('.')[0]=='leva'); L0=le.matrix_world.copy(); C_=Matrix.Translation((-1.57,2.28,1.33)); D=man27('right'); D.H.cuff=5.; MA=Manica(D,D.H.materiali4()[2]); MA.O0=np.array(W0N27)[:3,3]
    p0=np.array([-14.2,20.4,-22.4]); ax=np.array([.137,.989,.041]); sp=np.array([-.10,0,.995]); sp=sp-ax*(sp@ax); sp/=np.linalg.norm(sp)
    S_=np.array([19.,30.,33.]); fu=(np.array([.75,-.65,.1]),.5); _,R0,_=vera('leva_fianco','right'); la=np.cross(ax,sp); la=la if la[0]>0 else -la
    cont=dict(t=(p0+sp*.62,(1.6,.6,1.6),-sp),i=(p0-sp*.60+ax*.3,(1.6,.6,1.6),sp),m=(p0-sp*.75-ax*1.7+la*.3,(.9,.5,.9),sp)); lon=lambda P: np.linalg.norm((P-p0)-np.outer((P-p0)@ax,ax),axis=1)-.5
    g,T,no=appoggia(D,'leva_fianco',R0,cont,None,libera=9.,gira=45.,palmo=lon,giri=[(y,x,0) for y in (-60,-30,0,30) for x in (-35,0,30)],polso=lambda g,T: min(12.,gomiti(D,g,T,S_,fu[0],20,peso=fu[1])[2])); k2.nota=no; fuori=np.array([27.,-16.,50.]); gr=vera('vasca_sx','right')[0]*.6+vera('pizzico_sopra','right')[0]*.4; SP_=lambda j: np.array([31.,14.,72.])+(np.array([21.,27.,40.])-np.array([31.,14.,72.]))*(liscio(fra1(j,T_['entra'],T_['prende']))*(1-liscio(fra1(j,T_['lascia'],T_['via']))))
    def dove(i):
        k=liscio(fra1(i,T_['tira'],T_['aperto'])); X=np.array(W0i27@np.array(C_@Matrix.Rotation(math.radians(21)*k,4,'Y')@C_.inverted())@W0N27); A=(g,X@T)
        if i<T_['prende']: F=T.copy(); F[:3,3]+=fuori; return fra_due(fra1(i,T_['entra'],T_['prende']),(gr,F),A,(4,3,2),.9)
        if i>T_['lascia']: F=(X@T).copy(); F[:3,3]+=fuori; return fra_due(fra1(i,T_['lascia'],T_['via']),A,(gr,F),(3,4,3),.9)
        return A
    N=int(T_['fine'])+1; from scipy.ndimage import gaussian_filter1d as gf; E,po=strada_gomito(D,[(*dove(j),SP_(j)) for j in range(N)],lambda j: fu); E=gf(E,2.2,axis=0,mode='nearest'); k2.polso=po[int(T_['prende'])+2]
    def anim(f):
        i=min(f/1.25,N-1.); k=liscio(fra1(i,T_['tira'],T_['aperto'])); le.matrix_world=C_@Matrix.Rotation(math.radians(21)*k,4,'Y')@C_.inverted()@L0; gg,TT=dove(i); j=int(i); w=i-j; e=E[j]*(1-w)+E[min(N-1,j+1)]*w; D.posa(gg,TT,e); d_,p_=braccio_v(D,gg,TT); MA.posa(p_+(e-p_)/np.linalg.norm(e-p_)*22.4,p_,SP_(i)); hid=bool(i<=T_['entra'] or i>=T_['via']); [setattr(o,'hide_render',hid) for o in D.O]
        getto_posa(B,liscio(fra1(i,T_['tira']+3,T_['aperto']+3)),-1.84,f)
    d=dict(n=N*PASSO-.2,anim=anim,camp=8,lastra=36,mobili=lambda f: D.O+[le,B.g]+list(B.sp),mar=.03,fuori_no=('mano','rubinetto','acqua')); anim(0); GN.metti_nitrile(d,[D.H]); d['banco']=B; return d
R['e04_k2']=k2
def _fk2(nome,a,b):
    def r(): d=k2(); an=d['anim']; mo=d['mobili']; d.update(n=(b-a)*PASSO+.01,anim=lambda f: an(f+a*1.25),mobili=lambda f: mo(f)); d['anim'](0); return d
    r.__name__=nome; R[nome]=r
_fk2('e04_k2a',0,48); _fk2('e04_k2b',48,96)
