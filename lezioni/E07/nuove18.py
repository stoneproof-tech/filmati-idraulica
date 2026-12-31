

if 'bagno_e01' not in globals():
    def bagno_e01(*a,**k): return None
if 'Mano9' not in globals(): exec(compile(open('/home/claude/corso/lezioni/E01/nuove9.py').read(),'nuove9.py','exec'),globals())
if 'fila_attrezzi' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/fila.py').read(),'fila.py','exec'),globals())
_v7=__import__('os').environ.get; h7=lambda i,a,b: sm(fra(i,a,b))
def tira7(H,c,asse,verso,r,st,el,lungo=34.,mx=48.,**k):
    H.piega_braccio=None; T=H.presa(v3(*c),d9(Vector(asse)),d9(Vector(verso)),r,st,**k); n=Vector(T[:3,:3]@np.array([0,1.,0])).normalized(); b=Vector(d9(Vector(el).normalized())).normalized(); a=n.angle(b); b=b if a<=math.radians(mx) else Matrix.Rotation(math.radians(mx),3,n.cross(b).normalized())@n
    H.piega_braccio=tuple(b); H.presa(v3(*c),d9(Vector(asse)),d9(Vector(verso)),r,st,**k); allunga9(H,lungo)
def palmo7(asse,el,dx=True): a=Vector(asse).normalized(); F=-Vector(el); F=(F-a*F.dot(a)).normalized(); N=a.cross(F) if dx else F.cross(a); return -N
# ---------- il recinto: più largo, così dentro ci stanno chi lavora e il coperchio. Vale anche per e07_fondo ed e07_vuoto2 ----------
_transenna7=transenna
def transenna(c=(10,0,104),r=88): return _transenna7(c,r)
@ripresa
def e07_transenna():
    Z=cortile(eval(_v7('CAM7T','((52,214,420),(8,30,82),33,9,(6,0,96))'))); O=transenna(); pa,na=O[:4],O[4:]; P0=[o.location.copy() for o in pa]; A0=[np.array([v.co[:] for v in o.data.vertices],np.float32) for o in na]
    def anim(f):
        for i,(o,p) in enumerate(zip(pa,P0)): q=1-sm(fra(f,3+7*i,14+7*i)); o.location=p+Vector((0,0,95*K*q)); o.hide_render=q>.99
        for i,(o,V) in enumerate(zip(na,A0)): t=fra1(f,38+8*i,48+8*i); W=V.copy(); n=len(V)//2; j=t*(n-1); [W.__setitem__(slice(2*k,2*k+2),V[2*int(j):2*int(j)+2]) for k in range(int(j)+1,n)]; o.data.vertices.foreach_set('co',W.ravel()); o.data.update(); o.hide_render=t<.02
    return dict(n=80,anim=anim,camp=8,lastra=44,mobili=O,mar=.02)
# ---------- gli attrezzi in fila ----------
def tubo_cm7(P,r,m,chi,e,n=16): q=tubo([Vector(p) for p in P],r,n,m,chi); q['nome']=chi; q.parent=e; q.matrix_parent_inverse=Matrix.Identity(4); return q
def ganci7_cm(D,e):
    for x in (-10.,10.): tubo_cm7([(x,.7,-22),(x,.7,20)],.62,D['acc'],'ganci',e); tubo_cm7([(x-8.5,1.35,21),(x+8.5,1.35,21)],1.35,D['nero'],'ganci',e,24); scatola_cm('ganci',(x,.7,-22.4),(3.4,1.0,1.1),D['acc'],'ganci',.12,e)
def scopetta7_cm(D,e):
    te=mat('scop_t18',c=(.50,.30,.13),r=.5,coat=.2)[0]; se=mat('scop_s18',c=(.10,.085,.07),r=.8)[0]; scatola_cm('scopetta7',(0,4.6,-14),(27,4.2,3.4),te,'scopetta7',.5,e); tubo_cm7([(0,4.6,-12.6),(0,3.6,2),(0,1.4,24)],1.15,te,'scopetta7',e,20); rg=np.random.default_rng(6); V=[]; F=[]
    for i in range(36):
        for j in range(7):
            x,y=-12.6+25.2*i/35,3.1+3.*j/6; c=len(V); dx,dy=rg.normal(0,.5),rg.normal(0,.25)
            for z,r in ((-15.4,.22),(-20.6,.30)): V+=[(x+(dx if z<-16 else 0)+r*math.cos(a),y+(dy if z<-16 else 0)+r*math.sin(a),z) for a in np.linspace(0,2*math.pi,6,endpoint=False)]
            F+=[(c+k,c+(k+1)%6,c+6+(k+1)%6,c+6+k) for k in range(6)]+[tuple(c+6+k for k in range(6))]
    rete_cm('scopetta7',V,F,se,'scopetta7',32,e)
