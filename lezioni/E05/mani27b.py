
def sif5(av=0.,cala=0.,gira=0.,su=0.): return Matrix.Translation((0,YA18+su,av))@gx9(gira,'Z')@gx9(cala,'X')@Matrix.Translation((0,-YA18,0))
def metti5(Z,M,ghiera=(0.,0.),ros=0.,tubo=0.,lato=0.):
    for k in PZ18:
        X=Matrix.Identity(4)
        if k=='sifone.ghiera_alta': X=Matrix.Translation((0,-ghiera[1],0))@Matrix.Translation((0,60.6,26))@gx9(-360*ghiera[0],'Y')@Matrix.Translation((0,-60.6,-26))
        elif k=='sifone.rosone': X=Matrix.Translation((0,0,ros))
        elif k=='sifone.tubo': X=Matrix.Translation((0,0,-tubo))
        elif k=='sifone.ghiera_tubo': X=Matrix.Translation((0,YA18,0))@gx9(lato,'Z')@Matrix.Translation((0,-YA18,0))
        if k in Z.MW: Z.metti(k,M@X@Z.MW[k])
U5,N5=(0,1,0),(0,0,1); an5=lambda g: ang9(g,'y'); EL5=(-.62,-.36,.70); ED5=(.60,-.75,.28); YT5=59.3; RA5=2.74; A1,A2=-112,-62
sin5=lambda i,st=1.,via=0.,lega=1: K5(i,(0,46.4,26),U5,an5(188),3.62,st,EL5,lega,via=via)
tub5=lambda i,st=1.,via=0.,lega=1,z=12.5,g=46,arco=(0,0,0): K5(i,(0,YA18,z),N5,ang9(g),1.62,st,ED5,lega,arco,via,pz=-2.2)
ghi5=lambda i,a,st=1.,via=0.,arco=(0,0,0),giu=0.: K5(i,(0,YT5-giu,26),U5,an5(a),RA5,st,(.93,-.24,.08),0,arco,via,pz=-.9)
fuo5=lambda i,p=(54,42,22),el=(.93,-.24,.08): K5(i,p,U5,an5(-62),RA5,.3,el,pz=-.9)
CP5=eval(_os.environ.get('CAMP5','((15,92,92),(0,58.6,59),56,12,(0,60,60))'))
@ripresa
def e05_piatta():
    Z=chiusi5(bagno_e02(CP5)); Z.mostra('sifone.acqua',False); GP=[o for o in Z.oggetti('sifone.canotto') if o.get('nome')=='guarnizione_alta']; L=Mano9('left'); D=Mano9('right'); D2=Dita5('right'); PZ=dict(r=.14,indice=(34,0,32,14),medio=(44,0,40,18),zb=.5); M=sif5(34.,0.,0.); metti5(Z,M,(GIRI18,.55)); bpy.context.view_layer.update(); B=[o.matrix_world.copy() for o in GP]; c0=M@Vector((0,60.0,26)); el=Vector((.80,.34,.50)).normalized(); pi0=c0+Vector((1.72,.20,0)); qi=indice5(D2,pi0,(0,-1,0),(-.80,-.50,-.33),(.46,-.86,.19),(28,14,14),unione5(tronco5(tuple(c0),(0,1,0),2.0,-3.,.18),tronco5(tuple(c0),(0,1,0),2.7,-3.,-.2)),'indice sulla gomma piatta')
    def anim(f):
        i=f/1.25; muove5(L,i,[sin5(0),sin5(1)],lambda i_: M); k=lon5(c0,(16,9,17),1-h5(i,.5,8.4),1.1); T=Matrix.Translation((16*k,9*k,17*k))@Matrix.Translation(c0)@gx9(26*k,'Z')@gx9(-22*k,'X')@Matrix.Translation(-c0)
        for o,b in zip(GP,B): o.matrix_world=W0@T@W9i@b; o.hide_render=i<.6
        if i<15.2:
            p=T@(c0+Vector((1.55,.1,.45))); u=lon5(p,(13,11,15),h5(i,9.2,15.2),1.15); ve=Vector((.42,.72,.55)).normalized(); X=(el-ve*el.dot(ve)).normalized(); as_=X.cross(ve); D.pizzico=PZ; D.piega_braccio=None; a_=(p+Vector((13,11,15))*u+Vector((0,2.2,0))*math.sin(math.pi*min(1.,u*2))*.5,as_,ve); D.presa(v3(*a_[0]),d9(as_),d9(ve),0.,1.-.6*h5(i,8.4,9.4)); D.piega_braccio=tuple(d9(el)); D.presa(v3(*a_[0]),d9(as_),d9(ve),0.,1.-.6*h5(i,8.4,9.4)); allunga9(D,44.)
        vedi5(D.O,.6<i<15.)
        vis=14.<i<37.2; vedi5(D2.O,vis)
        if vis: a=math.radians(20-380*va5(i,19.4,31.)); q_=Vector((1.72*(math.cos(a)-1),0,-1.72*math.sin(a))); u=lon5(pi0+q_,(20,10,10),1-h5(i,13.9,19.2) if i<25 else h5(i,31.2,37.4),1.15); D2.posa(qi,tra5(*(q_+Vector((20,10,10))*u)),.1*min(1.,u))
    return dict(n=47.5,anim=anim,camp=8,lastra=48,mobili=GP+D.O+D2.O+L.O,mar=.03,fuori_no=('mano','guarnizione_alta'))
