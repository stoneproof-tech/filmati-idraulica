
for _p in ('/home/claude/corso/lezioni/B15/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
B16_V=((4.6,11,26),(2.4,-.2,0),48,8,(2,.4,1)); B16_L=((9,16,40),(4.0,.2,0),46,9,(2.5,.4,1)); FA=.72; FG=FA+3.22; FC=FG+.30; FD=FA+2.35
def vecchio16(cam,buco=True):
    banco_b(cam,True,-15.); m=m_ruggine16(); O=[cil('tubo_b',[(.80,-30),(1.065,-30),(1.065,1.2),(.80,1.2)],m,72,True)]; lungo_x(O); [nm(o,'tubo_b') for o in O]; ra=m_rame(True); R=[cil('raccordo16',[(1.09,.2),(1.42,.2),(1.50,.3),(1.50,1.9),(1.42,2.0),(1.05,2.2)],ra,8,False,False),cil('raccordo16',[(1.05,2.1),(1.02,2.4),(1.02,4.0),(.90,4.05)],ra,56,False)]; lungo_x(R); [nm(o,'raccordo16') for o in R]; T=rame_x(3.9,26,'tubo_rame')
    if buco:
        rg=np.random.default_rng(5); br,n=mat('bolla16',c=(.30,.10,.035),r=.95); t=n('ShaderNodeTexNoise',{'Scale':30.0,'Detail':6.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.9,'Distance':.03}); n.su('Normal',b.outputs[0]); a0=math.radians(38); C=[];Q=[]
        for i in range(26): a=a0+rg.normal(0,.26); x=-1.9+rg.normal(0,.42); d=rg.uniform(.10,.26)*math.exp(-abs(a-a0)*1.2); C.append(tuple(v3(x,1.03*math.sin(a),1.03*math.cos(a)))); Q.append(d*K)
        palline(C,Q,br,'buco16'); q=palline([tuple(v3(-1.9,1.09*math.sin(a0),1.09*math.cos(a0)))],[.17*K],mat('buio_p',c=(.006,.006,.006),r=1.)[0],'buco16')
    return a0 if buco else 0.
@ripresa
def b16_buco():
    a0=vecchio16(((3.0,9.5,25),(-.6,-2.4,0),46,9,(-1.9,.6,.9))); w,n=mat('acq_b2',c=(.62,.84,.95),r=.02); n.b.inputs['Transmission Weight'].default_value=.9; n.b.inputs['IOR'].default_value=1.333; G=Gocce((12,32,52,72),.23,w,'perdita',7.4); po=pozza_b(-1.6,1.4,3.0); d=palline([(0,0,0)],[.25*K],w,'perdita',20,14); ru=palline([tuple(v3(-1.9,1.10*math.sin(a),1.10*math.cos(a))) for a in np.linspace(a0-.05,-math.pi/2+.1,26)],[.10*K]*26,w,'perdita')
    def anim(f): G.metti(f,(-1.9,-1.22,.2)); g=((f+8)%20)/20.; d.location=v3(-1.9,-1.16-.12*g,.2); k=.45+.55*g; d.scale=(k,k,k*1.2); k=.75+.35*f/90.; po.scale=(k,k,1)
    return dict(n=90,anim=anim,camp=10,lastra=64,mobili=G.oggetti+[d,po],mar=.04)
def sez16(cam,L=9.): sala_sez(cam,(.62,.60,.57)); return Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)),tinta_taglio
FER16,RAM16,ACQ16=(.36,.38,.41),(.78,.36,.18),(.16,.42,.52)
@ripresa
def b16_pila():
    P,T=sez16(((0,0,15.5),(0,0,0),58,11,(0,0,0))); fe,ra,aq=T('fe16',FER16),T('ra16',RAM16),T('acq1',ACQ16); polig(P,[(-6,-1.15),(6,-1.15),(6,1.15),(-6,1.15)],aq,.04,'acqua'); 
    for s_ in (1,-1): polig(P,[(0,s_*1.15),(6,s_*1.15),(6,s_*1.65),(0,s_*1.65)],ra,0.,'rame16')
    N_=12; F=[]
    for i in range(N_+1): k=i/N_; F.append([polig(P,[(-6,s_*1.15)]+[(-6+6*j/24,s_*(1.15+.52*k*math.exp(-((-6+6*j/24)+.9)**2/1.1)*(1+.12*math.sin(j*2.3)))) for j in range(1,25)]+[(0,s_*1.65),(-6,s_*1.65)],fe,0.,'ferro16') for s_ in (1,-1)])
    pu=T('par16',(.20,.075,.035)); rg=np.random.default_rng(2); D=[]
    for i in range(54): q=polig(P,[(.065*math.cos(t),.065*math.sin(t)) for t in np.linspace(0,2*math.pi,9)[:-1]],pu,-.02-.0004*i,'particelle16'); D.append((q,q.matrix_world.copy(),rg.uniform(8,56),rg.normal(-.9,.55),rg.choice((-1,1)),rg.uniform(.5,1.1),rg.uniform(.5,1.6)))
    def anim(f):
        k=sm(fra(f,8,66)); j=int(round(k*N_)); [setattr(o,'hide_render',i!=j) for i,q in enumerate(F) for o in q]
        for q,m0,t,x,s_,vy,vx in D: u=(f-t)/22.; q.hide_render=not(0<=u<=1.6); q.matrix_world=Matrix.Translation(v3(x+vx*u+.12*math.sin(u*6+x),s_*(1.22-vy*u),0))@m0
    return dict(n=78,anim=anim,camp=8,lastra=44,mobili=[o for q in F for o in q]+[d[0] for d in D],mar=.03)
