
def torcia27():
    A_,c=attrezzo('torcia'); O=[o for o in A_.oggetti('a.torcia') if o.type=='MESH']; l=torcia_luce((0,60,0),(0,0,0),1.) or bpy.data.objects.new('l27',bpy.data.lights.new('l27','SPOT')); l.data.spot_size=math.radians(30); l.data.shadow_soft_size=.12
    def posa(p,verso,forza=1.):
        p=Vector(p); y=-(Vector(verso)-p).normalized(); x=Vector((0,1,0)).cross(y).normalized(); M=Matrix((x,y,x.cross(y))).transposed().to_4x4(); c.matrix_basis=W0@Matrix.Translation(p-y*6.)@M; q=p-y*.8; l.location=v3(*q); l.rotation_euler=(v3(*verso)-v3(*q)).to_track_quat('-Z','Y').to_euler(); l.data.energy=max(.001,forza); return p+y*8.2,-y
    return O,posa
G27=((20,175,170),(4,-16,80),44,9,(0,-24,78))
def guarda27(acqua_a,tinge):
    Z=cortile27(G27,aperto=True,acqua_a=acqua_a,recinto=False); T_=transenna(); [bpy.data.objects.remove(T_[k]) for k in (2,3,6)]; torcia_luce((30,120,150),(0,-40,78),tinge*.42); O,po=torcia27(); D=Mano27('right')
    def anim(f):
        i=f/1.25; v=1-h7(i,1.,12.); p=Vector((25.,30.,117.))+Vector((62,20,44))*v; m=Vector((-3,min(-20.,acqua_a if acqua_a is not None else -60.),80))+Vector((26*v,0,14*v))+Vector((9*math.sin(va27(i,12.,22.)*2*math.pi),0,5*math.sin(va27(i,12.,22.)*4*math.pi)))*(1 if i>12 else 0); c,a=po(p,m,tinge*1.5*(1-v)); tira27(D,c,a,None,2.12,1.,(.72,.42,.55),46.,50.); [setattr(o,'hide_render',i<1.) for o in O]; vede27(D,i>1.)
    return dict(n=30,anim=anim,camp=12,lastra=60,mobili=O+D.O,mar=.03,fuori_no=('mano','torcia'))
@ripresa
def e07_fondo(): return guarda27(-15.,160)
@ripresa
def e07_vuoto2(): return guarda27(-69.6,260)
# ---------- la scopetta ----------
def scopetta27_cm(D,e):
    le=(globals().get('legno_c') or _spazio_fila('parete.py')['legno_c'])('legno_sc27',(.36,.20,.09),(.56,.36,.18),0,.45,.15); scatola_cm('scopetta7',(0,6.1,0),(4.4,2.2,17.),le,'scopetta7',.6,e); q=tubo(curva([Vector(p) for p in ((0,6.3,7.),(0,7.6,11.),(0,11.5,19.),(0,15.6,27.))],.6,2.),[1.5,1.35,1.2,1.25,1.4,1.55,1.5,1.2] if False else 1.35,24,le,'scopetta7'); q['nome']='scopetta7'; q.parent=e; q.matrix_parent_inverse=Matrix.Identity(4); se=mat('scop_s27',c=(.075,.062,.05),r=.8)[0]; rg=np.random.default_rng(6); V=[]; F=[]
    for i in range(6):
        for j in range(24):
            x,z=-1.7+3.4*i/5,-7.8+15.6*j/23; c=len(V); dx,dz=rg.normal(0,.28)+.18*(i-2.5),rg.normal(0,.3)
            for y,r in ((5.1,.20),(2.4,.25),(rg.uniform(0,.2),.30)): u=(5.1-y)/5.1; V+=[(x+dx*u+r*math.cos(a),y,z+dz*u+r*math.sin(a)) for a in np.arange(6)*math.pi/3]
            F+=[(c+q_*6+p,c+q_*6+(p+1)%6,c+(q_+1)*6+(p+1)%6,c+(q_+1)*6+p) for q_ in (0,1) for p in range(6)]+[tuple(c+12+p for p in range(6))]
    rete_cm('scopetta7',V,F,se,'scopetta7',40,e)