def rimonta5(aperti=False):
    Z=chiusi5(bagno_e02(C18),not aperti); buco18(Z); G=Gomma18(False); L=Mano9('left'); D=Mano9('right'); D.pmin=.8; ST=[(57,62.4),(65.6,70.6)]; SU=[(71.4,76.4),(79.6,84.6)]; pa=(A2-A1)/360.
    def dove(i): e=h5(i,4.,30.5); av=13*(1-va5(i,6.,28.))**1.15; r=6.5*math.sin(va5(i,16.,28.)*3*math.pi)*(16<i<28); return sif5(av,3.6*(1-h5(i,29.5,37.)),r)
    KL=[sin5(0),sin5(110)]
    KD=[tub5(0,z=14.2),tub5(37.6,z=14.2),tub5(38.4,.4,.6,z=14.2),tub5(41.,.35,.6,0,z=13.4,arco=(3,-1,2)),tub5(41.6,.8,.1,0,z=13.4),tub5(48.6,.8,.1,0,z=5.2),tub5(49.6,.35,.8,0,z=6.4),
        ghi5(54.,A2,.45,.7,(8,1,3),GIU18),ghi5(54.8,A2,1.,0.,giu=GIU18),ghi5(56.8,A2,1.),ghi5(57.,A2),ghi5(62.4,A1),ghi5(63.,A1,.45,.5),ghi5(65.,A2,.45,.5),ghi5(65.6,A2),ghi5(70.6,A1),ghi5(71.,A2),ghi5(71.4,A2),ghi5(76.4,A1),ghi5(77.,A1,.45,.5),ghi5(79.,A2,.45,.5),ghi5(79.6,A2),ghi5(84.6,A1),ghi5(85.4,A1,.45,.5),ghi5(87.6,A2,.45,.5),ghi5(88.4,A2),ghi5(89.,A2),ghi5(95.,A2-45),ghi5(96.4,A2-45,.4,.7),fuo5(102.)]
    def anim(f):
        i=f/1.25; M=dove(i); g=GIRI18-pa*sum(h5(i,a,b) for a,b in ST) if i<70.9 else 2*pa-pa*sum(h5(i,a,b) for a,b in SU)-.125*h5(i,89.,95.); giu=(GIU18-GIRI18*PASSO18)*(1-h5(i,54.8,56.8)) if i<70.9 else 0.; av=max(0.,M.translation.z) if False else 13*(1-va5(i,6.,28.))**1.15; ros=max(0.,min(8.2,8.2-8.2*h5(i,41.6,48.6))); metti5(Z,M,(g,max(0.,g)*PASSO18+giu),ros)
        G.posa(fuori=.10*math.sin(math.pi*va5(i,16.,28.)),giro=2.5*math.sin(va5(i,16.,28.)*3*math.pi)); muove5(L,i,KL,dove); muove5(D,i,KD,dove); vedi5(D.O,i<101.6)
    return dict(n=128.75,anim=anim,camp=8,lastra=48,mobili=Z.oggetti(*PZ18)+[G.o]+L.O+D.O,mar=.03,fuori_no=('mano',)+tuple(PZ18))
