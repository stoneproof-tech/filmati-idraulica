
for _p in ('/home/claude/corso/lezioni/L04/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
def tubo5(P,y0,x0=-10.6,x1=7.4,r=1.25,pancia=0.):
    T=tinta_taglio; cu=T('ram8',(.72,.36,.18)); X=np.linspace(x0,x1,60); g=lambda x: pancia*math.exp(-((x-3.4)/1.6)**2); O=[]
    for s_ in (1,-1): O.append(polig(P,[(x,y0+s_*(r+g(x))) for x in X]+[(x,y0+s_*(r+.36+g(x)*.85)) for x in X[::-1]],cu,.0,'tubo_t'))
    return O
def tappo5_(P,y0,x1=7.4,r=1.25): T=tinta_taglio; polig(P,[(x1,y0-r-.5),(x1+1.8,y0-r-.5),(x1+1.8,y0+r+.5),(x1,y0+r+.5)],T('ott1',(.80,.58,.20)),-.004,'rubinetto_chiuso'); polig(P,[(x1+.5,y0+r+.5),(x1+1.3,y0+r+.5),(x1+1.3,y0+r+1.4),(x1+.5,y0+r+1.4)],T('ott3',(.55,.40,.14)),-.004,'rubinetto_chiuso'); polig(P,[(x1-.4,y0+r+1.4),(x1+2.2,y0+r+1.4),(x1+2.2,y0+r+1.9),(x1-.4,y0+r+1.9)],T('sir',(.78,.10,.05)),-.004,'rubinetto_chiuso')
@ripresa
def l05_perche():
    P=foglio_s(((0,.4,36),(0,.4,0),56,11,(0,0,0))); T=tinta_taglio; aq,gh=T('acq1',(.16,.42,.52)),T('ghi5',(.80,.90,.96)); tappo5_(P,-1.0); polig(P,[(-10.6,-2.25),(7.4,-2.25),(7.4,.25),(-10.6,.25)],aq,.01,'acqua'); S=[tubo5(P,-1.0,pancia=p) for p in np.linspace(0,.55,8)]; G=[]; rg=np.random.default_rng(3)
    for l in np.linspace(.3,5.6,14): x0=-8.4; e=[(x0+l+.18*math.sin(i*1.9),-2.22+i*2.44/8.) for i in range(9)]; G.append([polig(P,[(x0-.4*l*.4,-2.22)]+e+[(x0-.4*l*.4,.22)],gh,.004,'ghiaccio5')]+[tratti_p(P,[(x0+rg.uniform(.1,l*.7),-2.0+rg.uniform(0,.6)),(x0+rg.uniform(.1,l*.8),-.2+rg.uniform(-.4,.3))],.05,T('ghi6',(.60,.74,.84)),.002,'ghiaccio5') for _ in range(4)])
    W5=[polig(P,[(3.4+a*1.35,-1+b*(1.25+.55)) for a,b in ((-1,1),(1,1),(1,-1),(-1,-1))],aq,.0101,'acqua')]; M=Mano_s(P,3.4,5.0,1.7,10,7); cr=[tratti_p(P,[(2.6,.78),(3.0,1.02),(3.3,.80),(3.7,1.05),(4.2,.80)],.16,T('sc4',(.05,.05,.06)),-.010,'crepa3')]; J=[Sciame(P,[(3.4+d*.2,1.0),(3.4+d,2.0),(3.4+d*1.9,2.2),(3.4+d*2.8,.6),(3.4+d*3.3,-3.5)],9,.13,aq,-.012,'acqua',4+k,.12) for k,d in enumerate((-.9,-.4,.5,1.1))]
    def anim(f): t=fra1(f,8,62); cambia(G,min(13,int(t*13.99))); M.posa(2.+7.8*max(0,(t-.25)/.75)); cambia(S,min(7,int(max(0,(t-.55)/.45)*7.99))); W5[0].hide_render=t<.75; s=f>=66; cr[0].hide_render=not s; [j.posa(f/11.,s and k%1==0) for k,j in enumerate(J)]
    return dict(n=88,anim=anim,camp=8,lastra=48,mobili=[o for L in G+S for o in L]+W5+cr+[M.o]+[o for j in J for o in j.o],mar=.03)
@ripresa
def l05_verso():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; gh,aq,ca,cu=T('ghi5',(.80,.90,.96)),T('acq1',(.16,.42,.52)),T('cal6',(.98,.45,.16)),T('ram8',(.72,.36,.18)); D=[]; 
    for y0,ok in ((2.2,True),(-3.9,False)):
        for s_ in (1,-1): polig(P,[(-10.6,y0+s_*1.1),(7.4,y0+s_*1.1),(7.4,y0+s_*1.42),(-10.6,y0+s_*1.42)],cu,0.,'tubo_t')
        polig(P,[(7.4,y0+.6),(9.6,y0+.6),(9.6,y0-1.9),(8.4,y0-1.9),(8.4,y0-.6),(7.4,y0-.6)][:0] or [(7.4,y0+1.5),(9.4,y0+1.5),(9.4,y0-1.6),(8.2,y0-1.6),(8.2,y0-1.5),(7.4,y0-1.5)],T('ott1',(.80,.58,.20)),.002,'rubinetto_t'); testo_p(P,9.4,y0+2.2,.80,'GIUSTO' if ok else 'SBAGLIATO',T('si9',(.45,.85,.50)) if ok else T('no9',(.95,.35,.25)),-.02,'gradi5'); S=[]
        for k in np.linspace(0,1,10):
            a,b=(7.4-17.6*k,7.4) if ok else (-1.6-3.6*k,-1.6+3.6*k); L=[polig(P,[(-10.6,y0-1.1),(max(-10.55,a),y0-1.1),(max(-10.55,a),y0+1.1),(-10.6,y0+1.1)],gh,.006,'ghiaccio5')]; 
            if k>0: L.append(polig(P,[(max(-10.55,a),y0-1.1),(b,y0-1.1),(b,y0+1.1),(max(-10.55,a),y0+1.1)],aq,.006,'acqua'))
            if not ok: L.append(polig(P,[(b,y0-1.1),(7.4,y0-1.1),(7.4,y0+1.1),(b,y0+1.1)],gh,.006,'ghiaccio5'))
            S.append(L)
        ph=[polig(P,[(-1.0,2.2),(1.0,2.2),(.7,3.9),(-.7,3.9)],T('sis',(.20,.22,.25)),-.006,'phon5'),polig(P,[(-.4,3.9),(1.9,3.9),(1.9,4.6),(-.4,4.6)][:0] or [(-.35,3.9),(.35,3.9),(.35,5.0),(-.35,5.0)],T('sir',(.78,.10,.05)),-.006,'phon5')]; Mp=[o.matrix_world.copy() for o in ph]; W=Sciame(P,[(8.8,y0-1.5),(8.85,y0-2.2),(8.9,y0-3.4)],7,.15,aq,-.01,'acqua',5,.10); C=Sciame(P,[(0,y0+2.1),(0,y0+1.5)],4,.12,ca,-.012,'calore6',3,.55); D.append((ok,y0,S,ph,Mp,W,C))
    X_=[freccia_p(P,[(-1.6,-3.9),(-3.6,-3.9)],.34,T('ro1',(.98,.45,.30)),-.014,'spinta5'),freccia_p(P,[(-1.6,-3.9),(.4,-3.9)],.34,T('ro1',(.98,.45,.30)),-.014,'spinta5')]
    def anim(f):
        t=fra1(f,8,80)
        for ok,y0,S,ph,Mp,W,C in D:
            j=min(9,int(t*9.99)); cambia(S,j); x=(6.6-15.5*t) if ok else (-1.6+1.6*math.sin(f*.12)); [setattr(o,'matrix_world',Matrix.Translation(v3(x,y0,0))@m) for o,m in zip(ph,Mp)]; C.posa(f/9.,t<1); [setattr(o,'matrix_world',Matrix.Translation(v3(x,0,0))@o.matrix_world) for o in C.o]; W.posa(f/10.,ok and .06<t<1)
        [setattr(o,'hide_render',t<.45) for L in X_ for o in L]
    return dict(n=92,anim=anim,camp=8,lastra=48,mobili=[o for d in D for L in d[2] for o in L]+[o for d in D for o in d[3]+d[5].o+d[6].o]+[o for L in X_ for o in L],mar=.03)
def brina(O,n=5000,r=(.03,.09),seme=3,su=.0):
    rg=np.random.default_rng(seme); C=[]; R=[]; bpy.context.view_layer.update(); A=[]; T=[]
    for o in O:
        if o.type!='MESH' or o.hide_render: continue
        o.data.calc_loop_triangles(); V=np.array([v.co[:] for v in o.data.vertices]); M=np.array(o.matrix_world); V=V@M[:3,:3].T+M[:3,3]; t=np.array([q.vertices[:] for q in o.data.loop_triangles]); T.append(V[t]); 
    T=np.concatenate(T); a=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1); i=rg.choice(len(T),n,p=a/a.sum()); u=rg.uniform(0,1,(n,2)); u=np.where(u.sum(1,keepdims=True)>1,1-u,u); P_=T[i,0]+(T[i,1]-T[i,0])*u[:,:1]+(T[i,2]-T[i,0])*u[:,1:]; m,_=mat('brina5',c=(.90,.93,.96),r=.55,sss=.2); o=palline([tuple(p) for p in P_],[rg.uniform(*r)*K for _ in range(n)],m,'brina5',5,4); o['nome']='brina5'; return o
@ripresa
def l05_brina():
    Z=importa('L05',togli=('cas','telo'),nomi={'muro':'muro_casa'}); luce_bagno(forza=.7); area('davanti',v3(70,130,150),v3(0,60,4),(8,8),560,(.94,.97,1)); [Z.mostra(i,False) for i in ('e.crepa',) if i in Z.P]; cam_cm((26,76,46),(0,61.5,4),50,8,(0,62,5)); brina(Z.oggetti('e.rub'),9000,(.03,.085)); return dict(n=1,anim=lambda f:None,camp=22,lastra=96)
