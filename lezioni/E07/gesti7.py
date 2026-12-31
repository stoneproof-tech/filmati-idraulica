
_e7=__import__('os').environ.get
def cm_(p): return Vector((p.x/K,p.z/K,-p.y/K))
def spigoli7(o,ang=.55):
    bm=bmesh.new(); bm.from_mesh(o.data); [setattr(e,'smooth',e.calc_face_angle(0)<ang) for e in bm.edges]; bm.to_mesh(o.data); bm.free()
@ripresa
def e07_manovella():
    S=sez7(); M=Molla(strada7(S,XB-.015),r=.17,filo=.05,passo=.13); M.punta(S.x0_7); A_,po=tamburo7(S); p=cm_(S.pos7); d=cm_(S.dir7).normalized(); c=eval(_e7('CAM7M','(16,19,44)')); cam_cm((p.x+c[0],p.y+c[1],p.z+c[2]),(p.x+.2,p.y-.4,p.z),50,11,(p.x,p.y,p.z)); O=A_.oggetti('a.sonda'); [spigoli7(o) or o.__setitem__('nome','manovella7') for o in O]; C=O[0].parent; vi=O[1:3]; [o.__setitem__('nome','vite7') for o in vi]; M0=[o.matrix_basis.copy() for o in vi]
    def anim(f):
        v=1-sm(fra(f,3,24)); g=max(0,f-66)*9.; po(-g); C.matrix_world=Matrix.Translation(v3(*(-d*13*v)))@C.matrix_world; t=fra(min(60,max(28,f)),28,60); t=t*t*(3-2*t)
        for o,m in zip(vi,M0): o.matrix_basis=Matrix.Translation((.34*(1-t),0,0))@Matrix.Rotation(-2*math.pi*3.*t,4,'X')@m
    return dict(n=106,anim=anim,camp=10,lastra=64,mobili=O,mar=.03)
@ripresa
def e07_transenna():
    Z=cortile(eval(_e7('CAM7T','((46,196,372),(6,30,74),34,9,(6,0,86))'))); O=transenna((10,0,92)); pa,na=O[:4],O[4:]; P0=[o.location.copy() for o in pa]; A0=[np.array([v.co[:] for v in o.data.vertices],np.float32) for o in na]
    def anim(f):
        for i,(o,p) in enumerate(zip(pa,P0)): q=1-sm(fra(f,3+7*i,14+7*i)); o.location=p+Vector((0,0,95*K*q)); o.hide_render=q>.99
        for i,(o,V) in enumerate(zip(na,A0)): t=fra1(f,38+8*i,48+8*i); W=V.copy(); n=len(V)//2; j=t*(n-1); [W.__setitem__(slice(2*k,2*k+2),V[2*int(j):2*int(j)+2]) for k in range(int(j)+1,n)]; o.data.vertices.foreach_set('co',W.ravel()); o.data.update(); o.hide_render=t<.02
    return dict(n=80,anim=anim,camp=8,lastra=44,mobili=O,mar=.02)
