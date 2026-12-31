


YDEN,GIOCO=45.6,2.4
CW_DEN=eval(_ev1('CAMD','((100.5,65.0,65.9),(85,49.3,8),68,10,(85,47,10))'))
def _sagoma9(nome,P,w,m,s=1,sm=.07,x0=85.,z0=8.):
    n=len(P); V=[tuple(v3(x0+s*r,y,z0+s*z)) for z in (-w,w) for r,y in P]; o=oggetto(nome,V,[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],m,False); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmesh.ops.bevel(bm,geom=[e for e in bm.edges if e.calc_face_angle(0)>.5],offset=sm*K,segments=3,affect='EDGES',profile=.5,clamp_overlap=True); bm.to_mesh(o.data); bm.free(); o['nome']='sede'; return o
def base_vera(Z):
    m=mat('base_grigia',c=(.135,.150,.165),r=.45)[0]; [bpy.data.objects.remove(o) for o in Z.O['wc.base_campana']]; Z.O['wc.base_campana']=[]; b=YDEN+GIOCO
    O=[torn_s('base_v',[(2.85,42.28),(4.15,42.28),(4.15,42.54),(4.08,42.62),(3.68,42.62),(3.60,42.74),(3.53,42.79),(3.03,42.79),(2.95,42.74),(2.85,42.60)],m,(85,0,8),n=96)]
    for s in (1,-1):
        O.append(_sagoma9('gancio_b',[(3.95,42.28),(5.27,42.28),(5.27,b+.40),(5.09,b+.60),(4.02,b+.55),(3.74,b+.38),(3.74,b),(4.68,b),(4.68,42.70),(3.95,42.70)],.8,m,s))
        O.append(_sagoma9('gancio_n',[(5.20,42.28),(6.15,42.28),(6.05,42.74),(5.42,47.2),(5.20,47.4)],.17,m,s,.05))
    _attacca(Z,'wc.base_campana',O,'sede'); return O
def vite_vera(Z,passo=.6,princ=2):
    o=Z.O['wc.vite_livello'][0]; m=o.material_slots[0].material; n=40; Y=np.arange(61.5,71.51,.05); V=[]
    for y in Y:
        for k in range(n): a=2*math.pi*k/n; t=(y/passo-princ*a/(2*math.pi))%1.; h=min(1.,max(0.,1.7-abs(t-.5)*5.2)); r=.215+.095*h; V.append((74.2*K+r*K*math.cos(a),-8*K+r*K*math.sin(a),y*K))
    F=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(Y)-1) for k in range(n)]; v=oggetto('vite_f',V,F,m); o.hide_render=True; o['nome']='x_'; Z.O['wc.vite_livello'].remove(o); _attacca(Z,'wc.vite_livello',[v],'vite_livello')
_bagno_wc9=bagno_wc
def bagno_wc(cam=None,coperchio=True,pulsante=True,taglio=None,**k):
    Z,S=_bagno_wc9(cam,coperchio,pulsante,taglio,**k)
    if taglio!='lato': base_vera(Z)
    if taglio=='fronte': vite_vera(Z); buco_scarico(Z)
    return Z,S
def buco_scarico(Z):
    L=mat('cer_b',c=(.55,.55,.53),r=.25)[0]; bpy.context.view_layer.update()
    for o in Z.O['wc.cassetta']:
        if max((o.matrix_world@v.co).z for v in o.data.vertices)/K<43:
            m0=next(s.material for s in o.material_slots if s.material); salda(o); scava(o,[tubo_s([(85,38,8),(85,50,8)],3.3,.1,L,'t',cavo=False,n=72)]); o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons)); [(setattr(s,'link','OBJECT'),setattr(s,'material',m0)) for s in o.material_slots]
    a=torn_s('canale_c',[(3.32,42.3),(3.27,42.3),(3.1,40.36),(3.32,40.36)],L,(85,0,8),n=72); a['nome']='sede'; b=torn_s('canale_c',[(0,40.45),(3.3,40.45),(3.3,40.35),(0,40.35)],mat('buio_c',c=(.012,.012,.012),r=.95)[0],(85,0,8),n=48); b['nome']='sede'
_Cassa9=Cassa
class Cassa(_Cassa9):
    def __init__(s,Z,lato,P=None):
        super().__init__(Z,lato,P)
        if lato=='fronte': s.z=s.F.zona([np.array([(66.86,42.3),(103.14,42.3),(103.14,77),(66.86,77)])]); me=s.o.data; [setattr(me.vertices[i],'co',v3(x,60,z)) for i,(x,z) in enumerate(((66.86,12.4),(103.14,12.4),(103.14,.82),(66.86,.82)))]; me.update()
