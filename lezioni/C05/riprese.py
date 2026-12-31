
for _p in ('/home/claude/corso/lezioni/C04/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
C5_V=((12,70,72),(-3,60,-3),40,7,(-4,60,-4)); C5_P=((7,66,46),(-3.6,60,-4),46,8,(-4,60,-4)); RA,RB=66.,54.; GRI=(.36,.37,.38)
def muro5(cam=C5_V,freddo=True,g0=43.5,g1=77.5):
    P=parete2(cam,(1,2,3,4)); X,Y=P.C.X,P.C.Y; n1,n2,n3=P.n; d=np.abs(X-PX_F); P.Hf=np.where((d<5.2)&(Y>43)&(Y<77),np.minimum(P.Hf,-9.3+.5*n1+.12*np.clip(d-3.6,0,2)**2*6),P.Hf); P.C.metti(P.Hf,P.colori(P.Hf)); torcia_luce((14,84,78),(-3,60,-4),22); posa_t([guaina(20,115,GRI,nome='guaina')],PX_C); posa_t([guaina(20,g0,GRI,nome='guaina'),guaina(g1,115,GRI,nome='guaina')],PX_F); T=posa_t(rame(19,116),PX_F) if freddo else None; return P,T
def foro5(y=60.,z=None,nome='foro',r=.30):
    z=PZ+.90 if z is None else z; bu,_=mat('buio_p',c=(.006,.006,.006),r=1.); lu,_=mat('rame_t',c=(.86,.46,.27),m=1.,r=.16); s=1 if z>PZ else -1; h=cil(nome,[(r,.0),(.001,.0)],bu,24); g=cil(nome,[(r+.09,.0),(r+.05,.045),(r,.03),(r,.0)],lu,24)
    for o in (h,g): o.matrix_world=Matrix.Translation(v3(PX_F,y,z+.012*s))@Matrix.Rotation(math.radians(90 if s>0 else -90),4,'X')
    return [h,g]
@ripresa
def c05_getto():
    P=Parete(((92,96,196),(14,46,26),38,10,(6,50,20)),umido=None); presa1(22,42); bu,_=mat('buio_p',c=(.006,.006,.006),r=1.); h=cil('foro',[(.34,.0),(.001,.0)],bu,24); h.matrix_world=Matrix.Translation(v3(PX_F,66,.02))@Matrix.Rotation(math.radians(90),4,'X'); G=Zampillo((PX_F,66,.3),(70,70,250),.36,.46,n=120,apre=2.8,gocce=150,m=acqua(sporca=.72,nome='getto_f2',tinta=(.88,.93,.97))); A_,c=attrezzo('tassellatore'); c.matrix_basis=W0@Matrix.Translation((44,4.8,24))@Matrix.Rotation(math.radians(28),4,'Y')@Matrix.Rotation(math.radians(90),4,'Z'); w=Pozza((26,.05,96),6,forma=(1.3,1.0,.3),alto=.24); L=scatola('mensola5',v3(-24,1.6,42),(5.6,1.9,.24),mat('mensola5',c=(.42,.26,.14),r=.5,coat=.1)[0],.02); L['nome']='mensola5'; L.rotation_euler=(0,0,.3)
    def anim(f): G.posa(f,1.,1.); w.posa(20+12*fra(f,0,50))
    return dict(n=50,anim=anim,camp=8,lastra=48,mobili=G.oggetti+[w.o],mar=.02)
@ripresa
def c05_aperto(): P,T=muro5(C5_P); foro5(); return dict(n=1,anim=lambda f:None,camp=16,lastra=72)
@ripresa
def c05_dietro():
    P,T=muro5(((6,63,34),(-2.4,59.8,-5),50,8,(-1,60,-7))); foro5(); foro5(60.,PZ-.90,'foro_dietro',.24); ac,_=mat('spec_a',c=(.55,.56,.57),m=1.,r=.25); vt,_=mat('vetro2',c=(.90,.92,.92),m=1.,r=.012); V,F=tornio([(1.45*K,-.12*K),(1.60*K,-.10*K),(1.60*K,.06*K),(1.45*K,.08*K)],64,True); a=oggetto('specchietto5',V,F,ac); V,F=tornio([(1.46*K,.05*K),(.001,.05*K)],64); b=oggetto('specchietto5',V,F,vt,False); m=tubo(curva([Vector((1.55*K,0,0)),Vector((2.6*K,0,-.1*K)),Vector((6*K,.0,.9*K)),Vector((15*K,0,3.4*K))],.05,.3),.020,12,ac,'manico'); E=gruppo_t([a,b,m],'specchietto5'); torcia_luce((10,72,30),(-3.6,60,-6),16)
    p=Vector(v3(-1.15,60,-7.35)); fo=Vector(v3(PX_F,60,PZ-.9)); ca=Vector(v3(6,63,34)); N_=((fo-p).normalized()+(ca-p).normalized()).normalized(); up=Vector((0,0,1)); x=up.cross(N_).normalized(); y=N_.cross(x); x_=(-y*.55+x*.83).normalized(); y_=N_.cross(x_); M=Matrix((x_,y_,N_)).transposed().to_4x4()
    def anim(f): v=1-sm(fra(f,3,34)); E.matrix_world=Matrix.Translation(p+Vector(v3(9*v,-3*v,16*v)))@M
    return dict(n=52,anim=anim,camp=10,lastra=60,mobili=[a,b,m],mar=.03)
@ripresa
def c05_collare():
    P,T=muro5(C5_P); foro5(); C=Collare5(); C.mostra_viti(True)
    def anim(f): v=1-sm(fra(f,3,30)); g=1-sm(fra(f,34,58)); C.apri(118*g+2.2*(1-g)); C.posa(PX_F+7*v-0,60-2*v,PZ+16*v,-24*v); C.viti(.0,.0); [setattr(o,'hide_render',bool(g>.02)) for o in C.oggetti if o.get('nome')=='vite5']
    return dict(n=64,anim=anim,camp=8,lastra=48,mobili=C.oggetti,mar=.03)
@ripresa
def c05_viti():
    P,T=muro5(C5_P); foro5(); C=Collare5(); C.posa(PX_F,60,PZ); A_,c=attrezzo('cacciavite_croce'); S=[(0,16,34,0,.62),(1,46,64,0,.62),(0,76,90,.62,1.),(1,102,116,.62,1.)]
    def anim(f):
        a=[0.,0.]; k=0; q=1.
        for j,(v,t0,t1,x0,x1) in enumerate(S):
            u=fra(min(t1,max(t0,f)),t0,t1)
            if f>=t0: a[v]=x0+(x1-x0)*u
            if t0-10<=f<=t1+4 or (j==0 and f<t0): k=v; q=max(1-sm(fra(f,t0-10 if j else 2,t0-1)),sm(fra(f,t1,t1+(4 if j<3 else 12)))*(1 if j==3 else .8))
        if f>S[-1][2]: q=sm(fra(f,116,130)); k=1
        C.viti(*a); C.apri(2.2*(1-min(a))); p=C.testa(k); c.matrix_basis=W0@asse_y((p[0]+2*q,p[1],p[2]-.12+5*q),(0,.04,1),-360*4*a[k])
    return dict(n=134,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.cacciavite_croce')+[o for o in C.oggetti if o.get('nome')=='vite5'],mar=.03)
def monconi5(): return posa_t(rame(19,RB),PX_F),posa_t(rame(RA,116),PX_F)
@ripresa
def c05_taglia():
    P,_=muro5(((10,99,40),(-3.2,63.6,-3.2),42,7,(-4,66,-4)),False); T=posa_t(rame(19,116),PX_F); foro5(); M=MiniTaglia(); so,_=mat('solco5',c=(.92,.52,.32),m=1.,r=.14); s_=cil('tubo_rame',[(.905,-.05),(.86,0),(.905,.05)],so,56); s_.matrix_world=Matrix.Translation(v3(PX_F,RA,PZ)); bu,_=mat('buio_p',c=(.006,.006,.006),r=1.); t_=cil('tubo_rame',[(.915,-.06),(.915,.06)],bu,56); t_.matrix_world=s_.matrix_world.copy(); t_.hide_render=True
    def anim(f): v=1-sm(fra(f,2,16)); u=sm(fra(f,112,126)); g=fra(min(110,max(20,f)),20,110); p=min(1,(int(g*4)+.0)/4+.05); M.stringi(p if f>18 else -1.2*(1-sm(fra(f,8,18)))); M.posa(PX_F+0*v,RA,PZ+16*(v+u),-90+20+360*4*g*.999); s_.hide_render=bool(f<30); t_.hide_render=bool(f<109)
    return dict(n=130,anim=anim,camp=8,lastra=48,mobili=M.oggetti+[s_,t_],mar=.03)
@ripresa
def c05_togli():
    P,_=muro5(C5_V,False); monconi5(); T=posa_t(rame(RB+.06,RA-.06),PX_F); b=foro5(); E=gruppo_t(T+b,None)
    def anim(f): e=sm(fra(f,3,34)); q=v3(PX_F,60,PZ); E.matrix_world=Matrix.Translation(v3(8*e,1.5*e,26*e))@Matrix.Translation(q)@Matrix.Rotation(.35*e,4,'Y')@Matrix.Translation(-q)
    return dict(n=42,anim=anim,camp=8,lastra=48,mobili=T+b,mar=.03)
@ripresa
def c05_sbava():
    P,_=muro5(((8,60,42),(-3.6,54.5,-4),46,8,(-4,54,-4)),False); monconi5(); A_,c=attrezzo('sbavatore'); S=Schegge(40,lambda t:(PX_F,RB+.1,PZ+.9),20,62,(.015,.05),3,1.,((.80,.38,.21),(.86,.46,.27)),'truciolo',(8,50))
    def anim(f): v=1-sm(fra(f,2,16)); u=sm(fra(f,66,82)); g=fra(min(64,max(18,f)),18,64); w=math.sin(g*2*math.pi*4)*70; c.matrix_basis=W0@Matrix.Translation((PX_F+3*(v+u),RB-1.6+7.5*(v+u),PZ+6*(v+u)))@Matrix.Rotation(math.radians(w),4,'Y'); S.metti(f)
    return dict(n=86,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.sbavatore')+S.oggetti,mar=.03)
# ---------- i due manicotti che scorrono ----------
def segni5():
    return posa_t([segno_t(RB-4.4,.9),segno_t(RA+4.4,.9)],PX_F),posa_t([segno_t(RB+.1+4.4,.9),segno_t(RA-.1-4.4,.9)],PX_F)
@ripresa
def c05_segna():
    P,_=muro5(((9,58,44),(-3.5,52,-4),46,8,(-4,51,-4)),False); monconi5(); (a,b),_=segni5(); [setattr(o,'hide_render',True) for o in _]; M=Manicotto5(); A_,c=attrezzo('pennarello')
    def anim(f):
        e=sm(fra(f,3,20)); v=1-sm(fra(f,24,34))+sm(fra(f,62,74)); M.posa(PX_F+2.7+9*(1-e),RB-4.4,PZ+.6+15*(1-e)); t=fra(min(60,max(36,f)),36,60); an=math.radians(200-190*t); c.matrix_basis=W0@asse_y((PX_F+.93*math.cos(an)-6*v,RB-4.4+0*v,PZ+.93*abs(math.sin(an))+13*v),(math.cos(an)*.5-.35,.18,.9)); a.hide_render=bool(f<56)
    return dict(n=78,anim=anim,camp=8,lastra=48,mobili=M.oggetti+A_.oggetti('a.pennarello')+[a],mar=.03)
@ripresa
def c05_scorri():
    P,_=muro5(C5_V,False); monconi5(); [setattr(o,'hide_render',True) for o in segni5()[1]]; M=Manicotto5(); N_=Manicotto5()
    def anim(f):
        a=sm(fra(f,3,20)); b=sm(fra(f,20,42)); M.posa(PX_F+5*(1-a),RB+4.7+1.5*(1-a)-9.7*b,PZ+15*(1-a)); c=sm(fra(f,46,63)); d=sm(fra(f,63,86)); N_.posa(PX_F+5*(1-c),RA-4.7-1.5*(1-c)+9.7*d,PZ+15*(1-c)); [setattr(o,'hide_render',True) for o in N_.oggetti] if f<45 else [N_.pressato(k,False) or setattr(N_.oggetti[0],'hide_render',False) for k in (0,1)]
    return dict(n=92,anim=anim,camp=8,lastra=48,mobili=M.oggetti+N_.oggetti,mar=.03)
def nuovo5(): return posa_t(rame(RB+.1,RA-.1,'tratto5',vecchio=False),PX_F)
@ripresa
def c05_tratto():
    P,_=muro5(C5_V,False); monconi5(); segni5(); s2=[o for o in bpy.data.objects if o.get('nome')=='segni'][-2:]; T=nuovo5(); M=Manicotto5(); N_=Manicotto5(); E=gruppo_t(T+s2,None)
    def anim(f): e=1-sm(fra(f,3,30)); E.matrix_world=Matrix.Translation(v3(6*e,-1*e,18*e)); a=sm(fra(f,38,62)); b=sm(fra(f,66,90)); M.posa(PX_F,RB-5.0+5.0*a,PZ); N_.posa(PX_F,RA+5.0-5.0*b,PZ)
    return dict(n=98,anim=anim,camp=8,lastra=48,mobili=T+s2+M.oggetti+N_.oggetti,mar=.03)
def finiti5(pr=True):
    monconi5(); segni5(); nuovo5(); M=Manicotto5(); N_=Manicotto5(); M.posa(PX_F,RB,PZ); N_.posa(PX_F,RA,PZ); [q.pressato(k,pr) for q in (M,N_) for k in (0,1)]; return M,N_
@ripresa
def c05_pressa():
    P,_=muro5(C5_V,False); M,N_=finiti5(False); T=Pressa(); Y=[RB-3.45,RB+3.45,RA-3.45,RA+3.45]; T0=[2,46,84,122]
    def anim(f):
        k=max(i for i,t in enumerate(T0) if f>=t or i==0); g=f-T0[k]; j=max(0,k-1); m=sm(fra(g,-2,12)) if k else 1; y=Y[j]+(Y[k]-Y[j])*m; a=16*(1-sm(fra(g,14,26))+sm(fra(g,30,36))); q=(1-sm(fra(f,2,14)))+.20*(sm(fra(g,34,40)) if k<3 else 0)+(.20*(1-sm(fra(g,6,12))) if k else 0)+(sm(fra(g,36,50)) if k==3 else 0); T.posa(PX_F,y+.10*math.sin(f*2.2)*(14<g<28),PZ+22*q,78); T.apri(a)
        for i,(mm,s) in enumerate(((M,1),(M,0),(N_,1),(N_,0))): mm.pressato(s,f>=T0[i]+27)
    return dict(n=174,anim=anim,camp=8,lastra=48,mobili=T.oggetti+M.oggetti+N_.oggetti,mar=.03)
@ripresa
def c05_dentro():
    sala_sez(((1.5,-1.1,10.2),(.42,-1.15,0),62,11,(.5,-1.1,0))); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; r=.9; ra=m_rame(False); go,_=mat('gomma_t2',c=(.03,.03,.03),r=.6); giro(P,[(.80,-6),(.90,-6),(.90,1.6),(.80,1.6)],0,0,0,m_rame(True),T('ram5',(.72,.34,.18)),'tubo_rame',56); giro(P,[(.80,1.7),(.90,1.7),(.90,6),(.80,6)],0,0,0,ra,T('ram5',(.72,.34,.18)),'tratto5',56); F=Faccia(P,-.8,.8,-6,6,.02,d=-.03); F.mostra(F.livello(F.zona([np.array([(-.79,-6),(.79,-6),(.79,6),(-.79,6)])]),9)); V=[]
    for pr in (0,1):
        a=-1.5; g=lambda x,y: (x,y); est=[(1.03,5),(1.03,-1.02)]+([(1.12,-1.12),(1.20,-1.26),(1.20,-1.42),(1.12,-1.56),(1.03,-1.64),(1.03,-1.82),(1.06,-1.9)] if not pr else [(.945,-1.10),(1.00,-1.14),(1.10,-1.28),(1.10,-1.40),(1.00,-1.54),(.945,-1.58),(.945,-1.84),(1.0,-1.9)]); inn=[(.925,-1.9)]+([(.925,-1.62),(1.02,-1.52),(1.10,-1.42),(1.10,-1.26),(1.02,-1.16),(.925,-1.04)] if not pr else [(.905,-1.60),(.95,-1.52),(1.0,-1.42),(1.0,-1.26),(.95,-1.16),(.905,-1.06)])+[(.925,5)]; L=[giro(P,(est[:1]+est[1:]+inn),0,0,0,ra,T('ram25',(.90,.50,.30)),'manicotto5',56)]; w,h=((.17,.17) if not pr else (.095,.30)); c=(.925+w/2+(.01 if not pr else -.025),-1.34); L.append(giro(P,[(c[0]+w/2*math.cos(t),c[1]+h/2*math.sin(t)) for t in np.linspace(0,2*math.pi,18)[:-1]],0,0,0,go,T('gom3',(.62,.10,.06)),'gomma3',40)); V.append(L)
    ac,_=mat('gan3',c=(.42,.43,.45),m=1.,r=.35); J=[]
    for s_ in (1,-1): G=[(1.13,-2.0),(1.05,-1.90),(1.05,-1.60),(1.12,-1.52),(1.12,-1.16),(1.05,-1.08),(1.05,-.86),(1.13,-.76),(3.0,-.76),(3.0,-2.0)]; o=polig(P,[(s_*a,b) for a,b in G],T('gan3',(.33,.34,.37)),-.10,'ganascia3'); J.append((o,o.matrix_world.copy(),s_))
    ux=P.asse(P.u)
    def anim(f): t=sm(fra(f,8,30)); u=sm(fra(f,44,58)); q=(1-t)*1.5+u*2.4; [setattr(o,'matrix_world',Matrix.Translation(ux*s_*q*K)@m) for o,m,s_ in J]; [setattr(o,'hide_render',bool((f<30)!=(k==0))) for k in (0,1) for o in V[k]]
    return dict(n=66,anim=anim,camp=8,lastra=44,mobili=[o for o,*_ in J]+V[0]+V[1],mar=.03)
@ripresa
def c05_carta():
    P,_=muro5(C5_V,False); finiti5(); o,bagna_=carta1(); bagna_(-1.)
    def anim(f): s=1-sm(fra(f,3,24)); m=sm(fra(f,34,56)); o.location=v3(PX_F+.6+13*s,RB-1+13.0*m-6*s,PZ+2.3+15*s); o.rotation_euler=(-.10,.05+.12*math.sin(f*.4)*(1-s),.10); o.scale=(.62,.62,.62)
    return dict(n=62,anim=anim,camp=8,lastra=48,mobili=[o],mar=.03)
@ripresa
def c05_guaina():
    P,_=muro5(C5_V,False); finiti5(); g=guaina(43.6,77.4,GRI,r=1.95,ri=1.25,nome='guaina'); posa_t(g,PX_F); bu,_=mat('nastro_g5',c=(.62,.63,.64),r=.4); t_=scatola('fes',v3(PX_F+1.42,60.5,PZ+1.42),(.05,.02,3.3),bu,.004); t_.rotation_euler=(0,0,.78); t_['nome']='guaina'; E=gruppo_t([g,t_],None)
    def anim(f): s=1-sm(fra(f,3,34)); E.matrix_world=Matrix.Translation(v3(11*s,-3*s,24*s))
    return dict(n=44,anim=anim,camp=8,lastra=48,mobili=[g,t_],mar=.03)
