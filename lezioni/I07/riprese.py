
for _p in ('/home/claude/corso/lezioni/I06/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CI7=((80,42,58),(38.5,16.0,9),50,8,(39,17,10))
@ripresa
def i07_fango():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); r=RadS(P,0,0,1.12); r.stato(tipo5('fango')); w,h=1.12*r.w,1.12*(r.H-.6); m=tinta_taglio('bolle_t',(.86,.93,.97)); S=[]
    for i in (0,1,6,7): x=-w+1.12*r.L*(i+.5); S.append(Sciame(P,[(w+.9,h),(x,h),(x,-h),(w+.9,-h)] if i>3 else [(w+.9,h),(x,h),(x,-h)],9,.10,m,-.02,'acqua',i+2,.08))
    def anim(f): [s.posa(f/46.+k*.13) for k,s in enumerate(S)]
    return dict(n=60,anim=anim,camp=8,lastra=48,mobili=[o for s in S for o in s.o],mar=.03)
@ripresa
def i07_cappuccio():
    Z=stanzaR(CI7); Z.libera('det.cappuccio'); c=Vector((40.8,17,9))
    def anim(f): t=min(1,max(0,fra1(f,4,34))); s=sm(fra(f,36,52)); Z.metti('det.cappuccio',Matrix.Translation((1.4*t+10*s,-2*s,4*s))@Matrix.Translation(c)@Matrix.Rotation(t*2*math.pi*2.4,4,'X')@Matrix.Translation(-c)@Z.MW['det.cappuccio'])
    return dict(n=58,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('det.cappuccio'),mar=.03)
