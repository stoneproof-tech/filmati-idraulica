
import flusso as FX, importa as IM
def doccia(cam=None,via=(),forza=1.,flac=True):
    Z=importa('E06',togli=('telo','catino','sez','silicone','panno_griglia','tubo_giu')+(() if flac else ('cas',)),nomi={'muro':'piastrelle','muro_lato':'piastrelle','pavimento':'pavimento'}); luce_bagno(forza=forza); [Z.mostra(i,False) for i in via]
    if cam: cam_cm(*cam)
    return Z
D6_ALTO=((16,84,120),(-2,3,45),42,8,(0,5,47)); D6_VICINO=((8,50,84),(0,2,46),52,7,(0,3,47)); D6_TUTTO=((58,150,190),(-3,18,40),34,9,(0,8,46))
def acqua_piatto(liv,m,n=150,r=40.5,cx=0.,cz=47.):
    X=np.linspace(-1,1,n); V=[(cx+r*x,liv,cz+r*z) for z in X for x in X]; F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]; o=oggetto('acqua_p',[v3(*p) for p in V],F,m); o['nome']='acqua'; return o,np.array(V)
def onde_p(o,V,f,liv,R,forte=1.):
    y=np.full(len(V),liv,float)
    for x,z,t0 in R:
        t=(f-t0)%34
        if t<20: d=np.hypot(V[:,0]-x,V[:,2]-z); y+=forte*.16*np.exp(-t/7)*np.sin((d-t*.95)*2.3)*np.exp(-((d-t*.95)/1.5)**2)
    W=np.stack([V[:,0]*K,-V[:,2]*K,y*K],1); o.data.vertices.foreach_set('co',W.astype(np.float32).ravel()); o.data.update()
def schiuma6(n=120,seme=4):
    rg=np.random.default_rng(seme); m,_=mat('schiuma_l',c=(.93,.93,.91),r=.3,sss=.3); me=bpy.data.meshes.new('bl'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=12,v_segments=8,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); O=[]; G=[(rg.uniform(-26,26),47+rg.uniform(-26,26)) for _ in range(7)]
    for i in range(n): g=G[i%7]; r=abs(rg.normal())*.022+.010; o=bpy.data.objects.new('schiuma',me); o.scale=(r,r,r*.7); o['nome']='schiuma'; bpy.context.scene.collection.objects.link(o); O.append((o,g[0]+rg.normal()*3.2,g[1]+rg.normal()*3.2))
    return O
@ripresa
def e06_allaga():
    Z=doccia(D6_TUTTO); w,V=acqua_piatto(5.9,acqua(sporca=.30,nome='acqua_6',tinta=(.46,.47,.43))); rg=np.random.default_rng(5); R=[(rg.uniform(-14,18),rg.uniform(26,64),rg.uniform(0,34)) for _ in range(40)]; S=schiuma6(); G=[goccia_mesh() for _ in range(54)]; D=[(rg.uniform(-12,16),rg.uniform(24,62),rg.uniform(0,9)) for _ in G]
    for q,x,z in S: q.location=v3(x,6.0,z)
    def anim(f):
        onde_p(w,V,f,5.9,R)
        for o,(x,z,t0) in zip(G,D): t=(f+t0)%9; y=190-22*t; o.location=v3(22+(x-22)*(190-y)/184,y,19+(z-19)*(190-y)/184); o.scale=(.012,.012,.10); o.hide_render=y<8
    return dict(n=62,anim=anim,camp=8,lastra=40,mobili=[w]+G,bordo=(.1,.9,.0,1),mar=.02)
@ripresa
def e06_flaconi():
    Z=doccia(((40,96,150),(-14,12,24),42,8,(-16,12,18))); O=[('cas.flacone1',(-50,0,46)),('cas.flacone2',(-56,0,50)),('cas.flacone3',(-44,0,40)),('cas.spugna',(-60,0,56))]
    def anim(f):
        for k,(i,d) in enumerate(O): t=sm(fra(f,3+k*17,21+k*17)); Z.muovi(i,su=(d[0]*t,16*math.sin(math.pi*t),d[2]*t))
    return dict(n=76,anim=anim,camp=8,lastra=40,mobili=Z.oggetti(*[i for i,_ in O]),mar=.04)
