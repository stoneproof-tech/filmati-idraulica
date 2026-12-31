
for _p in ('/home/claude/corso/lezioni/G03/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
@ripresa
def g04_camera():
    luce_stanza('apartment',150,.50,[('finestra',v3(-190,200,120),v3(0,60,0),(9,9),2600,(1,.97,.92)),('riempi',v3(170,150,190),v3(0,60,0),(9,9),500,(.95,.97,1))]); nx,ny=260,150; X,Y=np.meshgrid(np.linspace(-110,110,nx),np.linspace(0,130,ny)); mas=np.clip(1.15-((X-6)/46)**2-((Y-6)/62)**2,0,1); r1=rum2(X/9.,Y/9.,1.,3); r2=rum2(X/2.6,Y/2.6,1.,7); r3=rum2(X/30.,Y/30.,1.,11); M_=np.clip(mas*1.3+(r3-.5)*.8*(mas>0),0,1); H=1.7*np.clip(r1*1.7-.62,0,1)*M_+.25*r2*M_; via=(r1>.60)&(M_>.52)&(r3>.45); H=np.where(via,-.35+.1*r2,H); base=np.array((.66,.60,.50)); gial=np.array((.42,.31,.16)); gr=np.array((.36,.33,.29)); C=base*(1-M_[...,None]*.55)+gial*(M_[...,None]*.55); bo=np.exp(-((M_-.16)/.07)**2)*(M_>0); C=C*(1-.35*bo[...,None]); C=np.where(via[...,None],gr*(.8+.4*r2[...,None]),C)
    V=np.stack([X,-H,Y],-1).reshape(-1,3)*K; I=np.arange(nx*ny).reshape(ny,nx); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4); me=bpy.data.meshes.new('muro4'); me.from_pydata(V.tolist(),[],F.tolist()); tinta_fibre(me,C.reshape(-1,3)); m=mat_strati('camera4',.85,14.,.25); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(F)); o=bpy.data.objects.new('muro_camera',me); bpy.context.scene.collection.objects.link(o); o['nome']='muro_camera'
    rg=np.random.default_rng(4); pz,_=mat('scaglia4',c=(.62,.56,.46),r=.8)
    for i in range(46): x,z=rg.normal(6,24),abs(rg.normal(0,6))+2.6; w=rg.uniform(1.,3.6); q=scatola('scaglia',v3(x,.5+rg.uniform(0,.4),z),(w*K,w*K*rg.uniform(.5,1),.012),pz,.0); q.rotation_euler=(rg.uniform(-.3,.3),rg.uniform(-.3,.3),rg.uniform(0,3)); q['nome']='scaglia'
    pa=legno_c('parq4',(.24,.13,.06),(.44,.27,.15),0,.35,.3); p=scatola('pavimento',v3(0,-1,100),(40,22,.2),pa,.0); p['nome']='pavimento'; b=scat('battiscopa',-110,110,0,8,.1,1.6,mat('bat4',c=(.70,.67,.60),r=.5)[0],.2); te,_=mat('cop4',c=(.09,.17,.30),r=.9); le=legno_c('let4',(.20,.11,.055),(.42,.27,.15),0,.42,.12); scat('letto',52,150,18,34,4,110,le,1.); scat('letto',50,152,33,52,6,108,te,5.); scat('letto',56,100,50,62,10,40,mat('cus4',c=(.80,.79,.75),r=.9)[0],5.); cam_cm((-46,92,190),(10,46,0),40,9,(6,40,0)); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
def piatto4(cam=((44,70,120),(6,8,44),42,8,(6,8,46))):
    Z=docciaG(cam,('cristallo',)); return Z
@ripresa
def g04_tappa():
    Z=piatto4(); bpy.context.view_layer.update(); O=[o for o in Z.oggetti('piatto') if not o.hide_render]; p=in_cm(Z.centro('piatto')); q=in_cm(Z.centro('pil.griglia')); y0=quota(q[0]+9,q[2],40.) or 3.; w=Specchio(O,p[0],p[2],y0-.4,y0+3.2,m_acqua_ch('acqua_v4',.20,(.50,.72,.82)),passo=.3); T_=cil('tappo4',[(.001,0),(3.6,0),(3.9,.4),(3.9,1.2),(1.0,1.5),(.9,2.6),(.001,2.7)],mat('gom7',c=(.03,.03,.032),r=.55)[0],48); T_['nome']='tappo4'; yq=in_cm(Z.centro('pil.griglia'))[1]
    def anim(f): e=1-sm(fra(f,3,24)); T_.matrix_world=Matrix.Translation(v3(q[0]+8*e,yq+.2+22*e,q[2]+14*e)); w.posa(y0-.4+3.0*sm(fra(f,30,74)),f,mare=.05)
    return dict(n=84,anim=anim,camp=8,lastra=64,mobili=[T_,w.o],mar=.03)
