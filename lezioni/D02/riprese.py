
BOCCA=(0,90.15,19.15)
SM=('mix.placchetta','mix.leva','mix.calotta','mix.ghiera','mix.cartuccia')
def lavabo_scena(cam=None,via=0,forza=1.0,nome='D02'):
    Z=importa(nome,togli=('asciugamano','lavabo.acqua','lavabo.mulinello')); luce_bagno(forza=forza); Z.libera('mix.placchetta','mix.leva','mix.calotta','mix.ghiera','mix.cartuccia'); Z.E={}
    y=lambda x,z: quota(x,z,99.0)
    for i,(x,z,h,ry,rx) in {'mix.placchetta':(6.6,9.4,.13,0,-90),'mix.leva':(10.6,6.0,0,-30,0),'mix.calotta':(16.4,6.2,0,0,0),'mix.ghiera':(21.8,6.8,.86,14,0),'mix.cartuccia':(19.0,12.6,1.74,-24,-90)}.items(): q=y(x,z); Z.E[i]=posa_cm(x,(q if q else 85)+h,z,ry,rx)
    for k,i in enumerate(SM):
        if k<via: Z.metti(i,Z.E[i])
    if via>=2: Z.svita('mix.grano',.8)
    if cam: cam_cm(*cam)
    return Z
C_BOCCA=((21,121,60),(.5,84.2,14.5),52,5.6,(0,90,19)); C_TUTTO=((34,116,64),(2.5,92.0,9),47,6,(0,94,8)); C_SOPRA=((16,122,47),(5.6,94.2,7.5),50,7,(0,97,6.5)); C_FRONTE=((15,94.5,47),(2.4,96.2,8),66,7,(0,97.8,7.4))
def goccia_cade(g,zs,b,fondo,u,cade=16.0,dura=3.5):
    r=.018+.036*sm(fra(u,0,cade-1)); g.hide_render=not(0<=u<cade+dura)
    if u<cade: g.scale=(r,r,r); g.location=b-Vector((0,0,r*.9))
    else: q=(u-cade)/dura; g.scale=(.050,.050,.062); g.location=(b.x,b.y,b.z-.05+(fondo.z-b.z)*q*q)
    for i,s in enumerate(zs): a=i*.9; t=(u-cade-dura)/3.6; s.hide_render=not(0<=t<1); s.location=(b.x+.30*t*math.cos(a),b.y+.30*t*math.sin(a),fondo.z+.02+.55*t*(1-t)); s.scale=(.014,.014,.014)
def fondo_vasca(x=0,z=19.15): return v3(x,quota(x,z,89.0,('mix.aeratore','mix.bocca','mix.corpo')) or 74,z)
@ripresa
def d02_goccia():
    Z=lavabo_scena(C_BOCCA); g=goccia_mesh(); zs=[goccia_mesh() for _ in range(7)]; T=25; b=v3(*BOCCA); fo=fondo_vasca()
    def anim(f): goccia_cade(g,zs,b,fo,f%T)
    return dict(n=T*2,anim=anim,camp=10,lastra=48,mobili=[g]+zs,mar=.02,svelti=[(12,16),(32,36)])
def chiave_grano(a,t,giro,Z):
    p=Vector((0,97.85,7.42)); d=(1-t)*9.0; a.matrix_basis=W0@Matrix.Translation((p.x,p.y,p.z+d))@Matrix.Rotation(giro*2*math.pi,4,'Z')@Matrix.Rotation(math.pi/2,4,'X')
