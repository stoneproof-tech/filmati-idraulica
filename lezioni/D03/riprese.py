
exec(compile(open('/home/claude/corso/lezioni/D01/riprese.py').read(),'/home/claude/corso/lezioni/D01/riprese.py','exec'),globals())
from mathutils import Quaternion
ORD3=('rub.tappino_f','rub.vite_f','rub.manopola_f','rub.vitone_f'); B3=(0,93.45,17.5); XF=Vector((7.2,0,5))
C3_B=((20,116,58),(.6,90.0,13.0),52,6,(0,93,17.5)); C3_F=((19,108,38),(8.8,92.6,6.2),62,7,(7.2,93.6,5)); C3_V=((22,113,44),(10.5,92.2,7.6),52,7,(7.2,91,5)); C3_G=((14.5,113,25),(7.4,88.6,5.2),80,9,(7.2,88,5))
def rub3(cam=None,via=0):
    Z=importa('D03',togli=('asciugamano','lavabo.acqua','lavabo.mulinello','bicchiere')); luce_bagno(); Z.mostra('rub.incrostazione',False); Z.libera(*ORD3); q=lambda x,z: (quota(x,z,99.) or 85.); Z.E={'rub.tappino_f':posa_cm(13.6,q(13.6,9.6)+.18,9.6),'rub.vite_f':posa_cm(15.8,q(15.8,10.2)+.28,10.2,30,0,90),'rub.manopola_f':posa_cm(20.6,q(20.6,6.6)+.05,6.6,24),'rub.vitone_f':posa_cm(16.4,q(16.4,13.0)+1.42,13.0,18,0,90)}
    [Z.metti(i,Z.E[i]) for i in ORD3[:via]]; 
    if cam: cam_cm(*cam)
    return Z
def verso3(p,d,giro=0.): return W0@Matrix.Translation(p)@Vector(d).to_track_quat('Y','Z').to_matrix().to_4x4()@Matrix.Rotation(giro,4,'Y')
@ripresa
def d03_goccia():
    Z=rub3(C3_B); g=goccia_mesh(); zs=[goccia_mesh() for _ in range(7)]; b=v3(*B3); fo=fondo_vasca(0,17.5)
    def anim(f): goccia_cade(g,zs,b,fo,f%25)
    return dict(n=50,anim=anim,camp=8,lastra=44,mobili=[g]+zs,mar=.02,svelti=[(12,16),(32,36)])
@ripresa
def d03_gira():
    Z=rub3(C3_V)
    def anim(f): g=.5*sm(fra(f,4,34)); Z.muovi('rub.manopola_f',giri=g); Z.metti('rub.vite_f',Matrix.Translation(XF)@Matrix.Rotation(g*2*math.pi,4,'Y')@Matrix.Translation(-XF)@Z.MW['rub.vite_f']); Z.metti('rub.tappino_f',Matrix.Translation(XF)@Matrix.Rotation(g*2*math.pi,4,'Y')@Matrix.Translation(-XF)@Z.MW['rub.tappino_f'])
    return dict(n=40,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('rub.manopola_f','rub.vite_f','rub.tappino_f'),mar=.03)
