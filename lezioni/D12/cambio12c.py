
def lez12c(l):
    g=globals(); k='_lez12c_'+l
    if k not in g: d={a:b for a,b in g.items() if not a.startswith(('_lez12c_','_gm_'))}; d['R']=r=type('R_',(dict,),{'__missing__':lambda s_,k_: g['R'][k_]})(); d['ripresa']=lambda f: (r.__setitem__(f.__name__,f),f)[1]; exec(compile(open(f'/home/claude/corso/lezioni/{l}/riprese.py').read(),l,'exec'),d); g[k]=d
    return g[k]
# ---------------------------------------------------------------- 1. LA LANCETTA: la scena di o01_pressione al suo fotogramma 60, e si muove solo la lancetta
def bar12c(i):
    v=lambda a,b: max(0.,min(1.,(i-a)/(b-a))); s=lambda a,b: sm(v(a,b)); b=6*(1-v(1,14))**2.1 if i<16 else 2*(1-(1-s(18,32))**1.15) if i<35 else 2+.5*(1-(1-v(36,41))**2)+.5*(1-(1-v(43,49))**2) if i<53 else 3+3*(1-(1-v(54,86))**1.6)
    return b+sum(a*math.exp(-(i-t0)/2.2)*math.sin((i-t0)*2.1) for t0,a in ((14.,.05),(32.,-.04),(41.,.05),(49.,.05)) if i>t0)
@ripresa
def d12_lancetta():
    D=lez12c('O01'); d=D['o01_pressione'](); d['anim'](60*1.25); ce=lambda f,n: next(c.cell_contents for a,c in zip(f.__code__.co_freevars,f.__closure__) if a==n); monta=ce(d['anim'],'monta'); la=ce(monta,'lan')
    def anim(f): monta(0.,bar12c(f/1.25))
    return dict(n=112,anim=anim,camp=d.get('camp',10),lastra=d.get('lastra',56),mobili=[la],mar=.02,fuori_no=('manometro18',))
# ---------------------------------------------------------------- 2 e 3. LE FILE: gli attrezzi, e i tre pezzi da comprare
exec(compile(open('/home/claude/corso/lezioni/comuni/fila.py').read(),'fila.py','exec'),globals()) if 'fila_attrezzi' not in globals() else None
def guanto_vuoto12c(lato):
    H=guanto12(lato); g=np.array([(3 if f==0 else 0 if f==1 else -4 if f==2 else -9) if k==0 else (6,9,6)[k-1]+f for f in range(4) for k in range(4)]+[-4,-6,4,4,4],float); h=H.H; P=np.array((0,-1.,0)); D=np.array((0,0,-1.)); A=np.cross(P,D)*(1 if H.dx else -1); T=np.eye(4); T[:3,:3]=np.c_[A,P,D]@np.linalg.inv(np.c_[h.A,h.P,h.D]); H.posa(g,T,np.array([0,0,60.])); me=h.mo.data; n=len(h.S.V)+7*len(h.orlo); bm=bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.index>=n],context='VERTS'); bm.to_mesh(me); bm.free()
    bpy.context.view_layer.update(); m2=bpy.data.meshes.new_from_object(h.mo.evaluated_get(bpy.context.evaluated_depsgraph_get())); [bpy.data.objects.remove(o) for o in list(H.O)]; q=len(m2.vertices); v=np.empty(q*3,np.float32); m2.vertices.foreach_get('co',v); v=v.reshape(-1,3); lo,hi=v.min(0),v.max(0); v[:,0]-=(lo[0]+hi[0])/2; v[:,1]-=(lo[1]+hi[1])/2; v[:,2]=(v[:,2]-lo[2])*.42; m2.vertices.foreach_set('co',v.ravel()); m2.update(); m2.polygons.foreach_set('use_smooth',[True]*len(m2.polygons)); o=bpy.data.objects.new('guanto_vuoto12',m2); bpy.context.scene.collection.objects.link(o); o['nome']='guanti'; return o
def guanti12c(): [guanto_vuoto12c(l).__setattr__('matrix_world',Matrix.Translation((x,0,z))@Matrix.Rotation(a,4,'Z')) for l,x,z,a in (('left',-.60,0,.05),('right',.60,.02,-.06))]
def riduttore_solo12c(guarn=False):
    C=object.__new__(Cambio12); C.B={}; C.riduttore('nuovo'); [setattr(o,'hide_render',not guarn) for o in C.B['nuovo'] if o.get('nome')=='guarn_nuovo']; return C
def pezzo_riduttore12c(): C=riduttore_solo12c(); [bpy.data.objects.remove(o) for o in C.B['nuovo'] if o.get('nome')=='guarn_nuovo']; [mette12(o,tra12(10.65,0,0)@rot12((1,0,0),-67)) for o in C.cart]
def due_guarn12c(): [giro12('guarn12',[(.99,.005),(1.46,.005),(1.48,.03),(1.48,.175),(1.46,.195),(.99,.195)],gomma12(False),(x,0,z),(0,1,0),72,'guarn_nuovo') for x,z in ((-1.75,.3),(1.75,-.2))]
def grasso12c():
    bi=mate12('tubetto12',lambda n,g: (n.su('Base Color',(.80,.81,.80,1)),n.su('Roughness',.34),n.su('Coat Weight',.25))); L=10.2; V=[]; n=40; Y=np.r_[np.linspace(0,.35,4),np.linspace(.6,L,22)]
    for y in Y: k=y/L; a,b=1.55+.30*k,1.55*(1-k**1.25)+.055; V+=[(a*math.cos(t)*(1 if y>.3 else .55+1.5*y),y,b*math.sin(t)*(1 if y>.3 else .55+1.5*y)) for t in np.linspace(0,2*math.pi,n,endpoint=False)]
    m=len(Y); F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m-1) for j in range(n)]+[tuple(range(n))[::-1],tuple(range((m-1)*n,m*n))]; O=[pezzo12('tubetto12',V,F,bi,'grasso12',.7),giro12('tappo12',[(0,-1.55),(.70,-1.55),(.86,-1.45,'e'),(.92,-.10,'e'),(.80,0),(0,0)],tinta12('blu12',(.015,.075,.22),.38),(0,0,0),(0,1,0),72,'grasso12',lati=18,ap=.86)]; k=np.linspace(0,1,2)
    R=np.eye(4); R[:3,:3]=[[0,1,0],[0,0,1],[1,0,0]]; pe=math.degrees(math.atan(1.55/L)); M=tra12(0,1.62,0)@rot12((0,0,1),-pe)@R
    for o in O: mette12(o,M)
    Q=_spazio_fila('tavolo.py'); y=5.5; k=y/L; a,b=1.55+.30*k,1.55*(1-k**1.25)+.055; gi=pe+math.degrees(math.atan(1.55*1.25/L*k**.25))
    for t,h,z,c in (('GRASSO',.80,-.72,(.012,.055,.16)),('AL SILICONE',.60,.14,(.012,.055,.16)),('per acqua potabile',.40,.80,(.08,.08,.09))): o=Q['testo_su'](t,h,c,'grasso12'); q=(M@np.array([z,y,b*math.sqrt(1-(z/a)**2)+.02,1.]))[:3]; o.matrix_world=mw12(tra12(*q)@rot12((0,0,1),-gi)@rot12((1,0,0),28*z/a))
fila_attrezzi('d12_attrezzi',['manometro_prova',('pappagallo',lambda: Pinza12() and None),('chiave_fissa',lambda: Chiave12c() and None,dict(lato='y')),('calibro',lambda: Calibro12c().metti(np.eye(4),0.),dict(lato='z',gira=90)),'cacciavite_taglio',('guanti',guanti12c,dict(dritto=True)),'occhiali','straccio','secchio','bacinella','spray','carta'],dove='tavolo')
fila_attrezzi('d12_pezzi',[('riduttore_nuovo',pezzo_riduttore12c,dict(dritto=True,tilt=-8)),('guarn_nuovo',due_guarn12c,dict(dritto=True)),('grasso12',grasso12c,dict(dritto=True))],dove='tavolo')
# ---------------------------------------------------------------- 4. IL RIDUTTORE TAGLIATO CHE LAVORA. È il vecchio, nel suo posto; via la metà davanti (z>0) del corpo, della calotta, dei dadi, dei codoli e dei tubi fino a otto centimetri. La molla, la vite e i piattelli restano interi


CT12c=eval(os.environ.get('CAMT12c','((4.0,.35,80),(4.0,0,0),118)')); YB12c=8.0; XG12c=-.54; XM12c=3.24; XS12v=3.10; PC12c=.20
def ta12c(nome,c,r=.52,m=.0): return tinta12(nome,c,r,m)
def matta12c(o,mc):
    me=o.data; me.materials.append(mc); k=len(me.materials)-1; V=me.vertices
    for p in me.polygons:
        if all(abs(V[v].co.y)<2e-4 for v in p.vertices) and abs(p.normal.y)>.9: p.material_index=k; p.use_smooth=False
    return o
def scat12c(x0,x1,y0,y1,z0,z1,m): V=[(x,y,z) for z in (z0,z1) for y in (y0,y1) for x in (x0,x1)]; return pezzo12('t',V,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],m,ang=.1)
def mezzo12c(nome,P,m,mc,d=(1,0,0),id=None,n=48):
    d=np.array(d,float); e=np.array([0,1.,0]) if abs(d[0])>.5 else np.array([1.,0,0]); q=len(P); V=[]
    for i in range(n+1): t=math.pi*i/n; c=e*math.cos(t)-np.array([0,0,1.])*math.sin(t); V+=[d*l+c*r for r,l in P]
    o=pezzo12(nome,V,[(i*q+j,i*q+(j+1)%q,(i+1)*q+(j+1)%q,(i+1)*q+j) for i in range(n) for j in range(q)]+[tuple(range(q)),tuple(n*q+j for j in range(q))[::-1]],m,id); return matta12c(o,mc)
class Membrana12c:
    R0,R1,RB,SP=1.40,1.94,2.30,.13
    def __init__(s,m,mc,n=44):
        s.r=np.r_[np.linspace(0,s.R0,4),np.linspace(s.R0,s.R1,13)[1:],s.RB]; s.n=n; q=len(s.r); I=lambda l,i,j: l*(n+1)*q+i*q+j; F=[]
        for i in range(n):
            for j in range(q-1): F+=[(I(0,i,j),I(0,i,j+1),I(0,i+1,j+1),I(0,i+1,j)),(I(1,i,j),I(1,i+1,j),I(1,i+1,j+1),I(1,i,j+1))]
            F.append((I(0,i,q-1),I(1,i,q-1),I(1,i+1,q-1),I(0,i+1,q-1)))
        a=len(F); F+=[(I(0,i,j),I(1,i,j),I(1,i,j+1),I(0,i,j+1)) for i in (0,n) for j in range(q-1)]; s.o=oggetto('membrana12',[(0,0,0)]*(2*(n+1)*q),F,m); s.o['nome']='membrana12'; s.o.data.materials.append(mc); [setattr(s.o.data.polygons[z],'material_index',1) for z in range(a,len(F))]; [setattr(s.o.data.polygons[z],'use_smooth',False) for z in range(a,len(F))]; s.posa(0.)
    def x(s,r,ap): r=np.asarray(r,float); u=np.clip((r-s.R0)/(s.R1-s.R0),0,1); return XM12c-ap*(.5+.5*np.cos(math.pi*u))+.16*np.sin(math.pi*u)**1.5
    def posa(s,ap):
        x=s.x(s.r,ap); V=[]
        for dx in (0.,s.SP):
            for i in range(s.n+1): t=math.pi*i/s.n; V.append(np.c_[x+dx,s.r*math.cos(t),-s.r*math.sin(t)])
        V=np.concatenate(V); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
class Molla12c:
    def __init__(s,m,r=1.18,filo=.13,giri=7.5,n=300,k=10): s.r,s.f,s.g,s.n,s.k=r,filo,giri,n,k; s.o=oggetto('molla12',[(0,0,0)]*(n*k),[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]+[tuple(range(k))[::-1],tuple(range((n-1)*k,n*k))],m); s.o['nome']='molla12'
    def posa(s,x0,x1):
        t=np.linspace(0,s.g,s.n); L=x1-x0-2*s.f; m=.9; pi_=2*s.f*1.02; at=(L-2*m*pi_)/(s.g-2*m); x=x0+s.f+np.where(t<m,t*pi_,np.where(t>s.g-m,L-(s.g-t)*pi_,m*pi_+(t-m)*at)); a=2*math.pi*t+math.pi/2; C=np.stack([x,s.r*np.sin(a),s.r*np.cos(a)],-1); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N_=np.stack([0*a,np.sin(a),np.cos(a)],-1); B=np.cross(T,N_); th=np.arange(s.k)*2*math.pi/s.k; V=(C[:,None]+s.f*(np.cos(th)[None,:,None]*N_[:,None]+np.sin(th)[None,:,None]*B[:,None])).reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
def vite_x12c(m,x0,x1,mt):
    pa=.20; o=vite12('vitec12',[(0,x0),(.24,x0),(.30,x0+.06)]+[(r,y,'f') for r,y,_ in fila12(x0+.07,x1-.10,.335,pa)]+[(.27,x1-.06),(.27,x1),(0,x1)],m,dict(passo=pa,alto=.065),48); o['nome']='vite_riduttore'; o.data.transform(mw12(rot12((0,0,1),-90))); te=giro12('testac12',[(0,x1-.02),(.577,x1-.02,'e'),(.577,x1+.42,'e'),(.46,x1+.50),(0,x1+.50)],m,(0,0,0),(1,0,0),48,'vite_riduttore',ap=.5); return [o,te]
def tinte12c(): return dict(ott=ta12c('tgott12',(.50,.315,.050),.50,.12),dado=ta12c('tgdado12',(.285,.165,.040),.52,.12),cod=ta12c('tgcod12',(.52,.35,.115),.52,.10),rame=ta12c('tgrame12',(.50,.175,.075),.50,.12),pla=ta12c('tgpla12',(.165,.205,.265),.58),gom=ta12c('tggom12',(.020,.020,.022),.72),mem=ta12c('tgmem12',(.43,.095,.050),.60),sta=ta12c('tgsta12',(.42,.42,.41),.5,.2),acc=ta12c('tgacc12',(.50,.51,.53),.5,.2),ste=ta12c('tgste12',(.72,.60,.34),.5,.15))
def settore12c(nome,P,m,a,da,id=None,n=6):
    q=len(P); V=[]
    for t in np.radians(np.linspace(a-da,a+da,n)): c=np.array([0,math.cos(t),-math.sin(t)]); V+=[np.array([l,0,0])+c*r for r,l in P]
    return pezzo12(nome,V,[(i*q+j,i*q+(j+1)%q,(i+1)*q+(j+1)%q,(i+1)*q+j) for i in range(n-1) for j in range(q)]+[tuple(range(q)),tuple((n-1)*q+j for j in range(q))[::-1]],m,id)
