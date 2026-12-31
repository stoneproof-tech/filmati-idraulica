
exec(compile(open('/home/claude/corso/lezioni/E05/riprese.py').read(),'/home/claude/corso/lezioni/E05/riprese.py','exec'),globals())
LU=[(-26,37.5,1.8,1.8),(-26,33,1.8,1.8),(-26,27,1.8,1.8),(-25.2,22.4,1.8,1.8),(-22,20.0,1.8,1.8),(-18.8,22.4,1.8,1.8),(-18,26.0,1.8,1.8),(-16.6,29.6,1.8,1.8),(-13.0,31.0,1.8,1.8),(-6,30.9,1.8,1.8),(6,30.6,1.8,1.8),(16,30.3,1.8,1.8),(20.2,29.5,2.0,2.0),(23.2,27.2,2.7,2.2),(25.0,25.4,3.4,2.4)]
C8_TUTTO=eval(__import__('os').environ.get('CAM8','((-4,30,150),(-4,25.5,0),64,11,(-4,24,1))')); XC=30.
def colonna8(cam,valvola=False,taglio_valv=False):
    from types import SimpleNamespace; S=SimpleNamespace(); luce_stanza('apartment',330,.95,[('finestra',(-9,-11,15),(0,0,2.4),(7,7),1700,(1,.985,.96)),('riempi',(10,-11,10),(0,0,2.4),(7,7),700,(.97,.98,1))]); m,_=mat('retro_s',c=(.62,.60,.57),r=.85); nm(scatola('retro',(0,5.0,2),(60,.2,40),m),'stanza'); cam_cm(*cam)
    P=S.P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); a,b=pvc_grigio(); S.c=Canale(P,LU,220,ang=[(0,0,0),(.92,0,0),(1,0,1)]); S.col=Canale(P,[(XC,90,5.0,5.0),(XC,-40,5.0,5.0)],60); pv,_=mat('pvc_ar',c=(.72,.26,.07),r=.38); pt=tinta_taglio('pvc_ar_t',(.92,.40,.12)); cr,_=mat('cromo_2',c=(.66,.66,.65),m=.55,r=.42); xm=S.c.dove(0,30.7); xq=1.
    S.c.pezzo(a,b,.22,0,xm+.01,'sifone.corpo',fuori_m=a); S.c.pezzo(a,b,.22,xm,xq,'scarico_lavabo'); Lr=S.col.C; vb=26.0; S.col.pezzo(pv,pt,.32,nome='colonna',lati=(0,0)); [polig(P,Q,pt,-.01,'colonna') for Q in ([(XC+5,-40),(XC+5.32,-40),(XC+5.32,90),(XC+5,90)],[(XC-5.32,-40),(XC-5,-40),(XC-5,21.9),(XC-5.32,21.9)],[(XC-5.32,28.9),(XC-5,28.9),(XC-5,90),(XC-5.32,90)])]
    M=MuroT(P,-64,64,-24,70); M.strato(0,.9,-24,70,(.05,.19,.20),.05).strato(.9,2.4,-24,70,(.60,.57,.52),.04).mattoni(2.4,10.6,-24,70,12.,.9,sfasa=5.).strato(10.6,12.1,-24,70,(.60,.57,.52),.04); M.strato(44,64,-24,70,(.44,.42,.38),.05); M.togli(S.c.quadri(0,1,.21))
    S.val=None
    if valvola: S.sal=Canale(P,[(7.0,31.0,1.8,1.8),(7.0,47.0,1.8,1.8)],30); M.strato(2.4,11.4,46.4,60,(.27,.255,.235),.04); M.togli([np.array([(-.05,46.7),(2.45,46.7),(2.45,54.2),(-.05,54.2)])]); M.togli(S.sal.quadri(0,1,.21)); S.sal.pezzo(a,b,.22,.12,1,'scarico_lavabo')
    M.fine(); ce,_=mat('ceramica_int',c=(.86,.86,.85),r=.10,coat=.5); ct=tinta_taglio('tg_cer',(.36,.50,.66)); giro(P,[(2.35,0),(2.35,-1.15),(6,-1.15),(14,.6),(18,4.6),(19.2,10),(20.6,10),(20.4,9.4),(19.6,3.6),(15,-.6),(6,-2.3),(2.35,-2.3)][:0] or [(2.35,0),(6,.05),(13.5,1.3),(17.4,5.0),(18.2,10.4),(20.4,10.4),(20.2,8.8),(18.8,3.8),(14.4,-.2),(6,-1.3),(2.35,-1.3)],-26,40.6,0,ce,ct,'lavabo',80); giro(P,[(1.8,.3),(3.0,.32),(3.05,.12),(2.1,.0),(2.1,-4.4),(1.8,-4.4)],-26,40.6,0,cr,tinta_taglio('tg_ott',(.80,.58,.20)),'piletta',64)
    S.F=Faccia(P,-30,-9,17,36,.04); S.z=S.F.zona(S.c.quadri(0,S.c.dove(-12,31.0))); S.pe=[None,None]; S.mp=acqua_tagliata_l('acqua_pelo',.8); S.xb=S.c.dove(-22,20.0); livelli8(S,28.9,28.9); return S