CO27=eval(_v7('CAM7B','((34,82,206),(3,-3,97),44,9,(0,0,104))'))
@ripresa
def e07_bordo():
    Z=cortile27(CO27,aperto=True,recinto=False); T_=transenna(); [bpy.data.objects.remove(T_[k]) for k in (2,3,6)]; rg=np.random.default_rng(3); sa=[mat('sasso7%d'%i,c=c,r=.9)[0] for i,c in enumerate(((.33,.30,.26),(.22,.19,.15),(.45,.42,.37),(.10,.07,.045)))]; G=[]; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1.); me=bpy.data.meshes.new('sas7'); bm.to_mesh(me); bm.free()
    for i in range(60):
        q=bpy.data.objects.new('sasso7',me.copy()); W=np.array([v.co for v in q.data.vertices]); W*=(1+rg.normal(0,.17,len(W)))[:,None]; q.data.vertices.foreach_set('co',W.astype(np.float32).ravel()); q.data.materials.append(sa[i%4]); bpy.context.scene.collection.objects.link(q); s=rg.uniform(.18,.62)*(1. if i%5 else 1.5); q.scale=(s*K,s*K,s*K*.7); q['nome']='sassi7'; G.append((q,rg.uniform(-27,25),rg.uniform(105.2,108.6),s,rg.uniform(0,1),rg.uniform(0,6)))
    e=vuoto_cm('scop27'); e.matrix_basis=W0.copy(); scopetta27_cm(None,e); OS=list(e.children); D=Mano27('right'); KX=((7.,-31.),(19.,-8.),(22.,-13.),(34.,12.),(37.,7.),(51.,40.)); hx=np.array([0,.36,.93]); hx/=np.linalg.norm(hx)
    def dove(i): x=KX[0][1] if i<7 else KX[-1][1]; x=next((mix(a[1],b[1],sm((i-a[0])/(b[0]-a[0]))) for a,b in zip(KX,KX[1:]) if a[0]<=i<=b[0]),x); return x,2.6*(math.sin(math.pi*va27(i,19.,22.))+math.sin(math.pi*va27(i,34.,37.)))
    sp=lambda i: max(dove(j)[0] for j in np.r_[np.arange(7.,min(i,51.)+.01,.5),7.,i if i<51 else 51.]) if i>7 else -99.
    def anim(f):
        i=f/1.25; x,su=dove(i); v=1-h7(i,.5,6.6)+h7(i,52.,60.); p=Vector((x,.35+su,108.4))+Vector((10,20,44))*v; e.matrix_basis=W0@Matrix.Translation(p)@gx9(-7+5*math.sin(i*.9)*(v<.02),'Z'); [setattr(o,'hide_render',v>.985) for o in OS]
        c=p+Vector((0,12.6,21.2)); tira27(D,c,-Vector(hx.tolist()),None,1.52,1.,(.58,.44,.68),46.,54.); vede27(D,v<.985); fr=sp(i)+2.8
        for q,x0,z0,s,u,g in G: d=max(0.,fr-x0) if i>7 else 0.; d=min(d,30+30*u,64-x0) if d>0 else 0.; q.location=v3(x0+d,s*.62+.36*(x0+d<27.9)+.02+.35*math.sin(d*1.3)**2*(d>0)*(i<52),z0+min(9.,d*.16*(.4+u))); q.rotation_euler=(g+d*.4,g*2,d*.3)
    return dict(n=80,anim=anim,camp=8,lastra=44,mobili=OS+[g[0] for g in G]+D.O,mar=.02,fuori_no=('mano','scopetta7'))