def filetto_x12c(P,m,filo,n=96): o=vite12('t',P,m,filo,n); o.data.transform(mw12(rot12((0,0,1),-90))); return o
def scava_corpo12c(co,m):
    Z0=(0,0,0); X,Y=(1,0,0),(0,1,0); t=lambda P,d=X,n=72: giro12('t',P,m,Z0,d,n); fondi12(co,[t([(0,-1.42),(1.3,-1.42),(1.3,1.42),(0,1.42)],Y)],[t([(0,-1.62),(1.15,-1.62),(1.15,-.36),(0,-.36)]),scat12c(-.93,-.42,-1.55,-.9,-.75,.75,m),t([(0,.12),(1.15,.12),(1.15,1.85),(1.30,2.10),(1.74,2.75),(1.93,3.00),(1.93,3.2),(0,3.2)]),scat12c(.34,.93,.9,1.55,-.75,.75,m),t([(0,-.6),(.82,-.6),(.82,.3),(0,.3)]),filetto_x12c([(0,XS12v),(2.31,XS12v),(2.31,XS12v+.17)]+[(r,y,'f') for r,y,_ in fila12(XS12v+.19,4.06,2.35,PC12c)]+[(2.21,4.10),(2.21,4.4),(0,4.4)],m,dict(passo=PC12c,alto=.14))]); return co
def calotta_vera12c(ca,m):
    c0=XM12c+.13; fondi12(ca,[filetto_x12c([(0,c0),(2.20,c0),(2.20,c0+.04)]+[(r,y,'f') for r,y,_ in fila12(c0+.06,3.98,2.31,PC12c)]+[(2.18,4.0),(2.18,4.14),(0,4.14)],m,dict(passo=PC12c,alto=.125))],[giro12('t',[(0,3.0),(1.95,3.0),(1.95,4.35),(1.74,4.75),(1.74,8.75),(1.5,9.05),(.64,9.05),(.64,9.86),(.42,9.86),(.42,10.4),(0,10.4)],m,(0,0,0),(1,0,0),96)]); return ca
def cartuccia12c(TI,meta=False):
    acc,oa=tinta12('acciaioc12',(.56,.57,.585),.30,.85),chiaro12('tornito12',False); f=(lambda n,P,m,mc,id: mezzo12c(n,P,m,TI[mc],id=id)) if meta else (lambda n,P,m,mc,id: giro12(n,P,m,(0,0,0),(1,0,0),72,id)); o_=[(.795+.066*math.cos(t),-.12+.066*math.sin(t)) for t in np.linspace(0,2*math.pi,14,endpoint=False)]; gz=XG12c
    ferme=[f('sedec12',[(.42,gz+.03),(.45,gz),(.53,gz),(.60,gz+.09),(.80,gz+.12),(.80,-.20),(.735,-.19),(.735,-.05),(.80,-.04),(.80,.12),(1.05,.12),(1.05,.28),(.42,.28)],acc,'acc','sede12'),f('oringc12',o_,gomma12(False),'gom','sede12'),f('gabbia12',[(1.72,XS12v),(2.29,XS12v),(2.29,XM12c),(1.72,XM12c)],acc,'acc','sede12')]+[settore12c('gabbia12',[(.90,.20),(1.10,.20),(1.10,1.83),(1.24,2.08),(1.68,2.75),(1.86,3.0),(1.86,XM12c-.01),(1.66,XM12c-.01),(1.60,2.95),(1.04,2.1),(.90,1.85)],acc,a,7.,'sede12') for a in ((52.,128.) if meta else (52.,128.,232.,308.))]
    mobili=[f('gommac12',[(.13,gz-.21),(.64,gz-.21),(.64,gz),(.13,gz)],gomma12(True),'gom','gomma12'),f('stelo12c',[(0,gz-.62),(.24,gz-.62),(.24,gz-.36),(.72,gz-.36),(.72,gz-.12),(.65,gz-.12),(.65,gz-.215),(.13,gz-.215),(.13,XM12c-.17),(1.12,XM12c-.17),(1.12,XM12c-.005),(0,XM12c-.005)],oa,'ste','stelo12')]; return ferme,mobili
def inserto12c(m): return filetto_x12c([(.62,9.07),(.62,9.84),(.36,9.84)]+[(r,y,'f') for r,y,_ in fila12(9.80,9.11,.285,.20)]+[(.36,9.07)],m,dict(passo=.20,alto=.07,dentro=True,fase=.5),48)
def piattelli12c(m): return giro12('piattello12',[(0,XM12c+.135),(1.42,XM12c+.135),(1.42,XM12c+.26),(.86,XM12c+.26),(.80,XM12c+.44),(0,XM12c+.44)],m,(0,0,0),(1,0,0),64,'molla12'),giro12('piattello12',[(0,8.44),(.80,8.44),(.86,8.58),(1.42,8.58),(1.42,8.72),(0,8.72)],m,(0,0,0),(1,0,0),64,'molla12')
def interno12c(C):
    TI=tinte12c(); acc=tinta12('acciaioc12',(.56,.57,.585),.30,.85); dentro=ta12c('dentro12',(.33,.225,.075),.62,.35); co,ca,vi=C.B['vecchio'][:3]; vi.hide_render=True; C.B['vecchio']=[o for o in C.B['vecchio'] if o is not vi]; scava_corpo12c(co,dentro); calotta_vera12c(ca,ca.data.materials[0]); ins=inserto12c(acc); ins['nome']='calotta_vecchio'; da=giro12('controdadoc12',[(.345,10.0),(.577,10.0,'e'),(.577,10.34,'e'),(.345,10.34)],acc,(0,0,0),(1,0,0),48,'controdado12',ap=.5)
    F=[(co,'ott'),(ca,'pla'),(ins,'acc')]+[(o,'gom') for o in C.B['vecchio'] if o.get('nome')=='guarn_vecchio']+[(o,'dado') for o in C.D.values()]
    for o in C.fissi:
        n=o.get('nome'); z=[v.co.z/K for v in o.data.vertices]
        if n=='codolo': F.append((o,'cod'))
        elif n=='saldatura' and min(abs(min(z)),abs(max(z)))<7.: F.append((o,'sta'))
        elif n=='rame': k=1 if max(z)>0 else -1; fondi12(o,(),[giro12('t',[(0,k*4.8),(.95,k*4.8),(.95,k*9.4),(0,k*9.4)] if k>0 else [(0,-9.4),(.95,-9.4),(.95,-4.8),(0,-4.8)],dentro,(0,0,0),(0,1,0),64)]); F.append((o,'rame'))
    for o,m in F: fondi12(o,(),[scat12c(-7.,14.,-YB12c,YB12c,0.,9.,dentro)]); matta12c(o,TI[m])
    fe,mo=cartuccia12c(TI,True); p1,p2=piattelli12c(acc); return dict(asta=mo+[p1],vite=vite_x12c(acc,8.72,10.92,acc),spinta=[p2],membrana=Membrana12c(ta12c('mem12',(.36,.080,.045),.62),TI['mem']),molla=Molla12c(acc,giri=8.5,n=340))
def strada12c(s,su):
    g=max(.02,s); xg=XG12c-g/2; A=[(0,-8.95,.80),(0,-2.1,.80),(-.55,-1.62,.24),(-.67,-1.28,.20)]; B=[(-.40,-.28,.11),(.28,-.28,.11),(.62,-.05,.30),(.66,.80,.26),(.64,1.40,.24),(.25,2.1,.62),(0,3.0,.80),(0,8.95,.80)]
    if not su: return A+[(xg-.05,-.95,.12),(xg,-.70,g*.32),(xg,-.47,g*.32)]+B
    return A+[(-1.24,-.93,.11),(-1.52,-.30,.07),(-1.52,.30,.07),(-1.24,.93,.11),(xg-.05,.95,.12),(xg,.70,g*.32),(xg,.47,g*.32),(-.40,.28,.11),(.28,.28,.11)]+B[2:]
def apre12c(i):
    s=.30*(va12b(i,2,14)-va12b(i,42,56)); k=.40*va12b(i,62,76); s+=.10*math.sin(math.pi*va12b(i,62.5,77.))**1.3; s+=.30*va12b(i,79.5,86)-(.30-.175)*va12b(i,90,96); return s+(.006*math.sin(i*1.7)*va12b(i,13,16)*(1-va12b(i,40,43))),k
@ripresa
def d12_taglio():
    C=Cambio12(vecchio=True,cam=CT12c); D=interno12c(C); PT=ZP12c(); FA=Faccia(PT,-1.80,1.05,-9.0,1.2,.02,acqua_tagliata_l('acquar12c',1.55,(.035,.105,.150),(.30,.48,.56)),d=.035,nome='acqua_rete'); FB=Faccia(PT,-1.05,4.25,-2.1,9.0,.02,acqua_tagliata_l('acquac12c',.95,(.21,.42,.50),(.62,.80,.85)),d=.035,nome='acqua_casa')
    q=lambda x0,x1,y0,y1: np.array([(x0,y0),(x1,y0),(x1,y1),(x0,y1)]); ZA=FA.zona([q(-.95,.95,-9.0,-1.42),q(-.93,-.42,-1.55,-1.0),q(-1.62,-.36,-1.15,1.15)]); ZA[FA.zona([q(XG12c,-.30,-.42,.42)])>0]=0; FA.mostra(FA.livello(ZA,12)); y=np.linspace(1.93,-1.93,40)
    ci=[tappo_acqua12c(PT,k,FA.m if k<0 else FB.m) for k in (-1,1)]
    bo=mat('bollina12c',c=(.93,.97,1.),r=.18,coat=.4)[0]; rg=np.random.default_rng(6); N_=88; O=[]
    for j in range(N_): o=giro12('bollina12c',[(.036*math.sin(a),-.036*math.cos(a)) for a in np.linspace(0,math.pi,7)],bo,(0,0,0),(0,1,0),10); o['nome']='acqua_casa'; O.append(o)
    z0=rg.uniform(0,1,N_); la=rg.uniform(-.92,.92,N_); su=rg.uniform(0,1,N_)<.42; gr=rg.uniform(.75,1.45,N_); fondo=rg.uniform(.0,.05,N_); passi=np.arange(0,112,.25); corsa=np.r_[0,np.cumsum([(apre12c(p)[0]/.30)**1.2*(.13 if p>95 else 1.)*.25/15. for p in passi])]
    sa=grumo(.0105,3.1,'granello'); sa.data.materials[0]=ta12c('sabbia12c',(.36,.24,.115),.9); sa['nome']='granello'; sa.scale=(.0095,.0085,.0085); ARR=[(79.,-.1,-9.2),(80.6,-.1,-5.4),(82.2,-.15,-2.2),(83.3,-.66,-1.3),(84.2,-1.30,-.95),(85.0,-1.50,.1),(85.7,-1.25,.88),(86.4,-.75,.86),(87.2,XG12c-.09,.545),(120.,XG12c-.09,.545)]
    def anim(f):
        i=f/1.25; s,k=apre12c(i); [mette12(o,tra12(-s,0,0)) for o in D['asta']]; [mette12(o,tra12(-k,0,0)@rot12((1,0,0),-720*k/.40)) for o in D['vite']]; [mette12(o,tra12(-k,0,0)) for o in D['spinta']]; D['membrana'].posa(s); D['molla'].posa(XM12c+.26-s,8.58-k)
        B=[(XG12c,-.42),(.28,-.42),(.28,-1.05),(.12,-1.05),(.12,-1.15),(1.85,-1.15),(2.10,-1.30),(2.75,-1.74),(3.00,-1.93),(3.20,-1.93)]+list(zip(D['membrana'].x(np.abs(y[::-1]),s),y[::-1]))+[(3.20,1.93),(3.00,1.93),(2.75,1.74),(2.10,1.30),(1.85,1.15),(.93,1.15),(.93,1.42),(.95,1.42),(.95,9.0),(-.95,9.0),(-.95,1.42),(.34,1.42),(.34,1.15),(.12,1.15),(.12,1.05),(.28,1.05),(.28,.42),(XG12c,.42)]; FB.mostra(FB.livello(FB.zona([np.array(B)]),12))
        x=float(np.interp(i,np.r_[passi,passi[-1]+.25],corsa)); x9=float(np.interp(90.,np.r_[passi,passi[-1]+.25],corsa)); SS=[]
        for up in (False,True): P=np.array(strada12c(max(s,.10),up)); t=np.r_[0,np.cumsum(np.hypot(*np.diff(P[:,:2],axis=0).T)*(.10+.5*(P[1:,2]+P[:-1,2])))]; SS.append((P,t/t[-1]))
        for j,o in enumerate(O):
            P,t=SS[int(su[j])]; z=(z0[j]+x)%1.
            if su[j] and i>90: zb=(z0[j]+x9)%1.; g_=float(t[11]); z=zb if zb<g_ else z
            a,b,w=[float(np.interp(z,t,P[:,c])) for c in range(3)]; a2,b2=[float(np.interp(min(1.,z+.004),t,P[:,c])) for c in range(2)]; d=np.array([a2-a,b2-b]); d/=np.linalg.norm(d)+1e-9; p=np.array([a-d[1]*w*la[j],b+d[0]*w*la[j]]); o.location=v3(p[0],p[1],.02+fondo[j]); o.scale=(gr[j]*min(1.,.55+w),)*3; o['nome']='acqua_rete' if (p[0]<XG12c+.1 and p[1]<1.2) or p[1]<-1.2 else 'acqua_casa'; o.hide_render=bool(s<.02 and abs(p[1])<.6 and p[0]<.1 and False)
        ts=[a for a,*_ in ARR]; sa.location=v3(float(np.interp(i,ts,[a[1] for a in ARR])),float(np.interp(i,ts,[a[2] for a in ARR])),.05); sa.rotation_euler=(i*.9 if i<87.2 else 2.,i*1.3 if i<87.2 else 1.,0); sa.hide_render=bool(i<79.)
    MO=D['asta']+D['vite']+D['spinta']+[D['membrana'].o,D['molla'].o,FA.o,FB.o,sa]+O+ci; return dict(vero=False,n=136,anim=anim,camp=12,lastra=64,ricalco=False,mobili=MO,mar=.03,fuori_no=('acqua_rete','acqua_casa','granello','vite_riduttore','molla12','membrana12','stelo12','gomma12'))
def ZP12c(): return Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1))
def tappo_acqua12c(P,k,m):
    n=24; V=[tuple(v3(0,k*(YB12c+.02),0))]+[tuple(v3(.95*math.cos(t),k*(YB12c+.02),.95*math.sin(t))) for t in np.linspace(0,math.pi,n)]; o=oggetto('tappoa12c',V,[(0,i,i+1) for i in range(1,n)],ta12c('acquat12b' if k<0 else 'acquat12a',(.045,.120,.165) if k<0 else (.16,.33,.40),.08),False); o['nome']='acqua_rete' if k<0 else 'acqua_casa'; return o
