
import flusso as FX, importa as IM
exec(compile(open('/home/claude/corso/lezioni/comuni/acque.py').read(),'acque.py','exec'),globals())
SF=('sifone.corpo','sifone.fondello','sifone.canotto','sifone.ghiera_canotto','sifone.guarnizione','sifone.ghiera_alta','sifone.tubo','sifone.ghiera_tubo')
def bagno_e01(cam=None,forza=1.0,mob=False,acqua_=False,tub=None):
    Z=importa('E01',togli=('asciugamano',)+(() if mob else ('mob','cas')),nomi={'fisso':'piastrelle','muro':'piastrelle','muro_sx':'piastrelle','pavimento':'pavimento','sifone.canotto':'canotto','bocca_lavabo':'sifone.tubo','sifone.rosone':'rosone','flex_f':'flessibile','flex_f.dado':'flessibile','flex_c':'flessibile','flex_c.dado':'flessibile','lavabo.acqua':'acqua','lavabo.mulinello':'acqua'}); luce_bagno(forza=forza); Z.libera('sifone.fondello','sifone.guarnizione','bacinella')
    cr_=next((s.material for o in Z.oggetti('sifone.corpo') if o.type=='MESH' for s in o.material_slots if s.material),None)
    if cr_:
        for i in ('piletta.codolo','piletta.sotto'):
            for o in (Z.oggetti(i) if i in Z.P else []):
                for s in (o.material_slots if o.type=='MESH' else []): s.link='OBJECT'; s.material=cr_
    if acqua_: Z.mostra('lavabo.acqua')
    if tub is not None: Z.metti('bacinella',posa_cm(*tub))
    if cam: cam_cm(*cam)
    return Z
C_ALTO=((9,130,84),(0,77.5,20),42,7,(0,76,26)); C_SIF=((21,41,86),(0,47,20),47,6,(0,46,27)); C_DUE=((36,57,136),(0,29.5,21),44,8,(0,42,27)); C_FONDO=((19,36,80),(.5,41,24),52,6,(0,43,27)); TUB=(0,0,24)
def schiuma_lavabo(n=60,y=80.3,rx=16,rz=9.5,seme=3):
    rg=np.random.default_rng(seme); m,_=mat('schiuma_l',c=(.93,.93,.91),r=.3,sss=.3); me=bpy.data.meshes.new('bl'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=12,v_segments=8,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); O=[]; G=[(rg.uniform(-.8,.8),rg.uniform(-.8,.8)) for _ in range(5)]
    for i in range(n): g=G[i%5]; a,b=g[0]+rg.normal()*.10,g[1]+rg.normal()*.10; k=math.hypot(a,b); a,b=(a/k*.92,b/k*.92) if k>.92 else (a,b); r=abs(rg.normal())*.016+.008; o=bpy.data.objects.new('schiuma',me); o.scale=(r,r,r*.7); bpy.context.scene.collection.objects.link(o); O.append((o,a,b))
    return O
def lavabo_livello(Z,t,S=None):
    k=max(.02,t); r=k**.42; Z.P['lavabo.acqua'].matrix_basis=W0@Matrix.Translation((0,72.45,26))@Matrix.Diagonal((r,k,r,1))@Matrix.Translation((0,-72.45,-26))@Z.MW['lavabo.acqua']; y=72.45+7.85*k; Z.mostra('lavabo.acqua',t>.015)
    for o,a,b in S or []: o.location=v3(a*19.5*r,y+.06,26+b*12.6*r); o.hide_render=t<.03
@ripresa
def e01_piano():
    Z=bagno_e01(C_ALTO,acqua_=True); S=schiuma_lavabo()
    for o in Z.oggetti('lavabo.acqua'): o.material_slots[0].material=acqua(sporca=.52,nome='acqua_l',tinta=(.46,.47,.43))
    def anim(f): lavabo_livello(Z,.98-.13*f/70,S)
    return dict(n=62,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('lavabo.acqua')+[q[0] for q in S],mar=.03)
@ripresa
def e01_dentro():
    Z=bagno_e01(((9,49.5,80),(0,48.6,24),58,9,(0,48,27))); S=sifone_taglio(Z,1.0); m,_=mat('part_l',c=(.93,.96,.96),r=.3); me=bpy.data.meshes.new('pl'); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(m); rg=np.random.default_rng(4); O=[]; V=curva([Vector((0,0,5.95)),Vector((0,0,4.60)),Vector((.20,0,4.56)),Vector((.235,0,5.095)),Vector((.215,.16,5.118)),Vector((.06,.27,5.125))],.02,.10); L=np.concatenate([[0],np.cumsum([(b-a).length for a,b in zip(V,V[1:])])]); W=np.array([v[:] for v in V])
    for i in range(16): o=bpy.data.objects.new('particella',me); r=rg.uniform(.0055,.0085); o.scale=(r,r*.8,r); bpy.context.scene.collection.objects.link(o); O.append((o,rg.uniform(0,1),rg.uniform(-.05,.05)))
    def anim(f):
        for o,s0,l in O: q=(s0+f/96)%1*L[-1]; o.location=(np.interp(q,L,W[:,0])+l*(1 if q<1.3 else .3),-2.6-.012+np.interp(q,L,W[:,1]),np.interp(q,L,W[:,2]))
    return dict(n=60,anim=anim,camp=8,lastra=24,mobili=[o for o,_,_ in O],mar=.02)
