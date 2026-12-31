
for _p in ('/home/claude/corso/lezioni/G02/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
C3V=((-30,150,190),(8,44,34),37,9,(20,48,36)); C3T=((6,82,96),(66,43,36),46,8,(70,45,36))
def vasca3(cam=C3V): bagno3(cam); V=Vasca(); b=rubinetto3(); return V,b
def empie3(y0,y1,durata=70,cam=C3V):
    V,b=vasca3(cam); w=V.acqua(); J=GettiD([b],[(0,-20,6)],[.85],fondo=15.,n=40,k=16,rompi=2.,seme=3); sp=Spruzzi(46,5,(.08,.22))
    def anim(f):
        y=y0+(y1-y0)*fra(min(durata,max(4,f)),4,durata); J.fo=max(15.,y-.4); J.posa(f,1. if f<durata+4 else 0.,da=-50); w.posa(y,f,getto=(b[0],b[2]+3) if f<durata+4 else None,forza=1.6,mare=.10); sp.posa(f,(b[0],y,b[2]+3),1. if 0<f<durata+4 else 0)
    return dict(n=durata+16,anim=anim,camp=8,lastra=64,mobili=[w.o,J.o]+sp.o,mar=.03)
@ripresa
def g03_vasca(): vasca3(); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def g03_uno():
    d=empie3(15.0,25.0,64); return dict(n=80,anim=d['anim'],camp=8,lastra=64,mobili=d['mobili'],mar=.03)
@ripresa
def g03_due():
    d=empie3(25.0,45.0,64); return dict(n=80,anim=d['anim'],camp=8,lastra=64,mobili=d['mobili'],mar=.03)
@ripresa
def g03_tre():
    V,b=vasca3(((-60,150,170),(-10,62,10),40,8,(-8,58,4))); rg=np.random.default_rng(6); P=[(-6+rg.uniform(-3,3),118+rg.uniform(-3,3),44+rg.uniform(-2,2)) for _ in range(34)]; J=GettiD(P,[(p[0]*1.1+rg.uniform(-14,14)+6,-150+rg.uniform(-20,20),-215+rg.uniform(-16,16)) for p in P],[.16]*34,m=acqua(sporca=.62,nome='getto_3',tinta=(.86,.93,.98)),fondo=57.,n=26,k=6,seme=5,rompi=.62); sp=Spruzzi(80,7,(.10,.26)); T=tubetto_flex([(26,64,60),(30,88,64),(16,108,62),(2,120,52)],'doccetta3'); ma=cil('doccetta3',[(.001,0),(3.2,0),(3.6,.5),(3.6,1.4),(1.2,2.6),(1.0,9),(.001,9)],mat('cromo_3',c=(.80,.81,.82),m=1.,r=.07)[0],48); ma.matrix_world=Matrix.Translation(v3(-6,118,44))@Vector((0,-.80,-.55)).rotation_difference(Vector((0,0,1))).to_matrix().to_4x4() if False else Matrix.Translation(v3(-6,119,45))@Matrix.Rotation(math.radians(180-54),4,'X'); ma['nome']='doccetta3'
    def anim(f): J.posa(f,1.,da=2); sp.posa(f,(-4,58,3),1. if f>7 else 0,vita=7.)
    return dict(n=60,anim=anim,camp=8,lastra=64,mobili=[J.o]+sp.o,mar=.03)
def sez3(cam=((2.2,0,22),(2.2,0,0),56,11,(2.2,0,0))):
    sala_sez(cam,(.62,.60,.57)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; bi,cr,gr,aq=T('pti2',(.90,.90,.88)),T('cro3',(.60,.62,.65)),T('pvc9',(.44,.45,.47)),T('acq1',(.16,.42,.52))
    polig(P,[(0,1.35),(.45,1.35),(.45,7),(0,7)],bi,0.,'vasca'); polig(P,[(0,-7),(.45,-7),(.45,-1.35),(0,-1.35)],bi,0.,'vasca')
    for s_ in (1,-1): polig(P,[(-.30,s_*.75),(-.30,s_*2.1),(-.06,s_*2.2),(-.06,s_*1.2),(2.4,s_*1.2),(2.4,s_*.75)],cr,-.004,'troppopieno'); 
    polig(P,[(.95,1.2),(.95,2.3),(1.35,2.3),(1.35,1.75),(4.6,1.75),(4.6,-7),(4.1,-7),(4.1,1.25),(2.4,1.25),(2.4,1.2)],gr,-.002,'gomito3'); polig(P,[(.95,-1.2),(.95,-2.3),(1.35,-2.3),(1.35,-1.75),(2.6,-1.75),(2.6,-7),(3.1,-7),(3.1,-1.2)],gr,-.002,'gomito3'); return P,T,aq
def gomma3(P,T,buona):
    go=T('gua6',(.72,.07,.05)) if buona else T('gomv',(.24,.17,.14)); O=[]
    for s_ in (1,-1): O.append(polig(P,[(.47,s_*1.30),(.93,s_*1.30),(.93,s_*2.2),(.47,s_*2.2)] if buona else [(.47,s_*1.32),(.72,s_*1.40),(.80,s_*1.8),(.66,s_*2.15),(.47,s_*2.05)],go,-.006,'guarnizione3'))
    return O
@ripresa
def g03_sezione():
    P,T,aq=sez3(); gomma3(P,T,False); W=[polig(P,[(-6,-7),(-.02,-7),(-.02,y),(-6,y)],aq,.02,'acqua') for y in np.linspace(-6.0,-.15,26)]; F_=[polig(P,[(-.3,-.74),(2.4,-.74),(2.7,-.60),(3.4,-1.6),(3.55,-y),(4.05,-y),(4.05,-.9),(3.4,-.10),(-.3,-.15)],aq,.012,'acqua') for y in np.linspace(1.8,6.9,8)]; L=[polig(P,[(.47,-1.30),(.93,-1.22),(.93,-1.36),(.84,-1.5),(.90,-2.35),(.92,-y),(.62,-y),(.60,-2.3),(.70,-1.45),(.47,-1.42)],aq,-.008,'perdita') for y in np.linspace(2.4,6.9,9)]
    def anim(f):
        k=sm(fra(f,4,44)); j=int(k*25); [setattr(o,'hide_render',i!=j) for i,o in enumerate(W)]; a=int(sm(fra(f,40,56))*7); [setattr(o,'hide_render',f<40 or i!=a) for i,o in enumerate(F_)]; b=int(sm(fra(f,50,72))*8); [setattr(o,'hide_render',f<50 or i!=b) for i,o in enumerate(L)]
    return dict(n=80,anim=anim,camp=8,lastra=48,mobili=W+F_+L,mar=.03)
@ripresa
def g03_buona():
    P,T,aq=sez3(); gomma3(P,T,True); polig(P,[(-6,-7),(-.02,-7),(-.02,-.15),(-6,-.15)],aq,.02,'acqua'); F_=[polig(P,[(-.3,-.74),(2.4,-.74),(2.7,-.60),(3.4,-1.6),(3.55,-y),(4.05,-y),(4.05,-.9),(3.4,-.10),(-.3,-.15)],aq,.012,'acqua') for y in np.linspace(1.8,6.9,8)]
    def anim(f): a=int(sm(fra(f,6,24))*7); [setattr(o,'hide_render',f<6 or i!=a) for i,o in enumerate(F_)]
    return dict(n=36,anim=anim,camp=8,lastra=48,mobili=F_,mar=.03)
@ripresa
def g03_svita():
    V,b=vasca3(C3T)
    def anim(f): t=min(1,max(0,fra(f,4,50))); s=sm(fra(f,52,70)); V.ghiera(t,(-16*s,4*s,8*s))
    return dict(n=76,anim=anim,camp=8,lastra=64,mobili=V.tr,mar=.03)
@ripresa
def g03_gomme():
    banco_b(((0,14,22),(0,-8.9,1),46,11,(0,-8.8,1)),False); go,_=mat('gom7',c=(.03,.03,.032),r=.55); ve,n=mat('gomv3',c=(.10,.085,.07),r=.9); t=n('ShaderNodeTexNoise',{'Scale':12.0,'Detail':8.0}); q=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=q.color_ramp.elements; e[0].position=.42; e[0].color=(.05,.045,.04,1); e[1].position=.62; e[1].color=(.50,.47,.42,1); n.su('Base Color',q.outputs[0]); a=cil('guarnizione3',[(1.7,0),(3.2,0),(3.3,.12),(3.3,.55),(3.2,.65),(1.7,.65)],go,72,True); a.matrix_world=Matrix.Translation(v3(4.8,-8.98,1)); a['nome']='gomma_nuova3'; V=[]; nu,k=96,10; rg=np.random.default_rng(3)
    for i in range(nu):
        t_=2*math.pi*i/nu; h=.34+.12*math.sin(2*t_+.5)+.05*math.sin(5*t_); w=.62+.14*math.sin(3*t_); 
        for j in range(k): u=2*math.pi*j/k; V.append(v3(-4.8+(2.45+w*math.cos(u)+.12*math.sin(2*t_))*math.cos(t_),-8.98+h*(1+math.sin(u))*.5+.02,1+(2.45+w*math.cos(u))*math.sin(t_)))
    o=oggetto('gomma_vecchia3',V,[(i*k+j,((i+1)%nu)*k+j,((i+1)%nu)*k+(j+1)%k,i*k+(j+1)%k) for i in range(nu) for j in range(k)],ve); o['nome']='gomma_vecchia3'; cr=[(.25,1.9),(2.4,3.1),(4.4,1.9)]; bu,_=mat('buio_p',c=(.006,.006,.006),r=1.); [tubo([v3(-4.8+r*math.cos(t_),-8.42+.03*math.sin(r*4),1+r*math.sin(t_)) for r in np.linspace(1.9,3.0,8)],.010,6,bu,'gomma_vecchia3').__setitem__('nome','gomma_vecchia3') for t_,_r in cr]; return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def g03_pulisci():
    V,b=vasca3(C3T); [setattr(o,'hide_render',True) for o in V.tr]; bu,_=mat('buio_p',c=(.006,.006,.006),r=1.); h=cil('foro3',[(.001,0),(2.6,0)],bu,40); h.matrix_world=Matrix.Translation(v3(70.4,45,36))@Matrix.Rotation(-math.pi/2-.12,4,'Y'); h['nome']='foro3'; rg=np.random.default_rng(2); ca_,_=mat('calc3',c=(.62,.60,.54),r=.9); G=[]
    for i in range(90): a=rg.uniform(0,2*math.pi); r=2.75+abs(rg.normal(0,.35)); G.append((tuple(v3(70.25-.12*r*math.sin(a),45+r*math.sin(a),36+r*math.cos(a))),rg.uniform(.05,.15)*K))
    c_=palline([g[0] for g in G],[g[1] for g in G],ca_,'calcare3',8,6); S=Svanisce([c_]); A_,s_=attrezzo('spugna')
    def anim(f): q=1-sm(fra(f,3,16))+sm(fra(f,60,74)); t=f*.26; s_.matrix_basis=W0@Matrix.Translation((69.0-13*q,45+2.4*math.sin(t)+3*q,36+2.4*math.cos(t)+8*q))@Matrix.Rotation(math.radians(84),4,'Z')@Matrix.Rotation(t*.3,4,'Y')@Matrix.Scale(.8,4); S.metti(1-sm(fra(f,18,56)))
    return dict(n=78,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.spugna')+[c_],mar=.03)