def sonda7_cm(D,e):
    A=np.linspace(0,2*math.pi*5.6,520); P=[((14.2+.9*math.sin(a*.37))*math.cos(a),1.1+.62*a/(2*math.pi)+.35*math.sin(a*1.3),(14.2+.9*math.sin(a*.37))*math.sin(a)) for a in A]; a=P[-1]; P+=[(a[0]-1+2.2*k,max(1.75,a[1]-.42*k),a[2]+3.4*k-.10*k*k) for k in range(2,13)]; m=Molla7(P,.80,.17,.42); m.o.parent=e; m.o.matrix_parent_inverse=Matrix.Identity(4); V=np.empty(len(m.o.data.vertices)*3,np.float32); m.o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3)/K; m.o.data.vertices.foreach_set('co',np.c_[V[:,0],V[:,2],-V[:,1]].astype(np.float32).ravel()); m.o.data.update()
    q,d=m.dove(m.lung-15.); M=Manovella7(); M.posa(q,d,(-.25,1,-.1),90.); bpy.context.view_layer.update(); W_i=W0.inverted()
    for o in M.O: b=W_i@o.matrix_world@W0; o.parent=e; o.matrix_parent_inverse=Matrix.Identity(4); me=o.data; Q=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',Q); Q=Q.reshape(-1,3)/K; Q=np.c_[Q[:,0],Q[:,2],-Q[:,1]]; me.vertices.foreach_set('co',Q.astype(np.float32).ravel()); me.update(); o.matrix_basis=b; o['nome']='sonda'
fila_attrezzi('e07_attrezzi',[('ganci',_in_piedi_fila(ganci7_cm),dict(dritto=True,gira=0)),'torcia','guanti','occhiali',('sonda',_in_piedi_fila(sonda7_cm),dict(dritto=True,gira=0)),('secchio',lambda: secchio('#3d79a8'),dict(dritto=True)),'pappagallo',('scopetta7',_in_piedi_fila(scopetta7_cm),dict(dritto=True,gira=0))])
# ---------- il coperchio si alza in due ----------
class Gancio7:
    def __init__(s,alto=62.):
        fe=mat('ferro_g18',c=(.34,.34,.35),m=.9,r=.4)[0]; go=mat('gomma_g18',c=(.030,.030,.032),r=.62)[0]; s.alto=alto; s.e=bpy.data.objects.new('gancio7',None); bpy.context.scene.collection.objects.link(s.e); s.O=[tubo([v3(0,.3,0),v3(0,alto,0)],.060,18,fe,'gancio'),tubo([v3(-10.5,alto,0),v3(10.5,alto,0)],.125,24,go,'gancio'),scatola('gancio',(0,0,0),(.10,.32,.10),fe,.012)]; s.O[2].location=v3(0,.5,0)
        for o in s.O: o['nome']='ganci'; o.parent=s.e
    def posa(s,p,g): s.e.matrix_world=Matrix.Translation(v3(*p))@Matrix.Rotation(math.radians(g),4,'Z')