@ripresa
def e01_capelli():
    Z=bagno_e01(((7,112,58),(0,75.5,24.6),52,6,(0,74,26))); Z.mostra('piletta.capelli',False); torcia_luce((-8,96,44),(0,72,26),26); A_,c=attrezzo('pinza_becchi')
    rg=np.random.default_rng(5); L=[]
    for i in range(170):
        n=46; lu=rg.uniform(5.,15.); t=np.linspace(0,1,n); f1,f2=rg.uniform(0,6.28,2); a1=rg.uniform(.10,.55); w=rg.uniform(1.2,3.2); ap=.10+a1*np.sin(np.pi*np.minimum(1,t*lu/9.))**.8; x=ap*np.sin(w*t*3.1+f1)+.22*np.sin(t*9+1.3)*t; z=ap*np.cos(w*t*2.7+f2)+.20*np.cos(t*7+.4)*t; y=-lu*t+(.5*np.sin(t*14+f1) if i%4==0 else 0)
        L.append([(p*.1,-q*.1,r*.1) for p,r,q in zip(x,y,z)])
    for i in range(46):
        an=rg.uniform(0,6.28); L.append(ricciolo((.02*math.cos(an),.02*math.sin(an),-.03+rg.uniform(-.02,.03)),(math.cos(an),math.sin(an),.35+rg.uniform(-.2,.5)),rg.uniform(.12,.30),i+60,20,2.6))
    H_=capelli(L,'ciocca',.0019); H_['nome']='piletta.capelli'; M_=melma_vera(); G=[zolla(rx,ry,rz,40+i,sudd=4) for i,(rx,ry,rz) in enumerate(((.040,.060,.036),(.052,.085,.045),(.036,.055,.034),(.046,.075,.040),(.030,.060,.028)))]; PZ=[(.05,-2.3,.05),(-.12,-4.6,.10),(.12,-7.0,-.06),(-.05,-9.4,.08),(.06,-11.8,0)]; [o.__setitem__('nome','piletta.capelli') for o in G]
    def anim(f):
        g=sm(fra(f,2,20)); s=min(1,max(0,fra(f,25,74))); s=s*s*(3-2*s)*.55+s*.45; y=73.6+(1-g)*17+s*37; q=Euler((math.radians(16),0,math.radians(-14)),'XYZ').to_matrix().to_4x4(); po=Vector((.1,y,26.2+(1-g)*4+s*7)); c.matrix_basis=W0@Matrix.Translation(po)@q; pc=Vector((.1+.5*math.sin(s*7)*s,73.75+s*37+.85*(1-sm(min(1,max(0,fra(f,18,26))))),26.2+s*7)); M=W0@Matrix.Translation(pc)@W0.inverted(); H_.matrix_world=M@Matrix.Rotation(.10*math.sin(s*9),4,'Y')@Matrix.Rotation(-.18*s,4,'X')
        for o,(x_,y_,z_) in zip(G,PZ): o.matrix_world=H_.matrix_world@Matrix.Translation((x_*.1,-z_*.1,y_*.1)); o.hide_render=bool(pc.y+y_<73.0)
    return dict(n=80,anim=anim,camp=10,lastra=48,mobili=A_.oggetti('a.pinza_becchi')+[H_]+G,mar=.03)
@ripresa
def e01_sifone():
    Z=bagno_e01(C_SIF); return dict(n=1,anim=lambda f:None,camp=10,lastra=48,mobili=[])
@ripresa
def e01_bacinella():
    Z=bagno_e01(C_DUE)
    def anim(f): t=sm(fra(f,3,42)); Z.metti('bacinella',posa_cm(mix(-34,TUB[0],t),0,mix(62,TUB[2],t),mix(14,0,t)))
    return dict(n=48,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('bacinella')[:1]+[o for o in Z.oggetti('bacinella') if not o.hide_render],mar=.03,ombra=(.02,.03,.02,.0))
# ---------- l'acqua del sifone che esce piano quando si allenta il fondello ----------
MEZZO=dict(n=88,giro=(4,26))
def fond_mezzo(f): t=sm(fra(f,*MEZZO['giro'])); return .5*t,.34*t
class Pozza(Specchio):
    ra=99.
    def raggio(s,y):
        R=Specchio.raggio(s,y)
        if s.ra>60: return R
        if not hasattr(s,'rug'): s.rug=np.array([rum(math.cos(a)*1.6+3,math.sin(a)*1.6,2.2,3) for a in s.th])
        return np.minimum(R,s.ra*(1+.42*s.rug))
    def allaga(s,y,f,ra,**k):
        s.ra=ra; s.posa(y,f,**k)
        if s.o.hide_render or ra>60: return
        n=len(s.o.data.vertices); V=np.empty(n*3,np.float32); s.o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); q=np.repeat(s.u[1:]**12,s.na); lib=np.tile((Specchio.raggio(s,y)>s.raggio(y)+.05).astype(float),s.nr-1); q=q*lib; V[1:,2]=V[1:,2]*(1-q)+.56*K*q; s.o.data.vertices.foreach_set('co',V.ravel()); s.o.data.update()
_PC=Pozza
class _ScegliP:
    def __call__(s,*a,**k): return PozzaT(*a,**k) if isinstance(a[0],tuple) else _PC(*a,**k)
