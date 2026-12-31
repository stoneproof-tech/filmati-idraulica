
for _p in ('/home/claude/corso/lezioni/H07/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CH8=((96,136,150),(47,97,30),40,9,(46,98,34)); CH8S=((62,136,118),(46,87,52),48,8,(46,90,56)); CH8V=((70,132,84),(46,113,9),50,8,(46,115,10))
def add8(cam=CH8,via=()):
    Z=importa('H08',togli=('cas','telo','secchio'),nomi={'muro':'muro_casa','muro_lato':'muro_casa'}); luce_bagno(); area('davanti',v3(120,170,210),v3(46,95,20),(8,8),620,(1,.98,.95)); [Z.mostra(i,False) for i in via if i in Z.P]; [Z.libera(i) for i in ('q.coperchio_sale','q.v_centro.leva','q.v_entra.leva','q.v_esce.leva','q.sale') if i in Z.P and Z.P[i].parent is not None]; cam_cm(*cam); return Z
def centro8(Z,i): return Vector(in_cm(Z.P[i].matrix_world.translation)) if False else {'q.v_centro.leva':Vector((46,122,9)),'q.v_entra.leva':Vector((30,108,12.6)),'q.v_esce.leva':Vector((62,108,12.6))}[i]
def leva8(Z,i,g): c=centro8(Z,i); Z.metti(i,Matrix.Translation(c)@Matrix.Rotation(g,4,'Y')@Matrix.Translation(-c)@Z.MW[i])
@ripresa
def h08_addolcitore(): Z=add8(); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.get('nome')=='q.man']; return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
def goccia8(m): o=goccia_mesh('goccia8'); o.material_slots[0].link='OBJECT'; o.material_slots[0].material=m; o['nome']='goccia8'; return o
@ripresa
def h08_gocce():
    luce_stanza('apartment',330,.75,[('finestra',(-9,-5,11),(0,0,.6),(6,6),1300,(1,.985,.96)),('riempi',(9,-9,8),(0,0,.6),(6,6),380,(.97,.98,1)),('dietro',(0,9,7),(0,0,.6),(8,2),420,(1,.97,.93))]); w_=scatola('banco',v3(0,-1,0),(14,9,.2),legno_c('legno_h8',(.60,.50,.36),(.74,.64,.50),0,.5,.05),.0); w_['nome']='banco'; ve=chiaro('vetro1',(.965,.975,.975),.10); V,F=tornio([(.001,0),(.115,0),(.135,.02),(.135,.98),(.125,.98),(.125,.045),(.001,.045)],64); t_=oggetto('provetta8',V,F,ve); t_['nome']='provetta8'; [setattr(cil('provetta8',[(1.36,h),(1.40,h),(1.40,h+.06),(1.36,h+.06)],mat('tac8',c=(.05,.05,.06),r=.6)[0],48,True),'name','provetta8') for h in (3.,4.5,6.)]
    L=[]
    for nome,c in (('rosso8',(.93,.22,.30)),('viola8',(.62,.32,.72)),('verde8',(.20,.72,.42))): m=chiaro(nome,c,.06); V,F=tornio([(.001,.048),(.122,.048),(.122,.60),(.001,.60)],56); o=oggetto('acqua8',V,F,m); o['nome']='acqua8'; L.append(o)
    bi,_=mat('boc8',c=(.80,.80,.78),r=.35,sss=.2); et,_=mat('eti8',c=(.10,.32,.62),r=.5); B=[cil('boccetta8',[(.001,2.1),(1.05,2.1),(1.2,2.3),(1.2,6.3),(1.05,6.6),(.001,6.6)],bi,48),cil('boccetta8',[(1.21,2.9),(1.23,2.9),(1.23,5.9),(1.21,5.9)],et,48,True),cil('boccetta8',[(.001,0),(.10,0),(.16,.3),(.36,1.3),(.75,1.4),(.75,2.1),(.001,2.1)],bi,40)]; g=gruppo_t(B,None); [b.__setitem__('nome','boccetta8') for b in B]; g.matrix_world=Matrix.Translation(v3(.0,11.5,0))@Matrix.Rotation(math.radians(9),4,'Y'); ml,_=mat('goc8',c=(.15,.35,.75),r=.05,coat=1.); G=[goccia8(ml) for _ in range(2)]; cam_cm((4.4,14.5,37),(.3,9.7,0),52,8,(0,7,0)); ne,_=mat('nero12',c=(.02,.02,.02),r=.5)
    def anim(f):
        for k,q in enumerate(G): u=((f+k*9)%18)/24.; y=11.3-490*u*u; q.hide_render=not(y>6.2 and f<70); q.location=v3(.05,y,0); q.scale=(.017,.017,.022)
        j=0 if f<48 else 1 if f<56 else 2; [setattr(o,'hide_render',i!=j) for i,o in enumerate(L)]
    return dict(n=84,anim=anim,camp=10,lastra=64,mobili=G+L,mar=.03)
