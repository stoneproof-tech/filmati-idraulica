
for _p in ('/home/claude/corso/lezioni/C03/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
C4_V=((12,71,72),(-3,60,-3),40,7,(-4,60,-4)); C4_M=((6,66,50),(-3.7,60,-4),46,8,(-4,60,-4)); C4_G=((9,53,46),(-3.4,46.5,-4),46,8,(-4,46,-4)); RF=1.065; FA,FB=75.,44.5
def m_ferro(cy=None,larga=9.,nome='ferro'):
    m,n=mat(nome+str(cy),c=(.46,.47,.48),m=.9,r=.45); g=n('ShaderNodeNewGeometry'); a=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':5.0,'Detail':7.0,'Roughness':.62}); se=n('ShaderNodeSeparateXYZ',{0:g.outputs['Position']}); d=n('ShaderNodeMath',{0:se.outputs[2],1:(cy or 999)*K},operation='SUBTRACT'); e=n('ShaderNodeMath',{0:d.outputs[0]},operation='ABSOLUTE'); q=n('ShaderNodeMapRange',{'Value':e.outputs[0],'From Min':0,'From Max':larga*K,'To Min':.34,'To Max':-.06}); s=n('ShaderNodeMath',{0:a.outputs[0],1:q.outputs[0]},operation='ADD'); w=n('ShaderNodeMapRange',{'Value':s.outputs[0],'From Min':.56,'From Max':.68}); b=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':17.0,'Detail':6.0}); cr=n('ShaderNodeValToRGB',{0:b.outputs[0]}); el=cr.color_ramp.elements; el[0].position=.32; el[0].color=(.085,.030,.014,1); el[1].position=.68; el[1].color=(.36,.145,.045,1)
    z=n('ShaderNodeMapRange',{'Value':b.outputs[0],'From Min':.3,'From Max':.7,'To Min':.72,'To Max':1.12}); zc=n('ShaderNodeVectorMath',{0:(.44,.45,.46),1:z.outputs[0]},operation='MULTIPLY'); x=n('ShaderNodeMix',{0:w.outputs[0]},data_type='RGBA'); n.t.links.new(zc.outputs[0],x.inputs[6]); n.t.links.new(cr.outputs[0],x.inputs[7]); n.su('Base Color',x.outputs[2]); r=n('ShaderNodeMapRange',{'Value':w.outputs[0],'To Min':.42,'To Max':.95}); n.su('Roughness',r.outputs[0]); mt=n('ShaderNodeMapRange',{'Value':w.outputs[0],'To Min':.85,'To Max':.0}); n.su('Metallic',mt.outputs[0]); h=n('ShaderNodeMath',{0:b.outputs[0],1:w.outputs[0]},operation='MULTIPLY'); bu=n('ShaderNodeBump',{'Height':h.outputs[0],'Strength':.9,'Distance':.06}); n.su('Normal',bu.outputs[0]); return m
def ferro(y0,y1,cy=None,nome='tubo_ferro',bolla=False,m=None):
    m=m or m_ferro(cy); n_=96; Y=np.linspace(y0,y1,max(2,int((y1-y0)/.25))) if bolla else [y0,y1]; V=[]; rg=np.random.default_rng(2)
    for y in Y:
        for i in range(n_): a=2*math.pi*i/n_; b=.20*math.exp(-((y-60)/2.2)**2-((a-4.75)/.55)**2)*(1+.5*math.sin(a*19+y*3)) if bolla else 0; r=RF+b; V.append((r*math.cos(a)*K,r*math.sin(a)*K,y*K))
    k=len(Y); F=[(j*n_+i,j*n_+(i+1)%n_,(j+1)*n_+(i+1)%n_,(j+1)*n_+i) for j in range(k-1) for i in range(n_)]; o=oggetto(nome,V,F,m); o['nome']=nome; L=[o]; ru,_=mat('dentro_r',c=(.13,.050,.022),r=.95); ta,_=mat('taglio_f',c=(.60,.61,.62),m=1.,r=.28)
    for y,sg in ((y0,-1),(y1,1)): V,F=tornio([(.80*K,y*K),(RF*K,y*K)],64); L.append(nm(oggetto('bordo_f',V,F if sg<0 else [tuple(reversed(f)) for f in F],ta,False),nome)); L.append(cil(nome,[(.80,y),(.80,y-sg*1.5),(.001,y-sg*1.5)][::1 if sg<0 else -1],ru,40)); L[-1].data.materials[0]=ru
    return L