def alza_valvola(Z,y,giri=0.): Z.muovi('wc.campana',giri=giri,su=(0,y,0)); Z.metti('wc.guarnizione',Matrix.Translation((0,y,0))@Z.MW['wc.guarnizione'])
@ripresa
def f01_denti():
    Z,_=bagno_wc(CW_DEN,taglio='fronte',coperchio=False,pulsante=False); senza_acqua(Z); bpy.context.view_layer.update()
    for o in Z.O['wc.campana']:
        if o.type=='MESH' and len(o.data.vertices) and o.dimensions.x>8.5*K: o['nome']='denti'
    def anim(f):
        q=f/PASSO
        if q<45.4: alza_valvola(Z,12*sm(fra(q,18,45)),.25*sm(fra(q,3,16)))
        else: alza_valvola(Z,GIOCO*(sm(fra(q,48,56)) if q<62 else 1-min(1.,max(0.,fra(q,62,66.5)))**2))
    return dict(n=101,anim=anim,camp=10,lastra=56,mobili=Z.oggetti('wc.campana','wc.guarnizione'),mar=.03)
@ripresa
def f01_vuota():
    Z,_=bagno_wc(CW_FRO,taglio='fronte',coperchio=False,pulsante=False); C=Cassa(Z,'fronte'); Z.muovi('arresto_wc.comando',giri=-.25)
    def anim(f): t=max(0,fra(f,7,60)); l=mix(LC,45.0,min(1,t)**.8); on=[.18*math.sin(i*.9+f*.7)*math.sin(math.pi*min(1,t)) for i in range(24)]; C.livello(l,on); galleggia(Z,max(l,58.5)); alza_valvola(Z,GIOCO*sm(fra(f,3,9)))
    return dict(n=66,anim=anim,camp=8,lastra=40,mobili=[C.F.o,C.o]+Z.oggetti('wc.campana','wc.galleggiante','wc.guarnizione'),mar=.02)
# ---------- il bordo dove chiude la guarnizione: calcare, straccio con l'aceto, spugna ----------
def sede_sporca():
    Z,_=bagno_wc(CW_GIU,coperchio=False,pulsante=False); senza_acqua(Z); Z.mostra('wc.campana',False); Z.mostra('wc.guarnizione',False); buco_scarico(Z); l=torcia_luce((120,141,13),(85.5,43,8.4),900); l.data.spot_size=math.radians(19); l.data.spot_blend=.7; l.data.shadow_soft_size=.16
    return Z,Croste(giro_punti((85,42.84,8),2.95,3.62,120,3)+giro_punti((85,42.66,8),3.7,4.10,60,5),(.10,.32))
