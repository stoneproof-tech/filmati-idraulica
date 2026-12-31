
for _l in ('D07','D09'): exec(compile(open(f'/home/claude/corso/lezioni/{_l}/riprese.py').read(),f'/home/claude/corso/lezioni/{_l}/riprese.py','exec'),globals())
SC8='D10'; C10_M=((-37,123,45),(-10,109.4,6),58,8,(-12,110,7)); C10_S=((-14,174,104),(25,166,24),46,7,(22,164,27)); PX=Vector((0,110,7.2))
def girax(c,g): return Matrix.Translation(c)@Matrix.Rotation(g,4,'X')@Matrix.Translation([-x for x in c])
SEG7={0:'abcdef',1:'bc',2:'abged',3:'abgcd',4:'fgbc',5:'afgcd',6:'afgedc',7:'abc',8:'abcdefg',9:'abcdfg'}
class Cifre10:
    def __init__(s,M,h=.09,m=None,n=2,gradi=True):
        s.S=[]; q=h*.5; t=h*.13; m=m or mat('cifra10',c=(.02,.02,.02),r=.5)[0]
        for k in range(n):
            x0=(k-(n-1)/2)*h*.86; D={}
            for c,(x,y,o) in dict(a=(0,h/2,1),b=(q/2,h/4,0),c=(q/2,-h/4,0),d=(0,-h/2,1),e=(-q/2,-h/4,0),f=(-q/2,h/4,0),g=(0,0,1)).items():
                b=scatola('seg',(0,0,0),(q*.86,t,.004) if o else (t,h*.42,.004),m); b.matrix_world=M@Matrix.Translation((x0+x,y,0)); b['nome']='termometro10'; D[c]=b
            s.S.append(D)
        for k in range(8 if gradi else 0): a=k*math.pi/4; b=scatola('seg',(0,0,0),(t*.62,t*.62,.004),m); b.matrix_world=M@Matrix.Translation((n/2*h*.86+h*.10+h*.10*math.cos(a),h*.40+h*.10*math.sin(a),0)); b['nome']='termometro10'
        s.oggetti=[b for D in s.S for b in D.values()]
    def metti(s,v):
        for D,c in zip(s.S,f'{int(round(v)):0{len(s.S)}d}'): [setattr(b,'hide_render',k not in SEG7[int(c)]) for k,b in D.items()]
def termo10(p,v,verso=(0,0,1),alto=1.):
    bi,_=mat('pl_t10',c=(.86,.87,.86),r=.35,coat=.2); ac,_=mat('acciaio5',c=(.55,.56,.57),m=1.,r=.3); lc,n=mat('lcd10',c=(.46,.56,.42),r=.25,coat=.5); n.su('Emission Color',(.46,.56,.42,1)); n.b.inputs['Emission Strength'].default_value=.12; f=Vector(v3(*verso))-Vector(v3(0,0,0)); f.normalize(); up=Vector((0,0,1)); x=up.cross(f).normalized(); R_=Matrix((x,up,f)).transposed().to_4x4(); B=Matrix.Translation(v3(p[0],p[1]+17*alto,p[2]))@R_@Matrix.Scale(1.55,4)
    o=scatola('corpo10',(0,0,0),(.26,.62,.12),bi,.03); o.matrix_world=B; q=scatola('lcd',(0,0,0),(.20,.17,.01),lc,.004); q.matrix_world=B@Matrix.Translation((0,.16,.060)); s=tubo([v3(*p),v3(p[0],p[1]+12.6*alto,p[2])],.016,14,ac,'sonda10'); [w.__setitem__('nome','termometro10') for w in (o,q,s)]; C=Cifre10(B@Matrix.Translation((-.012,.16,.067)),.105); C.metti(v); return C,[o,q,s]+C.oggetti
@ripresa
def d10_cucina():
    R=getti7(True); termo10((17.4,86.0,33.5),54,(.62,.15,.78)); return R