@ripresa
def e05_rimonta(): return rimonta5()
@ripresa
def e05_ottavo(): d=rimonta5(True); an=d['anim']; return dict(d,n=18.75,anim=lambda f: an(f+88*1.25))
@ripresa
def e05_perde():
    Z=bagno_e02(C18); buco18(Z); Gomma18(False); L=Mano9('left'); D=Mano9('right'); D.pmin=.8; lat=lambda i,g,st=1.,via=0.,arco=(0,0,0): K5(i,(0,YA18,20.6),N5,ang9(g),2.66,st,ED5,0,arco,via,pz=-1.4); g1,g2=54,12
    KL=[sin5(0),sin5(60)]; KD=[fuo5(0,(34,16,34),ED5),lat(6.,g1,.45,.8),lat(7.,g1),lat(13.,g2),lat(14.,g2,.45,.7),tub5(18.,.4,.7,0,z=11.,arco=(2,-1,3)),tub5(19.,1.,0.,0,z=11.),tub5(20.,1.,0.,0,z=11.),tub5(26.,1.,0.,0,z=10.),tub5(27.4,.4,.7,0,z=10.),lat(31.6,g2,.45,.7,(2,-1,3)),lat(32.6,g2),lat(33.4,g2),lat(40.,g1+3),lat(41.2,g1+3,.4,.8),fuo5(47.,(34,16,34),ED5)]
    def anim(f):
        i=f/1.25; metti5(Z,Matrix.Identity(4),(0.,0.),0.,h5(i,20.,26.),-(g1-g2)*h5(i,7.,13.)+(g1-g2+3)*h5(i,33.4,40.)); muove5(L,i,KL); muove5(D,i,KD); vedi5(D.O,.3<i<46.7)
    return dict(n=60,anim=anim,camp=8,lastra=48,mobili=Z.oggetti(*PZ18)+L.O+D.O,mar=.03,fuori_no=('mano',)+tuple(PZ18))
# ---------- la ghiera dura: prima il panno con l'aceto, poi due mani, poi il seghetto ----------
class Panno5:
    def __init__(s,R=3.0,L=22.,H=6.0):
        s.f=Fascia(R=R,L=L,H=H); s.o=s.f.o; m=mat('panno5',c=(.62,.60,.50),r=.55,coat=.15)[0]; s.o.data.materials.clear(); s.o.data.materials.append(m); s.o['nome']='panno'; k=s.o.modifiers.new('spesso','SOLIDIFY'); k.thickness=.32*K; k.offset=1.
    def posa(s,M,avvolta,giro=0.): s.o.matrix_world=Matrix.Identity(4); s.f.posa((0,0,0),avvolta,giro); s.o.matrix_world=W0@M@W9i