@ripresa
def f01_sede():
    Z,K_=sede_sporca(); A_,c=attrezzo('spugna'); hx,hz=1.80,2.20; w0,w1=.34,.5; gi=lambda f: min(60,max(0,f-16))*w0
    def dove(f): a=gi(f); su=45*(1-sm(fra(f,3,16)))+45*sm(fra(f,60,77)); return 85+24*(1-sm(fra(f,0,9)))+24*sm(fra(f,69,87))+1.72*math.cos(a)*sm(fra(f,10,17)),42.96+su,8+1.72*math.sin(a)*sm(fra(f,10,17)),-a*w1
    T=[]
    for o,t in K_.O:
        x,z=o.location.x/K,-o.location.y/K; f0=18+34*t; ok=[]
        for f in np.arange(18,60.1,.5):
            px,_y,pz,g=dove(f); u=(x-px)*math.cos(g)-(z-pz)*math.sin(g); v=(x-px)*math.sin(g)+(z-pz)*math.cos(g)
            if abs(u)<hx*.86 and abs(v)<hz*.86: ok.append(float(f))
        T.append(min(ok,key=lambda f: (f<f0,abs(f-f0))) if ok else 58.)
    def anim(f):
        x,y,z,g=dove(f); c.matrix_basis=W0@Matrix.Translation((x,y,z))@Matrix.Rotation(g,4,'Y')@Matrix.Diagonal((hx/3.49,.8,hz/5.46,1))
        for (o,_t),t in zip(K_.O,T): o.hide_render=bool(f>=t)
    return dict(n=90,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.spugna')+K_.oggetti,mar=.03)
def cotone_bagnato():
    m,n=mat('straccio_bagn',c=(.2,.25,.3),r=.55,spec=.4); M=lambda op,a,b=None: n('ShaderNodeMath',{0:a} if b is None else {0:a,1:b},operation=op).outputs[0]; uv=n('ShaderNodeTexCoord').outputs['UV']; s=n('ShaderNodeSeparateXYZ',{0:uv}); si=lambda k: M('SINE',M('MULTIPLY',s.outputs[k],78.)); tr=M('MULTIPLY',si(0),si(1))
    t=n('ShaderNodeTexNoise',{'Vector':uv,'Scale':.42,'Detail':7.,'Roughness':.62}).outputs[0]; c=n('ShaderNodeValToRGB',{0:t}); e=c.color_ramp.elements; e[0].position=.34; e[0].color=(.105,.140,.185,1); e[1].position=.68; e[1].color=(.230,.290,.355,1)
    bo=n('ShaderNodeAttribute',attribute_name='orlo').outputs['Fac']; cu=n('ShaderNodeMapRange',{'Value':bo,'From Min':.0,'From Max':1.,'To Min':1.,'To Max':.62}); mu=n('ShaderNodeMix',{0:1.},data_type='RGBA',blend_type='MULTIPLY'); n.t.links.new(c.outputs[0],mu.inputs[6]); cc=n('ShaderNodeCombineXYZ',{0:cu.outputs[0],1:cu.outputs[0],2:cu.outputs[0]}); n.t.links.new(cc.outputs[0],mu.inputs[7]); n.su('Base Color',mu.outputs[2]); r=n('ShaderNodeMapRange',{'Value':t,'From Min':.35,'From Max':.65,'To Min':.30,'To Max':.54}); n.su('Roughness',r.outputs[0]); h=M('SUBTRACT',M('MULTIPLY',tr,.5),M('MULTIPLY',bo,1.4)); b=n('ShaderNodeBump',{'Height':h,'Strength':.45,'Distance':.014}); n.su('Normal',b.outputs[0]); return m
class Straccio9:
    def __init__(s,lx=8.5,lz=12.8,t=.15,nu=124,nv=168,seme=11):
        s.L,s.Q,s.t=lx/2,lz/2,t; h=.2; s.h=h; X=np.arange(-5.4,5.41,h); Zz=np.arange(-7.2,7.21,h); XX,ZZ=np.meshgrid(X,Zz); R=np.hypot(XX,ZZ); ob=np.where(R<2.9,30.,np.where(R<3.62,42.86,np.where(R<4.15,42.66,42.30))); u=np.full(R.shape,42.86)
        for _ in range(7000):
            p=np.pad(u,1,mode='edge'); u=np.maximum(ob,(p[2:,1:-1]+p[:-2,1:-1]+p[1:-1,2:]+p[1:-1,:-2])/4-.0062)
        s.D=cv2.GaussianBlur(u,(0,0),1.6);
        s.x0,s.z0=X[0],Zz[0]; rg=np.random.default_rng(seme)
        a=np.linspace(-1,1,nu); b=np.linspace(-1,1,nv); U,V=np.meshgrid(a*lx,b*lz,indexing='ij'); e=.24; A=np.clip(U/e*.5+.5,0,1); B=np.clip(V/e*.5+.5,0,1); A=A*A*(3-2*A); B=B*B*(3-2*B); lay=A+B*(3-2*A)
        onda=lambda x,q: .07*np.sin(1.1*x+q)+.045*np.sin(2.7*x+2.3*q)+.02*np.sin(6.1*x+q*4)
        bu=t*.5*np.sqrt(np.clip(1-(U/e)**2,0,1)); bv=t*(1.5-A)*np.sqrt(np.clip(1-(V/e)**2,0,1)); k=np.interp(lay,(0,1,2,3),(.30,.02,.13,-.26)); j=np.interp(lay,(0,1,2,3),(.34,.10,-.02,-.33)); s.u=(-s.L+np.abs(U)-bu+(k+onda(V,1.+np.round(lay)))*np.abs(U)/lx).ravel(); s.v=(-s.Q+np.abs(V)-bv+(j+onda(U,3.+np.round(lay)))*np.abs(V)/lz).ravel(); s.lay=lay.ravel(); u_,v_=s.u,s.v
        w=np.zeros(s.u.shape)
        for i in range(13):
            g=rg.uniform(0,math.pi); c0=rg.uniform(-4.4,4.4); d_=(u_*math.cos(g)+v_*math.sin(g))-c0; l_=-u_*math.sin(g)+v_*math.cos(g); la=rg.uniform(.22,.55); w+=rg.uniform(.05,.15)*np.exp(-(d_/la+.35*np.sin(.7*l_+i))**2)*(.55+.45*np.sin(.55*l_+rg.uniform(0,6)))
        w+=.020*np.sin(3.1*u_+2.3*v_+s.lay*1.3)+.014*np.sin(5.2*v_-3.7*u_+s.lay*2.)+.022*np.sin(1.3*u_-1.9*v_+s.lay*2.7); s.w=np.maximum(w,0)*(.45+.55*s.lay/3); F=[(i*nv+q,(i+1)*nv+q,(i+1)*nv+q+1,i*nv+q+1) for i in range(nu-1) for q in range(nv-1)]; s.n=nu*nv
        s.o=oggetto('straccio_9',[(0,0,0)]*s.n,F,cotone_bagnato()); s.o['nome']='straccio'; me=s.o.data; I=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',I); uv=me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',(np.c_[U.ravel(),V.ravel()]*.42)[I].astype(np.float32).ravel()); bo=np.minimum(lx-np.abs(U),lz-np.abs(V)).ravel(); at=me.attributes.new('orlo','FLOAT','POINT'); at.data.foreach_set('value',np.exp(-((bo-.45)/.09)**2).astype(np.float32)); q=s.o.modifiers.new('sp','SOLIDIFY'); q.thickness=.10*K; q.offset=0.
    def _d(s,x,z):
        i=np.clip((z-s.z0)/s.h,0,s.D.shape[0]-1.001); j=np.clip((x-s.x0)/s.h,0,s.D.shape[1]-1.001); a=i.astype(int); b=j.astype(int); p,q=i-a,j-b; D=s.D; return (D[a,b]*(1-p)+D[a+1,b]*p)*(1-q)+(D[a,b+1]*(1-p)+D[a+1,b+1]*p)*q
    def _medio(s,u,v,th,d):
        g=np.linspace(0,s.L+.7,120); fi=th*np.clip((g-1.6)/1.7,0,1); me=(fi[1:]+fi[:-1])/2; X=np.r_[0,np.cumsum(np.cos(me)*np.diff(g))]; Y=np.r_[0,np.cumsum(np.sin(me)*np.diff(g))]; a=np.abs(u); x=np.sign(u)*np.interp(a,g,X); y=np.interp(a,g,Y); return x,y+(1-d)*(-.012*v*v+.16*np.sin(.62*v+.5*u))+d*(s._d(x,v)-42.86),v
    def posa(s,c,th,d,giro=0.,piega=0.):
        P=np.stack(s._medio(s.u,s.v,th,d),1); e=.05; Du=np.stack(s._medio(s.u+e,s.v,th,d),1)-P; Dv=np.stack(s._medio(s.u,s.v+e,th,d),1)-P; N_=np.cross(Dv,Du); N_/=np.maximum(np.linalg.norm(N_,axis=1),1e-9)[:,None]; P=P+N_*((s.lay-1.5)*s.t+s.w+.29)[:,None]
        cg,sg=math.cos(giro),math.sin(giro); x,y,z=P.T; x,y=x*math.cos(piega)-y*math.sin(piega),x*math.sin(piega)+y*math.cos(piega); x,z=x*cg+z*sg,-x*sg+z*cg; s.o.data.vertices.foreach_set('co',(np.c_[c[0]+x,-(c[2]+z),c[1]+y]*K).astype(np.float32).ravel()); s.o.data.update()
