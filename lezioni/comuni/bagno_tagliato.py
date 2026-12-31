

def tubo_arco(P,r,sp,m,nome,a0,a1,n=28):
    A,B=Vector(P[0]),Vector(P[1]); t=(B-A).normalized(); a=t.cross(Vector((0,0,1))).normalized(); b=a.cross(t).normalized(); V=[]; an=[math.radians(a0+(a1-a0)*i/n) for i in range(n+1)]
    for c in (A,B):
        for rr in (r,r-sp): V+=[tuple(v3(*(c+a*(rr*math.cos(q))+b*(rr*math.sin(q))))) for q in an]
    k=n+1; F=[]
    for i in range(n): F+=[(i,i+1,2*k+i+1,2*k+i),(k+i,3*k+i,3*k+i+1,k+i+1),(i,k+i,k+i+1,i+1),(2*k+i,2*k+i+1,3*k+i+1,3*k+i)]
    F+=[(0,2*k,3*k,k),(n,k+n,3*k+n,2*k+n)]; o=oggetto(nome,V,F,m); o['nome']=nome; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); [setattr(e,'smooth',e.calc_face_angle(0)<.7) for e in bm.edges]; bm.to_mesh(o.data); bm.free(); return o
def _tocca(o,x0,x1,y0,y1,z0,z1):
    W=[o.matrix_world@Vector(c) for c in o.bound_box]; X=[w.x/K for w in W]; Y=[w.z/K for w in W]; Z=[-w.y/K for w in W]; q=v3(0,0,0); X=[a-q.x/K for a in X]; Y=[a-q.z/K for a in Y]; Z=[a+q.y/K for a in Z]; return min(X)<x1 and max(X)>x0 and min(Y)<y1 and max(Y)>y0 and min(Z)<z1 and max(Z)>z0
def fora(O,fare,x0,x1,y0,y1,z0,z1):
    bpy.context.view_layer.update()
    for o in O:
        if o.type!='MESH' or not _tocca(o,x0,x1,y0,y1,z0,z1): continue
        scava(o,[fare()]); me=o.data; [me.attributes.remove(a) for a in list(me.attributes) if 'normal' in a.name and not a.is_required]; me.polygons.foreach_set('use_smooth',[False]*len(me.polygons)); me.update()
VERDI=[(.030,.150,.160),(.045,.195,.200),(.033,.165,.190),(.060,.215,.205),(.026,.130,.150)]
def smalto_verde(i): return smalto_s(VERDI[i%5],f'verde{i%5}')
def biscotto(o):
    m=m_spac('biscotto',(.62,.47,.36),(.70,.55,.43),.95,6.,.3,.01); o.data.materials.append(m)
    for p in o.data.polygons: p.material_index=1 if p.normal.y<-.9 else 0
def piastrelle_muro(y0,y1,z0,z1,seme=3,x=0.,sp=.9,lz=20.,ly=10.,fuga=.35):
    rg=np.random.default_rng(seme); st=mat('fuga_v',c=(.60,.58,.53),r=.9)[0]; O=[bl('piastrelle',x+.14,x+sp,y0,y1,z0,z1-.09,st,.0)]; r=0; y=y0
    while y<y1-.4:
        z=z1+(-lz if r%2==0 else -lz/2)
        zb=z1; za=z
        while zb>z0+.4:
            a,b=max(z0,za)+(fuga/2 if za>z0 else 0),zb-(fuga/2 if zb<z1 else 0); c,d=y+fuga/2,min(y1,y+ly)-fuga/2
            if b-a>.6 and d-c>.6: o=bl('piastrelle',x+rg.uniform(-.05,.05),x+sp-.02,c,d,a,b,smalto_verde(int(rg.integers(0,5))),.14); O.append(o); biscotto(o) if b>-.3 else None
            zb=za; za-=lz
        y+=ly; r+=1
    return O