@ripresa
def d12_intero(): Cambio12(vecchio=True,cam=CT12c); return dict(vero=False,n=1,anim=lambda f:None,camp=14,lastra=64,ricalco=False)

PRE12c=os.environ.get('PRE12C','/home/claude/corso/lezioni/D12/prese12c.json'); a12c=lambda *v: np.array(v,float)
def memo12c(nome,fa):
    if not hasattr(memo12c,'D'): memo12c.D=_js12.load(open(PRE12c)) if os.path.exists(PRE12c) else {}
    if nome not in memo12c.D: g,T=fa(); memo12c.D[nome]=[np.round(g,3).tolist(),np.round(T,5).tolist()]; os.environ.get('PRESE_SCRIVI') and (open(PRE12c+'.n','w').write(_js12.dumps(memo12c.D)),os.replace(PRE12c+'.n',PRE12c))
    g,T=memo12c.D[nome]; return np.array(g),np.array(T)
def presa12c(m,nome,ct,T0,sdf,go,ap=1.2,go2=None,**q):
    go=np.array(go,float); g,T=memo12c(nome,lambda: m.prendi(ct,T0,sdf,go=go,dice=nome,**{**PO12b,**dict(storta=.2),**q})); L=lambda d: np.array(d,float)/np.linalg.norm(d)
    ga,Ta=memo12c(nome+'_ap',lambda: m.prendi({k:(np.array(c[0],float)-L(c[1])*ap,c[1]) for k,c in ct.items()},T,sdf,go=go,g0=g+APRE12*.7,dice=nome+'_ap',prove=1,tt=1.2,fermo=.05,storta=.6)); return g,T,go if go2 is None else np.array(go2,float),ga,Ta
SP12c=np.ones(21); SP12c[[0,4,8,12,16,18]]=-1; MS12c=np.diag([-1.,1,1,1])
def specchio12c(Q,x=0.): g,T,go,ga,Ta=Q; q=lambda M: tra12(2*x,0,0)@MS12c@M@MS12c; return g*SP12c,q(T),np.array([2*x-go[0],go[1],go[2]]),ga*SP12c,q(Ta)
def sfila12c(m,Q,o,w,L=None,R=5.): d=(np.array(L,float) if L is not None else -(Q[1][:3,:3]@m.H.D))*R*w; T=slerp12(Q[1],Q[4],o); T[:3,3]+=d; return Q[0]*(1-o)+Q[3]*o,T,Q[2]+d*.7
def entra12c(m,Q,i,a,b,v,**k): g,T,go=sfila12c(m,Q,1-va12b(i,b-1.2,b),1-va12b(i,b-3.,b-.8),**k); d=np.array(v,float)*(1-va12b(i,a,b-1.6)); T=T.copy(); T[:3,3]+=d; return g,T,go+d
def esce12c(m,Q,i,a,b,v,**k): g,T,go=sfila12c(m,Q,va12b(i,a,a+1.2),va12b(i,a+.7,a+3.),**k); d=np.array(v,float)*va12b(i,a+1.8,b)**1.15; T=T.copy(); T[:3,3]+=d; return g,T,go+d
def lista12c(o,vede): [setattr(q,'hide_render',not vede) for q in (o if isinstance(o,list) else [o])]
def luce12c(p,q,e=None):
    o=bpy.data.objects['torcia12']; o.location=v3(*p); o.rotation_euler=(Vector(v3(*q))-Vector(v3(*p))).to_track_quat('-Z','Y').to_euler(); e and setattr(o.data,'energy',float(e))
def estruso12c(nome,G_,h,m,id=None,sm=.045):
    import shapely; G_=shapely.orient_polygons(G_.simplify(.004)); C=np.array(G_.exterior.coords)[:-1]; n=len(C); d1=np.roll(C,-1,0)-C; d0=C-np.roll(C,1,0); n1=np.c_[d1[:,1],-d1[:,0]]/np.linalg.norm(d1,axis=1)[:,None]; n0=np.c_[d0[:,1],-d0[:,0]]/np.linalg.norm(d0,axis=1)[:,None]; b=n0+n1; b/=np.maximum(.35,(b*b).sum(1)/2)[:,None]**1.; I=C-b*sm; V=[(x,y,-z) for y,P in ((-h/2,I),(-h/2+sm,C),(h/2-sm,C),(h/2,I)) for x,z in P]; F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(3) for j in range(n)]
    T=shapely.constrained_delaunay_triangles(shapely.Polygon(C)); K_={tuple(np.round(p,5)):j for j,p in enumerate(C)}; t=[tuple(K_[tuple(np.round(q,5))] for q in np.array(x.exterior.coords)[:3]) for x in T.geoms]; F+=[x[::-1] for x in t]+[tuple(3*n+j for j in x) for x in t]; return pezzo12(nome,V,F,m,id,.5)
class Chiave12c:
    LU=12.7; SP=.46
    def __init__(s):
        import shapely; from shapely import affinity as af; P=shapely.Point; bo=lambda cx,r,w,g: af.rotate(P(cx,0).buffer(r,32).difference(shapely.box(cx-3,-w/2,cx+w*.34,w/2).union(P(cx+w*.34,0).buffer(.001))),g,origin=(cx,0)); a=bo(0,1.13,1.012,-15); b=af.rotate(P(0,0).buffer(1.20,32).difference(shapely.box(-3,-.557,.38,.557)),-15,origin=(0,0)); b=af.translate(af.rotate(b,180,origin=(0,0)),s.LU,0); ma=shapely.Polygon([(.55,-.62),(2.0,-.50),(s.LU-2.,-.54),(s.LU-.55,-.66),(s.LU-.55,.66),(s.LU-2.,.54),(2.0,.50),(.55,.62)]); G_=shapely.unary_union([a,b,ma]).buffer(-.12,8).buffer(.24,8).buffer(-.12,8); G_=G_.difference(af.rotate(shapely.box(-3,-.506,.33,.506),-15,origin=(0,0))).difference(af.translate(af.rotate(shapely.box(-3,-.557,.38,.557),165,origin=(0,0)),s.LU,0)); G_=max(G_.geoms,key=lambda q:q.area) if hasattr(G_,'geoms') else G_
        cr=tinta12('cromoc12',(.40,.40,.405),.24,1.,.35); s.O=[estruso12c('chiave12',G_,s.SP,cr,'chiave_fissa')]; r=shapely.Polygon([(2.2,-.27),(s.LU-2.2,-.30),(s.LU-2.2,.30),(2.2,.27)]).buffer(.12,8); s.O+= [estruso12c('chiave12',r,.02,tinta12('cromoo12',(.20,.20,.205),.5,1.,.5),'chiave_fissa',.004) for _ in (0,1)]; s.d=[tra12(0,0,0),tra12(0,s.SP/2,0),tra12(0,-s.SP/2,0)]; s.M=np.eye(4); s.metti(s.M)
    def metti(s,M): s.M=np.array(M,float); [mette12(o,s.M@d) for o,d in zip(s.O,s.d)]; return s.M
def vite_due12c(C,quale='nuovo'):
    [setattr(o,'hide_render',True) for o in C.B[quale] if o.get('nome')=='vite_riduttore']; C.B[quale]=[o for o in C.B[quale] if o.get('nome')!='vite_riduttore']; m=tinta12('ferron12' if quale=='nuovo' else 'ferrov12',(.62,.63,.64) if quale=='nuovo' else (.20,.17,.145),.22 if quale=='nuovo' else .62,1. if quale=='nuovo' else .7,0. if quale=='nuovo' else .7); da=giro12('controdadoc12',[(.345,10.0),(.52,10.0,'e'),(.577,10.04,'e'),(.577,10.30,'e'),(.52,10.34,'e'),(.345,10.34)],m,(0,0,0),(1,0,0),72,'controdado12',ap=.5)
    vi=[giro12('testac12',[(0,10.93),(.52,10.93,'e'),(.577,10.97,'e'),(.577,11.33,'e'),(.50,11.40),(.30,11.42),(.26,11.36),(0,11.36)],m,(0,0,0),(1,0,0),72,'vite_riduttore',ap=.5)]+([] if globals().get('FINTO12') else [vite_x12c(m,9.6,10.95,m)[0]]); R=lambda g: rot12((1,0,0),-g)
    if globals().get('FINTO12'): vi.append(giro12('gambo12',[(0,9.6),(.33,9.6),(.33,10.95),(0,10.95)],m,(0,0,0),(1,0,0),24,'vite_riduttore'))
    def gira(d,v,g0=0.): mette12(da,R(d)); [mette12(o,tra12(-v/360*.10,0,0)@R(v+g0)) for o in vi]
    return [da]+vi,gira
FACCE12c=lambda a: a%60
def chiave_su12c(x,fi,r=0.): t=math.radians(fi); u=a12c(0,math.sin(t),math.cos(t)); y=a12c(1.,0,0); M=np.eye(4); M[:3,:3]=np.c_[u,y,np.cross(u,y)]; M[:3,3]=a12c(x,0,0)+u*r; return M
XD12c,XV12c=10.24,11.16
CR12c=eval(os.environ.get('CAMR12c','((52,17,38),(6.7,-1.1,.6),90)'))
def sin_calotta12c(S):
    q=lambda t,x,r=2.3: (a12c(x,r*math.sin(math.radians(t)),r*math.cos(math.radians(t))),-a12c(0,math.sin(math.radians(t)),math.cos(math.radians(t)))); return presa12c(S,'sin_calotta',{'t':q(40,5.3),'i':q(196,4.9),'m':q(204,6.2),'a':q(210,7.4)},palmo12b(S,a12c(.05,-.30,-.95),a12c(0,.95,-.30),a12c(5.9,-3.4,3.2)),unione12b(CORPO12b,TUBI12b),(-12,-22,34),storta=.25)
def des_chiave12c(D):
    ma=lambda P: (lambda q: np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0))(np.abs(P-a12c(6.4,0,0))-a12c(6.4,.23,.54)); return presa12c(D,'des_chiave',{'i':(a12c(10.7,-.15,.54),a12c(0,.3,-1)),'m':(a12c(9.3,-.23,.2),a12c(0,1,0)),'a':(a12c(7.9,-.23,.2),a12c(0,1,0)),'t':(a12c(8.6,.23,-.1),a12c(0,-1,0))},palmo12b(D,a12c(-.50,-.1,.80),a12c(.1,-1,0),a12c(10.2,1.9,-2.2)),ma,(30,12,-20),storta=.35)
FA12c,FB12c,FM12c=18.,-42.,-12.
@ripresa
def d12_regola():
    C=Cambio12(vecchio=False,nuovo=True,cam=CR12c); luce12c((34,44,52),(8.5,-.5,0)); KV,gira=vite_due12c(C); H=Chiave12c(); D,S=guanto12('right'),guanto12('left'); QS=sin_calotta12c(S); sp=tra12(.45,0,0); QS=(QS[0],sp@QS[1],QS[2],QS[3],sp@QS[4]); QD=des_chiave12c(D)
    TI=[(10.2,14.,FA12c,FB12c),(14.,16.4,FB12c,FA12c),(16.4,18.8,FA12c,FM12c),(20.,23.4,FM12c,FB12c),(24.6,28.6,FB12c,FA12c),(28.6,31.,FA12c,FB12c),(31.,33.6,FB12c,FM12c),(39.,41.4,FM12c,FA12c),(41.4,43.8,FA12c,FB12c),(43.8,47.8,FB12c,FA12c),(50.6,55.4,FA12c,FM12c),(56.2,58.4,FM12c,FA12c),(58.4,60.6,FA12c,FB12c),(60.6,64.,FB12c,FA12c)]; ST=(1,3,5,8,10,12)
    def chiave(i):
        fi=FA12c; da=vi=0.; r=1.45*(1-va12b(i,8.2,9.9))+1.45*va12b(i,64.6,66.2)
        for k,(a,b,p,q) in enumerate(TI):
            u=va12b(i,a,b); fi=p+(q-p)*u if i>=a else fi; g=(q-p)*u
            if k in ST: r+=1.45*math.sin(math.pi*min(1.,max(0.,(i-a+.1)/(b-a+.2))))**.6 if a<i<b else 0.
            elif k<3 or k>10: da+=g
            else: vi+=g
        return XD12c+(XV12c-XD12c)*(va12b(i,20.8,22.6)-va12b(i,51.8,54.)),fi,r,da,vi
    def anim(f):
        i=f/1.25; x,fi,r,da,vi=chiave(i); gira(da-FACCE12c(FA12c),vi,-FACCE12c(FB12c)); e=1-va12b(i,1.2,8.6)+va12b(i,65.8,75.); v=a12c(13,-23,24)*e**1.1; M=tra12(*v)@chiave_su12c(x,fi,r); H.metti(M); si=1.3<i<74.8; lista12c(H.O,si); go=a12c(22,-20,30)*.7+punto12b(chiave_su12c(x,fi,r),QD[2])*.3+v; Q=vivo12b((QD[0],M@QD[1],go,QD[3],QD[4]),i,1.,.6); mette12b(D,Q,si)
        Q=vivo12b(QS,i,2.); Q=entra12c(S,Q,i,.8,7.6,(-14,-14,20),L=(-.2,-.75,.62),R=4.5) if i<8 else esce12c(S,Q,i,65.,73.6,(-15,-15,22),L=(-.2,-.75,.62),R=4.5) if i>64.8 else Q; mette12b(S,Q,.9<i<73.5); a,b=scossa12b(i,[(5.4,(-3.,2.)),(20.6,(3.,-2.)),(28.6,(-3.,2.)),(50.6,(2.,2.)),(65.,(2.,-3.))]); C.corpo('nuovo',None,(a,b+12*va12b(-fi,5,42)*(1-e)))
    return dict(vero=False,n=96,anim=anim,camp=12,lastra=48,ricalco=False,mobili=C.oggetti()+KV+H.O+D.O+S.O,fuori_no=('mano','chiave_fissa','controdado12','vite_riduttore','cartellino'),mar=.04)
# ---------------------------------------------------------------- 6. I BORDI: via l'ultimo pezzo di gomma, e lo straccio sui due bordi
def curva12c(P,n):
    P=np.array([list(p) for p in P],float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); t=np.linspace(0,1,24,endpoint=False)[:,None]; L=np.vstack([.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for a,b,c,d in zip(Q,Q[1:],Q[2:],Q[3:])]+[P[-1:]]); u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]; k=np.linspace(0,u[-1],n); return np.stack([np.interp(k,u,L[:,j]) for j in range(3)],1),k,[u[24*j] for j in range(len(P))]
