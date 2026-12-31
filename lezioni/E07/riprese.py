
import flusso as FX, importa as IM
exec(compile(open('/home/claude/corso/lezioni/E06/riprese.py').read(),'/home/claude/corso/lezioni/E06/riprese.py','exec'),globals())
def cortile(cam=None,via=(),liquido=True):
    Z=importa('E07',togli=('telo','f.fronte'),nomi={'nm.fogna_a':'tubo_terra'}); luce_stanza('apartment',330,1.0,[('sole',(-13,-16,24),(0,-6,0),(3,3),7200,(1,.95,.86)),('cielo',(10,-14,20),(0,-6,0),(14,14),2300,(.86,.93,1))]); [Z.mostra(i,False) for i in ('f.idro',)+via]
    if not liquido: Z.mostra('f.liquido',False)
    if cam: cam_cm(*cam)
    return Z
def transenna(c=(0,0,78),r=62):
    ro,_=mat('rosso_t',c=(.70,.05,.03),r=.4); bi,n=mat('nastro_t',c=(.88,.88,.86),r=.45); tc=n('ShaderNodeTexCoord'); w=n('ShaderNodeTexWave',{'Vector':tc.outputs['Generated'],'Scale':3.2},wave_type='BANDS',bands_direction='DIAGONAL'); k=n('ShaderNodeValToRGB',{0:w.outputs[0]}); k.color_ramp.interpolation='CONSTANT'; k.color_ramp.elements[0].color=(.88,.88,.86,1); k.color_ramp.elements[1].color=(.70,.05,.03,1); k.color_ramp.elements[1].position=.5; n.su('Base Color',k.outputs[0]); O=[]; Q=[(c[0]+sx*r,c[2]+sz*r) for sx,sz in ((-1,-1),(1,-1),(1,1),(-1,1))]
    for x,z in Q: V,F=tornio([(.001,0),(1.5,0),(1.5,.12),(.22,.35),(.20,8.6),(.24,8.9),(.001,8.95)],32); o=oggetto('paletto',V,F,ro); o.location=v3(x,0,z); O.append(o)
    for a,b in zip(Q,Q[1:]+Q[:1]):
        L=[]; 
        for k in range(17): t=k/16; L.append((a[0]+(b[0]-a[0])*t,80-5*math.sin(math.pi*t),a[1]+(b[1]-a[1])*t))
        V=[v3(x,y+s,z) for x,y,z in L for s in (-3.2,3.2)]; o=oggetto('nastro',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(16)],bi); O.append(o)
    [q.__setitem__('nome','transenna') for q in O]; return O
@ripresa
def e07_doccia():
    Z=doccia(D6_ALTO,flac=False); w,V=acqua_piatto(5.9,acqua(sporca=.62,nome='acqua_sp',tinta=(.33,.27,.17)),190); r=np.hypot(V[:,0],V[:,2]-47); th=np.arctan2(V[:,2]-47,V[:,0]); S=schiuma6(26,9)
    def anim(f):
        t=fra(min(64,max(5,f)),5,64); liv=3.14+2.45*t**.95; sp=(1-sm(fra(f,58,70))); y=liv+sp*min(1,t*3)*(.30+.10*math.sin(f*.8))*np.exp(-(r/3.6)**1.4)+.055*min(1,t*2.5)*np.sin(r*1.15-f*.75+.6*np.sin(th*3))*np.exp(-r/15)*(.35+.65*sp); W=np.stack([V[:,0]*K,-V[:,2]*K,y*K],1); w.data.vertices.foreach_set('co',W.astype(np.float32).ravel()); w.data.update(); w.hide_render=bool(t<=.012)
        for q,x,z in S: d=math.hypot(x,z-47)*(.25+.75*t); a=math.atan2(z-47,x)+f*.010; q.location=v3(d*math.cos(a),liv+.08,47+d*math.sin(a)); q.hide_render=bool(d<5.0 or t<.30 or d>4+40*t)
    return dict(n=76,anim=anim,camp=8,lastra=40,mobili=[w]+[q for q,_,_ in S],bordo=(.0,1,.0,1),mar=.02)
