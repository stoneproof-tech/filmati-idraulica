






for _q in ('spaccato.py','viti.py'): exec(compile(open('/home/claude/corso/lezioni/comuni/'+_q).read(),_q,'exec'),globals())
FL1=dict(passo=.23,alto=.14); FT1=dict(passo=.25,alto=.14); FG1=dict(passo=.20,alto=.12)
fem=lambda F,**k: dict(F,dentro=True,**dict(dict(fase=.5),**k))
def filo_v(y0,y1,r,F): return ('filo',y0,y1,r,F)
def pezzo_v(nome,P,m,n=72,coste=.14,esag=False,dis=(0,0,1,1)):
    S=[]
    for p in P:
        if p[0]!='filo': S.append((p,None)); continue
        _,a,b,r,F=p; su=b>a; lo,hi=min(a,b),max(a,b); pa,fs=F['passo'],F.get('fase',0.); k0=math.floor(lo/pa+fs)-2; M=math.ceil(hi/pa+fs)+2-k0; J=[(k,c) for k in range(k0,k0+M) for c in (0.,.22,.50,.72)]; J=J if su else J[::-1]; s0=len(S)
        for j,(k,c) in enumerate(J): S.append((('filo',k,c,lo,hi,r,F),min(s0+len(J)-1,max(s0,s0+j+(4 if su else -4)))))
    q=len(S); V=[]; F_=[]
    for i in range(n):
        t=2*math.pi*i/n
        for p,_ in S:
            if p[0]=='filo': _f,k,c,lo,hi,r,F=p; pa=F['passo']; y=pa*(k+c+i/n-F.get('fase',0.)); y=min(hi,max(lo,y)); sf=F.get('sfuma',.6*pa); g=max(0.,min(1.,(y-lo)/sf,(hi-y)/sf)); d=1-(1-(0. if c<.3 else 1.))*g; r=r+F['alto']*d if F.get('dentro') else r-F['alto']*d
            else:
                r,y=p[0],p[1]
                if len(p)>2: r=r/math.cos((math.degrees(t)%60-30)*math.pi/180) if esag else r-coste*dis[i%len(dis)]
            V.append(tuple(v3(r*math.cos(t),y,-r*math.sin(t))))
    for i in range(n):
        for s in range(q):
            e=(s+1)%q; a,b=i*q+s,i*q+e
            if i<n-1: F_.append((a,b,b+q,a+q))
            else: w=lambda x: S[x][1] if S[x][1] is not None else x; F_.append((a,b,w(e),w(s)))
    F_=[f for f in F_ if len(set(f))>2]; o=oggetto(nome,V,F_,m); o['nome']=nome; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-5); bmesh.ops.delete(bm,geom=[e for e in bm.edges if not e.link_faces],context='EDGES'); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS'); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); ap=sum(len(e.link_faces)!=2 for e in bm.edges); [setattr(e,'smooth',len(e.link_faces)==2 and e.calc_face_angle(0)<.6) for e in bm.edges]; bm.to_mesh(o.data); bm.free(); ap and print('NON CHIUSO',nome,ap); return o
def figlio(o,padre): bpy.context.view_layer.update(); o.parent=padre; o.matrix_parent_inverse=padre.matrix_world.inverted(); return o
def fondi_m(o,L):
    for t in L: q=o.modifiers.new('b','BOOLEAN'); q.operation='UNION'; q.object=t; q.solver='MANIFOLD'; t.hide_render=True
    bpy.context.view_layer.update(); d=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(d)); assert len(me.polygons)>5,('unione vuota',o.name); o.modifiers.clear(); o.data=me; [bpy.data.objects.remove(t) for t in L]; return o
filo_32=lambda a,b: filo_v(a,b,2.30,FG1)
GX=lambda x=0.,y=0.: Matrix.Translation(v3(x,y,0))@Matrix.Rotation(math.radians(90),4,'Y')
def di_lato(o,x=0.,y=0.): o.matrix_world=GX(x,y); return o
def gomma_cono(nome,m,s=1.,ri=1.605):
    return pezzo_v(nome,[(ri,-.55),(1.664,-.55),(2.049,-.006),(2.12,.05),(2.12,.298),(ri,.298)],m,64)
def ghiera_32(nome,m,z=0.):
    g=pezzo_v(nome,[(2.36,-1.08),(2.48,-1.08),(2.62,-.98,'c'),(2.62,.52,'c'),(2.44,.66),(1.66,.66),(1.66,.30),(2.36,.30),(2.36,.02),filo_v(-.02,-1.02,2.20,fem(FG1,fase=(.5+z/FG1['passo'])%1.))],m,96); g.data.transform(Matrix.Translation(v3(0,z,0))); return g