Pozza=_ScegliP()
def tinta_melma(nome='acqua_n',sporca=.80): return acqua(sporca=sporca,nome=nome,tinta=(.155,.128,.085))
def giro_mezzo(Z,f): g,l=fond_mezzo(f); Z.svita('sifone.fondello',1,giri=g,corsa=l)
def nel_catino(P,cx,cz): return (np.abs(P[:,0]/K-cx)/12.1)**5+(np.abs(-P[:,1]/K-cz)/9.1)**5<1
@ripresa
def e01_mezzo():
    Z=bagno_e01(((27,60,108),(0,21.6,24),41,8,(0,38,27)),tub=TUB); m=tinta_melma(); VE=Velo_t(tinta_melma('acqua_velo',.42),[(3.605,44.80),(3.60,41.2),(3.54,41.0),(3.12,40.6),(2.80,40.2),(2.55,40.19)]); RV=((-93,.52,9,80,1),(-73,.36,13,66,4),(-112,.30,18,58,7),(-84,.26,15,72,11))
    bo=lambda a,q=2.95: (q*math.cos(math.radians(a)),40.05,26-q*math.sin(math.radians(a))); G=[(Getto(m,86.,26.,1,rompe=.125,storto=.24,lato=6.),bo(-92),17,80,38.),(Getto(m,32.,24.,3,rompe=.16,storto=.20,lato=8.),bo(-74),21,64,28.),(Getto(m,20.,24.,8,rompe=.19,storto=.18,lato=7.),bo(-111),26,56,24.)]; pz=Pozza([o for o in Z.oggetti('bacinella') if not o.hide_render and o.get('nome')!='bacinella.acqua'],TUB[0],TUB[2],.66,4.4,m,nome='acqua'); SP=[Spruzzi(n_,sd,(.05,.12)) for n_,sd in ((30,3),(14,8),(12,11))]; gg=[goccia_mesh('acqua') for _ in range(6)]; [setattr(q.material_slots[0],'link','OBJECT') or setattr(q.material_slots[0],'material',m) for q in [o for s_ in SP for o in s_.o]+gg]; [q.__setitem__('nome','acqua') for q in gg]
    def anim(f):
        giro_mezzo(Z,f)
        VE.o.location=v3(0,-fond_mezzo(f)[1],0); VE.posa(f,RV)
        y=.76+.86*sm(fra(f,29,88)) if f>25.4 else 0.; ca=8.6; c0=None
        for i,((J,p,da,a,ch),s_) in enumerate(zip(G,SP)):
            J.posa(f,p,y,da,a,8.,ch); su=(not J.o.hide_render) and da+ca<f<a+ca-4 and J.piede[2]>.03
            if su and c0 is None: c0=J.piede
            s_.posa(f,((J.piede[0],y,J.piede[1]) if su else (0,y,24)),forza=(.8,.5,.5)[i] if su else 0)
        ra=2.4+1.55*(f-25.4); pz.allaga(y,f,ra if ra<19 else 99.,getto=(c0[0],c0[1]) if c0 else (0,29),forza=min(1.1,max(.12,(y-.64)*2.2)) if c0 else .15)
        for i,q in enumerate(gg): u=(f-73-i*3.4)/24.; b=bo(-92+4*(i%3)-4); yy=b[1]-.1-490*u*u; q.hide_render=not(0<=u and yy>y); q.location=v3(b[0],yy,b[2]); q.scale=(.021,.021,.028)
    return dict(n=MEZZO['n'],anim=anim,camp=8,lastra=48,mobili=Z.oggetti('sifone.fondello')+[VE.o]+[g[0].o for g in G]+[pz.o]+[o for s_ in SP for o in s_.o]+gg,mar=.03)
@ripresa
def e01_svita():
    Z=bagno_e01(C_FONDO); Z.mostra('sifone.morchia'); [setattr(s,'material',melma_mat()) for o in Z.oggetti('sifone.morchia') for s in o.material_slots]; G=[zolla(rx,ry,rz,30+i,peli=pe,sudd=4) for i,(rx,ry,rz,pe) in enumerate(((.062,.048,.055,2),(.040,.050,.038,0),(.050,.036,.044,1),(.034,.042,.030,0),(.046,.052,.040,2)))]; K=[(-.5,26.7,47.),(.9,27.2,49.5),(-1.1,27.6,52.5),(.3,28.0,55.),(-.2,28.4,58.5)]; [o.__setitem__('nome','sifone.morchia') for o in G]
    def anim(f):
        t=min(1,max(0,fra(f,3,42))); s=sm(fra(f,44,70)); Z.muovi('sifone.fondello',su=(0,-15*s,3.0*s),giri=2.6*t,lungo=1.8*t); orlo=44.9-1.8*t-15*s
        for i,(o,(x,z,t0)) in enumerate(zip(G,K)):
            u=(f-t0)/24.; y=43.6-.9*min(1,max(0,(f-t0+6)/6.))-(420*u*u if u>0 else 0); o.hide_render=bool(f<t0-6 or y<orlo-.35); o.location=v3(x,y,z); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Matrix.Rotation(max(0,u)*(2.2+i),3,Vector((1,.4*(i%3),.5))).to_quaternion(); [setattr(c_,'hide_render',o.hide_render) for c_ in o.children]
    return dict(n=80,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('sifone.fondello')+G+[c_ for o in G for c_ in o.children],mar=.03)