@ripresa
def d02_placchetta():
    Z=lavabo_scena(C_FRONTE); A,c=attrezzo('cacciavite_taglio')
    def anim(f):
        t=sm(fra(f,2,16)); l=sm(fra(f,18,28)); v=sm(fra(f,30,42)); w=sm(fra(f,26,52)); e=sm(fra(f,20,27))
        p=Vector((-.62,97.86,7.62)); d=(1-t)*9+v*16; q=Euler((math.radians(74),0,math.radians(26+16*l)),'XYZ').to_matrix().to_4x4(); a=(q@Vector((0,1,0,0))).to_3d(); c.matrix_basis=W0@Matrix.Translation(p+a*d+Vector((0,0,.10*l)))@q
        if f<26: Z.P['mix.placchetta'].matrix_basis=W0@Matrix.Translation((0,0,.34*e))@Z.MW['mix.placchetta']@Matrix.Rotation(math.radians(20*e),4,'Y')
        else: Z.viaggio('mix.placchetta',w,Z.E['mix.placchetta'],2.0,6.0,da=Matrix.Translation((0,0,.34))@Z.MW['mix.placchetta']@Matrix.Rotation(math.radians(20),4,'Y'))
    return dict(n=58,anim=anim,camp=10,lastra=48,mobili=A.oggetti('a.cacciavite_taglio')+Z.oggetti('mix.placchetta'),mar=.03)
@ripresa
def d02_grano():
    Z=lavabo_scena(C_FRONTE,via=1); A,c=attrezzo('brugola')
    def anim(f): t=sm(fra(f,2,16))*(1-sm(fra(f,60,74))); g=max(0,min(1,fra(f,19,57))); c.matrix_basis=Matrix.Identity(4); brugola_posa(c,t,2.5*g); Z.svita('mix.grano',.8*g)
    return dict(n=76,anim=anim,camp=10,lastra=48,mobili=A.oggetti('a.brugola'),mar=.03,svelti=[(15,46)])
def brugola_posa(c,t,giri):
    p=Vector((0,97.85,7.0)); L=Matrix.Translation((9.0,-2.6,0)); M=Matrix.Translation(p+Vector((0,0,(1-t)*8)))@Matrix.Rotation(giri*2*math.pi,4,'Z')@Matrix.Rotation(math.radians(-90),4,'Y')@L; c.matrix_basis=W0@M
@ripresa
def d02_leva():
    Z=lavabo_scena(C_SOPRA,via=1); Z.svita('mix.grano',.8)
    def anim(f): Z.viaggio('mix.leva',sm(fra(f,3,46)),Z.E['mix.leva'],9.0,9.0)
    return dict(n=52,anim=anim,camp=10,lastra=48,mobili=Z.oggetti('mix.leva'),mar=.035)
@ripresa
def d02_calotta():
    Z=lavabo_scena(C_SOPRA,via=2)
    def anim(f):
        t=max(0,min(1,fra(f,3,34))); 
        if f<36: Z.svita('mix.calotta',t,giri=1.6,corsa=1.1)
        else: Z.viaggio('mix.calotta',sm(fra(f,36,66)),Z.E['mix.calotta'],7.0,7.0,da=Z.MW['mix.calotta']@Matrix.Translation((0,1.1,0))@Matrix.Rotation(1.6*2*math.pi,4,'Y'))
    return dict(n=72,anim=anim,camp=10,lastra=48,mobili=Z.oggetti('mix.calotta'),mar=.035)
@ripresa
def d02_ghiera():
    Z=lavabo_scena(C_SOPRA,via=3); A,c=attrezzo('chiave_rullino'); S1=math.radians(58); GA=[(8,22),(32,46)]; H=95.4
    def anim(f):
        g=0; ang=S1; su=0
        for a,b in GA: g+=sm(fra(f,a,b))*(1/6)
        if f<22: ang=S1+sm(fra(f,8,22))*math.radians(60); su=(1-sm(fra(f,0,6)))*5
        elif f<32: q=fra(f,22,32); ang=S1+(1-sm(q))*math.radians(60); su=1.5*math.sin(math.pi*q)
        else: ang=S1+sm(fra(f,32,46))*math.radians(60); su=sm(fra(f,48,58))*16
        m=max(0,min(1,fra(f,54,76))); giri=g+m*1.6; c.matrix_basis=W0@Matrix.Translation((0,H+.35*g+su,5))@Matrix.Rotation(ang,4,'Y')
        if f<78: Z.svita('mix.ghiera',1,giri=giri,corsa=.55*giri)
        else: Z.viaggio('mix.ghiera',sm(fra(f,78,102)),Z.E['mix.ghiera'],6.0,6.0,da=Z.MW['mix.ghiera']@Matrix.Translation((0,.55*giri,0))@Matrix.Rotation(giri*2*math.pi,4,'Y'))
    return dict(n=108,anim=anim,camp=10,lastra=48,mobili=lambda f:(A.oggetti('a.chiave_rullino') if f<60 else [])+Z.oggetti('mix.ghiera'),mar=.03)
