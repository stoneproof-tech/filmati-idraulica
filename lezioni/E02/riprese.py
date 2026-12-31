
exec(compile(open('/home/claude/corso/lezioni/E01/riprese.py').read(),'/home/claude/corso/lezioni/E01/riprese.py','exec'),globals())
SIF=('sifone.corpo','sifone.fondello','sifone.canotto','sifone.ghiera_canotto','sifone.guarnizione','sifone.ghiera_alta','sifone.acqua')
C2_ALTA=((26,62,88),(0,56,20),50,7,(0,57,26)); C2_TUTTO=((34,56,132),(0,42,20),44,8,(0,44,26)); C2_PIL=((22,50,76),(0,66,24),54,7,(0,67,26)); C2_SU=((12,134,84),(0,78,24),50,7,(0,74,26))
def bagno_e02(cam=None,via=(),tub=TUB,torcia=False):
    Z=bagno_e01(cam,tub=tub); [Z.mostra(i,False) for i in via]; torcia and torcia_luce((14,48,60),(0,67,26),24); return Z
@ripresa
def e02_gocciola():
    Z=bagno_e02(((27,60,98),(.8,48.6,24),56,8,(0,50,27))); G=[goccia_mesh() for _ in range(4)]; A=[goccia_mesh() for _ in range(2)]; an=(.62,.98); T=[34,26]; rg=np.random.default_rng(11); L=[]
    for y,r,n in ((59.72,2.90,110),(44.95,3.66,150)): L+=[(r*math.sin(a),y+rg.normal(0,.09),26+r*math.cos(a)) for a in rg.normal(.75,.50,n)]
    Croste(L,(.05,.17),7,nome='calcare'); su=lambda k,r,y: v3(r*math.sin(an[k]),y,26+r*math.cos(an[k]))
    def via(k,w):
        if k==0:
            if w<2.2: return 2.9,59.2-490*(w/24)**2
            if w<11: return 3.70,55.4-1.65*(w-2.2)
            w-=11
        return 3.05,40.4-490*(w/24)**2
    def anim(f):
        for k,t in enumerate(T):
            u=(f+k*11)%t; o=A[k]; r=.10+.24*min(1,u/(t-7)); h=(59.6,40.3)[k]; o.location=su(k,(2.88,3.0)[k],h-r*.8); o.scale=(r*K,)*3; o.hide_render=u>t-7
            for j in range(2): q=G[k*2+j]; w=u-(t-7)+j*t; r_,y=via(k,max(0,w)); q.hide_render=not(0<=w and y>4.5); q.location=su(k,r_,y); q.scale=(.034,.034,.052)
    return dict(n=68,anim=anim,camp=8,lastra=44,mobili=G+A,mar=.02,ombra=(.0,.0,.0,.0))
TUB_SIF=('sifone.tubo','sifone.ghiera_tubo','sifone.rosone'); ESCE=7.6
@ripresa
def e02_alta():
    Z=bagno_e02(C2_ALTA)
    def anim(f): t=min(1,max(0,fra(f,3,44))); Z.muovi('sifone.ghiera_alta',giri=2.8*t,lungo=1.7*t)
    return dict(n=52,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('sifone.ghiera_alta'),mar=.03)
def coda_tubo():
    m,_=mat('cromo_coda',c=(.80,.81,.82),m=1.,r=.09); o=tubo([tuple(v3(0,53.0,5.2-1.6*k)) for k in range(7)],.158,28,m,'coda'); o['nome']='sifone.tubo'; return o
@ripresa
def e02_tubo():
    Z=bagno_e02(((62,37,78),(2,51.0,13),46,8,(0,53,14)))
    c=coda_tubo()
    def anim(f): s=sm(fra(f,5,50)); c.location=v3(0,0,ESCE*s); [Z.muovi(i,su=(0,-1.7 if i=='sifone.ghiera_alta' else 0,(ESCE+(3.4 if i=='sifone.rosone' else 0))*s)) for i in SIF+TUB_SIF]
    return dict(n=60,anim=anim,camp=8,lastra=44,mobili=Z.oggetti(*SIF,*TUB_SIF)+[c],mar=.03)
