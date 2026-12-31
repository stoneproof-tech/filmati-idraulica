
for _p in ('/home/claude/corso/lezioni/L03/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
def allagata4(cam):
    Z=lavanderia(cam); n=90; X=np.linspace(-150,160,n); Zz=np.linspace(-1,300,n); V=[]; 
    for j,z in enumerate(Zz):
        for i,x in enumerate(X): V.append(tuple(v3(x,1.6+.07*math.sin(x*.11+z*.05)+.06*math.sin(x*.05-z*.13+1.)+.04*math.sin(x*.31+z*.27),z)))
    F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]; m=acqua(sporca=.55,nome='acqua_all',tinta=(.44,.50,.48)); o=oggetto('acqua',V,F,m); o['nome']='acqua'; return Z,o
@ripresa
def l04_allagata():
    Z,o=allagata4(((52,96,222),(4,34,40),34,9,(0,30,60))); ca,_=mat('cart4',c=(.36,.24,.13),r=.9); b=scatola('cartone4',v3(38,2.6,118),(2.6,1.9,.22),ca,.02,(.05,.03,.5)); b['nome']='cartone4'; k_,_=mat('cal4',c=(.72,.30,.38),r=.95); s=tubo(curva([v3(-26,2.2,132),v3(-18,2.4,136),v3(-13,2.2,146)],.05,.3),.16,16,k_,'calzino4'); s['nome']='calzino4'; return dict(n=1,anim=lambda f:None,camp=22,lastra=96)
@ripresa
def l04_aspira():
    Z,o=allagata4(((44,92,214),(6,8,104),36,9,(4,4,112))); sc,_=mat('asp4',c=(.05,.05,.055),r=.5); cr,_=mat('asp5',c=(.62,.63,.65),m=1.,r=.16); go,_=mat('gomma_n2',c=(.02,.02,.02),r=.55); L=[scat('aspiraliquidi',-17,17,.9,4.4,-3.2,3.2,sc,.9),scat('aspiraliquidi',-16.6,16.6,.05,1.2,2.4,3.4,go,.15),scat('aspiraliquidi',-3.2,3.2,3.6,6.6,-2.6,2.6,sc,.9)]; t=tubo(curva([v3(0,5.6,0),v3(0,9.5,2.5),v3(2,52,40),v3(5,96,78)],.3,.2),.17,24,cr,'aspiraliquidi'); t['nome']='aspiraliquidi'; L.append(t); [q.__setitem__('nome','aspiraliquidi') for q in L]; E=gruppo_t(L,None)
    def anim(f): u=f/74.; x=-20+34*(.5-.5*math.cos(2*math.pi*u*1.5)); E.matrix_world=Matrix.Translation(v3(x,0,118+10*math.sin(2*math.pi*u*1.5)*.6))@Matrix.Rotation(math.radians(6*math.sin(2*math.pi*u*1.5)),4,'Z'); o.location=(0,0,-1.72*K*sm(fra1(f,6,66)))
    return dict(n=74,anim=anim,camp=8,lastra=64,mobili=L+[o],mar=.03)
@ripresa
def l04_ordine():
    P=foglio_s(((0,0,44),(0,0,0),56,11,(0,0,0))); R_=fila2(P,(('corrente','CORRENTE|dal quadro'),('valvola','VALVOLA|generale'),('foto','FOTO|di tutto'),('vicino','VICINI|avvisati'),('pompa','ACQUA|via')),passo=5.6,k=1.45,h=.70)
    def anim(f): [setattr(o,'hide_render',f<4+k*16) for k,L in enumerate(R_) for o in L]
    return dict(n=82,anim=anim,camp=8,lastra=48,mobili=[o for L in R_ for o in L],mar=.03)