def soffione10(v=None,ferma=False,forza=1.):
    Z=doccia8(None); cam_cm(*C10_S); torcia_luce((60,190,90),(22,170,24),60); m=acqua(sporca=.50,nome='getto_g',tinta=(.62,.76,.86)); N_=14; J=[getto_dritto(m,f'getto{i}',30,12) for i in range(N_)]; d=Vector((0,-.41,.91)); u=Vector((1,0,0)); w=d.cross(u); c0=Vector((22,193.9,20.6)); A=[(0,0)]+[(2.6*math.cos(a),2.6*math.sin(a)) for a in np.linspace(0,2*math.pi,14)[:-1]]; C=None
    if v: C,_=termo10((22.8,146,32.6),v,(-.40,.12,.90))
    def anim(f):
        q=1-sm(fra(f,16,26)) if ferma else 1
        for i,(G,(a,b)) in enumerate(zip(J,A)): p=c0+u*a+w*b; getto_dritto_posa(G,tuple(v3(*p)),v3(0,95,0).z,.020*forza*(.35+.65*q),f*1.5+i*7,testa=1,coda=0 if not ferma or f<22 else sm(fra(f,22,32)),dx=a*.8*K,dy=-1.6*(.6+.4*forza),strozza=.2,trem=.12); G[0].hide_render=bool(ferma and f>32)
    return dict(n=40,anim=anim,camp=8,lastra=44,mobili=[g[0] for g in J],mar=.02)
@ripresa
def d10_tiepida(): return soffione10(28,forza=.75)
@ripresa
def d10_calda(): return soffione10(38)
@ripresa
def d10_ferma(): return soffione10(ferma=True)
@ripresa
def d10_gira():
    Z=doccia8(C10_M)
    def anim(f): Z.metti('termo.manopola',girax(PX,math.radians(110)*sm(fra(f,4,34)))@Z.MW['termo.manopola']) if Z.P['termo.manopola'].parent is None else Z.muovi('termo.manopola',asse=(1,0,0),ang=math.radians(110)*sm(fra(f,4,34)))
    return dict(n=40,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('termo.manopola'),mar=.03)
# ---------- come funziona ----------
def sez10(sporco=False):
    from types import SimpleNamespace; S=SimpleNamespace(); sala_sez(((0,1.2,31),(0,.1,0),62,11,(0,0,0))); P=S.P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; ot=T('tg_ott',(.80,.58,.20)); m,_=mat('ottone_o',c=(.40,.27,.10),m=.7,r=.55); cr,_=mat('cromo_2',c=(.66,.66,.65),m=.55,r=.42); b=lambda Q,n='misc': polig(P,Q,ot,0,n)
    b([(-7,1.8),(-4.4,1.8),(-4.4,4.6),(-5.0,4.6),(-5.0,2.4),(-7,2.4)]); b([(-3.2,1.8),(3.2,1.8),(3.2,4.6),(2.6,4.6),(2.6,2.4),(-2.6,2.4),(-2.6,4.6),(-3.2,4.6)]); b([(4.4,1.8),(7,1.8),(7,2.4),(5.0,2.4),(5.0,4.6),(4.4,4.6)]); b([(-7,-2.4),(-.9,-2.4),(-.9,-5.0),(-1.5,-5.0),(-1.5,-1.8),(-7,-1.8)]) ; b([(.9,-1.8),(7,-1.8),(7,-2.4),(1.5,-2.4),(1.5,-5.0),(.9,-5.0)]); b([(-1.5,-1.8),(-.9,-1.8),(-.9,-2.4),(-1.5,-2.4)]); b([(-7,-1.8),(-6.4,-1.8),(-6.4,1.8),(-7,1.8)]); b([(6.4,-1.8),(7,-1.8),(7,1.8),(6.4,1.8)]); polig(P,[(-7,-2.4),(7,-2.4),(7,2.4),(-7,2.4)],m,1.0,'misc'); [polig(P,Q,m,1.0,'misc') for Q in ([(-5,2.4),(-2.6,2.4),(-2.6,4.6),(-5,4.6)],[(2.6,2.4),(5,2.4),(5,4.6),(2.6,4.6)],[(-1.5,-5),(1.5,-5),(1.5,-2.4),(-1.5,-2.4)])]
    rs=acqua_tagliata_l('acqua_rossa',1.5,(.42,.03,.02),(.93,.36,.28)); bl=acqua_tagliata_l('acqua_blu',1.5,(.03,.12,.42),(.36,.58,.90)); vi=acqua_tagliata_l('acqua_viola',1.4,(.22,.05,.30),(.70,.46,.78)); S.FR=Faccia(P,-6.6,0,-2,4.6,.03,rs,nome='acqua_calda'); S.FB=Faccia(P,0,6.6,-2,4.6,.03,bl,nome='acqua_fredda'); S.FV=Faccia(P,-2.2,2.2,-5,2,.03,vi,nome='acqua_mista')
    pl,_=mat('pl_10',c=(.13,.13,.14),r=.5); tp=T('tg_spo',(.24,.25,.28)); S.sp=[giro(P,[(1.05,-2.0),(1.76,-2.0),(1.76,-1.55),(1.05,-1.55)],0,0,-90,pl,tp,'spola',64),giro(P,[(1.05,1.55),(1.76,1.55),(1.76,2.0),(1.05,2.0)],0,0,-90,pl,tp,'spola',64),giro(P,[(1.05,-2.0),(1.28,-2.0),(1.28,2.0),(1.05,2.0)],0,0,-90,pl,tp,'spola',64)]; ra,_=mat('rame10',c=(.78,.36,.20),m=1.,r=.3); S.ce=[giro(P,[(.001,-1.3),(.62,-1.3),(.62,1.0),(.001,1.0)],0,0,-90,ra,T('tg_rame',(.72,.36,.20)),'cera',48)]; ac,_=mat('acciaio5',c=(.55,.56,.57),m=1.,r=.3); S.st=giro(P,[(.001,1.0),(.22,1.0),(.22,6.3),(.001,6.3)],0,0,-90,ac,T('tg_ste',(.50,.51,.53)),'cera',32); S.M=[o.matrix_world.copy() for o in S.sp+S.ce]; fi=T('tg_fil',(.82,.82,.80)); [polig(P,[(x-1.2,3.5),(x+1.2,3.5),(x+1.2,3.7),(x-1.2,3.7)],fi,-.01,'filtro10') for x in (-3.8,3.8)]
    if sporco:
        ca,_=mat('calcare1',c=(.72,.66,.52),r=.9); rg=np.random.default_rng(4)
        for i in range(90): g=grumo(rg.uniform(.010,.022),i*1.3,'calcare'); g.data.materials[0]=ca; g.location=P(-3.8+rg.uniform(-1.1,1.1),3.82+rg.uniform(-.06,.16),rg.uniform(-.02,.6)); g.hide_render=False; g['nome']='calcare'
    S.posa=lambda x,r=1.: posa10(S,x,r); return S