def cotone12c(c=(.36,.35,.32)): return mate12('cotone12',lambda n,g: (n.su('Base Color',mx12(n,ra12(n,nz12(n,g,7.,6.,.65),.50,.72,0,.75),mx12(n,ra12(n,nz12(n,g,30.,4.,.6,3.),.3,.7),tuple(x*.80 for x in c),c),(.10,.085,.065))),n.su('Roughness',.96),n.su('Sheen Weight',.15),n.su('Normal',n('ShaderNodeBump',{'Height':mf12(n,.5,n('ShaderNodeTexVoronoi',{'Vector':g,'Scale':130.}).outputs[0],nz12(n,g,24.,5.,.65)),'Strength':.6,'Distance':.018}).outputs[0])))
class Straccio12c:
    def __init__(s,na=120,nu=96): s.na,s.nu=na,nu; s.a=2*math.pi*np.arange(na)[None]/na; F=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(nu-1) for j in range(na)]+[tuple((nu-1)*na+j for j in range(na))]; s.o=oggetto('straccio12',[(0,0,0)]*(na*nu),F,cotone12c(),True); s.o['nome']='straccio'
    def posa(s,P,verso=0,q=0.,dado=None):
        C,u,up=curva12c(P,s.nu); up=up[2]; a=s.a; u=u[:,None]; S_=lambda x: (lambda q: q*q*(3-2*q))(np.clip(x,0,1)); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; X=np.zeros_like(C); x=np.array([1.,0,0]); x-=T[0]*(x@T[0])
        for i in range(s.nu): x=x-T[i]*(x@T[i]); x/=np.linalg.norm(x); X[i]=x
        Y=np.cross(T,X); w=np.clip(u/1.1,0,1); r=1.30*np.sqrt(1-(1-w)**2)-.52*np.exp(-((u-up)/1.0)**2)*S_(u/1.2); co=u-up; rx=r+.95*S_((co-.4)/4.5); ry=r*(1-.84*S_((co-.3)/4.0)); f=.5*np.cos(5*a+.7+.5*u)+.35*np.cos(8*a+2.1-.6*u)+.3*np.cos(11*a+4+.9*u)+.25*np.cos(3*a+1+.3*u); am=(.05+.10*S_(u/1.5)+.05*S_(co/2))*S_(u/.8); x_=(rx+am*f)*np.cos(a); y_=(ry+am*f*(1-.6*S_(co/4)))*np.sin(a)+S_((co-.8)/3.2)*(.34*np.cos(2.2*x_+.55*u+1)+.17*np.cos(4.3*x_-.5*u)); Q=C[:,None]+x_[...,None]*X[:,None]+y_[...,None]*Y[:,None]
        if verso:
            y=Q[...,1]*-verso; rr=np.hypot(Q[...,0],Q[...,2]); den=4.35-y; fa=np.clip((rr-.95)/.10,0,1); fu=np.clip((1.62-rr)/.10,0,1); su=np.maximum(0.,-den+.03)*fa*fu; Q[...,1]+=su*verso; lo=(den<0)&(rr>=1.56); k=np.where(lo&(rr<1.62),1.62/np.maximum(rr,1e-6),1.); Q[...,0]*=k; Q[...,2]*=k
        s.o.data.vertices.foreach_set('co',(np.stack([Q[...,0],-Q[...,2],Q[...,1]],-1).reshape(-1,3)*K).astype(np.float32).ravel()); s.o.data.update()
def tenuto12c(p,d,lato,g=(0,-1,0)): p,d,la,g=[np.array(v,float) for v in (p,d,lato,g)]; d/=np.linalg.norm(d); la=la-d*(la@d); la/=np.linalg.norm(la); return [p,p+d*1.6,p+d*3.2,p+d*4.4+la*1.3,p+d*4.7+la*2.9+g*1.6,p+d*4.6+la*3.3+g*4.9]
class Avanzo12c:
    A0,A1=-22.,104.
    def __init__(s,n=46):
        rg=np.random.default_rng(12); s.n=n; s.m=8; t=np.linspace(0,1,n); A=np.radians(s.A0+(s.A1-s.A0)*t); e=np.minimum(t,1-t); st=np.clip(e/.05,.15,1)**.6; ri=.99+.16*(1-st)+.02*np.sin(t*37); re=1.48-.20*(1-st)-.03*np.abs(np.sin(t*23+1)); h=.15*(.45+.55*st); s.t=t; V=[]
        for i in range(n): c,q=math.cos(A[i]),math.sin(A[i]); V+=[(r*c,-4.35+y,r*q) for r,y in ((ri[i],.004),(re[i],.004),(re[i]+.012,h[i]*.35),(re[i]-.01,h[i]*.8),(re[i]-.05,h[i]),((re[i]+ri[i])/2,h[i]*1.03),(ri[i]+.04,h[i]),(ri[i],h[i]*.7))]
        s.V=np.array(V); m=s.m; s.o=oggetto('avanzo12',[(0,0,0)]*(n*m),[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)]+[tuple(range(m))[::-1],tuple((n-1)*m+j for j in range(m))],gomma12(True)); s.o['nome']='guarn_vecchio'; s.w=np.repeat(t,m); s.posa(0.)
    def posa(s,k,M=None):
        V=s.V.copy(); d=np.exp(-((s.w-.52)/.26)**2); r=np.hypot(V[:,0],V[:,2]); V[:,1]+=k*(.10+.34*d)*(1-.35*(r-.99)/.49)
        if M is not None: V=V@M[:3,:3].T+M[:3,3]
        s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
class Sporco12c:
    def __init__(s,k,a0=40.):
        s.n=120; s.a0=a0; T=np.arange(s.n)*2*math.pi/s.n; R_=(.965,1.06,1.18,1.30,1.41,1.485); q=len(R_); V=[(r*math.cos(t),k*(4.35-.0025),r*math.sin(t)) for t in T for r in R_]; F=[(i*q+j,i*q+j+1,((i+1)%s.n)*q+j+1,((i+1)%s.n)*q+j) for i in range(s.n) for j in range(q-1)]
        if globals().get('FINTO12'): s.o=None; return
        m,n=mat('sporcob12',r=.8); g=n('ShaderNodeTexCoord').outputs['Object']; at=n('ShaderNodeAttribute',attribute_name='via12').outputs['Fac']; w=nz12(n,g,16.,7.,.7); n.su('Base Color',mx12(n,w,(.012,.011,.010),(.055,.045,.034))); al=n('ShaderNodeMath',{0:ra12(n,w,.36,.50),1:n('ShaderNodeMath',{0:1.,1:at},operation='SUBTRACT').outputs[0]},operation='MULTIPLY').outputs[0]; n.su('Alpha',al); s.o=oggetto('sporcob12',[tuple(v3(*p)) for p in V],F,m,True); s.o['nome']='codolo'; s.q=q; s.at=s.o.data.attributes.new('via12','FLOAT','POINT'); s.g=np.repeat(np.degrees(T),q); s.metti(0.)
    def metti(s,a):
        if s.o is None: return
        d=(s.g-s.a0)%360; s.o.data.attributes['via12'].data.foreach_set('value',np.clip((a-d)/22.,0,1).astype(np.float32)); s.o.data.update()
class Cacciavite12c:
    def __init__(s):
        if globals().get('FINTO12'): m=tinta12('fcac12',(.55,.05,.04)); a=tinta12('fcaa12',(.6,.6,.62)); s.O=[giro12('cac12',[(0,9.6),(.9,9.7),(1.35,10.6),(1.30,14.),(1.45,19.),(1.1,20.4),(0,20.6)],m,(0,0,0),(0,1,0),24,'cacciavite_taglio'),giro12('cac12',[(0,1.),(.30,1.),(.30,9.7),(0,9.7)],a,(0,0,0),(0,1,0),16,'cacciavite_taglio'),scat12c(-.36,.36,0,1.2,-.04,.04,a)]; s.c=None
        else: s.A,s.c=attrezzo('cacciavite_taglio'); s.O=[o for o in s.A.oggetti('a.cacciavite_taglio') if o.type=='MESH']
    def metti(s,p,d,gira=0.):
        y=np.array(d,float); y/=np.linalg.norm(y); x=np.cross([0,1.,0],y); x/=np.linalg.norm(x); z=np.cross(x,y); M=np.eye(4); M[:3,:3]=np.c_[x,y,z]; M[:3,3]=p; M=M@rot12((0,1,0),gira); s.M=M
        if s.c is None: [mette12(o,M) for o in s.O]
        else: s.c.matrix_basis=W0@Matrix(M.tolist())
        return M
CB12c=eval(os.environ.get('CAMB12c','((4,13,79),(1,-.35,0),98)'))
AZ12c=lambda g,r=1.,y=0.: np.array([r*math.cos(math.radians(g)),y,r*math.sin(math.radians(g))])
def des_cacciavite12c():
    R=rot12((0,1,0),55); return np.array([-16.,42.43,32.783,18.942,-14.222,52.04,50.532,25.654,-9.411,62.594,49.106,19.905,-1.392,44.,61.642,34.597,11.48,23.371,-3.543,15.155,.437]),R@np.array([[-.1395,-.3795,.9146,-1.6314],[.2218,.8882,.4024,17.5865],[-.9651,.2590,-.0397,-2.0683],[0,0,0,1.]]),punto12b(R,(20.,62.,14.))
DS12c=(np.array([.70,.60,.38]),np.array([.40,-.84,.36]))
def des_straccio12c(D):
    Q=[]
    for k,(d,De,Pa,ce,go) in enumerate(((DS12c[0],(-.88,-.26,-.36),(.20,-.95,.20),(7.3,3.3,2.8),(28,-4,27)),(DS12c[1],(-.45,.80,-.38),(-.87,-.47,.05),(5.6,-5.4,3.0),(17,-27,29)))):
        d=d/np.linalg.norm(d); y0=-4.3 if k==0 else 4.3; p=a12c(0,y0,0)+d*3.0; b=np.cross(d,a12c(0,0,1.)); b/=np.linalg.norm(b); f=np.cross(b,d); f*=np.sign(f[2]); st=lambda P,d=d,y0=y0: np.minimum(tronco12b(tuple(a12c(0,y0,0)),tuple(d),.58,.3,4.0)(P),TUBI12b(P)); Q.append(presa12c(D,'des_straccio%d'%k,{'t':(p+f*.62,-f),'i':(p-f*.62+d*.10+b*.30*(1 if k else -1),f),'m':(p-f*.62+d*.35+b*.95*(-1 if k else 1),f)},palmo12b(D,a12c(*De),a12c(*Pa),a12c(0,y0,0)+a12c(*ce)),st,go,storta=.3))
    return Q
def sin_avanzo12c(S):
    A=92.; y=-3.98; ce=AZ12c(A,1.24,y); st=lambda P: np.minimum(tronco12b((0,0,0),(0,-1,0),1.52,4.33,12.)(P),MURI12b(P)); return presa12c(S,'sin_avanzo',{'t':(AZ12c(A+3,1.50,y),-AZ12c(A)),'i':(AZ12c(A-3,.98,y+.05),AZ12c(A))},palmo12b(S,a12c(.80,-.46,-.38),a12c(-.36,-.86,.20),ce+a12c(-6.8,4.4,2.4)),st,(-26,3,27),storta=.3)
CHIUSE12c=np.array([0,0,0,0,0,0,0,0,-2,58,66,38,-4,62,70,40,0,0,0,0,0],float)
def raccogli12c(Q,medio=False): g=Q[0].copy(); h=Q[3].copy(); k=slice(8,16); g[k]=CHIUSE12c[k]; h[k]=CHIUSE12c[k]*.9; return g,Q[1],Q[2],h,Q[4]
@ripresa
def d12_bordi():
    C=Cambio12(vecchio=True,cam=CB12c); C.corpo('vecchio',False); C.leva(90); C.dado('sotto',4.8,C.FONDO); D,S,D2=guanto12('right'),guanto12('left'),guanto12('right'); W=Cacciavite12c(); G=Avanzo12c(); ST=Straccio12c(); SP=[Sporco12c(-1,40.),Sporco12c(1,40.)]; QC=des_cacciavite12c(); QS=des_straccio12c(D2); QG=raccogli12c(sin_avanzo12c(S)); q1=4.8*PA12b; QD=suldado12b(S,'su',1,tra12(0,q1,0),105,(-30,-36),None,None,None,(-22,-16,32),T0=np.eye(4),go2=(-20,-16,37)); QD=giro12b(QD,8.)
    def ferro(i):
        az=41.; r=1.52+3.2*(1-va12b(i,6.4,9.2))-.62*va12b(i,9.2,11.8)+3.4*va12b(i,19.6,21.8); su=9.-5.*va12b(i,8.6,9.6)-13.*va12b(i,12.,15.2)+8.*va12b(i,19.4,21.); d=AZ12c(az); d=d*math.cos(math.radians(su))+a12c(0,1,0)*math.sin(math.radians(su)); y=-4.35+.045+.35*(1-va12b(i,7.,9.2))+.13*va12b(i,12.,15.2); return AZ12c(az,r,y),d,va12b(i,9.4,11.8)*.45+.55*va12b(i,12.,15.2)
    def passa(i):
        ga,gb=min(1.,max(0.,(i-36.2)/11.6)),min(1.,max(0.,(i-50.6)/11.2)); pa=lambda u: 40+(400*sm(u/.55) if u<.55 else 400-330*sm((u-.55)/.45)); k=va12b(i,47.6,50.8); d=DS12c[0]*(1-k)+DS12c[1]*k; d/=np.linalg.norm(d); b=math.sin(math.pi*k)
        if i<49.2: p=AZ12c(pa(ga),1.18,-4.30)
        else: p=AZ12c(pa(gb),1.05,4.30)
        p0,p1=AZ12c(pa(1.),1.18,-4.30),AZ12c(pa(0.),1.05,4.30); p=p if (i<47.6 or i>50.8) else p0*(1-k)+p1*k+a12c(7.2,0,4.2)*b
        return p,d,(1 if i<47.9 else -1 if i>50.4 else 0),420*min(1.,ga/.55),420*min(1.,gb/.55)
    def anim(f):
        i=f/1.25; VC,VS=a12c(22,1.,18),a12c(20,-14,24)

        p,d,k=ferro(i); e=1-va12b(i,.8,7.4)+va12b(i,20.6,26.4); v=VC*e**1.1; M=W.metti(p+v,d,0.); si=.9<i<26.3; lista12c(W.O,si); lista12c(D.O,si); si and D.posa(QC[0],M@QC[1],punto12b(M,QC[2])*.6+(punto12b(M,(0,13.6,0))+a12c(16,-19,22))*.4)
        u=va12b(i,19.4,27.); w=a12c(-20,3.,25)*u**1.15; L=va12b(i,18.6,20.4); MG=tra12(*w)@tra12(0,.55*L,0)@rot12((0,0,1),16*L,AZ12c(82,1.24,-4.1)); G.posa(k,MG); lista12c(G.o,i<26.9)

        if i<30: Q=va12c(QG,MG,QG[2]+w); Q=entra12c(S,Q,i,11.4,18.6,(-15,3,27),L=(-.70,.50,.50),R=3.) if i<19 else Q; vs=11.6<i<26.8
        else:
            qs=2.4*(va12b(i,49.6,51.8)-va12b(i,63.2,66.2)); Q=giro12b(QD,0.,qs-q1); Q=entra12b(S,Q,i,42.6,49.2,(-12.,-12.,24.),giro=42.) if i<49.6 else esce12b(S,Q,i,66.4,73.6,(-13.,-15.,26.),giro=48.) if i>66.2 else Q; vs=42.8<i<73.5; C.dado('sopra',4.8,qs)
        if i<30: C.dado('sopra',4.8,0.)
        mette12b(S,Q,vs)

        p,d,ve,g1,g2=passa(i); e=1-va12b(i,29.4,35.6)+va12b(i,62.4,71.4); v=VS*e**1.1; kl=va12b(i,47.6,50.8); lat=a12c(.35,-.3,-.88)*(1-kl)+a12c(.86,-.1,.50)*kl; P=tenuto12c(p+v,d,lat); si=29.6<i<71.2; ST.posa(P,ve if e<.02 else 0); lista12c(ST.o,si); SP[0].metti(g1 if i>36.2 else 0.); SP[1].metti(g2 if i>50.6 else 0.); lista12c(D2.O,si)
        if si: k=va12b(i,47.6,50.8); X=va12c(QS[0],tra12(*(p+v-a12c(0,-4.3,0))),QS[0][2]+(p-a12c(0,-4.3,0))*.6+v); Y=va12c(QS[1],tra12(*(p+v-a12c(0,4.3,0))),QS[1][2]+(p-a12c(0,4.3,0))*.6+v); Q=misto12b(X,Y,k); D2.posa(*Q[:3])
    return dict(vero=False,n=94,anim=anim,camp=12,lastra=48,ricalco=False,mobili=C.oggetti()+W.O+D.O+S.O+D2.O+[G.o,ST.o]+[q.o for q in SP if q.o],fuori_no=('mano','straccio','cacciavite_taglio','guarn_vecchio','dado_sopra'),mar=.04)