@ripresa
def e07_chiusino():
    Z=cortile(((62,150,236),(4,4,80),36,9,(0,0,82))); fe,_=mat('ferro_g',c=(.34,.34,.35),m=.9,r=.4); H=[]
    for x in (-18,18): L=[v3(x,2.0,78),v3(x,6,78),v3(x,60,78),v3(x,66,78)]; o=tubo(L,.07,14,fe,'gancio'); q=tubo([v3(x-9,66,78),v3(x+9,66,78)],.12,16,fe,'gancio'); [w.__setitem__('nome','ganci') for w in (o,q)]; H+=[o,q]
    g=gruppo(H)
    def anim(f): a=sm(fra(f,3,16)); b=sm(fra(f,18,36)); c=sm(fra(f,36,60)); d=sm(fra(f,60,72)); M=Matrix.Translation((72*c,16*b-15.0*d,0)); Z.metti('f.chiusino',M@Z.MW['f.chiusino']); e=sm(fra(f,75,92)); g.matrix_world=Matrix.Translation(v3(72*c,16*b-15.0*d+88*(1-a)+88*e,0)-v3(0,0,0))
    return dict(n=96,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('f.chiusino')+H,mar=.03)
def apri7(Z): Z.metti('f.chiusino',Matrix.Translation((72,1,0))@Z.MW['f.chiusino'])
@ripresa
def e07_fondo():
    Z=cortile(((26,170,232),(0,-14,80),36,9,(0,-20,78))); apri7(Z); Z.metti('f.liquido',Matrix.Translation((0,47,0))@Z.MW['f.liquido']); torcia_luce((30,120,150),(0,-20,78),160); T=transenna(); return dict(n=1,anim=lambda f:None,camp=12,lastra=60)
@ripresa
def e07_vuoto2():
    Z=cortile(((26,170,232),(0,-14,80),36,9,(0,-40,78)),('f.tappo',),False); apri7(Z); torcia_luce((30,120,150),(0,-50,78),260); T=transenna(); return dict(n=1,anim=lambda f:None,camp=12,lastra=60)
@ripresa
def e07_isp():
    Z=cortile(((-12,88,112),(-57,21,18),40,9,(-60,34,20))); A_,c=attrezzo('pappagallo'); K_=A_.oggetti('a.pappagallo'); W=Z.MW['f.tappo_isp'].copy(); an=acqua(sporca=.70,nome='acqua_n',tinta=(.22,.17,.10)); R_=Cascata((-60,29.4,21.0),r=1.25,y=1.6,v=(0,-12,44),m=an,bocca=(6.2,.9),verso=(1,0,0),seme=3,rompe=.7,sparge=4.); s=secchio('#3d79a8'); s.location=v3(-60,0,31.5); s.rotation_euler=(0,0,.5); V,F=tornio([(.97,0),(.001,0)],48); w=oggetto('fondo_n',V,F,an); w['nome']='acqua'
    def anim(f):
        g=sum(sm(fra(f,a,b)) for a,b in ((13,25),(31,43),(49,60))); r=sum(sm(fra(f,a,b)) for a,b in ((25,31),(43,49))); q=1-sm(fra(f,2,12))+sm(fra(f,61,72)); a=math.radians(-20+50*g-50*r); c.matrix_basis=W0@Matrix.Translation((-60+34*q,34-6*q,20.6+62*q))@Matrix.Rotation(a+math.pi,4,'Z')@Matrix.Rotation(math.radians(90),4,'X'); [setattr(o,'hide_render',bool(f<2.5 or f>72)) for o in K_]; t=50*g/360; Z.metti('f.tappo_isp',Matrix.Translation((0,0,.55*g))@Matrix.Translation((-60,34,0))@Matrix.Rotation(math.radians(50*g),4,'Z')@Matrix.Translation((60,-34,0))@W); R_.posa(f/24,lambda te: (.10+.90*sm(fra(te*24,44,62)))*(te*24>40)); l=1.2+3.2*fra(f,50,80); w.location=v3(-60,l,31.5); k2=.92+.034*l/2.6; w.scale=(k2,k2,1); w.hide_render=bool(f<50)
    return dict(n=80,anim=anim,camp=8,lastra=40,mobili=K_+Z.oggetti('f.tappo_isp')+R_.oggetti+[w],mar=.03)