def muro4(cam=C4_V,freddo=True,cy=60.):
    P=parete2(cam,(1,2,3,4)); P.C.metti(P.Hf,P.colori(P.Hf)); torcia_luce((14,84,78),(-3,60,-4),20); posa_t(ferro(19,116,76.,'tubo_ferro_c',m=m_ferro(74.,14.,'ferroc')),PX_C); T=posa_t(ferro(19,116,cy,bolla=True),PX_F) if freddo else None; return P,T
def monconi4(): m=m_ferro(60.); return posa_t(ferro(19,FB,60.,m=m),PX_F)+posa_t(ferro(FA,116,60.,m=m),PX_F)
def buco4(): bu,_=mat('buio_p',c=(.006,.006,.006),r=1.); h=cil('foro',[(.15,.0),(.001,.0)],bu,14); h.matrix_world=Matrix.Translation(v3(PX_F+.12,60.1,PZ+RF+.29))@Matrix.Rotation(math.radians(90),4,'X'); return h
@ripresa
def c04_perde():
    P,T=muro4(C4_M); buco4(); B=bvh_di(T); R=[]; ac=acqua(sporca=.52,nome='marrone4',tinta=(.42,.24,.10))
    for x0,w,s in ((.12,.44,3),(-.35,.30,7)):
        L=[]
        for y in np.linspace(60.0,40.5,26): x=PX_F+x0+.14*math.sin(y*.7+s); h=B.ray_cast(v3(x,y,6),Vector((0,1,0)),3)[0]; L.append((x,y,(-h.y/K if h else -3.9)+.03))
        R.append(Rivolo(L,None,w,.17,m=ac,norm=(0,0,1),onde=.8,nome='perdita',seme=s))
    G=[goccia_mesh('perdita') for _ in range(3)]; [g.__setitem__('nome','perdita') for g in G]
    def anim(f):
        [r.posa(f*.7,1.) for r in R]
        for i,g in enumerate(G): u=((f+i*13)%39)/24; y=59.7-490*u*u; g.hide_render=bool(y<40.5); g.location=v3(PX_F+.2,y,PZ+RF+.62); g.scale=(.030,.030,.042)
    return dict(n=54,anim=anim,camp=8,lastra=48,mobili=[r.o for r in R]+G,mar=.03)
