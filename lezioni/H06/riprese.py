
for _p in ('/home/claude/corso/lezioni/H05/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CH6=((-22,62,100),(-41,45,20),44,8,(-42,46,24)); CH6A=((-14,74,88),(-41,55,20),46,8,(-42,56,24)); CH6R=((22,116,74),(-10,96,14),44,8,(-10,98,16))
def sotto6(cam=CH6,via=(),torcia=(-10,74,88)):
    Z=importa('H06',togli=('cas','telo'),nomi={'muro':'muro_cucina','muro_lato':'muro_casa'}); luce_bagno(); [Z.mostra(i,False) for i in via if i in Z.P]; [Z.libera(i) for i in ('filtro_sl.bicchiere','filtro_sl.cartuccia','filtro_sl.oring') if i in Z.P and Z.P[i].parent is not None]; cam_cm(*cam); torcia and torcia_luce(torcia,cam[1],30); return Z
def etichetta6(Z,righe,y=43.,w=8.0,h=5.2,ora=None,cam=(-22,100)):
    a0=math.atan2(cam[0]+42,cam[1]-20); et,_=mat('eti6',c=(.88,.87,.82),r=.6); ne,_=mat('nero12',c=(.02,.02,.02),r=.5); R=raggio6(Z)[0]+.05; V=[];F=[]; n=20
    for i in range(n+1):
        a=a0-w/2/R+w/R*i/n
        for q in (-h/2,h/2): V.append((R*math.sin(a)*K,-R*math.cos(a)*K,q*K))
    F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]; me=bpy.data.meshes.new('eti6'); me.from_pydata(V,[],F); me.materials.append(et); [setattr(p,'use_smooth',True) for p in me.polygons]; e=bpy.data.objects.new('etichetta6',me); bpy.context.scene.collection.objects.link(e); O=[e]; L=[]
    for k,(t,hh) in enumerate(righe):
        z=h/2-1.35-k*2.35; n_=len(t)
        for i,ch in enumerate(t):
            if ch==' ': continue
            a=a0+(i-(n_-1)/2)*hh*.92/R; q=testo12(ch,hh*K,ne,Matrix.Rotation(a,4,'Z')@Matrix.Translation((0,-(R+.05)*K,z*K))@Matrix.Rotation(math.pi/2,4,'X'),'etichetta6'); O.append(q); L.append((q,k,a,z))
    g=gruppo_t(O,None); [o.__setitem__('nome','etichetta6') for o in O]; g.matrix_world=Matrix.Translation(v3(-42,y,20)); return g,L,R,a0
def raggio6(Z):
    bpy.context.view_layer.update(); V=np.concatenate([np.array([o.matrix_world@v.co for v in o.data.vertices]) for o in Z.oggetti('filtro_sl.bicchiere')])/K; return V[:,0].max()+42.,V[:,2].min(),V[:,2].max()