@ripresa
def e05_dura():
    Z=chiusi5(bagno_e02(C18)); buco18(Z); Gomma18(True); L=Mano9('left'); D=Mano9('right'); D3=Mano9('right'); PA=Panno5(); M1=Matrix.Translation((0,60.2,26)); M0=Matrix.Translation((46,50,30)); vc=-60; A_,cs=attrezzo('seghetto'); OS=A_.oggetti('a.seghetto'); yt=YT5+.3; pr=lambda i,st,via=0.,g=vc: K5(i,(0,yt,26),U5,an5(g),3.15,st,(.93,-.22,.12),0,(0,0,0),via,pz=-.9)
    KP=[K5(0,(46,49,30),U5,an5(vc),3.15,.4,ED5,via=1.,pz=-.9),pr(5.,.4,1.2),pr(7.,1.),pr(9.5,1.,0.,vc-26),pr(12.,1.),pr(13.4,.35,1.4),fuo5(18.)]; KV=[fuo5(19.5),pr(22.4,.4,1.2),pr(23.6,1.),K5(28.,(50,48,30),U5,an5(vc),3.15,.9,ED5,via=.4,pz=-.9)]
    alt=lambda i,st,via=0.: K5(i,(0,66.4,26),U5,an5(196),2.35,st,(-.66,-.20,.72),0,(0,0,0),via); KA=[K5(28.,(-26,58,48),U5,an5(196),2.35,.3,(-.66,-.20,.72)),alt(32.,.4,.8),alt(33.2,1.),alt(45.4,1.),alt(46.4,.4,.8),K5(52.,(-28,56,50),U5,an5(196),2.35,.3,(-.66,-.20,.72))]
    gh=lambda i,a,st=1.,via=0.: K5(i,(0,57.9,26),U5,an5(a),RA5,st,(.93,-.24,.08),0,(0,0,0),via,pz=-.9); KG=[fuo5(28.),gh(32.6,A1,.45,.8),gh(33.8,A1),gh(45.,A1+34),gh(46.2,A1+34,.4,.8),fuo5(52.)]

    P0=Vector((.84,60.15,28.57)); fu=Vector((.30,.25,.92)).normalized(); la=Vector((-.885,.437,.167)); la=(la-fu*la.dot(fu)).normalized(); TA=Matrix((la,fu,la.cross(fu))).transposed().to_4x4(); hm=Vector((-26.8,3.4,0))
    def anim(f):
        i=f/1.25; panno=i<27.9; [vedi5(O,False) for O in (L.O,D.O,D3.O,OS)]
        k=h5(i,0,5) if i<19 else 1-h5(i,23.8,28.); av=.16+.68*h5(i,5.,7.) if i<19 else .84-.60*h5(i,22.6,24.); PA.o.hide_render=not(.1<i<27.9); 
        if panno: PA.posa(MI18(M0,M1,k),av,90-vc-180+(26*(h5(i,7,9.5)-h5(i,9.5,12)) if i<19 else 0)); vedi5(D.O,.1<i<17.8 or 19.7<i<27.8); muove5(D,i,KP if i<18.6 else KV)
        g=34/360.*h5(i,34.5,45.) if 28<=i<52.5 else 34/360.*(i>=52.5); metti5(Z,Matrix.Identity(4),(g,g*PASSO18))
        if 28.<i<52.2: vedi5(L.O+D.O,True); muove5(L,i,KA); muove5(D,i,KG)
        if i>=52.5:
            vedi5(L.O,True); muove5(L,i,[sin5(52,lega=0),sin5(90,lega=0)]); OF=fu*24-la*40+Vector((6,27,0)); u=lon5([P0,P0+la*7.+TA.to_3x3()@hm],OF,1-h5(i,52.8,59.8) if i<70 else h5(i,80.3,87.),1.05); s=6.*math.sin(va5(i,60.,80.)*5*2*math.pi)*(60<i<80); fo=.95*va5(i,60.,80.); T=Matrix.Translation(P0+fu*(.12-fo)+la*(7.+s)+OF*u)@TA; cs.matrix_basis=W0@T; vedi5(OS+D3.O,52.9<i<86.9)
            h=T@hm; as_=(T.to_3x3()@Vector((.10,.995,0))).normalized(); ve=(T.to_3x3()@Vector((0,0,1))).normalized(); el=Vector((.84,-.42,.34)).normalized()
            for k_ in (0,1): D3.piega_braccio=None if k_==0 else tuple(d9(el)); D3.presa(v3(*h),d9(as_),d9(ve),1.35,1.)
            allunga9(D3,44.)
        ta.hide_render=i<61; ta.matrix_world=W0@Matrix.Translation(P0-fu*max(0.,.95*va5(i,60.,80.))*.5+fu*.06)@TA; ta.scale=(1.,1.,1.)
    ta=scatola('taglio5',(0,0,0),(.20,.055,.009),mat('taglio5',c=(.012,.012,.012),r=.9)[0]); ta['nome']='sifone.ghiera_alta'
    return dict(n=110,anim=anim,camp=8,lastra=48,mobili=Z.oggetti(*PZ18)+[PA.o,ta]+OS+L.O+D.O+D3.O,mar=.03,fuori_no=('mano','seghetto','panno')+tuple(PZ18))