def fond_banco(Z,p=(13,0,47),rx=0,rz=0): Z.metti('sifone.fondello',Matrix.Translation((p[0],p[1]+4.7,p[2]))@Matrix.Rotation(math.radians(rx),4,'X')@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Translation((0,-44.9,-26))@Z.MW['sifone.fondello'])
def tazza_banco_M(rx=0,rz=0,p=(13,0,47)):
    return W0@Matrix.Translation((p[0],p[1]+4.7,p[2]))@Matrix.Rotation(math.radians(rx),4,'X')@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Translation((0,-4.7,0))@W0.inverted()
def capelli_tazza(z,cx,cy,z0=.05,n=34,seme=4,R=.27):
    rg=np.random.default_rng(seme); L=[]
    for i in range(n):
        a=rg.uniform(0,6.28); r=R*math.sqrt(rg.uniform(.02,1)); x,y=r*math.cos(a),r*math.sin(a); P=ricciolo((cx+x,cy+y,z(x,y)+.004),(rg.normal(),rg.normal(),.22),rg.uniform(.22,.62),seme*100+i,n=30,giro=2.6,pav=lambda u,v: z(min(R,max(-R,u-cx)),min(R,max(-R,v-cy)))-.006*(i%3)); Q=[]
        for u,v,w in P: d=math.hypot(u-cx,v-cy); k=min(1,.318/max(d,1e-6)); Q.append((cx+(u-cx)*k,cy+(v-cy)*k,min(w,.52)))
        L.append(Q)
    return capelli(L)
@ripresa
def e01_melma():
    Z=bagno_e01(((19,28,66),(12.7,3.3,46.7),66,8,(13,4.5,47)),tub=(-30,0,40)); fond_banco(Z); C_=Cumulo(R=.351,z0=.055,h=.34,seme=7,meta=False,cx=1.3,cy=-4.7,crat=.07,rc=.13,nr=76,nt=160); capelli_tazza(C_.z,1.3,-4.7); V,F=tornio([(.300,.268),(.001,.268)],72); w=oggetto('velo',V,F,acqua(sporca=.42,nome='acqua_velo2',tinta=(.17,.14,.09))); w.location=(1.3,-4.7,0); w['nome']='acqua'; return dict(n=1,anim=lambda f:None,camp=14,lastra=96,mobili=[])
@ripresa
def e01_scovolo():
    Z=bagno_e01(((9,45.5,82),(0,45.6,24),58,9,(0,47,27)),tub=TUB); S=sifone_taglio(Z,1.0,liv=0,fondello=False); A_,c=attrezzo('scovolino'); G=[zolla(.035+.022*(i%4),.026+.014*(i%3),.030+.020*(i%4),i+20,peli=1 if i%5==0 else 0,sudd=4) for i in range(24)]; rg=np.random.default_rng(7); K_=[(rg.uniform(-2.2,2.2),43.4,26+rg.uniform(-.4,2.2),17+i*2.6) for i in range(len(G))]; nz=S.str.nz+1; T0=np.array([17+44*i/nz for i in range(nz)])
    def anim(f):
        e=sm(fra(f,2,14)); p=.5-.5*math.cos(max(0,f-14)/11*math.pi) if f<80 else 0; via=sm(fra(f,80,92)); y=mix(31,43.4,e)+7.4*p*(1 if f<80 else 0)-16*via; c.matrix_basis=W0@Matrix.Translation((1.25*math.sin(f*.23),y,26.2))@Matrix.Rotation(math.pi,4,'X')@Matrix.Rotation(f*.35,4,'Y')
        k=1-np.clip((f-T0)/20.,0,1); S.str.posa(k*k*(3-2*k)); S.cap.hide_render=bool(f>40)
        for i,(o,(x,y_,z,t0)) in enumerate(zip(G,K_)): u_=(f-t0)/24.; yy=y_-490*u_*u_ if u_>0 else y_; o.hide_render=not(0<=u_ and yy>18); [setattr(c_,'hide_render',o.hide_render) for c_ in o.children]; o.location=v3(x,yy,z+2*max(0,u_)); o.rotation_quaternion=Matrix.Rotation(u_*(3+i%5)*2,3,Vector((1,.3*(i%3),.6))).to_quaternion()
    return dict(n=92,anim=anim,camp=8,lastra=24,mobili=A_.oggetti('a.scovolino')+S.str.O+[S.cap]+G+[c_ for o in G for c_ in o.children],mar=.03)
SVU=dict(n=76,da=20.,liv=2.1)
def tazza_svuota(f):
    e=sm(fra(f,2,20)); r=sm(fra(f,22,44)); b=sm(fra(f,60,74)); a=138*r*(1-b); p=Vector((mix(20,0,e),mix(28,18.0,e)+2.6*r,mix(38,20.5,e))); return Matrix.Translation(p)@Matrix.Rotation(math.radians(a),4,'X')