@ripresa
def d02_cartuccia():
    Z=lavabo_scena(C_SOPRA,via=4); M0=Z.MW['mix.cartuccia']; M1=Matrix.Translation((4.6,101.2,17.0))@Euler((math.radians(-68),math.radians(26),0),'XYZ').to_matrix().to_4x4()
    def anim(f):
        a=sm(fra(f,3,22)); b=sm(fra(f,20,42)); 
        if b<=0: Z.metti('mix.cartuccia',Matrix.Translation((0,7.0*a,0))@M0)
        else: p,q,_=(Matrix.Translation((0,7.0,0))@M0).decompose(); P,Q,_=M1.decompose(); Z.metti('mix.cartuccia',Matrix.Translation(p.lerp(P,b)+Vector((0,1.2*math.sin(math.pi*b),0)))@q.slerp(Q,b).to_matrix().to_4x4())
    return dict(n=48,anim=anim,camp=10,lastra=48,mobili=Z.oggetti('mix.cartuccia'),mar=.035)
# ---------- sotto il lavabo: i due rubinetti d'arresto ----------
def cacciavite_posa(c,p,g,t,lontano=9.0):
    R=Matrix(((0,0,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1))); c.matrix_basis=W0@Matrix.Translation((p[0],p[1],p[2]+(1-t)*lontano))@Matrix.Rotation(g*2*math.pi,4,'Z')@R
def _arresto(lato):
    x=-7.5 if lato=='c' else 7.5; k='arresto_'+lato; Z=importa('D02',togli=('asciugamano','specchio','mensola')); luce_bagno(); area('torcia',v3(x*2.4,88,52),v3(x,55,3),(3,3),260,(1,.98,.95)); cam_cm((x*2.55,65,33),(x*.86,55.6,5.5),52,6,(x,55,6)); A,c=attrezzo('cacciavite_taglio')
    def anim(f): t=sm(fra(f,1,17))*(1-sm(fra(f,41,57))); g=sm(fra(f,18,38)); Z.muovi(k+'.comando',giri=-.25*g); cacciavite_posa(c,(x+(-2.8 if lato=='f' else 2.8)*(1-t),55-8.2*(1-t),6.25),-.25*g,t,11.)
    return dict(n=58,anim=anim,camp=10,lastra=48,mobili=A.oggetti('a.cacciavite_taglio')+Z.oggetti(k+'.comando'),mar=.03)
@ripresa
def d02_arresto_c(): return _arresto('c')
@ripresa
def d02_arresto_f(): return _arresto('f')
# ---------- acqua ----------
def leva_alza(Z,t): Z.muovi('mix.leva',asse=(1,0,0),ang=-math.radians(19)*t)
def getto_vasca():
    m=acqua(sporca=.62,nome='getto_g',tinta=(.62,.76,.86)); G=getto_dritto(m,'getto',30,20); s=[goccia_mesh() for _ in range(26)]; return G,s,v3(*BOCCA)+Vector((0,0,.03)),fondo_vasca()
def getto_vasca_posa(J,f,forza,testa=1,coda=0):
    G,s,b,fo=J; getto_dritto_posa(G,tuple(b),fo.z,.060*forza**.55 if forza>0 else 0,f*1.3,testa=testa,coda=coda,strozza=.22,trem=.05); rg=np.random.default_rng(int(f*4)+5); q=forza*(testa>.97)
    for i,o in enumerate(s): a=rg.uniform(0,6.28); d=abs(rg.normal())*.34+.06; o.hide_render=not(q>.12 and i<26*q); o.location=(fo.x+d*math.cos(a),fo.y+d*math.sin(a),fo.z+.02+rg.uniform(0,.16)*math.exp(-d)); r=rg.uniform(.008,.022); o.scale=(r,r,r)
