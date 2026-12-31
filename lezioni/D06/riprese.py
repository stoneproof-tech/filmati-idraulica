
exec(compile(open('/home/claude/corso/lezioni/D04/riprese.py').read(),'/home/claude/corso/lezioni/D04/riprese.py','exec'),globals())
C6A=((24,68,38),(7.2,56.2,4.4),52,7,(7.5,55.5,5)); ARF=('arresto_f','arresto_f.comando')
@ripresa
def d06_vuoto():
    Z=sotto4(C6A); A_,c=attrezzo('cacciavite_taglio'); R=Matrix(((0,0,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1))); E_=Esce((7.5,55,6.25),(-.6,-1),2,(0,0,6))
    def anim(f): t=sm(fra(f,2,14)); g=max(0,fra(min(f,58),16,58))*1.6; Z.muovi('arresto_f.comando',giri=-g); c.matrix_basis=W0@Matrix.Translation(Vector((7.5,55,6.25))+E_(1-t))@Matrix.Rotation(-g*2*math.pi,4,'Z')@R
    return dict(n=62,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.cacciavite_taglio')+Z.oggetti('arresto_f.comando'),mar=.03)
def corpo6(P,ot,to):
    b=lambda Q: polig(P,Q,to,0,'arresto_f'); b([(-3.1,1.1),(-.35,1.1),(-.35,.55),(0,.55),(0,1.5),(-.35,1.5),(-.35,3.6),(-.9,3.6),(-.9,1.6),(-3.1,1.6)]); b([(-3.1,-1.1),(-.35,-1.1),(-.35,-.55),(0,-.55),(0,-1.1),(2.6,-1.1),(2.6,-1.6),(-3.1,-1.6)]); b([(1.05,3.6),(1.6,3.6),(1.6,1.0),(3.7,1.0),(3.7,.40),(1.9,.40),(1.9,.75),(1.05,.75)]); b([(1.9,-.40),(3.7,-.40),(3.7,-1.0),(2.6,-1.0),(2.6,-1.6),(1.9,-1.6)])
    dietro=[(-3.1,1.6),(-.9,1.6),(-.9,3.6),(1.6,3.6),(1.6,1.0),(3.7,1.0),(3.7,-1.0),(2.6,-1.6),(-3.1,-1.6)]; o=polig(P,dietro,ot,.9,'arresto_f'); return o
def asta6(P,r,u0,lung,m,nome,taglio=False):
    V,F=tornio([(.001,0),((r-.05)*K,0),(r*K,.05*K),(r*K,(abs(lung)-.05)*K),((r-.05)*K,abs(lung)*K),(.001,abs(lung)*K)],40); o=oggetto(nome,V,F,m); o['nome']=nome; O=[o]
    if taglio: ne,_=mat('nero6',c=(.02,.02,.02),r=.6); q=scatola('tacca6',(0,0,.002),(2*r*K*.98,.16*K,.02),ne); q['nome']=nome; q.parent=o
    o.matrix_world=Matrix.Translation(P(u0,0,0))@(-P.asse(P.u)).to_track_quat('Z','Y').to_matrix().to_4x4(); bpy.context.view_layer.update(); return o
@ripresa
def d06_dentro():
    sala_sez(((.45,2.0,30.2),(.45,.95,0),62,11,(0,.6,0))); m,_=mat('ottone_o',c=(.40,.27,.10),m=.7,r=.55); to=tinta_taglio('tg_ott',(.80,.58,.20)); ac,_=mat('acciaio5',c=(.55,.56,.57),m=1.,r=.3); go,_=mat('gomma_2',c=(.03,.03,.032),r=.55); cr,_=mat('cromo_2',c=(.66,.66,.65),m=.55,r=.42); V=[]; F_=[]; W=[]
    for k,(x0,rotto) in enumerate(((-4.85,False),(3.65,True))):
        P=Piano((x0+.4,-.2,0),(1,0,0),(0,1,0),(0,0,-1)); corpo6(P,m,to); ste=asta6(P,.36,3.9,-(2.7 if not rotto else 1.75),ac,'stelo6'); te=asta6(P,.62,4.4,-.5,cr,'arresto_f.comando',True); pu=[giro(P,[(.001,0),(.34,0),(.34,.75),(.001,.75)],.62,0,-90,ac,tinta_taglio('tg_ste',(.50,.51,.53)),'otturatore6',40),giro(P,[(.001,0),(.82,0),(.82,-.30),(.001,-.30)],.62,0,-90,go,tinta_taglio('tg_gom',TG['gom']),'guarn6',48)]
        [setattr(o,'location',o.location+v3(0,0,.09)) for o in pu]; bpy.context.view_layer.update(); F=Faccia(P,-3.1,1.7,-1.2,3.7,.02); z0=F.zona([np.array([(-3.1,-1.08),(-.33,-1.08),(-.33,-.53),(.02,-.53),(.02,.53),(-.33,.53),(-.33,1.08),(-3.1,1.08)])]); z1=F.zona([np.array([(.0,-1.08),(1.88,-1.08),(1.88,.73),(1.03,.73),(1.03,3.6),(-.33,3.6),(-.33,1.52),(.0,1.52)])]); F_.append((F,z0,z1)); W.append((P,ste,te,pu,[o.matrix_world.copy() for o in [ste,te]+pu],rotto))
    def anim(f):
        t=fra(min(56,max(8,f)),8,56)
        for (F,z0,z1),(P,ste,te,pu,M,rotto) in zip(F_,W):
            d=P.asse(P.u)*(-.50*K*t*1.0); av=0 if rotto else 1
            for o,m0 in zip([ste,te],M[:2]): o.matrix_world=Matrix.Translation(d*(.55 if rotto else 1))@m0@Matrix.Rotation(-t*2*math.pi*2.2,4,'Z')
            for o,m0 in zip(pu,M[2:]): o.matrix_world=Matrix.Translation(d*av)@m0
            ch=0 if rotto else sm(fra(f,48,58)); liv=3.6-3.0*sm(fra(f,58,76))*(1 if not rotto else 0); F.mostra(F.livello(z0,9),F.livello(z1,liv if not rotto else 9))
    return dict(n=80,anim=anim,camp=8,lastra=40,mobili=[o for w in W for o in [w[1],w[2]]+w[3]]+[f[0].o for f in F_],mar=.03)
# ---------- la valvola generale ----------
def esag(r,z0,z1,m,nome='dado',sm_=.012): V,F=tornio([(.001,z0),(r-sm_,z0),(r,z0+sm_),(r,z1-sm_),(r-sm_,z1),(.001,z1)],6); o=oggetto(nome,V,F,m,False); return o
def generale(cam=((21,111,90),(1.0,92.0,4),48,8,(0,94,5)),contatore=True):
    if 'Contatore9' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/contatore.py').read(),'contatore.py','exec'),globals())
    from types import SimpleNamespace; S=SimpleNamespace(); luce_stanza('apartment',330,.85,[('finestra',(-9,-9,15),(0,0,9.8),(6,6),1500,(1,.985,.96)),('riempi',(9,-10,12),(0,0,9.8),(6,6),560,(.97,.98,1))]); m,n=mat('intonaco9',c=(.36,.34,.31),r=.9); tc=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':7.0,'Detail':7.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.22,'Distance':.05}); n.su('Normal',b.outputs[0]); nm(scatola('muro',v3(0,100,-5),(40,1,26),m),'muro')
    mu,n=mat('zinco_g',c=(.58,.59,.60),m=1.,r=.38); v=n('ShaderNodeTexVoronoi',{'Vector':n('ShaderNodeNewGeometry').outputs['Position'],'Scale':9.}); q=n('ShaderNodeMapRange',{'Value':n('ShaderNodeSeparateColor',{0:v.outputs['Color']}).outputs[0],'To Min':.30,'To Max':.46}); n.su('Roughness',q.outputs[0]); W=lambda y: Matrix.Translation((0,y,4.5))
    tubo([v3(0,60,4.5),v3(0,94.4,4.5)],.13,40,mu,'tubo_acqua'); tubo([v3(0,101.6,4.5),v3(0,150,4.5)],.13,40,mu,'tubo_acqua')
    A1,c1=attrezzo('valvola9'); c1.matrix_basis=W0@W(98); [o.__setitem__('nome','valvola_generale') for o in A1.oggetti('a.valvola9')]
    A2,c2=attrezzo('leva9'); c2.matrix_basis=W0.copy(); S.leva=fondi9(A2.oggetti('a.leva9'),'leva_generale'); S.posa=lambda t: setattr(S.leva,'matrix_world',Matrix.Translation(v3(0,98,8.6))@Matrix.Rotation(math.radians(90)*t,4,'Y')); S.posa(0)
    if contatore:
        S.cont=Contatore9(0,80,4.5); S.gir=S.cont.st
    cam_cm(*cam); return S
@ripresa
def d06_generale():
    S=generale()
    def anim(f): S.posa(sm(fra(f,4,34))); S.gir.rotation_euler=(math.pi/2,min(f,22)*.3,0)
    return dict(n=42,anim=anim,camp=8,lastra=48,mobili=[S.leva,S.gir],mar=.03)
# ---------- smontare, canapa, montare ----------
@ripresa
def d06_svita():
    Z=sotto4(C6A,FL); A_,c=attrezzo('chiave_rullino'); T=[(12,26),(36,50)]; I=['arresto_f']; E_=Esce((7.5,55,2.0),(.7,-1),24,(0,-4,2))
    def anim(f):
        g=sum(sm(fra(f,a,b)) for a,b in T); r=sm(fra(f,26,36)); q=1-sm(fra(f,1,10))+sm(fra(f,52,60)); c.matrix_basis=W0@Matrix.Translation(Vector((7.5,55,2.0))+E_(q))@Matrix.Rotation(math.radians(200+50*g-50*r),4,'Z')@Matrix.Rotation(math.radians(90),4,'X'); t=.14*g/2+.86*min(1,max(0,fra(f,62,94))); u=fra(min(116,max(94,f)),94,116); u=u*u*(1.6-.6*u); M=Matrix.Translation((8*u,-20*u,2.6*t+7*min(1,u*2.5)))@Matrix.Translation((7.5,55,0))@Matrix.Rotation(t*2*math.pi*2.0,4,'Z')@Matrix.Translation((-7.5,-55,0)); [Z.metti(i,M@Z.MW[i]) for i in I]
    return dict(n=120,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.chiave_rullino')+Z.oggetti(*I),mar=.03)
@ripresa
def d06_presa():
    Z=sotto4(C6A,FL+ARF); A_,c=attrezzo('scovolino'); E_=Esce((7.5,55,-.6),(-.6,-1),4,(0,0,9)); ott,_=mat('setole_o',c=(.62,.44,.16),m=.9,r=.38)
    L6=sorted(A_.oggetti('a.scovolino'),key=lambda o:-len(o.data.vertices)); [setattr(q,'material',ott) for o in L6[:1] for q in o.material_slots]
    ve,_=mat('canapa_v6',c=(.46,.33,.16),r=.9); rg=np.random.default_rng(6); FI=[]
    for i in range(64):
        a=rg.uniform(0,2*math.pi); r0=rg.uniform(.80,.98); da=rg.uniform(.25,1.1)*(1 if i%3 else -1); L=[v3(*( (r0+.55*k/4*rg.uniform(.5,1.2))*np.array([math.cos(a+da*k/4),math.sin(a+da*k/4),0])+np.array([0,0,.02+.50*(k/4)**1.5*rg.uniform(.6,1.2)]) )) for k in range(5)]; q=tubo(L,.0062*rg.uniform(.7,1.6),6,ve,'canapa_vecchia'); q['nome']='canapa_vecchia'; FI.append((q,rg.uniform(15,46),rg.uniform(-3,3),rg.uniform(4,10),rg.uniform(-5,5)))
    def anim(f):
        e=sm(fra(f,2,12)); u=sm(fra(f,50,60)); q=1-e+u; c.matrix_basis=W0@Matrix.Translation(Vector((7.5,55,-.6+1.1*math.sin(f*.45)*e))+E_(q))@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Rotation(f*.6,4,'Y')@Matrix.Diagonal((.42,.8,.42,1))
        for o,t0,vx,vz,gi in FI: t=max(0,(f-t0)/24); o.matrix_world=Matrix.Translation(v3(7.5+vx*t,55-170*t*t,.05+vz*t))@Matrix.Rotation(gi*t,4,'Y'); o.hide_render=bool(55-170*t*t<30)
    return dict(n=64,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.scovolino')+[q[0] for q in FI],mar=.03)
def filetto6(r=1.03,L=1.9,n=9,tipo='maschio'):
    ot,_=mat('ottone_2',c=(.72,.50,.19),m=1.,r=.26); cr,_=mat('cromo_f',c=(.80,.81,.82),m=1.,r=.08); P=[(.001,0),((r-.22)*K,0),((r-.10)*K,.04*K)]
    for i in range(n): z=.10+i*(L-.15)/n; P+=[((r-.10)*K,z*K),(r*K,(z+.07)*K),((r-.10)*K,(z+.15)*K)]
    P+=[((r+.02)*K,L*K),((r+.45)*K,(L+.05)*K),((r+.45)*K,(L+1.0)*K),((r+.1)*K,(L+1.05)*K),((r+.1)*K,(L+4)*K),(.001,(L+4)*K)]; V,F=tornio(P,72); o=oggetto('filetto',V,F,ot); o['nome']='filetto'; return o
def officina6():
    G=dict(globals())
    for p in ('/home/claude/corso/lezioni/C08/riprese.py','/home/claude/corso/lezioni/comuni/banco.py','/home/claude/corso/lezioni/B01/riprese.py'): exec(compile(open(p).read(),p,'exec'),G)
    return G
@ripresa
def d06_canapa():
    G=officina6(); cil_,lx=G['cil'],G['lungo_x']; G['banco_b'](((5.6,8.2,15.2),(.55,.02,0),52,8,(.9,.5,.9)),False); G['morsa_b'](-5.9,1.24,6.4); ot,_=mat('ottone_n6',c=(.78,.74,.66),m=1.,r=.20); cr,_=mat('cromo_f',c=(.80,.81,.82),m=1.,r=.08); pn,_=mat('panno6m',c=(.56,.49,.38),r=.95); bu,_=mat('buio6',c=(.006,.006,.006),r=1.)
    L=[G['filetto_b']('filetto',1.75,-.02,1.032,ot),cil_('filetto',[(.68,.2),(.68,1.75),(.90,1.75)],ot,64),cil_('filetto',[(.001,.6),(.68,.6)],bu,32),cil_('corpo6',[(1.0,-.02),(1.10,-.05),(1.10,-.34),(1.0,-.36)],cr,72),cil_('corpo6',[(1.0,-1.40),(1.02,-1.42),(1.02,-9.0),(.9,-9.1)],cr,72)]
    V,F=tornio([(1.0*K,-1.42*K),(1.29*K,-1.42*K),(1.38*K,-1.33*K),(1.38*K,-.45*K),(1.29*K,-.36*K),(1.0*K,-.36*K)],6); h=oggetto('corpo6',V,F,cr,False); h['nome']='corpo6'; L.append(h); lx(L); [o.__setitem__('nome','filetto' if 'filetto' in o.name else 'corpo6') for o in L]
    for s_ in (1,-1):
        for p_,d_ in (((-5.9,-.15,s_*1.16),(.68,.014,.32)),((-5.9,1.36,s_*1.62),(.68,.10,.014))): q=scatola('panno6',v3(*p_),d_,pn,.006); q['nome']='panno6'
    A=G['Avvolge'](G['m_canapa'](),giri=6.5); o_,S=G['pasta1'](0); o_['nome']='pasta_verde'; P_,c=attrezzo('pennello')
    def anim(f):
        k=.012+.988*fra(min(72,max(5,f)),5,72); A.metti(k,True,max(.02,min(24.,(1-k)*170))); t=fra(min(112,max(84,f)),84,112); v=1-sm(fra(f,74,85))+sm(fra(f,112,124)); b=max(-1.1,min(1.2,math.sin(t*9)*1.1)); x=.25+1.2*abs(math.sin(t*6.5)); S.metti(sm(fra(f,85,110)))
        c.matrix_basis=W0@G['asse_y']((x+4*v,1.12*math.cos(b)+6*v,1.12*math.sin(b)+9*v),(1.15,.55*math.cos(b)+.35,.40*math.sin(b)+.30),0)@Matrix.Scale(.5,4)
    return dict(n=125,anim=anim,camp=8,lastra=52,mobili=[A.o,o_]+P_.oggetti('a.pennello'),mar=.03)
@ripresa
def d06_avvita():
    Z=sotto4(C6A,FL); A_,c=attrezzo('chiave_rullino'); I=['arresto_f']; E_=Esce((7.5,55,2.0),(.7,-1),24,(0,-4,2))
    def anim(f):
        u=1-fra(min(18,max(1,f)),1,18); u=u*u*(1.6-.6*u); t=.80*min(1,max(0,fra(f,18,52)))+.20*sm(fra(f,68,86)); g=sm(fra(f,68,86)); q=1-sm(fra(f,56,66))+sm(fra(f,88,98)); M=Matrix.Translation((8*u,-20*u,2.6*(1-t)+7*min(1,u*2.5)))@Matrix.Translation((7.5,55,0))@Matrix.Rotation(-(t-1)*2*math.pi*1.75,4,'Z')@Matrix.Translation((-7.5,-55,0)); [Z.metti(i,M@Z.MW[i]) for i in I]; c.matrix_basis=W0@Matrix.Translation(Vector((7.5,55,2.0))+E_(q))@Matrix.Rotation(math.radians(250-126*g),4,'Z')@Matrix.Rotation(math.radians(90),4,'X')
    return dict(n=104,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.chiave_rullino')+Z.oggetti(*I),mar=.03)
@ripresa
def d06_carta():
    Z=sotto4(C6A); A_,c=attrezzo('carta')
    def anim(f): s=1-sm(fra(f,3,28)); c.matrix_basis=W0@Matrix.Translation((7.5+9*s,52.0-6*s,3.0+12*s))@Matrix.Rotation(math.radians(8),4,'X')
    return dict(n=40,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.carta'),mar=.03)
# ---------- 27/12, «Così li vogliooooo»: LA VALVOLA GENERALE CON LA MANO. Stessa valvola e stesso contatore, scena con la mano di O01 (o01_chiude). La usano 16 lezioni con questi fermi: 0 aperta, senza mano · 10 la mano è sulla leva · 30-33 di traverso, senza mano. All'indietro si riapre
def _altra27(lez):
    k='_altra27_'+lez; g=globals()
    if k not in g: d={a:b for a,b in g.items() if not a.startswith('_altra')}; d['R']=RR={}; d['ripresa']=lambda f: (RR.__setitem__(f.__name__,f),f)[1]; d['LEZ']=lez; exec(compile(open(f'/home/claude/corso/lezioni/{lez}/riprese.py').read(),lez,'exec'),d); g[k]=d
    return g[k]
@ripresa
def d06_generale(): d=_altra27('O01')['o01_chiude'](); d['n']=42; return d