ZOLLE=((0.0,1.35,-.50,.250,.125,.190,35.5,-1.0,-.4,2,2.45),(-1.25,1.25,.75,.185,.125,.165,37.0,-4.0,-1.6,5,2.30),(1.15,1.2,.85,.185,.115,.150,38.2,3.6,-1.2,8,2.25),(.2,2.35,.9,.095,.070,.090,33.8,.8,2.0,11,2.05),(-.9,2.25,-1.1,.085,.060,.085,34.6,-2.6,1.4,14,2.0),(1.3,2.2,-1.0,.080,.060,.070,36.2,5.0,-2.6,17,2.05),(-.2,1.9,1.9,.060,.050,.065,40.0,-5.8,-1.0,20,2.05),(-1.9,2.0,-.2,.055,.045,.055,41.5,1.9,-3.4,23,2.05))
def zolla_posa(i,f):
    x,h,z,rx,ry,rz,t0,dx,dz,seme,yf=ZOLLE[i]; rg=np.random.default_rng(seme); ass=Vector(rg.normal(size=3)).normalized(); vel=rg.uniform(1.5,4.5)
    if f<=t0: return tazza_svuota(f)@Matrix.Translation((x,h,z))
    M0=tazza_svuota(t0); q=M0@Vector((x,h,z)); u=(M0.to_3x3()@Vector((0,1,0))).normalized(); t=(f-t0)/24.; T=.12; a=290.; s=min(t,T); d=.5*a*s*s; v=u*(a*T); p=q+u*d; r=0.
    if t>T: w=t-T; p=p+v*w+Vector((0,-490*w*w,0)); r=vel*w
    if p.y<yf+.9:
        lo,hi=T,t
        for _ in range(24):
            m=(lo+hi)/2; y=(q+u*(.5*a*T*T)+v*(m-T)).y-490*(m-T)**2
            if y>yf+.9: lo=m
            else: hi=m
        tc=hi; w=tc-T; pc=q+u*(.5*a*T*T)+v*w+Vector((0,-490*w*w,0)); g=t-tc; k=1-math.exp(-g*7.5); p=Vector((pc.x+dx*k,yf+.9*math.exp(-g*13)*math.cos(g*16),pc.z+dz*k)); r=vel*(w+.12*k)
    return Matrix.Translation(p)@Matrix.Rotation(r,4,ass)@M0.to_3x3().to_4x4()
def fuori_tazza(P,cx=0.,y0=0.,cz=0.):
    x,y,z=P[:,0]-cx,P[:,1]-y0,P[:,2]-cz; r=np.hypot(x,z); A=np.array([(0,0),(2.80,0),(3.12,.40),(3.54,.80),(3.59,1.3),(3.59,4.70),(3.46,4.70),(3.46,3.20),(2.79,3.00),(2.79,.95),(2.57,.60),(0,.60)]); d=np.full(len(r),1e9); dentro=np.zeros(len(r),bool); n=len(A)
    for i in range(n):
        a,b=A[i],A[(i+1)%n]; e=b-a; wx,wy=r-a[0],y-a[1]; k=np.clip((wx*e[0]+wy*e[1])/max(1e-9,e@e),0,1); d=np.minimum(d,np.hypot(wx-k*e[0],wy-k*e[1])); c=((a[1]>y)!=(b[1]>y)); q=(b[0]-a[0])*(y-a[1])/(b[1]-a[1]+1e-12)+a[0]; dentro^=c&(r<q)
    return np.where(dentro,-d,d)
def acqua_svuota():
    Z=bagno_e01(tub=(0,0,30)); bpy.context.view_layer.update(); n=math.ceil(SVU['n']/PASSO); n0=int(SVU['da']/PASSO); ff=lambda k: SVU['da']+k*PASSO/2; fl=FX.Flusso('e01_svu',tuple(v3(-14.6,-.25,41.4)),tuple(v3(14.6,30.5,18.6)),dx=.036,passi=2*(n-n0)-1,assesta=6,ss=5,flip=.92,ade=20.,nmax=900000)
    fl.solido(*[o for o in Z.oggetti('bacinella') if o.type=='MESH' and not o.hide_render],spess=.012); fl.forma(lambda P: P[:,2]+.0); h=.026; dim=[int(8.8*K/h),int(8.8*K/h),int(6.4*K/h)]; lo=np.array([-4.4*K,-4.4*K,-.8*K]); X_=np.stack(np.meshgrid(*[lo[i]+(np.arange(dim[i])+.5)*h for i in range(3)],indexing='ij'),-1).transpose(2,1,0,3).reshape(-1,3)
    s=(fuori_tazza(np.c_[X_[:,0],X_[:,2],-X_[:,1]]/K)*K-.010).reshape(dim[2],dim[1],dim[0]).astype(np.float32); Wi=W0.inverted(); fl.C.append(dict(h=h,o=lo,dim=dim,s=s,P=np.array([np.array(W0@tazza_svuota(ff(k))@Wi)[:3].ravel() for k in range(fl.passi)],np.float32)))
    for i,(x,hh,z,rx,ry,rz,*_,seme,yf) in enumerate(ZOLLE[:6]): o=zolla(rx,ry,rz,seme,peli=0,sudd=4); bpy.context.view_layer.update(); fl.corpo(o,lambda k,i=i: W0@zolla_posa(i,ff(k))@Wi)
    M=tazza_svuota(SVU['da']); Mi=M.inverted(); R_=np.array(Mi); fl.riempi(tuple(v3(-14,0,41)),tuple(v3(14,SVU['liv'],19)),lambda P: nel_catino(P,0,30)); c=M@Vector((0,2.4,0)); a,b=v3(c.x-3.4,c.y-2.6,c.z+3.4),v3(c.x+3.4,c.y+1.0,c.z-3.4)
    def nella(P): Q=np.c_[P[:,0],P[:,2],-P[:,1]]/K@R_[:3,:3].T+R_[:3,3]; return (np.hypot(Q[:,0],Q[:,2])<3.40)&(Q[:,1]>.6)&(Q[:,1]<3.55)&(fuori_tazza(Q)>.1)
    fl.riempi(tuple(a),tuple(b),nella); fl.lancia(); fl.sd=fl.sd+.020; fl.salva(); os.environ.get('SOLO') or FX.pelli('e01_svu',liscia=26)
