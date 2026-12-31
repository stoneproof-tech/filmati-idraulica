
for _p in ('/home/claude/corso/lezioni/L05/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
def giardino6(cam,togli=(),nome='L06'):
    Z=importa(nome,togli=('cas','telo')+tuple(togli),nomi={'muro':'muro_casa','terreno':'terreno6','prato':'prato6'}); area('sole',v3(-160,260,220),v3(0,-10,80),(4,4),5200,(1,.95,.86)); area('cielo',v3(60,320,60),v3(0,0,80),(30,30),2600,(.80,.90,1.)); cam_cm(*cam); return Z
def prato_pieno6(c=(2.,86.),rx=34.,rz=20.):
    bpy.context.view_layer.update(); f0=bpy.data.objects['prato.005']; sr=f0.material_slots[0].material; ve=sr.copy(); ve.name='filo_verde6'; rg=np.random.default_rng(5); F0=f0.matrix_world.copy()
    for n_ in ve.node_tree.nodes:
        if n_.type=='BSDF_PRINCIPLED':
            [ve.node_tree.links.remove(l) for l in list(n_.inputs['Base Color'].links)]; n_.inputs['Base Color'].default_value=(.06,.30,.025,1); n_.inputs['Roughness'].default_value=.32
    for nome,dx,dz in (('prato',132.,-.03),('prato.006',125.5,0.)):
        q=bpy.data.objects[nome]; M=q.matrix_world.copy(); o=bpy.data.objects.new('prato_c6',q.data); bpy.context.scene.collection.objects.link(o)
        for i_,sl in enumerate(q.material_slots): o.material_slots[i_].link='OBJECT'; o.material_slots[i_].material=sl.material
        o.matrix_world=Matrix.Translation((dx*K,0,dz*K))@M; o['nome']='prato6'
    me=f0.data.copy(); me.materials.clear(); me.materials.append(ve)
    for i in range(12):
        for j in range(3):
            z=c[1]-rz+(2*rz)*i/11.; w=math.sqrt(max(.0,1-((z-c[1])/(rz*1.12))**2))*(1+.10*math.sin(i*2.3+j)); o=bpy.data.objects.new('verde6',me); bpy.context.scene.collection.objects.link(o); o['nome']='bagnato6'; o.matrix_world=Matrix.Translation((c[0]*K+rg.uniform(-.6,.6)*K,(134.4-z+rg.uniform(-2,2))*K,-.02))@Matrix.Diagonal((rx*w/60.,1.0,1.45,1))@F0
    m=acqua(sporca=.35,nome='pozza6',tinta=(.40,.44,.36))
    for px,pz,r in ((-6,84,11.),(12,90,8.5),(2,97,6.),(-19,90,5.)):
        V=[tuple(v3(px,1.86,pz))]+[tuple(v3(px+r*(1+.22*math.sin(3*t+px)+.12*math.sin(7*t))*math.cos(t)*1.35,1.86,pz+r*(1+.22*math.sin(3*t+px)+.12*math.sin(7*t))*math.sin(t)*.62)) for t in np.linspace(0,2*math.pi,49)[:-1]]; o=oggetto('acqua6',V,[(0,1+i,1+(i+1)%48) for i in range(48)],m); o['nome']='acqua6'
@ripresa
def l06_prato(): giardino6(((6,104,262),(2,-2,74),36,11,(0,0,86)),togli=('e.tubo_a','e.tubo_b','e.rotto','e.nuovo','e.giunto_a','e.giunto_b','e.sabbia','e.copre','e.nastro','e.fango')); prato_pieno6(); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def l06_buca(): giardino6(((14,70,190),(0,-34,80),34,11,(0,-40,82)),togli=('e.nuovo','e.giunto_a','e.giunto_b','e.sabbia','e.copre','e.nastro')); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
TE6,VE6,VB6,FA6=(.30,.20,.12),(.20,.42,.14),(.24,.66,.16),(.17,.11,.07)
@ripresa
def l06_sotto():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; te,ve,vb,aq,pe=T('ter1',TE6),T('pra6',VE6),T('prb6',VB6),T('acq1',(.16,.42,.52)),T('pe6',(.10,.12,.14)); su=lambda x: 1.0+.16*x
    X=np.linspace(-12.6,12.6,40); polig(P,[(-12.6,-7.0),(12.6,-7.0)]+[(x,su(x)) for x in X[::-1]],te,.03,'terra1'); striscia(P,[(x,su(x)) for x in X],[(x,su(x)+.42) for x in X],ve,.02,'prato6'); tb=lambda x: su(x)-2.6
    nastro_l(P,[(x,tb(x)) for x in (-12.6,12.6)],.80,pe,.012,'tubo6'); nastro_l(P,[(x,tb(x)) for x in (-12.6,12.6)],.52,aq,.010,'acqua'); xb=4.6; polig(P,[(xb-.18,tb(xb)-.50),(xb+.18,tb(xb)-.50),(xb+.16,tb(xb)-.20),(xb-.16,tb(xb)-.20)],T('sc4',(.05,.05,.06)),.006,'foro_tubo'); xe=-6.6
    L=[(xb,tb(xb)-.5),(xb-.6,tb(xb)-1.5),(1.4,tb(1.4)-1.7),(-2.6,tb(-2.6)-1.6),(-5.0,tb(-5.0)-.9),(-5.9,tb(-5.9)+1.0),(xe,su(xe)-.1)]; C=curva2(L,.9); S_=np.r_[0,np.cumsum([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(C,C[1:])])]; cx,cy=[c[0] for c in C],[c[1] for c in C]; W=[[nastro_l(P,tratto_l(cx,cy,S_,0,max(.05,S_[-1]*u)),1.15,T('fan6',(.10,.16,.17)),.016,'acqua6')] for u in np.linspace(.02,1,18)]; G=Sciame(P,L,16,.13,T('sil2',(.24,.60,.82)),.004,'acqua6',5,.35); mk=[[striscia(P,[(x,su(x)-.05) for x in np.linspace(xe-w,xe+w,14)],[(x,su(x)+.46+.55*k*math.sin(math.pi*(x-xe+w)/(2*w))) for x in np.linspace(xe-w,xe+w,14)],vb,.004,'bagnato6')] for k,w in ((.4,1.2),(.7,1.9),(1.,2.6))]
    F1=freccia_p(P,[(xe,su(xe)+4.4),(xe,su(xe)+1.6)],.40,T('ge1',(.95,.85,.35)),-.02,'segno6'); t1=testo_p(P,xe,su(xe)+5.2,.85,'QUI È BAGNATO',T('sc3',(.97,.97,.95)),-.03,'segno6'); F2=freccia_p(P,[(xb,su(xb)+3.4),(xb,su(xb)+.7)],.40,T('ro1',(.98,.45,.30)),-.02,'segno6'); t2=testo_p(P,xb,su(xb)+4.2,.85,'QUI È ROTTO',T('sc3',(.97,.97,.95)),-.03,'segno6'); xa=freccia_p(P,[(2.4,su(2.4)+1.5),(-3.4,su(-3.4)+1.5)],.22,T('acq1',(.16,.42,.52)),-.02,'valle6')
    def anim(f): t=fra1(f,6,56); cambia(W,min(17,int(t*17.99))); G.posa(f/60.,t>=1); cambia(mk,min(2,int(fra1(f,56,70)*2.99))) if f>=56 else [setattr(o,'hide_render',True) for L_ in mk for o in L_]; [setattr(o,'hide_render',f<66) for o in F1+[t1]]; [setattr(o,'hide_render',f<78) for o in F2+[t2]+xa]
    return dict(n=96,anim=anim,camp=8,lastra=48,mobili=[o for L_ in W+mk for o in L_]+G.o+F1+F2+[t1,t2]+xa,mar=.03)
@ripresa
def l06_servizi():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; polig(P,[(-13.0,-7.4),(13.0,-7.4),(13.0,4.6),(-13.0,4.6)],T('ter1',TE6),.03,'terra1'); polig(P,[(-13.0,4.6),(13.0,4.6),(13.0,5.1),(-13.0,5.1)],T('pra6',VE6),.02,'prato6'); bi=T('sc3',(.97,.97,.95)); R_=[]
    for x,y,r,c,c2,n,t in ((-9.6,-1.0,.95,(.10,.12,.14),(.16,.42,.52),'tubo6','ACQUA'),(-4.8,.4,.95,(.93,.70,.06),(.20,.17,.10),'gas6','GAS'),(-.2,1.2,.80,(.70,.07,.04),(.12,.10,.10),'corrente6','CORRENTE'),(4.9,2.3,.65,(.10,.38,.62),(.08,.09,.11),'telefono6','TELEFONO'),(9.4,-3.0,1.75,(.62,.27,.12),(.10,.09,.08),'fogna6','FOGNA')):
        prima=set(bpy.data.objects); polig(P,cerchio_p(x,y,r,36),T('sv_'+n,c),.004,n); polig(P,cerchio_p(x,y,r*.74,32),T('sw_'+n,c2),.002,n); (n=='corrente6') and [polig(P,cerchio_p(x+a,y+b,.17,14),T('cv%d'%k,cc),-.002,n) for k,(a,b,cc) in enumerate(((-.2,.12,(.45,.24,.12)),(.2,.12,(.12,.25,.65)),(0,-.2,(.60,.62,.10))))]; (n in('gas6','corrente6','tubo6','telefono6')) and nastro_l(P,[(x-1.5,y+2.0),(x+1.5,y+2.0)],.20,T('sv_'+n,c) if n!='tubo6' else T('blu6',(.05,.22,.70)),.002,'nastro6'); testo_p(P,x,y-r-.85,.74,t,bi,-.03,n); R_.append([o for o in bpy.data.objects if o not in prima])
    def anim(f): [setattr(o,'hide_render',f<4+k*13) for k,L in enumerate(R_) for o in L]
    return dict(n=70,anim=anim,camp=8,lastra=48,mobili=[o for L in R_ for o in L],mar=.03)
def quota6(P,a,b,t,dx=0.,dy=0.,h=.82):
    T=tinta_taglio; m=((a[0]+b[0])/2,(a[1]+b[1])/2); return freccia_p(P,[m,a],.14,T('ge1',(.95,.85,.35)),-.02,'misura6',4.)+freccia_p(P,[m,b],.14,T('ge1',(.95,.85,.35)),-.02,'misura6',4.)+[testo_p(P,m[0]+dx,m[1]+dy,h,t,T('ge1',(.95,.85,.35)),-.03,'misura6')]
@ripresa
def l06_scavo():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; te,pe,ch=T('ter1',TE6),T('pe6',(.10,.12,.14)),T('blu6',(.05,.22,.70)); polig(P,[(-12.6,-7.0),(12.6,-7.0),(12.6,4.2),(-12.6,4.2)],T('buc6',(.40,.29,.19)),.034,'buca6'); yb=-1.6; D=[]
    for u in np.linspace(0,1,12):
        w=1.2+4.6*u; p=4.2-(9.0*u) if u<1 else -4.9; p=max(-4.9,p); D.append([polig(P,[(-12.6,-7.0),(12.6,-7.0),(12.6,4.2),(w+.5,4.2),(w,p),(-w,p),(-w-.5,4.2),(-12.6,4.2)],te,.0 if p<yb-.4 else -.004,'terra1')])
    [polig(P,[(e*12.6,4.2),(e*6.4,4.2),(e*6.4,4.62),(e*12.6,4.62)],T('pra6',VE6),-.006,'prato6') for e in (1,-1)]; pz=polig(P,[(-6.4,4.2),(6.4,4.2),(6.4,4.62),(-6.4,4.62)],T('pra6',VE6),-.006,'prato6'); nastro_l(P,[(-12.6,yb),(12.6,yb)],.92,pe,.012,'tubo6'); nastro_l(P,[(-12.6,yb+.16),(12.6,yb+.16)],.12,ch,.010,'tubo6'); polig(P,[(-.7,yb-.46),(-.3,yb-.2),(.1,yb-.36),(.6,yb-.12),(.8,yb-.46)],T('sc4',(.05,.05,.06)),.008,'foro_tubo'); Q=quota6(P,(-5.5,1.6),(5.5,1.6),'un metro libero',0,.85)+quota6(P,(2.6,yb-.5),(2.6,-4.85),'20 cm',1.9,0)
    def anim(f): t=fra1(f,8,60); j=min(11,int(t*11.99)); cambia(D,j); pz.hide_render=t>0; [setattr(o,'hide_render',f<68) for o in Q]
    return dict(n=84,anim=anim,camp=8,lastra=48,mobili=[o for L in D for o in L]+[pz]+Q,mar=.03)
@ripresa
def l06_strati():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; te,pe,sa,bi=T('ter1',TE6),T('pe6',(.10,.12,.14)),T('sab6',(.74,.60,.36)),T('sc3',(.97,.97,.95)); polig(P,[(-12.6,-7.0),(12.6,-7.0),(12.6,5.4),(2.6,5.4),(2.0,-6.0),(-7.0,-6.0),(-7.6,5.4),(-12.6,5.4)],te,.0,'terra1'); [polig(P,[(a,5.4),(b,5.4),(b,5.85),(a,5.85)],T('pra6',VE6),-.006,'prato6') for a,b in ((-12.6,-7.6),(2.6,12.6))]; le=lambda y: (-7.0-.6*(y+6)/11.4,2.0+.6*(y+6)/11.4); fa=lambda a,b,m,n: polig(P,[(le(a)[0],a),(le(a)[1],a),(le(b)[1],b),(le(b)[0],b)],m,.01,n); y1,yt,y2,y3,y4=-4.8,-4.05,-1.5,0.6,5.4; tr=T('ter6',(.40,.28,.17)); S=[]
    def lab(y,t): return [testo_p(P,7.4,y,.78,t,bi,-.03,'gradi5'),nastro_l(P,[(2.4,y),(3.4,y)],.08,bi,-.02,'gradi5')]
    S.append([fa(-6.0,y1,sa,'sabbia6')]+lab(-5.5,'10 cm di sabbia')); S.append([polig(P,cerchio_p(-2.5,yt,.78,40),pe,-.004,'tubo6'),polig(P,cerchio_p(-2.5,yt,.56,36),T('acq1',(.16,.42,.52)),-.006,'acqua')]+lab(yt+.1,'il tubo')); S.append([fa(y1,y2,sa,'sabbia6')]+lab(-2.3,'15 cm di sabbia')); S.append([fa(y2,y3,tr,'terra6')]+lab(-.5,'terra senza pietre')); S.append([nastro_l(P,[(-5.2,y3+.14),(.2,y3+.14)],.30,T('blu6',(.05,.22,.70)),-.004,'nastro6')]+lab(y3+.4,'nastro blu')); S.append([fa(y3,y4,tr,'terra6'),polig(P,[(-7.6,5.4),(2.6,5.4),(2.6,5.85),(-7.6,5.85)],T('pra6',VE6),-.006,'prato6')]+lab(3.4,'terra'))
    def anim(f): [setattr(o,'hide_render',f<4+k*15) for k,L in enumerate(S) for o in L]
    return dict(n=96,anim=anim,camp=8,lastra=48,mobili=[o for L in S for o in L],mar=.03)
@ripresa
def l06_gelo():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bi=T('sc3',(.97,.97,.95)); B=[]
    for x0,ge,yt,t,q in ((-6.4,1.8,-.2,'PIANURA','70 cm'),(6.4,-1.6,-3.8,'MONTAGNA','oltre 1 metro')):
        polig(P,[(x0-5.6,-6.6),(x0+5.6,-6.6),(x0+5.6,4.2),(x0-5.6,4.2)],T('ter1',TE6),.03,'terra1'); polig(P,[(x0-5.6,4.2),(x0+5.6,4.2),(x0+5.6,4.7),(x0-5.6,4.7)],T('nev6',(.90,.94,.97)),.02,'neve6'); testo_p(P,x0,5.9,.95,t,bi,-.03,'gradi5'); B.append([[polig(P,[(x0-5.6,4.2+(ge-4.2)*u),(x0+5.6,4.2+(ge-4.2)*u),(x0+5.6,4.2),(x0-5.6,4.2)],T('gel6',(.52,.66,.76)),.02,'gelo6')] for u in np.linspace(.05,1,14)]); polig(P,cerchio_p(x0-1.6,yt,.80,40),T('pe6',(.10,.12,.14)),.004,'tubo6'); polig(P,cerchio_p(x0-1.6,yt,.56,36),T('acq1',(.16,.42,.52)),.002,'acqua'); quota6(P,(x0+1.2,4.1),(x0+1.2,yt),q,2.1 if x0<0 else 1.4,-1.35 if x0<0 else -5.3,.80)
    def anim(f): [cambia(b,min(13,int(fra1(f,6,46)*13.99))) for b in B]
    return dict(n=60,anim=anim,camp=8,lastra=48,mobili=[o for b in B for L_ in b for o in L_],mar=.03)