# ---------- si lava tutto: prima la canna dell'acqua sopra il pozzetto, poi il secchio con la candeggina ----------
_SB=open('/home/claude/corso/lezioni/M05/serbatoio_film.py').read(); exec(compile(_SB[_SB.index('class FiloSB'):_SB.index('CCA_SB=')],'filo_sb','exec'),globals())
if 'cil' not in globals(): exec(compile((lambda s: s[s.index('def cil('):s.index('\ndef ',s.index('def cil(')+9)])(open('/home/claude/corso/lezioni/comuni/parete.py').read()),'cil','exec'),globals())
if 'lungo_' not in globals():
    def lungo_(o,a,b): a,b=Vector(v3(*a)),Vector(v3(*b)); o.matrix_world=Matrix.Translation(a)@Vector((0,0,1)).rotation_difference((b-a).normalized()).to_matrix().to_4x4(); return o
if 'Spruzzi' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/acque.py').read(),'acque.py','exec'),globals())
def candeggina27(p):
    Z=importa('A09',solo=('cas.candeggina',)); O=[o for o in Z.oggetti('cas.candeggina') if o.type=='MESH']; bpy.context.view_layer.update(); V=np.vstack([(np.array([v.co[:] for v in o.data.vertices])@np.array(o.matrix_world)[:3,:3].T+np.array(o.matrix_world)[:3,3])/K for o in O]); c=(V.min(0)+V.max(0))/2; T=Matrix.Translation(v3(p[0]-c[0],p[1]-V[:,2].min(),p[2]+c[1])); 
    for o in O: M=o.matrix_world.copy(); o.parent=None; o.matrix_world=T@M; o['nome']='candeggina5'
    return O