# ---------- la sezione: casa, pozzetto, strada ----------
LA7=[(-86,90,5.2,5.2),(-86,40,5.2,5.2),(-86,-12,5.2,5.2),(-84.6,-30,5.2,5.2),(-78,-39.5,5.2,5.2),(-66,-43.2,5.2,5.2),(-40,-44.6,5.2,5.2),(-21.5,-45.4,5.2,5.2)]; LB7=[(21.5,-56,5.2,5.2),(60,-57,5.2,5.2),(130,-58.8,5.2,5.2)]
C7=eval(__import__('os').environ.get('CAM7','((118,124,318),(8,-12.5,-14),56,13,(0,-20,0))'))
def lastricato7():
    m,n=mat('pav7',c=(.40,.39,.37),r=.8); g=n('ShaderNodeNewGeometry'); b=n('ShaderNodeTexBrick',{'Vector':g.outputs['Position'],'Color1':(.33,.325,.31,1),'Color2':(.43,.42,.40,1),'Mortar':(.17,.16,.145,1),'Scale':1.,'Mortar Size':.07,'Mortar Smooth':.2,'Bias':.0,'Brick Width':5.0,'Row Height':2.5}); r=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':1.7,'Detail':7.,'Roughness':.62}); q=n('ShaderNodeMapRange',{'Value':r.outputs[0],'From Min':.3,'From Max':.7,'To Min':.74,'To Max':1.18}); h=n('ShaderNodeHueSaturation',{'Color':b.outputs[0],'Value':1.}); n.t.links.new(q.outputs[0],h.inputs['Value']); n.su('Base Color',h.outputs[0]); s=n('ShaderNodeMath',{0:r.outputs[0],1:b.outputs[1]},operation='SUBTRACT'); p=n('ShaderNodeBump',{'Height':s.outputs[0],'Strength':.5,'Distance':.05}); n.su('Normal',p.outputs[0]); return m
def chiusino7(P,aperto,gh):
    c=(0,-1.2,25) if not aperto else (64,1.6,38); o=nm(scatola('chi',tuple(P(*c)),(5.0,5.0,.28),gh,.03),'f.chiusino')
    for k in range(-3,4): q=nm(scatola('chi',tuple(P(c[0]+k*6.6,c[1]+1.6,c[2])),(.30,4.5,.07),gh,.02),'f.chiusino')
    for sz in (-1,1): q=nm(scatola('chi',tuple(P(c[0],c[1]+1.75,c[2]+sz*20.5)),(.62,.30,.08),mat('buco7',c=(.01,.01,.01),r=1.)[0],.02),'f.chiusino')
    for a,b,s in ((-24.4,12.6,(.20,2.62)),(24.4,12.6,(.20,2.62)),(0,25.8,(5.08,.20))): nm(scatola('telaio',tuple(P(a,.1,b)),(*s,.34),gh,.02),'f.pozzetto')
    return o