# ---------------------------------------------------------------- 7. LE GUARNIZIONI NUOVE: la destra tiene il riduttore nuovo davanti ai tubi vuoti, la sinistra ci mette i due anelli unti
CG12c=eval(os.environ.get('CAMG12c','((3,3,80),(3.6,.2,0),62)')); MH12c=tra12(4.4,-.2,20.)@rot12((0,1,0),-14)@rot12((0,0,1),-2)
def zona12c(nome,P): o=oggetto('zona12',[(0,0,0)]*4,[(0,1,2,3)],None,False); o['nome']=nome; o['zona']=1; o.hide_render=True; o['p12']=[float(v) for p in P for v in p]; return o
def zona_va12c(o,M): p=np.array(o['p12']).reshape(-1,3); W=np.c_[p,np.ones(len(p))]@np.array(M).T; o.data.vertices.foreach_set('co',(np.c_[W[:,0],-W[:,2],W[:,1]]*K).astype(np.float32).ravel()); o.data.update()
def unto12c(): return mate12('gommau12',lambda n,g: (n.su('Base Color',(.013,.013,.014,1)),n.su('Roughness',mf12(n,ra12(n,nz12(n,g,9.,4.,.6),.35,.65),.10,.30)),n.su('Coat Weight',.7),n.su('Coat Roughness',.10),n.su('Normal',n('ShaderNodeBump',{'Height':nz12(n,g,14.,4.,.6),'Strength':.35,'Distance':.012}).outputs[0])))
def sin_anello12c(S,k):
    st=lambda P: np.minimum(np.minimum(tronco12b((0,0,0),(0,1,0),1.47,-.095,.095)(P),tronco12b((0,-.10*k,0),(0,-k,0),1.66,.05,3.)(P)),tronco12b((0,-3.2*k,0),(0,-k,0),2.1,0,2.)(P)); w=lambda t: (AZ12c(t,1.48,.01*k),-AZ12c(t)); return raccogli12c(presa12c(S,'sin_anello%d'%k,{'t':w(112),'i':w(-52),'m':w(-92)},palmo12b(S,a12c(.72,-.55*k,-.42),a12c(.50,-.62,.10) if k>0 else a12c(.55,.72,.05),a12c(-5.6,5.6*k,2.6)),st,(-24,10,22) if k>0 else (-20,-22,24),storta=.3))
@ripresa
def d12_gomme():
    C=Cambio12(vecchio=False,nuovo=True,cam=CG12c); luce12c((-24,30,72),(2,0,14)); C.leva(90); C.dado('sotto',4.8,C.FONDO); C.dado('sopra',4.8,0.); D,S=guanto12('right'),guanto12('left'); QC=calotta12b(D); QA={k: sin_anello12c(S,k) for k in (1,-1)}; AN=[o for o in C.B['nuovo'] if o.get('nome')=='guarn_nuovo']; AN=dict(zip((1,-1),AN)); u=unto12c()
    for o in AN.values(): o.data.materials.clear() if hasattr(o.data,'materials') else None; hasattr(o.data,'materials') and o.data.materials.append(u)
    ZF=zona12c('freccia12',[(.18-.72,-1.45,2.1),(.18+.72,-1.45,2.1),(.18+.72,1.5,2.1),(.18-.72,1.5,2.1)]) if not globals().get('FINTO12') else None
    def anim(f):
        i=f/1.25; e=va12b(i,60.6,68.); v=a12c(27,-15,14)*e**1.1; tr=a12c(.05*math.sin(i*.33),.06*math.sin(i*.27+1),.05*math.sin(i*.21)); pr=-.10*(va12b(i,16.2,17.4)-va12b(i,18.6,19.8))+.10*(va12b(i,40.4,41.6)-va12b(i,42.8,44.)); M=tra12(*(v+tr+a12c(0,pr,0)))@MH12c@rot12((0,0,1),9*e); vz=i<67.8; C.corpo('nuovo',M if vz else False,scossa12b(i,[(17.,(1.5,1.)),(41.4,(-1.5,1.)),(60.6,(-4.,2.))]) if vz else (0.,0.)); Q=vivo12b(va12c(QC,M,QC[2]+M[:3,3]-a12c(5,0,0)),i,1.,.6); mette12b(D,Q,vz); ZF and zona_va12c(ZF,M)
        vis=False
        for k,(a,b,c,d) in ((1,(1.8,15.4,20.,25.6)),(-1,(26.6,39.6,44.4,51.6))):
            su=a12c(0,k*1.7,0)*(1-va12b(i,b-3.4,b)); w=a12c(-17,k*2.-1.,9)*(1-va12b(i,a,b-3.2))**1.1; G=M@tra12(0,4.25*k,0); X=tra12(*(w+su))@G@rot12((0,0,1),-14*k*(1-va12b(i,b-4.4,b-1.)))
            if i<=b: lista12c(AN[k],i>a+.2); mette12(AN[k],X@tra12(0,-4.25*k,0))
            else: lista12c(AN[k],vz); mette12(AN[k],M)
            if a<i<d:
                Q=va12c(QA[k],X if i<b else G,punto12b(X if i<b else G,QA[k][2])); Q=vivo12b(Q,i,2.,.5); Q=esce12c(S,Q,i,c,d,(-18,k*3.-2.,10),L=(-.55,.78*k,.30),R=3.4) if i>c-.1 else Q; mette12b(S,Q,a+.2<i<d-.1); vis=True
        if not vis: lista12c(S.O,False)
    return dict(vero=False,n=86,anim=anim,camp=12,lastra=48,ricalco=False,mobili=C.oggetti()+D.O+S.O+([ZF] if ZF else []),fuori_no=('mano','riduttore_nuovo','guarn_nuovo','calotta_nuovo','vite_riduttore','cartellino','freccia12'),mar=.04)
# ---------------------------------------------------------------- 8. LA PROVA CON LA CARTA
def carta12c(lx=6.2,lz=6.8,strati=4,sp=.075):
    P=[]; r=sp*.5
    for k in range(strati):
        y=-sp*strati+sp*.5+k*sp; d=lz/2-r-.05*((k*7)%3); q=np.linspace(-d,d,20); P+=[(z,y) for z in (q if k%2==0 else q[::-1])]
        if k<strati-1: t=1 if k%2==0 else -1; P+=[(t*(d+r*math.sin(a)),y+r-r*math.cos(a)) for a in np.linspace(0,math.pi,6)[1:-1]]
    P=np.array(P); ns=40; X=np.linspace(-lx/2,lx/2,ns); V=np.stack([np.broadcast_to(X,(len(P),ns)),np.repeat(P[:,1:],ns,1),np.repeat(P[:,:1],ns,1)+lz/2],-1).copy(); V[...,1]+=.10*np.sin(X*.9+.6)[None]*(.4+.6*V[...,2]/lz)+.035*np.sin(X*2.7+V[...,2]*1.1)-.030*(V[...,2]-lz*.45)**2*.5; I=np.arange(len(P)*ns).reshape(len(P),ns)
    m=mate12('cartac12',lambda n,g: (n.su('Base Color',(.80,.795,.77,1)),n.su('Roughness',.95),n.su('Subsurface Weight',.10),n.su('Normal',n('ShaderNodeBump',{'Height':mf12(n,.5,n('ShaderNodeTexVoronoi',{'Vector':g,'Scale':26.}).outputs[0],nz12(n,g,40.,4.,.6)),'Strength':.30,'Distance':.014}).outputs[0]))); o=oggetto('carta12',[tuple(v3(*p)) for p in V.reshape(-1,3)],np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4).tolist(),m,True); o['nome']='carta'
    if not globals().get('FINTO12'): q=o.modifiers.new('s','SOLIDIFY'); q.thickness=sp*.80*K; q.offset=0.
    else: o.colore=(.85,.85,.82)
    return o
def des_carta12c(D):
    st=lambda P: (lambda q: np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0))(np.abs(P-a12c(0,-.17,3.3))-a12c(3.1,.19,3.4)); return presa12c(D,'des_carta',{'t':(a12c(1.0,.03,5.0),a12c(0,-1,0)),'i':(a12c(.9,-.36,3.6),a12c(0,1,0)),'m':(a12c(-.7,-.36,3.4),a12c(0,1,0)),'a':(a12c(-2.2,-.36,4.0),a12c(0,1,0))},palmo12b(D,a12c(-.16,.26,-.95),a12c(.08,.96,.26),a12c(1.0,-3.2,10.6)),st,(16,-21,40),storta=.25,g0=np.array([0,4,8,5, 0,4,8,5, 0,6,10,6, 0,62,76,44, 10,14,0,16,12],float))
@ripresa
def d12_carta():
    C=Cambio12(vecchio=False,nuovo=True); C.leva(0.); D=guanto12('right'); F=carta12c(); Q0=des_carta12c(D)

    KC=[(.6,30,-24,30,20,0),(8.4,-2.2,-5.03,1.35,34,-3),(10.4,-2.05,-4.96,.85,34,-3),(13.4,-.9,-4.96,1.45,24,-3),(17.4,.55,-4.96,1.42,12,-3),(19.6,1.6,-3.0,5.0,18,-2),(22.4,-1.6,1.9,3.8,30,-4),(24.2,-2.45,2.90,1.10,32,-4),(27.2,-1.2,2.90,1.85,22,-4),(29.8,.1,2.92,2.12,12,-4),(32.4,1.2,3.4,3.6,10,6),(38.6,8.,-3.0,20.,-8,28),(44.6,10.2,-3.2,38.,-12,62),(48.,10.2,-3.2,38.,-12,62),(55.,30,-20,46,-10,46)]
    def anim(f):
        i=f/1.25; x,y,z,gy,gx=curva12b(i,KC); M=tra12(x,y,z)@rot12((0,1,0),gy)@rot12((1,0,0),gx); si=.7<i<54.6; mette12(F,M); lista12c(F,si); k=va12b(i,31.,40.); go=a12c(x,y,z)+(a12c(27,-13,25)*(1-k)+a12c(16,-19,34)*k)*.85+(punto12b(M,Q0[2])-a12c(x,y,z))*.15; mette12b(D,vivo12b(va12c(Q0,M,go),i,1.,.5),si)
    return dict(vero=False,n=69,anim=anim,camp=12,lastra=48,ricalco=False,mobili=[F]+D.O,fuori_no=('mano','carta'),mar=.04)