R_ACQUA['e01_svu']=acqua_svuota
@ripresa
def e01_svuota():
    Z=bagno_e01(((26,44,92),(1,14.5,30),46,8,(0,14,30)),tub=(0,0,30)); w=FX.AcquaF('e01_svu',tinta_melma()); O=[zolla(rx,ry,rz,seme,peli=5 if i<3 else 2) for i,(x,h,z,rx,ry,rz,*_,seme,yf) in enumerate(ZOLLE)]; Q0=Z.MW['sifone.fondello']; giu=Matrix.Translation((0,-40.2,-26)); n=math.ceil(SVU['n']/PASSO); n0=int(SVU['da']/PASSO); Wi=W0.inverted(); V,F=tornio([(.340,0),(.001,0)],64); di=oggetto('disco',V,F,tinta_melma()); di['nome']='acqua'
    pz=Specchio([o for o in Z.oggetti('bacinella') if not o.hide_render and o.get('nome')!='bacinella.acqua'],0,30,.3,2.4,tinta_melma(),nome='acqua')
    def anim(f):
        M=tazza_svuota(f); Z.metti('sifone.fondello',M@giu@Q0); k=round(f/PASSO)-n0; prima=k<0; di.hide_render=not prima; di.matrix_world=W0@M@Matrix.Translation((0,3.5,0))@Wi; w.posa(max(0,k)); w.o.hide_render=bool(prima or w.o.hide_render); pz.o.hide_render=not prima
        if prima: pz.posa(SVU['liv'],f,forza=0)
        for i,o in enumerate(O): o.matrix_world=W0@zolla_posa(i,f)@Wi
    return dict(n=SVU['n'],anim=anim,camp=8,lastra=44,mobili=Z.oggetti('sifone.fondello')+O+[c for o in O for c in o.children]+[w.o,di,pz.o],mar=.03)
@ripresa
def e01_carta():
    Z=bagno_e01(((17,27,70),(12.8,4.0,47),63,8,(13,5,47)),tub=(-30,0,40)); fond_banco(Z,rx=16); o=carta_stropicciata(.235,4); n_=(Matrix.Rotation(math.radians(16),3,'X')@Vector((0,1,0))); m=o.data.materials[0]; k=N(m); L=k.t.links; b=k.b; col=b.inputs['Base Color']; tc=k('ShaderNodeTexCoord').outputs['Object']; nz=k('ShaderNodeTexNoise',{'Vector':tc,'Scale':6.,'Detail':5.}); so=k('ShaderNodeValue'); a_=k('ShaderNodeMath',{0:nz.outputs[0],1:so.outputs[0]},operation='ADD'); r_=k('ShaderNodeMapRange',{'Value':a_.outputs[0],'From Min':1.02,'From Max':1.16,'To Min':0.,'To Max':.80}); mx=k('ShaderNodeMix',{0:r_.outputs[0]},data_type='RGBA'); mx.inputs[6].default_value=(.90,.895,.87,1); mx.inputs[7].default_value=(.13,.105,.070,1); L.new(mx.outputs[2],col)
    pm=melma_vera().copy(); q=N(pm); v_=q.o.inputs[0].links[0].from_socket; ob=q('ShaderNodeNewGeometry').outputs['Position']; z2=q('ShaderNodeTexNoise',{'Vector':ob,'Scale':11.,'Detail':6.}); so2=q('ShaderNodeValue'); s2=q('ShaderNodeMath',{0:z2.outputs[0],1:so2.outputs[0]},operation='SUBTRACT'); g2=q('ShaderNodeMapRange',{'Value':s2.outputs[0],'From Min':0.,'From Max':.10,'To Min':0.,'To Max':.93}); tr=q('ShaderNodeBsdfTransparent'); x2=q('ShaderNodeMixShader',{0:g2.outputs[0]}); q.t.links.new(tr.outputs[0],x2.inputs[1]); q.t.links.new(v_,x2.inputs[2]); q.t.links.new(x2.outputs[0],q.o.inputs[0])
    V,F=tornio([(.001,.0635),(.08,.0665),(.16,.0695),(.20,.0715),(.235,.0735),(.252,.077),(.266,.099),(.2745,.13),(.2745,.300),(.290,.3065),(.330,.3075),(.341,.322),(.3415,.455)],96); pa=oggetto('patina',V,F,pm); pa['nome']='melma'; pa.matrix_world=tazza_banco_M(16)
    Vb=np.array([v.co[:] for v in o.data.vertices]); Vc=np.c_[Vb[:,0],Vb[:,2],-Vb[:,1]]/K; TB=W0.inverted()@tazza_banco_M(16)@W0; TBi=TB.inverted(); o.matrix_world=tazza_banco_M(16)
    def anim(f):
        e=sm(fra(f,2,14)); u=min(1,max(0,fra(f,63,77)))**1.7*2.6; a=max(0,f-14)*.42; r=1.25 if f<42 else mix(1.25,2.95,sm(fra(f,42,48))); d=(1-e)*9+u*13+(1.5 if f<42 else mix(1.5,3.6,sm(fra(f,42,48)))); p=Vector((13,2.2,47.2))+n_*d; Mo=np.array(TBi@Matrix.Translation(p+Vector((r*math.cos(a),0,r*math.sin(a))))@Matrix.Rotation(a*1.3,4,'Y')); Vt=nella_tazza(Vc@Mo[:3,:3].T+Mo[:3,3]); o.data.vertices.foreach_set('co',(np.c_[Vt[:,0],-Vt[:,2],Vt[:,1]]*K).astype(np.float32).ravel()); o.data.update(); so.outputs[0].default_value=.34+.27*sm(fra(f,15,50)); so2.outputs[0].default_value=.36+.42*sm(fra(f,16,44)); pa.hide_render=bool(f>45)
    return dict(n=78,anim=anim,camp=10,lastra=48,mobili=[o,pa],mar=.03)
