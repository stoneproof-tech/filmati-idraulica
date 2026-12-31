
exec(compile(open('/home/claude/corso/lezioni/F05/riprese.py').read(),'/home/claude/corso/lezioni/F05/riprese.py','exec'),globals())
N9={'tr':'scatola','tr.vaso':'vaso','tr.placca':'placca','tr.canotto':'canotto_wc','tr.acqua':'acqua','tr.motore':'motore','tr.lama':'lama','tr.corpo':'salvietta','tr.microgall':'pressostato','tr.calcare':'calcare','tr.coperchio':'coperchio_tr','tr.vite_1':'vite_tr','tr.vite_2':'vite_tr','tr.vite_3':'vite_tr','tr.vite_4':'vite_tr','tr.mandata':'mandata','tr.colonna':'colonna','tr.manicotto':'manicotto','tr.ritegno':'ritegno','tr.presa':'presa','tr.spina':'spina','tr.cavo':'cavo'}
VITI9=('tr.vite_1','tr.vite_2','tr.vite_3','tr.vite_4')
def bagno_f09(cam=None,vaso=True,taglio=False,coperchio=True,amb=.9):
    Z=importa('F09',togli=('telo','nm')); luce_bagno(amb=amb)
    if not vaso: [Z.mostra(i,False) for i in ('tr.vaso','tr.manicotto','tr.canotto')]
    if not coperchio: [Z.mostra(i,False) for i in ('tr.coperchio',)+VITI9]
    if taglio: taglia_a_meta([o for o in Z.O['tr']]+Z.oggetti('tr.coperchio'),v3(0,0,11.0),(0,-1,0),(.36,.50,.66)); Z.mostra('tr.acqua',False); [Z.mostra(i,False) for i in ('tr.vite_3','tr.vite_4')]
    rin({k:v for k,v in N9.items()})
    if cam: cam_cm(*cam)
    return Z
def rin(d): [o.__setitem__('nome',d[o['nome']]) for o in bpy.data.objects if o.get('nome') in d]
class Cassa9:
    def __init__(s):
        s.m=acqua_tagliata_l('acqua_nera',2.1,(.085,.075,.05),(.42,.38,.30)); s.P=Piano((0,0,11.0),(1,0,0),(0,1,0),(0,0,-1)); s.F=Faccia(s.P,-27,28,0,32,.05,s.m); s.z=s.F.zona([np.array([(-25.0,1.9),(25.0,1.9),(25.0,26),(-25.0,26)])]); s.F.o['nome']='acqua'; V=[s.P(a,10,b) for a,b in ((-25.0,0),(25.0,0),(25.0,8.0),(-25.0,8.0))]; s.o=oggetto('pelo_c',[tuple(v) for v in V],[(0,1,2,3)],s.m,False); s.o['nome']='acqua'
    def livello(s,y,onda=None): s.F.mostra(s.F.livello(s.z,y,onda)); s.o.location=(0,0,(y-10)*K); s.o.hide_render=y<2.1
C9_SEZ=((8,34,92),(0,16.5,8),50,9,(0,16,11)); C9_SU=((26,98,66),(-1,22,11),48,9,(-1,26,11))
@ripresa
def f09_tutto():
    Z=bagno_f09(((104,92,150),(6,34,14),40,10,(4,30,20))); return dict(n=1,anim=lambda f:None,camp=10,lastra=44,mobili=[])
@ripresa
def f09_dentro():
    Z=bagno_f09(C9_SEZ,vaso=False,taglio=True); C=Cassa9(); C.livello(9.0); return dict(n=1,anim=lambda f:None,camp=10,lastra=52,mobili=[])
@ripresa
def f09_prova():
    Z=bagno_f09(C9_SEZ,vaso=False,taglio=True); C=Cassa9(); rg=np.random.default_rng(4)
    def anim(f):
        l=mix(4.0,14.0,sm(fra(f,2,28)))-mix(0,10.6,sm(fra(f,36,86))); on=1 if 34<=f<88 else 0; w=.35*on+.18*(1 if f<30 else 0); C.livello(l,[w*math.sin(i*1.3+f*1.7)*(1.2 if i<14 else .6) for i in range(26)]); Z.muovi('tr.motore',su=(.05*on*math.sin(f*3.3),.04*on*math.cos(f*2.7),0)); Z.muovi('tr.lama',asse=(0,1,0),perno=None,ang=(f-34)*1.9 if on else 0) if False else Z.muovi('tr.lama',giri=((f-34)*.31 if on else (88-34)*.31 if f>=88 else 0),asse=(0,1,0))
    return dict(n=98,anim=anim,camp=8,lastra=40,mobili=[C.F.o,C.o]+Z.oggetti('tr.motore'),mar=.02)