# ---------------------------------------------------------------- 9. DOVE STA IL RIDUTTORE, E IL SECCHIO SOTTO: la stessa parete, più larga. Da sinistra: il tubo che arriva da terra, il contatore, la valvola generale con la leva rossa, il tubo entra nel muro; esce alla leva gialla
CV12c=eval(os.environ.get('CAMV12c','((-8,0,190),(-25,-15,0),47)')); YS12c=-64.; XS12c,ZS12c=3.8,5.2
PW12c=lambda u,y,d: ANG12+np.array(ND12)*u+np.array([0,y,0.])+np.array(NS12)*d
def parete12c(u,y,d): M=np.eye(4); M[:3,:3]=np.c_[-np.array(ND12),[0,1.,0],np.array(NS12)]; M[:3,3]=PW12c(u,y,d); return M
def arrivo12c(C):
    cu,ot=rame12(),bruno12('valvola12'); d,y,R=5.2,YI12,2.6; P=lambda u,y_,dd: PW12c(u,y_,dd); t=np.linspace(0,math.pi/2,16); giu=[P(98.+R*math.sin(a),y-R*(1-math.cos(a)),d) for a in t]; den=[P(34.-R*math.sin(a),y,d-R*(1-math.cos(a))) for a in t]
    def ramo(L,nome='rame'): L=np.array(L); q=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]; k=np.linspace(0,q[-1],max(6,int(q[-1]/.5))); return lungo12('rame12',np.stack([np.interp(k,q,L[:,j]) for j in range(3)],1),[1.1]*len(k),cu,nome,32)
    ramo([P(100.6,-80.,d),P(100.6,y-R-.1,d)]+giu[::-1]+[P(86.4,y,d)]); ramo([P(67.6,y,d),P(51.6,y,d)]); ramo([P(45.4,y,d),P(34.1,y,d)]+den+[P(31.4,y,-2.)])
    for u in (91.5,60.,39.5): giro12('collare12',[(1.12,-.75),(1.32,-.75),(1.36,-.6),(1.36,.6),(1.32,.75),(1.12,.75)],tinta12('zincoc12',(.36,.36,.35),.45,.9,.5),tuple(P(u,y,d)),tuple(ND12),40,'collare'); giro12('collare12',[(0,1.3),(.35,1.3),(.35,d+.4),(0,d+.4)],tinta12('zincoc12',(.36,.36,.35),.45,.9,.5),tuple(P(u,y,d)),tuple(-np.array(NS12)),16,'collare')
    giro12('valvolag12',[(1.05,-3.5),(1.78,-3.46),(1.95,-3.36,'e'),(1.95,-2.5,'e'),(1.78,-2.4),(1.90,-1.7),(2.10,-1.0),(2.16,0),(2.10,1.0),(1.90,1.7),(1.78,2.4),(1.95,2.5,'e'),(1.95,3.36,'e'),(1.78,3.46),(1.05,3.5)],ot,tuple(P(48.5,y,d)),tuple(ND12),72,'valvola_generale',ap=1.75); giro12('stelo12',[(0,1.6),(.86,1.6),(.86,2.6),(.74,2.66,'e'),(.74,3.12,'e'),(.40,3.16),(0,3.34)],ot,tuple(P(48.5,y,d)),tuple(NS12),40,'valvola_generale',ap=.66)
    M=np.eye(4); ex,ey=-np.array(ND12),-np.array(NS12); M[:3,:3]=np.c_[ex,ey,np.cross(ex,ey)]; M[:3,3]=P(48.5,y,d); ro=tinta12('rosso12',(.50,.022,.014),.40,0.,.35)
    for o in C.G['leva']:
        q=o.copy(); q.data=o.data.copy(); bpy.context.scene.collection.objects.link(q); q['nome']='leva_generale'; mette12(q,M)
        if q.data.materials and q.data.materials[0] and q.data.materials[0].name.startswith('giallo12'): q.data.materials[0]=ro
    prima=set(bpy.data.objects); exec(compile(open('/home/claude/corso/lezioni/comuni/contatore.py').read(),'contatore.py','exec'),globals()) if 'Contatore9' not in globals() else None; K9=Contatore9(0,0,0,-90.,cifre='00418',litri=236.); bpy.context.view_layer.update(); N_=[o for o in bpy.data.objects if o not in prima]; Q=mw12(parete12c(77.,y,d)@np.diag([1.25,1.25,1.25,1.]))
    for o in N_:
        if o.parent is None or o.parent not in N_: o.matrix_world=Q@o.matrix_world
    return K9
def manico12c(se,k):
    for q in se.children: q.matrix_parent_inverse=Matrix.Identity(4); q.matrix_basis=Matrix.Translation((0,0,2.48))@Matrix.Rotation(math.radians(-110*k),4,'X')@Matrix.Translation((0,0,-2.48))
@ripresa
def d12_dove():
    g=globals(); pr={k:g[k] for k in ('LU12','V012','V112','PX12')}; g.update(LU12=128.,V012=-68.,V112=44.,PX12=10); _MU12.clear()
    try: C=Cambio12(vecchio=True,cam=CV12c)
    finally: g.update(pr); _MU12.clear()
    luce12c((-46,64,170),(-6,-10,0),21000.); arrivo12c(C); se=secchio('#26282b'); ST=Straccio12c(); D,S=guanto12('right'),guanto12('left'); gm,Tm=D.pugno(np.array([0,39.,0]),(-1,0,0),(.30,.45,-.84),.80,u0=.7); gm=gm.copy(); gm[16:21]=[19,20,5,39,44]; QS=des_straccio12c(D); QL=specchio12c(QS[0]); BO=np.array([XS12c,YS12c,ZS12c]); A=math.radians(118); rb=np.array([math.cos(A),0,math.sin(A)]); bo=BO+rb*13.2+a12c(0,26.,0)
    FE=[bo-rb*4.6-a12c(0,7.5,0),bo-rb*2.6-a12c(0,3.,0),bo+a12c(0,.9,0),bo+rb*1.5-a12c(0,2.2,0),bo+rb*1.7-a12c(0,7.,0),bo+rb*1.9-a12c(0,12.5,0)]
    def anim(f):
        i=f/1.25; e=1-va12b(i,.8,12.6); d=np.array([66.,4.,46.])*e+a12c(0,11.,0)*(1-va12b(i,9.,15.4)); c=BO+d; do=.09*math.sin((i-1)*.8)*(1-va12b(i,9.,15.)); vis=i>.9; se.matrix_world=Matrix.Translation(v3(*c))@Matrix.Translation((0,0,3.9))@Matrix.Rotation(do,4,'Y')@Matrix.Translation((0,0,-3.9)); u=min(1.,max(0.,(i-17.4)/3.2)); manico12c(se,1-u*u); lista12c([se]+list(se.children),vis)
        v=va12b(i,17.6,26.); w=a12c(58,26,44)*v+a12c(0,.9,-1.4)*va12b(i,15.8,17.4); T=Tm.copy(); T[:3,3]+=c+w; sd=.9<i<25.8; lista12c(D.O,sd); sd and D.posa(gm+APRE12*.95*va12b(i,15.2,17.),T,c+w*.9+a12c(30,60,30))
        k=va12b(i,26.4,30.6); w=a12c(-52,10,40)*(1-va12b(i,19.4,26.2)); p=bo+a12c(0,1.2,0)-rb*1.2+w+a12c(0,3.,0)*(1-va12b(i,24.6,27.)); H=tenuto12c(p-a12c(0,3.4,0),(-.30,.90,.32),(-.6,-.2,.75)); P=[a*(1-k)+b*k for a,b in zip(H,FE)]; ss=19.6<i; lista12c(ST.o,ss); ST.posa(P)
        w2=w+a12c(0,3.,0)*(1-va12b(i,24.6,27.)); Q=va12c(QL,tra12(*(p-a12c(0,-4.3,0)-a12c(0,3.4,0)))); Q=(Q[0],Q[1],p+a12c(-26,2,26),Q[3],Q[4]); Q=esce12c(S,Q,i,29.4,39.,(-48,14,42),L=(-.5,.75,.40),R=5.) if i>29.3 else Q; mette12b(S,Q,19.6<i<38.8)
    return dict(vero=False,n=51,anim=anim,camp=12,lastra=56,ricalco=False,mobili=[se]+list(se.children)+[ST.o]+D.O+S.O,fuori_no=('mano','secchio','straccio'),mar=.03)
# ---------------------------------------------------------------- 12. IL NUOVO ACCANTO AL VECCHIO: i suoi due capi arrivano a metà dei dadi
CK12c=eval(os.environ.get('CAMK12c','((3,1,80),(-1,0,0),60)'))
@ripresa
def d12_confronta():
    C=Cambio12(vecchio=True,nuovo=True,cam=CK12c); C.leva(0.); S=guanto12('left'); QL=specchio12c(calotta12b(S)); PS=48.; GN=[o for o in C.B['nuovo'] if o.get('nome')=='guarn_nuovo']
    PS=48.; P0=a12c(-6.2,0,2.6)
    def anim(f):
        i=f/1.25; e=1-va12b(i,.8,12.4)+va12b(i,24.,38.); v=a12c(-24,-15,24)*e**1.1+a12c(-1.4,0,3.0)*(1-va12b(i,10.,15.6)+va12b(i,24.,27.)); tr=a12c(.05*math.sin(i*.33),.07*math.sin(i*.27+1),.06*math.sin(i*.21)); M=tra12(*(P0+v+tr))@rot12((0,1,0),PS+16*e)@rot12((0,0,1),-10*e); vz=.9<i<37.8; C.corpo('nuovo',M@rot12((0,1,0),180) if vz else False,scossa12b(i,[(1.,(5.,3.)),(15.,(-5.,3.)),(24.4,(4.,3.))]) if vz else (0.,0.)); lista12c(GN,False); C.corpo('vecchio',None); g,T,go,_,_=QL; Q=vivo12b((g,M@T,P0+v+a12c(-17,-19,34),g,M@T),i,2.,.6); mette12b(S,Q,vz)
    return dict(vero=False,n=51,anim=anim,camp=12,lastra=48,ricalco=False,mobili=C.oggetti()+S.O,fuori_no=('mano','riduttore_nuovo','calotta_nuovo','guarn_nuovo','vite_riduttore','cartellino'),mar=.04)
# ---------------------------------------------------------------- 11. IL CALIBRO: sul dado, e fra i due dadi
CM12c=eval(os.environ.get('CAMM12c','((3,0,80),(1.2,-.1,0),92)'))
class Calibro12c:
    def __init__(s):
        import shapely; Po=shapely.Polygon; ac=tinta12('acciaioq12',(.50,.51,.52),.26,1.,.25); ne=tinta12('nerocal12',(.022,.022,.024),.46); gr=tinta12('grigiocal12',(.10,.10,.105),.5); B=np.eye(4); B[:3,:3]=[[1,0,0],[0,0,-1],[0,1,0]]; s.B=B; e=lambda n,P,h,m,z,sm=.04: (estruso12c('calibro12',P,h,m,'calibro',sm),tra12(0,0,z)@B)
        s.F=[e('b',shapely.box(-1.0,-.80,21.5,.80),.34,ac,0),e('f',Po([(0,-4.0),(-.30,-4.0),(-1.05,-2.5),(-1.75,-1.0),(-1.9,-.4),(-1.9,1.05),(-.35,1.15),(0,1.35),(0,2.75),(.25,2.75),(.60,1.6),(.60,.9),(0,.85)]),.36,ac,0),e('p',shapely.box(21.3,-.80,21.7,.80),.5,ac,0)]
        s.C=[e('j',Po([(0,-4.0),(.30,-4.0),(1.05,-2.5),(1.75,-1.0),(2.0,.6),(2.0,1.15),(.35,1.15),(0,1.35),(0,2.75),(-.25,2.75),(-.60,1.6),(-.60,.9),(0,.85)]),.30,ac,.05),e('c',shapely.box(.15,-1.22,6.4,1.24).buffer(-.25).buffer(.25),.92,ne,.20,.07),e('l',shapely.box(.75,-.52,3.95,.82).buffer(-.1).buffer(.1),.04,tinta12('lcd12',(.36,.40,.35),.25),.67,.005),e('q',shapely.box(4.35,.28,5.0,.82).buffer(-.12).buffer(.12),.10,tinta12('tastor12',(.42,.03,.02),.45),.70,.02),e('q',shapely.box(5.25,.28,5.9,.82).buffer(-.12).buffer(.12),.10,gr,.70,.02),(giro12('calibro12',[(0,-.22),(.58,-.22),(.62,-.14),(.62,.14),(.58,.22),(0,.22)],gr,(5.3,-1.28,.10),(0,0,1),40,'calibro'),np.eye(4))]
        s.t=None
        if not globals().get('FINTO12'): c=bpy.data.curves.new('cal12','FONT'); c.size=1.02*K; c.align_x='RIGHT'; c.align_y='CENTER'; c.font=bpy.data.fonts.load('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',check_existing=True); c.materials.append(tinta12('cifre12',(.012,.014,.012),.5)); s.t=bpy.data.objects.new('cal12',c); bpy.context.scene.collection.objects.link(s.t); s.t['nome']='schermo12'; s.C[2][0]['nome']='schermo12'
        s.O=[o for o,_ in s.F+s.C]+([s.t] if s.t else [])
    def metti(s,M,a,num=None):
        s.M=np.array(M,float); [mette12(o,s.M@b) for o,b in s.F]; X=s.M@tra12(a,0,0); [mette12(o,X@b) for o,b in s.C]
        if s.t: s.t.data.body=f'{(a if num is None else num)*10:.1f}'.replace('.',','); s.t.matrix_world=Matrix(MW12@(X@tra12(3.80,.13,.70))@np.array([[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1.]])@np.diag([1/K,1/K,1/K,1.]))
def des_calibro12c(D):
    bx=lambda c,h: (lambda P: (lambda q: np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0))(np.abs(P-a12c(*c))-a12c(*h))); u,v=bx((3.2,0,.2),(3.2,1.23,.46)),bx((13,0,0),(10,.8,.17)); return presa12c(D,'des_calibro',{'t':(a12c(6.15,-1.23,.25),a12c(0,1,0)),'i':(a12c(6.2,1.24,.2),a12c(0,-1,0)),'m':(a12c(8.2,.80,.05),a12c(0,-1,0)),'a':(a12c(9.9,.80,0),a12c(0,-1,0))},palmo12b(D,a12c(-.78,-.05,-.60),a12c(.55,-.35,-.70),a12c(13.2,.1,4.4)),lambda P: np.minimum(u(P),v(P)),(33,-14,24),storta=.4)
def cal_posto12c(o,x,y,z): M=np.eye(4); M[:3,:3]=np.c_[x,y,z]; M[:3,3]=o; return M
MC1_12c=cal_posto12c(a12c(-1.85,3.96,0)+a12c(0,.80,.60)*3.55,(1,0,0),(0,.80,.60),(0,-.60,.80)); MC2_12c=cal_posto12c(a12c(-4.55,3.0,.10),(0,-1,0),(1,0,0),(0,0,1))
@ripresa
def d12_misura():
    C=Cambio12(vecchio=True,cam=CM12c); C.leva(0.); H=Calibro12c(); D=guanto12('right'); Q0=des_calibro12c(D)
    def dove(i):
        e0=1-va12b(i,.8,9.6); e1=va12b(i,48.8,56.4); k=va12b(i,25.4,32.4); b=math.sin(math.pi*k); M=slerp12(MC1_12c,MC2_12c,k); v=a12c(26,-16,30)*e0**1.1+a12c(-MC1_12c[0,1],-MC1_12c[1,1],-MC1_12c[2,1])*-2.6*(1-va12b(i,8.4,12.4))+a12c(-3.0,2.0,11.)*b+a12c(-3.2,0,1.2)*va12b(i,27.,31.)*(1-va12b(i,32.4,36.))+a12c(-2.6,-1.,4.)*va12b(i,48.8,51.6)+a12c(12,-28,30)*e1; M=M.copy(); M[:3,3]+=v; s=4.7-1.0*va12b(i,12.6,18.6)+1.2*va12b(i,24.2,26.4)-.4*va12b(i,27.,31.)+1.5*va12b(i,37.,43.4)-.7*va12b(i,48.2,50.); return M,s
    def anim(f):
        i=f/1.25; M,s=dove(i); si=.9<i<56.2; H.metti(M,s,round(s,2) if not 18.4<i<24.3 else 3.70); lista12c(H.O,si); k=va12b(i,25.4,32.4); X=M@tra12(s,0,0); go=(X@np.r_[Q0[2],1])[:3]*.45+(X[:3,3]+a12c(31,-9,24)*(1-k)+a12c(19,-32,22)*k)*.55; mette12b(D,vivo12b(va12c(Q0,X,go),i,1.,.5),si)
    return dict(vero=False,n=71,anim=anim,camp=12,lastra=48,ricalco=False,mobili=H.O+D.O,fuori_no=('mano','calibro','schermo12'),mar=.04)