def livelli8(S,l,r):
    F=S.F; u=F.u0+(np.arange(F.w)+.5)*F.r; F.mostra(np.where((u<-22)[None,:],F.livello(S.z,l),F.livello(S.z,r))); S.pe[0]=S.c.pelo(l,S.mp,0,S.xb,vecchio=S.pe[0]); S.pe[1]=S.c.pelo(r,S.mp,S.xb,S.c.dove(-12,31),vecchio=S.pe[1])
G8=96
def acqua_col8():
    S=colonna8(C8_TUTTO); P=S.P; n=math.ceil(G8/PASSO); A=(tuple(P(23,-13,5.6)),tuple(P(36.4,96,-1.8))); lo=tuple(min(A[0][i],A[1][i]) for i in range(3)); hi=tuple(max(A[0][i],A[1][i]) for i in range(3)); fl=FX.Flusso('e08_col',lo,hi,dx=.05,passi=2*n-1,assesta=1,ss=5,flip=.93,ade=20.,nmax=900000); fl.forma(solido_taglio(P,lambda u,v,d: S.col.campo(u,v,np.abs(d))))
    fl.fonte(tuple(P(XC-1.5,89.5,1.2)),.30,(1.2,0,-16),da=2*14/PASSO,a=2*46/PASSO,apre=6,agita=.10); a,b=P(20,-14,7),P(40,-9.5,-3); fl.buco(tuple(min(a[i],b[i]) for i in range(3)),tuple(max(a[i],b[i]) for i in range(3))); fl.lancia(); F=Faccia(P,23,37,-14,96,.06); os.environ.get('SOLO') or pelli_taglio('e08_col',F,F.zona(S.col.quadri(0,1)))
R_ACQUA['e08_col']=acqua_col8
def bolla8():
    m,n=mat('bolla8',c=(.86,.95,.98),r=.08,coat=.4); n.su('Emission Color',(.75,.88,.92,1)); n.b.inputs['Emission Strength'].default_value=.35; me=bpy.data.meshes.new('b8'); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new('bolla8',me); o['nome']='bolle'; bpy.context.scene.collection.objects.link(o); o.hide_render=True; return o