@ripresa
def e05_sapone():
    Z=chiusi5(bagno_e02(C18)); buco18(Z); G=Gomma18(True); L=Mano9('left'); D=Mano9('right'); D2=Dita5('right'); D.pmin=.8; pi0=np.array([1.80*math.cos(math.radians(10)),YA18+1.80*math.sin(math.radians(10)),.70]); qi=indice5(D2,pi0,(-.90,-.16,-.40),(-.35,.86,-.36),(-.90,-.38,0.),(12,-32,12),unione5(tronco5((0,YA18,0),(0,0,1),1.62,-5,30.),lambda P: piano5(P)-.38,tronco5((7.5,55,0),(0,0,1),1.75,0,6.3)),'indice sul bordo'); rg=np.random.default_rng(9); an=np.radians(np.linspace(86,-86,64)); PS=np.c_[1.75*np.cos(an)+rg.normal(0,.12,64),YA18+1.75*np.sin(an)+rg.normal(0,.12,64),.45+rg.uniform(-.05,.35,64)]; S=Schiuma5(PS,np.c_[np.cos(an),np.sin(an),0*an+.4],(.10,.26))
    def dove(i): return sif5(4.2*va5(i,57.,72.)**1.3,0.,6.*math.sin(va5(i,54.5,72.)*4*math.pi)*(54.5<i<72))
    ro=lambda i,z,st=1.,via=0.,arco=(0,0,0): K5(i,(0,YA18,z),N5,ang9(44),3.6,st,ED5,0,arco,via,pz=-1.6); KD=[fuo5(0,(34,18,28),ED5),ro(5.,2.2,.45,.9),ro(6.4,2.2),ro(14.,9.2),ro(15.2,9.2,.4,.9),fuo5(20.,(34,18,34),ED5),fuo5(48.6,(34,18,34),ED5),tub5(53.,.4,.8,0,z=14.6),tub5(54.4,1.,0.,1,z=14.6),tub5(80,1.,0.,1,z=14.6)]
    def anim(f):
        i=f/1.25; M=dove(i); metti5(Z,M,(GIRI18,GIU18),7.*h5(i,6.4,14.)); G.posa(fuori=.35*h5(i,57.,72.)); muove5(L,i,[sin5(0),sin5(90)],dove); vis=.2<i<19.8 or 48.8<i; vedi5(D.O,vis); muove5(D,i,KD,dove) if vis else None; S.posa(va5(i,27.,42.))
        vis=20.8<i<48.2; vedi5(D2.O,vis)
        if vis: a=84-168*va5(i,26.5,42.); u=1-h5(i,20.6,26.)+h5(i,42.6,48.4); q=(1.80*math.cos(math.radians(a)),YA18+1.80*math.sin(math.radians(a)),.70); D2.posa(qi,tra5(12*u,-26*u,10*u)@gira5(pi0,q,.5*(a-10)),.1*u,segue=.5)
    return dict(n=91.25,anim=anim,camp=8,lastra=48,mobili=Z.oggetti(*PZ18)+[G.o]+S.O+L.O+D.O+D2.O,mar=.03,fuori_no=('mano','schiuma5')+tuple(PZ18))
