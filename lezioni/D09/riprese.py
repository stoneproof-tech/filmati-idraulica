
exec(compile(open('/home/claude/corso/lezioni/D08/riprese.py').read(),'/home/claude/corso/lezioni/D08/riprese.py','exec'),globals())
C9=((27,124,58),(1.5,109.5,2),52,7,(0,110,2)); C9_V=((19,119,40),(1.0,110,1),56,8,(0,110,1)); C9_S=((60,186,92),(20,184,15),50,7,(22,190,19))
PL9=('inc.placca','inc.vite_su','inc.vite_giu'); LV9=('inc.leva','inc.grano')
def doccia9(cam=None,via=(),aperto=False,forza=1.):
    Z=importa('D09',togli=('telo','catino','sez','silicone','panno_griglia','tubo_giu','muro_n','fondo_nicchia','pianerottolo','sportello','nm.','stucco_n','tubo_arrivo','rubinetto_gestore','contatore','rotellina','tubo_medio','valvola_generale','comando_generale','tubo_casa','cas'),nomi={'muro':'piastrelle','muro_lato':'piastrelle','pavimento':'pavimento'}); luce_bagno(forza=forza); [Z.mostra(i,False) for i in via if i in Z.P]; Z.libera('inc.vite_su','inc.vite_giu','inc.grano')
    if aperto: nicchia9(Z)
    if cam: cam_cm(*cam); torcia_luce((cam[0][0]*.8,cam[0][1]+8,cam[0][2]+10),cam[1],24)
    return Z
def nicchia9(Z):
    def cond(k,s): a=k('ShaderNodeMath',{0:s.outputs[0],1:2.},operation='POWER'); b=k('ShaderNodeMath',{0:s.outputs[2],1:11.0},operation='SUBTRACT'); b=k('ShaderNodeMath',{0:b.outputs[0],1:2.},operation='POWER'); m=k('ShaderNodeMath',{0:a.outputs[0],1:b.outputs[0]},operation='ADD'); return k('ShaderNodeMath',{0:m.outputs[0],1:.63**2},operation='LESS_THAN').outputs[0]
    _ritaglio(Z.oggetti(*[i for i in ('muro',) if i in Z.P]),cond); ma,n=mat('malta9',c=(.36,.33,.29),r=.95); tc=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':6.0,'Detail':9.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.9,'Distance':.06}); n.su('Normal',b.outputs[0]); rg=np.random.default_rng(5); N_=56; R_=[]
    for z,q,g in ((.02,6.32,0),(-1.2,6.2,.12),(-3.4,6.0,.2),(-7.4,5.7,.25)):
        P_=[]
        for i in range(N_): a=2*math.pi*i/N_; c,s=math.cos(a),math.sin(a); h=q*(1+rg.normal()*.025*(g>0)); P_.append(v3(c*h,110+s*h,z))
        R_.append(P_)
    V=[p for P_ in R_ for p in P_]+[v3(0,110,-7.4)]; F=[(k*N_+i,k*N_+(i+1)%N_,(k+1)*N_+(i+1)%N_,(k+1)*N_+i) for k in range(3) for i in range(N_)]+[(3*N_+i,3*N_+(i+1)%N_,4*N_) for i in range(N_)]; o=oggetto('nicchia9',V,F,ma,False); o['nome']='muro_dentro'; return o
@ripresa
def d09_goccia():
    Z=doccia9(C9_S); G=[goccia_mesh() for _ in range(2)]
    def anim(f): gocc4(G[:1],f,(21.6,189.7,19.6),26,20); gocc4(G[1:],f+13,(23.4,190.6,20.2),26,20)
    return dict(n=52,anim=anim,camp=8,lastra=44,mobili=G,mar=.02)