C_APRE=((27,121,63),(1.5,88.5,12),44,6,(0,92,14))
@ripresa
def d02_scarica():
    Z=importa('D02',togli=('asciugamano','lavabo.acqua','lavabo.mulinello')); luce_bagno(); cam_cm(*C_APRE); J=getto_vasca()
    def anim(f):
        leva_alza(Z,sm(fra(f,3,14))); fo=sm(fra(f,9,12))*(1-.93*sm(fra(f,22,46))); fo=fo if f<50 else 0; getto_vasca_posa(J,f,fo,testa=min(1,max(.03,fra(f,9,12))),coda=0 if f<47 else sm(fra(f,47,50)))
    return dict(n=60,anim=anim,camp=10,lastra=48,mobili=lambda f:(Z.oggetti('mix.leva') if f<17 else [])+[J[0][0]]+J[1],mar=.025,svelti=[(6,10)])
@ripresa
def d02_prova():
    Z=importa('D02',togli=('asciugamano','lavabo.acqua','lavabo.mulinello')); luce_bagno(); cam_cm(*C_APRE); J=getto_vasca()
    def anim(f):
        leva_alza(Z,sm(fra(f,3,14))*(1-sm(fra(f,46,56)))); fo=sm(fra(f,9,12)) if f<54 else 1; getto_vasca_posa(J,f,fo if f<58 else 0,testa=min(1,max(.03,fra(f,9,12))),coda=0 if f<54 else sm(fra(f,54,57.5)))
    return dict(n=72,anim=anim,camp=10,lastra=48,mobili=lambda f:(Z.oggetti('mix.leva') if f<17 or f>44 else [])+[J[0][0]]+J[1],mar=.025,svelti=[(6,10),(42,47)])
@ripresa
def d02_panno():
    Z=importa('D02',togli=('asciugamano','lavabo.acqua','lavabo.mulinello','panno_piletta')); luce_bagno(); cam_cm((16,128,72),(0,76,23),50,6,(0,74,26)); D=np.load(QUI+'panno.npz'); P=D['P']; t,_,z0=panno_ogg(); p=v3(0,quota(0,33,80) or 73,26); s=.62; t.scale=(s,s,s)
    def anim(f): u=sm(fra(f,2,30)); forma(t,P,mix(8,40,sm(fra(f,8,44)))); t.location=(p.x+7.5*(1-u),p.y-3.0*(1-u),p.z-z0*s+.05+3.6*(1-u)+.6*math.sin(math.pi*u)); t.rotation_euler=(0,0,.35)
    return dict(n=50,anim=anim,camp=8,lastra=48,mobili=[t],mar=.04)
# ---------- la cartuccia nuova ----------
def due_cartucce():
    A=importa('D02',solo=('mix.cartuccia',)); B=importa('D02',solo=('mix.cartuccia',))
    for Z,n in ((A,'cartuccia_vecchia'),(B,'cartuccia_nuova')): Z.libera('mix.cartuccia'); nm2(Z.P['mix.cartuccia'],n)
    ve,_=mat('plast_v',c=(.10,.075,.055),r=.62); 
    for o in A.oggetti('mix.cartuccia'):
        for s in o.material_slots:
            if s.material and s.material.name.startswith('plastica_scura'): s.link='OBJECT'; s.material=ve
            elif s.material and s.material.name.startswith('plastica_grigia'): s.link='OBJECT'; s.material=mat('plast_g',c=(.42,.36,.27),r=.7)[0]
    return A,B
@ripresa
def d02_confronto():
    banco(); A,B=due_cartucce(); cam_cm((2.0,16.0,25.5),(0,2.9,0),55,7,(0,3,1))
    def anim(f):
        t=sm(fra(f,6,34))
        for Z,x,k in ((A,-3.4,1),(B,3.4,-1)): Z.metti('mix.cartuccia',Matrix.Translation((x,.34+1.42*t,-.4+1.0*t))@Euler((math.radians(-74*t),0,0),'XYZ').to_matrix().to_4x4()@Matrix.Rotation(math.radians(12*k),4,'Y'))
    return dict(n=42,anim=anim,camp=12,lastra=64,mobili=A.oggetti('mix.cartuccia')+B.oggetti('mix.cartuccia'),mar=.03)