@ripresa
def c04_gratta():
    P,T=muro4(C4_M); buco4(); A_,c=attrezzo('cacciavite_taglio'); T_=[18+8*k for k in range(7)]; S=Schegge(80,lambda t:(PX_F+.2,60.6+.5*math.sin(t),PZ+RF+.2),18,72,(.03,.17),5,1.,((.30,.12,.04),(.12,.045,.02),(.40,.18,.06)),'scaglie4',(15,60))
    def anim(f): v=1-sm(fra(f,2,14))+sm(fra(f,76,90)); w=math.sin((f-14)*.8)*(1 if 14<f<76 else 0); c.matrix_basis=W0@asse_y((PX_F+.25+.35*w+5*v,60.4+1.1*w+2*v,PZ+RF+.20+13*v),(.42,.30,.86),40); S.metti(f)
    return dict(n=94,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.cacciavite_taglio')+S.oggetti,mar=.03)
@ripresa
def c04_vecchio():
    banco2(((1.6,12.5,17.5),(.5,.8,2.6),50,10,(0,1.4,4.0))); O=[]
    for x,vecchio in ((-3.2,0),(2.6,1)):
        m=m_ferro(None,nome='nuovo4') if not vecchio else m_ferro(1.,30.,'vecchio4'); V,F=tornio([(.80*K,0),(RF*K,0),(RF*K,8*K),(.80*K,8*K)],96,True); a=oggetto('tubo4',V,F,m); a['nome']='tubo_nuovo4' if not vecchio else 'tubo_vecchio4'; ta,_=mat('taglio_f',c=(.60,.61,.62),m=1.,r=.28); V,F=tornio([(.80*K,-.003),(RF*K,-.003)],96); b=oggetto('bordo4',V,F,ta,False); b['nome']=a['nome']; L=[a,b]
        if vecchio:
            ru,n=mat('ruggine4',c=(.22,.085,.032),r=.95); tc=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':14.0,'Detail':7.0}); q=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=q.color_ramp.elements; e[0].position=.34; e[0].color=(.07,.026,.012,1); e[1].position=.66; e[1].color=(.42,.18,.06,1); n.su('Base Color',q.outputs[0]); bu=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':1.,'Distance':.05}); n.su('Normal',bu.outputs[0]); nu,nv=96,26; V=[]; rg=np.random.default_rng(3)
            for j in range(nv):
                s=j/(nv-1)
                for i in range(nu): a_=2*math.pi*i/nu; w=.30+.07*math.sin(a_*3+1)+.05*math.sin(a_*7+2)+.03*math.sin(a_*13); r=.805+(w-.805)*min(1,s*1.9)**.6 if s<.53 else w*(1-.0*s); y=.12*math.sin(a_*5+s*3)*s*(1-s)*2+(.02+.25*s if s<.53 else .15+(s-.53)*9); V.append((r*math.cos(a_)*K,r*math.sin(a_)*K,y*K))
            F=[(j*nu+i,(j+1)*nu+i,(j+1)*nu+(i+1)%nu,j*nu+(i+1)%nu) for j in range(nv-1) for i in range(nu)]; c=oggetto('ruggine4',V,F,ru); c['nome']='ruggine4'; bi,_=mat('buio_p',c=(.006,.006,.006),r=1.); d=cil('ruggine4',[(.5,3.2),(.001,3.2)],bi,24); L+=[c,d]
        else: ch,_=mat('zinco_d',c=(.42,.43,.44),m=.8,r=.5); d=cil(a['nome'],[(.795,.0),(.795,7.9)],ch,64); bi,_=mat('buio_p',c=(.006,.006,.006),r=1.); L+=[d,cil(a['nome'],[(.8,7.5),(.001,7.5)],bi,24)]
        E=gruppo_t(L,None); E.matrix_world=Matrix.Translation(v3(x,1.10,4.2))@Matrix.Rotation(math.radians(-9 if not vecchio else 11),4,'Z')@Matrix.Rotation(math.radians(-90),4,'X'); O+=L
    A_,c=attrezzo('matita'); c.matrix_basis=W0@Matrix.Translation((5.4,.45,5.4))@Matrix.Rotation(math.radians(-13),4,'Y')@Matrix.Rotation(math.radians(-90),4,'X'); return dict(n=1,anim=lambda f:None,camp=18,lastra=80)