@ripresa
def h06_filtro(): Z=sotto6(((-20,54,88),(-40.6,45,20),50,8,(-42,44,25)),torcia=(-8,66,84)); etichetta6(Z,(('CAMBIATO',.80),('2 ANNI FA',.80)),cam=(-20,88)); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def h06_chiudi():
    Z=sotto6(((-8,32,60),(7.0,51.6,4),50,8,(7.5,52,6)),torcia=(-20,44,66)); c=Vector(in_cm(Z.centro('arresto_f.comando'))); A_,u=attrezzo('cacciavite_taglio'); Z.libera('arresto_f.comando') if Z.P['arresto_f.comando'].parent is not None else None
    def anim(f): e=1-sm(fra(f,3,18)); a=-math.pi/2*sm(fra(f,20,42)); u.matrix_basis=W0@Matrix.Translation(c+Vector((3*e,3*e,.9+11*e)))@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Rotation(-a,4,'Y'); Z.metti('arresto_f.comando',Matrix.Translation(c)@Matrix.Rotation(a,4,'Z')@Matrix.Translation(-c)@Z.MW['arresto_f.comando'])
    return dict(n=52,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.cacciavite_taglio')+Z.oggetti('arresto_f.comando'),mar=.03)
def bocca6(Z):
    bpy.context.view_layer.update(); V=np.concatenate([np.array([o.matrix_world@v.co for v in o.data.vertices]) for o in Z.oggetti('rub_filtro')])/K; z=-V[:,1]; d=np.hypot(V[:,0]+10,z-11); q=V[d>d.max()-1.0]; return q[:,0].mean(),q[:,2].min(),-q[:,1].mean()
def bicch6(x,y,z,r=3.6,h=11.):
    ve=chiaro('vetro1',(.965,.975,.975),.10); o=cil('bicchiere6',[(.001,.0),(r*.82,0),(r,h),(r-.16,h),(r*.82-.16,.5),(.001,.5)],ve,64); o.matrix_world=Matrix.Translation(v3(x,y,z)); o['nome']='bicchiere6'; return o
def getto6(scura,n=60):
    Z=sotto6(CH6R,torcia=None); b=bocca6(Z); m=acqua(sporca=4.2,nome='nera6',tinta=(.05,.055,.06)) if scura else acqua(sporca=.12,nome='chiara6',tinta=(.86,.92,.95)); mw=acqua(sporca=1.5,nome='nera7',tinta=(.05,.055,.06)) if scura else acqua(sporca=.10,nome='chiara7',tinta=(.80,.90,.94)); y0=b[1]-16.; r=3.6; G=bicch6(b[0],y0,b[2]+.3,r); J=GettiD([(b[0],b[1],b[2])],[(0,-10,2)],[.30],m=m,fondo=y0+.6,n=30,k=12,rompi=2.,seme=3); w=cil('acqua',[(.001,0),(1.,0),(1.,1.),(.001,1.)],mw,48); w['nome']='acqua'; r0=r*.82-.18
    def anim(f):
        h=.6+7.6*fra1(min(n-8,max(6,f)),6,n-8); k=r0+(r-.16-r0)*h/10.5; w.matrix_world=Matrix.Translation(v3(b[0],y0+.5,b[2]+.3))@Matrix.Diagonal((k*K*10 if False else k,k,h,1)); J.fo=y0+.5+h; J.posa(f,1. if f<n-4 else 0.,da=1)
    return dict(anim=anim,camp=10,lastra=64,mobili=[J.o,w],mar=.02)
@ripresa
def h06_nera(): return dict(n=60,**getto6(True))
@ripresa
def h06_chiara(): return dict(n=60,**getto6(False))
@ripresa
def h06_sfoga():
    Z=sotto6(CH6R,torcia=None); b=bocca6(Z); m=acqua(sporca=.35,nome='chiara6b',tinta=(.62,.82,.92)); J=GettiD([(b[0],b[1],b[2])],[(0,-10,2)],[.46],m=m,fondo=74.,n=34,k=12,rompi=2.,seme=3); G=[goccia_mesh() for _ in range(2)]
    def anim(f):
        s=1-sm(fra(f,18,40)); J.r=[.06+.40*s]; J.posa(f,1. if f<44 else 0,da=-30)
        for k,g in enumerate(G): u=(f-44-k*9)/24.; g.hide_render=not(0<=u<.28); g.location=v3(b[0],b[1]-.4-490*u*u,b[2]); g.scale=(.028,.028,.036)
    return dict(n=64,anim=anim,camp=10,lastra=64,mobili=[J.o]+G,mar=.03)
def chiave6(R):
    pl,_=mat('chi6',c=(.035,.036,.04),r=.42,coat=.2); O=[cil('chiave_filtro',[(R+.15,0),(R+1.1,.0),(R+1.2,.1),(R+1.2,1.7),(R+1.1,1.8),(R+.15,1.8)],pl,96,True),scatola('chiave_filtro',((R+7.8)*K,0,.9*K),(13.4*K,2.6*K,1.5*K),pl,.04)]
    for k in range(8): t=2*math.pi*k/8+.2; q=scatola('chiave_filtro',((R+.12)*K*math.cos(t),(R+.12)*K*math.sin(t),.9*K),(.5*K,1.1*K,1.7*K),pl,.01); q.rotation_euler=(0,0,t); O.append(q)
    g=gruppo_t(O,None); [o.__setitem__('nome','chiave_filtro') for o in O]; return g,O
@ripresa
def h06_svita():
    Z=sotto6(CH6A); R,y0,y1=raggio6(Z); g,O=chiave6(R); Z.mostra('filtro_sl.cartuccia',False); c=Vector((-42,0,20))
    def anim(f):
        e=1-sm(fra(f,3,20)); a=sm(fra(f,24,48)); t=a*math.radians(62); g.matrix_world=Matrix.Translation(v3(-42,y0+4+(y1-y0-9.5)*(1-e),20))@Matrix.Rotation(math.radians(-128)+t,4,'Z'); Z.metti('filtro_sl.bicchiere',Matrix.Translation(c+Vector((0,-.35*a,0)))@Matrix.Rotation(t,4,'Y')@Matrix.Translation(-c)@Z.MW['filtro_sl.bicchiere'])
    return dict(n=56,anim=anim,camp=8,lastra=64,mobili=O+Z.oggetti('filtro_sl.bicchiere'),mar=.03)
def giu6(Z,cart):
    c=Vector((-42,0,20))
    def anim(f):
        t=min(1,max(0,fra1(f,3,44))); s=sm(fra(f,46,70)); M=Matrix.Translation(c+Vector((0,-2.2*t-24*s,3*s)))@Matrix.Rotation(t*2*math.pi*1.6,4,'Y')@Matrix.Translation(-c); [Z.metti(i,M@Z.MW[i]) for i in ('filtro_sl.bicchiere','filtro_sl.cartuccia')]
    return dict(anim=anim,camp=8,lastra=64,mobili=Z.oggetti('filtro_sl.bicchiere','filtro_sl.cartuccia'),mar=.03)
@ripresa
def h06_giu(): return dict(n=76,**giu6(sotto6(((-14,66,104),(-41,44,20),46,8,(-42,46,24))),True))
def cartuccia6(x,z,vecchia,ry=0.):
    bi,_=mat('tap6',c=(.80,.80,.76),r=.45,sss=.1); co=(.33,.19,.085) if vecchia else (.86,.86,.83); m,n=mat('car6'+str(vecchia),c=co,r=.95); g=n('ShaderNodeTexCoord'); no=n('ShaderNodeTexNoise',{'Vector':g.outputs['Object'],'Scale':9.0,'Detail':6.0}); cr=n('ShaderNodeValToRGB',{'Fac':no.outputs[0]}); cr.color_ramp.elements[0].position=.35; cr.color_ramp.elements[1].position=.7; cr.color_ramp.elements[0].color=tuple(q*(.45 if vecchia else .93) for q in co)+(1,); cr.color_ramp.elements[1].color=co+(1,); n.su('Base Color',cr.outputs[0]); w=n('ShaderNodeTexWave',{'Vector':g.outputs['Object'],'Scale':12.0}); w.bands_direction='Z'; b=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.35,'Distance':.02}); n.su('Normal',b.outputs[0]); N='cartuccia_vecchia' if vecchia else 'cartuccia_nuova'
    O=[cil(N,[(.001,1.0),(3.1,1.0),(3.15,1.1),(3.15,17.0),(3.1,17.1),(.001,17.1)],m,72),cil(N,[(.001,0),(3.3,0),(3.4,.1),(3.4,1.2),(.001,1.2)],bi,72),cil(N,[(.001,17.0),(3.4,17.0),(3.4,18.1),(3.3,18.2),(1.6,18.2),(1.5,18.0),(1.5,17.2),(.001,17.2)],bi,72),cil(N,[(1.45,18.1),(2.0,18.1),(2.0,18.6),(1.45,18.6)],mat('gom6',c=(.03,.03,.032),r=.6)[0],48,True)]; e=gruppo_t(O,None); [o.__setitem__('nome',N) for o in O]; e.matrix_world=Matrix.Translation(v3(x,-9,z))@Matrix.Rotation(ry,4,'Z'); return e,O