def verso16(giusto):
    P,T=sez16(((0,0,16.5),(0,0,0),58,11,(0,0,0))); fe,ra,aq=T('fe16',FER16),T('ra16',RAM16),T('acq1',ACQ16); polig(P,[(-7,-1.05),(7,-1.05),(7,1.05),(-7,1.05)],aq,.04,'acqua'); a,b=(fe,ra) if giusto else (ra,fe)
    for s_ in (1,-1): polig(P,[(-7,s_*1.05),(-.45,s_*1.05),(-.45,s_*1.5),(-7,s_*1.5)],a,0.,'ferro16' if giusto else 'rame16'); polig(P,[(.45,s_*1.05),(7,s_*1.05),(7,s_*1.5),(.45,s_*1.5)],b,0.,'rame16' if giusto else 'ferro16'); polig(P,[(-.45,s_*1.05),(.45,s_*1.05),(.45,s_*1.7),(-.45,s_*1.7)],T('pla16',(.90,.90,.88)),-.004,'plastica16')
    fr=T('fre12',(.80,.92,.96)); F=[]
    for x0 in (-5.5,-1.8,1.9,5.6): q=polig(P,[(x0-.8,.09),(x0+.3,.09),(x0+.3,.26),(x0+.8,0),(x0+.3,-.26),(x0+.3,-.09),(x0-.8,-.09)],fr,-.01,'freccia16'); F.append((q,q.matrix_world.copy()))
    D=[]; B=[]
    if not giusto:
        pu=T('pra16',(.92,.46,.20)); rg=np.random.default_rng(8)
        for i in range(44): q=polig(P,[(.075*math.cos(t),.075*math.sin(t)) for t in np.linspace(0,2*math.pi,9)[:-1]],pu,-.02-.0004*i,'particelle16'); D.append((q,q.matrix_world.copy(),rg.uniform(0,38),rg.uniform(-6.5,-.8),rg.uniform(1.0,5.6),rg.choice((-1,1)),rg.uniform(.2,.8)))
        bu=T('bug16',(.16,.055,.025))
        for i,(x,s_) in enumerate(((1.7,1),(3.1,-1),(4.4,1),(2.4,-1),(5.2,-1),(3.7,1))): B.append([polig(P,[(x+.30*k*math.cos(t),s_*(1.05+.42*k*max(0,math.sin(t)))) for t in np.linspace(0,math.pi,12)],bu,-.008,'buco16') for k in (.4,.7,1.)])
    def anim(f):
        d=((f%30)/30.)*3.7; [setattr(q,'matrix_world',Matrix.Translation(v3(d,0,0))@m0) for q,m0 in F]
        for q,m0,t,x0,x1,s_,y in D: u=min(1,max(0,(f-t)/24.)); q.hide_render=f<t; yy=s_*(y+(1.0-y)*max(0,(u-.55)/.45)); q.matrix_world=Matrix.Translation(v3(x0+(x1-x0)*u,yy if u>0 else s_*1.0,0))@m0
        for i,q in enumerate(B): k=(f-34-4*i)/8.; [setattr(o,'hide_render',not(k>j and (k<=j+1 or j==2))) for j,o in enumerate(q)]
    return dict(n=74,anim=anim,camp=8,lastra=44,mobili=[q for q,_ in F]+[d[0] for d in D]+[o for q in B for o in q],mar=.03)