@ripresa
def e08_risucchio():
    S=colonna8(C8_TUTTO); w=AcquaT('e08_col',Faccia(S.P,23,37,-14,96,.06)); n=math.ceil(G8/PASSO); rg=np.random.default_rng(4); B=[bolla8() for _ in range(16)]; T=[(rg.uniform(34,64),rg.uniform(.25,.62),rg.uniform(-.9,.9)) for _ in B]; xa,xz=S.c.dove(-24.6,21.2),S.c.dove(-18.2,25.5)
    def anim(f):
        w.posa(min(round(f/PASSO),n-1)); t=sm(fra(f,22,36)); u=sm(fra(f,36,62)); q=.55*math.sin(f*1.3)*max(0,1-abs(f-50)/18); l=28.9-6.4*t-1.3*u+q*.5; r=28.9+1.6*t*(1-u)-6.9*u-q; livelli8(S,l,r)
        for o,(t0,s,l_) in zip(B,T): k=(f-t0)/13; o.hide_render=bool(k<0 or k>1); p,_=S.c.in_(mix(xa,xz,min(1,max(0,k))),l_,-.2); o.location=p; o.scale=(s*K,)*3
    return dict(n=G8,anim=anim,camp=8,lastra=36,mobili=lambda f:[w.F.o,w.w.o,S.F.o]+S.pe+B,bordo=(.18,.95,.0,1),mar=.02)
@ripresa
def e08_dopo():
    S=colonna8(C8_TUTTO); livelli8(S,21.2,21.2); O=Odore(S.P,[(29,14,2.6),(27.5,22,2.0),(22,28,1.4),(10,30.4,1.1),(-6,30.9,1.1),(-14,30.7,1.0),(-17.8,27.0,.9),(-19.6,22.4,.8),(-22,21.55,.35),(-24.6,22.4,.8),(-26,27,1.0),(-26,38,1.0),(-26,46,3.0),(-24,56,5.0)],90,r=(.45,1.05),seme=3)
    def anim(f): O.posa(f,130)
    return dict(n=80,anim=anim,camp=8,lastra=36,mobili=O.oggetti,mar=.02)

def griglia8(S):
    gr,_=mat('griglia8',c=(.84,.84,.83),r=.35); L=[]
    for k in range(9): L.append(scatola('grig',tuple(S.P(-.35,45.3+k*1.08,4.2)),(.10,1.0,.045),gr,.006))
    for v in (44.4,54.8): L.append(scatola('grig',tuple(S.P(-.35,v,4.2)),(.14,1.0,.09),gr,.006))
    for o in L: o['nome']='griglia8'
    return L
AZZ=dict(colore=(.55,.80,.98),nome='aria',forte=.42)
class Valvola8:
    def __init__(s,P,u,v): bi,_=mat('pp_2',c=(.84,.84,.83),r=.35); t=tinta_taglio('tg_val',(.58,.60,.62)); go,_=mat('gomma_2',c=(.03,.03,.032),r=.55); s.P=P; s.u,s.v=u,v; s.O=[giro(P,[(3.3,.6),(3.5,.6),(3.5,4.2),(2.6,5.1),(.001,5.3),(.001,5.1),(2.5,4.9),(3.3,4.1)],u,v,0,bi,t,'valvola',64),giro(P,[(1.8,.0),(2.05,-.0),(2.05,-2.2),(2.3,-2.2),(2.3,2.4),(1.8,2.4)],u,v,0,bi,t,'valvola',64),giro(P,[(2.95,2.1),(3.3,2.1),(3.3,2.4),(2.95,2.4)],u,v,0,bi,t,'valvola',64)]; s.m=giro(P,[(.001,.0),(3.18,.0),(3.18,.2),(.001,.2)],u,v+2.41,0,go,tinta_taglio('tg_gom',TG['gom']),'membrana',64); s.dd=-P.asse(P.d)*.004; s.O0=[Matrix.Translation(s.dd)@o.matrix_world for o in s.O]; s.apri(0)
    def apri(s,a,du=0.,dv=0.): d=s.P.asse(s.P.u)*du*K+s.P.asse(s.P.v)*dv*K; [setattr(o,'matrix_world',Matrix.Translation(d)@M) for o,M in zip(s.O,s.O0)]; s.m.matrix_world=Matrix.Translation(d+s.dd*1.2)@s.P.posa(s.u,s.v+2.41+1.3*a,1.5*a)
    @property
    def tutti(s): return s.O+[s.m]