def mats01():
    D={}; D['cr']=mat('cro01',c=(.80,.81,.82),m=1.,r=.10)[0]; D['go']=mat('gom01',c=(.022,.022,.024),r=.55)[0]; D['ot']=mat('ott01',c=(.72,.50,.19),m=1.,r=.26)[0]; D['ce']=mat('cer01',c=(.86,.86,.845),r=.12,coat=.5)[0]; D['pp']=mat('pp01',c=(.33,.345,.36),r=.36)[0]; D['ny']=mat('ny01',c=(.80,.80,.78),r=.42)[0]; D['pn']=mat('pen01',c=(.012,.012,.02),r=.6)[0]
    D['ti']=mat('til01',c=(.030,.150,.165),r=.16,coat=.5)[0]; D['fu']=mat('fug01',c=(.60,.58,.54),r=.9)[0]; D['iz']=mat('int01',c=(.62,.60,.55),r=.93)[0]; D['ma']=mat('mat01',c=(.42,.20,.115),r=.9)[0]; D['ml']=mat('mal01',c=(.46,.45,.42),r=.95)[0]; m,n=mat('acq01',c=(.16,.42,.52),r=.05,spec=.6); n.su('Alpha',.62); D['aq']=m; return D
def segno_v(padre,P,m,gradi=252.,largo=.46):
    V=[]; F=[]; k=len(P); h=largo/2/P[0][0]
    for q in (-.004,.008):
        for r,y in P: V+=[tuple(v3((r+q)*math.cos(a),y,-(r+q)*math.sin(a))) for a in [math.radians(gradi)-h+2*h*c/5 for c in range(6)]]
    I=lambda q,j,c: q*k*6+j*6+c
    for j in range(k-1):
        for c in range(5): F+=[(I(0,j,c),I(0,j,c+1),I(0,j+1,c+1),I(0,j+1,c)),(I(1,j,c),I(1,j+1,c),I(1,j+1,c+1),I(1,j,c+1))]
        F+=[(I(0,j,0),I(0,j+1,0),I(1,j+1,0),I(1,j,0)),(I(0,j,5),I(1,j,5),I(1,j+1,5),I(0,j+1,5))]
    for c in range(5): F+=[(I(0,0,c),I(1,0,c),I(1,0,c+1),I(0,0,c+1)),(I(0,k-1,c),I(0,k-1,c+1),I(1,k-1,c+1),I(1,k-1,c))]
    o=oggetto('segno',V,F,m,False); o['nome']='segno'; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.parent=padre; return o