@ripresa
def h06_cartucce(): banco_b(((0,16,44),(0,-.2,0),40,10,(0,0,1)),False); cartuccia6(-6.5,0,True); cartuccia6(6.5,0,False); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def h06_oring():
    sala_sez(((0,-.6,27.5),(0,-.6,0),56,11,(0,0,0)),(.055,.075,.095)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; te,bl,go,gr,aq=T('tes6',(.10,.105,.11)),T('dad2',(.10,.26,.62)),T('gomv',(.24,.17,.14)),T('gua6',(.72,.07,.05)),T('acq1',(.16,.42,.52)); W=[]
    for x0,ok in ((-4.7,False),(4.7,True)):
        q=lambda Q: [(x0+a,b) for a,b in Q]; polig(P,q([(-3.9,6),(3.9,6),(3.9,2.2),(1.6,2.2),(1.6,-6),(-3.9,-6)]) if False else q([(-3.9,2.2),(.35,2.2),(.35,-6),(-3.9,-6)]),aq,.02,'acqua')
        polig(P,q([(-3.9,2.2),(3.4,2.2),(3.4,-6)]+[(3.4-(.0),-6)]+[(2.45,-6)]+[(2.45+(.45 if k%2 else 0),-5.2+k*.55) for k in range(9)]+[(2.45,-.1),(2.45,1.2),(-3.9,1.2)][:0]+[(2.45,1.4),(-3.9,1.4)]),te,0.,'filtro_sl')
        polig(P,q([(.40,-6),(2.30,-6)]+[(2.30+(.45 if k%2 else 0),-5.2+k*.55) for k in range(9)]+[(2.30,-.1),(2.30,1.25),(1.75,1.25),(1.75,.55),(.95,.55),(.95,1.25),(.40,1.25)]),bl,-.002,'filtro_sl.bicchiere')
        polig(P,q([(1.35+.42*math.cos(t),.98+.43*math.sin(t)) for t in np.linspace(0,2*math.pi,25)[:-1]]) if ok else q([(.98,.58),(1.35,.55),(1.72,.62),(1.70,1.0),(1.62,1.28),(2.0,1.38),(2.28,1.34),(2.25,1.28),(1.80,1.26),(1.76,.9),(1.55,1.10),(1.20,1.22),(1.0,.95)]),gr if ok else go,-.006,'filtro_sl.oring')
        if not ok: W=[polig(P,q([(.30,1.27),(.95,1.27),(1.15,1.24),(1.55,1.12),(1.62,1.29),(2.02,1.395),(2.30,1.36),(2.40,1.2),(2.42,-.2),(2.42,-.2-y),(2.32,-.2-y),(2.32,1.25),(2.0,1.33),(1.60,1.24),(1.2,1.33),(.30,1.395)]),aq,-.008,'perdita') for y in np.linspace(.0,5.7,12)]
    def anim(f): j=int(sm(fra(f,6,46))*11); [setattr(o,'hide_render',f<6 or i!=j) for i,o in enumerate(W)]
    return dict(n=54,anim=anim,camp=8,lastra=48,mobili=W,mar=.03)
@ripresa
def h06_grasso():
    banco_b(((1,13,17),(.2,-8.2,.2),50,10,(0,-8.6,0)),False); go,_=mat('gom6',c=(.03,.03,.032),r=.6); go2,_=mat('gom7',c=(.05,.05,.055),r=.10,coat=1.); N=96; f_=lambda m: tubo([Vector((4.6*math.cos(t),4.6*math.sin(t),0))*K for t in np.linspace(0,2*math.pi,N)],.030,16,m,'oring6'); a=f_(go); a.location=v3(0,-8.68,0); a['nome']='oring6'; U=[]; M_=12
    for k in range(M_): t0,t1=2*math.pi*k/M_,2*math.pi*(k+1.02)/M_; u=tubo([Vector((4.6*math.cos(t),4.6*math.sin(t),0))*K for t in np.linspace(t0,t1,26)],.0315,16,go2,'oring6'); u.location=v3(0,-8.68,0); u['nome']='oring6'; U.append(u)
    va,_=mat('vas6',c=(.75,.76,.74),r=.4); v_=cil('grasso6',[(.001,0),(2.2,0),(2.3,.1),(2.3,2.4),(2.1,2.4),(2.0,1.9),(.001,1.85)],va,48); v_.matrix_world=Matrix.Translation(v3(8.6,-9,-3.2)); v_['nome']='grasso6'; A_,c=attrezzo('pennello')
    def anim(f):
        a_=fra1(min(64,max(12,f)),12,64); e=1-sm(fra(f,2,12))+sm(fra(f,66,78)); t=-2*math.pi*a_+.6; x,z=4.6*math.cos(t),-4.6*math.sin(t); c.matrix_basis=W0@Matrix.Translation((x+3*e,-8.4+8*e,z+4*e))@Matrix.Rotation(math.radians(-34),4,'Z')@Matrix.Rotation(math.radians(28),4,'X'); [setattr(u,'hide_render',not(a_>((.6-2*math.pi*(k+.5)/M_)%(2*math.pi))/(2*math.pi) and a_>0)) for k,u in enumerate(U)]
    return dict(n=82,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.pennello')+U,mar=.03)
@ripresa
def h06_data():
    Z=sotto6(((-26,50,72),(-41,43.6,22),52,8,(-41,43,25)),torcia=(-10,62,78)); g,L,R,a0=etichetta6(Z,(('CAMBIATO',.95),('OGGI',1.25)),cam=(-26,72)); L=[q for q in L if q[1]==1]; A_,c=attrezzo('pennarello')
    def anim(f):
        e=1-sm(fra(f,3,14))+sm(fra(f,58,70)); u=min(3.999,fra1(f,14,56)*4); i=int(u); w=u-i; _,_,a1,z=L[i]; a=a1+.10*math.sin(w*6.28)*.7; y=43+z+.60*math.cos(w*9.4); d=Vector((math.sin(a),0,math.cos(a))); p=Vector((-42,y,20))+d*(R+.06+7*e)+Vector((3*e,1.5*e,0)); c.matrix_basis=W0@Matrix.Translation(p)@Matrix.Rotation(a,4,'Y')@Matrix.Rotation(math.radians(58),4,'X')@Matrix.Rotation(math.radians(-22),4,'Z'); [setattr(o,'hide_render',not(f>14 and u>k+.85)) for k,(o,_,_,_) in enumerate(L)]
    return dict(n=74,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.pennarello')+[q[0] for q in L],mar=.03)