def sez7(cam=C7,aperto=True):
    from types import SimpleNamespace; S=SimpleNamespace(); luce_stanza('apartment',330,1.0,[('sole',(-16,-26,22),(0,0,0),(5,5),6800,(1,.96,.88)),('cielo',(16,-22,16),(0,0,-1),(14,14),2600,(.88,.94,1))]); ci,_=mat('cielo7',c=(.50,.68,.86),r=1.); nm(scatola('cielo',(0,24,6),(140,.3,90),ci),'cielo'); cam_cm(*cam); P=S.P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); pv,_=mat('pvc_ar',c=(.72,.26,.07),r=.38); pt=tinta_taglio('pvc_ar_t',(.92,.40,.12)); S.a=Canale(P,LA7,170); S.b=Canale(P,LB7,90); S.a.pezzo(pv,pt,.34,nome='tubo_casa',fuori_m=pv); S.b.pezzo(pv,pt,.34,nome='tubo_strada')
    M=MuroT(P,-190,190,-150,110,.12); M.strato(-190,190,-150,-6,(.17,.105,.06),.16,5).sassi(-190,190,-148,-9,(.24,.19,.14),2600,(.4,1.9)).sassi(-190,190,-148,-9,(.12,.075,.04),1500,(.5,2.4)); M.strato(-96,190,-6,-3,(.36,.34,.31),.05).strato(-96,190,-3,0,(.42,.41,.39),.04); M.strato(-112,-96,-70,110,(.44,.42,.38),.05); M.mattoni(-110,-98,-6,110,12,1.,buchi=2); M.strato(-124,-82,-84,-70,(.38,.37,.35),.05); M.strato(-28,28,-69,-3,(.46,.46,.45),.05).sassi(-28,28,-69,-3.5,(.54,.53,.52),260,(.2,.7)); M.togli(S.a.quadri(0,1,.3)+S.b.quadri(0,1,.3)+[np.array([(-23,-64),(23,-64),(23,3),(-23,3)])]); M.zone((-190,190,-150,-6,'terreno'),(-96,190,-6,.2,'cortile'),(-112,-96,-6,110,'muro'),(-112,-96,-70,-6,'fondazione'),(-124,-82,-84,-70,'fondazione'),(-28,28,-69,-3,'f.pozzetto')); M.fine()
    ce,_=mat('cemento7',c=(.40,.40,.39),r=.85); [nm(scatola('cem',tuple(P(*c)),t,ce),'f.pozzetto') for c,t in (((0,-33.5,24.6),(4.9,.3,6.1)),((-23.2,-33.5,12.2),(.04,2.4,6.1)),((23.2,-33.5,12.2),(.04,2.4,6.1)),((0,-64.4,12.2),(4.6,2.4,.08)))]
    pa=lastricato7(); [nm(scatola('pav',tuple(P(*c)),t,pa,.004),'cortile') for c,t in (((-62,-1.5,100.2),(6.8,20.0,.30)),((109,-1.5,100.2),(16.2,20.0,.30)),((0,-1.5,113.6),(5.6,17.54,.30)))]; mu,_=mat('int7',c=(.72,.66,.52),r=.9); nm(scatola('casa',tuple(P(-104,56,100.2)),(1.6,20.0,11.2),mu),'muro'); gh,_=mat('ghisa7',c=(.07,.07,.075),m=.6,r=.55); S.chi=chiusino7(P,aperto,gh)
    S.F=Faccia(P,-95,135,-66,92,.16,acqua_tagliata_l('acqua_vista',1.7,(.17,.165,.125),(.48,.465,.385))); S.mp=acqua_tagliata_l('acqua_vista_d',1.3,(.17,.165,.125),(.48,.465,.385)); dove7(S); return S
def dove7(S):
    from bpy_extras.object_utils import world_to_camera_view as w_; bpy.context.view_layer.update(); C=bpy.context.scene; f=lambda q:(lambda r:(round(r.x,3),round(1-r.y,3)))(w_(C,C.camera,Vector(S.P(*q)))); print('DOVE7',dict(bocca_s=f((-23,0,12)),bocca_d=f((23,0,12)),manovella=f((-27,30,36)),casa=f((-104,60,30)),terra=f((90,-70,0)),cortile=f((110,0,120)),pozzo=f((0,-34,0)),strada=f((110,-58,0)),colonna=f((-86,50,0))))
def zone7(S,F): return F.zona(S.a.quadri(0,1)),F.zona([np.array([(-23,-64),(23,-64),(23,-3),(-23,-3)])]),F.zona(S.b.quadri(0,1))
def pelo_pozzo(S,liv,vecchio=None):
    if vecchio: vecchio.location=(0,0,(liv-vecchio['liv'])*K); return vecchio
    o=oggetto('acqua_pz',[tuple(S.P(*q)) for q in ((-23,liv,0),(23,liv,0),(23,liv,24),(-23,liv,24))],[(0,1,2,3)],S.mp,False); o['nome']='acqua'; o['liv']=liv; return o