def panno6(p,rot=0.,d=(5.8,5.2,.9),c=(.10,.26,.50),nome='panno6'):
    m,n=mat(nome,c=c,r=.95,spec=.15); tc=n('ShaderNodeTexCoord'); q=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':60.,'Detail':2.}); b=n('ShaderNodeBump',{'Height':q.outputs[0],'Strength':.35,'Distance':.01}); n.su('Normal',b.outputs[0]); L=[]
    for k in range(4):
        X=np.linspace(-.5,.5,34); Y=np.linspace(-.5,.5,26); rg=np.random.default_rng(k); a=rg.uniform(0,6,4); z0=d[2]*(k+.5)/4; V=[]
        for s_ in (1,-1):
            for y in Y:
                for x in X: e=max(abs(x),abs(y))*2; V.append((x*d[0]*(1+.02*math.sin(y*6+a[0]))*K,y*d[1]*(1+.02*math.sin(x*7+a[1]))*K,(z0+s_*d[2]/8*(1-max(0,(e-.86)/.14)**2*.98)+.06*math.sin(x*5+a[2])*math.cos(y*4+a[3]))*K))
        F=[(j*34+i,j*34+i+1,(j+1)*34+i+1,(j+1)*34+i) for j in range(25) for i in range(33)]; F+=[tuple(q+34*26 for q in reversed(f)) for f in F]; o=oggetto(nome,V,F,m); o['nome']=nome; o.location=v3(*p); o.rotation_euler=(0,0,math.radians(rot)+rg.normal()*.02); L.append(o)
    return L
def sacco6(x,y,z,r=9.5,h=16.,nome='sacco6'):
    m,n=mat(nome,c=(.36,.40,.44),r=.30,spec=.5,sss=.12); tc=n('ShaderNodeTexCoord'); b1=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':4.0,'Detail':3.}); b=n('ShaderNodeBump',{'Height':b1.outputs[0],'Strength':.22,'Distance':.05}); n.su('Normal',b.outputs[0]); nu,nv=260,60; V=[]; rg=np.random.default_rng(5); fa=rg.uniform(0,6.28,8); fr=[5,8,13,19,27,34,43,52]; am=[.050,.040,.034,.026,.020,.014,.010,.007]
    for j in range(nv):
        t=j/(nv-1); u=min(1,t/.86); q0=r*(1.12-.10*u+.10*math.sin(u*2.6)); y_=h*u; v=max(0,(t-.86)/.14)
        if v: q0+=1.7*math.sin(v*math.pi*.62); y_=h+.55*math.sin(v*math.pi)-2.6*v*v
        for i in range(nu):
            a=2*math.pi*i/nu; k=sum(A*math.sin(f_*a+p_+(1.6 if f_<20 else .5)*math.sin(u*2.2+p_)) for A,f_,p_ in zip(am,fr,fa)); q=q0*(1+k*(.30+.85*u)*(1-.35*v)); V.append((q*math.cos(a)*K,q*.92*math.sin(a)*K,(y_+(.55*math.sin(a*3+1)+.30*math.sin(a*8+2))*u)*K))
    F=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv-1) for i in range(nu)]+[tuple(range(nu-1,-1,-1))]; o=oggetto(nome,V,F,m); o.location=v3(x,y,z); o['nome']=nome; so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.012; return o
