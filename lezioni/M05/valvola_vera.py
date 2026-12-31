








exec(compile(open('/home/claude/corso/lezioni/comuni/viti.py').read(),'viti.py','exec'),globals())
G12=dict(passo=.1814,alto=.116); M8=dict(passo=.125,alto=.077); R12,R8=1.048,.40; F12,F8=R12-.116+.03,R8-.077+.025
XT5,SE5,XE5,XP5,PX5,PY5=-3.10,2.95,5.30,6.15,6.50,-1.78
def fem5(F): return dict(F,dentro=True,fase=.5)
def cor5(o,y=0.): o.data.transform(Matrix.Translation(v3(0,y,0))@Matrix.Rotation(math.pi/2,4,'Y')); o.data.update(); return o
def trav5(o,x,y): o.data.transform(Matrix.Translation(v3(x,y,0))@Matrix.Rotation(math.pi/2,4,'X')); o.data.update(); return o
def esag5(o,ap,x0,x1):
    for v in o.data.vertices:
        r=math.hypot(v.co.x,v.co.y)/K
        if r>ap*.99 and x0-1e-4<v.co.z/K<x1+1e-4: t=math.atan2(v.co.y,v.co.x); k=min(r,ap/math.cos(((t+math.pi/6)%(math.pi/3))-math.pi/6))/r; v.co.x*=k; v.co.y*=k
    o.data.update(); return o
def fondi5(o,piu=(),meno=()):
    T=list(piu)+list(meno)
    for i,t in enumerate(T): q=o.modifiers.new('b','BOOLEAN'); q.operation='UNION' if i<len(piu) else 'DIFFERENCE'; q.object=t; q.solver='MANIFOLD'; t.hide_render=True
    bpy.context.view_layer.update(); d=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(d)); assert len(me.polygons)>5,('vuoto',o.name); o.modifiers.clear(); o.data=me; [bpy.data.objects.remove(t) for t in T]
    bm=bmesh.new(); bm.from_mesh(me); [setattr(e,'smooth',len(e.link_faces)==2 and e.calc_face_angle(0)<.6) for e in bm.edges]; [setattr(f,'smooth',True) for f in bm.faces]; bm.to_mesh(me); bm.free(); return o