C_DENTRO=((7.5,122,24),(.3,92.5,5.2),66,8,(0,92,5))
@ripresa
def d02_sede():
    Z=lavabo_scena(C_DENTRO,via=5); Z.mostra('mix.calcare'); D=np.load(QUI+'panno.npz'); P=D['P']; t,_,z0=panno_ogg('#c9d7de'); t['nome']='panno'; q=P[59].copy(); q[:,2]-=q[:,2].mean(); forma(t,[q],0); s=.135; t.scale=(s,s,s); o=Z.oggetti('mix.calcare')[0]; m=o.material_slots[0].material.copy(); o.material_slots[0].link='OBJECT'; o.material_slots[0].material=m; k=N(m); v=k.o.inputs[0].links[0].from_socket; tr=k('ShaderNodeBsdfTransparent'); mx=k('ShaderNodeMixShader',{0:0.0}); k.t.links.new(v,mx.inputs[1]); k.t.links.new(tr.outputs[0],mx.inputs[2]); k.t.links.new(mx.outputs[0],k.o.inputs[0])
    def anim(f):
        a=sm(fra(f,2,14)); b=sm(fra(f,50,62)); g=max(0,min(1,fra(f,14,50)))*3.5*2*math.pi; r=.55*sm(fra(f,12,18))*(1-sm(fra(f,46,52))); p=v3(r*math.cos(g),92.9+(1-a)*14+b*16+.25*math.sin(g*2),5+r*math.sin(g)); t.location=p; t.rotation_euler=(.2*math.sin(g),.2*math.cos(g),g*.35); mx.inputs[0].default_value=sm(fra(f,16,46))
    return dict(n=66,anim=anim,camp=10,lastra=48,mobili=[t,o],mar=.035)
@ripresa
def d02_giu():
    Z=lavabo_scena(None,via=5); cam_cm((42,103,17),(.0,94.8,5.2),70,8,(1.4,92,5)); T0=1.42; taglia_a_meta(Z.oggetti('mix.corpo','mix.sede'),v3(T0,0,0),(1,0,0),(.60,.40,.15)); M0=Z.MW['mix.cartuccia']; ne,_=mat('foro_n',c=(.015,.012,.01),r=.8)
    z0,z1,y0,y1=5-.52-.20,5-.52+.20,90.72,91.17; q=oggetto('foro',[v3(T0+.012,y0,z0),v3(T0+.012,y0,z1),v3(T0+.012,y1,z1),v3(T0+.012,y1,z0)],[(0,1,2,3)],ne,False); q['nome']='mix.sede'
    def anim(f): a=sm(fra(f,3,26)); g=sm(fra(f,28,42)); b=sm(fra(f,43,50)); Z.metti('mix.cartuccia',Matrix.Translation((0,(1-a)*8.6+.42*(1-b),0))@M0@Matrix.Rotation(math.radians(38)*(1-g),4,'Y'))
    return dict(n=56,anim=anim,camp=12,lastra=64,mobili=Z.oggetti('mix.cartuccia'),mar=.03)
# ---------- come funziona: i due dischi (forme prese dalla foto vera: Monomando Placas Orificios, Commons) ----------
def involucro(C,n=40):
    P=[(x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n)) for x,y,r in C for i in range(n)]; P=sorted(set((round(x,5),round(y,5)) for x,y in P)); 
    def meta(L):
        H=[]
        for q in L:
            while len(H)>1 and (H[-1][0]-H[-2][0])*(q[1]-H[-2][1])-(H[-1][1]-H[-2][1])*(q[0]-H[-2][0])<=0: H.pop()
            H.append(q)
        return H
    a,b=meta(P),meta(P[::-1]); return a[:-1]+b[:-1]