CL27=eval(_v7('CAM7L','((22,104,214),(-9,12,104),44,9,(-4,14,100))'))
@ripresa
def e07_lava():
    Z=cortile27(CL27,aperto=True,recinto=False); T_=transenna(); [bpy.data.objects.remove(T_[k]) for k in (2,3,6)]; torcia_luce((30,120,150),(0,-40,78),90); A_,ca=attrezzo('pappagallo'); K_=[o for o in A_.oggetti('a.pappagallo') if o.type=='MESH']; L,D=Mano27('left'),Mano27('right'); an=acqua(sporca=.06,nome='acqua_c27',tinta=(.86,.93,.94)); S=Secchio27(an); PS=Vector((-40,0,117)); S.posa(PS,0.,15.); BO=candeggina27((-10,0,131)); J=FiloSB(acqua(sporca=.05,nome='getto_l27',tinta=(.90,.95,.97)),'acqua',.46,n=60,apre=2.1,mosso=.10); J2=FiloSB(acqua(sporca=.40,nome='cola_l27',tinta=(.52,.47,.38)),'acqua',.42,n=44,apre=.7,mosso=.22); SP=Spruzzi(40,5,(.08,.20)); ve=mat('gomma_v27',c=(.03,.22,.08),r=.42)[0]; gi=mat('ugello27',c=(.62,.40,.03),r=.4)[0]; U=cil('ugello27',[(.001,0),(.62,0),(.78,.25),(.86,2.2),(1.18,2.9),(1.30,3.4),(1.30,12.4),(1.12,13.2),(.001,13.2)],gi,36); T=CavoV([(0,0,0),(0,10,5),(5,40,20),(10,60,30)],1.05,ve,'tubo_g5',n=18,q=150); [o.__setitem__('nome','tubo_g5') for o in (U,T.o)]
    pinz=lastra9(0,6.6,.78); rg=np.random.default_rng(8); FA=[]; mm=mat('melma_l27',c=(.095,.070,.040),r=.40,coat=.2)[0]
    for i in range(26): g=grumo(.030+.040*rg.random(),70+i*1.3,'pappagallo'); g.data.materials.clear(); g.data.materials.append(mm); g.hide_render=False; t=rg.random(); FA.append((g,Vector((rg.uniform(-7,1.4),rg.uniform(-.55,.55),rg.uniform(-2.6,2.3))),t,rg.uniform(0,6)))
    schi=[]; ms=mat('schiuma27',c=(.88,.89,.90),r=.35,sss=.2)[0]
    for i in range(44): o=goccia_mesh('acqua'); o.data=o.data.copy(); o.data.materials.clear(); o.data.materials.append(ms); a,r=rg.uniform(0,6.28),10.2*math.sqrt(rg.uniform(.02,1)); schi.append((o,a,r,rg.uniform(.5,1.3)))
    def posto(i):
        v=1-h7(i,-.4,5.8)+h7(i,60.,67.); a=Vector((-1.,29.,92.)); b=PS+Vector((.5,36.,0)); k=h7(i,34.,42.5); giu=16.5*h7(i,42.5,45.5)*(1-h7(i,57.,60.))+3.2*math.sin(va27(i,46.,57.)*6*math.pi)*(46<i<57); p=a.lerp(b,k)+Vector((0,-giu+4*math.sin(math.pi*k),0))+Vector((-62,8,62))*v
        X=Vector((.42*(1-k)+.06,-.95,-.10)).normalized(); Y=Vector((-.10,.12,.98)); Y=(Y-X*Y.dot(X)).normalized(); R=Matrix((X,Y,X.cross(Y))).transposed().to_4x4(); return Matrix.Translation(p)@gx9(16*math.sin(va27(i,8.,29.)*4*math.pi)*(i<30),'Y')@R,v
    def anim(f):
        i=f/1.25; M,v=posto(i); ca.matrix_basis=W0@M@Matrix.Translation((12.6,0,0)); T3=M@Matrix.Translation((12.6,0,0)); [setattr(o,'hide_render',v>.985) for o in K_]; j=(M.to_3x3()@Vector((-1,0,0))).normalized(); zz=(M.to_3x3()@Vector((0,0,1))).normalized(); n_=(M.to_3x3()@Vector((0,1,0))).normalized(); su_=zz if j.cross(zz).dot(n_)>0 else -zz; L.forma=pinz; L.fid='pinza7'; L.u0=.9; L.pa=150; tira27(L,M@Vector((0,0,0))+su_*3.3,j,su_,.9,1.,(-.34,.30,.89),46.,56.); vede27(L,v<.985)
        for g,q,t,a in FA: w=1-h7(i,7+17*t,10.5+17*t); g.hide_render=w<.03 or v>.985; s=.030+.040*t; g.scale=(s*w*1.3,s*w,s*w*.7); g.location=v3(*(T3@q)); g.rotation_euler=(a,a*2,a)

        vd=1-h7(i,.5,6.)+h7(i,31.,38.5); on=1. if 6.4<i<30.5 else 0.; p=Vector((23.,33.,115.))+Vector((36,8,56))*vd; tg=T3@Vector((-2.4+2.6*math.sin(i*.55),0,0)) if on or i<7 else Vector((4,17,90)); d=tg-p; t=d.length/520.; w=d/t+Vector((0,490*t,0)); r=w.normalized(); U.matrix_world=Matrix.Translation(v3(*(p-r*.4)))@Vector((0,0,1)).rotation_difference(Vector(d9(-r))).to_matrix().to_4x4(); J.posa(f,tuple(p),tuple(w),tg.y,on,min(1.,max(.05,(i-6.4)/1.6)),min(1.,max(0.,(i-29.)/1.6))); SP.posa(f,(tg.x,tg.y,tg.z),on,6.); J2.posa(f,(tg.x-1.5,tg.y-3.,tg.z),(-9,-20,-3),-60.,on*.85*(i>8),min(1.,max(.05,(i-8.)/3.)),min(1.,max(0.,(i-29.5)/3.)))
        g_=p-r*8.2; tira27(D,g_,r,None,1.42,1.,(.44,.26,.86),46.,56.); e_=p-r*13.2; T.posa([tuple(e_-r*.2),tuple(e_-r*5.+Vector((1,-1.5,1))),tuple(e_-r*11+Vector((6,-8,3))),tuple(e_+Vector((26,-24,12))),tuple(e_+Vector((44,-37,22)))]); [setattr(o,'hide_render',vd>.985) for o in (U,T.o)]; vede27(D,vd<.985)
        for o,a,r_,s in schi: b=a+.12*math.sin(i*.4+a)+.02*i*(43<i<60); o.location=v3(PS.x+r_*math.cos(b),15.1+.15*math.sin(i*.8+a*3)*(43<i<60),PS.z+r_*math.sin(b)); q=s*K*(1-.55*max(0.,1-math.hypot(r_*math.cos(b)-1.5,r_*math.sin(b))/5.)*(44<i<59)); o.scale=(q,q,q*.55)
    return dict(n=86.25,anim=anim,camp=8,lastra=48,mobili=K_+[g[0] for g in FA]+[U,T.o,J.o,J2.o]+SP.o+[q[0] for q in schi]+L.O+D.O,mar=.03,fuori_no=('mano','pappagallo','tubo_g5'))