@ripresa
def e01_guarnizione():
    Z=bagno_e01(((15,31,70),(.4,41.5,25),58,7,(0,42,27)),tub=TUB); Z.mostra('sifone.fondello',False); Z.mostra('sifone.acqua',False)
    def anim(f): g=sm(fra(f,3,22)); s=sm(fra(f,46,68)); k=g*(1-s); Z.metti('sifone.guarnizione',Matrix.Translation((0,-3.6*k,2.4*k))@Matrix.Translation((0,43.35,26))@Matrix.Rotation(math.radians(38*k),4,'X')@Matrix.Rotation(math.radians(30*k),4,'Y')@Matrix.Translation((0,-43.35,-26))@Z.MW['sifone.guarnizione'])
    return dict(n=72,anim=anim,camp=10,lastra=48,mobili=Z.oggetti('sifone.guarnizione'),mar=.03)
@ripresa
def e01_avvita():
    Z=bagno_e01(C_FONDO)
    def anim(f): s=1-sm(fra(f,1,28)); t=1-min(1,max(0,fra(f,30,72))); Z.muovi('sifone.fondello',su=(0,-15*s,3.0*s),giri=2.6*t,lungo=1.8*t)
    return dict(n=79,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('sifone.fondello'),mar=.03)
# ---------- la prova: il lavabo si riempie, poi si svuota di colpo ----------
def specchio1(Z,k=.36): return Specchio([o for o in Z.oggetti('lavabo') if not o.hide_render],0,26,72.6,80.0,m_acqua_ch('acqua_ch',k,(.38,.68,.80)))
TAPPO_SU=(3,11); MUL=110; RIE=100; BOC1=(0,90.15,19.15)
@ripresa
def e01_mulinello():
    Z=bagno_e01(C_ALTO); w=specchio1(Z,.36); bo=Bolle(w); spi=Spirali(w); Z.mostra('piletta.tappo'); Z.mostra('piletta.capelli',False); m=m_acqua_ch('acqua_go',.10); rg=np.random.default_rng(6); go=[]; [q.__setitem__('nome','acqua') for q in go]; GP=[(rg.uniform(0,2*math.pi),rg.uniform(3,15),rg.uniform(.05,.12)) for _ in go]; T=bvh_mondo([o for o in Z.oggetti('lavabo') if not o.hide_render]); PO=[]
    for a,r,d in GP: h=T.ray_cast(v3(r*1.25*math.cos(a),82,26+r*.8*math.sin(a)),Vector((0,0,-1)),3)[0]; PO.append(h)
    def anim(f):
        t=sm(fra(f,*TAPPO_SU)); u=sm(fra(f,TAPPO_SU[1],27)); Z.muovi('piletta.tappo',su=(-26*u,-1.0+13*t+9*u,2*t+17*u)); k=fra(min(100,max(10,f)),10,100); y=79.3-6.75*k**1.12; w.posa(y,f,vort=.97*sm(fra(f,13,32)),fondo=71.4,r0=1.7+.9*k,mare=.06*(1-k)); bo.posa(f); spi.posa(f,.97*sm(fra(f,16,34)))
        for q,h,(a,r,d) in zip(go,PO,GP): q.hide_render=not(h and h.z/K>y+1.1); z=d*K; q.location=(h or Vector((0,0,-9)))+Vector((0,0,z*.4)); q.scale=(z,z,z*.55)
    return dict(n=MUL,anim=anim,camp=10,lastra=52,mobili=Z.oggetti('piletta.tappo')+[w.o]+bo.o+spi.o,mar=.03)
@ripresa
def e01_riempi():
    Z=bagno_e01(((15,131,80),(0,81.5,19),42,8,(0,78,24))); w=specchio1(Z); Z.mostra('piletta.tappo'); Z.muovi('piletta.tappo',su=(0,-1.0,0)); m=acqua(sporca=.34,nome='getto_g',tinta=(.72,.82,.88)); G=getto_dritto(m,'getto',34,22); G[0]['nome']='acqua'; sp=Spruzzi(54,5,(.05,.13)); T=bvh_mondo([o for o in Z.oggetti('lavabo') if not o.hide_render]); fo=T.ray_cast(v3(*BOC1),Vector((0,0,-1)),5)[0].z/K
    def anim(f):
        y=72.7+6.5*fra(min(90,max(9,f)),9,90)**.72 if f>9 else 72.0; ca=max(y,fo) if y>fo else fo; on=6<f; getto_dritto_posa(G,tuple(v3(*BOC1)),ca*K-.01,.066 if on else 0,f*1.3,testa=min(1,max(.03,fra(f,6,9.5))),coda=0 if f<92 else sm(fra(f,92,95.5)),strozza=.18,trem=.05); w.posa(y,f,getto=(0,19.4),forza=1. if 9<f<95 else max(0,1-(f-95)/8.)*.5,mare=.05); sp.posa(f,(0,ca,19.3),forza=1. if 9<f<94 else 0)
    return dict(n=RIE,anim=anim,camp=10,lastra=52,mobili=[w.o,G[0]]+sp.o,mar=.03)