@ripresa
def f01_aceto():
    Z,K_=sede_sporca(); s=Straccio9(); P=[Vector(p) for p in ((112,93,8.6),(98,91,8.3),(85.5,78,8.),(85,42.86,8.))]
    def anim(f):
        q=f/PASSO; t=min(1.,max(0.,fra(q,3,30))); t=t+.18*math.sin(math.pi*t)*(1-t); k=1-t; p=P[0]*k**3+P[1]*3*k*k*t+P[2]*3*k*t*t+P[3]*t**3; a=sm(fra(q,30,37)); d=sm(fra(q,31,40)); s.posa(p,math.radians(74)*(1-a),d,.20*(1-sm(fra(t,.15,.48))),.16*(1-sm(fra(t,.3,.8))))
    return dict(n=63,anim=anim,camp=10,lastra=48,mobili=[s.o],mar=.03,fuori_no=('straccio',))
# ---------- la prova del galleggiante, il pulsante che torna su, il rubinetto con la cassetta già aperta ----------
CW_ALZ=eval(_ev1('CAMA','((113,82.6,95),(78.8,57.3,7.5),58,9,(71,56,9))'))
class Pelo9:
    def __init__(s,C,x=70.5,z=8.):
        X=np.r_[np.arange(66.86,76.,.13),np.linspace(76.05,103.14,40)]; Zz=np.linspace(.82,12.4,88); a,b=np.meshgrid(X,Zz,indexing='ij'); s.X,s.Z=a.ravel(),b.ravel(); s.r=np.hypot(s.X-x,s.Z-z); n=len(Zz); s.o=oggetto('pelo_9',[(0,0,0)]*len(s.X),[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(len(X)-1) for j in range(n-1)],C.o.data.materials[0]); s.o['nome']='acqua_cassetta'; C.o.hide_render=True; C.o['nome']='x_'
    def posa(s,y,f,k): r=s.r; h=k*(.115*np.cos(r*5.2-f*.95)*np.exp(-r*.42)*np.clip(r/.8,0,1)-.10*np.exp(-(r/.62)**2)+.13*np.exp(-((r-.85)/.22)**2)); h=h*np.clip((12.4-s.Z)/1.5,0,1); s.o.data.vertices.foreach_set('co',(np.c_[s.X,-s.Z,y+h]*K).astype(np.float32).ravel()); s.o.data.update()