CA7=eval(_v7('CAM7A','((-140,215,190),(20,32,85),38,9,(10,0,82))'))
@ripresa
def e07_alza():
    Z=cortile(CA7); T=transenna(); [o.__setitem__('nome','fessura7') for o in Z.oggetti('f.chiusino') if o.name.endswith('.005')]; G=[Gancio7(),Gancio7()]; D=[Mano9('right'),Mano9('right')]; SZ=(100.,56.)
    def anim(f):
        i=f/1.25; y=7*h7(i,24,33)-6*h7(i,56,64); x=72*h7(i,34,56); Z.metti('f.chiusino',Matrix.Translation((x,y,0))@Z.MW['f.chiusino']); su=1-h7(i,1,9)+h7(i,70.5,76); gi=90*(1-h7(i,12,20))+90*h7(i,66,70)
        for g,H,z,s in zip(G,D,SZ,(1,-1)):
            p=Vector((x,2.1+y+15*su,z+4*s*su)); g.posa(p,gi); r=gx9(gi,'Y').to_3x3(); el=Vector((.12*s,.88,.46*s)); c=p+Vector((0,g.alto,0)); tira7(H,c,r@Vector((-s,0,0)),r@Vector((0,.43,-.90*s)),1.40,1.,el,70. if s>0 else 48.)
    return dict(n=96.25,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('f.chiusino')+G[0].O+G[1].O+D[0].O+D[1].O,mar=.03,fuori_no=('mano',))