# ---------------------------------------------------------------- 14. DUE PINZE: una svita il dado, l'altra tiene il corpo. Lo sforzo resta fra le due, e il rame non lo sente
@ripresa
def d12_duepinze():
    C=Cambio12(vecchio=True); C.leva(90); Z1,Z2=Pinza12(),(Pinza12() if not globals().get('FINTO12') else copia_pinza12c()); D,S=guanto12('right'),guanto12('left'); g,T=pugno12b(D); M=Z1.posa('sotto',42.,0.); D.posa(g,M@T,gomp12b(M)); a=math.radians(-52.); x=a12c(math.sin(a),0,math.cos(a)); N_=np.eye(4); N_[:3,:3]=np.c_[x,(0,1.,0),np.cross(x,(0,1.,0))]; N_[:3,3]=(0,-2.20,0); Z2.metti(N_,-1.9); MZ=np.diag([1.,1,-1,1]); TL=MZ@T@MS12c; S.posa(g*SP12c,N_@TL,punto12b(N_,(12.5,0,0))+a12c(-17,-20,21)); return dict(vero=False,n=1,anim=lambda f:None,camp=14,lastra=64,ricalco=False)
# ---------------------------------------------------------------- 10. LA SABBIA ESCE: lo straccio premuto sulla bocca del tubo, la leva appena aperta; l'acqua scende lungo il tubo, prima marrone e poi chiara
class Coperta12c:
    def __init__(s,l=4.3,n=74):
        s.n=n; u=np.linspace(-l,l,n); X,Z=np.meshgrid(u,u); s.X,s.Z=X.ravel(),Z.ravel(); I=np.arange(n*n).reshape(n,n); F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4); s.k=n*n; F=np.r_[F,F[:,::-1]+s.k]; b=np.r_[I[0,:-1],I[:-1,-1],I[-1,:0:-1],I[:0:-1,0]]; F=F.tolist()+[(int(b[i]),int(b[(i+1)%len(b)]),int(b[(i+1)%len(b)])+s.k,int(b[i])+s.k) for i in range(len(b))]; s.o=oggetto('coperta12',[(0,0,0)]*(2*s.k),F,cotone12c(),True); s.o['nome']='straccio'
    def posa(s,M,giu=1.,preme=0.):
        r=np.hypot(s.X,s.Z)+1e-6; th=np.arctan2(s.Z,s.X); q=np.maximum(np.abs(s.X),np.abs(s.Z)); a=np.maximum(0,r-1.55); fi=np.radians(12+66*giu)*(1-np.exp(-a/.42)); on=.5*np.cos(5*th+.8)+.35*np.cos(8*th+2.)+.25*np.cos(3*th+.4); R=np.minimum(r,1.55)+a*np.cos(fi)*(1-.10*giu)+.17*a*on*giu; y=-a*np.sin(fi)+.05*np.sin(3.1*s.X+1)*np.cos(2.7*s.Z)*(1-.6*giu)-.12*preme*np.exp(-(r/.9)**2)+.10*giu*np.exp(-((r-1.75)/.35)**2); C,S_=np.cos(th),np.sin(th); T=.62-.12*preme*np.exp(-(r/1.6)**2); su=np.c_[(R+T*np.sin(fi))*C,y+T*np.cos(fi),(R+T*np.sin(fi))*S_]; V=np.r_[su,np.c_[R*C,y,R*S_]]; W=np.c_[V,np.ones(len(V))]@np.array(M,float).T; s.o.data.vertices.foreach_set('co',(np.c_[W[:,0],-W[:,2],W[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
def acqua_sporca12c():
    m,n=mat('acquas12',c=(.9,.9,.9),r=.05); v=n('ShaderNodeValue'); v.outputs[0].default_value=1.; g=n('ShaderNodeTexCoord').outputs['Object']; w=nz12(n,g,30.,5.,.65); t=n('ShaderNodeMath',{0:v.outputs[0],1:ra12(n,w,.35,.65,.75,1.15)},operation='MULTIPLY').outputs[0]; n.su('Base Color',mx12(n,t,(.93,.96,.97),(.30,.17,.075))); n.su('Transmission Weight',mf12(n,t,.97,.62)); n.b.inputs['IOR'].default_value=1.333; n.su('Roughness',mf12(n,t,.03,.14)); return m,v.outputs[0]
class Velo12c:
    def __init__(s,m,nu=96,na=64):
        s.nu,s.na=nu,na; y=np.linspace(-4.40,-11.4,64); a=np.linspace(0,1.15,nu-64+1)[1:]; O=np.array([0,YI12+RB12,0.])-np.array(NS12)*RB12; s.C=np.r_[np.c_[0*y,y,0*y],np.array([O+RB12*(np.array(NS12)*math.cos(t)-np.array([0,1.,0])*math.sin(t)) for t in a])]; T=np.gradient(s.C,axis=0); s.T=T/np.linalg.norm(T,axis=1)[:,None]; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(s.C,axis=0),axis=1))]; s.L=L; yy=-s.C[:,1]; s.R=np.where(yy<4.66,1.505,np.where(yy<6.3,1.28,np.where(yy<9.9,1.105,1.22))); s.R=np.convolve(np.pad(s.R,3,mode='edge'),np.ones(7)/7,'valid')+.0; X=np.array([1.,0,0]); s.X=[]; 
        for t in s.T: X=X-t*(X@t); X=X/np.linalg.norm(X); s.X.append(X)
        s.X=np.array(s.X); s.Y=np.cross(s.T,s.X); s.th=np.linspace(0,2*math.pi,na,endpoint=False); s.o=oggetto('velo12',[(0,0,0)]*(nu*na),[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(nu-1) for j in range(na)],m,True); s.o['nome']='acqua'
    def posa(s,q,i):
        t=s.th[None]; L=s.L[:,None]; v=i*1.15; f=.50*np.cos(2*t-1.9+.10*np.sin(L*.5))+.34*np.cos(3*t+.6)+.26*np.cos(7*t+.35*L-.2*v)+.30*np.sin(2.3*L-2.9*v+2*np.sin(3*t))+.22*np.sin(4.1*L-4.6*v+5*t); h=.085*q*np.clip(.42+.8*f,-1.2,1.6); te=np.clip((q*9.5-L)/1.2,0,1) if i<30 else 1.; h=np.where(np.asarray(te)<1,h*te-.09*(1-te),h)-.05*(1-min(1.,q*3)); r=s.R[:,None]+np.where(h>0,h,h*1.5-.02); V=s.C[:,None]+r[...,None]*(np.cos(t)[...,None]*s.X[:,None]+np.sin(t)[...,None]*s.Y[:,None]); V=V.reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=bool(q<=.01)
class Filo12c:
    def __init__(s,p,m,r=.26,fondo=-31.,n=70,k=14): s.p=np.array(p,float); s.r,s.f,s.n,s.k=r,fondo,n,k; s.o=oggetto('filo12',[(0,0,0)]*(n*k),[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]+[tuple(range(k))[::-1],tuple(range((n-1)*k,n*k))],m,True); s.o['nome']='acqua'
    def posa(s,testa,coda,i,q=1.):
        s.o.hide_render=bool(testa-coda<.03 or q<.02)
        if s.o.hide_render: return
        H=s.p[1]-s.f; v0=22.; TT=(-v0+math.sqrt(v0*v0+2*981*H))/981.; t=np.linspace(coda,testa,s.n)*TT; y=s.p[1]-v0*t-490.5*t*t; r=s.r*q*np.sqrt(v0/(v0+981*t))*1.25*(1+.30*np.sin(y*1.9+i*2.3)*np.clip(t/TT*2.2,0,1)); r*=np.clip(np.minimum(t-t[0],t[-1]-t)/(.05*TT)+.25,0,1)**.5; a=np.arange(s.k)*2*math.pi/s.k; w=1+.16*np.sin(2*a[None]+y[:,None]*.8-i*1.7); V=np.stack([s.p[0]+.07*np.sin(y*.5+i*.9)[:,None]+r[:,None]*w*np.cos(a)[None],np.broadcast_to(y[:,None],w.shape),s.p[2]+.06*np.cos(y*.43+i*.8)[:,None]+r[:,None]*w*np.sin(a)[None]],-1).reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
def sin_preme12c(S):
    y=-4.35+.50; st=lambda P: np.minimum(unione12b(tronco12b((0,y,0),(0,-1,0),1.75,0,.6),tronco12b((0,y-.6,0),(0,-1,0),2.05,0,1.6),tronco12b((0,-7,0),(0,-1,0),1.25,0,5))(P),MURI12b(P)); return presa12c(S,'sin_preme',{'i':(a12c(.55,y,-.75),a12c(0,-1,0)),'m':(a12c(.75,y,.45),a12c(0,-1,0)),'a':(a12c(-.35,y,1.15),a12c(0,-1,0)),'t':(a12c(-.95,y-.9,1.80),a12c(.45,.1,-.85))},palmo12b(S,a12c(.80,-.40,-.44),a12c(-.38,-.91,.12),a12c(-5.6,3.6,3.4)),st,(-30,8,24),storta=.9,polso=35.)
@ripresa
def d12_sabbia():
    C=Cambio12(vecchio=True); C.corpo('vecchio',False); C.leva(90); C.dado('sotto',4.8,C.FONDO); C.dado('sopra',4.8,0.); D,S=guanto12('right'),guanto12('left'); QL,ML0=leva12b(D,C); pl=punto12b(ML0,(8,-4.75,0)); QP=sin_preme12c(S); TA=Coperta12c()
    if globals().get('FINTO12'): m,tor=tinta12('acquas12',(.45,.40,.30)),None
    else: m,tor=acqua_sporca12c()
    VE=Velo12c(m); FI=[Filo12c((-1.55,-15.30,-.95),m,.30),Filo12c((.95,-13.55,1.35),m,.17),Filo12c((-3.4,-15.95,-3.3),m,.14)]; GO=Gocce12([(54.2,(-1.55,-15.45,-.95),.19),(55.6,(.95,-13.75,1.35),.17),(57.4,(-1.55,-15.45,-.95),.18),(60.2,(-1.55,-15.45,-.95),.17),(64.5,(.95,-13.75,1.35),.15)] if not globals().get('FINTO12') else [])
    def anim(f):
        i=f/1.25; lv=90-15.5*va12b(i,10.2,13.8)+15.5*va12b(i,48.4,52.6); C.leva(lv); q=va12b(i,13.6,17.)*(1-va12b(i,50.5,56.)); q*=1+.10*math.sin(i*1.9)+.06*math.sin(i*3.1); tor and setattr(tor,'default_value',1-.97*va12b(i,24.,33.)); VE.posa(q,i-13.)
        for k,(F,t0) in enumerate(zip(FI,(16.6,18.2,19.4))): F.posa(va12b(i,t0,t0+2.4)**.8,va12b(i,53.+k*.4,55.4+k*.4),i,min(1.,q*1.1)*(1.+.12*math.sin(i*2.2+k)))
        GO.posa(i)

        p=punto12b(C.ML,(8,-4.75,0)); Q=va12c(QL,tra12(*p)@rot12((0,1,0),(lv-90)*.14)@tra12(*-pl),p+OGL12b); Q=entra12b(D,Q,i,1.6,9.4,(12.,3.,21.),L=(.75,.1,.65),R=8.) if i<9.8 else esce12b(D,Q,i,56.6,65.6,(14.,1.,21.),L=(.8,.1,.6),R=8.) if i>56.4 else vivo12b(Q,i,1.,.6); mette12b(D,Q,1.7<i<65.5)

        e=1-va12b(i,.8,7.0)+va12b(i,59.6,67.); w=a12c(-22,1,24)*e**1.1+a12c(-.6,2.6,1.2)*(1-va12b(i,5.,8.6)+va12b(i,58.6,61.4)); pr=va12b(i,8.0,9.6)*(1-va12b(i,58.,59.6)); M=tra12(*w)@tra12(0,-4.35-.02*pr,0); vz=.9<i<66.8; TA.posa(M,.25+.75*va12b(i,6.,9.)*(1-.7*va12b(i,58.8,62.)),pr); lista12c(TA.o,vz); Q=va12c(QP,tra12(*(w+a12c(0,-.10*pr,0))),QP[2]+w*.95); mette12b(S,vivo12b(Q,i,2.,.5),vz)
    return dict(vero=False,n=86,anim=anim,camp=14,lastra=48,ricalco=False,mobili=C.oggetti()+D.O+S.O+[TA.o,VE.o]+[F.o for F in FI]+GO.O,fuori_no=('mano','leva_gialla','straccio','acqua'),mar=.04)
# ---------------------------------------------------------------- 15. COM'È IN MOLTE CASE: il tubo sdraiato, la calotta in su, sotto il tappo del filtro, e dopo il riduttore un manometro che segna sei
CA12c=eval(os.environ.get('CAMA12c','((4,6,80),(1.5,1.6,0),66)'))
@ripresa
def d12_altro():
    C=Cambio12(vecchio=True,cam=CA12c); luce12c((-24,30,60),(1,0,0)); S=np.diag([-1.,1,1,1])@rot12((0,0,1),90); tieni=[]; nomi={'riduttore_vecchio':'riduttore','calotta_vecchio':'riduttore','vite_riduttore':'riduttore.vite','dado_sopra':'riduttore.bocch_dx','dado_sotto':'riduttore.bocch_sx'}
    for o in list(bpy.data.objects):
        if o.type!='MESH': continue
        n=o.get('nome'); z=[v.co.z/K for v in o.data.vertices][:400] if n in('saldatura','codolo') else [9.]
        if n in nomi or n=='codolo' or n=='guarn_vecchio' or (n=='saldatura' and min(abs(min(z)),abs(max(z)))<7.): mette12(o,S); o['nome']=nomi.get(n,n)
        elif n=='muro' and o.name.startswith('muro12sx'): mette12(o,tra12(10,-1.5,0)@rot12((0,1,0),-45))
        elif n in ('muro','rame','saldatura','valvola_sfera','leva_gialla'): bpy.data.objects.remove(o)
    cu=rame12(); st=stagno12(); X=(1,0,0)
    for k,n in ((-1,'tubo_medio'),(1,'tubo_casa')): lungo12('rame12',[(k*x,0,0) for x in np.linspace(5.02,40,70)],[1.1]*70,cu,n,48)
    ot=bruno12('valvola12'); giro12('ti12',[(1.09,-2.2),(1.62,-2.2),(1.70,-2.0),(1.70,-1.45),(1.52,-1.2),(1.52,1.2),(1.70,1.45),(1.70,2.0),(1.62,2.2),(1.09,2.2)],ot,(14.2,0,0),X,64,'tubo_casa'); giro12('ti12',[(0,.6),(1.05,.6),(1.05,1.7),(1.25,1.8),(1.25,2.5),(0,2.5)],ot,(14.2,0,0),(0,1,0),48,'tubo_casa'); giro12('attacco12',[(0,2.4),(.52,2.4),(.52,2.9),(.80,2.95,'e'),(.80,3.7,'e'),(.45,3.75),(.45,4.6),(0,4.6)],ot,(14.2,0,0),(0,1,0),40,'man_casa',ap=.70)
    q=Quadrante((14.2,7.3,.98),2.60,'man_casa','CASA'); q.metti(6.); giro12('cassa12',[(0,-1.5),(2.7,-1.5),(2.86,-1.35),(2.86,1.02),(2.98,1.10),(2.98,1.38),(2.80,1.46),(2.62,1.36),(2.62,.94),(0,.94)],tinta12('nerom12',(.03,.03,.032),.34,.3,.3),(14.2,7.3,0),(0,0,1),96,'man_casa')
    giro12('tappof12',[(0,-1.2),(1.35,-1.2),(1.35,-1.95),(1.48,-2.05),(1.48,-2.35),(1.70,-2.42,'e'),(1.70,-3.25,'e'),(1.50,-3.42),(.62,-3.46),(.62,-3.52,'e'),(.62,-4.05,'e'),(.52,-4.10),(0,-4.10)],bruno12('corpov12'),(0,0,0),(0,1,0),72,'riduttore.filtro',ap=1.50); return dict(vero=False,n=1,anim=lambda f:None,camp=14,lastra=72,ricalco=False)
# ---------------------------------------------------------------- 13. L'OLIO SUL DADO BLOCCATO: la bomboletta con la cannuccia rossa, due spruzzi corti fra il dado di sotto e il corpo, e l'olio che scende sulle facce
class Spray12c:
    def __init__(s):
        s.T0=tra12(0,-11.2,-.2); ro=tinta12('cannuccia12',(.55,.022,.016),.35); s.cn=giro12('cannuccia12',[(.075,.32),(.075,.20),(.135,.20,'e'),(.135,8.3)],ro,(0,11.2,0),(0,0,1),24,'spray')
        if globals().get('FINTO12'): import pickle; s.L=[pezzo12('spray12',[tuple(v) for v in q['V']],[tuple(map(int,t)) for t in q['T']],tinta12('sp%d'%k,((.02,.09,.30),(.85,.85,.83),(.84,.82,.78))[k]),'spray') for k,q in enumerate(pickle.load(open('/tmp/d12b/attr3.pkl','rb'))['spray'][:3])]; s.c=None
        else:
            A_,s.c=attrezzo('spray'); s.L=[o for o in A_.oggetti('a.spray') if not o.name.startswith('a_spray.003')]; [(setattr(o,'hide_render',True),o.__setitem__('spento',1)) for o in A_.oggetti('a.spray') if o not in s.L]; s.te=[(o,o.matrix_basis.copy()) for o in s.L if o.name.startswith('a_spray.002')]
        s.O=s.L+[s.cn]
    def metti(s,M,preme=0.):
        s.M=np.array(M,float); X=s.M@s.T0; g=tra12(0,-.13*preme,0); mette12(s.cn,X@g)
        if s.c is None: [mette12(o,X@(g if k==2 else np.eye(4))) for k,o in enumerate(s.L)]
        else: s.c.matrix_basis=W0@Matrix(X.tolist()); [setattr(o,'matrix_basis',Matrix.Translation((0,-.13*preme,0))@b) for o,b in s.te]
        return s.M
def des_spray12c(D):
    r=2.6; q=lambda t,y,d=0.: (a12c((r+d)*math.cos(math.radians(t)),y,8.8+(r+d)*math.sin(math.radians(t))),-a12c(math.cos(math.radians(t)),0,math.sin(math.radians(t)))); st=lambda P: np.minimum(tronco12b((0,-17.2,8.8),(0,1,0),2.6,0,15.7)(P),tronco12b((0,-2.,8.8),(0,1,0),1.0,0,2.9)(P))
    return presa12c(D,'des_spray',{'i':(a12c(.05,.92,9.15),a12c(0,-1,0)),'m':q(-118,-3.2),'a':q(-112,-5.2),'t':q(128,-3.0)},palmo12b(D,a12c(.10,.34,-.93),a12c(-.97,-.12,-.18),a12c(3.55,-3.9,10.4)),st,(8,-17,36),storta=.35)
def olio12c():
    def fa(n,g): t=n('ShaderNodeBsdfTransparent',{0:(.965,.92,.79,1)}); b=n('ShaderNodeBump',{'Height':nz12(n,g,13.,4.,.55),'Strength':.35,'Distance':.03}); l=n('ShaderNodeBsdfGlossy',{0:(1,1,1,1),1:.07,'Normal':b.outputs[0]}); w=n('ShaderNodeFresnel',{0:1.47,'Normal':b.outputs[0]}); r=n('ShaderNodeMapRange',{'Value':w.outputs[0],'From Min':.03,'From Max':.6,'To Min':.10,'To Max':.85}); x=n('ShaderNodeMixShader',{0:r.outputs[0]}); L=n.t.links; L.new(t.outputs[0],x.inputs[1]); L.new(l.outputs[0],x.inputs[2]); L.new(x.outputs[0],n.o.inputs[0])
    return mate12('olioc12',fa)
def fuori12c(OO,a,y,R0=4.):
    T=[]
    for o in OO:
        me=o.data; M=np.array(MT12)@np.array(o.matrix_world)
        if globals().get('FINTO12'): V=np.array(me.vertices.V); F=[(f[0],f[k],f[k+1]) for f in me.F for k in range(1,len(f)-1)]
        else: me.calc_loop_triangles(); V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); F=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',F); F=F.reshape(-1,3)
        W=(np.c_[V,np.ones(len(V))]@M.T)[:,:3]; Q=W[np.array(F)]; T.append(Q[(Q[:,:,1].max(1)>y.min()-.05)&(Q[:,:,1].min(1)<y.max()+.05)])
    T=np.concatenate(T); A,E1,E2=T[:,0],T[:,1]-T[:,0],T[:,2]-T[:,0]; R=np.zeros((len(a),len(y)))
    for i,t in enumerate(np.radians(a)):
        d=-a12c(math.sin(t),0,math.cos(t)); h=np.cross(np.broadcast_to(d,E2.shape),E2); det=(E1*h).sum(1); ok=np.abs(det)>1e-9; de=np.where(ok,det,1.)
        for j,yy in enumerate(y): s_=-d*R0+a12c(0,yy,0)-A; u=(s_*h).sum(1)/de; q_=np.cross(s_,E1); v=(q_@d)/de; l=(q_*E2).sum(1)/de; k=ok&(u>=-1e-6)&(v>=-1e-6)&(u+v<=1+1e-6)&(l>0); R[i,j]=R0-l[k].min() if k.any() else 0.
    return R
