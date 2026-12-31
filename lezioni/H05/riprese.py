
for _p in ('/home/claude/corso/lezioni/H04/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CH5=((60,68,72),(35.5,49.5,3),46,8,(36,50,5)); CH5S=((48,58,92),(23,46,34),42,8,(24,46,36))
def sotto5(cam=CH5,via=(),carico=False,scarico=False,torcia=(54,72,84)):
    Z=importa('H05',togli=('cas','telo'),nomi={'muro':'muro_cucina','muro_lato':'muro_casa'}); luce_bagno(); [Z.mostra(i,False) for i in tuple(via)+(() if carico else ('carico_lavast','carico_lavast.dado'))+(() if scarico else ('tubo_lavast','tubo_lavast.fasc')) if i in Z.P]; [Z.mostra(i,True) for i in (('carico_lavast','carico_lavast.dado') if carico else ())+(('tubo_lavast','tubo_lavast.fasc') if scarico else ()) if i in Z.P]; [Z.libera(i) for i in ('carico_lavast.dado','tubo_lavast.fasc') if i in Z.P and Z.P[i].parent is not None]; cam_cm(*cam); torcia_luce(torcia,cam[1],30); return Z
@ripresa
def h05_attacchi(): sotto5(((66,70,118),(29,45,14),44,9,(30,46,20))); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def h05_chiudi():
    Z=sotto5(CH5)
    def anim(f): Z.muovi('arresto_lav.comando',giri=-1.*sm(fra(f,4,42)))
    return dict(n=50,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('arresto_lav.comando'),mar=.03)
def carico5(Z,M):
    [Z.metti(i,M@Z.MW[i]) for i in ('carico_lavast',)]
@ripresa
def h05_carico():
    Z=sotto5(CH5,carico=True); [Z.libera(i) for i in ('carico_lavast','carico_lavast.dado')]; c=Vector(in_cm(Z.centro('carico_lavast.dado')))
    def anim(f):
        a=1-sm(fra(f,3,26)); t=1-min(1,max(0,fra1(f,26,62))); d=(1.5*a,-9*a-1.1*t,4*a); Z.metti('carico_lavast',Matrix.Translation(d)@Z.MW['carico_lavast']); Z.metti('carico_lavast.dado',Matrix.Translation(d)@Matrix.Translation(c)@Matrix.Rotation(-t*2*math.pi*2.4,4,'Y')@Matrix.Translation(-c)@Z.MW['carico_lavast.dado'])
    return dict(n=70,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('carico_lavast','carico_lavast.dado'),mar=.03)
@ripresa
def h05_tappo():
    sala_sez(((1.2,.2,19),(1.2,.2,0),56,11,(0,0,0)),(.055,.075,.095)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; bi,ta=T('pti2',(.86,.86,.84)),T('tap5',(.90,.62,.18)); O=[]
    for s_ in (1,-1): polig(P,[(-7,s_*2.0),(-3.2,s_*2.0),(-3.2,s_*1.15),(-1.2,s_*1.15),(-.9,s_*1.30),(-.3,s_*1.0),(0,s_*1.30),(.6,s_*1.0),(.9,s_*1.30),(1.5,s_*1.0),(1.8,s_*1.25),(2.6,s_*1.0),(2.6,s_*.72),(-3.0,s_*.72),(-3.0,s_*1.7),(-7,s_*1.7)],bi,0.,'att_lavast')
    A_=polig(P,[(-3.2,-.74),(-2.9,-.74),(-2.9,.74),(-3.2,.74)],ta,-.004,'tappo5'); B=[polig(P,[(-3.2,s_*.74),(-2.9,s_*.74),(-2.9,s_*.66),(-3.2,s_*.66)],ta,-.004,'tappo5') for s_ in (1,-1)]; ac=T('acc1',(.50,.52,.55)); pu=[polig(P,[(0,.62),(7,.62),(7,-.62),(0,-.62),(-.35,0)],ac,-.012,'punta5')]+[polig(P,[(k*1.0+.2,.62),(k*1.0+.55,.62),(k*1.0+1.05,-.62),(k*1.0+.70,-.62)],T('acs',(.30,.32,.35)),-.016,'punta5') for k in range(6)]; Mp=[(o,o.matrix_world.copy()) for o in pu]; rg=np.random.default_rng(3); tr=[polig(P,[(.10*math.cos(t)*(1+.5*math.sin(2*t)),.09*math.sin(t)) for t in np.linspace(0,6.28,8)[:-1]],ta,-.02,'truciolo5') for _ in range(9)]; Mt=[(o,o.matrix_world.copy(),rg.uniform(.0,1.),rg.uniform(-.5,.5)) for o in tr]
    def anim(f):
        s=sm(fra(f,4,20)); q=fra1(min(52,max(20,f)),20,52); b=sm(fra(f,54,68)); x=5.4*(1-s)-2.75+(-1.05)*q+8*b; [setattr(o,'matrix_world',Matrix.Translation(v3(x,.02*math.sin(f*2.4) if 20<f<52 else 0,0))@m0) for o,m0 in Mp]; ro=q>.55; A_.hide_render=ro; [setattr(o,'hide_render',not ro) for o in B]
        for o,m0,t,v in Mt: k=q*1.5-t; o.hide_render=not(20<f and k>0); o.matrix_world=Matrix.Translation(v3(-2.2+3.6*t*.8+k*1.2,-.45+v*.15,0))@m0
    return dict(n=74,anim=anim,camp=8,lastra=48,mobili=pu+tr+[A_]+B,mar=.03)
@ripresa
def h05_infila():
    Z=sotto5(CH5S,scarico=True); [Z.libera(i) for i in ('tubo_lavast','tubo_lavast.fasc')]; A_,c=attrezzo('cacciavite_taglio'); p=Vector(in_cm(Z.centro('tubo_lavast.fasc')))
    bpy.context.view_layer.update(); W=[o for o in Z.oggetti('tubo_lavast.fasc')]; V=np.concatenate([np.array([o.matrix_world@v.co for v in o.data.vertices]) for o in W])/K; vi=V[np.argmax(-V[:,1]+V[:,2]*.6)]; q0=Vector((vi[0],vi[2],-vi[1]))
    def anim(f):
        a=1-sm(fra(f,3,26)); M=Matrix.Translation((6.5*a,-2.4*a,2.4*a)); Z.metti('tubo_lavast',M@Z.MW['tubo_lavast']); s=1-sm(fra(f,20,34)); Z.metti('tubo_lavast.fasc',M@Matrix.Translation((2.6*s,-1.0*s,.8*s))@Z.MW['tubo_lavast.fasc']); e=1-sm(fra(f,36,46))+sm(fra(f,72,82)); c.matrix_basis=W0@Matrix.Translation(q0+Vector((3*e,5*e,10*e)))@Matrix.Rotation(math.radians(20),4,'Y')@Matrix.Rotation(math.radians(74),4,'X')@Matrix.Rotation(-fra1(min(72,max(46,f)),46,72)*2*math.pi*1.5,4,'Y')
    return dict(n=86,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('tubo_lavast','tubo_lavast.fasc')+A_.oggetti('a.cacciavite_taglio'),mar=.03)
def curva5(alta):
    sala_sez(((.8,.9,34),(.8,.9,0),50,11,(0,0,0)),(.055,.075,.095)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; ac,bi,gr,pi_,aq,sp=T('acc1',(.50,.52,.55)),T('pti2',(.90,.90,.88)),T('pvc9',(.44,.45,.47)),T('pia9',(.42,.30,.20)),T('acq1',(.16,.42,.52)),T('spo5',(.36,.34,.24)); polig(P,[(-11,6.6),(-8.4,6.6),(-8.4,7.2),(-11,7.2)],pi_,0.,'piano5'); polig(P,[(-1.6,6.6),(12,6.6),(12,7.2),(-1.6,7.2)],pi_,0.,'piano5')
    polig(P,[(-8.6,7.2),(-8.4,7.2),(-8.0,3.2),(-5.8,2.9),(-5.8,2.7),(-8.2,3.0),(-8.6,6.9)],ac,-.002,'lavello'); polig(P,[(-1.4,7.2),(-1.6,7.2),(-2.0,3.2),(-4.2,2.9),(-4.2,2.7),(-1.8,3.0),(-1.4,6.9)],ac,-.002,'lavello')
    polig(P,[(-5.9,2.7),(-5.6,2.7),(-5.6,-1.0),(-6.6,-1.2),(-6.6,-4.6),(-3.4,-4.6),(-3.4,-1.2),(-4.4,-1.0),(-4.4,.2),(-3.0,.2),(-3.0,.45),(-4.4,.45),(-4.4,2.7),(-4.1,2.7),(-4.1,.75),(-2.9,.75),(-2.9,-.1),(-4.1,-.1),(-4.1,-.9),(-3.1,-1.1),(-3.1,-4.9),(-6.9,-4.9),(-6.9,-1.1),(-5.9,-.9)],bi,0.,'sif_c')
    L=[(-3.0,.32),(-1.8,.32),(-.8,1.4),(-.3,5.2),(.6,6.2),(1.6,5.2),(2.2,0),(3.4,-3.2),(5.2,-3.6)] if alta else [(-3.0,.32),(-1.8,.2),(-.6,-1.0),(1.0,-2.6),(3.0,-3.4),(5.2,-3.6)]; C=curva([Vector((x,y,0)) for x,y in L],.12,.3); C=[(v.x,v.y) for v in C]; N=[]
    for i,(x,y) in enumerate(C): a=C[max(0,i-1)]; b=C[min(len(C)-1,i+1)]; d=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; N.append((-(b[1]-a[1])/d,(b[0]-a[0])/d))
    st=lambda r0,r1,i0=0,i1=None: [(C[i][0]+N[i][0]*r0,C[i][1]+N[i][1]*r0) for i in range(i0,i1 or len(C))]+[(C[i][0]+N[i][0]*r1,C[i][1]+N[i][1]*r1) for i in range((i1 or len(C))-1,i0-1,-1)]
    polig(P,st(.42,.60),gr,-.004,'tubo_lavast'); polig(P,st(-.42,-.60),gr,-.004,'tubo_lavast'); polig(P,[(5.2,-5.6),(11.5,-5.6),(11.5,3.8),(5.2,3.8)],T('mac5',(.74,.75,.76)),.012,'lavastoviglie5'); polig(P,[(5.6,-5.2),(11.1,-5.2),(11.1,3.4),(5.6,3.4)],T('mac6',(.30,.32,.34)),.008,'lavastoviglie5'); [polig(P,[(6.2+k*1.5+1.05*math.cos(t)*.30,.4+1.05*math.sin(t)) for t in np.linspace(0,6.28,22)[:-1]],bi,.004,'piatti5') for k in range(3)]; polig(P,[(5.7,-1.2),(11.0,-1.2),(11.0,-1.4),(5.7,-1.4)],T('acs',(.30,.32,.35)),.004,'lavastoviglie5')
    polig(P,[(-7.9,3.0),(-5.6,2.7),(-5.6,-1.0),(-6.6,-1.2),(-6.6,-4.6),(-3.4,-4.6),(-3.4,-1.2),(-4.4,-1.0),(-4.4,2.7),(-2.1,3.0),(-1.75,5.6),(-8.25,5.6)],sp,.006,'acqua_sporca'); n=len(C); W=[polig(P,st(.42,-.42,0,max(2,int(n*u))),sp,-.001,'acqua_sporca') for u in (np.linspace(.04,.13,4) if alta else np.linspace(.05,1.,14))]; Q=[] if alta else [polig(P,[(5.6,-5.2),(11.1,-5.2),(11.1,-5.2+h),(5.6,-5.2+h)],sp,.002,'acqua_sporca') for h in np.linspace(.25,1.9,8)]
    def anim(f):
        u=sm(fra(f,5,40 if not alta else 16)); j=int(u*(len(W)-1)); [setattr(o,'hide_render',f<5 or i!=j) for i,o in enumerate(W)]; v=fra1(f,40,66); [setattr(o,'hide_render',v<=0 or i!=min(7,int(v*8))) for i,o in enumerate(Q)]
    return dict(anim=anim,camp=8,lastra=48,mobili=W+Q,mar=.03)
@ripresa
def h05_basso(): return dict(n=72,**curva5(False))
@ripresa
def h05_alto(): return dict(n=30,**curva5(True))
@ripresa
def h05_fatto(): sotto5(((66,70,118),(29,45,14),44,9,(30,46,20)),carico=True,scarico=True); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