# ---------- la manovella ----------
class Molla7:
    def __init__(s,P,r=.80,filo=.17,passo=.40):
        P=np.array([list(p) for p in P],float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); t=np.linspace(0,1,30,endpoint=False)[:,None]; L=np.vstack([.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for a,b,c,d in zip(Q,Q[1:],Q[2:],Q[3:])]+[P[-1:]]); u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]; s.lung=u[-1]; n=int(s.lung/passo*14); s.q=np.linspace(0,u[-1],n); s.C=np.stack([np.interp(s.q,u,L[:,k]) for k in range(3)],1); T=np.gradient(s.C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; s.T=T; U=np.zeros_like(T); x=np.cross(T[0],(0,.4,.9)); x/=np.linalg.norm(x)
        for i in range(n): x=x-T[i]*(x@T[i]); x/=np.linalg.norm(x); U[i]=x
        s.U,s.W=U,np.cross(T,U); s.r,s.f,s.p,s.n,s.k=r,filo,passo,n,6; F=[(i*6+j,i*6+(j+1)%6,(i+1)*6+(j+1)%6,(i+1)*6+j) for i in range(n-1) for j in range(6)]; s.o=oggetto('molla7',[(0,0,0)]*(n*6),F,cromo_sonda(),True); s.o['nome']='sonda'; s.posa()
    def posa(s,giro=0.,avanti=0.):
        a=(s.q-avanti)/s.p*2*math.pi+math.radians(giro); O=np.cos(a)[:,None]*s.U+np.sin(a)[:,None]*s.W; E=s.C+s.r*O; th=np.arange(6)*math.pi/3; V=(E[:,None]+s.f*(np.cos(th)[None,:,None]*O[:,None]+np.sin(th)[None,:,None]*s.T[:,None])).reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
    def dove(s,x): i=int(np.clip(np.searchsorted(s.q,x),1,s.n-2)); return Vector(s.C[i]),Vector(s.T[i])
class Manovella7:
    def __init__(s):
        ac=mat('acciaio_m18',c=(.62,.63,.65),m=1.,r=.24)[0]; ro=mat('impugn18',c=(.62,.035,.02),r=.38,coat=.25)[0]; ot=mat('vite_m18',c=(.55,.40,.16),m=1.,r=.30)[0]; s.fi=[torn9('manicotto',[(.96,-2.9),(1.55,-2.9),(1.72,-2.7),(1.72,2.7),(1.55,2.9),(.96,2.9)],ac)]
        b=torn9('manicotto',[(0,1.5),(.95,1.5),(.95,2.35),(.55,2.45),(0,2.45)],ac); s.fi.append(b); s.B0=gx9(-90,'Z'); q=torn9('braccio',[(0,0),(.52,0),(.52,10.6),(0,10.6)],ac); s.fi.append(q); s.Q0=Matrix.Translation((-1.5,0,0))@gx9(90,'Z'); j=torn9('braccio',[(0,-.9),(.75,-.9),(.75,.9),(0,.9)],ac); s.fi.append(j); im=torn9('impugnatura',[(0,0),(.9,0),(1.25,.4),(1.38,3.),(1.22,7.5),(1.32,9.6),(.9,10.4),(0,10.5)],ro); s.fi.append(im); s.I0=Matrix.Translation((-12.,-.9,0))@gx9(180,'X'); q9=gx9(-90,'Y'); s.MB=[Matrix.Identity(4),s.B0,q9@s.Q0,q9@Matrix.Translation((-12.,0,0)),q9@s.I0]
        s.vi=[torn9('vite7',[(0,2.0),(.36,2.0),(.36,3.2),(.41,3.3),(.41,4.36),(.33,4.45),(0,4.45)],ot)]; s.al=[scatola('vite7',(0,0,0),(.17,.04,.16),ot,.012) for _ in (0,1)]; [o.__setitem__('nome','manovella7') for o in s.fi]; [o.__setitem__('nome','vite7') for o in s.vi+s.al]; s.O=s.fi+s.vi+s.al
    def posa(s,c,d,w,giro=0.,vite=0.,fuori=0.):
        d=Vector(d).normalized(); w=Vector(w); w=(w-d*w.dot(d)).normalized(); M=Matrix.Translation(Vector(c))@Matrix((w,d,w.cross(d))).transposed().to_4x4()@gx9(-giro,'Y'); M=Matrix.Translation(Vector(c))@Matrix.Rotation(math.radians(giro),4,d)@Matrix((w,d,w.cross(d))).transposed().to_4x4(); [posa9(o,M@b) for o,b in zip(s.fi,s.MB)]; V=M@Matrix.Translation((fuori,0,0))@gx9(vite-37,'X'); posa9(s.vi[0],V@s.B0)
        for o,k in zip(s.al,(1,-1)): posa9(o,V@Matrix.Translation((4.0,0,1.15*k))@gx9(28*k,'Y'))
        s.M,s.V=M,V; return M,V
CM7=eval(_v7('CAM7M','((34,84,170),(-31,22,86),46,11,(-32,26,88))'))
@ripresa
def e07_manovella():
    Z=cortile(CM7); apri7(Z); Z.metti('f.liquido',Matrix.Translation((0,47,0))@Z.MW['f.liquido']); T=transenna(); MO=Molla7([(-92,66,112),(-70,60,104),(-46,41,93),(-29,22,87),(-15,3,82.5),(-6,-16,80),(2,-34,78.6),(12,-52,78)]); MA=Manovella7(); L,D=Mano9('left'),Mano9('right'); w0=Vector((-.46,-.57,.67)); s0,s1=86.,72.; av=lambda i: 5.5*fra1(i,50,90); gr=lambda i: 900*fra1(i,50.5,90)
    ST=[(4,9,75,1),(11,16,75,1),(26,31,-75,0),(33,38,-75,0)]; PV=dict(r=.40,indice=(16,0,20,8),medio=(30,0,36,18),zb=.5); elD=Vector((-.62,-.12,.77)); elV=Vector((-.68,-.08,.73)); elL=Vector((-.62,.22,-.75))
    def vite(i): return sum(q*h7(i,a,b) for a,b,q,_ in ST),(.15*75/360)*(h7(i,4,9)+h7(i,11,16)-h7(i,26,31)-h7(i,33,38))
    def anim(f):
        i=f/1.25; x=mix(s0,s1,h7(i,17.5,25))+av(i); c,d=MO.dove(x); g=gr(i); vg,vf=vite(i); M,V=MA.posa(c,d,w0,g,vg,vf); MO.posa(g,av(i)); M3=M.to_3x3()

        k=((i-50.5)/16.)%1 if i>50.5 else 0.; sp=(3.2*h7(k,0,.62)-3.2*h7(k,.70,.98)) if i>50.5 else 0.; st=1-.45*(h7(k,.62,.70)-h7(k,.94,1.)) if i>50.5 else 1.; cl,dl=MO.dove(96.5+sp); tira7(L,cl,-dl,palmo7(-dl,elL,False),.98,st,elL)

        im=M@Vector((0,-6.2,-12.)); vi=V@Vector((4.3,0,0)); w_=(M3@Vector((1,0,0))).normalized(); a_,b_=h7(i,0,3.6),h7(i,38.6,43)
        if .9<i<41: D.pizzico=PV; ab=sum(-q*h7(i,b+.3,n) for (a,b,q,_),n in zip(ST,(10.8,16.1,32.8,38.1)) if n in (10.8,32.8)); an=vg+ab-37; R_=Matrix.Rotation(math.radians(an),3,w_); as_=R_@(M3@Vector((0,0,1))); ap=min(1.,1-h7(i,2.6,3.9)+h7(i,9.1,9.6)-h7(i,10.4,10.9)+h7(i,31.1,31.6)-h7(i,32.4,32.9)+h7(i,38.1,39)); p=vi.lerp(im+w_*3,0)+(w_*7+Vector((-2,-7,4)))*(1-a_)+(w_*7+Vector((-2,-7,4)))*b_+w_*.9*ap; tira7(D,p,as_,w_,0.,1-.6*ap,elV,58.)
        else: D.pizzico=None; D.pz=None; t=Vector((-3,-5,9))*(h7(i,0,1.4) if i<2 else 1-h7(i,41,44)); tira7(D,im+t,d,palmo7(d,elD),1.36,1.-.5*(h7(i,0,1.) if i<2 else 1-h7(i,42.5,45)),elD,50.)
    return dict(n=113.75,anim=anim,camp=10,lastra=60,mobili=[MO.o]+MA.O+L.O+D.O,mar=.03,fuori_no=('mano','manovella7'))
# ---------- il tappo della colonna ----------
CI7=eval(_v7('CAM7I','((-6,92,122),(-56,29,20),33,9,(-60,34,20))'))
@ripresa
def e07_isp():
    Z=cortile(CI7); A_,ca=attrezzo('pappagallo'); K_=A_.oggetti('a.pappagallo'); W=Z.MW['f.tappo_isp'].copy(); an=acqua(sporca=.70,nome='acqua_n',tinta=(.22,.17,.10)); R_=Cascata((-60,28.6,20.4),r=1.15,y=1.6,v=(0,-12,40),m=an,bocca=(6.2,.9),verso=(1,0,0),seme=3,rompe=.7,sparge=4.); s=secchio('#3d79a8'); s.rotation_euler=(0,0,.5); V,F=tornio([(.97,0),(.001,0)],48); w=oggetto('fondo_n',V,F,an); w['nome']='acqua'
    ar=mat('pvc_t18',c=(.72,.26,.07),r=.42)[0]; ne=mat('gomma_i18',c=(.022,.022,.024),r=.5)[0]; bu=mat('buio_i18',c=(.006,.006,.006),r=1.)[0]; FI=[torn9('f.tappo_isp',[(4.05,.02),(4.45,.02),(4.45,-.25),(4.60,-.38),(4.45,-.52),(4.45,-.85),(4.60,-.98),(4.45,-1.12),(4.45,-1.35),(4.05,-1.35)],ar),torn9('f.tappo_isp',[(0,-.28),(4.1,-.28),(4.1,-.40),(0,-.40)],ar),torn9('gomma7',[(4.66,.02),(5.62,.02),(5.70,-.18),(5.58,-.42),(4.74,-.42),(4.64,-.2)],ne)]; AX=Matrix.Translation((-60,34,18.2))@gx9(90,'X'); foro=torn9('f.colonna',[(0,0),(5.15,0),(5.15,.04),(0,.04)],bu); posa9(foro,Matrix.Translation((-60,34,18.42))@gx9(90,'X')); foro['nome']='f.colonna'; PT=Z.oggetti('f.tappo_isp')
    L,D=Mano9('left'),Mano9('right'); STR=[(15,25),(29.5,39.5),(44,53)]; RIT=[(25,29.5),(39.5,44)]; MAN=[(68.5,77,90)]; pinz=lastra9(0,6.6,.78); BAR=dict(r=.64,indice=(14,0,18,8),medio=(20,0,26,12),zb=.5); ORL=dict(r=.95,indice=(36,0,30,12),medio=(40,0,36,16),zb=.6); SEC=dict(r=.55,indice=(40,0,34,14),medio=(44,0,40,18),zb=.7); elL=Vector((-.30,-.28,.91)); PASSO=.6
    def gira(i): return sum(60*h7(i,a,b) for a,b in STR)+sum(q*h7(i,a,b) for a,b,q in MAN)
    MO=Matrix.Translation((-37,41,52))@gx9(24,'Y')@gx9(-28,'X')@gx9(180,'Y')
    def anim(f):
        i=f/1.25; g=gira(i); T=Matrix.Translation((-60,34,18.2+PASSO*g/360))@gx9(g,'Z'); via=h7(i,79.2,83.4); torna=h7(i,84.,89.)
        if i<83.7: X=Matrix.Translation(Vector((46,-26,44))*via+Vector((0,0,3))*h7(i,77.6,79.4))@T
        else: X=Matrix.Translation(Vector((30,-22,30))*(1-torna))@MO
        Z.metti('f.tappo_isp',X@Matrix.Translation((60,-34,-18.2))@W); [posa9(o,X@gx9(90,'X')) for o in FI]
        t=(i-46)/12.; R_.posa(t,lambda te: (.12+.88*sm(fra(te,.1,.9)))*(te>0)*(1-sm(fra(te,1.30,1.62)))); l=.9+13.5*fra1(i,47.5,65); w.location=v3(-60,l,33.6); k2=.92+.0131*l; w.scale=(k2,k2,1); w.hide_render=bool(i<47.5)
        q=h7(i,1,9.5); sp=Vector((mix(26,-60,q),0,mix(104,33.6,q))); s.location=v3(*sp)

        e=1-h7(i,8,11.4); tira7(L,Vector((-60,53,8))+Vector((-26,-16,34))*e,(0,1,0),(-.97,0,.24),5.5,1-.6*h7(e,.02,.3),elL); [setattr(o,'hide_render',bool(i<8.2)) for o in L.O]

        D.pizzico=None; D.forma=None; D.fid=''; D.u0=None; D.pz=None; D.vuoto=0.; vis=True
        if i<=11.4: D.pizzico=SEC; b_=h7(i,9.6,11.4); u=Vector((.80,0,.60)); c=sp+u*13.2+Vector((0,25.2,0))+(u*16+Vector((0,16,0)))*b_; tira7(D,c,u.cross(Vector((0,1,0))),(u*.55+Vector((0,.83,0))),0.,1-.7*h7(i,9.2,9.8),(.55,.55,.62))
        elif i<=66.2:
            gp=sum(60*h7(i,a,b) for a,b in STR); rp=sum(60*h7(i,a,b) for a,b in RIT); a=math.radians(-34+gp-rp); q2=1-h7(i,11.5,14.6)+h7(i,62.4,66); M=Matrix.Translation((-60+34*q2,34-6*q2,20.6+62*q2+.6*sum(h7(i,x0,x0+1)-h7(i,x1-1,x1) for x0,x1 in RIT)))@Matrix.Rotation(a+math.pi,4,'Z')@gx9(90,'X'); ca.matrix_basis=W0@M; D.forma=pinz; D.fid='pinza7'; D.u0=.9; D.pa=150; M3=M.to_3x3(); j=(M3@Vector((1,0,0))).normalized(); su=(M3@Vector((0,0,-1))).normalized(); su=su if su.y>0 else -su; tira7(D,M@Vector((-14.,0,0))+su*3.3,j,su,.9,1.,(.94,-.04,.34)); vis=11.6<i<66.1
        elif i<=83.7: D.pizzico=BAR; e2=1-h7(i,66.3,67.8); cx=X@Vector((0,0,2.1)); ap=max(e2,0.); R3=gx9(g-180,'Z').to_3x3(); tira7(D,cx+Vector((-4,4,26))*e2,X.to_3x3()@T.to_3x3().inverted()@R3@Vector((1,0,0)),X.to_3x3()@Vector((0,0,1)),0.,1-.6*ap,(-.36,.12,.92)); vis=i>66.4
        else: D.pizzico=ORL; n_=(X.to_3x3()@Vector((0,0,1))).normalized(); r_=Vector((.86,-.46,.20)); r_=(r_-n_*r_.dot(n_)).normalized(); c=X@Vector((0,0,.8))+r_*5.2; tira7(D,c,r_.cross(n_),r_,0.,1.,(.62,-.62,.48))
        [setattr(o,'hide_render',not (11.6<i<66.1)) for o in K_]; [setattr(o,'hide_render',not vis) for o in D.O]
    return dict(n=113.75,anim=anim,camp=8,lastra=44,mobili=K_+PT+FI+R_.oggetti+[w,s]+list(s.children)+L.O+D.O,mar=.03,fuori_no=('mano','pappagallo','f.tappo_isp','secchio'))