@ripresa
def e06_griglia():
    Z=doccia(D6_VICINO,flac=False); Z.mostra('pil.capelli',True); P=Piano((0,2.6,47),(1,0,0),(0,1,0),(0,0,-1)); capelli_(P,(0,0,0),(3.6,.8,3.6),50,3,'pil.capelli',.006); A_,c=attrezzo('cacciavite_taglio'); panno6((9.3,3.62,51.4),12); E_=Esce((5.6,4.2,50.6),(1,-.35),3); D=via_q((0,8,48),(-1,.7),8)
    def anim(f):
        a=sm(fra(f,2,12)); b=sm(fra(f,14,24)); d=sm(fra(f,26,54)); q=1-a+sm(fra(f,24,34)); c.matrix_basis=W0@Matrix.Translation(Vector((5.6,4.2,50.6))+E_(q))@Matrix.Rotation(math.radians(-38+16*b),4,'Z')@Matrix.Rotation(math.radians(30),4,'X'); M=Matrix.Translation((D[0]*d,4*math.sin(math.pi*.5*d)+D[1]*d,D[2]*d))@Matrix.Translation((-5.9,3.6,47))@Matrix.Rotation(math.radians(13*b*(1-d)+22*d*(1-d)*2),4,'Z')@Matrix.Translation((5.9,-3.6,-47)); Z.metti('pil.griglia',M@Z.MW['pil.griglia'])
    return dict(n=60,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.cacciavite_taglio')+Z.oggetti('pil.griglia'),mar=.03)
@ripresa
def e06_capelli():
    Z=doccia(D6_VICINO,('pil.griglia','pil.capelli'),flac=False); P=Piano((0,2.6,47),(1,0,0),(0,1,0),(0,0,-1)); O=capelli_(P,(0,0,0),(3.4,1.0,3.4),70,3,'pil.capelli',.006); 
    for i in range(6): g=grumo(.09+.02*(i%3),i*1.7,'pil.capelli'); g.location=v3(2.0*math.cos(i*1.05),2.2,47+2.0*math.sin(i*1.05)); g.hide_render=False; O.append(g)
    e=gruppo(O); A_,c=attrezzo('pinza_becchi'); D=via_q((0,2.8,47),(.12,1),13)
    def anim(f): g=sm(fra(f,2,16)); s=sm(fra(f,20,56)); q=1-g+s; c.matrix_basis=W0@Matrix.Translation((.2+D[0]*q,2.8+D[1]*q,47+D[2]*q))@Matrix.Rotation(math.radians(18),4,'X')@Matrix.Rotation(math.radians(-12),4,'Z'); e.matrix_world=Matrix.Translation(v3(D[0]*s,D[1]*s,D[2]*s)-v3(0,0,0))@Matrix.Translation(v3(0,2.6,47))@Matrix.Diagonal((1-.45*s,1-.45*s,1+1.5*s,1))@Matrix.Translation(-v3(0,2.6,47))
    return dict(n=62,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.pinza_becchi')+O,mar=.03)
@ripresa
def e06_sacco():
    Z=doccia(((-6,60,112),(-12.5,16,56),46,8,(-15,20,58)),('pil.griglia','pil.capelli'),flac=False); sacco6(-16,3.62,58); P=Piano((0,2.6,47),(1,0,0),(0,1,0),(0,0,-1)); O=capelli_(P,(0,0,0),(3.0,1.0,3.0),70,3,'capelli6',.006)
    for i in range(6): g=grumo(.09+.02*(i%3),i*1.7,'capelli6'); g.location=v3(1.6*math.cos(i*1.05),2.2,47+1.6*math.sin(i*1.05)); g.hide_render=False; O.append(g)
    e=gruppo(O); A_,c=attrezzo('pinza_becchi'); T0=(-16,26,58); D=via_q(T0,(.35,1),13)
    def anim(f):
        g=sm(fra(f,0,20)); s=sm(fra(f,36,52)); q=1-g+s; t=max(0,f-28)/24.; y=max(8.5,T0[1]-490*t*t*.8); c.matrix_basis=W0@Matrix.Translation((T0[0]+.2+D[0]*q,T0[1]+D[1]*q,T0[2]+D[2]*q))@Matrix.Rotation(math.radians(18),4,'X')@Matrix.Rotation(math.radians(-12),4,'Z')
        k=1-g if f<28 else 0; e.matrix_world=Matrix.Translation(v3(T0[0]+D[0]*k,y+D[1]*k,T0[2]+D[2]*k))@Matrix.Diagonal((.62,.62,1.35 if f<28 else 1.,1))@Matrix.Translation(-v3(0,2.6,47))
    return dict(n=58,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.pinza_becchi')+O,fuori_no=('capelli6',),mar=.03)
@ripresa
def e06_rimetti():
    Z=doccia(D6_VICINO,('pil.capelli',),flac=False)
    def anim(f): a=1-sm(fra(f,4,34)); al=math.sin(math.pi*min(1,max(0,fra(f,4,34))))*4.2+.55*(1 if a>.02 else a/.02); Z.metti('pil.griglia',Matrix.Translation((-13.2*a,al,2.0*a))@Matrix.Translation((0,3.6,47))@Matrix.Rotation(math.radians(-9*math.sin(math.pi*a)),4,'Z')@Matrix.Rotation(math.radians(35*a),4,'Y')@Matrix.Translation((0,-3.6,-47))@Z.MW['pil.griglia'])
    return dict(n=48,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('pil.griglia'),mar=.03)
@ripresa
def e06_bicchiere():
    Z=doccia(D6_VICINO,('pil.griglia','pil.capelli'),flac=False); D=via_q((0,9,47),(.55,1),8)
    def anim(f): g=sm(fra(f,3,16)); s=sm(fra(f,18,52)); a_=min(1,s*2.4); b_=max(0,(s-.25)/.75); Z.metti('pil.bicchiere',Matrix.Translation((D[0]*b_,9*a_+D[1]*b_,D[2]*b_))@Matrix.Translation((0,0,47))@Matrix.Rotation(math.radians(46*g),4,'Y')@Matrix.Rotation(math.radians(-24*s*s),4,'Z')@Matrix.Translation((0,0,-47))@Z.MW['pil.bicchiere'])
    return dict(n=58,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('pil.bicchiere'),mar=.03)
@ripresa
def e06_scovolo():
    Z=doccia(D6_VICINO,('pil.griglia','pil.capelli','pil.bicchiere'),flac=False); A_,c=attrezzo('scovolino'); D=via_q((0,-3.2,47),(.25,1),4)
    def anim(f): e=sm(fra(f,2,12)); u=sm(fra(f,54,64)); q=1-e+u; a=f*.42; r=2.3*e*(1-u); c.matrix_basis=W0@Matrix.Translation((r*math.cos(a)+D[0]*q,-3.2+1.5*math.sin(f*.7)+D[1]*q,47+r*math.sin(a)+D[2]*q))@Matrix.Rotation(math.radians(12),4,'X')@Matrix.Rotation(f*.5,4,'Y')
    return dict(n=68,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.scovolino'),mar=.03)
@ripresa
def e06_scende():
    Z=doccia(D6_ALTO,flac=False); w,V=acqua_piatto(5.9,acqua(sporca=.22,nome='acqua_6',tinta=(.46,.47,.43)),190); r=np.hypot(V[:,0],V[:,2]-47); th=np.arctan2(V[:,2]-47,V[:,0]); S=schiuma6(40)
    def anim(f):
        t=fra(min(66,max(4,f)),4,66); liv=5.95-1.75*t; y=liv-.9*np.exp(-(r/3.4)**1.3)*(.35+.65*min(1,t*5))-.06*np.sin(th*2-f*.9+r*.8)*np.exp(-r/9); W=np.stack([V[:,0]*K,-V[:,2]*K,y*K],1); w.data.vertices.foreach_set('co',W.astype(np.float32).ravel()); w.data.update(); w.hide_render=bool(t>.985)
        for q,x,z in S: d=math.hypot(x,z-47)*(1-.72*t); a=math.atan2(z-47,x)+f*.05*(8/(d+3)); q.location=v3(d*math.cos(a),liv+.08,47+d*math.sin(a)); q.hide_render=bool(d<5.6 or t>.93)
    return dict(n=74,anim=anim,camp=8,lastra=40,mobili=[w]+[q for q,_,_ in S],bordo=(.0,1,.0,1),mar=.02)
def banco6(cam):
    luce_stanza('apartment',330,.75,[('finestra',(-9,-5,11),(0,0,.6),(6,6),1300,(1,.985,.96)),('riempi',(9,-9,8),(0,0,.6),(6,6),380,(.97,.98,1)),('dietro',(0,9,7),(0,0,.6),(8,2),420,(1,.97,.93))]); m,_=mat('panno_b',c=(.16,.20,.24),r=.95); tc=_('ShaderNodeTexCoord'); t=_('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':60.0,'Detail':3.0}); b=_('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.35,'Distance':.02}); _.su('Normal',b.outputs[0]); o=scatola('panno_banco',v3(0,-.5,0),(12,10,.1),m,.02); o['nome']='panno'; cam_cm(*cam)
@ripresa
def e06_grasso():
    banco6(((12,17,26),(0,2.6,0),58,7,(0,3.4,1))); Z=importa('E06',solo=('pil.bicchiere',)); Z.libera('pil.bicchiere'); Z.metti('pil.bicchiere',Matrix.Translation((0,3.0,-47))@Z.MW['pil.bicchiere']); gr,_=mat('grasso6',c=(.86,.86,.80),r=.14,sss=.3,coat=.6); bpy.context.view_layer.update(); go=[o for o in Z.oggetti('pil.bicchiere') if o.type=='MESH' and any(x.material and 'gomma' in x.material.name for x in o.material_slots)][0]; W=np.array([tuple(go.matrix_world@v.co) for v in go.data.vertices])/K; y0=float(W[:,2].mean()); r0=float(np.hypot(W[:,0],W[:,1]).max()); y0=y0 if len(go.material_slots)==1 else 4.0; N_=56; A0=.2; G=[]
    for i in range(N_): a=A0+2*math.pi*np.linspace(i/N_,(i+1.3)/N_,5); o=tubo([v3((r0-.10)*math.cos(x),y0,(r0-.10)*math.sin(x)) for x in a],.021,10,gr,'grasso_s'); o['nome']='grasso_s'; G.append(o)
    A_,c=attrezzo('pennello')
    def anim(f): t=fra(min(58,max(8,f)),8,58); [setattr(o,'hide_render',bool(i/N_>t-.01)) for i,o in enumerate(G)]; a=A0+2*math.pi*t; q=1-sm(fra(f,1,8))+sm(fra(f,59,70)); c.matrix_basis=W0@Matrix.Translation(((r0+.1)*math.cos(a)+8*q,y0+.15+8*q,(r0+.1)*math.sin(a)+6*q))@Matrix.Rotation(-a+math.pi/2,4,'Y')@Matrix.Rotation(math.radians(48),4,'X')
    return dict(n=72,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.pennello')+G,mar=.03)
# ---------- la piletta tagliata a metà ----------
RB=5.0; UO=2.9
def sez6(cam,bicch=0.,capelli=False):
    from types import SimpleNamespace; S=SimpleNamespace(); luce_stanza('apartment',330,.95,[('finestra',(-9,-9,14),(0,0,.0),(6,6),1300,(1,.985,.96)),('riempi',(9,-9,8),(0,0,.0),(6,6),500,(.97,.98,1))]); m,_=mat('retro_s',c=(.62,.60,.57),r=.85); nm(scatola('retro',(0,3.6,1),(40,.2,30),m),'stanza'); cam_cm(*cam)
    P=S.P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); ce,_=mat('ceramica_int',c=(.86,.86,.85),r=.10,coat=.5); a,b=pvc_grigio(); bi,_=mat('pp_2',c=(.84,.84,.83),r=.35); cr,_=mat('cromo_f',c=(.80,.81,.82),m=1.,r=.12); T=tinta_taglio
    M=MuroT(P,-34,34,-22,1.4,.04); M.strato(-34,34,-22,-1.1,(.44,.42,.38),.05).sassi(-34,34,-22,-1.3,(.50,.48,.44),700,(.08,.3)); M.togli([np.array([(-5.55,-8.9),(5.55,-8.9),(5.55,-5.0),(34,-5.35),(34,-.7),(5.55,-.75),(5.55,-.4),(-5.55,-.4)])]); M.fine()
    giro(P,[(4.7,0),(9,.12),(20,.5),(31,1.0),(31,0.),(20,-.6),(9,-1.1),(4.7,-1.1)],0,0,0,ce,T('tg_cer',(.36,.50,.66)),'piatto',80)
    giro(P,[(4.7,.02),(5.5,.02),(5.5,-1.0),(5.3,-1.1),(5.3,-8.5),(.001,-8.5),(.001,-8.2),(5.0,-8.2),(5.0,-1.3),(4.7,-1.2)],0,0,0,a,b,'pil.corpo',72); S.usc=Canale(P,[(4.9,-UO,1.75,1.75),(12,-UO-.15,1.75,1.75),(34,-UO-.7,1.75,1.75)],60); S.usc.pezzo(a,b,.22,nome='pil.corpo')
    S.bic=None
    if bicch is not None:
        S.bic=[giro(P,[(3.1,-.75),(4.35,-.75),(4.35,-1.15),(3.55,-1.25),(3.55,-6.6),(3.1,-6.6)],0,bicch,0,bi,T('tg_bic',(.72,.70,.62)),'pil.bicchiere',72),giro(P,[(4.32,-.80),(4.68,-.85),(4.68,-1.08),(4.32,-1.13)],0,bicch,0,mat('gomma_2',c=(.03,.03,.032),r=.55)[0],T('gomma_viva_t',(.62,.13,.07)),'oring6',72)]
    S.gri=giro(P,[(0,.22),(5.6,.22),(5.7,.12),(5.6,.02),(0,.02)],0,.0,0,cr,T('tg_cro',(.62,.64,.66)),'pil.griglia',72); V=[]
    if capelli:
        O=capelli_(P,(0,-1.6,1.2),(2.6,1.0,1.2),60,3,'pil.capelli',.008); 
        for i in range(8): g=grumo(.085+.02*(i%3),i*1.7,'pil.capelli'); g.location=P(-2.4+.7*i,-1.7-.3*math.sin(i*2.),.5+.2*(i%2)); g.hide_render=False; O.append(g)
    return S
C6=((3,3.4,44),(3,-2.6,0),66,9,(3,-3,1))
def zona6(F,dentro=True): return F.zona([np.array([(-4.98,-8.18),(4.98,-8.18),(4.98,-UO-1.75),(34,-UO-2.45),(34,-UO+1.05),(4.98,-UO+1.75),(4.98,-1.3),(-4.98,-1.3)]),np.array([(-4.65,-1.35),(4.65,-1.35),(4.65,.05),(-4.65,.05)]),np.array([(-4.65,-.02),(-9,.12),(-20,.5),(-31,1.0),(-31,7),(31,7),(31,1.0),(20,.5),(9,.12),(4.65,-.02)])])
def buco6(m,F,b=0.): t=F.zona([np.array([(s*3.1,-.75+b),(s*4.68,-.75+b),(s*4.68,-1.25+b),(s*3.55,-1.25+b),(s*3.55,-6.6+b),(s*3.1,-6.6+b)]) for s in (1,-1)]); return np.where(t>127,0,m).astype(np.uint8)
@ripresa
def e06_tappo():
    S=sez6(C6,0.,True); F=Faccia(S.P,-31,34,-9,6,.04); m=buco6(zona6(F),F); u=F.u0+(np.arange(F.w)+.5)*F.r; v=F.v0+(np.arange(F.h)+.5)*F.r; giu=np.where((v<-.0)[:,None]&~((v>-6.7)[:,None]&(np.abs(u)<3.1)[None,:]),m,0).astype(np.uint8); su=np.where(((v>=-.0)[:,None])|((np.abs(u)<3.1)[None,:]),m,0).astype(np.uint8); pe,Vp=acqua_sez6(S)
    def anim(f): q=1.95+.10*np.sin(np.linspace(0,9,40)+f*.25); F.mostra(F.livello(giu,-UO-1.62),F.livello(su,0,list(q))); onda6(pe,Vp,1.95,f)
    return dict(n=48,anim=anim,camp=8,lastra=40,mobili=[F.o,pe],mar=.02)
def acqua_sez6(S,n=60):
    X=np.linspace(-31,31,n*2); D=np.linspace(0,30,n); V=np.array([(x,0,d) for d in D for x in X]); w=2*n; F=[(j*w+i,j*w+i+1,(j+1)*w+i+1,(j+1)*w+i) for j in range(n-1) for i in range(w-1)]; o=oggetto('acqua_ps',[(0,0,0)]*len(V),F,acqua_tagliata_l('acqua_pelo',.8)); o['nome']='acqua'; return o,V
def onda6(o,V,liv,f): W=S6P.molti(V[:,0],liv+.10*np.sin((V[:,0]+31)/62*9+f*.25)+.05*np.sin(V[:,2]*.6-f*.3),V[:,2]); o.data.vertices.foreach_set('co',W.astype(np.float32).ravel()); o.data.update()
S6P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); P6=92
def campo6(u,v,d,bicch=True):
    d=np.abs(d); r=np.hypot(u,d); q=np.minimum.reduce([5.0-r,v+8.2,-1.25-v]); a=np.minimum.reduce([4.65-r,v+1.4,.6-v]); t=np.interp(np.abs(u),[0,4.7,9,20,31],[-.02,0,.12,.5,1.0]); s=np.minimum.reduce([v-np.interp(r,[0,4.7,9,20,31],[-1,-.0,.12,.5,1.0]),30.-r]); s=np.where(r<4.65,np.minimum(v+.3,4.65-r+1),s); k=np.minimum(1.75-np.hypot(v+UO+(u-4.9)*.024,d),u-3.0); f=np.maximum.reduce([q,a,s,k])
    if bicch: w=np.minimum.reduce([r-3.08,3.60-r,v+6.6,-.72-v]); g=np.minimum.reduce([r-3.08,4.8-r,v+1.28,-.72-v]); f=np.minimum(f,-np.maximum(w,g))
    return f
def acqua_passa6():
    P=S6P; n=math.ceil(P6/PASSO); a,b=P(-13,-8.8,8.5),P(24,5.4,-1.5); lo=tuple(min(a[i],b[i]) for i in range(3)); hi=tuple(max(a[i],b[i]) for i in range(3)); fl=FX.Flusso('e06_passa',lo,hi,dx=.036,passi=2*n-1,assesta=6,ss=5,flip=.88,ade=60.,nmax=900000); fl.forma(solido_taglio(P,lambda u,v,d: campo6(u,v,d)))
    fl.riempi(lo,hi,lambda B:(lambda u,v,d:(v<-UO-1.68)&(u<8))(*P.dentro(B))); 
    for x,dd in ((-3.6,1.4),(-1.2,2.4),(1.4,1.2),(3.2,2.6)): fl.fonte(tuple(P(x,4.6,dd)),.075,(0,0,-7.5),da=8,a=2*62/PASSO,apre=8,agita=.04)
    a,b=P(21.8,-9,3),P(25,2,-3); fl.buco(tuple(min(a[i],b[i]) for i in range(3)),tuple(max(a[i],b[i]) for i in range(3))); fl.lancia(); F=Faccia(P,-13,24,-9,6,.04); os.environ.get('SOLO') or pelli_taglio('e06_passa',F,buco6(zona6(F),F))
R_ACQUA={'e06_passa':acqua_passa6}
@ripresa
def e06_passa():
    S=sez6(C6,0.); S.gri.hide_render=True; w=AcquaT('e06_passa',Faccia(S.P,-13,24,-9,6,.04)); n=math.ceil(P6/PASSO)
    def anim(f): w.posa(min(round(f/PASSO),n-1))
    return dict(n=P6,anim=anim,camp=8,lastra=40,mobili=[w.F.o,w.w.o],bordo=(.05,.98,.0,1),mar=.02)
VO6=[(30,-3.5,1.0),(16,-3.0,1.0),(7,-2.8,1.0),(4.3,-2.6,.6),(4.25,-1.8,.3)]
@ripresa
def e06_ferma():
    S=sez6(C6,0.); F=Faccia(S.P,-31,34,-9,6,.04); m=buco6(zona6(F),F); F.mostra(F.livello(m,-UO-1.62)); O=Odore(S.P,VO6+[(4.25,-1.5,.3)],40,r=(.22,.50),seme=3); O2=Odore(S.P,[(30,-3.5,1.0),(12,-3.0,1.0),(5.0,-2.9,.9),(4.3,-3.4,.4),(4.25,-4.3,.2)],30,r=(.18,.42),seme=8)
    def anim(f): O.posa(f,120,.93); O2.posa(f,120,.93)
    return dict(n=60,anim=anim,camp=8,lastra=40,mobili=O.oggetti+O2.oggetti,mar=.02)
@ripresa
def e06_senza():
    S=sez6(C6,None); F=Faccia(S.P,-31,34,-9,6,.04); m=zona6(F); F.mostra(F.livello(m,-UO-1.62)); O=Odore(S.P,[(30,-3.5,1.0),(16,-3.0,1.0),(7,-2.7,1.0),(3.0,-2.2,1.2),(.5,-.8,1.8),(-.5,1.2,2.6),(-1,4,3.6),(-2,8,5.0)],80,r=(.26,.60),seme=3)
    def anim(f): O.posa(f,110)
    return dict(n=64,anim=anim,camp=8,lastra=40,mobili=O.oggetti,mar=.02)