@ripresa
def g04_sezione():
    sala_sez(((-1.5,1.5,24),(-1.5,1.5,0),56,11,(0,0,0)),(.055,.075,.095)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; mu,pi_,bi,si,ma,aq,ve,um=T('mur2',(.60,.33,.22)),T('pia5',(.42,.62,.66)),T('pti2',(.90,.90,.88)),T('silv',(.62,.55,.38)),T('mas2',(.55,.54,.51)),T('acq1',(.16,.42,.52)),T('ver4',(.80,.74,.62)),T('umi4',(.30,.24,.22))
    polig(P,[(-6.4,-5),(-1.0,-5),(-1.0,8),(-6.4,8)],mu,0.,'muro_t2'); polig(P,[(-6.8,-5),(-6.4,-5),(-6.4,8),(-6.8,8)],ve,-.002,'vernice4'); polig(P,[(-1.0,.0),(-.1,.0),(-.1,8),(-1.0,8)],pi_,-.002,'piastrella_t2'); polig(P,[(-1.0,-5),(9,-5),(9,-3.4),(-1.0,-3.4)],ma,.002,'massetto_t2'); polig(P,[(.12,0),(.12,-2.0),(.9,-2.0),(.9,-1.0),(9,-1.5),(9,-.7),(1.8,-.35),(1.2,0)],bi,-.004,'piatto'); polig(P,[(.12,.0),(.30,.18),(.62,.16),(1.05,.0),(.9,-.06)],si,-.008,'silicone')
    G=[polig(P,[(-.08+.10*math.cos(t),.10*math.sin(t)) for t in np.linspace(0,2*math.pi,10)[:-1]],aq,-.012,'acqua') for _ in range(7)]; W=[polig(P,[(-.09,.3),(.11,.3),(.11,-h),(-.98,-h),(-.98,-.04),(-.09,-.04)] if h>.4 else [(-.09,.3),(.11,.3),(.11,-.1),(-.09,-.1)],aq,.004,'acqua') for h in np.linspace(.1,3.35,12)]; U=[polig(P,[(-1.0,-5),(-1.0,-2.6+2.4*k)]+[(-1.0-5.8*k*q,-2.6+2.4*k-(1.6*k)*q*q) for q in np.linspace(.1,1,10)]+[(-1.0-5.8*k,-5)],um,-.0015,'umido4') for k in np.linspace(.06,1,14)]
    def anim(f):
        for i,o in enumerate(G): y=7-((f*.42+i*1.1)%7.0); o.matrix_world=Matrix.Translation(v3(0,y,.12))@Matrix.Rotation(math.pi/2,4,'X') if False else Matrix.Translation(v3(.02,y,0)); 
        j=int(sm(fra(f,8,34))*11); [setattr(o,'hide_render',f<8 or i!=j) for i,o in enumerate(W)]; k=int(sm(fra(f,30,74))*13); [setattr(o,'hide_render',f<30 or i!=k) for i,o in enumerate(U)]
    return dict(n=82,anim=anim,camp=8,lastra=48,mobili=G+W+U,mar=.03)
@ripresa
def g04_bordi():
    Z=docciaG(((60,66,120),(0,20,14),42,8,(0,10,6)),('cristallo',)); rg=np.random.default_rng(6); P=[(4+rg.uniform(-3,3),62+rg.uniform(-3,3),52+rg.uniform(-2,2)) for _ in range(30)]; J=GettiD(P,[((p[0]-4)*1.2+rg.uniform(-14,14)-8,-120+rg.uniform(-20,20),-190+rg.uniform(-16,16)) for p in P],[.085]*30,fondo=6.8,n=24,k=6,seme=5,rompi=.85); sp=Spruzzi(56,7,(.05,.14)); ma=cil('doccetta3',[(.001,0),(3.2,0),(3.6,.5),(3.6,1.4),(1.2,2.6),(1.0,9),(.001,9)],mat('cromo_3',c=(.80,.81,.82),m=1.,r=.07)[0],48); ma.matrix_world=Matrix.Translation(v3(4,63,53))@Matrix.Rotation(math.radians(180-58),4,'X'); ma['nome']='doccetta3'
    def anim(f): J.posa(f,1.,da=2); sp.posa(f,(1,7.4,3),1. if f>8 else 0,vita=7.)
    return dict(n=60,anim=anim,camp=8,lastra=64,mobili=[J.o]+sp.o,mar=.03)