@ripresa
def f01_alza():
    Z,_=bagno_wc(CW_ALZ,taglio='fronte',coperchio=False,pulsante=False); C=Cassa(Z,'fronte'); Y=45.6; C.livello(Y); w=Pelo9(C); G=getto_dritto(acqua(sporca=.58,nome='getto_c',tinta=(.36,.60,.69)),'getto',26,24); G[0]['nome']='acqua_cassetta'
    def anim(f):
        q=f/PASSO; k=1-sm(fra(q,23.5,27)); getto_dritto_posa(G,tuple(v3(70.5,49.8,8.)),v3(0,Y-.25,0).z,.078*(.20+.80*k) if q<26.9 else 0.,f*1.3,strozza=.24,trem=.12); w.posa(Y,f,1. if q<=24 else max(0.,1-fra(q,24,36))**1.5); galleggia(Z,mix(58.5,LC,sm(fra(q,6,24))))
    return dict(n=51,anim=anim,camp=10,lastra=44,mobili=[G[0],w.o]+Z.oggetti('wc.galleggiante'),mar=.02)
@ripresa
def f01_premi():
    Z,_=bagno_wc(eval(_ev1('CAMP','((103,126,72),(85.4,80.2,8.4),104,11,(85,81,8))'))); L=Z.O['wc.pulsante']; m,nero=(q.material_slots[0].material for q in L[:2])
    for q in L[:2]: q.hide_render=True; q['nome']='x_'
    y_=lambda r: 81.4-.19*(min(r,2.9)/2.9)**2; g=torn_s('ghiera_p',[(3.09,80.12),(3.60,80.10),(3.68,80.14),(3.70,80.24),(3.70,80.58),(3.68,80.69),(3.62,80.78),(3.48,80.92),(3.34,80.99),(3.20,81.0),(3.13,80.98),(3.09,80.92)],m,(85,0,8),n=128)
    d=torn_s('piatto_p',[(r,y_(r)) for r in np.linspace(0,2.9,12)]+[(2.98,81.17),(3.03,81.11),(3.045,81.02),(3.045,80.2),(0,80.2)],m,(85,0,8),n=128); k=np.linspace(-2.93,2.93,41); b=oggetto('riga_p',[tuple(v3(85+s*.05,y_(abs(z))+.012,8+z)) for z in k for s in (-1,1)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(40)],nero,False); [q.__setitem__('nome','pulsante') for q in (g,d,b)]
    def anim(f): q=f/PASSO; d.location=b.location=(0,0,-.8*K*(sm(fra(q,4,9))-sm(fra(q,14,19.5))))
    return dict(n=38,anim=anim,camp=10,lastra=44,mobili=[d,b,g],mar=.03)
def _arresto9(aperta):
    Z,_=bagno_wc(((74,88,62),(58.5,73,3),62,7,(58,72,5)),coperchio=not aperta,pulsante=not aperta); A_,c=attrezzo('cacciavite_taglio')
    def anim(f): e=sm(fra(f,2,14)); g=sm(fra(f,16,34)); u=sm(fra(f,38,48)); d=5.7+(1-e)*24+u*24; c.matrix_basis=W0@Matrix.Translation((58+(1-e)*7+u*9,72-(1-e)*9-u*9,d))@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Rotation(math.radians(90*g),4,'Y'); Z.muovi('arresto_wc.comando',giri=-.25*g)
    return dict(n=52,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.cacciavite_taglio')+Z.oggetti('arresto_wc.comando'),mar=.03)
@ripresa
def f01_arresto(): return _arresto9(True)