@ripresa
def b16_giusto(): return verso16(True)
@ripresa
def b16_sbagliato(): return verso16(False)
@ripresa
def b16_ordine():
    banco_b(((3.4,5.8,26),(3.1,-6.8,2.6),47,10,(2.8,-7,4)),True,-13.); tubo_ferro_b(); J=Diel16(); R=lambda x,z,g: Matrix.Translation(v3(x,0,z))@Matrix.Rotation(math.radians(g),4,'Z'); S=lambda k,x,y,z,g: setattr(J.g[k],'matrix_world',Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(g),4,'Z')@Matrix.Rotation(math.pi/2,4,'Y')); S('A',-4.4,-7.58,4.8,-14); J.g['G'].matrix_world=Matrix.Translation(v3(.8,-8.98,4.4)); J.g['B'].matrix_world=Matrix.Translation(v3(3.4,-9.0-1.30+.02,2.0)); S('D',5.0,-7.1,4.6,-14); S('C',9.6,-7.48,3.6,-14); return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
def ferro16(cam=B16_V,mor=-10.,canapa=True):
    banco_b(cam,True,mor); tubo_ferro_b()
    if canapa: canapa1(); pasta1(1)
@ripresa
def b16_avvita():
    ferro16(((7,15,34),(2.6,1.0,1),46,8,(2,.4,1))); J=Diel16(); [setattr(o,'hide_render',True) for o in J.G+J.C+J.D+J.B]; A_,c=attrezzo('chiave_rullino')
    def anim(f):
        if f<28: e=1-sm(fra(f,2,26)); J.posa('A',1.76+11*e,0,2.5*e,3*e)
        else:
            t=fra(min(74,max(30,f)),30,74); T=[(92,108),(118,134)]; g=sum(sm(fra(f,a,b)) for a,b in T)/2; r=sm(fra(f,108,118)); J.posa('A',1.76-.54*t-(1.22-FA)*g,1080*t+150*g); v=1-sm(fra(f,78,90))+sm(fra(f,138,150)); chiave_x(c,1.22-(1.22-FA)*g+.92,-70+75*(2*g)-75*r,(1*v,5*v,10*v))
        [setattr(o,'hide_render',f<77) for o in A_.oggetti('a.chiave_rullino')]
    return dict(n=154,anim=anim,camp=8,lastra=52,mobili=lambda f: J.A+(A_.oggetti('a.chiave_rullino') if f>76 else []),mar=.03)
def base16(J,cam=B16_L,cana=True): ferro16(cam,canapa=cana); J.posa('A',FA,30)
@ripresa
def b16_plastica():
    J=Diel16(); base16(J); T=rame_x(FC+.5,FC+20,'tubo_rame',False); B=[(o,o.matrix_world.copy()) for o in T]
    def anim(f):
        e=1-sm(fra(f,3,24)); J.posa('G',FG+9*e,0,2.0*e,4*e); u=1-sm(fra(f,34,62)); x=9*u; J.posa('C',FC+x,0,1.2*u,2.5*u); [setattr(o,'matrix_world',Matrix.Translation(v3(x,1.2*u,2.5*u))@b) for o,b in B]; xd=FD+1.95+x; J.posa('D',xd,0,1.2*u,2.5*u); J.posa('B',xd,0,1.2*u,2.5*u)
    return dict(n=70,anim=anim,camp=8,lastra=52,mobili=J.G+J.C+J.D+J.B+T,mar=.03)
@ripresa
def b16_dado():
    J=Diel16(); base16(J,((9,17,41),(3.4,1.0,1),45,9,(2.5,.4,1))); rame_x(FC+.5,FC+20,'tubo_rame',False); J.posa('G',FG); J.posa('C',FC); c1=attrezzo('chiave_rullino'); c2=attrezzo('giratubi'); K1=c1[0].oggetti('a.chiave_rullino')+c2[0].oggetti('a.giratubi')
    def anim(f):
        t=fra(min(52,max(6,f)),6,52); T=[(76,92),(102,118)]; g=sum(sm(fra(f,a,b)) for a,b in T)/2; r=sm(fra(f,92,102)); x=FD+1.95-1.75*t-.20*g; w=900*t+130*g; J.posa('D',x,w); J.posa('B',x,w); q1=1-sm(fra(f,54,66))+sm(fra(f,124,136)); q2=1-sm(fra(f,60,74))+sm(fra(f,120,132)); chiave_x(c1[1],FA+.92,97,(-3*q1,4*q1,-12*q1)); chiave_x(c2[1],x+.95,-62+65*(2*g)-65*r,(2*q2,6*q2,9*q2)); [setattr(o,'hide_render',f<53) for o in K1]
    return dict(n=140,anim=anim,camp=8,lastra=50,mobili=lambda f: J.D+J.B+(K1 if f>52 else []),mar=.03)