@ripresa
def d09_grano():
    Z=doccia9(((17,131,36),(.4,111,3.0),60,8,(0,112,3.2))); A_,c=attrezzo('brugola'); L=Matrix.Translation((9.0,-2.6,0))
    def anim(f): e=sm(fra(f,2,14)); g=fra(min(46,max(16,f)),16,46); u=sm(fra(f,48,60)); q=1-e+u; Z.muovi('inc.grano',giri=2.5*g,su=(0,.8*g,0)); c.matrix_basis=W0@Matrix.Translation((0,112.5+.8*g+9*q,3.25))@Matrix.Rotation(g*2*math.pi*2.5,4,'Y')@Matrix.Rotation(math.radians(90),4,'Z')@L
    return dict(n=64,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.brugola'),mar=.03)
@ripresa
def d09_leva():
    Z=doccia9(C9)
    def anim(f): s=sm(fra(f,3,36)); [Z.metti(i,Matrix.Translation((-10*s*s,-5*s*s,26*s))@Z.MW[i]) for i in LV9]
    return dict(n=42,anim=anim,camp=8,lastra=44,mobili=Z.oggetti(*LV9),mar=.03)
@ripresa
def d09_viti():
    Z=doccia9(C9,LV9); A_,c=attrezzo('cacciavite_croce'); R=Matrix(((0,0,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1)))
    def anim(f):
        w=sm(fra(f,44,58)); g1=fra(min(36,max(12,f)),12,36); g2=fra(min(92,max(66,f)),66,92); q=1-sm(fra(f,2,11))+sm(fra(f,96,106)); h=math.sin(math.pi*w); g=g1 if f<50 else g2; y=115.4-10.8*w; z=.95+1.3*g*(1 if not 44<f<60 else 0); c.matrix_basis=W0@Matrix.Translation((3*q,y+2*q,z+10*q+7*h))@Matrix.Rotation(g*2*math.pi*3,4,'Z')@R
        for i,gg,a in (('inc.vite_su',g1,38),('inc.vite_giu',g2,94)): s=sm(fra(f,a,a+12)); Z.metti(i,Matrix.Translation((5*s,-3*s,1.3*gg+17*s))@Z.MW[i]@Matrix.Rotation(gg*2*math.pi*3,4,'Z')); Z.mostra(i,bool(s<.99))
    return dict(n=112,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.cacciavite_croce')+Z.oggetti('inc.vite_su','inc.vite_giu'),mar=.03)
@ripresa
def d09_placca():
    Z=doccia9(C9,LV9+('inc.vite_su','inc.vite_giu'),True); A_,c=attrezzo('cutter')
    def anim(f):
        t=fra(min(44,max(8,f)),8,44); q=1-sm(fra(f,1,8))+sm(fra(f,45,54)); g_=math.radians(228-276*t); x,y=7.55*math.cos(g_),110+7.55*math.sin(g_); c.matrix_basis=W0@Matrix.Translation((x+4*q,y,.9+13*q))@Vector((.55*math.cos(g_),.55*math.sin(g_)-.15,.80)).normalized().to_track_quat('Y','Z').to_matrix().to_4x4(); s=sm(fra(f,58,86)); Z.metti('inc.placca',Matrix.Translation((-12*s*s,-9*s*s,28*s))@Z.MW['inc.placca'])
    return dict(n=92,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.cutter')+Z.oggetti('inc.placca'),mar=.03)
@ripresa
def d09_ghiera():
    Z=doccia9(C9_V,LV9+PL9,True); A_,c=attrezzo('chiave_rullino'); T=[(12,26),(36,50)]
    def anim(f):
        g=sum(sm(fra(f,a,b)) for a,b in T); r=sm(fra(f,26,36)); q=1-sm(fra(f,1,11))+sm(fra(f,52,62)); m=min(1,max(0,fra(f,64,90))); gi=g*56/360+2.2*m; z=.36*gi; e=sm(fra(f,90,106)); chiave8(c,(0,110,1.0+z),math.pi+math.radians(-70+56*g-56*r),q); Z.metti('inc.ghiera',Matrix.Translation((5*e,-6*e,z+15*e))@giraz((0,110,0),gi*2*math.pi)@Z.MW['inc.ghiera'])
    return dict(n=112,anim=anim,camp=8,lastra=44,mobili=lambda f:Z.oggetti('inc.ghiera')+(A_.oggetti('a.chiave_rullino') if f<64 else []),mar=.03)
def piedini9(Z):
    q=Z.MW['inc.cartuccia'].inverted(); bi,_=mat('pl_p9',c=(.62,.60,.55),r=.5); go,_=mat('gomma_r9',c=(.55,.06,.03),r=.5)
    for x,y,r,h,m in ((1.05,-.75,.24,.55,bi),(-1.05,-.75,.24,.55,bi),(0,.75,.62,.10,go),(-.72,-.05,.42,.10,go),(.72,-.05,.42,.10,go)): V,F=tornio([(r*.55 if m is go else .001,0),(r,0),(r,h),(r*.55 if m is go else .001,h)],24,m is go); o=oggetto('piedino',V,F,m); o['nome']='inc.cartuccia'; o.parent=Z.P['inc.cartuccia']; o.matrix_basis=q@Matrix.Translation((x,110+y,-5.08))@Matrix.Rotation(math.pi,4,'X'); Z.O['inc.cartuccia'].append(o)
@ripresa
def d09_cartuccia():
    Z=doccia9(C9_V,LV9+PL9+('inc.ghiera',),True); M0=Z.MW['inc.cartuccia']; piedini9(Z); M1=Matrix.Translation((3.2,110.6,14.5))@Euler((math.radians(20),math.radians(146),0),'XYZ').to_matrix().to_4x4()
    def anim(f):
        a=sm(fra(f,3,30)); b=sm(fra(f,28,54)); U=Matrix.Translation((0,0,9.5*a))@M0
        if b<=0: Z.metti('inc.cartuccia',U)
        else: p,Q,_=U.decompose(); P,R,_=M1.decompose(); Z.metti('inc.cartuccia',Matrix.Translation(p.lerp(P,b))@Q.slerp(R,b).to_matrix().to_4x4())
    return dict(n=60,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('inc.cartuccia'),mar=.03)
@ripresa
def d09_sede():
    Z=doccia9(C9_V,LV9+PL9+('inc.ghiera','inc.cartuccia'),True); D=np.load(QUI+'panno.npz'); P=D['P']; t,_,z0=panno_ogg('#c9d7de'); t['nome']='panno'; q_=P[59].copy(); q_[:,2]-=q_[:,2].mean(); forma(t,[q_],0); t.scale=(.115,)*3; ca,_=mat('calcare1',c=(.72,.66,.52),r=.9); rg=np.random.default_rng(8); O=[]
    for i in range(60): a=rg.uniform(0,6.28); d=rg.uniform(1.45,1.9); g=grumo(rg.uniform(.004,.013),i*1.3,'calcare'); g.data.materials[0]=ca; g.location=v3(d*math.cos(a),110+d*math.sin(a),.52); g.hide_render=False; g['nome']='calcare'; O.append((g,rg.uniform(.1,.9)))
    def anim(f):
        e=sm(fra(f,2,14)); u=sm(fra(f,52,66)); q=1-e+u; w=max(0,f-14)*.42; r=.7*e*(1-u); t.location=v3(r*math.cos(w)+7*q,110+r*math.sin(w)-3*q,1.2+13*q); t.rotation_euler=(math.pi/2+.2*math.sin(w),.2*math.cos(w),w*.2); k=1-fra(min(50,max(14,f)),14,50); [setattr(g,'hide_render',bool(s>k)) for g,s in O]
    return dict(n=70,anim=anim,camp=8,lastra=44,mobili=[t]+[g for g,_ in O],mar=.03)
@ripresa
def d09_silicone():
    Z=doccia9(((26,121,60),(1,109,2),50,7,(0,110,2)),LV9); A_,c=attrezzo('pistola_silicone'); si,_=mat('sil9',c=(.90,.90,.88),r=.28,coat=.4); L=[(7.50*math.cos(math.radians(228-276*i/90)),110+7.50*math.sin(math.radians(228-276*i/90))) for i in range(91)]; S=[]
    for a,b in zip(L,L[1:]): o=tubo([v3(a[0],a[1],.28),v3(b[0],b[1],.28)],.026,10,si,'silicone9'); o['nome']='silicone'; S.append(o)
    def anim(f):
        t=fra(min(80,max(12,f)),12,80); n=int(t*(len(L)-1)+1e-6); p=L[min(n,len(L)-1)]; q=1-sm(fra(f,2,12))+sm(fra(f,82,94)); [setattr(o,'hide_render',bool(i>=n)) for i,o in enumerate(S)]; d=Vector((.62*(p[0]/7.5),.62*((p[1]-110)/7.5)-.18,.74)).normalized(); c.matrix_basis=W0@Matrix.Translation((p[0]+3*q,p[1]-2*q,.6+14*q))@d.to_track_quat('Y','Z').to_matrix().to_4x4()
    return dict(n=98,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.pistola_silicone')+S,mar=.03)
# ---------- dentro il muro ----------
@ripresa
def d09_sezione():
    sala_sez(((-2.0,1.0,32),(-2.6,-.2,0),62,11,(0,0,0))); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; ot,_=mat('ottone_o',c=(.40,.27,.10),m=.7,r=.55); cr,_=mat('cromo_2',c=(.66,.66,.65),m=.55,r=.42); ma=T('tg_mur',(.55,.42,.34)); pi=T('tg_pia9',(.25,.50,.52)); mu,_=mat('mur_o',c=(.40,.31,.25),r=.95)
    [polig(P,Q,ma,0,'muro_dentro') for Q in ([(-9,3.6),(-.5,3.6),(-.5,7),(-9,7)],[(-9,-7),(-.5,-7),(-.5,-3.6),(-9,-3.6)],[(-9,-3.6),(-7.4,-3.6),(-7.4,3.6),(-9,3.6)])]; [polig(P,Q,pi,0,'piastrelle') for Q in ([(-.5,3.6),(0,3.6),(0,7),(-.5,7)],[(-.5,-7),(0,-7),(0,-3.6),(-.5,-3.6)])]; polig(P,[(-7.4,-3.6),(-.0,-3.6),(-.0,3.6),(-7.4,3.6)],mu,.9,'muro_dentro')
    b=lambda Q: polig(P,Q,T('tg_ott',(.80,.58,.20)),0,'inc.corpo'); b([(-5.6,1.75),(.4,1.75),(.4,2.35),(-5.6,2.35)]); b([(-5.6,-2.35),(.4,-2.35),(.4,-1.75),(-5.6,-1.75)]); b([(-6.2,-2.35),(-5.6,-2.35),(-5.6,-.5),(-6.2,-.5)]); b([(-6.2,.5),(-5.6,.5),(-5.6,2.35),(-6.2,2.35)]); polig(P,[(-6.2,-2.35),(.4,-2.35),(.4,2.35),(-6.2,2.35)],ot,.8,'inc.corpo'); b([(-7.4,.5),(-6.2,.5),(-6.2,.85),(-7.4,.85)]); b([(-7.4,-.85),(-6.2,-.85),(-6.2,-.5),(-7.4,-.5)])
    pl,_=mat('pl_9',c=(.12,.12,.13),r=.5); giro(P,[(.001,-4.6),(1.6,-4.6),(1.6,.2),(.55,.2),(.55,2.2),(.001,2.2)],0,0,-90,pl,T('tg_car',(.24,.25,.28)),'inc.cartuccia',48); giro(P,[(.75,.05),(1.72,.05),(1.72,1.0),(.75,1.0)],0,0,-90,ot,T('tg_ghi',(.88,.68,.32)),'inc.ghiera',6); giro(P,[(.9,.42),(6.6,.42),(6.6,.72),(.9,.72)],0,0,-90,cr,T('tg_plc',(.55,.58,.61)),'inc.placca',64); sv=T('tg_sil',(.93,.93,.90)); polig(P,[(.02,6.35),(.42,6.35),(.42,6.62),(.02,6.75)],sv,-.02,'silicone')
    m=filo_acqua(); R_=[Rivolo([(-1.8,-1.72,.05),(-.9,-1.70,.05),(.15,-1.72,.05),(.46,-1.9,.05),(.44,-2.4,.05),(.12,-3.0,.05),(.10,-4.4,.05),(.12,-6.4,.05),(.14,-7.0,.05)],None,.14,.06,m=m,onde=.35,nome='perdita',norm=(0,0,1),seme=4)]; g=[goccia_mesh() for _ in range(2)]; [(q.data.materials.clear(),q.data.materials.append(m),q.__setitem__('nome','perdita')) for q in g]
    def anim(f):
        t=sm(fra(f,4,44)); [r.posa(f*.7,.02+.98*t) for r in R_]
        for i,q in enumerate(g): u=(f+i*11)%22; k=u/22; q.hide_render=bool(f<44); q.location=v3(.18,-7.0-2.2*k*k,.05); q.scale=(.011,.011,.014)
    return dict(n=72,anim=anim,camp=8,lastra=40,mobili=[r.o for r in R_]+g,mar=.03)
# ---------- la prova ----------
@ripresa
def d09_prova():
    Z=doccia9(((66,162,152),(12,153,12),27,7,(22,165,22)),via=('cristallo','profilo_cr','profilo')); LV=lambda q: [Z.metti(i,Matrix.Translation((0,111.5,2))@Matrix.Rotation(math.radians(-26)*q,4,'X')@Matrix.Translation((0,-111.5,-2))@Z.MW[i]) for i in LV9]; m=acqua(sporca=.50,nome='getto_g',tinta=(.62,.76,.86)); N_=14; J=[getto_dritto(m,f'getto{i}',30,12) for i in range(N_)]; d=Vector((0,-.41,.91)); u=Vector((1,0,0)); w=d.cross(u); c0=Vector((22,193.9,20.6)); A=[(0,0)]+[(2.6*math.cos(a),2.6*math.sin(a)) for a in np.linspace(0,2*math.pi,14)[:-1]]
    def anim(f):
        q=1-sm(fra(f,30,40)); LV(q)
        for i,((G,*_),(a,b)) in enumerate(zip([(g,) for g in J],A)): p=c0+u*a+w*b; getto_dritto_posa(G,tuple(v3(*p)),v3(0,95,0).z,.020*(.4+.6*q),f*1.5+i*7,testa=1,coda=0 if f<36 else sm(fra(f,36,46)),dx=(a*.10)*K*8,dy=-1.6,strozza=.2,trem=.12); G[0].hide_render=bool(f>46)
    return dict(n=54,anim=anim,camp=8,lastra=44,mobili=[g[0] for g in J]+Z.oggetti(*LV9),mar=.02)
