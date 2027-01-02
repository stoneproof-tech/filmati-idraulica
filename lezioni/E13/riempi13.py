# SI RIEMPIONO LE VASCHE: una è già piena, l'altra si riempie dal rubinetto (più veloce del vero). Stessa telecamera e stessa acqua dell'inizio dei due tappi.  SOLI=… NOME=… python3 giri.py E04 esegui /home/claude/corso/lezioni/E13/riempi13.py
exec(compile(open('/home/claude/corso/lezioni/E04/mani_mh.py').read(),'mani_mh.py','exec'),globals())
NR=100
@ripresa
def e13_riempi():
    B=cucina_piena(extra=(getto,)); cam('A'); [nomina(c,'cestello') for c in B.cesti]; L0,L1=-1.86,-.95; getto_posa.da=0.; st=dict(k=-1)
    for j,c in enumerate(B.cesti): R_,p0=None,None
    H=[ManoVera('right')]; Kb=np.array([[1,0,0],[0,0,-1],[0,1,0]],float)
    for j,c in enumerate(B.cesti):                         # i tappi giù, nello stesso posto dell'inizio dei due tappi
        lato=('right','left')[j]; sp=np.diag([-1.,1,1]) if j else np.eye(3); K_,p=TP.tappo(lato,0.); R_=Kb@(sp@K_@sp)@Kb.T; p0=np.array([(sp@p)[0],-p[2],p[1]])*.1; M4=np.eye(4); M4[:3,:3]=R_; M4[:3,3]=p0-R_@np.array([0,0,.20]); c.matrix_world=Matrix(M4.tolist())
    V=list(B.V.items()); x0=B.becco.x; gal=[q for q in B.S]
    def livello(k): u=min(1.,max(0.,(k-5)/78.)); return L0+(L1-L0)*(1-(1-u)**1.12)
    def passo(k):
        l=livello(k); ap=min(1.,max(0.,(k-1)/5.))*min(1.,max(0.,(86-k)/5.)); f=15.*k/24
        for cx,v in V:
            if cx==0: v.passo(1/24,[(x0-cx,B.becco.y,.16,-5.5*ap*math.cos(f*1.7)),(x0-cx+.08,B.becco.y-.05,.10,3.*ap*math.sin(f*2.9))]) if k>6 else None
            else: v.passo(1/24,[])
    def anim(k):
        k=int(round(k))
        while st['k']<k: st['k']+=1; passo(st['k'])
        l=livello(k); ap=min(1.,max(0.,(k-1)/5.))*min(1.,max(0.,(86-k)/5.))
        for cx,v in V: v.posa(l if cx==0 else L1); v.o.hide_render=bool(cx==0 and k<5)
        for q in gal: q[0].hide_render=bool(q[0].location.x>-1.9 and k<88)      # la schiuma della vasca di destra arriva alla fine
        getto_posa(B,ap,l if k>=5 else B.zf,15.*k/24); bpy.context.view_layer.update()
    return dict(n=NR,anim=anim,camp=8,lastra=36,mobili=lambda f:[v.o for v in B.V.values()]+[B.g]+list(B.sp),mar=.03,fuori_no=('acqua',))
avvolgi_vero(R,'E04'); _s=open('/home/claude/corso/lezioni/E04/tappi_gira.py').read(); _s=_s[_s.index('import time'):].replace("prendi('e04_tappi')","prendi('e13_riempi')").replace("'TAPPI fotogramma'","'RIEMPI fotogramma'"); exec(compile(_s,'gira_r','exec'))
