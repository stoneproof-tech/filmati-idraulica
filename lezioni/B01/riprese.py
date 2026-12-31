
for _p in ('/home/claude/corso/lezioni/C08/riprese.py','/home/claude/corso/lezioni/comuni/banco.py'): exec(compile(open(_p).read(),_p,'exec'),globals())
B_L=((5,18,37),(1.6,-.5,0),48,8,(1,0,.8)); B_V=((3.4,9.5,18.5),(1.1,-.1,0),54,8,(.9,.2,1)); B_M=((5.5,14,27),(2.4,-.3,0),50,8,(1.6,0,1)); AMANO,FINE=1.22,.72
def base1(cam=B_V,mor=-9.): M=banco_b(cam,True,mor); T=tubo_ferro_b(); return T
def canapa1(k=1.,libero=False,verso=1,**kk): A=Avvolge(m_canapa(),verso=verso,**kk); A.metti(k,libero); return A
def pasta1(k=1.):
    m,n=mat('pasta1',c=(.20,.36,.13),r=.32,coat=.3,sss=.1); o=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':o.outputs['Object'],'Scale':12.0,'Detail':5.0}); q=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.34,'From Max':.62,'To Min':.25,'To Max':.88}); n.su('Alpha',q.outputs[0]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.5,'Distance':.03}); n.su('Normal',b.outputs[0]); y=np.linspace(.02,1.68,40); o=cil('pasta1',[(1.165-.035*v+.014*math.sin(v*2*math.pi/.1814)+(.0 if v<1.5 else -.10*(v-1.5)/.2),v) for v in y],m,72); lungo_x(o); o.visible_shadow=False; S=Svanisce([o]); S.metti(k); return o,S
@ripresa
def b01_banco():
    base1(((7,24,44),(4.2,-3.0,2),46,9,(3,-2,3))); V=Valvola_b(); V.E.matrix_world=Matrix.Translation(v3(10.5,-7.2,6))@Matrix.Rotation(.35,4,'Z'); A_,c=attrezzo('canapa_ciuffo'); c.matrix_basis=W0@Matrix.Translation((.5,-7.6,9.5))@Matrix.Rotation(math.radians(24),4,'Y')@Matrix.Scale(1.15,4); v_,_=mat('vaso_p',c=(.03,.22,.08),r=.35,coat=.3); w_,_=mat('vaso_b',c=(.86,.86,.84),r=.4); O=[cil('pasta_verde',[(.001,0),(2.6,0),(2.7,.15),(2.7,3.4),(2.6,3.5),(.001,3.5)],v_,48),cil('pasta_verde',[(.001,3.5),(2.85,3.5),(2.9,3.6),(2.9,4.6),(2.75,4.75),(.001,4.75)],w_,48),cil('pasta_verde',[(2.72,.6),(2.72,2.9)],w_,48)]
    for o in O: o.location=v3(17.5,-9,2)
    testo12('PASTA',.095,v_,Matrix.Translation(v3(17.5,-7.0,4.76))@Matrix.Rotation(math.pi/2,4,'X'),'pasta_verde'); return dict(n=1,anim=lambda f:None,camp=16,lastra=76)
@ripresa
def b01_misura():
    base1(((3.6,5.5,26),(2.6,-1.6,0),50,9,(2.5,-1,.5))); C=Calibro_b(); C.posa(0,1.03,.32); st={}
    def anim(f):
        t=sm(fra(f,6,34)); d=3.6-1.54*t; C.apri(d); s=f'{(d+.0)*10:.1f}'.replace('.',',') if t<1 else '20,6'
        if st.get('s')!=s: st['s']=s; C.testo(s)
        C.posa(5*(1-sm(fra(f,0,8))),1.03+(1-t)*.0,.32)
    return dict(n=44,anim=anim,camp=10,lastra=60,mobili=lambda f:C.oggetti+([C.C] if C.C else []),mar=.03)
