
exec(compile(open('/home/claude/corso/lezioni/E02/riprese.py').read(),'/home/claude/corso/lezioni/E02/riprese.py','exec'),globals())
Y3=30.; L3=[(-1.6,Y3,1.8,1.8),(1.2,Y3,1.8,1.8),(4.4,29.2,1.8,1.8),(6.3,26.8,1.8,1.8),(6.8,23.5,1.8,1.8),(6.8,14,1.8,1.8),(6.8,5.5,1.8,1.8),(7.5,1.6,1.8,1.8),(9.8,-1.4,1.8,1.8),(13.5,-2.9,1.8,1.8),(20,-3.3,1.8,1.8),(60,-4.1,1.8,1.8)]
C3_TUTTO=((-7,20,146),(-7,16.4,0),64,11,(-7,14,1)); C3_MURO=((-1,20,138),(-1,15.4,0),66,11,(-1,13,1)); C3_TAPPO=((9,4,52),(9,1.6,0),72,9,(9,1.5,1))
def muro3(cam):
    from types import SimpleNamespace; S=SimpleNamespace(); luce_stanza('apartment',330,.95,[('finestra',(-9,-11,13),(0,0,1.4),(7,7),1700,(1,.985,.96)),('riempi',(10,-11,9),(0,0,1.4),(7,7),700,(.97,.98,1))]); m,_=mat('retro_s',c=(.62,.60,.57),r=.85); nm(scatola('retro',(0,5.0,1),(60,.2,40),m),'stanza'); cam_cm(*cam)
    P=S.P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); c=S.c=Canale(P,L3,200); a,b=pvc_grigio(); S.tubo=c.pezzo(a,b,.22,nome='scarico_lavabo'); M=MuroT(P,-64,64,-20,60); M.strato(-64,64,-20,-9,(.30,.29,.28),.05).sassi(-64,64,-20,-9,(.36,.35,.33),900); M.strato(-64,64,-9,-.9,(.44,.42,.38),.05).sassi(-64,64,-9,-1.2,(.50,.48,.44),500,(.06,.22)); M.strato(-64,64,-.9,0,(.52,.50,.46),.03); M.strato(0,.9,-.0,60,(.05,.19,.20),.05); M.strato(.9,2.4,-.9,60,(.60,.57,.52),.04); M.mattoni(2.4,10.6,-.9,60,12.,.9,sfasa=3.); M.strato(10.6,12.1,-.9,60,(.60,.57,.52),.04); M.togli(c.quadri(0,1,.21)); S.M=M.fine()
    for k in range(5): p,_=mat('pav3',c=(.44,.42,.38),r=.35)
    nm(scatola('pav_s',tuple(P(-32.05,-.5,20)),(6.4,4.0,.09),p),'pavimento'); t,_=mat('piast3',c=(.02,.10,.11),r=.18,coat=.4); nm(scatola('par_s',tuple(P(.45,30,20.05)),(.09,4.0,6.0),t),'muro')
    go,_=mat('gomma_2',c=(.03,.03,.032),r=.55); S.boc=giro(P,[(1.82,0),(2.5,0),(2.5,.7),(1.82,.7)],-.7,Y3,-90,go,tinta_taglio('gomma_b_t',(.10,.10,.11)),'bocca_lavabo'); return S
def tappo3(S,seme=2,scala=1.):
    P=S.P; O=[]; 
    for i,(u,v,r) in enumerate(((7.3,3.0,.15),(7.8,1.5,.17),(8.8,.2,.17),(9.8,-1.0,.16),(8.4,2.4,.12),(9.3,.3,.12),(10.6,-1.6,.13))): g=grumo(r*scala,seme+i*1.7,'tappo_muro'); g.location=P(u,v,.75+.2*math.sin(i*2.1)); g.rotation_euler=(i,i*.7,i*1.3); g.hide_render=False; O.append(g)
    O+=capelli_(P,(7.9,2.2,.7),(1.4,1.6,.9),22,seme)+capelli_(P,(9.4,-.4,.7),(1.7,1.4,.9),26,seme+5); return O
def strada3(S,x1,da=-46.,q=.9): c=S.c; A=[S.P(da,Y3+.0,q)]+[S.P(da+(k+1)*(-2-da)/8,Y3,q) for k in range(8)]; return A+[S.P(c.C[i,0],c.C[i,1],q) for i in range(2,c.k(x1)+1,2)]
def tamburo3(S,u=-19.,q=-.9):
    A_,c=attrezzo('sonda'); posa=sonda_in(A_,c); g0=lambda g,du=0.: posa((u+du,Y3,q),Matrix.Rotation(math.radians(90),4,'Z'),g); g0(0); return A_,g0