# ---------- la doccia, la porta (la bacinella che va sotto è e08_bacinella, quella che si vuota nel water è e08_versa) ----------
def manico5(O):
    V=[]
    for o in O:
        if o.type!='MESH': continue
        P=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',P); P=P.reshape(-1,3); M=np.array(o.matrix_world); P=P@M[:3,:3].T+M[:3,3]; V.append(np.c_[P[:,0],P[:,2],-P[:,1]]/K)
    P=np.vstack(V); y1=P[:,1].max(); q=P[P[:,1]>y1-.9]; r=max(.5,min(1.2,(q[:,2].max()-q[:,2].min())/2)); return Vector(((q[:,0].min()+q[:,0].max())/2,y1-r,(q[:,2].min()+q[:,2].max())/2)),float(r)
CV5=eval(_os.environ.get('CAMV5','((58,36,124),(3,2.5,-5),40,12,(-2,0,0))'))
@ripresa
def e05_versa():
    for q in ('nuove10.py','piletta_vera.py'): exec(compile(open('/home/claude/corso/lezioni/E10/'+q).read(),q,'exec'),globals())
    S=casa10(CV5,doccia=False,sotto=False); S.P['griglia'].hide_render=True; w=S.P['acqua']; Mw=w.matrix_world.copy(); y0=YB+.38; A_,c=attrezzo('brocca'); bpy.context.view_layer.update(); hm,hr=manico5(A_.oggetti('a.brocca')); print('manico',tuple(round(x,2) for x in hm),round(hr,2),flush=True); g,pg=getto10(S.D,XP+.3,-1.5,9.5,-9.,.85); T=acqua_tubo(S.D,.55); T=[q for q in (T if isinstance(T,(list,tuple)) else [T]) if hasattr(q,'hide_render')]; L=Mano9('left'); el=Vector((-.60,.16,.78)).normalized()
    def anim(f):
        a=sm(fra(f,3,18)); r=sm(fra(f,18,28)); s=sm(fra(f,66,76)); v=sm(fra(f,76,90)); k=fra1(f,30,60); on=26<f<72; w.matrix_world=Matrix.Translation(v3(0,y0,0))@Matrix.Diagonal((1,1,max(.02,k),1))@Matrix.Translation(-v3(0,y0,0))@Mw; w.hide_render=k<.02; [setattr(q,'hide_render',not 52<f<82) for q in T]
        M=Matrix.Translation((XP-.5-38*(1-a)-42*v,10.2+16*(1-a)+20*v,-1.5+10*(1-a)+12*v))@Matrix.Rotation(math.radians(44-80*r*(1-s)),4,'Z'); c.matrix_basis=W0@M; g.hide_render=not on
        if on: pg(f)
        R3=M.to_3x3(); h=M@hm; as_,ve=R3@Vector((1,0,0)),R3@Vector((0,1,0)); L.piega_braccio=None; X=L.presa(v3(*h),d9(as_),d9(ve),max(.8,hr),1.); n=Vector(X[:3,:3]@np.array([0,1.,0])).normalized(); b=Vector(d9(el)); an=n.angle(b); b=b if an<math.radians(58) else Matrix.Rotation(math.radians(58),3,n.cross(b).normalized())@n; L.piega_braccio=tuple(b); L.presa(v3(*h),d9(as_),d9(ve),max(.8,hr),1.); allunga9(L,50.)
    return dict(n=98,anim=anim,camp=10,lastra=80,mobili=A_.oggetti('a.brocca')+[g,w]+T+L.O,mar=.02,fuori_no=('mano','brocca'))