@ripresa
def b01_graffia():
    base1(((4.5,13,24),(1.2,.4,0),50,8,(.9,.9,.4))); A_,c=attrezzo('seghetto'); lu,_=mat('graffio1',c=(.86,.87,.88),m=1.,r=.18); G=[]; rg=np.random.default_rng(3)
    for i in range(26): a=rg.uniform(-.5,.75); x0=rg.uniform(.10,.5); o=scatola('graffio1',(0,0,0),(rg.uniform(.7,1.3)*K,.018*K,.018*K),lu); o.matrix_world=Matrix.Rotation(a,4,'X')@Matrix.Translation((x0*K+.05,0,1.037*K)); o['nome']='graffio1'; G.append((o,rg.uniform(14,64)))
    def anim(f): v=1-sm(fra(f,2,14))+sm(fra(f,68,82)); s=2.6*math.sin((f-12)*.55)*(1 if 12<f<68 else 0); g=-20+44*fra(min(66,max(14,f)),14,66); a=math.radians(g); c.matrix_basis=W0@Matrix.Translation((8.5+s+3*v,1.10*math.cos(a)+7*v,1.10*math.sin(a)+4*v))@Matrix.Rotation(a,4,'X'); [setattr(o,'hide_render',bool(f<t)) for o,t in G]
    return dict(n=86,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.seghetto')+[o for o,_ in G],mar=.03)
@ripresa
def b01_canapa():
    base1(); A=canapa1(.0,True)
    def anim(f): A.metti(.012+.988*fra(min(118,max(6,f)),6,118),f<120)
    return dict(n=128,anim=anim,camp=8,lastra=56,mobili=[A.o],mar=.02)
@ripresa
def b01_pasta():
    base1(((4,12,24),(1.3,.6,0),52,8,(.9,.5,.8))); canapa1(); o,S=pasta1(0); A_,c=attrezzo('pennello')
    def anim(f): t=fra(min(62,max(14,f)),14,62); v=1-sm(fra(f,2,14))+sm(fra(f,64,78)); a=-1.0+4.6*t; b=max(-1.1,min(1.2,math.sin(t*9)*1.1)); x=.25+1.2*abs(math.sin(t*6.5)); S.metti(sm(fra(f,16,58))); c.matrix_basis=W0@asse_y((x+3*v,1.12*math.cos(b)+4*v,1.12*math.sin(b)+7*v),(.35,.80*math.cos(b)+.35,.75*math.sin(b)+.55),0)
    return dict(n=82,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.pennello')+[o],mar=.03)
def filo_mano(V,f,t0,t1,x0,x1,giri): t=fra(min(t1,max(t0,f)),t0,t1); V.posa(x0+(x1-x0)*t,giri*360*t); return t
@ripresa
def b01_mano():
    base1(B_M); canapa1(); pasta1(1)
    V=Valvola_b()
    def anim(f):
        if f<28: e=1-sm(fra(f,2,26)); V.posa(1.76+11*e,0,2.5*e,3*e)
        else: filo_mano(V,f,30,84,1.76,AMANO,3.)
    return dict(n=92,anim=anim,camp=8,lastra=52,mobili=V.oggetti,mar=.03)
def filetti1(P,n=7,g=.085,p=.34,h=.215,x0=-1.25,y0=.62):
    T=tinta_taglio; ma=[(x0-.6,.30),(x0-.6,y0)]+[q for i in range(n) for q in ((x0+i*p,y0),(x0+(i+.42)*p,y0+h),(x0+(i+.58)*p,y0+h))]+[(x0+n*p,y0),(x0+n*p+.12,y0-.02),(x0+n*p+.12,.30)]; f0=y0+g; fe=[(x0-.25,1.45),(x0-.25,f0+.06)]+[q for i in range(n) for q in ((x0+(i+.0)*p,f0),(x0+(i+.42)*p,f0+h),(x0+(i+.58)*p,f0+h))]+[(x0+n*p,f0),(x0+n*p+.8,f0),(x0+n*p+.8,1.45)]; polig(P,ma,T('fer1',(.40,.41,.43)),0.,'filetto_b'); polig(P,fe,T('ott1',(.80,.58,.20)),0.,'valvola_b'); C=[]
    for i in range(n-1,-1,-1): C.append([(x0+i*p,y0),(x0+(i+.42)*p,y0+h),(x0+(i+.58)*p,y0+h),(x0+(i+1)*p,y0),(x0+(i+1)*p,f0),(x0+(i+.58)*p,f0+h),(x0+(i+.42)*p,f0+h),(x0+i*p,f0)])
    X=x0+n*p+.12; return C,X
@ripresa
def b01_dentro():
    sala_sez(((.05,.80,5.7),(.05,.80,0),62,14,(.05,.8,0))); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; G,X=filetti1(P); n=len(G); ac=T('acq1',(.16,.42,.52)); polig(P,[(-1.85,.30),(X+.68,.30),(X+.68,-.3),(-1.85,-.3)],ac,.05,'acqua'); polig(P,[(X,.30),(X+.68,.30),(X+.68,.705),(X,.705)],ac,.02,'acqua'); hc=T('can1',(.40,.24,.08)); C=[polig(P,g,ac,.01,'perdita') for g in G]; H=[polig(P,g,hc,-.01,'canapa') for g in G]; rg=np.random.default_rng(3); fi=T('can2',(.66,.48,.22)); J=[]
    for k,g in enumerate(G):
        for _ in range(9): u=rg.uniform(0,1); a=np.array(g[0])*(1-u)+np.array(g[1])*u if u<.5 else np.array(g[2])*(1-u)+np.array(g[3])*u; r=rg.uniform(.007,.014); c=a+(0,.042); J.append((k,polig(P,[(c[0]+r*math.cos(t),c[1]+r*math.sin(t)) for t in np.linspace(0,2*math.pi,9)[:-1]],fi,-.015,'canapa')))
    go=[polig(P,[(-1.62-.05*k,.70-.12*k+.028*math.sin(t)) if False else (-1.60-.05*k+.035*math.cos(t),.70-.13*k+.045*math.sin(t)) for t in np.linspace(0,2*math.pi,16)[:-1]],ac,-.02,'perdita') for k in range(4)]
    def anim(f): k=fra(f,6,30)*n; j=fra(f,40,62)*n; [setattr(o,'hide_render',bool(i>k or i<j)) for i,o in enumerate(C)]; [setattr(o,'hide_render',bool(i>j)) for i,o in enumerate(H)]; [setattr(o,'hide_render',bool(i>j)) for i,o in J]; [setattr(o,'hide_render',bool(f<29+3*i or f>43)) for i,o in enumerate(go)]
    return dict(n=68,anim=anim,camp=8,lastra=40,mobili=C+H+go,mar=.03)
@ripresa
def b01_contrario():
    base1(B_M); A=canapa1(1,False,-1); V=Valvola_b(); C=Ciuffo(m_canapa(),84,r1=2.3)
    def anim(f):
        if f<14: e=1-sm(fra(f,0,12)); V.posa(1.76+9*e,0,2*e,2*e); C.posa(1.76,0)
        else: t=filo_mano(V,f,16,84,1.76,AMANO-.1,3.4); x=1.76+(AMANO-.1-1.76)*t; C.posa(x,sm(t*1.15),3.4*360*t*.55); A.metti(max(.02,1-.75*t),False)
    return dict(n=92,anim=anim,camp=8,lastra=52,mobili=lambda f:V.oggetti+[C.o,A.o],mar=.03)
@ripresa
def b01_pulisci():
    base1(((4.5,13,25),(1.2,.4,0),50,8,(.9,.6,.7))); A=canapa1(1,False,-1,fili=16,sparso=.3,cresce=.05); A_,c=attrezzo('spazzola_ferro'); S=Schegge(60,lambda t:(.9,.6,1.),16,62,(.02,.06),6,-8.8,((.60,.47,.26),(.74,.60,.36)),'canapa',(10,60))
    def anim(f): v=1-sm(fra(f,2,14))+sm(fra(f,66,80)); w=math.sin((f-14)*.7)*.55*(1 if 14<f<66 else 0); b=.75*math.sin((f-14)*.12); c.matrix_basis=W0@Matrix.Translation((.9+w+4*v,1.12*math.cos(b)+6*v,1.12*math.sin(b)+4*v))@Matrix.Rotation(b,4,'X')@Matrix.Rotation(math.radians(90),4,'Y'); A.metti(max(.0,1-fra(f,16,62)),False); S.metti(f)
    return dict(n=84,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.spazzola_ferro')+[A.o]+S.oggetti,mar=.03)
@ripresa
def b01_chiave():
    base1(((8,20,38),(2.6,1.5,0),46,8,(2,.5,.8))); canapa1(); pasta1(1); V=Valvola_b(); A_,c=attrezzo('chiave_rullino'); C=Ciuffo(m_canapa(),30,5); T=[(16,34),(46,64),(76,94)]
    def anim(f):
        g=sum(sm(fra(f,a,b)) for a,b in T)/3; r=sum(sm(fra(f,b,b+12)) for a,b in T[:2]); v=1-sm(fra(f,2,14))+sm(fra(f,98,112)); x=AMANO+(FINE-AMANO)*g; V.posa(x,-198+198*g); an=-78+66*(3*g)-66*r; chiave_x(c,x+.68,an,(1*v,5*v,10*v)); C.posa(x,.35*g+.1)
    return dict(n=116,anim=anim,camp=8,lastra=52,mobili=V.oggetti+A_.oggetti('a.chiave_rullino')+[C.o],mar=.03)
def montata1(k=.32): canapa1(); V=Valvola_b(); V.posa(FINE,0); C=Ciuffo(m_canapa(),30,5); C.posa(FINE,k+.13); return V,C
@ripresa
def b01_fili():
    base1(((4.5,11,20),(.9,.2,0),52,8,(.6,.4,1))); V,C=montata1(); A_,c=attrezzo('cutter'); S=Schegge(26,lambda t:(FINE-.1,.8,.9),20,60,(.02,.05),6,-8.8,((.60,.47,.26),(.74,.60,.36)),'canapa',(10,50))
    def anim(f): t=fra(min(62,max(16,f)),16,62); v=1-sm(fra(f,2,14))+sm(fra(f,64,78)); a=-1.2+2.9*t; C.posa(FINE,max(.02,.45*(1-1.05*t))); c.matrix_basis=W0@asse_y((FINE-.14-2*v,1.18*math.cos(a-.6)+5*v,1.18*math.sin(a+.0)*.8+.45+6*v),(-.62,.62,.55),60); S.metti(f)
    return dict(n=82,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.cutter')+[C.o]+S.oggetti,mar=.03)
@ripresa
def b01_carta():
    base1(((7,16,32),(1.8,-.3,0),48,8,(1.2,0,.9))); canapa1(); V=Valvola_b(); V.posa(FINE,0); o,bagna_=carta1(); bagna_(-1)
    def anim(f): s=1-sm(fra(f,3,26)); a=.5*math.sin(max(0,f-28)*.14); o.location=v3(FINE-.2+8*s,-.4-3*s+.5*a,1.95+9*s); o.rotation_euler=(.12+.5*a,.05,.08); o.scale=(.36,.36,.36)
    return dict(n=54,anim=anim,camp=8,lastra=52,mobili=[o],mar=.03)
@ripresa
def b01_montato():
    base1(B_M); V,C=montata1(0.); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.get('nome')=='canapa']; return dict(n=1,anim=lambda f:None,camp=20,lastra=60,mobili=[])