def sonda_in(A_,c):
    O=[o for o in A_.oggetti('a.sonda') if o.type=='MESH']; fi=[o for o in O if o.name.startswith('a_sonda.001')][0]; [setattr(o,'hide_render',True) for o in O if o is fi or o.name=='a_sonda']; bpy.context.view_layer.update(); I=(W0.inverted()@fi.matrix_world); V=np.array([tuple(I@v.co) for v in fi.data.vertices]); i=np.argsort(V[:,1]); e=V[i[-40:]].mean(0); f=V[i[-160:-120]].mean(0); d=Vector(e-f).normalized(); A=d.rotation_difference(Vector((0,1,0))).to_matrix().to_4x4()@Matrix.Translation(-Vector(e))
    def posa(p,R,g): c.matrix_basis=W0@Matrix.Translation(p)@R@Matrix.Rotation(math.radians(g),4,'Y')@A
    return posa
@ripresa
def e03_dentro():
    S=muro3(C3_MURO); tappo3(S); F=Faccia(S.P,-4,30,-8,34,.04); F.mostra(F.livello(F.zona(S.c.quadri(0,S.c.dove(8.4,.6))),24.)); return dict(n=1,anim=lambda f:None,camp=12,lastra=60)

def lo3(A,B): return tuple(min(A[i],B[i]) for i in range(3)),tuple(max(A[i],B[i]) for i in range(3))
def campo3(S,u,v,d): d=np.abs(d); aria=np.minimum.reduce([u+22.0,-.9-u,v-.9,44-v,7.5-d]); return np.maximum(S.c.campo(u,v,d),aria)
T3=100; LB3=92
def tappo_pieno(S,dx=0.): V,F=tornio([(.001,-.35),(.17,-.35),(.178,0),(.17,.35),(.001,.35)],32); p,t=S.c.in_(S.c.dove(8.3,.8)+dx,0,0); return (np.array(V),[tuple(f) for f in F]),p,math.degrees(math.atan2(t[1],t[0]))
def acqua_torna():
    S=muro3(C3_MURO); P=S.P; n=math.ceil(T3/PASSO); A,B=lo3(P(-22,-3.2,7.6),P(12,34,-1.6)); fl=FX.Flusso('e03_torna',A,B,dx=.036,passi=2*n-1,assesta=4,ss=5,flip=.88,ade=70.,nmax=900000); xt=S.c.dove(8.0,1.2); fl.forma(solido_taglio(P,lambda u,v,d: np.maximum(S.c.campo(u,v,np.abs(d),0,xt),np.minimum.reduce([u+22.0,-.9-u,v-1.2,44-v,7.5-np.abs(d)]))))
    fl.riempi(A,B,lambda b:(lambda u,v,d:(v<13.5)&(u>1))(*P.dentro(b))); fl.fonte(tuple(P(1.4,Y3+.35,.5)),.098,(4.6,0,-1.3),da=10,a=2*66/PASSO,apre=8,agita=.03); fl.lancia(); F=Faccia(P,-23,16,-4,36,.045); os.environ.get('SOLO') or pelli_taglio('e03_torna',F,np.maximum(F.zona(S.c.quadri(0,1)),F.zona([np.array([(-22,1.2),(-.9,1.2),(-.9,34),(-22,34)])])))
R_ACQUA['e03_torna']=acqua_torna
def bottiglia3():
    m,n=mat('pet',c=(.80,.90,.95),r=.06,coat=.3); n.su('Transmission Weight',.92) if 'Transmission Weight' in n.b.inputs else None; n.b.inputs['IOR'].default_value=1.12; V,F=tornio([(.105,0),(.125,.0),(.125,.24),(.15,.28),(.30,.62),(.315,.74),(.300,.95),(.315,1.16),(.300,1.36),(.315,1.58),(.31,1.86),(.24,1.92),(.001,1.88)],48); o=oggetto('bottiglietta',V,F,m); o['nome']='bottiglietta'; w=acqua(sporca=.03,nome='acqua_bt'); V,F=tornio([(.001,.02),(.10,.02),(.118,.25),(.29,.63),(.292,1.30),(.001,1.30)],40); q=oggetto('acqua_bt',V,F,w); q['nome']='acqua'; q.parent=o; return o