def tondo5(x,y,r,n=44): return [(x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def fascia5(P):
    P=sorted(set(P)); H=[]
    for L in (P,P[::-1]):
        Q=[]
        for p in L:
            while len(Q)>1 and (Q[-1][0]-Q[-2][0])*(p[1]-Q[-2][1])-(Q[-1][1]-Q[-2][1])*(p[0]-Q[-2][0])<=1e-12: Q.pop()
            Q.append(p)
        H+=Q[:-1]
    return H
def lastra5(nome,P,z0,z1,m):
    n=len(P); o=oggetto(nome,[tuple(v3(x,y,z)) for z in (z0,z1) for x,y in P],[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],m); o['nome']=nome; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def lungo5(nome,C,re,ri,m,n=48,z=0.,rilievo=None):
    C=[Vector((a,b,0)) for a,b in C]; k_=len(C); L=[0.]; [L.append(L[-1]+(q-p).length) for p,q in zip(C,C[1:])]; V=[]; F=[]
    for s_,R in enumerate((re,ri) if ri else (re,)):
        for i,c in enumerate(C):
            t=(C[min(i+1,k_-1)]-C[max(0,i-1)]).normalized(); a=Vector((-t.y,t.x,0)); b=Vector((0,0,1))
            for j in range(n): f=2*math.pi*j/n; r=R+(rilievo(L[i],f) if rilievo and not s_ else 0.); V.append(tuple(v3(*(c+a*(r*math.cos(f))+b*(r*math.sin(f))+Vector((0,0,z))))))
        F+=[(s_*k_*n+i*n+j,s_*k_*n+i*n+(j+1)%n,s_*k_*n+(i+1)*n+(j+1)%n,s_*k_*n+(i+1)*n+j) for i in range(k_-1) for j in range(n)]
    F+=[(i*n+j,i*n+(j+1)%n,k_*n+i*n+(j+1)%n,k_*n+i*n+j) for i in (0,k_-1) for j in range(n)] if ri else [tuple(range(n)),tuple(range((k_-1)*n,k_*n))]
    o=oggetto(nome,V,F,m); o['nome']=nome; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); [setattr(e,'smooth',e.calc_face_angle(0)<.7) for e in bm.edges]; bm.to_mesh(o.data); bm.free(); return o
def fissa5(o): bpy.context.view_layer.update(); o.data.transform(o.matrix_world); o.matrix_world=Matrix.Identity(4); return o
def con5(o,*L): [setattr(q,'parent',o) for q in L]; return o
def pezzi5v(D,lb=31.,rp=5.2,w=.9,punta=None,film=False,presa=.745,na=1,filo_tubo=.907):
    ac,go=D['ac'],D['go']; ot=D['ot'] if film else mat('ottone5v',c=(.72,.46,.15),m=1.,r=.28)[0]; ot2=ot if film else mat('ottone5w',c=(.86,.70,.36),m=1.,r=.26)[0]; az=ac if film else mat('zincato5v',c=(.36,.39,.43),m=1.,r=.32)[0]; pe=ac if film else mat('perno5v',c=(.74,.66,.52),m=1.,r=.26)[0]; XT=XT5-(w-.9) if punta is None else punta; ni=mat('nichel5v',c=(.66,.64,.60),m=1.,r=.24)[0]; tr=mat('treccia5v',c=(.55,.56,.57),m=1.,r=.36)[0]; pl=mat('plastica5v',c=(.065,.20,.135),r=.5)[0]; st=mat('stagno5v',c=(.60,.61,.62),m=.9,r=.42)[0]; O={}; T=lambda nome,P,m,n=96: cor5(torn_s(nome,P,m,n=n))

    O['parete']=scava_m(fissa5(bl('parete5',-.25-w,-.25,-3.5,3.5,-4.3,2.7,pl,.12)),[T('t',[(0,-4),(1.12,-4),(1.12,2),(0,2)],pl)])

    c=cor5(vite_s('valvola_gall9',[(.68,XT),(.92,XT)]+fila(XT+.05,-.34,R12,.1814,7)+[(.93,-.30),(.93,0),(1.90,0),(1.95,.05),(1.95,.33),(1.90,.38),(1.52,.38),(1.42,.48),(1.42,XE5-.06),(1.36,XE5),(1.22,XE5),(1.22,2.45),(.66,2.45),(.57,SE5-.05),(.52,SE5),(.46,SE5),(.40,SE5-.06),(.40,2.42),(.68,2.14)],ot,G12))
    or_=fascia5(tondo5(4.60,0,.74)+tondo5(PX5,PY5,.64)); O['corpo']=fondi5(c,[torn_s('t',[(0,-2.10),(.64,-2.10),(.70,-2.04),(.70,-1.226),(0,-1.226)],ot,(3.05,0,0),n=60)]+[lastra5('t',or_,a,b,ot) for a,b in ((1.225,1.46),(-1.46,-1.225))],[torn_s('t',[(0,-2.4),(.50,-2.4),(.50,-.80),(0,-.80)],ot,(3.05,0,0),n=60),trav5(torn_s('t',[(0,-2.2),(.35,-2.2),(.35,2.2),(0,2.2)],ot,n=48),PX5,PY5)])

    O['guarnizione']=T('guarnizione_parete',[(1.07,-.25),(1.86,-.25),(1.90,-.21),(1.90,-.04),(1.86,0),(1.07,0)],go); O['rondella']=T('rondella5',[(r,x-(w-.9)) for r,x in ((1.09,-1.33),(1.72,-1.33),(1.74,-1.31),(1.74,-1.17),(1.72,-1.15),(1.09,-1.15))],ac)
    a,b=-2.11-(w-.9),-1.33-(w-.9); O['dado']=cor5(esag5(vite_s('dado_carico',[(1.10,a),(1.42,a),(1.56,a+.09),(1.56,b-.09),(1.42,b),(1.10,b)]+fila(b-.05,a+.05,F12,.1814),ot2,fem5(G12)),1.35,a,b))

    h=XT; a,b=h-.63,h+filo_tubo-.01; O['dado_tubo']=cor5(esag5(vite_s('dado_flex5',[(.60,a),(1.24,a),(1.41,a+.12),(1.41,b-.10),(1.28,b),(1.10,b)]+fila(b-.05,h+.01,F12,.1814)+[(1.09,h-.05),(1.09,h-.37),(.60,h-.37)],ni,fem5(G12)),1.22,a,b)); O['gomma_tubo']=T('guarn_flex5',[(.46,h-.20),(.93,h-.20),(.93,h),(.46,h)],go,72)
    curva5=lambda n: [(h-2.59-5.*math.sin(q),-5.*(1-math.cos(q))) for q in np.linspace(0,.40,n)]; A=[(h-.89,0.),(h-1.65,0.),(h-2.37,0.)]+[(h-2.42-.17*i/3,0.) for i in range(3)]+curva5(32); ril=lambda l,f: .042*max(0.,min(1.,(l-1.50)/.12))*max(abs(math.sin(4*f+5.8*l)),abs(math.sin(4*f-5.8*l)))
    O['tubo']=con5(T('flessibile5',[(.36,h-.20),(.92,h-.20),(.92,h-.37),(.55,h-.37),(.55,h-.75),(.47,h-.79),(.47,h-2.20),(.36,h-2.20)],ot,60),T('flessibile5',[(.56,h-.75),(.84,h-.75),(.88,h-.79),(.88,h-1.15),(.83,h-1.21),(.83,h-1.35),(.88,h-1.41),(.88,h-1.80),(.83,h-1.86),(.83,h-2.0),(.88,h-2.06),(.88,h-2.33),(.85,h-2.37),(.74,h-2.37),(.74,h-.87),(.56,h-.87)],ni,60),lungo5('flessibile5',[(h-.89,0.)]+curva5(9),.658,.475,go,36),lungo5('flessibile5',A,.70,.66,tr,48,rilievo=ril))

    O['pistone']=T('pistone9',[(1.0,SE5),(1.15,SE5),(1.19,SE5+.04),(1.19,XP5-.08),(1.11,XP5),(0,XP5),(0,SE5+.605),(1.0,SE5+.605)],ac); O['disco']=T('guarn9',[(0,SE5-.03),(.40,SE5-.03),(.44,SE5-.002),(.54,SE5-.002),(.58,SE5-.03),(.93,SE5-.03),(.995,SE5+.03),(.995,SE5+.54),(.93,SE5+.60),(0,SE5+.60)],go,72)

    cx=PX5+lb; bt,be=cx-rp-.05-presa-.005,cx-rp-.05; xb=be-.005; xa=bt-.35
    O['braccio']=fondi5(cor5(vite_s('braccio9',[(0,PX5)]+[(R8,PX5+(xa-.03-PX5)*i/na) for i in range(na+1)]+fila(xa,xb-.05,R8,.125,7)+[(.31,xb),(0,xb)],az,M8,72),PY5),[trav5(torn_s('t',[(0,-1.19),(.52,-1.19),(.56,-1.15),(.56,1.15),(.52,1.19),(0,1.19)],ac,n=56),PX5,PY5),lastra5('t',fascia5(tondo5(PX5-.06,0,.29)+tondo5(PX5,PY5,.30)),-.30,.30,ac)],[trav5(torn_s('t',[(0,-2.2),(.35,-2.2),(.35,2.2),(0,2.2)],ac,n=48),PX5,PY5)])

    O['perno']=scava_m(trav5(torn_s('perno5',[(0,-1.72),(.50,-1.72),(.56,-1.66),(.56,-1.48),(.34,-1.465),(.34,2.06),(.27,2.13),(0,2.13)],pe,n=48),PX5,PY5),[torn_s('t',[(0,-.6),(.175,-.6),(.175,.6),(0,.6)],ac,(PX5,PY5,1.77),n=24)])
    G=[(PX5+s*x,PY5+y) for s,L in ((-1,[(.52,-.84),(.37,-.67),(.22,-.52),(.12,-.43),(.085,-.33),(.085,0),(.085,.38)]),) for x,y in L]; G+=[(PX5+.22*math.cos(q),PY5+.64+.22*math.sin(q)) for q in np.linspace(math.radians(247),math.radians(-67),22)]+[(2*PX5-x,y) for x,y in G[::-1]]; O['copiglia']=lungo5('copiglia5',G,.08,0,ac,12,1.77)

    f=lambda r,q,k=0.: (r*math.sin(q)+k,cx-r*math.cos(q)); eq=math.pi/2; a0,a1=math.asin(.50/rp),math.asin(.50/(rp-.10)); E=[f(rp,q) for q in np.linspace(a0,eq-.05,17)]+[f(rp,eq-.03,.06),f(rp,eq+.03,.06)]+[f(rp,q) for q in np.linspace(eq+.05,math.pi,17)]+[f(rp-.10,q) for q in np.linspace(math.pi,a1,24)]; w=lambda r: cx-math.sqrt(rp*rp-r*r)
    ma=cor5(esag5(vite_s('palla_gall9',[(.42,bt),(.60,bt),(.72,bt+.09),(.72,cx-rp-.17),(.80,cx-rp-.15),(.80,w(.80)-.006),(.499,w(.50)-.004),(.499,be+.24),(0,be+.24),(0,be),(.415,be)]+fila(be-.04,bt+.04,F8,.125,7),ot,fem5(M8),72),.62,bt,cx-rp-.16),PY5)
    go_=torn_s('palla_gall9',[(0,-.06),(.34,-.06),(.31,.02),(.19,.075),(0,.09)],st,n=28); n_=Vector((-.30,.62,.72)).normalized(); go_.data.transform(Matrix.Translation(v3(*(Vector((cx,PY5,0))+n_*rp)))@Vector((0,0,1)).rotation_difference(Vector(v3(*n_)).normalized()).to_matrix().to_4x4()); O['palla']=con5(cor5(torn_s('palla_gall9',E,D['ra'],n=80),PY5),ma,go_)

    O['acqua']=con5(T('acqua',[(0,h-2.20),(.355,h-2.20),(.355,h-.01),(.67,h-.01),(.67,2.13),(.393,2.41),(.393,SE5-.034),(0,SE5-.034)],D['aq'],60),lungo5('acqua',[(h-2.20,0.)]+curva5(9),.47,0,D['aq'],36)); bpy.context.view_layer.update(); return O
def piega5(O,s0,lungo,gradi):
    b=math.radians(gradi); R=lungo/b
    for q in O:
        M=q.matrix_world.copy(); I=M.inverted()
        for v in q.data.vertices:
            w=M@v.co; x,y=w.x/K-PX5-s0,w.z/K-PY5
            if x<=0: continue
            f=b*min(1.,x/lungo); cx,cy=R*math.sin(f),R*(1-math.cos(f)); d=max(0.,x-lungo); cx+=d*math.cos(b); cy+=d*math.sin(b); v.co=I@Vector(((PX5+s0+cx-y*math.sin(f))*K,w.y,(PY5+cy+y*math.cos(f))*K))
        q.data.update()
def tagliata5v(D,lb=31.,**k):
    P=pezzi5v(D,lb,**k); [scava_m(q,[bl('t',-60,60,-40,40,0.,40,D['ot'],0)]) for o in P.values() for q in (o,*o.children) if min((q.matrix_world@v.co).y for v in q.data.vertices)<-1e-4]; bpy.context.view_layer.update(); return P