@ripresa
def e07_bordo():
    Z=cortile(eval(_e7('CAM7B','((26,96,196),(0,-3,92),44,9,(0,0,98))')),('f.tappo',),False); apri7(Z); rg=np.random.default_rng(3); sa=[mat('sasso7%d'%i,c=c,r=.9)[0] for i,c in enumerate(((.33,.30,.26),(.22,.19,.15),(.45,.42,.37)))]; G=[]; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1.); me=bpy.data.meshes.new('sas7'); bm.to_mesh(me); bm.free()
    for i in range(46):
        q=bpy.data.objects.new('sasso7',me.copy()); W=np.array([v.co for v in q.data.vertices]); W*=(1+rg.normal(0,.17,len(W)))[:,None]; q.data.vertices.foreach_set('co',W.astype(np.float32).ravel()); q.data.materials.append(sa[i%3]); bpy.context.scene.collection.objects.link(q); s=rg.uniform(.25,1.1)*(1. if i%4 else 1.4); q.scale=(s*K,s*K,s*K*.7); x,z=rg.uniform(-27,27),rg.uniform(103.0,107.5); q['nome']='sassi7'; G.append((q,x,z,s,rg.uniform(4,16),rg.uniform(0,6)))
    te=mat('scop_t',c=(.50,.30,.13),r=.5,coat=.2)[0]; se=mat('scop_s',c=(.12,.10,.08),r=.8)[0]; O=[scatola('scop',(0,0,0),(1.5,.36,.22),te,.05)]; O[0].location=v3(0,5.0,0); V=[];F=[]; r2=np.random.default_rng(6)
    for i in range(34):
        for j in range(7):
            x,z=-14+28*i/33,-3+6*j/6; c=len(V); dx,dz=r2.normal(0,.5),r2.normal(0,.5)
            for y,r in ((4.0,.24),(0.,.34)): V+=[tuple(v3(x+(dx if y==0 else 0)+r*math.cos(a),y,z+(dz if y==0 else 0)+r*math.sin(a))) for a in np.linspace(0,2*math.pi,6,endpoint=False)]
            F+=[(c+k,c+(k+1)%6,c+6+(k+1)%6,c+6+k) for k in range(6)]+[tuple(c+6+k for k in range(6))]
    O.append(oggetto('scop_s',V,F,se)); O.append(tubo([v3(0,5.6,0),v3(0,22,14),v3(4,110,86)],.125,20,te,'scop_m')); e=bpy.data.objects.new('scop_c',None); bpy.context.scene.collection.objects.link(e); [setattr(q,'parent',e) or q.__setitem__('nome','scopetta7') for q in O]
    def anim(f):
        v=1-sm(fra(f,2,12))+sm(fra(f,62,74)); x=-34+66*fra1(f,14,60); e.matrix_world=Matrix.Translation(v3(x+1.2*math.sin(f*.8)*(1-v),.25+26*v,105+10*v)); e.rotation_mode='XYZ'
        for q,x0,z0,s,vv,g in G: d=max(0.,x+13-x0) if f>14 else 0.; m_=min(d,62-x0+vv*.4) if d>0 else 0.; q.location=v3(x0+m_,s*.62+.05,z0+min(6,m_*.10*(vv/9.))); q.rotation_euler=(g+m_*.4,g*2,m_*.3)
    return dict(n=80,anim=anim,camp=8,lastra=44,mobili=O+[g[0] for g in G],mar=.02)
def colonna7(S,x1):
    c=S.a; L=[]; R0=19.
    for k in range(int(4.25*36)): a=math.radians(k*10-100); r=R0-.22*(k//36); L.append((-58+r*math.cos(a),1.9+3.4*(k/36.)*.92,70+r*math.sin(a)))
    n1=len(L); W=[Vector(q) for q in L[-2:]+[(-52,17,58),(-56,30,46),(-66,39,34),(-76,41,22),(-83,37.5,10),(-86,30,2.5),(-86,20,.3),(-86,8,-.2),(-86,-6,-.3)]]; G=[]
    for i in range(1,len(W)-1):
        p0,p1,p2=W[i-1],W[i],W[i+1]; p3=W[min(len(W)-1,i+2)]
        for q in np.linspace(0,1,10,endpoint=False): G.append(.5*((2*p1)+(p2-p0)*q+(2*p0-5*p1+4*p2-p3)*q*q+(3*p1-p0-3*p2+p3)*q**3))
    f=[S.P(*q) for q in L]; k0=min(range(len(c.C)),key=lambda i: abs(c.C[i,1]+6)+abs(c.C[i,0]+86)); T=f[:-1]+[S.P(*q) for q in G]; S.i0_7=len(f)-1+10*6; S.man7=len(f)-1+10*3+4; T+=[S.P(c.C[i,0],c.C[i,1],-.3) for i in range(k0,c.k(x1)+1,2)]; l=np.r_[0,np.cumsum([(b-a).length for a,b in zip(T,T[1:])])]; S.x0_7=float(l[S.i0_7]/l[-1]); S.dir7=(T[S.man7+3]-T[S.man7-3]).normalized(); S.pos7=T[S.man7]; return T
@ripresa
def e07_giu():
    S=sez7(); tappo7(S,S.a,XA7); za,zp,zb=zone7(S,S.F); u=S.F.u0+(np.arange(S.F.w)+.5)*S.F.r; za=np.where(u<S.a.C[S.a.k(XA7),0],za,0).astype(np.uint8); S.F.mostra(S.F.livello(za,-34),S.F.livello(zp,-63.0)); M=Molla(colonna7(S,XA7-.012),r=.17,filo=.05,passo=.13); A_,po=tamburo7(S)
    def anim(f): M.punta(mix(S.x0_7,1.,max(0,min(1,fra(f,8,78))))); po(-max(0,f-8)*13)
    return dict(n=90,anim=anim,camp=8,lastra=36,mobili=A_.oggetti('a.sonda')+[M.o],mar=.02)