def sez16d(cam,rotto=False):
    sala_sez(cam,(.62,.60,.57)); P=Piano((0,0,0),(0,-1,0),(1,0,0),(0,0,-1)); T=tinta_taglio; z=zinco_b(); ra=m_rame(False); bi,_=mat('nylon16',c=(.88,.88,.86),r=.38,sss=.06); fe,rm=T('fe16',FER16),T('ra16',RAM16); pl=T('pla16',(.93,.93,.90)); f0=FA
    giro(P,[(.80,-8),(1.065,-8),(1.065,1.72),(.80,1.72)],0,0,0,z,T('fe16b',(.27,.29,.32)),'tubo_b',56); giro(P,[(1.07,f0),(1.62,f0),(1.62,f0+1.88),(1.64,f0+1.9),(1.64,FG-.02),(.82,FG-.02),(.82,f0+1.6),(1.07,f0+1.5)],0,0,0,z,fe,'meta16',56); giro(P,[(.86,FG),(1.60,FG),(1.60,FC),(.86,FC)],0,0,0,bi,pl,'plastica16',56); giro(P,[(.80,FC),(1.52,FC),(1.52,FC+.34),(1.10,FC+.42),(.92,FC+.62),(.90,FC+1.0),(.90,14),(.80,14)],0,0,0,ra,rm,'codolo16',56)
    d=FD; giro(P,[(1.72,d),(2.18,d),(2.18,d+1.75),(1.80,d+1.95),(1.30,d+1.95),(1.30,d+1.70),(1.72,d+1.62)],0,0,0,z,T('da16',(.46,.49,.53)),'dado16',56); giro(P,[(1.54,d+1.22),(1.70,d+1.22),(1.70,d+1.60),(1.28,d+1.68),(1.28,d+2.35),(.93,d+2.35),(.93,d+1.72),(1.12,d+1.60),(1.54,d+1.54)],0,0,0,bi,pl,'plastica16',56); return P,T
@ripresa
def b16_dentro(): sez16d(((3.6,.35,13.5),(3.6,.1,0),54,11,(3.6,0,0))); return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
@ripresa
def b16_rotto():
    J=Diel16(); base16(J,((8.6,5.6,14.5),(5.3,-.1,0),54,9,(5.6,.6,1.2))); rame_x(FC+.5,FC+20,'tubo_rame',False); J.posa('G',FG); J.posa('C',FC); J.posa('D',FD,30); bi=J.G[0].material_slots[0].material; [setattr(o,'hide_render',True) for o in J.B]; X=FD+1.9
    for a0,a1,dx,dr,k in ((-60,28,.05,.0,1),(34,118,.22,.10,2),(124,205,.0,.0,3),(212,292,.12,.04,4)): o=giro_ap('plastica16',[(1.00,0),(1.24,0),(1.24,.55),(1.00,.55)],bi,a0,a1,20); o['nome']='plastica16'; w=math.radians((a0+a1)/2); o.matrix_world=Matrix.Translation(v3(X+dx,-dr*math.cos(w),dr*math.sin(w)))@Matrix.Rotation(.10*(k-2.5),4,'Y')@Matrix.Rotation(math.pi/2,4,'Y')
    o=giro_ap('plastica16',[(1.00,0),(1.24,0),(1.24,.5),(1.00,.5)],bi,20,70,14); o['nome']='plastica16'; o.matrix_world=Matrix.Translation(v3(6.0,-8.9,2.6))@Matrix.Rotation(.2,4,'X'); return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
@ripresa
def b16_carta():
    J=Diel16(); base16(J,((6.5,13,32),(3.4,-.2,0),46,8,(2.5,.4,1))); rame_x(FC+.5,FC+20,'tubo_rame',False); J.posa('G',FG); J.posa('C',FC); J.posa('D',FD,30); J.posa('B',FD,30); o,bagna_=carta1(); bagna_(-1.)
    def anim(f): s=1-sm(fra(f,3,24)); m=sm(fra(f,30,48)); o.location=v3(.6+4.6*m+7*s,.0+3*s,2.9+8*s); o.rotation_euler=(-.10,.04+.10*math.sin(f*.4)*(1-s),.06); o.scale=(.33,.33,.33)
    return dict(n=54,anim=anim,camp=8,lastra=52,mobili=[o],mar=.04)