def settore(c,r0,r1,a0,a1,n=18): A=[math.radians(a0+(a1-a0)*i/n) for i in range(n+1)]; e=(r1-r0)/2; m=(r0+r1)/2; cap=lambda a,s:[(c[0]+m*math.cos(a)+e*math.cos(a+s*math.pi*k/8)*1.0,c[1]+m*math.sin(a)+e*math.sin(a+s*math.pi*k/8)) for k in range(1,8)]; return [(c[0]+r1*math.cos(a),c[1]+r1*math.sin(a)) for a in A]+cap(A[-1],1)+[(c[0]+r0*math.cos(a),c[1]+r0*math.sin(a)) for a in A[::-1]]+[(c[0]+m*math.cos(A[0])+e*math.cos(A[0]+math.pi+math.pi*k/8),c[1]+m*math.sin(A[0])+e*math.sin(A[0]+math.pi+math.pi*k/8)) for k in range(1,8)]
def prisma(nome,P,z0,z1,m=None):
    n=len(P); V=[(x,y,z) for z in(z0,z1) for x,y in P]; F=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]; return oggetto(nome,V,F,m,False)
def disco_forato(nome,r,h,fori,m,tacche=()):
    o=prisma(nome,[(r*math.cos(2*math.pi*i/128),r*math.sin(2*math.pi*i/128)) for i in range(128)],0,h)
    for P,a,b in list(fori)+[([(1.38*math.cos(g)+.10*math.cos(2*math.pi*i/20),1.38*math.sin(g)+.10*math.sin(2*math.pi*i/20)) for i in range(20)],-1,2) for g in tacche]:
        c=prisma('f',P,a,b); u=o.modifiers.new('b','BOOLEAN'); u.object=c; u.operation='DIFFERENCE'; u.solver='EXACT'; dg=bpy.context.evaluated_depsgraph_get(); n=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=n; bpy.data.objects.remove(c)
    be=o.modifiers.new('s','BEVEL'); be.width=.018; be.segments=2; be.limit_method='ANGLE'; be.angle_limit=math.radians(50); o.data.materials.clear(); o.data.materials.append(m); return o
CC=(0,-.02); CALDA=settore(CC,.48,.80,203,250); FREDDA=settore(CC,.48,.80,290,337); USCITA=involucro([(0,.46,.40),(0,-.02,.24)]); PERA=involucro([(0,.54,.27),(0,.06,.37)])
def dischi_scena(graffio=False):
    banco(); ce,_=mat('allumina',c=(.90,.89,.85),r=.20,coat=.3); S=Sez(); S.sotto=nm(disco_forato('disco_sotto',1.35,.34,[(CALDA,-1,2),(FREDDA,-1,2),(USCITA,-1,2)],ce,(math.pi*.0,math.pi)),'disco_sotto'); S.sotto.location=(0,0,.55)
    ve=bpy.data.materials.new('disco_v'); n=N(ve); n.su('Base Color',(.55,.78,.95,1)); n.su('Roughness',.06); n.su('Specular IOR Level',.8); lw=n('ShaderNodeLayerWeight',{0:.35}); mr=n('ShaderNodeMapRange',{'Value':lw.outputs['Facing'],'From Min':.25,'From Max':1.0,'To Min':.07,'To Max':.62}); n.su('Alpha',mr.outputs[0]); S.sopra=nm(disco_forato('disco_sopra',1.30,.34,[(PERA,-1,.22)],ve),'disco_sopra')
    cc=lambda nn,c: (lambda t:(t[1].su('Emission Color',(*c,1)),t[1].su('Emission Strength',.35),t[0])[2])(mat(nn,c=c,r=.15)); ro=cc('calda_c',(.85,.03,.02)); bl=cc('fredda_c',(.02,.16,.90)); mi=cc('mista_c',(.40,.10,.78)); k=lambda P,f:[(sum(x for x,_ in P)/len(P)*(1-f)+x*f,sum(y for _,y in P)/len(P)*(1-f)+y*f) for x,y in P]
    nm(prisma('calda',k(CALDA,.95),.0,.875,ro),'acqua_calda'); nm(prisma('fredda',k(FREDDA,.95),.0,.875,bl),'acqua_fredda'); S.usc=nm(prisma('uscita',k(USCITA,.965),.0,.870,mi),'acqua_mista'); S.mista=nm(prisma('mista',k(PERA,.965),.012,.20,mi),'acqua_mista')
    base,_=mat('base_d',c=(.07,.07,.08),r=.5); nm(oggetto('base_d',*tornio([(.001,.0),(1.62,.0),(1.66,.05),(1.66,.66),(1.60,.70),(1.42,.70),(1.40,.56),(.001,.545)],128),base),'base_cartuccia'); camera((.9,-4.9,6.5),(.03,-.10,.70),47,11,(0,0,.9))
    if graffio: ne,_=mat('graffio_m',c=(.05,.045,.04),r=.8); S.via=curva([Vector((-.47,-.30,.898)),Vector((-.36,-.16,.898)),Vector((-.33,.02,.898)),Vector((-.20,.10,.898))],.03,.10); nm(tubo(S.via,.030,8,ne,'graffio'),'graffio')
    return S