ARIA8=[(-16,57,2.5),(-6,54,2.0),(1,50.5,1.2),(4.25,47.2,.35),(4.3,49.6,.3),(4.9,50.5,.4),(6.2,50.2,.5),(7,48,1.0),(7,40,1.1),(7,33,1.1),(10,30.6,1.1),(18,30.2,1.1),(26,25,1.8),(30,14,3.0),(30,0,3.5),(30,-12,3.5)]
@ripresa
def e08_valvola():
    S=colonna8(((-2,38,166),(-2,32.5,0),64,11,(-2,30,1)),True); w=AcquaT('e08_col',Faccia(S.P,23,37,-14,96,.06)); n=math.ceil(G8/PASSO); Vv=Valvola8(S.P,7,47); griglia8(S); O=Odore(S.P,ARIA8,90,r=(.35,.80),seme=6,**AZZ)
    def anim(f): w.posa(min(round(f/PASSO),n-1)); a=sm(fra(f,20,28))*(1-sm(fra(f,76,88))); Vv.apri(a*(1+.03*math.sin(f*.30))); O.posa(f,70,1.,a); q=.12*math.sin(f*.9)*a; livelli8(S,28.9-q,28.9+q)
    return dict(n=G8,anim=anim,camp=8,lastra=36,mobili=lambda f:[w.F.o,w.w.o,S.F.o]+S.pe+O.oggetti+Vv.tutti,bordo=(.0,.95,.0,1),mar=.02)
C8_V=((5.5,51,37),(5.5,48.4,0),64,9,(6,48,0))
@ripresa
def e08_dentro():
    S=colonna8(C8_V,True); griglia8(S); Vv=Valvola8(S.P,7,47); D=Odore(S.P,[(7,33,1.1),(7,41,1.1),(7,45.5,1.1),(7,48.9,.9)],40,r=(.20,.42),seme=2); O=Odore(S.P,ARIA8[:11],120,r=(.16,.34),seme=6,**AZZ)
    def anim(f): a=sm(fra(f,34,42)); Vv.apri(a*(1+.03*math.sin(f*.30))); D.posa(f,110,1.,1-sm(fra(f,30,40))); O.posa(f,60,1.,a)
    return dict(n=84,anim=anim,camp=8,lastra=40,mobili=lambda f: D.oggetti+O.oggetti+Vv.tutti,mar=.02)
@ripresa
def e08_monta():
    S=colonna8(((0,42.6,104),(0,39.6,0),62,9,(0,38,0)),True); Vv=Valvola8(S.P,7,47); gr,_=mat('griglia8',c=(.84,.84,.83),r=.35); L=[]
    for k in range(9): o=scatola('grig',tuple(S.P(-.35,45.3+k*1.08,4.2)),(.10,1.0,.045),gr,.006); o['nome']='griglia8'; L.append(o)
    for v in (44.4,54.8): o=scatola('grig',tuple(S.P(-.35,v,4.2)),(.14,1.0,.09),gr,.006); o['nome']='griglia8'; L.append(o)
    S.sal2=[o for o in bpy.data.objects if o.get('nome')=='scarico_lavabo']; bpy.context.view_layer.update(); sal=S.sal2[-1]; M0=sal.matrix_world.copy(); G0=[o.matrix_world.copy() for o in L]; up=S.P.asse(S.P.v); du=S.P.asse(S.P.u)
    def anim(f):
        a=1-sm(fra(f,3,26)); b=1-sm(fra(f,30,54)); c=1-sm(fra(f,60,80)); sal.matrix_world=Matrix.Translation(up*2.4*a)@M0; Vv.apri(0,0,26*b); g1=1-sm(fra(f,58,76)); g2=1-sm(fra(f,75,82)); [setattr(o,'matrix_world',Matrix.Translation(up*1.7*g1-du*.16*g2)@M) for o,M in zip(L,G0)]; [setattr(o,'hide_render',bool(g1>.995)) for o in L]; sal.hide_render=False
    return dict(n=88,anim=anim,camp=8,lastra=40,mobili=lambda f:[sal]+L+Vv.tutti,mar=.03)