@ripresa
def l04_prova():
    banco_b(((0,17,21),(0,-8.4,.6),46,10,(0,-9,1)),False); gr,_=mat('tub2',c=(.42,.43,.44),r=.5); ne,_=mat('buio_p',c=(.006,.006,.006),r=1.); L=[v3(-13.5,-8.0,-1.5),v3(-9.5,-8.0,-2.6),v3(-5.0,-8.0,-2.2),v3(-1.6,-8.0,-.4)]; C=curva(L,.04,.5); t=tubo(C,.095,28,gr,'tubo_rotto4'); t['nome']='tubo_rotto4'; i=len(C)//2; a,b=C[i-9],C[i+9]; P_=[C[j]+Vector((0,-.012*math.sin(j*2.),.088)) for j in range(i-10,i+11)]; f_=tubo(P_,[.004+.024*math.sin(math.pi*j/20) for j in range(21)],10,ne,'tubo_rotto4'); f_['nome']='tubo_rotto4'; g,O=dado2(); d=(C[0]-C[6]).normalized(); g.matrix_world=Matrix.Translation(C[0]+d*.02)@d.to_track_quat('Z','Y').to_matrix().to_4x4(); ve=chiaro('sacch4',(.93,.95,.96),.16); n=26; V=[]; F=[]; rg=np.random.default_rng(2)
    for lato in (0,1):
        for j in range(n):
            for i_ in range(n): u,v=i_/(n-1),j/(n-1); h=1.2*(math.sin(math.pi*u)*math.sin(math.pi*v))**.6*(1 if lato else .12)+.10*math.sin(u*17+v*9)*math.sin(v*13)*lato*math.sin(math.pi*u)*math.sin(math.pi*v); V.append(tuple(v3(2.4+9.6*u,-8.95+h,-5.0+9.2*v)))
    for lato in (0,1): o_=lato*n*n; F+=[(o_+j*n+i_,o_+j*n+i_+1,o_+(j+1)*n+i_+1,o_+(j+1)*n+i_) for j in range(n-1) for i_ in range(n-1)]
    s=oggetto('sacchetto4',V,F,ve); s['nome']='sacchetto4'; et,_=mat('eti7',c=(.90,.89,.84),r=.6); ez,_=mat('nero12',c=(.02,.02,.02),r=.5); e=scatola('etichetta4',v3(7.2,-7.55,1.2),(.56,.30,.006),et,.0,(-.12,0,.05)); e['nome']='etichetta4'; [q.__setitem__('nome','etichetta4') for q in [testo12(tx,.075,ez,Matrix.Translation(v3(7.2,-7.50,1.2+dz))@Matrix.Rotation(.05,4,'Z')@Matrix.Rotation(-.12,4,'X'),'etichetta4') for tx,dz in (('PEZZO ROTTO',-.55),('24 dicembre',.65))]]; p=tubo(curva([v3(4.3,-8.4,-.6),v3(7.4,-8.3,-2.6),v3(10.6,-8.4,-3.3)],.04,.5),.095,24,gr,'tubo_rotto4'); p['nome']='tubo_rotto4'; return dict(n=1,anim=lambda f:None,camp=22,lastra=96)
@ripresa
def l04_conto():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bi=T('sc3',(.97,.97,.95)); aq=T('acq1',(.16,.42,.52)); polig(P,[(-10.6,1.2),(10.6,1.2),(10.6,1.55),(-10.6,1.55)],T('pia11',(.62,.36,.26)),0.,'pavimento_t'); W=polig(P,[(-10.6,1.55),(10.6,1.55),(10.6,1.95),(-10.6,1.95)],aq,-.002,'acqua'); A=[testo_p(P,-4.2,4.6,1.05,'1 centimetro',bi,-.02,'gradi5'),testo_p(P,-4.2,3.2,.80,'in 100 metri quadri',bi,-.02,'gradi5')]; B=[testo_p(P,5.6,3.9,1.45,'1.000 litri',T('ge1',(.95,.85,.35)),-.02,'gradi5')]; V=[]
    for i in range(7): x=-9.0+i*3.0; V.append([polig(P,[(x-1.2,-1.2),(x-1.2,-2.4),(x-.8,-3.1),(x+.8,-3.1),(x+1.2,-2.4),(x+1.2,-1.2),(x+1.0,-1.2),(x+1.0,-2.3),(x+.7,-2.85),(x-.7,-2.85),(x-1.0,-2.3),(x-1.0,-1.2)],T('sib',(.92,.92,.90)),-.004,'vasca4'),polig(P,[(x-1.0,-1.45),(x-1.0,-2.3),(x-.7,-2.85),(x+.7,-2.85),(x+1.0,-2.3),(x+1.0,-1.45)],aq,-.002,'acqua')])
    C=[testo_p(P,0,-4.9,.95,'sette vasche da bagno',bi,-.02,'gradi5')]
    def anim(f): [setattr(o,'hide_render',f<16) for o in B]; [setattr(o,'hide_render',f<30+i*5) for i,L in enumerate(V) for o in L]; [setattr(o,'hide_render',f<66) for o in C]
    return dict(n=78,anim=anim,camp=8,lastra=48,mobili=B+C+[o for L in V for o in L],mar=.03)