@ripresa
def d03_tappino():
    Z=rub3(C3_F); A_,c=attrezzo('cacciavite_taglio'); D0=Vector((.80,.30,.52)).normalized()
    def anim(f):
        t=sm(fra(f,2,16)); l=sm(fra(f,18,28)); v=sm(fra(f,30,42)); w=sm(fra(f,26,54)); e=sm(fra(f,20,27)); d=Vector((.80,.30-.34*l,.52)).normalized(); p=Vector((7.2+.86*D0.x/.954,94.02+.10*l,5+.86*D0.z/.954)); c.matrix_basis=verso3(p+d*((1-t)*9+v*15),d)
        if f<26: Z.metti('rub.tappino_f',Matrix.Translation((0,.32*e,0))@Z.MW['rub.tappino_f']@Matrix.Rotation(math.radians(-22*e),4,Vector((-.52,0,.80))))
        else: Z.viaggio('rub.tappino_f',w,Z.E['rub.tappino_f'],2.4,5.0,da=Matrix.Translation((0,.32,0))@Z.MW['rub.tappino_f']@Matrix.Rotation(math.radians(-22),4,Vector((-.52,0,.80))))
    return dict(n=60,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.cacciavite_taglio')+Z.oggetti('rub.tappino_f'),mar=.03)
@ripresa
def d03_vite():
    Z=rub3(C3_F,1); A_,c=attrezzo('cacciavite_croce')
    def anim(f):
        e=sm(fra(f,2,14)); g=fra(min(44,max(16,f)),16,44); u=sm(fra(f,46,58)); y=1.15*g; c.matrix_basis=W0@Matrix.Translation((7.2+5*u,94.0+y+(1-e)*8+11*u,5+3*u))@Matrix.Rotation(g*2*math.pi*3.5,4,'Y'); M=Matrix.Translation((0,y,0))@Z.MW['rub.vite_f']@Matrix.Rotation(g*2*math.pi*3.5,4,'Y')
        if f<=46: Z.metti('rub.vite_f',M)
        else: Z.viaggio('rub.vite_f',sm(fra(f,46,72)),Z.E['rub.vite_f'],3.0,5.0,da=M)
    return dict(n=78,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.cacciavite_croce')+Z.oggetti('rub.vite_f'),mar=.03)
@ripresa
def d03_manopola():
    Z=rub3(C3_V,2)
    def anim(f):
        a=.12*math.sin(f*.9)*(3<f<16); 
        if f<18: Z.metti('rub.manopola_f',Matrix.Translation((0,.5*sm(fra(f,4,18)),0))@Z.MW['rub.manopola_f']@Matrix.Rotation(a,4,'Y'))
        else: Z.viaggio('rub.manopola_f',sm(fra(f,18,50)),Z.E['rub.manopola_f'],9.0,7.0,da=Matrix.Translation((0,.5,0))@Z.MW['rub.manopola_f'])
    return dict(n=56,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('rub.manopola_f'),mar=.03)
@ripresa
def d03_vitone():
    Z=rub3(C3_V,3); A_,c=attrezzo('chiave_rullino'); H=90.35; M0=Z.MW['rub.vitone_f']; M1=Matrix.Translation((12.4,97.5,15.0))@Euler((math.radians(-58),math.radians(20),math.radians(-22)),'XYZ').to_matrix().to_4x4()
    def anim(f):
        g=sum(sm(fra(f,a,b)) for a,b in ((12,24),(34,46))); r=sm(fra(f,24,34)); q=1-sm(fra(f,1,10))+sm(fra(f,48,58)); m=min(1,max(0,fra(f,58,84))); gi=g*52/360+2.2*m; y=.42*gi; c.matrix_basis=W0@Matrix.Translation((7.2+4*q,H+.42*g*52/360+(1.6*math.sin(math.pi*r) if 0<r<1 else 0)+13*q,5+3*q))@Matrix.Rotation(math.radians(110+52*g-52*r),4,'Y'); T=Matrix.Translation((0,y,0))@M0@Matrix.Rotation(gi*2*math.pi,4,'Y')
        if f<=84: Z.metti('rub.vitone_f',T)
        else:
            a=sm(fra(f,84,100)); b=sm(fra(f,98,120)); U=Matrix.Translation((0,7.5*a,0))@T
            if b<=0: Z.metti('rub.vitone_f',U)
            else: p,Q,_=U.decompose(); P,R,_=M1.decompose(); Z.metti('rub.vitone_f',Matrix.Translation(p.lerp(P,b))@Q.slerp(R,b).to_matrix().to_4x4())
    return dict(n=126,anim=anim,camp=8,lastra=44,mobili=lambda f:(A_.oggetti('a.chiave_rullino') if f<60 else [])+Z.oggetti('rub.vitone_f'),mar=.03)
@ripresa
def d03_panno():
    Z=rub3(((16,128,72),(0,76,23),50,6,(0,74,26))); D=np.load(QUI+'panno.npz'); P=D['P']; t,_,z0=panno_ogg(); p=v3(0,quota(0,33,80) or 73,26); s=.62; t.scale=(s,s,s)
    def anim(f): u=sm(fra(f,2,30)); forma(t,P,mix(8,40,sm(fra(f,8,44)))); t.location=(p.x+7.5*(1-u),p.y-3.0*(1-u),p.z-z0*s+.05+3.6*(1-u)+.6*math.sin(math.pi*u)); t.rotation_euler=(0,0,.35)
    return dict(n=50,anim=anim,camp=8,lastra=48,mobili=[t],mar=.04)
# ---------- la gomma ----------
def gomma3(P0,vecchia,nome):
    g,_=mat('gom_v' if vecchia else 'gom_n',c=(.095,.080,.062) if vecchia else (.014,.014,.016),r=.72 if vecchia else .46,spec=.35); s=[(.155,-.030),(.150,.018),(.120,.024),(.096,.030)]; P=[(.018,-.040),(.155,-.040)]+([(.160,-.032),(.158,.012),(.148,.026),(.128,.022),(.120,-.004),(.110,-.012),(.100,-.004),(.092,.020),(.074,.027)] if vecchia else [(.160,-.034),(.160,.024),(.154,.030),(.076,.030)])+[(.024,.030),(.018,.024),(.018,-.040)]; V,F=tornio(P,96); o=oggetto(nome,V,F,g); O=[o]
    if vecchia:
        ca,_=mat('calcare1',c=(.72,.66,.52),r=.9); rg=np.random.default_rng(5)
        for i in range(46): a=rg.uniform(0,6.28); d=rg.uniform(.098,.124); q=grumo(rg.uniform(.003,.008),i*1.3,nome); q.data.materials[0]=ca; q.location=(d*math.cos(a),d*math.sin(a),-.004+rg.uniform(0,.012)); q.hide_render=False; O.append(q)
        for a in (.7,2.9,4.4): V=[Vector((r*math.cos(a+.10*math.sin(r*60)),r*math.sin(a+.10*math.sin(r*60)),.0285 if r<.074 or r>.145 else -.002)) for r in np.linspace(.05,.156,18)]; cr,_=mat('crepa',c=(.012,.010,.009),r=.9); O.append(tubo(V,.0022,5,cr,nome))
    [q.__setitem__('nome',nome) for q in O]; G=gruppo(O); G.location=v3(*P0); return G,O
@ripresa
def d03_due():
    banco2(((0,12.6,8.9),(0,.4,.05),62,9,(0,.6,0))); gomma3((-2.1,.42,0),True,'gomma_vecchia'); gomma3((2.1,.42,0),False,'gomma_nuova'); return dict(n=1,anim=lambda f:None,camp=16,lastra=72)
@ripresa
def d03_cambia():
    banco2(((3.5,15,20),(.4,1.0,0),60,9,(0,1.6,1.5))); Z=importa('D03',solo=('rub.vitone_f',)); Z.libera('rub.vitone_f'); Z.metti('rub.vitone_f',Matrix.Translation((1.9,1.45,0))@Euler((0,math.radians(-24),0),'XYZ').to_matrix().to_4x4()@Matrix.Rotation(math.radians(-90),4,'Z')); Z.mostra('rub.guarn_f',False); bpy.context.view_layer.update(); W=W0@Matrix.Translation((1.9,1.45,0))@Euler((0,math.radians(-24),0),'XYZ').to_matrix().to_4x4()@Matrix.Rotation(math.radians(-90),4,'Z'); p=W@Vector((0,-2.95,0)); ax=((W@Vector((0,-3.95,0)))-p).normalized(); A,Oa=gomma3((0,0,0),True,'gomma_vecchia'); N_,On=gomma3((0,0,0),False,'gomma_nuova'); q0=ax.to_track_quat('Z','Y'); su=Vector((0,0,1)).to_track_quat('Z','Y'); a0,n0=v3(-5.6,.42,3.4),v3(-5.6,.42,-1.6)
    def posa(o,t,casa):
        a=sm(fra(t,0,.35)); b=sm(fra(t,.30,1.)); s=p+ax*(.22*a); o.location=s.lerp(casa,b)+Vector((0,0,.10*math.sin(math.pi*b))); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q0.slerp(Quaternion((1,0,0,0)),b)
    def anim(f): posa(A,min(1,max(0,fra(f,4,36))),a0); posa(N_,1-min(1,max(0,fra(f,42,76))),n0)
    return dict(n=84,anim=anim,camp=8,lastra=44,mobili=Oa+On,mar=.03)
# ---------- la sede ----------
def sede3(cam=C3_G):
    Z=rub3(cam,4); torcia_luce((9.5,112,10),(7.2,87.5,5),40); ca,_=mat('calcare1',c=(.72,.66,.52),r=.9); rg=np.random.default_rng(8); O=[]
    for i in range(70): a=rg.uniform(.4,3.6) if i<52 else rg.uniform(0,6.28); d=rg.uniform(.55,.82); q=grumo(rg.uniform(.003,.010),i*1.3,'calcare'); q.data.materials[0]=ca; q.location=v3(7.2+d*math.cos(a),87.86,5+d*math.sin(a)); q.hide_render=False; q['nome']='calcare'; O.append(q)
    ne,_=mat('tacca3',c=(.02,.016,.012),r=.9); t=tubo([v3(7.2+r*math.cos(5.1),87.835,5+r*math.sin(5.1)) for r in np.linspace(.48,.88,8)],.011,8,ne,'tacca'); t['nome']='rub.sede_f'; O.append(t); return Z,O
@ripresa
def d03_sede(): sede3(((9.6,108,11.5),(7.25,88.0,5.2),92,11,(7.2,87.8,5))); return dict(n=1,anim=lambda f:None,camp=14,lastra=64)
@ripresa
def d03_fresa():
    Z,O=sede3(); A_,c=attrezzo('fresa_sedi')
    def anim(f):
        e=sm(fra(f,2,20)); g=fra(min(56,max(22,f)),22,56); u=sm(fra(f,60,80)); c.matrix_basis=W0@Matrix.Translation((7.2+5*u,87.85+(1-e)*15+19*u,5+2*u))@Matrix.Rotation(-g*2*math.pi*2.0+.5,4,'Y'); [setattr(q,'hide_render',bool(f>40)) for q in O]
    return dict(n=86,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.fresa_sedi')+O,mar=.03)
# ---------- dentro ----------
def corpo3(P,to,ot):
    b=lambda Q: polig(P,Q,to,0,'rub'); b([(-3.8,-.65),(-.55,-.65),(-.55,.22),(-.85,.22),(-.85,-.15),(-3.8,-.15)]); b([(-1.05,-3.6),(-.55,-3.6),(-.55,-.65),(-1.05,-.65)]); b([(.55,-3.6),(1.05,-3.6),(1.05,-.65),(2.05,-.65),(2.05,3.1),(1.55,3.1),(1.55,-.15),(.85,-.15),(.85,.22),(.55,.22)]); b([(-3.8,1.05),(-1.55,1.05),(-1.55,3.1),(-2.05,3.1),(-2.05,1.55),(-3.8,1.55)])
    return polig(P,[(-1.05,-3.6),(1.05,-3.6),(1.05,-.65),(2.05,-.65),(2.05,3.1),(-2.05,3.1),(-2.05,1.55),(-3.8,1.55),(-3.8,-.65),(-1.05,-.65)],ot,.9,'rub')
@ripresa
def d03_dentro():
    sala_sez(((.5,1.9,32),(.5,.6,0),62,10,(0,.4,0))); m,_=mat('ottone_o',c=(.40,.27,.10),m=.7,r=.55); T=tinta_taglio; to=T('tg_ott',(.80,.58,.20)); ot2,_=mat('ottone_2',c=(.72,.50,.19),m=1.,r=.30); go,_=mat('gomma_2',c=(.03,.03,.032),r=.55); W=[]; ac=filo_acqua(); X=[]
    for x0,rotta in ((-4.6,True),(5.6,False)):
        P=Piano((x0,-.3,0),(1,0,0),(0,1,0),(0,0,-1)); corpo3(P,to,m); giro(P,[(.36,2.2),(1.53,2.2),(1.53,3.1),(1.95,3.1),(1.95,4.2),(.36,4.2)],0,0,0,ot2,T('tg_vit',(.88,.68,.32)),'rub.vitone_f',64); st=[giro(P,[(.001,.62),(.34,.62),(.34,6.4),(.001,6.4)],0,0,0,ot2,T('tg_ste',(.62,.44,.14)),'rub.stelo_f',40),giro(P,[(.001,.58),(.92,.58),(.92,.86),(.001,.86)],0,0,0,ot2,T('tg_ste',(.62,.44,.14)),'rub.stelo_f',56)]; pr=[(.12,.22),(.92,.22),(.92,.57),(.12,.57)] if not rotta else [(.12,.22),(.52,.22),(.54,.40),(.88,.40),(.90,.22),(.95,.24),(.93,.57),(.12,.57)]; gu=giro(P,pr,0,0,0,go,T('tg_gom',TG['gom']),'rub.guarn_f',64); F=Faccia(P,-3.8,1.6,-3.6,2.2,.02)
        z0=F.zona([np.array([(-.54,-3.6),(.54,-3.6),(.54,.21),(-.54,.21)])]); z1=F.zona([np.array([(-.86,-.14),(-3.8,-.14),(-3.8,1.04),(-1.54,1.04),(-1.54,2.19),(1.54,2.19),(1.54,-.14),(.86,-.14),(.86,.23),(-.86,.23)])]); W.append((F,z0,z1,st+[gu],[o.matrix_world.copy() for o in st+[gu]],rotta,P.asse(P.v)))
        if rotta: X=[Rivolo([(x0+u,-.3+v,.06) for u,v in ((-.50,-.6),(-.52,.10),(-.70,.31),(-.93,.20),(-1.1,-.06),(-2.2,-.10),(-3.9,-.11))],None,.10,.05,m=ac,onde=.35,nome='perdita',norm=(0,0,1),seme=4)]
    def anim(f):
        t=1-sm(fra(f,6,40))
        for F,z0,z1,O,M,rotta,up in W:
            for o,m0 in zip(O,M): o.matrix_world=Matrix.Translation(up*.085*t)@m0
            liv=2.3-2.5*sm(fra(f,42,60)); F.mostra(F.livello(z0,9),F.livello(z1,liv))
        [(r.posa(f*.8,1.),setattr(r.o,'hide_render',bool(f<52))) for r in X]
    return dict(n=84,anim=anim,camp=8,lastra=40,mobili=[o for w in W for o in w[3]]+[w[0].o for w in W]+[r.o for r in X],mar=.03)
@ripresa
def d03_prova():
    Z=rub3(((24,119,70),(2.6,87.5,12.0),46,6,(0,93,14))); m=acqua(sporca=.62,nome='getto_g',tinta=(.62,.76,.86)); G=getto_dritto(m,'getto',30,20); s=[goccia_mesh() for _ in range(26)]; J=(G,s,v3(*B3)+Vector((0,0,.03)),fondo_vasca(0,17.5))
    def anim(f):
        g=.5*(1-sm(fra(f,16,40))); [Z.metti(i,Matrix.Translation(XF)@Matrix.Rotation(g*2*math.pi,4,'Y')@Matrix.Translation(-XF)@Z.MW[i]) for i in ORD3[:3]]; q=1-.93*sm(fra(f,22,38)); getto_vasca_posa(J,f,q if f<44 else 0,testa=1,coda=0 if f<40 else sm(fra(f,40,43.5)))
    return dict(n=56,anim=anim,camp=8,lastra=44,mobili=lambda f:Z.oggetti(*ORD3[:3])+[G[0]]+s,mar=.025)