def piastrelle_fondo(x0,x1,y0,y1,z,seme=7,lx=20.,ly=10.,fuga=.35):
    rg=np.random.default_rng(seme); st=mat('fuga_v',c=(.60,.58,.53),r=.9)[0]; O=[bl('piastrelle',x0,x1,y0,y1,z-.9,z-.14,st,.0)]; r=0; y=y0
    while y<y1-.4:
        x=x1-(0 if r%2 else lx/2)
        xb=x1; xa=x-lx if r%2 else x
        while xb>x0+.4:
            a,b=max(x0,xa)+fuga/2,xb-fuga/2; c,d=y+fuga/2,min(y1,y+ly)-fuga/2
            if b-a>.6 and d-c>.6: O.append(bl('piastrelle',a,b,c,d,z-.88,z+rg.uniform(-.05,.05),smalto_verde(int(rg.integers(0,5))),.14))
            xb=xa; xa-=lx
        y+=ly; r+=1
    return O
def muro_vero(y0=-36.,y1=86.,z0=-62.,tubo=None,nicchia=None,salita=None):
    O=piastrelle_muro(y0,y1,z0,0.); O.append(bl('muro',.88,2.4,y0,y1,z0,-.05,M_INT(),.0)); L=M_LAT(); y=y0; k=0
    while y<y1:
        b=min(y1,y+11.1); O+=pignatta(2.4,10.6,y,b,z0,-.11,2,3,.9,L,'muro') if b-y>4 else [bl('muro',2.4,10.6,y,b,z0,-.03,M_MALTA(),.0)]
        if b<y1: O.append(bl('muro',2.38,10.62,b,min(y1,b+1.0),z0,-.07,M_MALTA(),.0))
        y+=12.1; k+=1
    O.append(bl('muro',10.6,12.1,y0,y1,z0,-.05,M_INT(),.0)); L_=M_LAT()
    if tubo: yt_,rt=tubo; fora(O,lambda: tubo_s([(-1,yt_,0),(14,yt_-.35,0)],rt,.1,L_,'t',cavo=False),-1,14,yt_-rt,yt_+rt,-rt,1); tubo_arco([(.95,yt_-.02,0),(6.1,yt_-.16,0)],rt-.02,rt-2.96,M_MALTA(),'muro',180,360); tubo_arco([(6.05,yt_-.16,0),(12.08,yt_-.3,0)],rt-.02,rt-2.06,M_MALTA(),'muro',180,360)
    if nicchia: a,b,fx,fz=nicchia; fora(O,lambda: bl('t',-1,fx,a,b,fz,2,L_,.0),-1,fx,a,b,fz,1); M=M_MALTA(); [bl('muro',*q,M,.05) for q in ((.04,fx+.02,a-.02,a+.6,fz,-.0),(.04,fx+.02,b-.6,b+.02,fz,-.0),(fx-.6,fx+.02,a+.6,b-.6,fz,-.02),(.04,fx-.6,a+.6,b-.6,fz-.02,fz+.6))]
    if salita: sx,a,b,r=salita; fora(O,lambda: tubo_s([(sx,a,0),(sx,b,0)],r,.1,L_,'t',cavo=False),sx-r,sx+r,a,b,-r,1); A=torn_s('muro',[(r-.02,a),(2.05,a),(2.05,b),(r-.02,b)],M_MALTA(),(sx,0,0),0.,math.pi,32)
    return O
def profilo_estruso(nome,Q,z0,z1,m,sm=.25):
    n=len(Q); V=[tuple(v3(x,y,z)) for z in (z1,z0) for x,y in Q]; F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]; o=oggetto(nome,V,F,m,False); o['nome']=nome; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
    if sm: b=o.modifiers.new('b','BEVEL'); b.width=sm*K; b.segments=3; b.limit_method='ANGLE'; b.angle_limit=.6
    [setattr(p,'use_smooth',False) for p in o.data.polygons]; return o