def pastiglie8(n,liv,seme=3):
    sa,_=mat('sale8',c=(.90,.90,.92),r=.55,sss=.2); rg=np.random.default_rng(seme); C=[];R=[]
    for _ in range(n): C.append((rg.uniform(36.6,55.4)*K,-rg.uniform(50.5,65.5)*K,(liv-abs(rg.normal(0,1.3)))*K)); R.append(rg.uniform(.75,1.05)*K)
    o=palline(C,R,sa,'sale8',10,7); o['nome']='sale8'; return o
@ripresa
def h08_sale():
    Z=add8(CH8S,via=('q.sale',)); bpy.context.view_layer.update(); apri_buco(Z.oggetti('q.add'),36.5,55.5,50.5,65.5,84,91.2); c=Vector((46,91,49)); sc,_=mat('int8',c=(.10,.12,.13),r=.6); [scat('tino8',*q,sc,.02) for q in ((36.1,55.9,60,60.4,50.1,65.9),(36.1,36.4,60,88.5,50.1,65.9),(55.6,55.9,60,88.5,50.1,65.9),(36.1,55.9,60,88.5,50.1,50.4),(36.1,55.9,60,88.5,65.6,65.9))]; L=[pastiglie8(900,h,4+i) for i,h in enumerate((66,71,76,81,84.5))]; sa,_=mat('sale9',c=(.92,.92,.94),r=.5,sss=.2); me=bpy.data.meshes.new('past'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=14,v_segments=9,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(sa); [setattr(p,'use_smooth',True) for p in me.polygons]; rg=np.random.default_rng(2); D=[]
    for i in range(60): o=bpy.data.objects.new('sale8',me); o['nome']='sale8'; bpy.context.scene.collection.objects.link(o); D.append((o,rg.uniform(-4,4),rg.uniform(-3,3),rg.uniform(0,1),rg.uniform(.8,1.05),rg.uniform(0,6)))
    def anim(f):
        a=sm(fra(f,3,22)); Z.metti('q.coperchio_sale',Matrix.Translation(c)@Matrix.Rotation(math.radians(-78*a),4,'X')@Matrix.Translation(-c)@Z.MW['q.coperchio_sale']); t=fra1(f,34,76); j=min(4,int(t*5)) if f>34 else -1; [setattr(o,'hide_render',i!=j) for i,o in enumerate(L)]; liv=(62,66,71,76,81,84.5)[j+1]
        for o,dx,dz,u0,r,rot in D: k_=f/9.+u0; u=k_%1; T=u*.42; y=126-490*T*T-20*T; o.hide_render=not(math.floor(34/9.+u0)<math.floor(k_)<=math.floor(76/9.+u0) and y>liv); o.location=v3(46+dx*(.6+.6*u),y,58+dz*(.6+.6*u)); o.scale=(r*K,r*K,r*K*.7); o.rotation_euler=(rot+f*.3,rot*2+f*.2,0)
    return dict(n=88,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('q.coperchio_sale')+L+[d[0] for d in D],mar=.03)
@ripresa
def h08_bypass():
    Z=add8(CH8V)
    def anim(f): leva8(Z,'q.v_centro.leva',-math.pi/2*sm(fra(f,6,34)))
    return dict(n=44,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('q.v_centro.leva'),mar=.03)
def schermo8(Z,t):
    bpy.context.view_layer.update(); V=np.concatenate([np.array([o.matrix_world@v.co for v in o.data.vertices]) for o in Z.oggetti('q.add_testa')])/K; z1=(-V[:,1]).max(); ne,_=mat('sch8',c=(.004,.012,.010),r=.15,coat=.6); ve,n=mat('led8',c=(.1,.9,.45),r=.5); n.su('Emission Color',(.15,1,.50,1)); n.b.inputs['Emission Strength'].default_value=2.2; s=scatola('schermo8',v3(46,98.4,z1+.05),(9.6*K,.10*K,4.6*K),ne,.02); s['nome']='schermo8'; L=[testo12(q,.26,ve,Matrix.Translation(v3(46,97.35,z1+.13))@Matrix.Rotation(math.pi/2,4,'X'),'schermo8') for q in t]; [o.__setitem__('nome','schermo8') for o in L]; return s,L
@ripresa
def h08_ora():
    Z=add8(((60,112,86),(46.6,98,52),52,8,(46,98,58))); O_=['02:00','06:00','10:00','13:00','15:00']; s,L=schermo8(Z,O_)
    def anim(f): j=0 if f<14 else min(4,1+int((f-14)/9)); [setattr(o,'hide_render',i!=j) for i,o in enumerate(L)]
    return dict(n=62,anim=anim,camp=8,lastra=64,mobili=L,mar=.03)
@ripresa
def h08_dentro():
    sala_sez(((0,.2,24),(0,.2,0),56,11,(0,0,0)),(.055,.075,.095)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; pa,re_,rp,aq,ca=T('par8',(.62,.65,.68)),T('res8',(.78,.50,.14)),T('rep8',(.80,.74,.62)),T('acq1',(.16,.42,.52)),T('cal8',(.97,.97,.95)); rg=np.random.default_rng(5); M=[]
    for x0,ok in ((-4.7,True),(4.7,False)):
        q=lambda Q: [(x0+a,b) for a,b in Q]; polig(P,q([(-3.5,-5.6),(3.5,-5.6),(3.5,4.6),(-3.5,4.6)]),aq,.02,'acqua'); [polig(P,q(w),pa,0.,'bombola8') for w in ([(-3.9,-6),(-3.5,-5.6),(-3.5,4.6),(-3.9,5)],[(3.5,-5.6),(3.9,-6),(3.9,5),(3.5,4.6)],[(-3.9,-6),(3.9,-6),(3.5,-5.6),(-3.5,-5.6)],[(-3.9,5),(-3.5,4.6),(-1.1,4.6),(-1.1,5)],[(1.1,4.6),(3.5,4.6),(3.9,5),(1.1,5)])]; polig(P,q([(-.35,6.4),(-.6,6.4),(-.6,-5.2),(-.35,-5.2)]),pa,-.004,'bombola8'); polig(P,q([(.35,6.4),(.6,6.4),(.6,-5.2),(.35,-5.2)]),pa,-.004,'bombola8'); polig(P,q([(-1.1,4.6),(-.6,4.6),(-.6,6.4),(-1.1,6.4)]),aq,.02,'acqua'); polig(P,q([(.6,4.6),(1.1,4.6),(1.1,6.4),(.6,6.4)]),aq,.02,'acqua'); polig(P,q([(-.35,-5.4),(.35,-5.4),(.35,6.4),(-.35,6.4)]),aq,.018,'acqua')
        S=[(a+.27*(j%2),-5.2+j*.47) for j in range(15) for a in np.arange(-3.2,3.2,.54) if abs(a+.27*(j%2))>.85 and abs(a+.27*(j%2))<3.25]
        for a,b in S:
            polig(P,q([(a+.24*math.cos(t),b+.24*math.sin(t)) for t in np.linspace(0,2*math.pi,15)[:-1]]),re_ if ok else rp,.004,'resina8')
            if not ok: [polig(P,q([(a+.20*math.cos(t0)+.075*math.cos(t),b+.20*math.sin(t0)+.075*math.sin(t)) for t in np.linspace(0,2*math.pi,8)[:-1]]),ca,.001,'calcare8') for t0 in rg.uniform(0,6.28,4)]
        for i in range(26): o=polig(P,q([(.10*math.cos(t),.10*math.sin(t)) for t in np.linspace(0,2*math.pi,9)[:-1]]),ca,-.002,'calcare8'); s_=-1 if i%2 else 1; M.append((o,o.matrix_world.copy(),ok,s_*rg.uniform(.75,3.1),rg.uniform(0,1),rg.uniform(-2.6,1.6)))
    def anim(f):
        for o,m0,ok,a,u0,ys in M:
            u=((f/64.)+u0)%1; L=[(math.copysign(.85,a),6.2),(math.copysign(.85,a),4.4),(a,2.2),(a,-5.0)]+([] if ok else [(0,-5.3),(0,6.2)]); d=[math.hypot(L[k+1][0]-L[k][0],L[k+1][1]-L[k][1]) for k in range(len(L)-1)]; s=u*sum(d); k=0
            while k<len(d)-1 and s>d[k]: s-=d[k]; k+=1
            w=min(1,s/d[k]); x=L[k][0]+(L[k+1][0]-L[k][0])*w; y=L[k][1]+(L[k+1][1]-L[k][1])*w
            if ok and k==2 and y<ys: x,y=a,ys
            o.hide_render=bool(ok and k==2 and u>.92); o.matrix_world=Matrix.Translation(v3(x,y,0))@m0
    return dict(n=80,anim=anim,camp=8,lastra=48,mobili=[m[0] for m in M],mar=.03)