@ripresa
def e08_carta():
    Z=bagno_e01(((7,107,55),(.2,72.6,26.2),80,9,(0,72.9,26))); Z.mostra('piletta.capelli',False); m,nd=mat('carta8',c=(.20,.40,.62),r=.93); uv=nd('ShaderNodeTexCoord').outputs['UV']; no=nd('ShaderNodeTexNoise',{'Vector':uv,'Scale':60.,'Detail':8.}); vo=nd('ShaderNodeTexVoronoi',{'Vector':uv,'Scale':15.,'Randomness':0.}); b=nd('ShaderNodeBump',{'Height':no.outputs[0],'Strength':.25,'Distance':.01}); b2=nd('ShaderNodeBump',{'Height':vo.outputs[0],'Normal':b.outputs[0],'Strength':.30,'Distance':.02}); nd.su('Normal',b2.outputs[0])
    n_=110; X=np.linspace(-2.45,2.45,n_); XX,YY=np.meshgrid(X,X); a0=math.radians(17); U=np.c_[XX.ravel()*math.cos(a0)-YY.ravel()*math.sin(a0),XX.ravel()*math.sin(a0)+YY.ravel()*math.cos(a0)]; F=[(j*n_+i,j*n_+i+1,(j+1)*n_+i+1,(j+1)*n_+i) for j in range(n_-1) for i in range(n_-1)]; o=oggetto('foglietto',[(0,0,0)]*len(U),F,m); o['nome']='foglietto'; L=o.data.uv_layers.new(name='UVMap'); I_=np.empty(len(o.data.loops),np.int32); o.data.loops.foreach_get('vertex_index',I_); L.data.foreach_set('uv',(np.c_[XX.ravel(),YY.ravel()][I_]/4.9+.5).ravel())
    mor=lambda x,a,b: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); r=np.hypot(U[:,0],U[:,1]); th=np.arctan2(U[:,1],U[:,0]); an=np.maximum(0,r-2.35)
    su=73.075+.045*np.sin(U[:,0]*1.4+.4)*np.cos(U[:,1]*1.1)+.16*an**1.5
    da=np.abs((th+math.pi/6)%(math.pi/3)-math.pi/6); tasca=mor(r*np.sin(da),.17,.56)*mor(r,.58,.85)*(1-mor(r,1.42,1.69)); giu=np.interp(r,[0,.55,.75,1.70,1.93,1.97,2.33,2.45,2.6,3.6],[72.75,72.75,72.70,72.70,72.72,72.88,73.09,73.11,73.10,73.09])
    for q_ in Z.oggetti('piletta'):
        if q_.name=='piletta.001': q_.hide_render=True
    def anim(f):
        s_=sm(fra(f,18,25)); t=math.sin(f*2.1)*s_*(1-sm(fra(f,46,56))); s_*=1-.22*sm(fra(f,48,60)); h=su*(1-s_)+(giu-(.52+.07*t)*tasca+(.17+.12*t*np.sin(3*th+f*.9))*an)*s_; q=1-.075*s_*mor(r,.2,2.2); o.data.vertices.foreach_set('co',np.stack([U[:,0]*q*K,-(26+U[:,1]*q)*K,h*K],1).astype(np.float32).ravel()); o.data.update()
    return dict(n=66,anim=anim,camp=8,lastra=40,mobili=[o],mar=.04)