def liscia_p(P,k=5,duri=(0,1)):
    n=len(P); O=[]
    for i in range(n):
        p0,p1,p2,p3=[np.array(P[(i+q)%n],float) for q in (-1,0,1,2)]
        if i in (n-1,): O.append(tuple(p1)); continue
        if i==0: p0=p1
        if i==n-2: p3=p2
        O+=[tuple(.5*(2*p1+(p2-p0)*q+(2*p0-5*p1+4*p2-p3)*q*q+(3*p1-p0-3*p2+p3)*q**3)) for q in np.linspace(0,1,k,endpoint=False)]
    return [(max(.02,a),b) for a,b in O]
def lavabo_tagliato(u=-26.,v=40.6,ce=None):
    ce=ce or mat('cer_t',c=(.84,.84,.82),r=.10,coat=.5)[0]; ct,n=mat('cer_taglio',c=(.70,.685,.65),r=.75); g=rum_s(n,9.,3.); b=n('ShaderNodeBump',{'Height':g.outputs[0],'Strength':.25,'Distance':.02}); n.su('Normal',b.outputs[0])
    PR=[(2.35,0),(5,.05),(9.5,.55),(13.5,1.9),(16.4,4.4),(17.9,7.4),(18.4,9.6),(18.9,10.3),(19.7,10.5),(20.3,10.25),(20.5,9.5),(20.0,7.0),(18.6,3.6),(15.4,.2),(10.6,-1.4),(6,-1.75),(2.35,-1.75)]
    PR=liscia_p(PR,5); O=[torn_s('lavabo',PR,ce,(u,v,0),0.,math.pi,72)]
    Q=[(-6.3,50.95),(-.05,50.95),(-.05,38.6),(-1.5,38.6),(-1.5,47.4),(-2.6,48.6),(-4.4,48.5),(-5.9,47.0),(-7.6,44.2),(-7.7,45.6),(-6.4,48.4),(-5.7,50.1)]; O.append(profilo_estruso('lavabo',Q,-19.5,-.0,ce,.22))
    for o in O: o.data.materials.append(ct)
    for p in O[0].data.polygons:
        c=sum((O[0].data.vertices[i].co for i in p.vertices),Vector())/len(p.vertices); p.material_index=1 if abs((-c.y/K)-(-v3(0,0,0).y/K))<.02 and len(p.vertices)>6 else 0
    O[1].data.polygons[0].material_index=1
    ac=mat('vite_l',c=(.62,.63,.65),m=1.,r=.28)[0]; bi=mat('rond_l',c=(.80,.80,.78),r=.45)[0]
    for z in (-13.5,): tubo_s([(-4.2,43.4,z),(8.5,43.4,z)],.5,.1,ac,'vite_lavabo',cavo=False,n=24); tubo_s([(-2.0,43.4,z),(-1.52,43.4,z)],1.7,.1,bi,'vite_lavabo',cavo=False,n=32); tubo_s([(-3.0,43.4,z),(-2.0,43.4,z)],.95,.1,ac,'vite_lavabo',cavo=False,n=6)
    return O
def rubinetto_intero(x=-3.6,y=50.95,z=0.):
    cr=mat('cro_r',c=(.80,.81,.82),m=1.,r=.07)[0]; O=[torn_s('mix.corpo',[(0,0),(2.5,0),(2.5,.5),(2.15,.8),(2.0,9.6),(1.8,10.0),(0,10.0)],cr,(x,y,z)),tubo_s([(x-1.2,y+6.8,z),(x-7.5,y+8.4,z),(x-12.6,y+8.0,z),(x-13.4,y+6.0,z)],1.15,.25,cr,'mix.bocca',1.4),torn_s('mix.leva',[(0,10.1),(2.0,10.1),(2.05,11.6),(1.5,12.4),(0,12.6)],cr,(x,y,z))]; l=tubo_s([(x-.4,y+11.9,z),(x-7.2,y+14.0,z)],.5,.1,cr,'mix.leva',cavo=False,n=20); O.append(l); return O