def posa10(S,x,r=1.):
    P=S.P; d=P.asse(P.u)*(x*K); [setattr(o,'matrix_world',Matrix.Translation(d)@m) for o,m in zip(S.sp+S.ce,S.M)]; zr=S.FR.zona([np.array([(-4.4,1.75),(-3.2,1.75),(-3.2,2.4),(-2.6,2.4),(-2.6,3.45),(-5.0,3.45),(-5.0,2.4),(-4.4,2.4)]),np.array([(-6.35,-1.75),(-2.05+x,-1.75),(-2.05+x,1.75),(-6.35,1.75)]),np.array([(-5,3.72),(-2.6,3.72),(-2.6,4.6),(-5,4.6)])]); zb=S.FB.zona([np.array([(4.4,1.75),(3.2,1.75),(3.2,2.4),(2.6,2.4),(2.6,3.45),(5.0,3.45),(5.0,2.4),(4.4,2.4)]),np.array([(6.35,-1.75),(2.05+x,-1.75),(2.05+x,1.75),(6.35,1.75)]),np.array([(5,3.72),(2.6,3.72),(2.6,4.6),(5,4.6)])]); zv=S.FV.zona([np.array([(-1.5+x,-1.0),(1.5+x,-1.0),(1.5+x,1.0),(-1.5+x,1.0)]),np.array([(-.85,-5),(.85,-5),(.85,-1.0),(-.85,-1.0)])]); S.FR.mostra(S.FR.livello(zr,9)*r); S.FB.mostra(S.FB.livello(zb,9)); S.FV.mostra(S.FV.livello(zv,9))
@ripresa
def d10_dentro():
    S=sez10()
    def anim(f): S.posa(-.0+.42*(sm(fra(f,4,24))*-1+2*sm(fra(f,34,60))-sm(fra(f,68,82))))
    return dict(n=88,anim=anim,camp=8,lastra=40,mobili=S.sp+S.ce+[S.FR.o,S.FB.o,S.FV.o],mar=.03)
