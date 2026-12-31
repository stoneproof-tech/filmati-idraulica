
for _p in ('/home/claude/corso/lezioni/B16/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
G5_A=((21,112,78),(1.8,92.8,4),48,8,(0,94,5)); G5_V=((17,112,52),(1.2,98.6,5.5),50,8,(0,98,7)); PIENA=lambda S: nascondi5(S,('valvola_generale','leva_generale'))
def cala5(k=.58):
    for l in bpy.data.lights: l.energy*=k
    bg=next(n for n in bpy.context.scene.world.node_tree.nodes if n.type=='BACKGROUND'); bg.inputs[1].default_value*=k
def gen5(cam=((21,112,78),(1.8,92.8,4),48,8,(0,94,5))): S=generale(cam); cala5(); return S
def nascondi5(S,N):
    for o in list(bpy.data.objects):
        if o.get('nome') in N: o.hide_render=True
@ripresa
def a05_dove(): gen5(((22,108,93),(-1.0,91.0,4),47,9,(0,92,5))); return dict(n=1,anim=lambda f:None,camp=18,lastra=88)
@ripresa
def a05_lungo():
    S=gen5(G5_V)
    def anim(f): S.posa(sm(fra(f,10,40))); S.gir.rotation_euler=(math.pi/2,min(f,28)*.3,0)
    return dict(n=52,anim=anim,camp=8,lastra=52,mobili=[S.leva],mar=.03)
@ripresa
def a05_sfera():
    sala_sez(((0,0,17.5),(0,0,0),56,11,(0,0,0)),(.62,.60,.57)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; ot=T('ott5',(.80,.58,.20)); pl=T('ptf5',(.93,.93,.91)); pa=T('pal5',(.62,.64,.67)); aq=T('acq1',(.16,.42,.52)); vu=T('vuo5',(.40,.39,.37)); ro=T('lev5',(.72,.05,.03)); bu=.95; R=1.95
    for s_ in (1,-1):
        polig(P,[(-6,s_*bu),(-2.75,s_*bu),(-2.75,s_*1.35),(-2.2,s_*2.12),(2.2,s_*2.12),(2.75,s_*1.35),(2.75,s_*bu),(6,s_*bu),(6,s_*1.45),(3.6,s_*1.45),(3.1,s_*2.65),(-3.1,s_*2.65),(-3.6,s_*1.45),(-6,s_*1.45)],ot,0.,'valvola_t')
        for q in (1,-1): polig(P,[(q*2.75,s_*bu),(q*2.75,s_*1.35),(q*2.22,s_*2.08),(q*1.10,s_*1.62),(q*1.72,s_*bu)],pl,-.003,'sede5')
    polig(P,[(-6,-bu),(-1.7,-bu),(-1.95,0),(-1.7,bu),(-6,bu)],aq,.03,'acqua'); dx=polig(P,[(1.7,-bu),(6,-bu),(6,bu),(1.7,bu),(1.95,0)],aq,.03,'acqua'); polig(P,[(1.6,-bu),(6,-bu),(6,bu),(1.6,bu)],vu,.05,'tubo_vuoto'); a0=math.degrees(math.asin(bu/R)); B=[polig(P,arco(R,a0,180-a0,40),pa,-.006,'palla5'),polig(P,arco(R,-180+a0,-a0,40),pa,-.006,'palla5')]; f1=polig(P,arco(R,-a0,a0,14)+arco(R,180-a0,180+a0,14),aq,-.002,'acqua'); lv=polig(P,[(-.5,-.42),(.4,-.50),(1.4,-.36),(4.9,-.44),(5.35,-.22),(5.35,.22),(4.9,.44),(1.4,.36),(.4,.50),(-.5,.42)],ro,-.55,'leva_generale'); ma=lv.material_slots[0].material; M=[(o,o.matrix_world.copy()) for o in B+[f1,lv]]; fr=T('fre12',(.80,.92,.96)); F=[]
    try: ma.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.62
    except Exception as e: print('alfa',e)
    for i in range(7): q=polig(P,[(-.7,.08),(.2,.08),(.2,.24),(.7,0),(.2,-.24),(.2,-.08),(-.7,-.08)],fr,-.01,'freccia16'); F.append((q,q.matrix_world.copy(),-6+i*1.9))
    def anim(f):
        t=sm(fra(f,26,52)); R_=Matrix.Rotation(math.radians(90)*t,4,'Y'); [setattr(o,'matrix_world',R_@m0) for o,m0 in M]; c=min(f,34)*.075*1.0+0; sp=(min(f,40)*.095)%1.9; ch=t>.55; dx.hide_render=t>.97
        for q,m0,x in F: xx=x+sp; q.matrix_world=Matrix.Translation(v3(xx,0,0))@m0; q.hide_render=not(-5.6<xx<5.6) or (ch and xx>-2.4) or (t>.15 and abs(xx)<2.4)
    return dict(n=62,anim=anim,camp=8,lastra=44,mobili=B+[f1,lv,dx]+[q for q,_,_ in F],mar=.03)
def volantino5(cam=G5_V):
    S=gen5(cam); nascondi5(S,('valvola_generale','leva_generale')); br,n=mat('bronzo5',c=(.50,.36,.17),m=1.,r=.42); t=n('ShaderNodeTexNoise',{'Scale':18.0,'Detail':6.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.25,'Distance':.02}); n.su('Normal',b.outputs[0]); ro,_=mat('vol5',c=(.60,.03,.02),r=.36,coat=.4); O=[]
    for y0 in (-4.6,2.6): o=cil('valvola_generale',[(.001,y0),(1.80,y0),(1.95,y0+.12),(1.95,y0+1.9),(1.80,y0+2.),(.001,y0+2.)],br,8,False,False); o.matrix_world=Matrix.Translation(v3(0,98,4.5)); O.append(o)
    o=cil('valvola_generale',[(.001,-2.7),(1.4,-2.7),(1.8,-1.8),(2.05,0),(1.8,1.8),(1.4,2.7),(.001,2.7)],br,48); o.matrix_world=Matrix.Translation(v3(0,98,4.5)); O.append(o); X=Matrix.Translation(v3(0,98,4.5))@Matrix.Rotation(math.pi/2,4,'X')
    for P_,k in (([(.001,1.0),(1.75,1.0),(1.75,2.6),(1.5,2.9),(.001,2.9)],48),([(.001,2.9),(1.45,2.9),(1.45,3.9),(1.3,4.0),(.001,4.0)],6),([(.001,4.0),(.95,4.0),(.95,4.8),(.8,4.95),(.001,4.95)],6),([(.001,4.9),(.38,4.9),(.38,6.9),(.001,6.9)],24)): o=cil('valvola_generale',P_,br,k,False,k>12); o.matrix_world=X; O.append(o)
    W=[]; n1,n2=72,14; V=[v3(0,0,0)]*0; R0,r0=3.5,.42
    for i in range(n1):
        a=2*math.pi*i/n1; ond=1+.045*math.cos(a*10)
        for j in range(n2): u=2*math.pi*j/n2; V.append(((R0*ond+r0*math.cos(u))*math.cos(a)*K,(R0*ond+r0*math.cos(u))*math.sin(a)*K,r0*math.sin(u)*K))
    W.append(oggetto('leva_generale',V,[(i*n2+j,((i+1)%n1)*n2+j,((i+1)%n1)*n2+(j+1)%n2,i*n2+(j+1)%n2) for i in range(n1) for j in range(n2)],ro))
    for k in range(4): a=math.pi/2*k+.3; W.append(tubo([(.5*math.cos(a)*K,.5*math.sin(a)*K,-.03),(3.4*math.cos(a)*K,3.4*math.sin(a)*K,0)],.040,16,ro,'leva_generale'))
    W.append(cil('leva_generale',[(.001,-.7),(.85,-.7),(.95,-.5),(.95,.35),(.75,.5),(.001,.5)],ro,32)); W.append(cil('leva_generale',[(.001,.5),(.42,.5),(.42,.85),(.001,.9)],mat('nichel4',c=(.66,.64,.60),m=1.,r=.22)[0],6,False,False)); g=gruppo_t(W,None); [q.__setitem__('nome','valvola_generale') for q in O]; [q.__setitem__('nome','leva_generale') for q in W]; S.giro=lambda a: setattr(g,'matrix_world',Matrix.Translation(v3(0,98,11.2))@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(-math.radians(a),4,'Z')); S.giro(0); S.W=W; return S
@ripresa
def a05_rotella():
    S=volantino5(((18,113,58),(1.0,98.4,6),50,8,(0,98,10)))
    def anim(f): S.giro(1080*fra(min(62,max(4,f)),4,62)); S.gir.rotation_euler=(math.pi/2,min(f,50)*.3*(1-.6*fra(min(f,50),0,50)),0)
    return dict(n=68,anim=anim,camp=8,lastra=52,mobili=S.W,mar=.03)
@ripresa
def a05_dura():
    S=gen5(G5_V)
    A_=[(0,0.),(8,.06),(16,.02),(26,.14),(35,.05),(47,.32),(56,.16),(80,1.0)]
    def anim(f):
        t=1.0
        for (f0,v0),(f1,v1) in zip(A_,A_[1:]):
            if f0<=f<=f1: t=v0+(v1-v0)*sm(fra(f,f0,f1)); break
        S.posa(t)
    return dict(n=88,anim=anim,camp=8,lastra=52,mobili=[S.leva],mar=.03)
def prolunga5():
    z=zinco_b(); T=cil('tubo_prolunga',[(1.35,5.0),(1.62,5.0),(1.68,5.1),(1.68,33),(1.35,33)],z,40,True); return T
@ripresa
def a05_prolunga():
    S=gen5(((24,116,84),(3.5,101,6),46,8,(0,98,8))); T=prolunga5(); per=esag(.045,0,.03,mat('rotto5',c=(.70,.62,.42),m=1.,r=.55)[0],nome='perno_rotto'); per.rotation_euler=(math.pi/2,0,0); per.location=v3(0,98,8.55); per['nome']='perno_rotto'; per.hide_render=True; M0=lambda t: Matrix.Translation(v3(0,98,8.6))@Matrix.Rotation(math.radians(90)*t,4,'Y'); O=Matrix.Translation(Vector((0,-.04,0)))
    def anim(f):
        e=1-sm(fra(f,3,22)); k=.20*sm(fra(f,26,48)); S.posa(k); T.matrix_world=M0(k)@O@Matrix.Translation(Vector((0,0,2.2*e)))
        if f>=48:
            u=(f-48)/24.; d=Vector((.25*u+.6*u*u,-.9*u,-4.9*u*u)); R=Matrix.Rotation(1.2*u,4,'Y')@Matrix.Rotation(-.5*u,4,'X'); S.leva.matrix_world=Matrix.Translation(d)@M0(k)@R; T.matrix_world=S.leva.matrix_world@O; per.hide_render=False
    return dict(n=74,anim=anim,camp=8,lastra=52,mobili=[S.leva,T],mar=.03)
@ripresa
def a05_cartellino():
    S=gen5(((15,109,46),(3.4,99.5,8),50,8,(0,99,9))); S.posa(0); gi,_=mat('cart5',c=(.86,.62,.03),r=.45); ne,_=mat('nero12',c=(.02,.02,.02),r=.5); sp,_=mat('spago5',c=(.55,.42,.25),r=.8); c=scatola('cartellino',(0,0,-.30),(.86,.018,.56),gi,.02); L=[]
    for t,y,h in (('ACQUA',-.17,.17),('DI CASA',-.40,.15)): L.append(testo12(t,h,ne,Matrix.Translation((0,-.012,y))@Matrix.Rotation(math.pi/2,4,'X'),'cartellino'))
    s_=tubo([(.125*math.sin(a)*(1-.35*math.cos(a)),-.012-.10*(1-math.cos(a))*.2,.09-.13*math.cos(a)) for a in np.linspace(0,2*math.pi,41)],.0085,10,sp,'spago'); g=gruppo_t([c,s_]+L,None); [o.__setitem__('nome','cartellino') for o in [c,s_]+L]
    def anim(f): e=1-sm(fra(f,3,24)); a=.30*math.exp(-max(0,f-24)*.07)*math.cos(max(0,f-24)*.38)*(f>24)+.3*(f<=24)*e; g.matrix_world=Matrix.Translation(v3(0+5*e,104.6-2.0*e,10.75+13*e))@Matrix.Rotation(a,4,'Y')
    return dict(n=74,anim=anim,camp=8,lastra=56,mobili=[c,s_]+L,mar=.03)
@ripresa
def a05_riapri():
    S=gen5(G5_V); S.posa(1)
    def anim(f): S.posa(1-fra(min(66,max(4,f)),4,66)); S.gir.rotation_euler=(math.pi/2,max(0,f-20)*.12,0)
    return dict(n=72,anim=anim,camp=8,lastra=52,mobili=[S.leva],mar=.03)
@ripresa
def a05_sbuffi():
    Z=importa('D02',togli=('asciugamano','lavabo.acqua','lavabo.mulinello')); luce_bagno(); cam_cm(*C_APRE); J=getto_vasca(); leva_alza(Z,.35)
    def anim(f):
        b=(f%17); on=f>=62 or (b<9 and f>4); fo=(.45+.45*math.sin(f*2.1)**2) if f<62 else .55; te=1 if f>=62 else min(1,max(.03,b/3.)); getto_vasca_posa(J,f,fo if on else 0,testa=te,coda=0 if f>=62 or b<6 else (b-6)/3.)
    return dict(n=92,anim=anim,camp=10,lastra=52,mobili=[J[0][0]]+J[1],mar=.025)