class Olio12c:
    def __init__(s,OO,SP,na=132,ny=72):
        s.a=np.linspace(-62,132,na); s.y=np.linspace(-2.72,-5.02,ny); s.R=fuori12c(OO,s.a,s.y); s.R=np.where(s.R<1.2,1.2,s.R); s.R=np.where(s.y[None]>-2.985,np.minimum(s.R,1.70),s.R); s.SP=SP; I=np.arange(na*ny).reshape(na,ny); s.o=oggetto('olio12',[(0,0,0)]*(na*ny),np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4).tolist(),olio12c() if not globals().get('FINTO12') else tinta12('olioc12',(.75,.60,.20)),True); s.o['nome']='olio'; rg=np.random.default_rng(8); s.f=rg.uniform(0,6.28,8)
    def posa(s,i):
        a=s.a[:,None]; y=s.y[None]; h=np.full((len(s.a),len(s.y)),-.05); st=np.zeros(len(s.a))-1.; f=s.f
        for t0,az,la in s.SP:
            if i<=t0: continue
            u=(s.a-az)/la; c=np.exp(-(u/1.05)**4); di=.55+.45*np.cos(s.a*.21+f[0])*np.cos(s.a*.083+f[1]); t=np.maximum(0,i-t0-np.abs(u)*2.2); st=np.maximum(st,np.where(c>.05,-.02+c*(.42*(1-np.exp(-t/1.6))+(1.0+1.25*di)*(1-np.exp(-t/(6.+5*(1-di)))))*(t>0),-1.))
        g=(s.y[0]-y)-.0; l=st[:,None]-g; w=np.clip(l/.16,0,1); h=np.where(l>0,(.010+.020*np.exp(-(l/.13)**2)+.006*np.sin(a*.5+f[2])*np.sin(y*3.+f[3]))*np.sqrt(w),-.05*np.clip(-l/.10,0,1)); r=s.R+h; t=np.radians(s.a)[:,None]; V=np.stack([r*np.sin(t),np.broadcast_to(y,r.shape),r*np.cos(t)],-1).reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=bool(st.max()<0); s.st=st
class Spruzzo12c:
    def __init__(s,n=130):
        rg=np.random.default_rng(5); s.n=n; s.e=rg.normal(0,1,(n,3)); s.f=rg.uniform(0,1,n); s.r=rg.uniform(.010,.030,n); t=[(0,0,1),(.943,0,-.333),(-.471,.816,-.333),(-.471,-.816,-.333)]; s.B=np.array(t+[tuple(-np.array(q)) for q in t]); f=[(0,1,2),(0,2,3),(0,3,1),(1,3,2)]; import itertools; from scipy.spatial import ConvexHull; H=ConvexHull(s.B); F=[tuple(int(v) for v in (q if np.dot(np.cross(s.B[q[1]]-s.B[q[0]],s.B[q[2]]-s.B[q[0]]),s.B[q].mean(0))>0 else q[::-1])) for q in H.simplices]
        s.o=oggetto('nebbia12',[(0,0,0)]*(n*8),[tuple(v+8*k for v in q) for k in range(n) for q in F],tinta12('goccioline12',(.86,.80,.62),.12),True); s.o['nome']='olio'; m=24; s.g=oggetto('getto12',[(0,0,0)]*(m*10),[(i*10+j,i*10+(j+1)%10,(i+1)*10+(j+1)%10,(i+1)*10+j) for i in range(m-1) for j in range(10)],tinta12('getto12',(.88,.82,.64),.10),True); s.g['nome']='olio'
    def posa(s,i,p,q,forza):
        lista12c([s.o,s.g],forza>.02)
        if forza<=.02: return
        p,q=np.array(p,float),np.array(q,float); d=q-p; l=np.linalg.norm(d); d/=l; x=np.cross(d,(0,1.,0)); x/=np.linalg.norm(x); y=np.cross(x,d); u=np.linspace(0,1,24); a=np.arange(10)*2*math.pi/10; r=(.042+.012*np.sin(u*19-i*5.3)+.022*u**6)*min(1.,forza*1.3); C=p+d*(u*l)[:,None]+x*(.02*np.sin(u*7+i*2.1)*u)[:,None]; V=(C[:,None]+r[:,None,None]*(np.cos(a)[None,:,None]*x+np.sin(a)[None,:,None]*y)).reshape(-1,3); s.g.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.g.data.update()
        w=(s.f+i*.31)%1.; lo=np.arange(s.n)<s.n*.35; e=s.e/np.linalg.norm(s.e,axis=1)[:,None]; f1=p+d*(w*l)[:,None]+(x*s.e[:,:1]+y*s.e[:,1:2])*(.015+.13*w)[:,None]; f2=q+(-d*.75+x*e[:,:1]*1.1+y*(e[:,1:2]*1.0+.15))*(w**.7*1.25)[:,None]-a12c(0,.5,0)*(w**2)[:,None]; P=np.where(lo[:,None],f1,f2); ra=s.r*np.where(lo,.8,1.-.75*w)*forza; V=(P[:,None]+s.B[None]*ra[:,None,None]).reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
SO12c=((9.,27.,34.),(15.4,72.,36.))
def olio_posto12c(az,r=4.0,su=13.): e=math.radians(su); a=math.radians(az); z=a12c(math.sin(a)*math.cos(e),-math.sin(e),math.cos(a)*math.cos(e)); x=a12c(math.cos(a),0,-math.sin(a)); M=np.eye(4); M[:3,:3]=np.c_[x,np.cross(z,x),z]; M[:3,3]=a12c(0,-3.02,0)+a12c(math.sin(a),0,math.cos(a))*r-a12c(0,(r-1.9)*math.tan(e),0); return M
@ripresa
def d12_olio():
    C=Cambio12(vecchio=True); C.leva(90); H=Spray12c(); D=guanto12('right'); Q0=des_spray12c(D); OL=Olio12c([C.D['sotto']]+[o for o in C.B['vecchio'] if o.get('nome')=='riduttore_vecchio'],SO12c); SZ=Spruzzo12c(); OL.posa(27.); az_=math.radians(OL.a[int(np.argmax(OL.st))]); GO=Gocce12([(27.4,(1.98*math.sin(az_),-5.04,1.98*math.cos(az_)),.13)]) if not globals().get('FINTO12') else None; [o.__setitem__('nome','olio') for o in (GO.O if GO else [])]
    def anim(f):
        i=f/1.25; az=SO12c[0][1]-3+(SO12c[1][1]-SO12c[0][1]-6)*va12b(i,12.0,15.0); e=1-va12b(i,.8,7.8)+va12b(i,20.2,30.8); pr=va12b(i,8.4,9.)*(1-va12b(i,11.6,12.2))+va12b(i,14.8,15.4)*(1-va12b(i,18.0,18.6)); tr=a12c(.05*math.sin(i*.9),.05*math.sin(i*.7+1),.04*math.sin(i*.8+2)); v=a12c(13,-20,27)*e**1.1+tr*(1-.6*pr)+a12c(.5,-.2,1.4)*(1-va12b(i,5.,8.2)+va12b(i,19.,21.6)); M=tra12(*v)@olio_posto12c(az); si=.9<i<30.6; H.metti(M,pr); lista12c(H.O,si)
        g=Q0[0].copy(); g[1]+=3.*pr; g[2]+=4.*pr; Q=(g,M@Q0[1],a12c(25,-19,31)*.6+punto12b(M,Q0[2])*.4+v*.55,Q0[3],Q0[4]); mette12b(D,vivo12b(Q,i,1.,.4),si); OL.posa(i); p=punto12b(M,(0,-.13*pr,.15)); a=math.radians(az+1.5); q=a12c(math.sin(a)*1.93,-3.02,math.cos(a)*1.93); SZ.posa(i,p,q,pr*(1 if i<12.3 or i>14.7 else 0)); GO and GO.posa(i)
    return dict(vero=False,n=41,anim=anim,camp=14,lastra=48,ricalco=False,mobili=H.O+D.O+[OL.o,SZ.o,SZ.g]+(GO.O if GO else []),fuori_no=('mano','spray','olio'),mar=.04)
