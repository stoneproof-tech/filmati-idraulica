
for _p in ('/home/claude/corso/lezioni/M03/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
@ripresa
def m04_ciclo():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); Z=PozzoS(P,0,0,1.)
    def anim(f):
        h=1.6+3.9*fra1(f,4,44)-3.9*fra1(f,50,88)+.8*fra1(f,94,110); su=50<=f<90; Z.livello(h); Z.pompa(f,su)
    return dict(n=112,anim=anim,camp=8,lastra=48,mobili=Z.oggetti(),mar=.03)
@ripresa
def m04_impigliato():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); Z=PozzoS(P,0,0,1.); T=tinta_taglio; [nastro_l(P,[(3.9,y),(4.9,y+.35)],.14,T('sis',(.20,.22,.25)),-.014,'cavo9') for y in (-3.6,-3.1,-2.6)]; nastro_l(P,[(.4,-1.6),(3.9,-3.4)],.12,T('sis',(.20,.22,.25)),-.013,'cavo9'); g=polig(P,[(a*.95+4.0,b*.55-4.3) for a,b in cerchio_p(0,0,1.,26)],T('sir',(.78,.10,.05)),-.016,'galleggiante9'); [setattr(o,'hide_render',True) for o in Z.cv+[Z.ga]]; Z.cv=[]; W=[polig(P,[(e*5.6,1.6),(e*11.8,1.6),(e*11.8,1.6+h),(e*5.6,1.6+h)],Z.aq,-.002,'acqua') for h in (.25,.5) for e in (1,-1)]
    def anim(f): h=2.6+4.6*fra1(f,4,62); j=int(np.argmin(np.abs(Z.hh-h))); [setattr(o,'hide_render',i!=j) for i,o in enumerate(Z.W)]; Z.pompa(f,False); [setattr(o,'hide_render',not((k<2 and 64<=f<72) or (k>=2 and f>=72))) for k,o in enumerate(W)]
    return dict(n=82,anim=anim,camp=8,lastra=48,mobili=Z.W+Z.ar.o+W,mar=.03)