LA1=-1.45
def sifone01(D,muro=14.,corto=4.,contorno=True,acqua_=True):
    O={}; q=-corto; W=muro
    if contorno:                                          # ---- i pezzi fermi: un pezzo di lavabo con la piletta, un pezzo di muro con il suo tubo
        O['lavabo']=pezzo_v('lavabo',[(2.75,16.55+q),(3.9,16.55+q),(4.6,16.75+q),(6.0,17.35+q),(8.0,18.2+q),(9.25,18.95+q),(9.5,19.4+q),(9.52,20.6+q),(9.38,21.0+q),(9.1,21.05+q)]+[(9.1-5.8*k/10,19.46+1.59*(1-k/10)**1.8+q) for k in range(1,11)]+[(3.15,19.38+q),(2.42,19.38+q),(2.30,19.2+q),(2.30,16.80+q)],D['ce'],160)
        p=pezzo_v('piletta',[(1.57,7.0),(1.94,7.0),(1.96,7.04),filo_v(7.05,17.1+q,2.10,FL1),(2.09,17.15+q),(2.09,19.50+q),(1.57,19.50+q)],D['cr'],64)
        L=[pezzo_v('bordo_piletta',[(1.57,19.501+q),(3.05,19.501+q),(3.10,19.55+q),(3.10,19.70+q)]+[(3.10-.88*k/6,19.70+.27*math.sin(math.pi/2*k/6)+q) for k in range(1,7)]+[(2.02,19.93+q),(1.83,19.80+q),(1.68,19.62+q)],D['cr'],144)]
        g=bl('griglia',-1.55,1.55,19.2+q,19.45+q,-.14,.14,D['cr'],0); unisci(g,bl('griglia',-.14,.14,19.2+q,19.45+q,.14,1.55,D['cr'],0),bl('griglia',-.14,.14,19.2+q,19.45+q,-1.55,-.14,D['cr'],0)); g.data.transform(Matrix.Rotation(math.radians(45),4,'Z')); L.append(g)
        L.append(pezzo_v('dado_piletta',[(2.17,14.85+q),(2.52,14.85+q),(2.62,14.93+q,'c'),(2.62,15.75+q,'c'),(2.52,15.83+q),(2.17,15.83+q),filo_v(15.79+q,14.89+q,2.0,fem(FL1))],D['ot'],96,esag=True)); L.append(pezzo_v('rondella',[(2.15,15.832+q),(3.2,15.832+q),(3.2,15.948+q),(2.15,15.948+q)],D['ny'],64))
        L.append(pezzo_v('gomma_piletta',[(2.11,15.95+q),(3.25,15.95+q),(3.34,16.05+q),(3.34,16.42+q),(3.2,16.546+q),(2.752,16.546+q),(2.296,16.80+q),(2.11,16.80+q)],D['go'],64)); L.append(pezzo_v('gomma_bordo',[(2.30,19.385+q),(3.0,19.385+q),(3.0,19.497+q),(2.30,19.497+q)],D['go'],64))
        for o in L: o.parent=p
        O['piletta']=p; B=lambda n_,x0,x1,y0,y1,z0,z1,m,s=0.: bl(n_,W+x0,W+x1,y0,y1,z0,z1,m,s); foro=lambda r1,r2: di_lato(pezzo_v('t',[(0,W-.5),(r1,W-.5),(r1,W+5.31),(r2,W+5.6),(r2,W+12),(0,W+12)],D['ml'],64))
        m1=B('mattone',2.2,9.,-2.9,2.9,-7,7,D['ma']); unisci(m1,B('t',2.2,9.,3.6,7,-7,7,D['ma']),B('t',2.2,9.,-7,-3.6,-7,7,D['ma'])); scava_m(m1,[foro(2.36,2.01)]); ml=B('malta',2.2,9.,2.9,3.6,-7,7,D['ml']); unisci(ml,B('t',2.2,9.,-3.6,-2.9,-7,7,D['ml'])); iz=scava_m(B('intonaco',.8,2.2,-7,7,-7,7,D['iz']),[foro(2.36,2.01)])
        ti=B('piastrella',0,.8,-5.0,5.0,-7,7,D['ti'],.05); unisci(ti,B('t',0,.8,5.3,7,-2.35,7,D['ti'],.05),B('t',0,.8,5.3,7,-7,-2.65,D['ti'],.05),B('t',0,.8,-7,-5.3,-2.35,7,D['ti'],.05),B('t',0,.8,-7,-5.3,-7,-2.65,D['ti'],.05)); scava_m(ti,[foro(2.5,2.01)])
        fu=B('fuga',.1,.8,5.0,5.3,-7,7,D['fu']); unisci(fu,B('t',.1,.8,-5.3,-5.0,-7,7,D['fu']),B('t',.1,.8,5.3,7,-2.65,-2.35,D['fu']),B('t',.1,.8,-7,-5.3,-2.65,-2.35,D['fu']))
        for o in (ml,iz,ti,fu): figlio(o,m1)
        O['muro']=m1; O['tubo_muro']=di_lato(pezzo_v('scarico_muro',[(2.02,W+.25),(2.35,W+.25),(2.35,W+5.3),(2.0,W+5.6),(2.0,W+10.2),(1.82,W+10.2),(1.82,W+5.2),(2.02,W+5.0)],D['pp'],64))
        O['gomma_muro']=di_lato(pezzo_v('gomma_muro',[(1.605,W+.12),(2.32,W+.12),(2.32,W+.245),(2.015,W+.25),(2.015,W+3.2),(1.92,W+3.4),(1.80,W+3.4),(1.605,W+3.1),(1.605,W+2.8),(1.76,W+2.5),(1.76,W+2.3),(1.605,W+2.0),(1.605,W+1.7),(1.76,W+1.4),(1.76,W+1.2),(1.605,W+.9)],D['go'],64))
    # ---- in alto: gomma piatta, bordo del tubo che scende, ghiera
    O['gomma_su']=pezzo_v('guarnizione_alta',[(1.58,6.704),(1.95,6.704),(1.97,6.72),(1.97,6.98),(1.95,6.996),(1.58,6.996)],D['go'],64)
    O['canotto']=pezzo_v('canotto',[(1.45,-10.2),(1.60,-10.2),(1.60,6.45),(1.95,6.45),(1.97,6.48),(1.97,6.68),(1.95,6.70),(1.45,6.70)],D['cr'],64)
    O['ghiera_alta']=pezzo_v('sifone.ghiera_alta',[(1.66,6.10),(2.50,6.10),(2.72,6.24,'c'),(2.72,8.08,'c'),(2.54,8.25),(2.16,8.25),filo_v(8.20,7.02,2.0,fem(FL1)),(2.16,6.98),(2.16,6.445),(1.66,6.445)],D['cr'],96,coste=.15)
    O['gomma_canotto']=gomma_cono('gomma_canotto',D['go']); O['gomma_canotto'].matrix_world=Matrix.Translation(v3(0,3.65,0)); O['ghiera_canotto']=ghiera_32('sifone.ghiera_canotto',D['cr'],3.65)
    # ---- il corpo: collo in alto, attacco di lato, filetto della tazza in basso. Fuori è un pezzo solo; dentro si scava la camera, il passaggio del tubo che scende e l'uscita
    c=pezzo_v('sifone.corpo',[(0,-9.5),(3.19,-9.5),(3.22,-9.47),filo_v(-9.44,-8.06,3.36,FT1),(3.22,-8.0),(3.55,-8.0),(3.60,-7.95),(3.60,-7.62),(3.52,-7.54),(3.40,-7.48),(3.40,1.86),(3.55,1.93),(3.60,2.0),(3.60,2.16),(3.46,2.38),(3.26,2.50),(2.18,2.50),(2.18,2.55),filo_32(2.57,3.62),(2.18,3.65),(0,3.65)],D['cr'],72)
    at=di_lato(pezzo_v('t',[(0,2.6),(2.34,2.6),(2.34,3.78),(2.18,3.82),filo_32(3.85,4.97),(2.18,5.0),(0,5.0)],D['cr'],72)); fondi_m(c,[at])
    dentro=pezzo_v('t',[(0,-10.5),(2.96,-10.5),(2.96,-8.0),(3.22,-7.72),(3.22,2.0),(3.05,2.18),(1.65,2.18),(1.65,3.075),(2.06,3.655),(2.06,4.5),(0,4.5)],D['cr'],72); lato=di_lato(pezzo_v('t',[(0,1.2),(1.45,1.2),(1.45,3.35),(1.65,3.35),(1.65,4.425),(2.06,5.005),(2.06,6.),(0,6.)],D['cr'],64)); scava_m(c,[dentro,lato]); segno_v(c,[(3.60,-7.94),(3.60,-7.62),(3.52,-7.54),(3.40,-7.48),(3.40,-6.7)],D['pn']); O['corpo']=c
    # ---- di lato: gomma a cono, ghiera, tubo fino a dentro il muro, rosone
    O['gomma_tubo']=di_lato(gomma_cono('gomma_tubo',D['go']),5.0); g=ghiera_32('sifone.ghiera_tubo',D['cr'],5.0); g.data.transform(GX()); O['ghiera_tubo']=g
    O['tubo']=di_lato(pezzo_v('sifone.tubo',[(1.45,3.37),(1.60,3.37),(1.60,W+4.4),(1.45,W+4.4)],D['cr'],64)); O['rosone']=di_lato(pezzo_v('rosone',[(1.63,W-1.10),(2.08,W-1.10),(2.32,W-1.03),(3.55,W-.44),(3.80,W-.31),(3.92,W-.12),(3.95,W-.003),(3.87,W-.003),(3.84,W-.10),(3.75,W-.24),(3.52,W-.35),(2.30,W-.94),(2.06,W-1.01),(1.63,W-1.01)],D['cr'],120))
    # ---- in basso: gomma sul gradino, tazza con la sua acqua (per ultime: nel taglio l'acqua va disegnata dopo tutti gli altri). L'acqua della tazza arriva alla punta del tubo che scende
    O['gomma_tazza']=pezzo_v('sifone.guarnizione',[(2.92,-9.776),(3.22,-9.776),(3.24,-9.75),(3.24,-9.53),(3.22,-9.504),(2.92,-9.504),(2.90,-9.53),(2.90,-9.75)],D['go'],72)
    t=pezzo_v('sifone.fondello',[(0,-12.8),(2.66,-12.8),(2.80,-12.72),(3.54,-12.0),(3.60,-11.86),(3.60,-8.30),(3.52,-8.15),(3.43,-8.15),filo_v(-8.20,-9.44,3.26,fem(FT1)),(3.42,-9.50),(3.42,-9.78),(2.88,-9.78),(2.88,-9.93),(3.32,-10.37),(3.32,-11.72),(3.02,-12.12),(2.45,-12.42),(0,-12.42)],D['cr'],72); segno_v(t,[(3.60,-9.75),(3.60,-8.33)],D['pn'])
    if acqua_: w=pezzo_v('sifone.acqua',[(0,-12.413),(2.44,-12.413),(3.01,-12.113),(3.313,-11.715),(3.313,-10.38),(3.143,-10.207),(0,-10.207)],D['aq'],64); w.parent=t
    O['tazza']=t
    if acqua_: a=pezzo_v('sifone.acqua',[(1.607,-10.207),(3.138,-10.207),(2.87,-9.937),(2.87,-9.79),(2.89,-9.77),(2.89,-9.50),(2.953,-9.48),(2.953,-8.0),(3.213,-7.72),(3.213,LA1-.01),(1.607,LA1-.01)],D['aq'],64); unisci(a,pezzo_v('t',[(0,-10.207),(1.443,-10.207),(1.443,LA1-.01),(0,LA1-.01)],D['aq'],64)); O['acqua']=a
    bpy.context.view_layer.update(); return O