@ripresa
def f09_ronza():
    Z=bagno_f09(((-2,20,58),(-6,10,9),54,8,(-6,8,11)),vaso=False,taglio=True); C=Cassa9(); C.livello(16.0); Z.mostra('tr.corpo'); N_=20
    def anim(f): a=2*math.pi*f/N_; Z.muovi('tr.motore',su=(.12*math.sin(a*3),.05*math.sin(a*5),0)); C.livello(16.0,[.10*math.sin(i*1.9+a*2) for i in range(26)])
    return dict(n=N_,anim=anim,camp=8,lastra=40,mobili=[C.F.o,C.o]+Z.oggetti('tr.motore'),mar=.02)
@ripresa
def f09_spina():
    Z=bagno_f09(((-22,62,72),(-50,36,2),50,8,(-55,41,2)))
    def anim(f): s=sm(fra(f,3,30)); Z.muovi('tr.spina',su=(6*max(0,s-.4),-14*max(0,s-.35),11*s))
    return dict(n=36,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('tr.spina'),mar=.03)
@ripresa
def f09_viti():
    Z=bagno_f09(C9_SU); A_,c=attrezzo('cacciavite_croce'); L=[('tr.vite_4',14.0,17.0,2),('tr.vite_3',-23.0,17.0,36)]
    def anim(f):
        for n_,x,z,t0 in L:
            g=min(1,max(0,fra(f,t0+8,t0+24))); s=sm(fra(f,t0+26,t0+33)); Z.muovi(n_,giri=4*g,lungo=1.2*g,su=(3*s,7*s,5*s)); Z.mostra(n_,s<.98)
            if t0<=f<t0+34: e=sm(fra(f,t0,t0+8)); u=sm(fra(f,t0+25,t0+33)); c.matrix_basis=W0@Matrix.Translation((x,29.7+1.2*g+11*(1-e)+11*u,z))@Matrix.Rotation(g*4*2*math.pi,4,'Y')
    return dict(n=70,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.cacciavite_croce')+Z.oggetti('tr.vite_3','tr.vite_4'),mar=.03)
@ripresa
def f09_coperchio():
    Z=bagno_f09(C9_SU); [Z.mostra(i,False) for i in VITI9]
    def anim(f): s=sm(fra(f,3,34)); Z.muovi('tr.coperchio',su=(34*max(0,s-.35),22*s,-2*s))
    return dict(n=40,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('tr.coperchio'),mar=.03)
@ripresa
def f09_aspira():
    Z=bagno_f09(C9_SU,coperchio=False); A_,c=attrezzo('aspiraliquidi'); [setattr(o,'hide_render',True) for o in A_.oggetti('a.aspiraliquidi') if o.name=='a_aspiraliquidi']
    def anim(f): e=sm(fra(f,2,16)); u=sm(fra(f,58,70)); q=1-e+u; c.matrix_basis=W0@Matrix.Translation((5.8+1.0*math.sin(f*.2)*e+5*q,-3.0+36*q,16.4))@Matrix.Rotation(math.radians(88),4,'Y')@Matrix.Rotation(math.radians(-12),4,'X'); Z.muovi('tr.acqua',su=(0,-6.8*sm(fra(f,18,56)),0))
    return dict(n=74,anim=anim,camp=8,lastra=44,mobili=[o for o in A_.oggetti('a.aspiraliquidi') if not o.hide_render]+Z.oggetti('tr.acqua'),mar=.03)
@ripresa
def f09_motore():
    Z=bagno_f09(((34,96,92),(-3,30,11),46,9,(-4,30,11)),coperchio=False); Z.muovi('tr.acqua',su=(0,-6.8,0)); Z.mostra('tr.corpo')
    def anim(f): s=sm(fra(f,3,42)); Z.muovi('tr.motore',su=(3*s,34*s,3*s))
    return dict(n=48,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('tr.motore'),mar=.03)
def banco9(cam,rag=True):
    luce_stanza('apartment',330,.75,[('finestra',(-9,-5,11),(0,0,.6),(6,6),1300,(1,.985,.96)),('riempi',(9,-9,8),(0,0,.6),(6,6),380,(.97,.98,1)),('dietro',(0,9,7),(0,0,.6),(8,2),420,(1,.97,.93))]); banco5(); Z=importa('F09',solo=('tr.motore','tr.corpo','tr.lama')); Z.libera('tr.motore'); Z.mostra('tr.corpo',rag); B=Matrix.Translation((4,7.4,0))@Matrix.Rotation(math.radians(90),4,'Z')@Matrix.Translation((6,-14,-11))@Z.MW['tr.motore']; Z.metti('tr.motore',B); rin(N9); cam_cm(*cam); return Z
@ripresa
def f09_salvietta():
    Z=banco9(((34,34,52),(8,6,0),54,8,(12,7,1))); A_,c=attrezzo('pappagallo'); Z.libera('tr.corpo'); B0=(W0.inverted()@Z.P['tr.motore'].matrix_basis)@Z.MW['tr.motore'].inverted()@Z.MW['tr.corpo']
    def anim(f): e=sm(fra(f,2,14)); s=sm(fra(f,18,48)); q=1-e; Z.metti('tr.corpo',Matrix.Translation((14*s,3*s-2.5*s*s,7*s))@Matrix.Translation((12.4,7.4,0))@Matrix.Rotation(-1.4*s,4,'X')@Matrix.Diagonal((1+.5*s,1-.25*s,1-.25*s,1))@Matrix.Translation((-12.4,-7.4,0))@B0); c.matrix_basis=W0@Matrix.Translation((14.6+14*s+16*q,9.0+3*s-2.5*s*s+6*q,3.4+7*s+6*q))@Matrix.Rotation(math.radians(200),4,'Y')@Matrix.Rotation(math.radians(24),4,'Z')
    return dict(n=54,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.pappagallo')+Z.oggetti('tr.corpo'),mar=.03)
@ripresa
def f09_lama():
    Z=banco9(((34,34,52),(8,6,0),54,8,(12,7,1)),False)
    def anim(f): t=fra(min(40,max(3,f)),3,40); Z.muovi('tr.lama',giri=1.6*(1-(1-t)**2),asse=(0,1,0))
    return dict(n=46,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('tr.lama'),mar=.03)
@ripresa
def f09_calcare():
    Z=bagno_f09(((22,30,62),(13,12,9),58,8,(14,10,11)),vaso=False,taglio=True,coperchio=False); C=Cassa9(); C.m2=1; K_=Croste([(14+3.4*math.cos(a),y,11+3.3*math.sin(a)) for a,y in zip(np.random.default_rng(3).uniform(0,6.28,190),np.random.default_rng(4).uniform(3.2,11.5,190))],(.14,.42),6); A_,c=attrezzo('flacone')
    def anim(f): e=sm(fra(f,2,14)); u=sm(fra(f,40,52)); l=2.6+7.4*sm(fra(f,16,42)); C.livello(l,[.08*math.sin(i+f) for i in range(26)] if 14<f<44 else None); c.matrix_basis=W0@Matrix.Translation((2+12*(1-e)+12*u,24+14*(1-e)+14*u,12))@Matrix.Rotation(math.radians(20*(e-u)),4,'Z'); K_.metti(1-sm(fra(f,34,78)))
    return dict(n=84,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.flacone')+[C.F.o,C.o]+K_.oggetti,mar=.02)
@ripresa
def f09_ritegno():
    Z=bagno_f09(((58,58,60),(22,36,9),52,8,(22.6,36,11)))
    def anim(f): a=sm(fra(f,3,18)); b=sm(fra(f,21,36)); s=sm(fra(f,37,60)); Z.muovi('tr.mandata',su=(0,10.5*a,0)); Z.muovi('tr.ritegno',su=(5*max(0,s-.25),10.5*a-12.4*b+3.5*s,15*s))
    return dict(n=64,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('tr.ritegno','tr.mandata'),bordo=(.12,.80,.0,1),mar=.03)
# ---------- la valvola di ritegno tagliata: il battente si apre con l'acqua che sale, e si chiude con quella che vorrebbe tornare ----------
def sez_ritegno(cam=((0,8.6,60),(0,8.6,0),104,11,(0,9,0))):
    from types import SimpleNamespace; S=SimpleNamespace(); luce_stanza('apartment',330,.95,[('finestra',(-9,-9,12),(0,0,.9),(6,6),1300,(1,.985,.96)),('riempi',(9,-9,8),(0,0,.9),(6,6),500,(.97,.98,1))]); m,_=mat('retro9',c=(.62,.60,.57),r=.85); nm(scatola('retro',(0,3.2,1),(30,.2,20),m),'muro'); P=S.P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); co,_=mat('corpo9',c=(.10,.10,.105),r=.4); ct=tinta_taglio('corpo9_t',(.16,.17,.18)); gr,_=mat('pvc9',c=(.40,.41,.42),r=.4); gt=tinta_taglio('pvc9_t',(.45,.47,.49)); inx,_=mat('fasc9',c=(.70,.70,.71),m=1.,r=.25)
    S.giu=Canale(P,[(0,-8,1.6,1.6),(0,4.4,1.6,1.6)],30); S.su=Canale(P,[(0,13.4,1.6,1.6),(0,30,1.6,1.6)],30); S.cam=Canale(P,[(0,4.0,1.55,1.55),(0,5.6,1.55,1.55),(0,6.4,2.6,2.6),(0,10.6,2.6,2.6),(0,12.4,1.7,1.7),(0,13.8,1.6,1.6)],60); [k.pezzo(a,b,t,nome=n_) for k,a,b,t,n_ in ((S.giu,gr,gt,.26,'mandata'),(S.su,gr,gt,.26,'mandata'),(S.cam,co,ct,.34,'ritegno'))]
    for y in (3.2,14.6): V,F=tornio([(.205,-.045),(.225,-.045),(.225,.045),(.205,.045)],48,True); o=oggetto('fascetta',V,F,inx); o.location=v3(0,y,0); o['nome']='fascetta'
    V,F=tornio([(.001,0),(.185,0),(.190,.012),(.185,.032),(.001,.032)],40); S.b=oggetto('battente',V,F,mat('batt',c=(.55,.10,.05),r=.45)[0]); S.b['nome']='battente'; S.perno=v3(-2.0,6.0,0); cam_cm(*cam); S.F=Faccia(P,-4,4,-8,30,.03); return S
def posa_batt(S,gradi): S.b.matrix_world=Matrix.Translation(S.perno)@Matrix.Rotation(-math.radians(gradi),4,'Y')@Matrix.Translation((.20,0,.0))
RIT=70
def campo_r(S,u,v,d): d=np.abs(d); return np.maximum.reduce([k.campo(u,v,d) for k in (S.giu,S.su,S.cam)])
def acqua_rit():
    S=sez_ritegno(); P=S.P; n=math.ceil(RIT/PASSO); lo=lambda A,B: (tuple(min(A[i],B[i]) for i in range(3)),tuple(max(A[i],B[i]) for i in range(3))); A,B=lo(P(-3.4,-7.6,3.2),P(3.4,28,-1.0)); fl=FX.Flusso('f09_rit',A,B,dx=.022,passi=2*n-1,assesta=2,ss=6,flip=.88,nmax=700000); fl.forma(solido_taglio(P,lambda u,v,d: campo_r(S,u,v,d)))
    V,F=tornio([(.001,0),(.190,0),(.190,.034),(.001,.034)],40); fl.corpo((np.array(V),[tuple(f) for f in F]),lambda k: Matrix.Translation(S.perno)@Matrix.Rotation(-math.radians(20),4,'Y')@Matrix.Translation((.20,0,0)),spess=.004)
    fl.riempi(A,B,lambda b:(lambda u,v,d:(v>7.4)&(v<26))(*P.dentro(b))); a,b=lo(P(-3,-7.6,3),P(3,-6.4,-1)); fl.buco(a,b); a,b=lo(P(-3,12,3),P(3,28,-1)); fl.freno(a,b,18.); fl.lancia(); os.environ.get('SOLO') or pelli_taglio('f09_rit',S.F,S.F.zona(S.giu.quadri()+S.su.quadri()+S.cam.quadri()))
R_ACQUA['f09_rit']=acqua_rit
@ripresa
def f09_torna():
    S=sez_ritegno(); w=AcquaT('f09_rit',S.F); posa_batt(S,20); n=math.ceil(RIT/PASSO); m,_=mat('capello9',c=(.05,.03,.02),r=.4)
    for i in range(9): rg=np.random.default_rng(i); t=tubo(curva([Vector(v3(*p)) for p in ((-2.2+rg.uniform(0,.6),5.7+rg.uniform(-.2,.5),.4),(rg.uniform(-.8,.4),6.0+rg.uniform(-.4,.7),.5),(1.5+rg.uniform(-.4,.6),6.3+rg.uniform(-.5,.5),.4))],.03,.3),.006,6,m,'cap'); t['nome']='capelli_r'
    def anim(f): w.posa(min(round(f/PASSO),n-1))
    return dict(n=RIT,anim=anim,camp=8,lastra=40,mobili=[w.F.o,w.w.o],bordo=(.25,.75,.0,1),mar=.01)
@ripresa
def f09_chiude():
    S=sez_ritegno(); z=S.F.zona([q for q in S.su.quadri()+S.cam.quadri()])
    def anim(f): a=62*(sm(fra(f,3,18))-sm(fra(f,26,42))); posa_batt(S,a); S.F.mostra(np.zeros((S.F.h,S.F.w),np.float32) if f<46 else S.F.livello(z,mix(8,28,sm(fra(f,46,64))))*(S.F.v0+(np.arange(S.F.h)[:,None]+.5)*S.F.r>6.35))
    return dict(n=72,anim=anim,camp=8,lastra=40,mobili=[S.b,S.F.o],bordo=(.25,.75,.0,1),mar=.02)
