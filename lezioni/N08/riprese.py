
for _p in ('/home/claude/corso/lezioni/N07/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CP8=((20,118,52),(0,97.5,2),54,9,(0,97,5)); PG8=('g.guarn','g.gus_su','g.gus_giu','g.bull_1','g.bull_2')
def banco8(cam=CP8,via=(),bx=0.):
    Z=importa('N08',togli=('cas','telo')); luce_bagno(forza=.75); area('davanti',v3(cam[0][0]+50,cam[0][1]+60,cam[0][2]+40),v3(*cam[1]),(9,9),620,(1,.98,.95)); [Z.mostra(i,i not in via) for i in PG8+('g.b',)+tuple(via) if i in Z.P]; [Z.libera(i) for i in PG8+('g.b',) if i in Z.P and Z.P[i].parent is not None]; Z.metti('g.b',Matrix.Translation((bx,0,0))@Z.MW['g.b']); cam_cm(*cam); return Z
def sp(Z,i,x=0.,y=0.,z=0.): Z.metti(i,Matrix.Translation((x,y,z))@Z.MW[i])
@ripresa
def n08_tubi(): banco8(((24,120,66),(3,97.,1),46,9,(3,97,5)),via=PG8,bx=9.); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def n08_guarn():
    Z=banco8(((22,118,60),(1,97.5,2),50,9,(1,97,5)),via=PG8[1:],bx=11.)
    def anim(f): a=sm(fra(f,3,24)); b=sm(fra(f,30,52)); c=sm(fra(f,58,76)); sp(Z,'g.guarn',9.*(1-a)-3.4*(a-c),5*(1-a)**2,9*(1-a)**2); sp(Z,'g.b',11.*(1-b))
    return dict(n=84,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('g.guarn','g.b'),mar=.03)
@ripresa
def n08_gusci():
    Z=banco8(via=PG8[1:])
    def anim(f): a=1-sm(fra(f,4,32)); b=1-sm(fra(f,40,66)); [setattr(o,'hide_render',False) for i in ('g.gus_su','g.gus_giu') for o in Z.oggetti(i)]; sp(Z,'g.gus_giu',0,-3.2*min(1,a*2.2),17*max(0,a-.35)/.65); sp(Z,'g.gus_su',0,15*b,5*b)
    return dict(n=74,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('g.gus_su','g.gus_giu'),mar=.03)
@ripresa
def n08_bulloni():
    Z=banco8(((26,122,44),(0,98.,2),54,9,(0,98,5))); A_,u=attrezzo('chiave_fissa'); C={1:(0,98.6,-2.2),2:(0,98.6,8.2)}; bpy.context.view_layer.update(); to=max((o.matrix_world@v.co).z for o in Z.oggetti('g.bull_2') for v in o.data.vertices)/K
    def anim(f):
        a=1-sm(fra(f,3,22)); k=0 if f<56 else 1; t=(f-28)-28*k; j=(2,1)[k]; gg={1:0.,2:0.}; g=-math.radians(80)*sm(fra(t,9,23)); gg[j]=g; gg[(1,2)[k-1] if k else 1]=gg.get((1,2)[k-1] if k else 1,0.)
        if k==1: gg[2]=-math.radians(80)
        for i in (1,2): c=Vector(C[i]); Z.metti(f'g.bull_{i}',Matrix.Translation(c+Vector((0,9*a,0)))@Matrix.Rotation(gg[i]+10*a,4,'Y')@Matrix.Translation(-c)@Z.MW[f'g.bull_{i}'])
        e=1-sm(fra(t,0,8))+(sm(fra(t,23,28)) if k==0 else sm(fra(t,25,34))); c=C[j]; posa_chiave(u,(c[0],to-.5,c[2]),(0,1,0),(-.34,0,-.94) if j==1 else (.87,0,.50),math.degrees(g)*60/80,alto=9*e,entra=(4*e,0,6*e if j==2 else -4*e)); [setattr(o,'hide_render',f<26) for o in A_.oggetti('a.chiave_fissa')]
    return dict(n=92,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.chiave_fissa')+Z.oggetti('g.bull_1','g.bull_2'),mar=.03)
@ripresa
def n08_finito(): banco8(); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def n08_dentro():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ro,aq,gu,go=T('ros9',(.52,.04,.03)),T('acq1',(.16,.42,.52)),T('gus9',(.42,.44,.47)),T('gomv',(.12,.12,.13)); polig(P,[(-11.5,-2.6),(11.5,-2.6),(11.5,2.6),(-11.5,2.6)],aq,.01,'acqua')
    for s in (1,-1):
        for e in (-1,1): polig(P,[(e*.22,s*2.6),(e*11.5,s*2.6),(e*11.5,s*3.35),(e*4.0,s*3.35),(e*4.0,s*2.98),(e*2.9,s*2.98),(e*2.9,s*3.35),(e*.22,s*3.35)],ro,.004,'tubo_sc9')
        polig(P,[(-4.0,s*3.02),(-2.95,s*3.02),(-2.95,s*3.7),(-2.5,s*4.95),(2.5,s*4.95),(2.95,s*3.7),(2.95,s*3.02),(4.0,s*3.02),(4.0,s*5.2),(3.2,s*6.0),(-3.2,s*6.0),(-4.0,s*5.2)],gu,.002,'guscio9')
    G=[[polig(P,[(-2.45,s*(3.36)),(-.9,s*3.36),(-.75,s*(3.80+.0*u)),(-1.7,s*(3.95-.20*u)),(-1.7,s*4.45),(1.7,s*4.45),(1.7,s*(3.95-.20*u)),(.75,s*3.80),(.9,s*3.36),(2.45,s*3.36),(2.45,s*(4.70+.2*u)),(-2.45,s*(4.70+.2*u))],go,-.001,'guarn_c9') for s in (1,-1)]+[polig(P,[(-.22,s*2.6),(.22,s*2.6),(.72,s*3.78),(1.66,s*3.98),(1.66,s*4.42),(-1.66,s*4.42),(-1.66,s*3.98),(-.72,s*3.78)],aq if u>0 else T('int9',(.10,.12,.14)),.001,'acqua') for s in (1,-1)] for u in (0,.5,1.)]; F=[freccia_p(P,[(e*1.15,s*4.2),(e*1.15,s*3.62)],.18,T('ge1',(.95,.85,.35)),-.02,'spinge9') for e in (1,-1) for s in (1,-1)]
    def anim(f): cambia(G,0 if f<14 else 1 if f<22 else 2); [setattr(o,'hide_render',f<26 or f%14>10) for q in F for o in q]
    return dict(n=60,anim=anim,camp=8,lastra=48,mobili=[o for q in G+F for o in q],mar=.03)
@ripresa
def n08_fessura():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; gu,ro,aq,go,ac=T('gus9',(.42,.44,.47)),T('ros9',(.52,.04,.03)),T('acq1',(.16,.42,.52)),T('gomv',(.12,.12,.13)),T('acs2',(.62,.64,.67)); D=[]
    for x,ok in ((-6.8,True),(6.8,False)):
        polig(P,cerchio_p(x,0,2.7,48),ro,.006,'tubo_sc9'); polig(P,cerchio_p(x,0,2.2,44),aq,.004,'acqua'); polig(P,cerchio_p(x,0,3.15,50),go,.007,'guarn_c9'); O=[]
        for s in (1,-1):
            A=[(x+3.15*math.cos(t),s*3.15*math.sin(t)) for t in np.linspace(0,math.pi,34)]; B=[(x+4.1*math.cos(t),s*4.1*math.sin(t)) for t in np.linspace(math.pi-.32,.32,30)]; o=polig(P,A+[(x-5.6,0),(x-5.6,s*1.15),(x-3.95,s*1.3)]+B+[(x+3.95,s*1.3),(x+5.6,s*1.15),(x+5.6,0)],gu,.002,'guscio9'); O.append((o,o.matrix_world.copy(),s))
        bu=[polig(P,[(x+e*4.85-.28,-2.0),(x+e*4.85+.28,-2.0),(x+e*4.85+.28,2.0),(x+e*4.85-.28,2.0)],ac,.0,'bullone9') for e in (1,-1)]+[polig(P,[(x+e*4.85-.62,s*1.2),(x+e*4.85+.62,s*1.2),(x+e*4.85+.62,s*1.8),(x+e*4.85-.62,s*1.8)],T('ott1',(.80,.58,.20)),-.001,'bullone9') for e in (1,-1) for s in (1,-1)]; bm=[(b,b.matrix_world.copy()) for b in bu[2:]]
        piz=[polig(P,[(x+3.0,-.18),(x+4.4,-.30),(x+4.6,0),(x+4.4,.30),(x+3.0,.18)],go,-.002,'guarn_c9')] if not ok else []; D.append((ok,O,bm)); testo_p(P,x,-6.4,.85,'SI TOCCANO' if ok else 'GOMMA PIZZICATA',T('si9' if ok else 'no9',(.45,.85,.50) if ok else (.95,.35,.25)),-.03,'gradi5')
    def anim(f):
        u=1-sm(fra(f,6,40))
        for ok,O,bm in D:
            for o,m,s in O: d=.95*u+(0 if ok else .30); o.matrix_world=Matrix.Translation(v3(0,s*d,0))@m
            for i,(b,m) in enumerate(bm): s=1 if i%2==0 else -1; b.matrix_world=Matrix.Translation(v3(0,s*(.95*u+(0 if ok else .30)),0))@m
    return dict(n=50,anim=anim,camp=8,lastra=48,mobili=[o for d in D for o,_,_ in d[1]]+[b for d in D for b,_ in d[2]],mar=.03)
@ripresa
def n08_flessibile():
    P=foglio_s(((0,0,44),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ro,gu=T('ros9',(.52,.04,.03)),T('gus9',(.42,.44,.47)); mv=[]
    for y,fl in ((3.4,False),(-3.4,True)):
        polig(P,[(-11.6,y-.9),(-.1,y-.9),(-.1,y+.9),(-11.6,y+.9)],ro,.004,'tubo_sc9'); o=polig(P,[(.1,y-.9),(11.6,y-.9),(11.6,y+.9),(.1,y+.9)],ro,.004,'tubo_sc9'); fl and mv.append((o,o.matrix_world.copy(),y)); polig(P,[(-1.5,y-1.6),(1.5,y-1.6),(1.5,y+1.6),(-1.5,y+1.6)],gu,.0,'guscio9'); testo_p(P,-7.6,y+2.1,.85,'FLESSIBILE' if fl else 'RIGIDO',T('sc3',(.97,.97,.95)),-.03,'gradi5')
    def anim(f): a=math.radians(4.2)*math.sin(2*math.pi*f/40.); [setattr(o,'matrix_world',Matrix.Translation(v3(0,y,0))@Matrix.Rotation(a,4,'Y')@Matrix.Translation(-v3(0,y,0))@m) for o,m,y in mv]
    return dict(n=80,anim=anim,camp=8,lastra=48,mobili=[o for o,_,_ in mv],mar=.03)