def tappo7(S,c,xo,seme=2):
    O=[]; gr,n=mat('grasso7',c=(.62,.55,.38),r=.45,sss=.2)
    for i in range(12): p,t=c.in_(xo+(i-6)*.0085,(2.6*math.sin(i*2.1)),2.2+1.2*math.cos(i*1.7)); g=grumo(.26+.09*(i%3),seme+i*1.7,'f.tappo'); g.location=p; g.hide_render=False; g.rotation_euler=(i,i*.7,i*1.3); O.append(g); g.data.materials[0]=gr if i%2 else melma_mat()
    for i in range(4): p,t=c.in_(xo+(i-2)*.018,1.6*math.cos(i*2.2),1.4); q=carta_bagnata(.30,seme+i,'f.tappo'); q.location=p; q.rotation_euler=(i,i*2,i); O.append(q)
    return O
XB=.20; XA7=.80
@ripresa
def e07_pieno():
    S=sez7(); tappo7(S,S.b,XB); za,zp,zb=zone7(S,S.F); u=S.F.u0+(np.arange(S.F.w)+.5)*S.F.r; zb=np.where(u<S.b.C[S.b.k(XB),0],zb,0).astype(np.uint8); pe=pelo_pozzo(S,-12)
    def anim(f): q=.25*math.sin(f*.3); S.F.mostra(S.F.livello(np.maximum.reduce([za,zp,zb]),-12+q)); pelo_pozzo(S,-12+q,pe)
    return dict(n=40,anim=anim,camp=12,lastra=40,mobili=[S.F.o,pe],mar=.01)
@ripresa
def e07_vuoto():
    S=sez7(); tappo7(S,S.a,XA7); za,zp,zb=zone7(S,S.F); u=S.F.u0+(np.arange(S.F.w)+.5)*S.F.r; za=np.where(u<S.a.C[S.a.k(XA7),0],za,0).astype(np.uint8)
    def anim(f): S.F.mostra(S.F.livello(za,mix(-20,26,sm(fra(f,2,44)))),S.F.livello(zp,-63.0))
    return dict(n=52,anim=anim,camp=12,lastra=40,mobili=[S.F.o],mar=.01)
def campo7(S,u,v,d): d=np.abs(d); return np.maximum.reduce([S.a.campo(u,v,d),S.b.campo(u,v,d),np.minimum.reduce([23-np.abs(u),v+64,20-v,23.5-d])])
L7=132; RO7=26
def acqua_lib7():
    S=sez7(); P=S.P; n=math.ceil(L7/PASSO); a,b=P(-62,-65,24.5),P(128,-4,-5); lo=tuple(min(a[i],b[i]) for i in range(3)); hi=tuple(max(a[i],b[i]) for i in range(3)); fl=FX.Flusso('e07_lib',lo,hi,dx=.125,passi=2*n-1,assesta=4,ss=4,flip=.90,nmax=900000); fl.forma(solido_taglio(P,lambda u,v,d: campo7(S,u,v,d))); fl.riempi(lo,hi,lambda B:(lambda u,v,d:(v<-12)&(u<S.b.C[S.b.k(XB),0]))(*P.dentro(B))); tb=2*RO7/PASSO; q=S.b.C[S.b.k(XB)]; a,b=P(q[0]-5,-70,8),P(q[0]+5,-44,-3); l2=tuple(min(a[i],b[i]) for i in range(3)); h2=tuple(max(a[i],b[i]) for i in range(3)); fl.freno(l2,h2,3000.,-1e6,tb); fl.freno(l2,h2,1.5,tb,1e6); a,b=P(122,-70,8),P(130,-44,-6); fl.buco(tuple(min(a[i],b[i]) for i in range(3)),tuple(max(a[i],b[i]) for i in range(3))); fl.lancia(); za,zp,zb=zone7(S,S.F); os.environ.get('SOLO') or pelli_taglio('e07_lib',S.F,np.maximum.reduce([za,zp,zb]))