def anello_x(P,u,v,prof,m,nome,mt=None,n=56): return giro(P,prof,u,v,-90,m,mt or m,nome,n)
def bicchiere_muro(P,y=30.75,gomma=True,tubo_r=2.02):
    gr=mat('pp_g3',c=(.36,.38,.40),r=.40)[0]; go=mat('gom_b',c=(.022,.022,.024),r=.5)[0]; O={}
    O['bicchiere']=anello_x(P,0,y,[(2.62,-.05),(2.92,-.05),(2.92,5.2),(2.05,6.1),(2.05,5.7),(2.62,4.9)],gr,'scarico_lavabo')
    if gomma: O['gomma']=anello_x(P,0,y,[(tubo_r,.1),(2.60,.1),(2.60,2.2),(tubo_r,2.2)],go,'guarnizione_nuova')
    return O
def rosone_t(P,u,v,r=2.06,m=None): return anello_x(P,u,v,liscia_p([(4.32,-.02),(4.20,-.02),(4.12,-.22),(3.2,-.92),(r+.35,-1.22),(r,-1.24),(r,-1.38),(r+.38,-1.36),(3.3,-1.04),(4.24,-.30)],4),m or mat('cro_ros',c=(.80,.81,.82),m=1.,r=.08)[0],'rosone',mat('ott_ros',c=(.66,.52,.26),m=.6,r=.4)[0])
def ghiera_t(P,u,v,gradi,nome='sifone.ghiera_tubo',r=2.62,h=2.7,ri=2.05,m=None):
    a=m or mat('pp_bi',c=(.80,.80,.78),r=.32,coat=.2)[0]; o=giro(P,[(ri,-h/2),(r-.14,-h/2),(r,-h/2+.14),(r,h/2-.14),(r-.14,h/2),(ri,h/2)],u,v,gradi,a,a,nome,72); me=o.data
    for p in me.vertices:
        q=math.hypot(p.co.x,p.co.y)
        if q>(r-.16)*K: k=int((math.atan2(p.co.y,p.co.x)%(2*math.pi))/(2*math.pi)*72+.5)%4; f=1-.10*K/q if k in (2,3) else 1; p.co.x*=f; p.co.y*=f
    return o
def cavedio(x0=12.1,x1=42.,y0=-40.,y1=92.,z=-26.):
    bl('cavedio',x0,x1+.2,y0,y1,z-3,z,M_MALTA(),.0); y=y0; L=M_LAT()
    while y<y1: b=min(y1,y+11.1); (pignatta(x1,x1+8.2,y,b,z-3,-.03,2,3,.9,L,'muro') if b-y>4 else None); bl('muro',x1,x1+8.2,b,min(y1,b+1.),z-3,-.02,M_MALTA(),.0) if b<y1 else None; y+=12.1
    bl('muro',x1+8.2,x1+30,y0,y1,z-3,-.01,M_INT(),.0)
def colonna_vera(P,xc,rami,y0=-40.,y1=92.,r=5.32,m=None,giunti=((44.,50.),)):
    m=m or mat('pvc_ar',c=(.72,.26,.07),r=.38)[0]
    for a,b in giunti: torn_s('colonna',[(r+.01,a),(r+.55,a),(r+.75,a+.3),(r+.75,b-.6),(r+.95,b-.45),(r+.95,b),(r+.01,b)],m,(xc,0,0),0.,math.pi,64)
def luce_tagliato(): bpy.context.scene['tagliato']=1; luce_stanza('apartment',330,.55,[('finestra',(-13,-22,17),(-1,0,3),(8,8),2500,(1,.985,.95)),('riempi',(14,-22,8),(2,0,2),(9,9),1150,(.95,.975,1)),('dietro',(-4,-3,12),(-1,3,3),(6,3),420,(1,1,1))])