def vasca3(P,u=-12.):
    Z=importa('E01',solo=('bacinella',)); Z.libera('bacinella'); Z.metti('bacinella',posa_cm(u,.5,0,90)); Z.mostra('bacinella.acqua',False); bpy.context.view_layer.update(); taglia_a_meta([o for o in Z.oggetti('bacinella') if not o.hide_render],v3(0,0,0),(0,-1,0),(.62,.07,.05)); return Z
@ripresa
def e03_torna():
    S=muro3(C3_MURO); tappo3(S); F=Faccia(S.P,-23,16,-4,36,.045); w=AcquaT('e03_torna',F); b=bottiglia3(); vasca3(S.P); n=math.ceil(T3/PASSO); xt=S.c.dove(8.0,1.2); z=F.zona(S.c.quadri(0,xt)); mp=acqua_tagliata_l('acqua_dietro',.8); S.pe=None; zv=F.zona([np.array([(-22,1.2),(-.9,1.2),(-.9,9),(-22,9)])]); R_=Rivolo([(u,v,-.55) for u,v in ((.8,28.4),(-.7,28.35),(-1.5,28.0),(-2.2,26.6),(-3.1,23.0),(-4.0,17.0),(-4.7,9.5),(-5.1,1.6))],None,.95,.55,norm=(0,0,1),onde=.5,nome='acqua',seme=4)
    def anim(f):
        q=(1-sm(fra(f,0,8)))+sm(fra(f,68,82)); b.matrix_world=Matrix.Translation(S.P(-1.0-14*q,Y3+.2+9*q,0))@Matrix.Rotation(math.radians(-76),4,'Y'); l=mix(13.5,28.3,fra(min(42,max(12,f)),12,42))+.12*math.sin(f*.8)*(1-sm(fra(f,66,90))); w.posa(min(round(f/PASSO),n-1),(F.livello(z,l),F.livello(zv,1.2+.9*sm(fra(f,40,90))))); S.pe=S.c.pelo(l,mp,0,xt,vecchio=S.pe); k=1-sm(fra(f,72,94)); R_.posa(f,min(1,max(.0,fra(f,40,49)))+.001,max(.04,k)); R_.o.hide_render=bool(f<40 or k<.03)
    return dict(n=T3,anim=anim,camp=8,lastra=36,mobili=lambda f:[F.o,w.w.o,b,R_.o,S.pe]+list(b.children),bordo=(.08,.72,.0,1),mar=.02)
def acqua_libera3():
    S=muro3(C3_MURO); P=S.P; n=math.ceil(LB3/PASSO); A,B=lo3(P(-1.5,-7.2,2.2),P(36,33,-1.6)); fl=FX.Flusso('e03_libera',A,B,dx=.036,passi=2*n-1,assesta=2,ss=5,flip=.90,ade=60.,nmax=900000); fl.forma(solido_taglio(P,lambda u,v,d: S.c.campo(u,v,np.abs(d))))
    fl.fonte(tuple(P(.4,Y3+.1,.2)),.145,tuple(np.array(P(10.0,-1.0,0))-np.array(P(0,0,0))),da=8,a=2*64/PASSO,apre=6,agita=.04); a,b=lo3(P(33.5,-8,3),P(37,2,-2)); fl.buco(a,b); fl.lancia(); F=Faccia(P,-4,36,-8,34,.045); os.environ.get('SOLO') or pelli_taglio('e03_libera',F,F.zona(S.c.quadri(0,1)))
R_ACQUA['e03_libera']=acqua_libera3
@ripresa
def e03_libera():
    S=muro3(C3_MURO); w=AcquaT('e03_libera',Faccia(S.P,-4,36,-8,34,.045)); b=bottiglia3(); n=math.ceil(LB3/PASSO)
    def anim(f): q=(1-sm(fra(f,0,7)))+sm(fra(f,62,76)); b.matrix_world=Matrix.Translation(S.P(-1.0-14*q,Y3+.2+9*q,0))@Matrix.Rotation(math.radians(-76),4,'Y'); w.posa(min(round(f/PASSO),n-1))
    return dict(n=LB3,anim=anim,camp=8,lastra=36,mobili=[w.F.o,w.w.o,b]+list(b.children),bordo=(.2,1,.0,1),mar=.02)