P7=100
def acqua_pas7():
    S=sez7(); P=S.P; n=math.ceil(P7/PASSO); a,b=P(-92,-65,24.5),P(128,91,-5); lo=tuple(min(a[i],b[i]) for i in range(3)); hi=tuple(max(a[i],b[i]) for i in range(3)); fl=FX.Flusso('e07_pas',lo,hi,dx=.125,passi=2*n-1,assesta=4,ss=4,flip=.93,nmax=900000); fl.forma(solido_taglio(P,lambda u,v,d: campo7(S,u,v,d))); fl.riempi(lo,hi,lambda B:(lambda u,v,d:(v<-61.4)&(u<24)&(u>-24))(*P.dentro(B))); fl.fonte(tuple(P(-86,87,1.6)),.36,(0,0,-22),da=2*4/PASSO,a=2*70/PASSO,apre=8,agita=.10); a,b=P(122,-70,8),P(130,-44,-6); fl.buco(tuple(min(a[i],b[i]) for i in range(3)),tuple(max(a[i],b[i]) for i in range(3))); fl.lancia(); za,zp,zb=zone7(S,S.F); os.environ.get('SOLO') or pelli_taglio('e07_pas',S.F,np.maximum.reduce([za,zp,zb]))
R_ACQUA={'e07_lib':acqua_lib7,'e07_pas':acqua_pas7}
def strada7(S,x1):
    c=S.b; L=[]; R0=21.
    for k in range(int(4.25*36)): a=math.radians(k*10-100); r=R0-.22*(k//36); L.append((-66+r*math.cos(a),1.9+3.4*(k/36.)*.92,74+r*math.sin(a)))
    a=L[-1]; L=L+[(-50,15,64),(-39,22,50),(-28,25,37),(-18.5,22,24),(-11,12,12)]; n0=len(L); L+=[(-5,3,4),(0,-14,.6),(6,-32,-.2),(12.5,-46.5,-.35),(20,-54.4,-.35)]; from mathutils.geometry import interpolate_bezier as _b
    P_=[Vector(q) for q in L]; f=[S.P(*q) for q in L[:int(4.25*36)]]; W=[Vector(q) for q in L[int(4.25*36)-2:]]; G=[]
    for i in range(1,len(W)-1):
        p0,p1,p2=W[i-1],W[i],W[i+1]; p3=W[min(len(W)-1,i+2)]
        for q in np.linspace(0,1,10,endpoint=False): G.append(.5*((2*p1)+(p2-p0)*q+(2*p0-5*p1+4*p2-p3)*q*q+(3*p1-p0-3*p2+p3)*q**3))
    k0=10*(n0-1-int(4.25*36)+2); A=f[:-1]+[S.P(*q) for q in G]; S.i0_7=len(f)-1+k0; S.man7=len(f)-1+10*3+6; T=A+[S.P(c.C[i,0],c.C[i,1],-.35) for i in range(4,c.k(x1)+1,2)]; l=np.r_[0,np.cumsum([(b-a).length for a,b in zip(T,T[1:])])]; S.x0_7=float(l[min(len(l)-1,S.i0_7)]/l[-1]); S.dir7=(T[S.man7+3]-T[S.man7-3]).normalized(); S.pos7=T[S.man7]; return T
def tamburo7(S):
    from types import SimpleNamespace; ac,_=mat('acciaio_m7',c=(.62,.63,.65),m=1.,r=.24); ro,_=mat('impugn7',c=(.62,.035,.02),r=.38,coat=.25); C=bpy.data.objects.new('manov7',None); bpy.context.scene.collection.objects.link(C)
    V,F=tornio([(.20,-.42),(.36,-.42),(.40,-.36),(.40,.36),(.36,.42),(.20,.42)],36); O=[oggetto('manovella7',V,F,ac)]; O.append(tubo([Vector((.36,0,0)),Vector((.72,0,0))],.10,16,ac,'manovella7'))
    q=scatola('manovella7',(.80,0,0),(.10,.62,.30),ac,.04); O.append(q)
    O.append(tubo(curva([Vector((-.36,0,.0)),Vector((-1.45,0,.0)),Vector((-1.45,0,.95))],.04,.34),.095,18,ac,'manovella7')); V,F=tornio([(0,.0),(.20,.0),(.27,.08),(.29,.45),(.26,.95),(.22,1.30),(.12,1.42),(0,1.44)],32); m=oggetto('manovella7',V,F,ro); m.location=(-1.45,0,.80); O.append(m)
    for o in O: o['nome']='sonda'; o.parent=C
    B=Vector((0,0,1)).rotation_difference(-S.dir7).to_matrix().to_4x4()
    def posa(g,al=0.): C.matrix_world=Matrix.Translation(S.pos7)@B@Matrix.Rotation(math.radians(g+150),4,'Z')
    posa(0); return SimpleNamespace(oggetti=lambda n:O),posa
@ripresa
def e07_sonda():
    S=sez7(); T=tappo7(S,S.b,XB); za,zp,zb=zone7(S,S.F); u=S.F.u0+(np.arange(S.F.w)+.5)*S.F.r; zb=np.where(u<S.b.C[S.b.k(XB),0],zb,0).astype(np.uint8); S.F.mostra(S.F.livello(np.maximum.reduce([za,zp,zb]),-12)); pe=pelo_pozzo(S,-12); M=Molla(strada7(S,XB-.015),r=.17,filo=.05,passo=.13); A_,po=tamburo7(S); S.F.o.hide_render=False
    def anim(f): M.punta(mix(S.x0_7,1.,max(0,min(1,fra(f,8,72))))); po(-max(0,f-8)*13)
    return dict(n=84,anim=anim,camp=8,lastra=36,mobili=A_.oggetti('a.sonda')+[M.o],mar=.02)
@ripresa
def e07_libera():
    S=sez7(); T=tappo7(S,S.b,XB); w=AcquaT('e07_lib',S.F,S.mp); n=math.ceil(L7/PASSO); M0=[o.location.copy() for o in T]; d=S.P.asse(S.P.u); M=Molla(strada7(S,XB-.015),r=.17,filo=.05,passo=.13); A_,po=tamburo7(S); X=[S.b.q[S.b.k(XB)]*0+i*1.4 for i in range(len(T))]
    u=S.F.u0+(np.arange(S.F.w)+.5)*S.F.r; v=S.F.v0+(np.arange(S.F.h)+.5)*S.F.r; za,_,_=zone7(S,S.F); sx=np.where(u<-60,za,0).astype(np.uint8); ip=np.where((u>-18)&(u<10))[0][::8]; il=np.where((u>-60)&(u<-56))[0][::4]; tetto=v[np.where(za[:,il].max(1)>127)[0].max()]
    def liv7(k):
        M=np.load(FX.D+f'e07_lib/p{k:04d}.npz')['M']>127; g=lambda J: float(np.median([v[np.where(M[:,j])[0].max()] if M[:,j].any() else -70. for j in J])); h,l=g(ip),g(il); return h if l>tetto-1.2 else min(h,l)
    def anim(f):
        k=min(round(f/PASSO),n-1); w.posa(k,(S.F.livello(sx,liv7(k)),)); M.punta(mix(1.,S.x0_7,sm(fra(f,6,34)))); po(-min(f,34)*13)
        for i,(o,p) in enumerate(zip(T,M0)): t=max(0,(f-RO7-i*.8)/24); s=62*t*t/(t+.4)*2.0; q=min(1,(S.b.q[S.b.k(XB)]+s)/S.b.q[-1]); c,_=S.b.in_(q,-1.6+.9*math.sin(i*2.),2.0); o.location=p.lerp(c,min(1,t*4)) if t>0 else p; o.hide_render=bool(q>.985); o.rotation_euler=(i+t*3,i*.7+t*5,i)
    return dict(n=L7,anim=anim,camp=10,lastra=36,mobili=lambda f:[w.F.o,w.w.o,M.o]+T+A_.oggetti('a.sonda'),bordo=(.0,1,.0,1),mar=.01)
@ripresa
def e07_passa():
    S=sez7(); w=AcquaT('e07_pas',S.F,S.mp); n=math.ceil(P7/PASSO)
    def anim(f): w.posa(min(round(f/PASSO),n-1))
    return dict(n=P7,anim=anim,camp=10,lastra=36,mobili=[w.F.o,w.w.o],bordo=(.0,1,.0,1),mar=.01)

exec(compile(open('/home/claude/corso/lezioni/E07/gesti7.py').read(),'gesti7.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/E07/nuove18.py').read(),'/home/claude/corso/lezioni/E07/nuove18.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/E07/mani27.py').read(),'/home/claude/corso/lezioni/E07/mani27.py','exec'),globals())