CD5=eval(_os.environ.get('CAMD5','((52,132,196),(15,103,0),44,9,(20,106,4))'))
@ripresa
def e05_porta():
    exec(compile(open('/home/claude/corso/lezioni/comuni/porta.py').read(),'porta.py','exec'),globals()); A,_,gira=porta_c(CD5); ma=[o for o in A if o.name.startswith('maniglia9')]; bpy.context.view_layer.update(); gira(0.); bpy.context.view_layer.update()
    P=[]
    for o in ma: V=np.array([(o.matrix_world@v.co)[:] for v in o.data.vertices])/K; V=np.c_[V[:,0],V[:,2],-V[:,1]]; P.append((V[:,2].max(),o,V))
    _,le,V=max(P,key=lambda q: q[0]); q=V[V[:,2]>V[:,2].max()-2.3]; c0=Vector(((q[:,0].min()+q[:,0].max())/2,q[:,1].mean(),q[:,2].mean())); B=(W9i@le.matrix_world).inverted() if False else le.matrix_world.inverted(); print('maniglia',tuple(round(x,1) for x in c0),flush=True); D=Mano9('right'); el=Vector((.30,-.34,.89)).normalized()
    def anim(f):
        i=f/1.25; gira(1-h5(i,6.5,33.)); bpy.context.view_layer.update(); T=W9i@(le.matrix_world@B)@W0; R3=T.to_3x3(); u=lon5(T@c0,(14,-14,34),1-h5(i,0.,6.) if i<20 else h5(i,34.2,41.),.95); c=T@c0+Vector((14,-14,34))*u; as_,ve=R3@Vector((-1,0,0)),R3@Vector((0,.72,.70)); st=.35+.65*h5(i,4.6,6.2)-.65*h5(i,33.6,34.8); D.piega_braccio=None; X=D.presa(v3(*c),d9(as_),d9(ve),1.1,st); n=Vector(X[:3,:3]@np.array([0,1.,0])).normalized(); b=Vector(d9(el)); an=n.angle(b); b=b if an<math.radians(58) else Matrix.Rotation(math.radians(58),3,n.cross(b).normalized())@n; D.piega_braccio=tuple(b); D.presa(v3(*c),d9(as_),d9(ve),1.1,st); allunga9(D,110.); vedi5(D.O,.1<i<40.9)
    return dict(n=52,anim=anim,camp=8,lastra=56,mobili=A+D.O,mar=.02,fuori_no=('mano','porta9'))
# ---------- la fila: tutto quello che si usa nel filmato, e la bacinella rossa come nelle riprese ----------
def _pezzo5(file,da,a): s=open(file).read(); exec(compile(s[s.index(da):s.index(a)],'pezzo5','exec'),globals())
if 'bacinella18' not in globals(): _pezzo5('/home/claude/corso/lezioni/E01/nuove18.py','def bacinella18():',"_F18['fila_attrezzi']('e01_attrezzi'")
_pezzo5('/home/claude/corso/lezioni/O06/nuove18.py','def gruppo18(',"fila_attrezzi('o06_attrezzi'")
def aceto5_cm(D,e):
    ve=mat('aceto_v5',c=(.80,.72,.42),r=.10,coat=.5)[0]; et=mat('aceto_e5',c=(.86,.82,.68),r=.6)[0]; ro=mat('aceto_t5',c=(.55,.03,.025),r=.35)[0]; ve2=mat('aceto_f5',c=(.10,.30,.08),r=.6)[0]; B=[(0,3.3,3.3,2.),(.4,3.7,3.7,2.),(14.,3.7,3.7,2.),(16.5,3.2,3.2,2.),(19.,1.7,1.7,2.),(22.5,1.45,1.45,2.)]; corpo_cm('aceto5',B,ve,'aceto5',64,40,e); lar=lambda y: float(np.interp(y,[b[0] for b in B],[b[1] for b in B])); [corpo_cm('aceto5',[(y,lar(y)+s,lar(y)+s,2.) for y in np.linspace(a,b,7)],m,'aceto5',64,40,e) for a,b,m,s in ((3.,12.,et,.035),(3.6,4.4,ve2,.055),(10.6,11.4,ve2,.055))]; corpo_cm('aceto5',[(22.4,1.6,1.6,2.),(24.6,1.55,1.55,2.),(24.9,1.3,1.3,2.)],ro,'aceto5',48,40,e)
fila_attrezzi('e05_attrezzi',['guanti','occhiali',('bacinella',bacinella18,dict(dritto=True)),'cacciavite_taglio','torcia','straccio','brocca',('detersivo',_in_piedi_fila(detersivo18_cm),dict(dritto=True)),'carta',_GR18('dura5',('aceto5',_in_piedi_fila(aceto5_cm),dict(dritto=True)),'panno','seghetto'),('gomma_nuova_m',gomma_fila18,dict(dritto=True))])