# ---------- gli attrezzi in fila ----------
def guanti27(): [(lambda c: setattr(c,'matrix_basis',W0@Matrix.Translation((x,0,0))@Matrix.Rotation(math.radians(g),4,'Y')@Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Diagonal((q,1,1,1))))(attrezzo('guanto9')[1]) for x,g,q in ((-7.4,7.,1),(7.4,-7.,-1))]
def ganci27_cm(D,e):
    for x in (-15.,15.): tubo_cm7([(x,1.3,-31),(x,1.3,30)],.62,D['acc'],'ganci',e); tubo_cm7([(x-13.5,1.35,31),(x+13.5,1.35,31)],1.3,D['nero'],'ganci',e,24); scatola_cm('ganci',(x,1.3,-31.4),(3.4,1.0,1.1),D['acc'],'ganci',.12,e)
def legno27_cm(D,e): scatola_cm('legno7',(0,1.6,0),(9.2,3.2,30.),(globals().get('legno_c') or _spazio_fila('parete.py')['legno_c'])('legno27m',(.42,.27,.13),(.62,.44,.24),0,.55,.1),'legno7',.2,e)
def rotolo27_f(): O=rotolo_n27(); [posa9(o,Matrix.Translation((0,1.9,0))@Matrix.Diagonal((2.0,2.0,2.0,1))) for o in O]
def sacco27_f(): prima=set(bpy.data.objects); sacco_fila4(); [setattr(o,'matrix_basis',o.matrix_basis@Matrix.Diagonal((1.25,1.05,1.25,1))) for o in bpy.data.objects if o not in prima and o.type=='EMPTY']
def candeggina27_f(): candeggina27((0,0,0))
_SO6=open('/home/claude/corso/lezioni/O06/nuove18.py').read(); exec(compile(_SO6[_SO6.index('def gruppo18('):_SO6.index("fila_attrezzi('o06_attrezzi'")],'gruppo18','exec'),globals())
fila_attrezzi('e07_attrezzi',[('ganci',_in_piedi_fila(ganci27_cm),dict(dritto=True,gira=0)),_GR18('blocco7','cacciavite_taglio',('legno7',_in_piedi_fila(legno27_cm),dict(dritto=True,gira=0)),'mazzetta'),'torcia',('guanti',guanti27,dict(dritto=True)),('occhiali',occhiali_fila4,dict(dritto=True,tilt=17)),('sonda',_in_piedi_fila(sonda7_cm),dict(dritto=True,gira=0)),('secchio',lambda: secchio('#3d79a8'),dict(dritto=True)),'pappagallo',('nastro7',rotolo27_f,dict(dritto=True,gira=0)),('sacco7',sacco27_f,dict(dritto=True)),('scopetta7',_in_piedi_fila(scopetta27_cm),dict(dritto=True,gira=0)),('candeggina5',candeggina27_f,dict(dritto=True))],aria=5.)