@ripresa
def e08_tetto():
    luce_stanza('kloofendal_48d_partly_cloudy_puresky' if False else 'apartment',330,1.0,[('sole',(-10,-14,20),(0,0,2),(3,3),5200,(1,.95,.86)),('cielo',(8,-8,18),(0,0,2),(12,12),1500,(.86,.93,1))]); ci,_=mat('cielo8',c=(.42,.62,.86),r=1.); ci.node_tree.nodes; nm(scatola('cielo',(0,26,6),(120,.3,80),ci),'cielo'); co,n=mat('coppo8',c=(.44,.17,.09),r=.8); tc=n('ShaderNodeTexCoord'); no=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':3.0,'Detail':6.0}); cr=n('ShaderNodeMixRGB' if False else 'ShaderNodeValToRGB',{0:no.outputs[0]}); cr.color_ramp.elements[0].color=(.30,.11,.06,1); cr.color_ramp.elements[1].color=(.56,.26,.14,1); cr.color_ramp.elements[0].position=.35; cr.color_ramp.elements[1].position=.7; n.su('Base Color',cr.outputs[0])
    A=math.radians(20); me=None; k=16; L=4.2; th=np.linspace(-1.25,1.25,k)
    def coppo(x,j,su): 
        V=[]; 
        for a,r0 in ((0,.92),(L,.78)): V+=[(r0*math.sin(t)*(1 if su else 1),a,r0*math.cos(t)*(1 if su else -1)) for t in th]
        F=[(i,i+1,k+i+1,k+i) for i in range(k-1)]; o=oggetto('coppo',V,F,co); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.10; o['nome']='tetto'; y=-8+j*3.3; o.location=(x,y*math.cos(A),y*math.sin(A)+(.42 if su else .95)); o.rotation_euler=(A,0,0); return o
    for j in range(8):
        for i in range(-9,10): coppo(i*1.7,j,True); coppo(i*1.7+.85,j,False)
    pv,_=mat('pvc_ar',c=(.72,.26,.07),r=.38); V,F=tornio([(.52,-3),(.52,3.6),(.49,3.63),(.46,3.6),(.46,-3)],64); t=oggetto('sfiato',V,F,pv); t.location=(0,0,.4); t['nome']='sfiato'; pi,_=mat('piombo8',c=(.22,.23,.24),r=.5,m=.6); V,F=tornio([(.54,1.5),(.62,1.2),(1.2,.55),(1.9,.35)],48); q=oggetto('conversa',V,F,pi); q['nome']='tetto'; q.rotation_euler=(A*.8,0,0)
    ra,_=mat('rami8',c=(.20,.13,.07),r=.9); fo,_=mat('foglie8',c=(.28,.20,.07),r=.8); P=Piano((0,40.5,0),(1,0,0),(0,1,0),(0,0,-1)); rg=np.random.default_rng(5); capelli_(P,(0,1.2,0),(5.4,1.9,5.4),70,3,'nido',.028,ra); capelli_(P,(0,.2,0),(4.2,1.4,4.2),40,8,'nido',.02,fo)
    for i in range(16): a=rg.uniform(0,6.28); r=rg.uniform(1,5); V=[(-.12,0,0),(0,.05,.02),(.13,0,0),(0,-.05,.02)]; o=oggetto('foglia',V,[(0,1,2,3)],fo); o.location=P(r*math.cos(a),2.6+rg.uniform(-.8,.6),r*math.sin(a)); o.rotation_euler=(rg.uniform(-.6,.6),rg.uniform(-.6,.6),a); o.scale=(2.6,2.6,2.6); o['nome']='nido'
    cam_cm((38,92,120),(0,34,0),50,9,(0,38,0)); return dict(n=1,anim=lambda f:None,camp=14,lastra=60)