@ripresa
def d10_intasato(): S=sez10(True); S.posa(.42,.55); return dict(n=1,anim=lambda f:None,camp=14,lastra=64)
# ---------- smontare ----------
@ripresa
def d10_allenta(): return d08_allenta()
@ripresa
def d10_togli(): return d08_togli()
def filtro10(P0,sporco,nome):
    bi,_=mat('pl_b1',c=(.86,.86,.84),r=.4); re,_=mat('retina1',c=(.42,.43,.44),m=.9,r=.35); O=[]; V,F=tornio([(.078,0),(.102,0),(.106,.01),(.106,.055),(.098,.062),(.078,.062)],64,True); O.append(oggetto(nome,V,F,bi))
    for i in range(16): a=math.pi*i/16; O.append(tubo([Vector((.080*math.cos(t)*math.cos(a),.080*math.cos(t)*math.sin(a),.055+.095*math.sin(t))) for t in np.linspace(0,math.pi,20)],.0014,5,re,nome))
    for j in range(1,9): t=j*math.pi/18; r=.080*math.cos(t); O.append(tubo([Vector((r*math.cos(a),r*math.sin(a),.055+.095*math.sin(t))) for a in np.linspace(0,2*math.pi,40)],.0014,5,re,nome))
    C=[]
    if sporco:
        ca,_=mat('calcare1',c=(.72,.66,.52),r=.9); sa,_=mat('ruggine10',c=(.30,.13,.05),r=.9); rg=np.random.default_rng(6)
        for i in range(210): a=rg.uniform(0,6.28); t=math.asin(rg.uniform(0,1)); g=grumo(rg.uniform(.004,.014),i*1.3,nome+'_c'); g.data.materials[0]=ca if i%4 else sa; g.location=(.083*math.cos(t)*math.cos(a),.083*math.cos(t)*math.sin(a),.055+.098*math.sin(t)); g.hide_render=False; C.append(g)
    [o.__setitem__('nome',nome) for o in O]; [o.__setitem__('nome','calcare') for o in C]; G=gruppo(O+C); G.location=v3(*P0); return G,O,C
@ripresa
def d10_retro():
    banco2(((-6,30,33),(0,1.8,0),52,9,(-7,2.4,0))); Z=importa('D10',solo=('misc','termo')); Z.libera('termo.filtro_c'); T=Matrix.Translation((0,2.9,0))@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Translation((0,-110,-7.2)); Z.metti('misc',T@Z.MW['misc'])
    def anim(f): s=sm(fra(f,4,30)); Z.metti('termo.filtro_c',Matrix.Translation((-1.5*s,6.5*s-1.5*max(0,s-.6),4.5*s))@T@Z.MW['termo.filtro_c'])
    return dict(n=38,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('termo.filtro_c'),mar=.03)
@ripresa
def d10_lava():
    banco2(((0,6.6,6.4),(0,.65,.05),62,9,(0,.9,0))); G,O,C=filtro10((0,.05,0),True,'filtro10'); rg=np.random.default_rng(2); T=[rg.uniform(.05,.95) for _ in C]; A_,c=attrezzo('scovolino')
    def anim(f):
        e=sm(fra(f,3,12)); u=sm(fra(f,54,66)); w=1-e+u; a=max(0,f-12)*.34; k=1-fra(min(54,max(12,f)),12,54); c.matrix_basis=W0@Matrix.Translation((.9*math.cos(a)+5*w,1.35+7*w,.8*math.sin(a)+2*w))@Vector((.75,.42,.50)).normalized().to_track_quat('Y','Z').to_matrix().to_4x4()@Matrix.Rotation(f*.5,4,'Y')@Matrix.Scale(.42,4); [setattr(g,'hide_render',bool(t>k)) for g,t in zip(C,T)]
    return dict(n=70,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.scovolino')+C,mar=.03)
@ripresa
def d10_manopola():
    Z=doccia8(C10_M); Z.libera('termo.manopola'); se,_=mat('segno10',c=(.02,.02,.02),r=.6)
    def anim(f): s=sm(fra(f,3,32)); Z.metti('termo.manopola',Matrix.Translation((-15*s,-6*s*s,9*s*s))@Z.MW['termo.manopola'])
    return dict(n=38,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('termo.manopola'),mar=.03)
@ripresa
def d10_cartuccia():
    Z=doccia8(C10_M,('termo.manopola',)); Z.libera('termo.cartuccia'); A_,c=attrezzo('chiave_rullino'); T=[(12,26),(36,50)]
    def anim(f):
        g=sum(sm(fra(f,a,b)) for a,b in T); r=sm(fra(f,26,36)); q=1-sm(fra(f,1,11))+sm(fra(f,52,62)); m=min(1,max(0,fra(f,62,88))); gi=g*54/360+2.4*m; x=-.42*gi; e=sm(fra(f,88,112)); c.matrix_basis=W0@Matrix.Translation((-11.2+x-9*q,110-4*q,7.2+8*q))@Matrix.Rotation(math.radians(-150+54*g-54*r),4,'X')@Matrix.Rotation(math.radians(-90),4,'Z')@Matrix.Rotation(math.radians(90),4,'Y'); Z.metti('termo.cartuccia',Matrix.Translation((x-13*e,-4*e*e,7*e*e))@girax(PX,-gi*2*math.pi)@Z.MW['termo.cartuccia'])
    return dict(n=118,anim=anim,camp=8,lastra=44,mobili=lambda f:Z.oggetti('termo.cartuccia')+(A_.oggetti('a.chiave_rullino') if f<64 else []),mar=.03)