@ripresa
def e03_entra():
    S=muro3(C3_TUTTO); tappo3(S); F=Faccia(S.P,-4,30,-8,34,.04,acqua_tagliata_l('acqua_chiara',.40)); F.mostra(F.livello(F.zona(S.c.quadri(0,S.c.dove(8.4,.6))),20.)); A_,po=tamburo3(S); xo=S.c.dove(7.0,4.6); St=strada3(S,xo,-22.); M=Molla(St,r=.05,filo=.014,passo=.036); L0=20/sum((Vector(b)-Vector(a)).length*10 for a,b in zip(St,St[1:]))
    def anim(f): t=max(0,min(1,fra(f,4,78))); M.punta(L0+(1-L0)*t); po(-f*13)
    return dict(n=88,anim=anim,camp=8,lastra=36,mobili=A_.oggetti('a.sonda')+[M.o],mar=.02)
@ripresa
def e03_aggancia():
    S=muro3(C3_TAPPO); O=tappo3(S); g=gruppo(O,Matrix.Translation(S.P(8.4,.6,.8))); W1=g.matrix_world.copy(); x0,x1=S.c.dove(6.8,9.5),S.c.dove(9.2,-.6); St=strada3(S,x1,-3.); M=Molla(St,r=.05,filo=.014,passo=.036); lt=M.lung; i=lambda x: (S.c.q[S.c.k(x)]+1.4)*K/lt
    def anim(f): t=max(0,min(1,fra(f,3,46))); M.punta(mix(i(x0),1.0,t)); r=max(0,fra(f,34,74)); g.matrix_world=W1@Matrix.Rotation(-.55*math.sin(f*.55)*sm(min(1,r*3)),4,'Y')@Matrix.Rotation(.18*math.sin(f*.9)*min(1,r*3),4,'Z')
    return dict(n=76,anim=anim,camp=8,lastra=40,mobili=[M.o]+O,mar=.03)
def segui3(S,g,W1,x):
    p,t=S.c.in_(x,0,.8); p0,t0=S.c.in_(S.c.dove(8.4,.6),0,.8); a=math.atan2(t[1],t[0])-math.atan2(t0[1],t0[0]); return Matrix.Translation(p)@Matrix.Rotation(-a,4,'Y')@Matrix.Translation(-Vector(p0))@W1
@ripresa
def e03_tira():
    S=muro3(C3_TUTTO); O=tappo3(S); bpy.context.view_layer.update(); xo=S.c.dove(8.4,.6); p0,_=S.c.in_(xo,0,.8); g=gruppo(O,Matrix.Translation(p0)); W1=g.matrix_world.copy(); A_,po=tamburo3(S); St=strada3(S,xo,-22.); M=Molla(St,r=.05,filo=.014,passo=.036); lt=M.lung; F=Faccia(S.P,-4,30,-8,34,.04); z=F.zona(S.c.quadri(0,1)); lib=S.c.quadri(0,1)
    def anim(f):
        t=sm(fra(f,3,78)); x=xo*(1-t); q=(20+1.4)*K+S.c.q[S.c.k(x)]*K if False else None; d=S.c.q[S.c.k(x)]; M.punta(max(.02,(lt-(S.c.q[S.c.k(xo)]-d)*K-(7.5*K*sm(fra(f,74,92))))/lt)); W=segui3(S,g,W1,x); W.translation+=S.P.asse(S.P.u)*(-.75*sm(fra(f,74,92)))-S.P.asse(S.P.v)*.05*sm(fra(f,50,74))
        g.matrix_world=W@Matrix.Rotation(.0,4,'Y'); po(-f*13); F.mostra(F.livello(z*0+F.zona(S.c.quadri(0,max(.02,x-.01))),20.)*(1-sm(fra(f,20,34)))) if f<36 else F.mostra(F.M*0)
    return dict(n=98,anim=anim,camp=8,lastra=36,mobili=lambda f: A_.oggetti('a.sonda')+[M.o,F.o]+O,mar=.03)