# ---------- LA COSA VERA, INTERA (regola numero uno): il bagno com'è, prima di diventare trasparente ----------
def bagno8(cam):
    Z=bagno_e01(cam)
    for i in list(Z.P):
        if i.startswith('sifone') or i=='bocca_lavabo': Z.mostra(i,False)
    P=Piano((0,32.2,0),(0,0,-1),(0,1,0),(-1,0,0)); a,_=mat('pvc_bianco8',c=(.80,.80,.78),r=.30,coat=.25); c=Canale(P,LU,260,ang=[(0,0,0),(.92,0,0),(1,0,1)]); c.pezzo(a,a,.22,0,c.dove(3,30.7),'sifone.corpo',fuori_m=a,intero=True)
    def ghiera_(u,v,g,r=2.55,h=2.6):
        n=48; pr=[(2.05,-h/2),(r-.12,-h/2),(r,-h/2+.12),(r,h/2-.12),(r-.12,h/2),(2.05,h/2)]; V=[]; F=[]
        for q,(R,y) in enumerate(pr):
            for k in range(n*2): t=math.pi*k/n; q_=R-(.10 if (k%4 in(2,3) and 1<q<4) else 0); V.append((q_*math.cos(t)*K,q_*math.sin(t)*K,y*K))
        N_=n*2; F=[(q*N_+k,q*N_+(k+1)%N_,((q+1)%6)*N_+(k+1)%N_,((q+1)%6)*N_+k) for q in range(6) for k in range(N_)]; o=oggetto('ghiera8',V,F,a); o['nome']='sifone.corpo'; o.matrix_world=P.posa(u,v,g); return o
    ghiera_(-26,29.6,0); ghiera_(-18.0,26.2,0); ghiera_(-10.5,31.0,90)
    V,F=tornio([(1.95*K,0),(4.1*K,0),(4.2*K,.12*K),(3.9*K,.75*K),(2.6*K,1.25*K),(1.95*K,1.3*K)],72,True); r=oggetto('rosone8',V,F,mat('cromo_r8',c=(.80,.80,.79),m=1.,r=.07)[0]); r['nome']='rosone'; r.matrix_world=P.posa(-.05,30.75,90)
    gr,_=mat('griglia_v8',c=(.84,.84,.82),r=.32,coat=.2); X,Y=37.,94.; L=[scatola('grv',v3(X+dx,Y+dy,.45),(w*K,.9*K,h*K),gr,.008) for dx,dy,w,h in ((0,5.6,12.4,1.2),(0,-5.6,12.4,1.2),(5.6,0,1.2,10.0),(-5.6,0,1.2,10.0))]+[scatola('grv',v3(X,Y-4.4+1.1*k,.42),(10.2*K,.75*K,.16*K),gr,.003,rot=(math.radians(-38),0,0)) for k in range(9)]; bu,_=mat('buio8',c=(.012,.012,.012),r=.9); L.append(scatola('grb',v3(X,Y,.06),(10.4*K,.05*K,10.4*K),bu))
    for o in L: o['nome']='griglia8'
    return Z
@ripresa
def e08_bagno(): bagno8(((98,92,104),(3,71,10),43,10,(0,64,20))); return dict(n=1,anim=lambda f:None,camp=10,lastra=44)
@ripresa
def e08_griglia(): bagno8(((72,104,50),(34,91.5,2),50,9,(37,94,0))); return dict(n=1,anim=lambda f:None,camp=10,lastra=44)
exec(compile(open('/home/claude/corso/lezioni/E08/nuove8.py').read(),'/home/claude/corso/lezioni/E08/nuove8.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/E08/nuove9.py').read(),'/home/claude/corso/lezioni/E08/nuove9.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/E08/nuove18.py').read(),'/home/claude/corso/lezioni/E08/nuove18.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/E08/taglio27.py').read(),'/home/claude/corso/lezioni/E08/taglio27.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/E08/mani27.py').read(),'/home/claude/corso/lezioni/E08/mani27.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/E08/mani27b.py').read(),'/home/claude/corso/lezioni/E08/mani27b.py','exec'),globals())