@ripresa
def i07_conta():
    Z=stanzaR(((74,40,50),(40.5,16.4,9),56,8,(40.5,17,9.6)),via=('det.cappuccio',)); Z.libera('det.vite'); c=Vector(in_cm(Z.centro('det.vite'))); A_,u=attrezzo('brugola'); B7=json.load(open('/home/claude/corso/fabbrica/misure_attrezzi.json'))['brugola']
    def anim(f):
        e=1-sm(fra(f,2,14)); g=-fra1(min(74,max(16,f)),16,74)*2*math.pi*2.5; Z.metti('det.vite',Matrix.Translation(c+Vector((.35*g/(2*math.pi*2.5),0,0)))@Matrix.Rotation(g,4,'X')@Matrix.Translation(-c)@Z.MW['det.vite']); u.matrix_basis=W0@Matrix.Translation((c.x+.2+.35*g/(2*math.pi*2.5)+9*e,c.y,c.z+2*e))@Matrix.Rotation(g,4,'X')@Matrix.Rotation(-math.pi/2,4,'Z')
    return dict(n=84,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.brugola')+Z.oggetti('det.vite'),mar=.03)
def teglia7(x,z,y1=0.,w=15.,l=11.):
    ro,_=mat('bac4',c=(.42,.03,.02),r=.30,coat=.35); H4=3.0; O=[scat('teglia7',x-w,x+w,.1,.5,z-l,z+l,ro,.2)]
    for x0,x1,z0,z1 in ((x-w-.6,x-w,z-l-.6,z+l+.6),(x+w,x+w+.6,z-l-.6,z+l+.6),(x-w-.6,x+w+.6,z-l-.6,z-l),(x-w-.6,x+w+.6,z+l,z+l+.6)): O.append(scat('teglia7',x0,x1,.1,H4,z0,z1,ro,.25))
    m,_=mat('acq_nera7',c=(.018,.015,.013),r=.06,coat=1.); a=scat('acqua',x-w-.05,x+w+.05,.4,.42,z-l-.05,z+l+.05,m,.0); a['nome']='acqua'; me=a.data; V0=np.array([v.co[:] for v in me.vertices]); zt=V0[:,2].max()
    def livello(y): a.hide_render=y<.05; V=V0.copy(); V[V[:,2]>zt-1e-5,2]+=y*K; me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.update()
    livello(y1); return O,a,livello
@ripresa
def i07_nera():
    Z=stanzaR(((66,46,74),(34.5,11.5,9),46,8,(35,14,10)),via=('det.cappuccio',)); O,a,L=teglia7(35,13); Z.libera('det.bocch') if Z.P['det.bocch'].parent is not None else None; c=Vector((35.4,17,9)); m,_=mat('acq_nera7',c=(.018,.015,.013),r=.06,coat=1.); J=GettiD([(34.3,15.5,9.6),(34.5,15.4,10.2),(34.2,15.6,8.9)],[(-10,-8,6),(-5,-6,12),(-12,-10,0)],[.42,.36,.36],m=m,fondo=.5,n=26,k=10,seme=4,rompi=1.4); A_,u=attrezzo('chiave_rullino')
    def anim(f):
        e=1-sm(fra(f,2,14)); w=sm(fra(f,16,30)); g=w*math.radians(70); fu=sm(fra(f,30,40)); Z.metti('det.bocch',Matrix.Translation(c+Vector((.5*w,0,0)))@Matrix.Rotation(g,4,'X')@Matrix.Translation(-c)@Z.MW['det.bocch']); u.matrix_basis=W0@Matrix.Translation(Vector((35.4+.5*w,17,9))+Vector((3*e+6*fu,12*e+10*fu,10*e+16*fu)))@Matrix.Rotation(g+math.radians(-35),4,'X')@Matrix.Rotation(math.pi/2,4,'Y')@Matrix.Rotation(math.pi/2,4,'Z'); q=sm(fra(f,24,34)); y=.05+1.7*fra1(f,30,80); L(y if f>28 else 0); J.fo=.45+max(0,y); J.posa(f,q,da=24)
    return dict(n=84,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.chiave_rullino')+Z.oggetti('det.bocch')+[J.o,a],mar=.03)
@ripresa
def i07_lava():
    P=foglio_s(((0,-.2,38),(0,-.2,0),56,11,(0,0,0))); T=tinta_taglio; r=RadS(P,0,.4,1.06,attacchi=False); S=[r.stato((lambda a: lambda i,u: 'fango' if u<a*math.exp(-((i-3.5)/2.6)**2) else ('nera' if u<.16+.5*a and a>.03 else .0))(a)) for a in np.linspace(.42,0.,9)]; w,h=1.06*r.w,1.06*(r.H-.6); ve=T('tubv7',(.10,.42,.20)); nastro_l(P,curva2([(-11.2,5.6),(-8.6,5.4),(-7.6,.4+h),(-w,.4+h)],1.2),.62,ve,.0,'tubo_giardino7'); W=Sciame(P,[(-w-1.4,.4+h),(-w+1,.4+h),(-w+1,.4-h),(w,.4-h)],16,.12,T('bolle_t',(.86,.93,.97)),-.02,'acqua',4,.12); O=[Sciame(P,[(w+.1,.4-h),(w+1.0,.4-h-.2),(w+1.9,.4-h-1.0),(w+2.5,.4-h-2.6)],22,.20,T(n_,c),-.018,'acqua',5,.22) for n_,c in (('lav1',(.14,.09,.06)),('lav2',(.36,.28,.20)),('lav3',(.20,.48,.62)))]
    def anim(f): t=fra1(f,8,74); cambia(S,min(8,int(t*8.99))); W.posa(f/22.,f>4); j=0 if t<.45 else 1 if t<.85 else 2; [o.posa(f/14.,f>10 and k==j) for k,o in enumerate(O)]
    return dict(n=88,anim=anim,camp=8,lastra=48,mobili=[o for L in S for o in L]+W.o+[o for s in O for o in s.o],mar=.03)
@ripresa
def i07_magnete():
    P=foglio_s(((0,-.4,34),(0,-.4,0),56,11,(0,0,0))); T=tinta_taglio; ot,aq,ma,ne=T('ott1',(.80,.58,.20)),T('avq2',colore_t(.7)),T('mag7',(.72,.08,.05)),T('fan7',(.10,.09,.09)); polig(P,sagoma(-5.0,3.4,2.5,.7),ot,.02,'defangatore7',[sagoma(-4.6,3.0,2.1,.5)]); polig(P,sagoma(-4.6,3.0,2.1,.5),aq,.016,'acqua')
    for s_ in (1,-1): polig(P,[(s_*2.0,1.0),(s_*9.5,1.0),(s_*9.5,2.4),(s_*2.0,2.4)],aq,.014,'acqua'); polig(P,[(s_*2.5,2.4),(s_*9.5,2.4),(s_*9.5,2.8),(s_*2.5,2.8)],ot,.018,'tubo_t'); polig(P,[(s_*2.5,.6),(s_*9.5,.6),(s_*9.5,1.0),(s_*2.5,1.0)],ot,.018,'tubo_t')
    polig(P,[(-.45,-5.4),(.45,-5.4),(.45,-.2),(-.45,-.2)],ma,.004,'magnete7'); polig(P,[(-.62,-5.0),(.62,-5.0),(.62,.0),(-.62,.0)],T('gua7',(.80,.62,.30)),.006,'defangatore7'); rg=np.random.default_rng(4); B=[]
    for i in range(46): a=rg.uniform(-4.4,-.3); s_=rg.choice((-1,1)); o=polig(P,cerchio_p(0,0,rg.uniform(.09,.17),8),ne,-.01,'fango_r'); B.append((o,o.matrix_world.copy(),(s_*rg.uniform(.68,.95),a),rg.uniform(0,.75)))
    W=Sciame(P,[(-9.4,1.7),(-2.0,1.7),(-1.2,.2),(0,.9),(1.2,.4),(2.0,1.7),(9.4,1.7)],18,.10,T('bolle_t',(.86,.93,.97)),-.006,'acqua',6,.35)
    def anim(f):
        W.posa(f/50.)
        for o,m0,(x,y),u0 in B: u=fra1(f,u0*70,u0*70+26); L=[(-9.4,1.7),(-2.0,1.6),(-1.4 if x<0 else 1.0,.4),(x,y)]; k=min(2,int(u*3)); w=u*3-k; p=(L[k][0]+(L[k+1][0]-L[k][0])*w,L[k][1]+(L[k+1][1]-L[k][1])*w); o.hide_render=u<=0; o.matrix_world=Matrix.Translation(v3(p[0],p[1],0))@m0
    return dict(n=104,anim=anim,camp=8,lastra=48,mobili=W.o+[b[0] for b in B],mar=.03)
