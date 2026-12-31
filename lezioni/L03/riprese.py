
for _p in ('/home/claude/corso/lezioni/L02/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
@ripresa
def l03_tre():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ot,fe,aq=T('ott1',(.80,.58,.20)),T('fer8',(.55,.57,.60)),T('sil2',(.24,.60,.82)); G=[]
    for k,x in enumerate((-8.4,0,8.4)):
        polig(P,[(x-3.6,.6),(x-1.2,.6),(x-1.2,2.4),(x-3.6,2.4)],fe,.004,'tubo_t'); polig(P,[(x+1.2,.6),(x+3.6,.6),(x+3.6,2.4),(x+1.2,2.4)],fe,.004,'tubo_t'); polig(P,[(x-1.5,.1),(x+1.5,.1),(x+1.5,2.9),(x-1.5,2.9)],ot,0.,'raccordo3'); [polig(P,[(x-1.5,y),(x+1.5,y),(x+1.5,y+.10),(x-1.5,y+.10)],T('ott3',(.55,.40,.14)),-.002,'raccordo3') for y in (.8,1.5,2.2)]
        if k==1: tratti_p(P,[(x+.2,2.9),(x-.1,2.2),(x+.25,1.5),(x-.05,.8),(x+.15,.1)],.12,T('sc4',(.05,.05,.06)),-.006,'crepa3')
        px=(x-1.5,x+.15)[k] if k<2 else None
        if k<2: G.append([goccia_p(P,px,.1-.25,.24,aq,-.02,'goccia3')])
        else: rg=np.random.default_rng(3); [polig(P,cerchio_p(x+rg.uniform(-3.5,3.5),rg.uniform(.15,2.8),rg.uniform(.06,.16),10),aq,-.02,'goccia3') for _ in range(46)]; G.append([goccia_p(P,x+a,.1-.2,.18,aq,-.02,'goccia3') for a in (-2.8,-.6,1.4,3.0)])
        [testo_p(P,x,-4.2-1.05*j,.80,r,T('sc3',(.97,.97,.95)),-.03,'gradi5') for j,r in enumerate((('FILETTO','canapa nuova'),('CORPO','pezzo nuovo'),('TUTTO IL TUBO','condensa'))[k])]
    M=[[(o,o.matrix_world.copy()) for o in L] for L in G]
    def anim(f):
        for k,L in enumerate(M):
            for i,(o,m) in enumerate(L): u=((f+k*7+i*9)%30)/30.; w=max(0,(u-.35)/.65); o.matrix_world=Matrix.Translation(v3(0,-2.6*w*w,0))@m
    return dict(n=60,anim=anim,camp=8,lastra=48,mobili=[o for L in G for o in L],mar=.03)
@ripresa
def l03_sezione():
    P=foglio_s(((0,0,34),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; fe,ot,aq,sec,nu=T('fer8',(.55,.57,.60)),T('ott1',(.80,.58,.20)),T('acq1',(.16,.42,.52)),T('can1',(.50,.38,.20)),T('can2',(.86,.72,.40)); W=[]
    for y0,ok in ((3.3,False),(-3.3,True)):
        n=11; p=1.15; X=[-6.6+i*p for i in range(n)]; cr=.85
        su=[(x+d,y0+(cr if j else 0)) for x in X for j,d in ((0,0),(1,p/2))]; polig(P,[(-11.4,y0-2.0),(6.6,y0-2.0),(6.6,y0)]+[(a,b) for a,b in su[::-1]]+[(-11.4,y0)],fe,.004,'filetto3'); gi=.20; sp=[(a+.04,b+gi+.03) for a,b in su]; polig(P,[(-7.0,y0+2.5),(-7.0,y0+gi+.4)]+sp+[(11.4,y0+gi+.3),(11.4,y0+2.5)],ot,.002,'raccordo3'); polig(P,[(6.6,y0-2.0),(11.4,y0-2.0),(11.4,y0+gi+.3),(6.6,y0+gi+.3)],aq,.012,'acqua')
        polig(P,su+sp[::-1],nu if ok else T('buio5',(.03,.035,.04)),-.002,'canapa')
        if not ok:
            rg=np.random.default_rng(4); [tratti_p(P,[(a,b+gi*.5),(a+.22,b+gi*.5+rg.uniform(-.06,.06))],.06,sec,-.004,'canapa') for a,b in su[::2]]
            for k in range(1,len(su)+1): W.append(polig(P,su[-k:]+sp[-k:][::-1],aq,-.006,'perdita') if k>1 else polig(P,[su[-1],(6.6,y0),(6.6,y0+gi),sp[-1]],aq,-.006,'perdita'))
            W.append(quadri_p(P,[[tuple(q) for q in su+sp[::-1]][:0] or [su[0],su[1],sp[1],sp[0]],[(-7.2,y0+.1),(-6.6,y0+.0),(-6.6,y0+.35),(-7.2,y0+.5)]]+[[su[i],su[i+1],sp[i+1],sp[i]] for i in range(len(su)-1)]+[cerchio_p(-7.35,y0+.05,.34,14)],aq,-.007,'perdita'))
    def anim(f): j=int(fra1(f,6,58)*(len(W)-.01)); [setattr(o,'hide_render',f<6 or i!=j) for i,o in enumerate(W)]
    return dict(n=70,anim=anim,camp=8,lastra=48,mobili=W,mar=.03)
@ripresa
def l03_goccia():
    S=gen5(((24,106,74),(1.0,89,4),46,8,(0,92,5))); g=goccia_mesh(); q=goccia_mesh(); bpy.context.view_layer.update(); T=bvh_mondo([o for o in bpy.data.objects if o.type=='MESH' and not o.hide_render and (o.get('nome') or '').startswith(('valvola_generale','tubo_acqua','tubo'))]); h=T.ray_cast(v3(0,60,4),Vector((0,0,1)),8)[0]; y0=(h.z/K if h else 90); p0=(0.,y0,4.); 
    def anim(f): u=f%34; r=.12+.24*min(1,u/27.); g.location=v3(p0[0],p0[1]-r*.8,p0[2]); g.scale=(r*K,)*3; g.hide_render=u>27; w=(u-27)/24.; y=p0[1]-.5-490*w*w; q.hide_render=not(w>=0 and y>72); q.location=v3(p0[0],y,p0[2]); q.scale=(.036,.036,.046)
    return dict(n=68,anim=anim,camp=10,lastra=72,mobili=[g,q],mar=.03)