@ripresa
def e01_asciutta():
    Z=bagno_e01(C_SIF); C_=Fascia(R=3.80,L=21.,H=6.4)
    def anim(f):
        e=sm(fra(f,1,14)); w=mix(.16,.955,sm(fra(f,12,26)))-(.955-.14)*sm(fra(f,46,56)); g=34*math.sin(math.pi*2*fra(min(46,max(26,f)),26,46)); y=44.4-1.9*sm(fra(f,28,44)); v=sm(fra(f,54,67)); C_.posa((mix(0,13.5,v),y+1.0*v,26+(1-e)*30+15*v),max(.05,w-.07*v),g*(1-v)+12*v,-14*v)
    return dict(n=70,anim=anim,camp=8,lastra=44,mobili=[C_.o],mar=.03)
@ripresa
def e01_muro():
    Z=bagno_e01(((34,66,104),(13.5,50.5,-6),66,9,(20,52,-8))); Z.mostra('tappo_muro',False); apri_muro([o for o in Z.oggetti('muro') if o.type=='MESH'][0],13.2,58,46.6,57.4,tubo=(lambda x: 52.6-.022*x,2.1,-9.7)); [setattr(o,'hide_render',True) for o in Z.oggetti('scarico_lavabo') if o.name.split('.')[-1] in('scarico_lavabo','005','006')]
    gr,_=mat('pp_grigio',c=(.44,.46,.47),r=.42); ta,_=mat('pp_taglio',c=(.74,.76,.77),r=.6); X0,X1=5.2,62.; ax=lambda x: 52.6-.022*x; R1,R2=2.02,1.70; sl=math.atan(.022)
    P=[(R2*K,0),(R1*K,0),(R1*K,(X1-X0)*K),(R2*K,(X1-X0)*K)]; t=mezzo_tornio('tubo_t',P,gr,ta,72); Mt=Matrix.Translation(v3(X0,ax(X0),-9.7))@Matrix.Rotation(math.pi/2+sl,4,'Y'); t.matrix_world=Mt; t['nome']='scarico_muro'
    P=[(R1*K,0),(2.42*K,0),(2.42*K,5.2*K),(R1*K,5.2*K)]; q=mezzo_tornio('bicch_t',P,gr,ta,72); q.matrix_world=Mt@Matrix.Translation((0,0,3.4*K)); q['nome']='scarico_muro'
    ml=melma_vera(); xa,xb=19.,33.; nx,na=90,60; V=[]; F=[]; ri=lambda i,a: R2*K*(.995 if False else min(1,(min(1,i/(nx*.20))**.55)*(min(1,(nx-i)/(nx*.16))**.55)))*(1-.10*max(0,rum(i*.09,math.cos(a)*1.4,math.sin(a)*1.4+3,3)))
    for i in range(nx+1):
        for j in range(na+1): a=math.pi*j/na; r=max(.002,ri(i,a)); V.append((r*math.cos(a),r*math.sin(a),(xa-X0+(xb-xa)*i/nx)*K+.10*r*rum(i*.2,a*2,1.7,3)))
    F=[(i*(na+1)+j,i*(na+1)+j+1,(i+1)*(na+1)+j+1,(i+1)*(na+1)+j) for i in range(nx) for j in range(na)]; o=oggetto('tappo_m',V,F,ml); o.matrix_world=Mt; o['nome']='tappo_muro'; V=[]; [V.extend([(max(.002,ri(i,0.)),-.003,(xa-X0+(xb-xa)*i/nx)*K),(-max(.002,ri(i,math.pi)),-.003,(xa-X0+(xb-xa)*i/nx)*K)]) for i in range(nx+1)]; o=oggetto('tappo_f',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(nx)],ml,False); o.matrix_world=Mt; o['nome']='tappo_muro'
    aq=acqua_tagliata_l('acqua_mu',1.6,(.12,.17,.15),(.50,.62,.58)); w=oggetto('acqua_m',[(-R2*K,-.001,.0),(R2*K,-.001,.0),(R2*K,-.001,(xa-X0+1.1)*K),(-R2*K,-.001,(xa-X0+1.1)*K)],[(0,1,2,3)],aq,False); w.matrix_world=Mt; w['nome']='acqua'
    H=[ricciolo(tuple(Mt@Vector((-R2*K*b,-.004,(xa-X0+c)*K))),(d,-.05,.3*(-1)**i),.34,60+i) for i,(b,c,d) in enumerate(((.5,1.2,-1),(-.2,.6,-1),(.1,13.4,1),(-.6,13.0,1),(.7,5,.4),(-.5,8,-.4)))]; capelli(H)
    return dict(n=1,anim=lambda f:None,camp=12,lastra=80,mobili=[])
exec(compile(open('/home/claude/corso/lezioni/E01/nuove9.py').read(),'/home/claude/corso/lezioni/E01/nuove9.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/E01/nuove18.py').read(),'/home/claude/corso/lezioni/E01/nuove18.py','exec'),globals())
_M31=dict(globals()); exec(compile(open('/home/claude/corso/lezioni/E01/mani31.py').read(),'/home/claude/corso/lezioni/E01/mani31.py','exec'),_M31)