def dischi_posa(S,ap):
    y=-.42*ap; S.sopra.location=(0,y,.90); S.mista.location=(0,y,.90); S.mista.hide_render=ap<.12; S.usc.hide_render=ap<.12
@ripresa
def d02_dischi():
    S=dischi_scena()
    def anim(f): dischi_posa(S,1-sm(fra(f,3,25))+sm(fra(f,34,55)))
    return dict(n=60,anim=anim,camp=14,lastra=64,mobili=[S.sopra,S.mista,S.usc],mar=.03)
@ripresa
def d02_graffio():
    S=dischi_scena(True); dischi_posa(S,0); L=len(S.via); T=24; bl=bpy.data.materials['calda_c']; go=[]
    for i in range(6): o=goccia_mesh(); o.data.materials.clear(); o.data.materials.append(bl); o['nome']='graffio'; go.append(o)
    def anim(f):
        for i,o in enumerate(go): q=((i/6)+(f%T)/T)%1; j=q*(L-1); a=int(j); p=S.via[a].lerp(S.via[min(L-1,a+1)],j-a); o.location=p+Vector((0,0,.02)); r=.058; o.scale=(r,r,r*.7)
    return dict(n=T,anim=anim,camp=14,lastra=64,mobili=go,mar=.03)
@ripresa
def d02_cuore():
    Z=importa('D02',togli=('asciugamano','lavabo.acqua','lavabo.mulinello')); luce_bagno(); cam_cm((44,106,24),(-.5,93.6,8.0),62,8,(0,95,6)); taglia_a_meta(Z.oggetti('mix.corpo','mix.sede','mix.calotta','mix.ghiera'),v3(.05,0,0),(1,0,0),(.60,.40,.15)); return dict(n=1,anim=lambda f:None,bordo=(.4,.6,.4,.6),camp=10,lastra=72)
@ripresa
def d02_perde_leva():
    Z=importa('D02',togli=('asciugamano','lavabo.acqua','lavabo.mulinello')); luce_bagno(); cam_cm(*C_SOPRA); leva_alza(Z,.9); m=acqua(sporca=.30,nome='getto_g',tinta=(.86,.90,.93)); rg=np.random.default_rng(3); J=getto_vasca(); getto_vasca_posa(J,0,.55)
    nm(tubo([v3(2.46*math.cos(a),97.02,5+2.46*math.sin(a)) for a in np.linspace(-.5,3.4,60)],.016,8,m,'getto_f'),'getto')
    for i,a in enumerate((.05,.62,1.02,1.38,1.86,2.45)):
        P=[]; fine=18+int(rg.integers(0,9))
        for k in range(fine): y=97.0-k*.42; r=2.50 if y>96.6 else 2.52+.28*min(1,(96.6-y)/1.2) if y>94.4 else 2.68; b=a+.035*math.sin(y*1.3+i*2); P.append(v3(r*math.cos(b),y,5+r*math.sin(b)))
        nm(tubo(P,[.015+.006*math.sin(k*.9+i) for k in range(fine)],10,m,'getto_f'),'getto'); g=goccia_mesh(); g.location=P[-1]; g.scale=(.030,.030,.036)
    return dict(n=1,anim=lambda f:None,bordo=(.4,.6,.4,.6),camp=10,lastra=72)
exec(compile(open('/home/claude/corso/lezioni/D02/nuove18.py').read(),'nuove18.py','exec'),globals())