# ---------- la stanza vera: il mobile marcio da spostare, la sonda nel muro ----------
@ripresa
def e03_flaconi():
    Z=bagno_e01(((24,78,150),(0,30,26),40,9,(0,26,34)),mob=True); torcia_luce((30,80,110),(0,26,28),40); O=[('cas.candeggina',(-46,4,52)),('cas.spray',(-40,2,60)),('cas.scarichi',(52,3,56)),('cas.straccio',(50,-2,60))]
    def anim(f):
        for k,(i,d) in enumerate(O): t=sm(fra(f,4+k*20,24+k*20)); Z.muovi(i,su=(d[0]*t,9*math.sin(math.pi*min(1,t*1.4))*(1 if t<.71 else 0)+d[1]*t*0-(6.5 if k<3 else 8)*sm(max(0,(t-.6)/.4)),d[2]*min(1,t*1.6)))
    return dict(n=90,anim=anim,camp=8,lastra=40,mobili=Z.oggetti(*[i for i,_ in O]),mar=.04)
@ripresa
def e03_mobile():
    Z=bagno_e01(((66,124,226),(0,33,40),40,9,(0,34,50)),mob=True); [Z.mostra(i,False) for i in Z.P if i.split('.')[0] in ('cas','bacinella')]; I=[i for i in Z.P if i.split('.')[0]=='mob']
    def anim(f): t=sm(fra(f,4,48)); [Z.muovi(i,su=(0,0,46*t)) for i in I if Z.P[i].parent is None or Z.P[i].parent not in [Z.P[j] for j in I]]
    return dict(n=56,anim=anim,camp=8,lastra=40,mobili=Z.oggetti(*I),mar=.03)
VIA3=SIF+('sifone.tubo','sifone.ghiera_tubo','sifone.rosone')
def molla_dritta(z0,z1,y=53.,r=.05): return Molla([v3(0,y,z0+(z1-z0)*k/8) for k in range(9)],r=r,filo=.014,passo=.036)
@ripresa
def e03_bocca():
    Z=bagno_e02(((40,88,82),(1,50,19),40,8,(0,53,14)),VIA3,torcia=False); torcia_luce((26,80,60),(0,53,4),26); A_,c=attrezzo('sonda'); po=sonda_in(A_,c); M=molla_dritta(-2,44)
    def anim(f): z=mix(34,20,sm(fra(f,4,74))); po((0,53,z),Matrix.Rotation(math.radians(90),4,'X'),f*13); M.punta((z+2.4)/46)
    return dict(n=84,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.sonda')+[M.o],mar=.03)
@ripresa
def e03_fuori():
    Z=bagno_e02(((50,76,46),(0,50.5,15),46,7,(0,52,14)),VIA3,torcia=False); torcia_luce((26,80,60),(0,53,8),26); A_,c=attrezzo('sonda'); po=sonda_in(A_,c); P=Piano((0,53,0),(0,0,-1),(0,1,0),(1,0,0)); O=[]
    for i in range(7): g=grumo((.13,.15,.15,.14,.11,.10,.12)[i],2+i*1.7,'tappo_muro'); g.location=v3(.5*math.sin(i*2.2),53+.5*math.cos(i*1.9),-3.4+i*1.15); g.rotation_euler=(i,i*.7,i*1.3); g.hide_render=False; O.append(g)
    O+=capelli_(P,(1.6,-.2,.0),(2.2,1.5,1.4),34,4)+capelli_(P,(-2.0,-.8,.0),(1.8,2.0,1.2),30,9); g=gruppo(O); G=[goccia_mesh() for _ in range(3)]; Ms=molla_dritta(-60,60)
    def anim(f):
        t=sm(fra(f,4,58)); dz=17*t; po((0,53,20+dz),Matrix.Rotation(math.radians(90),4,'X'),f*13); g.matrix_world=Matrix.Translation(v3(0,0,-1+dz)-v3(0,0,0))@Matrix.Translation(v3(0,53,0))@Matrix.Rotation(-math.radians(f*4*(1-t)),4,'Y')@Matrix.Translation(-v3(0,53,0)); V=Ms.V.copy(); q=Ms.C[:,1]; za,zb=-(20+dz)*K,-(1.0+dz)*K; V[q<za]=np.array(v3(0,53,20+dz)); V[q>zb]=np.array(v3(0,53,1.0+dz)); Ms.o.data.vertices.foreach_set('co',V.ravel().astype(np.float32)); Ms.o.data.update(); Ms.o.hide_render=False
        for k,o in enumerate(G): u=(f-44-k*9)%27; y=50.6-490*(u/24)**2; o.hide_render=f<44+k*9 or y<6; o.location=v3((-.6,.5,.1)[k],y,dz+(-1,1.4,3)[k]); o.scale=(.024,.024,.030)
    return dict(n=78,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.sonda')+[Ms.o]+O+G,mar=.03)