@ripresa
def l04_dietro():
    P=foglio_s(((0,0,36),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; mu,ij,ma,pi_,iso,aq,ba=T('mur2',(.66,.34,.21)),T('int5',(.82,.80,.76)),T('mas2',(.55,.54,.51)),T('pia11',(.62,.36,.26)),T('iso11',(.86,.76,.44)),T('acq1',(.16,.42,.52)),T('leg6',(.36,.24,.14)); polig(P,[(-11,-6.4),(-7.6,-6.4),(-7.6,6.4),(-11,6.4)],mu,.02,'muro_t2'); polig(P,[(-7.6,-1.6),(-7.0,-1.6),(-7.0,6.4),(-7.6,6.4)],ij,.018,'muro_t2'); polig(P,[(-7.6,-6.4),(11,-6.4),(11,-4.6),(-7.6,-4.6)],iso,.02,'isolante11'); polig(P,[(-7.6,-4.6),(11,-4.6),(11,-2.0),(-7.6,-2.0)],ma,.018,'massetto_t2'); polig(P,[(-6.9,-2.0),(11,-2.0),(11,-1.4),(-6.9,-1.4)],pi_,.016,'piastrella_t2'); polig(P,[(-6.7,-1.4),(-6.2,-1.4),(-6.2,1.6),(-6.7,1.6)],ba,.0,'battiscopa'); W=[]
    for h in np.linspace(1.,.0,8): W.append([] if h<=.01 else [polig(P,[(-7.0,-2.0),(-6.72,-2.0),(-6.72,-2.0+3.0*h),(-7.0,-2.0+3.0*h)],aq,.004,'acqua'),polig(P,[(-7.6,-4.6),(11,-4.6),(11,-4.6+.75*h),(-7.6,-4.6+.75*h)],aq,.006,'acqua')])
    polig(P,[(4.4,-1.3),(8.4,-1.3),(8.4,4.4),(4.4,4.4)],T('sib',(.92,.92,.90)),.0,'deumidificatore4'); [polig(P,[(4.9,y),(7.9,y),(7.9,y+.22),(4.9,y+.22)],T('sis',(.20,.22,.25)),-.004,'deumidificatore4') for y in (1.6,2.2,2.8,3.4)]; polig(P,[(4.9,-1.0),(7.9,-1.0),(7.9,.9),(4.9,.9)],T('sis2',(.36,.40,.44)),-.004,'deumidificatore4'); K_=[polig(P,[(5.0,-.9),(7.8,-.9),(7.8,-.9+h),(5.0,-.9+h)],aq,-.006,'acqua') for h in np.linspace(.1,1.6,8)]; B=[Sciame(P,[(-6.86,.6),(-6.0,3.2),(-1.0,4.4),(4.6,2.8)],16,.11,T('bolle_t',(.86,.93,.97)),-.010,'vapore4',4,.35),Sciame(P,[(-1.0,-1.2),(1.0,1.2),(4.6,2.6)],10,.11,T('bolle_t',(.86,.93,.97)),-.010,'vapore4',5,.4)]
    def anim(f): t=fra1(f,10,92); j=min(7,int(t*7.99)); cambia(W,j); [setattr(o,'hide_render',i!=j) for i,o in enumerate(K_)]; [b.posa(f/46.,t<1) for b in B]
    return dict(n=100,anim=anim,camp=8,lastra=48,mobili=[o for L in W for o in L]+K_+[o for b in B for o in b.o],mar=.03)
exec(compile(open('/home/claude/corso/lezioni/comuni/fogli_veri.py').read(),'fogli_veri.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/L04/vere.py').read(),'L04/vere.py','exec'),globals())