@ripresa
def m04_ritegno():
    P=foglio_s(((0,0,36),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; gr,sp,pa=T('gh9',(.24,.34,.28)),T('spo5',(.36,.34,.24)),T('pal9',(.10,.10,.11)); D=[]
    for x0,ok in ((-6.0,False),(6.0,True)):
        q=lambda Q: [(x0+a,b) for a,b in Q]; polig(P,q([(-1.8,-6.4),(1.8,-6.4),(1.8,-2.6),(3.4,-1.4),(3.4,2.6),(1.8,3.8),(1.8,6.4),(-1.8,6.4),(-1.8,-6.4)][:-1]),gr,.012,'ritegno9'); polig(P,q([(-1.25,-6.4),(1.25,-6.4),(1.25,-2.4),(2.85,-1.2),(2.85,2.4),(1.25,3.5),(1.25,6.4),(-1.25,6.4)]),sp,.010,'acqua'); 
        if ok: polig(P,q([(-1.25,-6.4),(1.25,-6.4),(1.25,-2.4),(-1.25,-2.4)]),T('vuo9',(.09,.11,.12)),.008,'ritegno9')
        b=polig(P,cerchio_p(0,0,1.45,40),pa,-.004,'palla9'); b0=b.matrix_world.copy(); 
        if not ok: polig(P,q([(-1.1,-2.7),(-.2,-2.2),(.6,-2.5),(1.5,-2.0),(1.9,-1.3),(1.1,-1.2),(.4,-1.7),(-.5,-1.4),(-1.3,-1.9)]),T('str9',(.62,.60,.52)),-.006,'straccio9')
        W=Sciame(P,q([(0,6.2),(.0,3.4),(2.2,1.6),(2.2,-1.0),(.6,-2.4),(0,-6.2)]) if not ok else q([(0,6.2),(0,3.4)]),14,.16,T('spo6',(.70,.67,.50)),-.008,'acqua',4,.35); D.append((ok,b,b0,x0,W))
    def anim(f):
        for ok,b,b0,x0,W in D: y=(.55+.10*math.sin(f*.5)) if not ok else (2.0-3.0*sm(fra(f,6,20))); b.matrix_world=Matrix.Translation(v3(x0+(.0 if ok else -.3),y,0))@b0; W.posa(f/40.,(not ok) or f<18)
    return dict(n=64,anim=anim,camp=8,lastra=48,mobili=[o for d in D for o in [d[1]]+d[4].o],mar=.03)
@ripresa
def m04_catena():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; gr,sc,ac=T('gh9',(.24,.34,.28)),T('sis',(.20,.22,.25)),T('acs2',(.62,.64,.67)); D=[]
    for x0,ok in ((-6.0,True),(6.0,False)):
        prima=set(bpy.data.objects); q=lambda Q: [(x0+a,b) for a,b in Q]; polig(P,q([(-1.9,-5.4),(1.9,-5.4),(1.9,-4.8),(1.5,-4.5),(1.5,-1.6),(-1.5,-1.6),(-1.5,-4.5),(-1.9,-4.8)]),gr,0.,'pompa9'); polig(P,q([(-.6,-1.6),(.6,-1.6),(.4,-1.0),(-.4,-1.0)]),sc,-.001,'pompa9'); polig(P,q([(-1.4,-1.6),(-1.1,-1.6),(-1.1,-.9),(1.1,-.9),(1.1,-1.6),(1.4,-1.6),(1.4,-.6),(-1.4,-.6)]),ac,-.002,'pompa9'); testa=[o for o in bpy.data.objects if o not in prima]
        ca=[tratti_p(P,q([(0,-.7),(0,7.4)]),.10,ac,-.004,'catena9')]+[polig(P,[(x0+a*.17,-.4+i*.52+b*.30) for a,b in cerchio_p(0,0,1.,14)],ac,-.005,'catena9',[[(x0+a*.08,-.4+i*.52+b*.19) for a,b in cerchio_p(0,0,1.,12)]]) for i in range(16)] if ok else []; cv=[nastro_l(P,q([(0,-1.0),(0,7.4)]),.26,sc,-.003,'cavo9')] if not ok else [nastro_l(P,q(curva2([(.3,-1.0),(.9,.6),(2.6,1.8),(3.2,4.4),(3.4,7.4)],.8)),.22,sc,-.003,'cavo9')]; D.append((ok,x0,[(o,o.matrix_world.copy()) for o in testa+ca],[(o,o.matrix_world.copy()) for o in cv]))
    X_=[quadri_p(P,[[(6.0-.5,-1.0),(6.0-.2,-.75),(6.0-.35,-.4)],[(6.1,-1.0),(6.45,-.8),(6.3,-.35)]],T('no9',(.95,.35,.25)),-.01,'strappo9')]; Gc=Sciame(P,[(6.0,-.6),(6.05,-1.2),(6.1,-2.6)],7,.14,T('acq1',(.16,.42,.52)),-.012,'acqua',4,.25)
    def anim(f):
        u=2.6*sm(fra(f,6,56))
        for ok,x0,A,B in D:
            y=u if ok else (1.3*sm(fra(f,6,30))-1.3*sm(fra(f,34,42))); [setattr(o,'matrix_world',Matrix.Translation(v3(0,y,0))@m) for o,m in A]; yc=u if ok else 2.6*sm(fra(f,6,56)); [setattr(o,'matrix_world',Matrix.Translation(v3(0,yc,0))@m) for o,m in B]
        X_[0].hide_render=not(f>=33); Gc.posa(f/16.,f>40)
    return dict(n=74,anim=anim,camp=8,lastra=48,mobili=[o for d in D for o,_ in d[2]+d[3]]+X_+Gc.o,mar=.03)
@ripresa
def m04_selettore():
    Z=importa('M04',togli=('cas','telo'),nomi={'muro':'muro_casa','muro_lato':'muro_casa','pavimento':'pavimento'}); luce_bagno(forza=.75); cam_cm((-24,135,72),(-42.5,122.5,4),46,8,(-44,125,10)); Z.libera('s.selettore'); c=Vector((-46,126,10.6)); ne,_=mat('scr4',c=(.02,.02,.022),r=.6); bpy.context.view_layer.update()
    for t,x,y,h in (('AUT',-46,130.6,.17),('MAN',-51.8,126.2,.17),('GUASTO',-34,122.6,.115),('IN MARCIA',-34,112.6,.115)): testo12(t,h,ne,Matrix.Translation(v3(x,y,10.06))@Matrix.Rotation(math.pi/2,4,'X'),'s.quadro')
    Q=Z.oggetti('s.quadro'); q_=lambda y: [o for o in Q if o.type=='MESH' and len(o.data.vertices) and abs(sum((o.matrix_world@Vector(b)).z for b in o.bound_box)/8/K-y)<1.][0]; ro,gr=q_(126.),q_(116.); sp,_=mat('spr4',c=(.20,.015,.012),r=.22,coat=.6); sv,_=mat('spv4',c=(.012,.10,.035),r=.22,coat=.6)
    def spento(o,m): k=o.copy(); k.data=o.data.copy(); bpy.context.scene.collection.objects.link(k); [setattr(s_,'link','OBJECT') or setattr(s_,'material',m) for s_ in k.material_slots]; k['nome']='s.quadro'; return k
    spento(ro,sp); ro.hide_render=True; go=spento(gr,sv)
    def anim(f): Z.metti('s.selettore',Matrix.Translation(c)@Matrix.Rotation(math.radians(90)*sm(fra(f,4,20)),4,'Z')@Matrix.Translation(-c)@Z.MW['s.selettore']); gr.hide_render=f<24; go.hide_render=f>=24
    return dict(n=34,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('s.selettore')+[gr,go],mar=.03)
def pompa4m(cam,stracci=True):
    banco_b(cam,False); Z=importa('M04',solo=('s.pompa','s.stracci')); bpy.context.view_layer.update(); O=[o for i in Z.P for o in Z.O.get(i,[]) if o.type=='MESH']; V=np.concatenate([np.array([o.matrix_world@v.co for v in o.data.vertices]) for o in O])/K; lo,hi=V.min(0),V.max(0); c=(lo+hi)/2; H=hi[2]-lo[2]; k=20./H; M=Matrix.Translation(v3(0,-9+ (hi[1]-lo[1])/2*k,0))@Matrix.Rotation(math.radians(-90),4,'Y')@Matrix.Scale(k,4)@Matrix.Translation(-Vector(c)*K)
    for r in [Z.P[i] for i in Z.P if Z.P[i].parent is None or Z.P[i].parent.name not in [p.name for p in Z.P.values()]]: r.matrix_world=M@r.matrix_world
    [Z.mostra(i,stracci) for i in ('s.stracci',) if i in Z.P]; return Z
@ripresa
def m04_stracci():
    Z=pompa4m(((31,17,33),(7,-4.6,1),46,10,(11,-5,2)),False); D=np.load(QUI+'panno.npz'); P=D['P'][30]; z0=float(D['zf']); bpy.context.view_layer.update(); V=np.concatenate([np.array([o.matrix_world@v.co for v in o.data.vertices]) for o in Z.oggetti('s.pompa') if len(o.data.vertices)])/K; xb=V[:,0].max()
    for (x,y,z),(a,b,h),r,col in (((xb+1.6,-8.9,2.6),(.27,.22,.55),.5,'#8f8670'),((xb+.4,-8.9,-1.8),(.24,.20,.75),2.2,'#5d7f96'),((xb+4.6,-8.95,-.4),(.20,.25,.40),1.2,'#b9b3a4')):
        t,_,_=panno_ogg(col); q=P.copy(); q[:,2]=(np.maximum(q[:,2],z0+.03)-z0)*.62; forma(t,[q],0); t.scale=(a,b,h); t.rotation_euler=(0,0,r); t.location=v3(x,y,z); t['nome']='s.stracci'
    return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def m04_cala():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; gr,sc,ac,ce,aq=T('gh9',(.24,.34,.28)),T('sis',(.20,.22,.25)),T('acs2',(.62,.64,.67)),T('cem4',(.44,.42,.40)),T('acq1',(.16,.42,.52)); k=.66; F0=-5.5; L=[]; S=[]
    def pompa(m):
        prima=set(bpy.data.objects); polig(P,m([(-1.9,-5.4),(1.9,-5.4),(1.9,-4.8),(1.5,-4.5),(1.5,-1.6),(-1.5,-1.6),(-1.5,-4.5),(-1.9,-4.8)]),gr,-.004,'pompa9'); [polig(P,m([(a-.16,-5.25),(a+.16,-5.25),(a+.16,-4.85),(a-.16,-4.85)]),T('buio',(.03,.03,.035)),-.006,'pompa9') for a in (-1.3,-.78,-.26,.26,.78,1.3)]; polig(P,m([(-.6,-1.6),(.6,-1.6),(.4,-1.0),(-.4,-1.0)]),sc,-.005,'pompa9'); polig(P,m([(-1.4,-1.6),(-1.1,-1.6),(-1.1,-.9),(1.1,-.9),(1.1,-1.6),(1.4,-1.6),(1.4,-.6),(-1.4,-.6)]),ac,-.0045,'pompa9'); return [o for o in bpy.data.objects if o not in prima]
    for x0,ok in ((-6.0,True),(6.0,False)):
        [polig(P,Q,ce,.012,'pozzo9') for Q in ([(x0-4.3,-6.3),(x0-3.4,-6.3),(x0-3.4,4.3),(x0-4.3,4.3)],[(x0+3.4,-6.3),(x0+4.3,-6.3),(x0+4.3,4.3),(x0+3.4,4.3)],[(x0-3.4,-6.3),(x0+3.4,-6.3),(x0+3.4,F0),(x0-3.4,F0)])]; polig(P,[(x0-3.4,F0),(x0+3.4,F0),(x0+3.4,F0+1.05),(x0-3.4,F0+1.05)],aq,.008,'acqua'); testo_p(P,x0-(2.95 if ok else 0),5.35,.82 if ok else .88,'DRITTA' if ok else 'SDRAIATA',T('sc3',(.97,.97,.95)),-.02,'pozzo9')
    q=lambda Q: [(-6.0+a*k,F0+(b+5.4)*k) for a,b in Q]; L=pompa(q); y0=F0+4.7*k; L+=[tratti_p(P,[(-6.0,y0),(-6.0,18.)],.08,ac,-.007,'catena9')]+[polig(P,[(-6.0+a*.14,y0+.2+i*.46+b*.26) for a,b in cerchio_p(0,0,1.,12)],ac,-.008,'catena9',[[(-6.0+a*.06,y0+.2+i*.46+b*.16) for a,b in cerchio_p(0,0,1.,10)]]) for i in range(34)]; L=[(o,o.matrix_world.copy()) for o in L]
    S=pompa(lambda Q: [(6.0-1.7+(b+5.4)*k,F0+1.9*k-a*k) for a,b in Q])+[polig(P,cerchio_p(4.0-.35*i,F0+1.9+.55*i,.20+.05*i,20),T('bol4',(.75,.88,.93)),-.009,'bolle9') for i in range(3)]+[testo_p(P,6.0,-1.6,.80,'prende aria',T('ro1',(.98,.45,.30)),-.02,'bolle9')]
    no=T('no8',(.80,.07,.04)); bi=T('sc3',(.97,.97,.95)); X=[polig(P,cerchio_p(10.2,5.62,.8,32),no,-.03,'pozzo9'),tratti_p(P,[(9.85,5.27),(10.55,5.97)],.2,bi,-.035,'pozzo9'),tratti_p(P,[(9.85,5.97),(10.55,5.27)],.2,bi,-.036,'pozzo9')]
    def anim(f): u=9.5*(1-sm(fra(f,4,42))); [setattr(o,'matrix_world',Matrix.Translation(v3(0,u,0))@m) for o,m in L]; [setattr(o,'hide_render',f<48) for o in S+X]
    return dict(n=74,anim=anim,camp=8,lastra=48,mobili=[o for o,_ in L]+S+X,mar=.03)