@ripresa
def c04_taglia():
    P,_=muro4(((17,99,56),(-4,73.2,0),40,8,(-4,75,-3)),False); T=posa_t(ferro(19,116,60.,bolla=True),PX_F); A_,c=attrezzo('seghetto'); bu,_=mat('buio_p',c=(.006,.006,.006),r=1.); k_=scatola('taglio4',(0,0,0),(.24,1,.012),bu); k_['nome']='taglio4'; S=Schegge(110,lambda t:(PX_F,FA-.1,PZ+RF),18,84,(.012,.035),5,1.,((.45,.46,.47),(.30,.13,.05)),'limatura',(4,26))
    def anim(f):
        t=fra(min(86,max(16,f)),16,86); v=1-sm(fra(f,2,14))+sm(fra(f,88,102)); s=6.5*math.sin((f-14)*.62)*(1 if 12<f<88 else 0); d=2.2*t; c.matrix_basis=W0@Matrix.Translation((PX_F+11+s+4*v,FA+1.5*v,PZ+RF+.05-d+16*v))@Matrix.Rotation(math.radians(90),4,'X'); k_.matrix_world=Matrix.Translation(v3(PX_F,FA,PZ+RF+.10-d/2-.05))@Matrix.Diagonal((1,max(.01,(d+.1)*K),1,1)); S.metti(f)
    return dict(n=106,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.seghetto')+S.oggetti+[k_],mar=.03)
@ripresa
def c04_togli():
    P,_=muro4(C4_V,False); monconi4(); T=posa_t(ferro(FB+.1,FA-.1,60.,bolla=True),PX_F); b=buco4(); E=gruppo_t(T+[b],None)
    def anim(f): e=sm(fra(f,3,40)); q=v3(PX_F,60,PZ); E.matrix_world=Matrix.Translation(v3(9*e,-2*e,26*e))@Matrix.Translation(q)@Matrix.Rotation(.30*e,4,'Y')@Matrix.Rotation(.18*e,4,'X')@Matrix.Translation(-q)
    return dict(n=46,anim=anim,camp=8,lastra=48,mobili=T+[b],mar=.03)
@ripresa
def c04_pulisci():
    P,_=muro4(((30,53,33),(-3.4,43.0,-2.6),46,8,(-4,43,-3)),False); monconi4(); A_,c=attrezzo('spazzola_ferro'); S=Schegge(70,lambda t:(PX_F,42.5,PZ+RF),16,74,(.02,.07),6,1.,((.30,.12,.04),(.40,.20,.08)),'scaglie4',(10,50)); an=cil('tubo_ferro',[(RF+.004,40.4),(RF+.004,FB-.02)],mat('lucido4',c=(.62,.63,.64),m=1.,r=.30)[0],64); an.matrix_world=Matrix.Translation(v3(PX_F,0,PZ)); sv=Svanisce([an])
    def anim(f): v=1-sm(fra(f,2,14))+sm(fra(f,76,90)); w=math.sin((f-14)*.7)*(1 if 14<f<76 else 0); x=PX_F+1.0*math.sin((f-14)*.13); c.matrix_basis=W0@Matrix.Translation((x+5*v,42.6+1.6*w,PZ+RF+.12+13*v))@Matrix.Rotation(math.radians(90),4,'X'); sv.metti(sm(fra(f,20,72))); S.metti(f)
    return dict(n=94,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.spazzola_ferro')+S.oggetti+[an],mar=.03)
# ---------- il giunto a compressione per ferro ----------
def m_ghisa(): m,n=mat('ghisa4',c=(.52,.53,.54),m=.9,r=.42); g=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Object'],'Scale':24.0,'Detail':5.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.35,'Distance':.02}); n.su('Normal',b.outputs[0]); return m
class Compressione:
    def __init__(s,sg=1,coda=10.0,nome='giunto4'):
        D=mats_tubo(); g=m_ghisa(); ot,_=mat('ottone_r',c=(.70,.50,.20),m=1.,r=.26); ca,_=mat('canapa4',c=(.55,.42,.20),r=.85); s.sg=sg; q=lambda P: [(a,sg*b) for a,b in P][::sg]; s.dado=cil('ghiera4',q([(RF+.04,-3.6),(1.72,-3.6),(1.95,-3.42),(1.95,-1.25),(1.80,-1.05),(RF+.04,-1.05)]),g,8,True,False); O=[cil(nome,q([(RF+.04,-1.55),(1.58,-1.55),(1.58,-.9),(1.70,-.8),(1.70,1.2),(1.62,1.3),(RF+.04,1.3)]),g,56,True),cil(nome,q([(.9,1.25),(1.80,1.25),(1.86,1.33),(1.86,2.62),(1.80,2.7),(.9,2.7)]),g,6,True,False),cil('filetto4',q([(.9,2.68),(1.10,2.68),(1.14,2.80),(1.10,2.92),(.9,2.92)]),ca,40,True),cil('raccordo4',q([(.75,2.9),(1.42,2.9),(1.48,2.98),(1.48,3.95),(1.42,4.03),(.75,4.03)]),ot,6,True,False),cil('raccordo4',q([(1.02,4.0),(1.36,4.0),(1.36,4.45),(1.02,4.45)]),ot,48,True),cil('raccordo4',q([(1.03,4.45),(1.17,4.45),(1.17,4.85),(1.06,4.93),(1.06,5.35),(1.17,5.43),(1.17,5.93),(1.06,6.01),(1.06,6.41),(1.17,6.49),(1.24,6.75),(1.24,6.95),(1.03,6.95)]),D['inox'],56,True)]; y0,y1=sorted((sg*6.9,sg*coda)); O+=multistrato(y0,y1,'tubo_multi4'); s.O=O; s.E=gruppo_t(O+[s.dado],None); s.oggetti=O+[s.dado]
    def posa(s,y,dx=0.,dy=0.,dz=0.,giro=0.,vite=0.): s.E.matrix_world=Matrix.Translation(v3(PX_F+dx,y+dy,PZ+dz))@Matrix.Rotation(giro,4,'Z'); s.dado.matrix_basis=Matrix.Translation((0,0,s.sg*.34*vite*K))@Matrix.Rotation(-s.sg*vite*2*math.pi*1.1,4,'Z')
def due4(vite=(1,1)): a=Compressione(1); a.posa(FB,vite=vite[0]); b=Compressione(-1); b.posa(FA,vite=vite[1]); return a,b
@ripresa
def c04_giunto():
    P,_=muro4(((17,60,60),(-2.5,47.5,-3),42,7,(-4,47,-4)),False); monconi4(); G=Compressione(1); c1=attrezzo('chiave_rullino'); c2=attrezzo('giratubi')
    def anim(f):
        e=sm(fra(f,3,24)); d=sm(fra(f,24,42)); v=sum(sm(fra(f,a,a+14)) for a in (66,90,114))/3; G.posa(FB,8*(1-e),3.4*(1-d)+3*(1-e),17*(1-e),0,v); q1=1-sm(fra(f,44,56))+sm(fra(f,132,144)); q2=1-sm(fra(f,52,64))+sm(fra(f,132,144)); r=sum(sm(fra(f,a,a+14))-sm(fra(f,a+14,a+22)) for a in (66,90)) + sm(fra(f,114,128)); c1[1].matrix_basis=W0@Matrix.Translation((PX_F+9*q1,FB+1.98+1*q1,PZ+17*q1))@Matrix.Rotation(math.radians(112),4,'Y'); c2[1].matrix_basis=W0@Matrix.Translation((PX_F-7*q2,FB-2.4-2*q2,PZ+17*q2))@Matrix.Rotation(math.radians(38+46*r),4,'Y')
    return dict(n=148,anim=anim,camp=8,lastra=48,mobili=lambda f: G.oggetti+(c1[0].oggetti('a.chiave_rullino')+c2[0].oggetti('a.giratubi') if f>43 else []),mar=.03)
@ripresa
def c04_sezione():
    sala_sez(((.8,-.8,18.5),(.1,-1.0,0),62,11,(0,-.8,0))); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; g=m_ghisa(); go,_=mat('gomma_t2',c=(.03,.03,.03),r=.6); ot,_=mat('ottone_2',c=(.72,.50,.19),m=1.,r=.26); fe,_=mat('ferro_l4',c=(.50,.51,.52),m=.9,r=.35); giro(P,[(.80,-9),(RF,-9),(RF,1.2),(.80,1.2)],0,0,0,fe,T('fer4',(.36,.37,.39)),'tubo_ferro',56); giro(P,[(RF+.05,1.5),(RF+.05,.10),(1.36,-.35),(1.36,-.60),(1.36,-1.15),(1.62,-1.15),(1.62,.2),(1.80,.35),(1.80,3.4),(.86,3.4),(.86,1.5)],0,0,0,g,T('ghi4',(.52,.53,.55)),'giunto4',56); F=Faccia(P,-.9,.9,-9,3.6,.02,d=-.03); F.mostra(F.livello(F.zona([np.array([(-.79,-9),(.79,-9),(.79,1.6),(.85,1.6),(.85,3.4),(-.85,3.4),(-.85,1.6),(-.79,1.6)])]),9)); up=P.asse(P.v)
    da=giro(P,[(RF+.05,-3.0),(RF+.05,-2.55),(1.34,-1.95),(1.34,-1.80),(1.66,-1.80),(1.66,-.25),(1.98,-.25),(1.98,-3.0)],0,0,0,g,T('gh24',(.66,.67,.69)),'ghiera4',8); an=giro(P,[(RF+.02,-2.50),(1.33,-1.93),(1.33,-1.62),(RF+.02,-1.62),(RF+.10,-1.72),(RF+.02,-1.82),(RF+.10,-1.92),(RF+.02,-2.02),(RF+.10,-2.12),(RF+.02,-2.22)],0,0,0,ot,T('ott3',(.80,.58,.20)),'anello4',56); ro=giro(P,[(RF+.03,-1.60),(1.34,-1.60),(1.34,-1.48),(RF+.03,-1.48)],0,0,0,fe,T('ron4',(.30,.31,.33)),'rondella4',56); G=[]
    for k,q in enumerate(([(RF+.02,-1.46),(1.33,-1.46),(1.33,-.70),(1.20,-.45),(RF+.02,-.40)],[(RF+.0,-1.18),(1.36,-1.18),(1.36,-.62),(1.36,-.42),(RF+.06,.02),(RF+.0,.04)])): G.append(giro(P,q,0,0,0,go,T('gom3',(.62,.10,.06)),'gomma4',56))
    L=[da,an,ro]; M=[o.matrix_world.copy() for o in L+G]
    def anim(f):
        a=sm(fra(f,3,16)); t=sm(fra(f,26,54)); sp=(.0,.0,.0); [setattr(o,'matrix_world',Matrix.Translation(up*.30*t*K)@m) for o,m in zip(L,M)]; k=t>.5; G[0].hide_render=bool(k); G[1].hide_render=not k; G[0].matrix_world=Matrix.Translation(up*.28*t*K)@M[3]; G[1].matrix_world=Matrix.Translation(-up*.30*(1-t)*K)@M[4]
    return dict(n=62,anim=anim,camp=8,lastra=44,mobili=L+G,mar=.03)
@ripresa
def c04_unisci():
    P,_=muro4(C4_V,False); monconi4(); a,b=due4(); R=Telescopico()
    def anim(f): v=1-sm(fra(f,3,20)); t=sm(fra(f,20,38)); R.posa(PX_F+7*v,YA-3.0*(1-t)-1*v,PZ+4.5*(1-t)+15*v); R.vede(0,t>.95); u=sm(fra(f,52,84)); R.apri(6.8+(YA-YB-6.8)*u); R.vede(1,u>.97)
    return dict(n=94,anim=anim,camp=8,lastra=48,mobili=R.oggetti,mar=.03)
@ripresa
def c04_pressa():
    P,_=muro4(C4_V,False); monconi4(); due4(); R=fatto3((False,False)); T=Pressa()
    def anim(f):
        g=f if f<66 else f-66; y0=YB-1.38; yy=y0+(YA+1.38-y0)*sm(fra(f,60,74)); a=16*(1-sm(fra(g,18,34))+sm(fra(g,38,46))) if f<66 else 16*(1-sm(fra(g,14,30))+sm(fra(g,34,42))); q=(1-sm(fra(f,2,16)))+.22*(sm(fra(f,48,56))-sm(fra(f,74,80)))+sm(fra(f,110,124)); T.posa(PX_F,yy+.12*math.sin(f*2.2)*(18<g<34),PZ+22*q,78); T.apri(a); R.pressato(1,f>=33); R.pressato(0,f>=95)
    return dict(n=126,anim=anim,camp=8,lastra=48,mobili=T.oggetti+R.oggetti,mar=.03)
@ripresa
def c04_marrone():
    Z=lav1(C1_GETTO,False,AER); m=acqua(sporca=.38,nome='getto_m',tinta=(.62,.76,.86)); G=getto_dritto(m,'getto',30,22); b=v3(*BOCCA)+Vector((0,0,.06)); fo=fondo_vasca(); X=[x for x in m.node_tree.nodes if x.type=='MIX_SHADER' and abs(x.inputs[0].default_value-.38)<1e-4]; D=[x for x in m.node_tree.nodes if x.type in('BSDF_DIFFUSE','BSDF_TRANSLUCENT')]; c0,c1=np.array((.20,.075,.016)),np.array((.62,.76,.86))
    def anim(f): t=sm(fra(f,30,56)); c=c0*(1-t)+c1*t; [setattr(x.inputs[0],'default_value',.86-.48*t) for x in X]; [setattr(x.inputs[0],'default_value',(*c,1)) for x in D]; getto_dritto_posa(G,tuple(b),fo.z,.105+.012*math.sin(f*1.9)*(1-t),f*1.3,testa=1,coda=0,strozza=.16,trem=.05+.10*(1-t))
    return dict(n=64,anim=anim,camp=8,lastra=44,mobili=[G[0]],mar=.025)
@ripresa
def c04_carta():
    P,_=muro4(C4_V,False); monconi4(); due4(); fatto3(); o,bagna_=carta1(); bagna_(-1.)
    def anim(f): s=1-sm(fra(f,3,24)); m=sm(fra(f,34,62)); o.location=v3(PX_F+.6+13*s,FB-1+31.0*m-4*s,PZ+3.0+15*s); o.rotation_euler=(-.10,.05+.12*math.sin(f*.4)*(1-s),.10); o.scale=(.60,.60,.60)
    return dict(n=68,anim=anim,camp=8,lastra=48,mobili=[o],mar=.03)