@ripresa
def e02_giu():
    Z=bagno_e02(((44,64,140),(0,35,20),46,8,(0,40,30))); c=coda_tubo(); O=Z.oggetti(*SIF,*TUB_SIF)+[c]
    def anim(f): s=sm(fra(f,3,40)); c.location=v3(0,-12.5*s,ESCE+1.5*s); [Z.muovi(i,su=(0,-(12.5*s+(1.7 if i=='sifone.ghiera_alta' else 0)),ESCE+1.5*s+(3.4 if i=='sifone.rosone' else 0))) for i in SIF+TUB_SIF]
    return dict(n=46,anim=anim,camp=8,lastra=40,mobili=O,mar=.03)
@ripresa
def e02_lato():
    Z=bagno_e02(((48,66,70),(2,52,11),48,8,(0,53,14)))
    def anim(f): t=1-min(1,max(0,fra(f,3,42))); Z.muovi('sifone.ghiera_tubo',giri=2.6*t,su=(0,0,-2.2*t))
    return dict(n=52,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('sifone.ghiera_tubo'),mar=.03)
VIA_SIF=SIF+('sifone.tubo','sifone.ghiera_tubo','sifone.rosone')
@ripresa
def e02_ghiera():
    Z=bagno_e02(C2_PIL,VIA_SIF,torcia=True); A_,c=attrezzo('pappagallo'); T=[(12,22),(28,38)]; E_=Esce((0,68.9,26),(.8,-1),4,(0,0,5))
    def anim(f):
        g=sum(sm(fra(f,a,b)) for a,b in T); r=sm(fra(f,22,28)); e=sm(fra(f,2,11)); u=sm(fra(f,40,50)); t=.10*g/2+.90*min(1,max(0,fra(f,52,78))); q=1-e+u; a=math.radians(-20+58*g-58*r); c.matrix_basis=W0@Matrix.Translation(Vector((0,68.9,26))+E_(q))@Matrix.Rotation(a+math.radians(180),4,'Y')@Matrix.Rotation(math.radians(0),4,'X'); Z.muovi('piletta.sotto',giri=4*t,lungo=6.6*max(0,(t-.1)/.9)+.2*g/2)
    return dict(n=84,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.pappagallo')+Z.oggetti('piletta.sotto'),mar=.03)
@ripresa
def e02_fuori():
    Z=bagno_e02(C2_SU,VIA_SIF+('piletta.sotto',)); Z.mostra('piletta.capelli',False)
    def anim(f): s=sm(fra(f,3,42)); Z.muovi('piletta',su=(4*max(0,s-.6),20*s,3*s))
    return dict(n=48,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('piletta'),mar=.03)
def buco_lavabo():
    b,_=mat('buio_l',c=(.015,.015,.016),r=1.); g,n=mat('cer_grezza',c=(.62,.58,.50),r=.9); V,F=tornio([(.232,.0),(.262,.003),(.262,-.02),(.232,-.10)],64); o=oggetto('bordo_f',V,F,g); o.location=v3(0,72.52,26); o['nome']='foro'; V,F=tornio([(.001,-.08),(.233,-.08)],48); q=oggetto('buio_f',V,F,b); q.location=v3(0,72.55,26); q['nome']='foro'; return [o,q]
@ripresa
def e02_pulisci():
    Z=bagno_e02(C2_SU,VIA_SIF+('piletta.sotto','piletta')); buco_lavabo(); K_=Croste([(x,72.62+.03*max(0,math.hypot(x,z-26)-2.8),z) for x,_y,z in giro_punti((0,72.6,26),2.5,3.6,230,4)],(.10,.30),5,nome='calcare'); A_,c=attrezzo('spatola'); D=via_q((0,72.7,26),(.8,1),9)
    def anim(f): a=max(0,f-10)*.16-.6; e=sm(fra(f,2,10)); u=sm(fra(f,58,68)); q=1-e+u; x,z=3.1*math.cos(a),26+3.1*math.sin(a); c.matrix_basis=W0@Matrix.Translation((x+D[0]*q,72.7+D[1]*q,z+D[2]*q))@Matrix.Rotation(-a+math.pi/2,4,'Y')@Matrix.Rotation(math.radians(48),4,'X')@Matrix.Diagonal((.55,.8,.8,1)); K_.metti(1-fra(min(58,max(12,f)),12,58))
    return dict(n=72,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.spatola')+K_.oggetti,mar=.03)
def banco2(cam):
    luce_stanza('apartment',330,.75,[('finestra',(-9,-5,11),(0,0,.6),(6,6),1300,(1,.985,.96)),('riempi',(9,-9,8),(0,0,.6),(6,6),380,(.97,.98,1)),('dietro',(0,9,7),(0,0,.6),(8,2),420,(1,.97,.93))]); m,_=mat('panno_b',c=(.16,.20,.24),r=.95); tc=_('ShaderNodeTexCoord'); t=_('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':60.0,'Detail':3.0}); b=_('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.35,'Distance':.02}); _.su('Normal',b.outputs[0]); o=scatola('panno_banco',v3(0,-.5,0),(12,10,.1),m,.02); o['nome']='panno'; cam_cm(*cam)
def silicone_b(): m,_=mat('silicone_b',c=(.86,.86,.84),r=.28,sss=.3,coat=.3); return m
@ripresa
def e02_silicone():
    banco2(((17,33,54),(1,6.2,0),58,8,(0,1.5,2))); Z=importa('E01',solo=('piletta',)); Z.mostra('piletta.capelli',False); Z.mostra('piletta.tappo',False); Z.libera('piletta'); Z.metti('piletta',Matrix.Translation((0,.62,0))@Matrix.Rotation(math.pi,4,'X')@Matrix.Translation((0,-73.0,-26))@Z.MW['piletta']); L=[(2.55*math.cos(a),1.0,2.55*math.sin(a)) for a in np.linspace(.6,.6+2*math.pi,90)]; g=Rivolo(L,None,.30,.26,m=silicone_b(),onde=.0,nome='silicone',norm=(0,1,0)); A_,c=attrezzo('pistola_silicone'); D=via_q((0,1.3,0),(1,.35),10)
    def anim(f): t=fra(min(62,max(8,f)),8,62); g.posa(0,max(.0,t)); a=.6+2*math.pi*t; e=sm(fra(f,1,8)); u=sm(fra(f,63,74)); q=1-e+u; x,z=2.6*math.cos(a),2.6*math.sin(a); c.matrix_basis=W0@Matrix.Translation((x+D[0]*q,1.3+D[1]*q,z+D[2]*q))@Matrix.Rotation(-a+math.radians(70),4,'Y')@Matrix.Rotation(math.radians(46),4,'X')
    return dict(n=76,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.pistola_silicone')+[g.o],mar=.03)
def foro_piletta(Z):
    m,_=mat('buio_p',c=(.012,.011,.010),r=.9); bo,_=mat('bordo_p',c=(.62,.44,.17),m=1.,r=.30); co=[o for o in Z.oggetti('piletta.codolo')][0]; bpy.context.view_layer.update(); O=[]
    for g0 in (62,242):
        for rr_,w,h,mm in ((2.125,1.05,.52,bo),(2.150,.92,.40,m)):
            V=[]; n=36
            for q in range(n): a=2*math.pi*q/n; cx=max(-1,min(1,1.55*math.cos(a)))*w; cy=math.sin(a)*h if abs(math.cos(a))<.98 else 0; t=math.radians(g0)+cx/rr_; V.append(v3(rr_*math.cos(t),70.6+cy,26+rr_*math.sin(t)))
            o=oggetto('piletta_foro',[tuple(v) for v in V],[tuple(range(n))],mm,False); o['nome']='piletta.foro'; o.parent=co; o.matrix_parent_inverse=co.matrix_world.inverted(); O.append(o)
    return O
@ripresa
def e02_metti():
    Z=bagno_e02(C2_SU,VIA_SIF+('piletta.sotto',)); Z.mostra('piletta.capelli',False); buco_lavabo(); FO=foro_piletta(Z)
    def anim(f): s=1-sm(fra(f,3,42)); Z.muovi('piletta',su=(4*max(0,s-.6),20*s,3*s))
    return dict(n=48,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('piletta')+FO,mar=.03)
# ---------- tagliato a metà: come chiude la piletta, e come chiude la guarnizione a cono ----------
def obliqua(cam,gradi=None):
    q=gradi or obl_ora()
    if not q: return cam
    a,b=math.radians(q[0]),math.radians(q[1]); (x0,y0,z0),(x1,y1,z1)=cam[0],cam[1]; d=math.dist(cam[0],cam[1]); n=(-math.sin(a)*math.cos(b),math.sin(b),math.cos(a)*math.cos(b)); return ((x1+n[0]*d,y1+n[1]*d,z1+n[2]*d),cam[1],*cam[2:])
def sala_sez(cam,parete=(.62,.60,.57)):
    cam=obliqua(cam)
    luce_stanza('apartment',330,.95,[('finestra',(-9,-9,14),(0,0,.9),(6,6),1300,(1,.985,.96)),('riempi',(9,-9,8),(0,0,.9),(6,6),500,(.97,.98,1))]); m,_=mat('retro_s',c=parete,r=.85); nm(scatola('retro',(0,3.4,1),(40,.2,30),m),'muro'); cam_cm(*cam)
TG=dict(cer=(.36,.50,.66),ott=(.80,.58,.20),gom=(.62,.13,.07),ghi=(.66,.48,.17),cro=(.62,.64,.66))
def pezzi_piletta(cam):
    from types import SimpleNamespace; S=SimpleNamespace(); sala_sez(cam); P=S.P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); ce,_=mat('ceramica_int',c=(.86,.86,.85),r=.10,coat=.5); ot,_=mat('ottone_2',c=(.72,.50,.19),m=1.,r=.26); cr,_=mat('cromo_2',c=(.66,.66,.65),m=.55,r=.42); go,_=mat('gomma_2',c=(.03,.03,.032),r=.55); ny,_=mat('nylon_2',c=(.80,.80,.78),r=.4); T=lambda k: tinta_taglio('tg_'+k,TG[k])
    giro(P,[(2.35,0),(2.35,-.70),(2.80,-1.15),(5.5,-1.15),(15,1.2),(19,4.5),(19.6,5.6),(20.6,5.0),(20,3.6),(15.6,.1),(5.8,-.0),(3.4,.0)][::1],0,0,0,ce,T('cer'),'lavabo',72)
    S.pil=[giro(P,[(1.78,.32),(3.05,.34),(3.15,.24),(3.12,.12),(2.12,.06),(2.12,-9.6),(1.78,-9.6)],0,0,0,cr,T('ott'),'piletta',64)]; S.fil=[giro(P,[(2.12,-z),(2.20,-z-.10),(2.12,-z-.20)],0,0,0,ot,T('ott'),'piletta',64) for z in np.arange(1.3,9.2,.24)]
    S.gua=giro(P,[(2.24,.0),(2.33,.0),(2.86,-.52),(3.30,-.60),(3.30,-.95),(2.24,-.95)],0,-.70,0,go,T('gom'),'guarnizione_p',64); S.ron=giro(P,[(2.26,.0),(3.35,.0),(3.35,-.16),(2.26,-.16)],0,-2.2,0,ny,tinta_taglio('tg_ny',(.70,.70,.68)),'rondella',64); S.dad=giro(P,[(2.22,.0),(3.5,.0),(3.5,-1.1),(2.22,-1.1)],0,-2.4,0,ot,T('ghi'),'ghiera_p',6); S.sil=giro(P,[(2.4,.0),(3.10,.0),(3.12,.13),(2.4,.07)],0,0,0,silicone_b(),tinta_taglio('tg_sil',(.92,.92,.90)),'silicone',64); return S
C2_SEZ=((0,2.6,38),(0,-2.4,0),70,9,(0,-1,0))
@ripresa
def e02_strati():
    S=pezzi_piletta(C2_SEZ); D=[(S.gua,-.86,3,22,-14),(S.ron,-1.82,20,38,-14),(S.dad,-1.99,36,56,-14)]
    def anim(f):
        t=sm(fra(f,58,76))
        for o,v,a,b,da in D: s=1-sm(fra(f,a,b)); o.matrix_world=S.P.posa(0,v+(da-v)*s+.16*t+(.0 if o is not S.gua else 0),0)
    return dict(n=84,anim=anim,camp=8,lastra=44,mobili=[o for o,*_ in D],mar=.03)
@ripresa
def e02_senza():
    S=pezzi_piletta(C2_SEZ); S.sil.hide_render=True; [setattr(o,'hide_render',True) for o in (S.gua,S.ron,S.dad)]; F=Faccia(S.P,-14,14,-1,9,.03); z=F.zona([np.array([(-14,1.0),(-5.6,.05),(-3.2,.05),(-3.0,.38),(-1.78,.36),(1.78,.36),(3.0,.38),(3.2,.05),(5.6,.05),(14,1.0),(14,9),(-14,9)])]); F.mostra(F.livello(z,6.0)); an,O=perde(S,[(3.5,.16),(3.1,.05),(2.35,.03),(2.27,-.3),(2.27,-1.2),(2.36,-3.0),(2.36,-8.9)],9)
    return dict(n=74,anim=an,camp=8,lastra=44,mobili=O,mar=.02)
def filo_acqua():
    m,_=mat('filo_acqua',c=(.10,.46,.58),r=.06,coat=.6); return m
def perde(S,L,sotto,n=3,T=34):
    R=[Rivolo([(s*u,v,.10) for u,v in L],None,.24,.20,m=filo_acqua(),onde=.25,nome='perdita',norm=(0,0,1),seme=3+i) for i,s in enumerate((1,-1))]; m=filo_acqua(); G=[]
    for i in range(2*n):
        g=goccia_mesh(); g.data=g.data.copy(); g.data.materials.clear(); g.data.materials.append(m); g['nome']='perdita'; G.append(g)
    def anim(f):
        t=sm(fra(f,2,26)); [r.posa(f*.6,.02+.98*t) for r in R]
        for i,g in enumerate(G):
            s=1 if i%2 else -1; u=(f+(i//2)*T/n+(T*.23 if i%2 else 0))%T; k=u/T; v=L[-1][1]-.1-sotto*k*k; g.hide_render=f<24 or k<.02; g.location=v3(s*L[-1][0],v,.12); g.scale=(.021,.021,.027)
    return anim,[r.o for r in R]+G
def pezzi_cono(cam,giusto=True):
    from types import SimpleNamespace; S=SimpleNamespace(); sala_sez(cam); P=S.P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); cr,_=mat('cromo_2',c=(.66,.66,.65),m=.55,r=.42); go,_=mat('gomma_2',c=(.03,.03,.032),r=.55); bi,_=mat('pp_2',c=(.84,.84,.83),r=.35); T=lambda k: tinta_taglio('tg_'+k,TG[k]); S.cor=giro(P,[(1.72,1.0),(1.96,1.62),(2.28,1.62),(2.28,-6),(1.72,-6)],0,0,0,bi,tinta_taglio('tg_pp',(.62,.64,.66)),'bocchettone',64); [giro(P,[(2.28,z),(2.36,z-.10),(2.28,z-.20)],0,0,0,bi,tinta_taglio('tg_pp',(.62,.64,.66)),'bocchettone',64) for z in np.arange(1.4,-2.0,-.26)]
    S.tub=giro(P,[(1.42,12),(1.60,12),(1.60,-2.6),(1.42,-2.6)],0,0,0,cr,T('cro'),'tubo_g',64); c=[(1.62,.0),(2.22,.0),(2.22,-.18),(1.70,-1.05),(1.62,-1.05)] if giusto else [(1.62,.0),(1.70,.0),(2.22,-.87),(2.22,-1.05),(1.62,-1.05)]; S.gua=giro(P,c,0,2.55 if giusto else 2.72,0,go,T('gom'),'guarnizione_c2',64); S.ghi=giro(P,[(1.66,.30),(2.62,.30),(2.78,.16),(2.78,-1.9),(2.38,-1.9),(2.38,-.02),(1.66,-.02)],0,3.4,0,bi,tinta_taglio('tg_pp2',(.52,.55,.58)),'ghiera_g',18); return S
C2_CONO=((0,3.0,29),(0,1.2,0),72,9,(0,1,0))
@ripresa
def e02_cono():
    S=pezzi_cono(C2_CONO)
    def anim(f): a=sm(fra(f,4,26)); b=sm(fra(f,28,56)); S.gua.matrix_world=S.P.posa(0,2.55+5*(1-a)-.42*b,0); S.ghi.matrix_world=S.P.posa(0,3.4+5.2*(1-a)-.92*b,0)
    return dict(n=62,anim=anim,camp=8,lastra=44,mobili=[S.gua,S.ghi],mar=.03)
@ripresa
def e02_contrario():
    S=pezzi_cono(C2_CONO,False); S.gua.matrix_world=S.P.posa(0,2.72,0); S.ghi.matrix_world=S.P.posa(0,2.76,0); F=Faccia(S.P,-1.45,1.45,-5.8,11.5,.03); z=F.zona([np.array([(-1.42,-5.8),(1.42,-5.8),(1.42,11.5),(-1.42,11.5)])]); F.mostra(F.livello(z,30))
    an,O=perde(S,[(1.66,-2.4),(1.66,.6),(1.74,1.45),(2.0,1.70),(2.32,1.66),(2.40,.9),(2.40,-1.6),(2.42,-4.4)],7)
    return dict(n=74,anim=an,camp=8,lastra=44,mobili=O,mar=.02)

# ---------- i pezzi nuovi sul panno, e il taglio del tubo ----------
SDR=lambda x,y,z,a=0,g=0: Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(g),4,'Y')@Matrix.Rotation(math.radians(a),4,'X')
def posa_da(Z,i,cen,T):
    Z.libera(i); Z.metti(i,T@Matrix.Translation(tuple(-c for c in cen))@Z.MW[i])
@ripresa
def e02_pezzi():
    banco2(((2,66,68),(1,0,-1),54,10,(0,1,0))); Z=importa('E01',solo=('piletta','sifone'),nomi={'sifone.canotto':'canotto','sifone.rosone':'rosone'}); [Z.mostra(i,False) for i in Z.P if i in ('piletta.capelli','piletta.tappo','sifone.acqua') or 'morchia' in i or 'carta' in i]
    posa_da(Z,'piletta',(0,73,26),SDR(-17,.5,-2,180)); posa_da(Z,'piletta.sotto',(0,68.7,26),SDR(-9,1,-6)); P=SDR(3,3.6,1,-90,0); [posa_da(Z,i,(0,50,26),P) for i in ('sifone.corpo','sifone.fondello','sifone.guarnizione','sifone.canotto','sifone.ghiera_canotto','sifone.ghiera_alta')]; posa_da(Z,'sifone.tubo',(0,53,10),SDR(14,1.7,1,0,6)); posa_da(Z,'sifone.ghiera_tubo',(0,53,21.7),SDR(9.6,.75,-9,90)); posa_da(Z,'sifone.rosone',(0,53,.5),SDR(21,.5,-4,-90))
    return dict(n=1,anim=lambda f:None,camp=10,lastra=60)
@ripresa
def e02_taglia():
    banco2(((13,30,42),(0,3.4,0),58,7,(0,2.2,0))); cr,_=mat('cromo_2',c=(.80,.81,.82),m=1.,r=.08); go,_=mat('buio_t',c=(.02,.02,.02),r=.8); ru=(1,0,0)
    def tubo(nome,x0,x1): V,F=tornio([(.16,x0*K),(.16,x1*K),(.142,x1*K),(.142,x0*K),(.16,x0*K)],48); o=oggetto(nome,V,F,cr); o.matrix_world=Matrix.Translation(v3(0,2.6,0))@Matrix.Rotation(math.pi/2,4,'Y'); o['nome']=nome; return o
    a=tubo('tubo_t',-16,2.0); b=tubo('tubo_tagliato',2.0,9); l,_=mat('legno_c',c=(.42,.28,.15),r=.7); [nm(scatola('blocco',v3(x,.5,0),(.35,.7,.1),l,.01),'blocco') for x in (-12,)]; A_,c=attrezzo('tagliatubi'); D=via_q((2,2.6,0),(.15,1),7)
    def anim(f):
        t=max(0,min(1,(f-8)/54)); e=sm(fra(f,1,8)); u=sm(fra(f,64,74)); q=1-e+u; g=2*math.pi*3*t; c.matrix_basis=W0@Matrix.Translation((2.0+D[0]*q,2.6+D[1]*q,D[2]*q))@Matrix.Rotation(g,4,'X')@Matrix.Rotation(math.radians(90),4,'Z'); s=sm(fra(f,70,84)); b.location=v3(3.4*s,2.6-1.0*s,0)
    return dict(n=90,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.tagliatubi')+[b],mar=.03)

exec(compile(open('/home/claude/corso/lezioni/E02/nuove9.py').read(),'/home/claude/corso/lezioni/E02/nuove9.py','exec'),globals())
