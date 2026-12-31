
from scena import *
def nm(o,n): o['nome']=n; return o
def pp(nome='pp',c=(.86,.86,.84),r=.38):
    m,n=mat(nome,c=c,r=r,sss=.12,spec=.45); n.su('Subsurface Radius',(1,.9,.8)); n.su('Subsurface Scale',.05); tc=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':30.0,'Detail':3.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.04,'Distance':.02}); n.su('Normal',b.outputs[0]); return m
def grasso_mat(nome='grasso'):
    m,n=mat(nome,r=.33,sss=.35,spec=.5); n.su('Subsurface Radius',(1,.7,.35)); n.su('Subsurface Scale',.10); tc=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':5.0,'Detail':7.0,'Roughness':.65}); c=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=c.color_ramp.elements; e[0].position=.30; e[0].color=(.20,.12,.045,1); e[1].position=.62; e[1].color=(.78,.64,.34,1); q=e.new(.45); q.color=(.60,.44,.19,1); n.su('Base Color',c.outputs[0]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.55,'Distance':.06}); n.su('Normal',b.outputs[0]); return m
def taglio_mat(nome,c): m,_=mat(nome,c=c,r=.55); return m
def mezzo_tornio(nome,P,m,mt=None,n=40,x=0,a0=0,a1=math.pi):
    V=[];F=[];k=len(P)
    for i in range(n+1):
        a=a0+(a1-a0)*i/n
        for r,z in P: V.append((x+r*math.cos(a),r*math.sin(a),z))
    for i in range(n):
        for j in range(k): q=(j+1)%k; F.append((i*k+j,i*k+q,(i+1)*k+q,(i+1)*k+j))
    f0=len(F); F.append(tuple(range(k))); F.append(tuple(reversed(range(n*k,(n+1)*k))))
    for j in range(0,k,2):
        for q in (j,n*k+j): V[q]=(V[q][0],V[q][1]+2e-4,V[q][2])
    o=oggetto(nome,V,F,m); o.data.materials.append(mt or m)
    for f in (f0,f0+1): o.data.polygons[f].material_index=1; o.data.polygons[f].use_smooth=False
    return o
def mezzo_tubo(nome,C,R,r,m,mt=None,n=16,passo=.06,smussa=.3):
    P=[Vector((p[0],0,p[1])) for p in C]; P=curva(P,passo,smussa) if len(P)>2 else P; V=[];S=[]
    for i,p in enumerate(P):
        t=((P[i+1]-p) if i<len(P)-1 else (p-P[i-1])).normalized(); t=((p-P[i-1]).normalized()+t).normalized() if 0<i<len(P)-1 else t; nn=Vector((-t.z,0,t.x)); b=Vector((0,1,0)); A=[p+(nn*math.cos(math.pi*j/n)+b*math.sin(math.pi*j/n))*R for j in range(n+1)]
        if r: A+=[p+(nn*math.cos(math.pi*j/n)+b*math.sin(math.pi*j/n))*r for j in range(n,-1,-1)]
        A[n]=A[n]+Vector((0,2e-4,0))
        if r: A[-1]=A[-1]+Vector((0,2e-4,0))
        V+=A; S.append(len(A))
    k=S[0]; F=[]; tag=[]
    for i in range(len(P)-1):
        for j in range(k): q=(j+1)%k; F.append((i*k+j,i*k+q,(i+1)*k+q,(i+1)*k+j)); tag.append((not r and j==k-1) or (r and (j==n or j==k-1)))
    F.append(tuple(range(k))); F.append(tuple(reversed(range(len(V)-k,len(V))))); tag+=[False,False]; o=oggetto(nome,V,F,m); o.data.materials.append(mt or m)
    for f,t in enumerate(tag):
        if t: o.data.polygons[f].material_index=1; o.data.polygons[f].use_smooth=False
    return o
def lastra(nome,P,sp,m,y0=-.012,y1=.012):
    P=[Vector((p[0],0,p[1])) for p in P]; A=[];B=[]
    for i,p in enumerate(P):
        t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); nn=Vector((-t.z,0,t.x)); A.append(p+nn*sp/2); B.append(p-nn*sp/2)
    n=len(P); V=[(q.x,y,q.z) for y in(y0,y1) for q in A+B]; F=[]
    for i in range(n-1): a,b=i,i+1; F+=[(a,b,n+b,n+a),(2*n+a,3*n+a,3*n+b,2*n+b),(a,2*n+a,2*n+b,b),(n+a,n+b,3*n+b,3*n+a)]
    F+=[(0,n,3*n,2*n),(n-1,3*n-1,4*n-1,2*n-1)]; return oggetto(nome,V,F,m,False)
def scatola(nome,p,d,m,smusso=.0,rot=(0,0,0)):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=d,verts=bm.verts)
    if smusso: bmesh.ops.bevel(bm,geom=[e for e in bm.edges],offset=smusso,segments=3,affect='EDGES',profile=.5)
    me=bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free(); me.materials.append(m); 
    if smusso: me.polygons.foreach_set('use_smooth',[False]*len(me.polygons))
    o=bpy.data.objects.new(nome,me); o.location=p; o.rotation_euler=rot; bpy.context.scene.collection.objects.link(o); return o
def ghiera(nome,x,z0,z1,R,r,m,alette=14,y=0):
    n=alette*8; V=[];F=[]; Z=[(z0,.93),(z0+.03,1),(z1-.03,1),(z1,.93)]
    for z,k in Z:
        for i in range(n): a=2*math.pi*i/n; q=R*k*(1+.055*(1 if (i%8) in(0,1,2) else (.55 if (i%8) in(3,7) else 0))); V.append((q*math.cos(a),q*math.sin(a),z))
    for z in (z1,z0):
        for i in range(n): a=2*math.pi*i/n; V.append((r*math.cos(a),r*math.sin(a),z))
    for k in range(5):
        for i in range(n): j=(i+1)%n; F.append((k*n+i,k*n+j,(k+1)*n+j,(k+1)*n+i))
    for i in range(n): j=(i+1)%n; F.append((5*n+i,5*n+j,j,i))
    o=oggetto(nome,V,F,m,True); e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=math.radians(38); o.location=(x,y,0); return o
# ---------- quote dello scarico (unità 10 cm) ----------
ZF=-1.916; Q=dict(tee=-3.02,testa0=-3.42,testa1=-4.10,esce=-3.76,fondo=-5.10,pesca=-4.80)
def sifone(m,nero,scuro,verso_muro=True):
    O={}; A=lambda k,o: O.setdefault(k,[]).append(nm(o,k)) or o
    for cx in CX:
        V,F=tornio([(.60,ZF-.0),(.60,ZF-.06),(.50,ZF-.09),(.49,ZF-.40),(.40,ZF-.56),(.26,ZF-.60),(.255,ZF-.72),(.001,ZF-.72)],56); o=oggetto('piletta_sotto',V,F,m); o.location=(cx,0,0); A('piletta',o); A('ghiera',ghiera('ghiera',cx,ZF-.86,ZF-.62,.335,.205,m))
        A('tubo',tubo([(cx,0,ZF-.7),(cx,0,Q['tee']+.1 if cx==0 else Q['tee']+.42)],.20,32,m))
    A('tubo',tubo(curva([(-3.9,0,Q['tee']+.44),(-3.9,0,Q['tee']+.02),(-3.3,0,Q['tee']+.01)],.05,.32),.225,32,m)); A('unione',tubo([(-3.32,0,Q['tee']+.01),(-.3,0,Q['tee']-.03)],.20,32,m)); g=ghiera('ghiera',0,-.13,.13,.31,.205,m); g.rotation_euler=(0,math.pi/2,0); g.location=(-3.22,0,Q['tee']+.01); A('ghiera',g); g=ghiera('ghiera',0,-.13,.13,.31,.205,m); g.rotation_euler=(0,math.pi/2,0); g.location=(-.52,0,Q['tee']-.03); A('ghiera',g)
    V,F=tornio([(.205,Q['tee']+.30),(.26,Q['tee']+.30),(.26,Q['tee']-.36),(.205,Q['tee']-.36)],40,True); A('unione',oggetto('tee',V,F,m)); A('unione',tubo([(-.2,0,Q['tee']-.03),(-.44,0,Q['tee']-.03)],.25,32,m))
    A('ghiera',ghiera('ghiera',0,Q['testa0']-.03,Q['testa0']+.20,.33,.205,m)); V,F=tornio([(.21,Q['testa0']+.02),(.30,Q['testa0']+.0),(.40,Q['testa0']-.08),(.415,Q['testa0']-.16),(.415,Q['testa1']+.12),(.375,Q['testa1']+.10),(.375,Q['testa1']-.06),(.34,Q['testa1']-.06),(.34,Q['testa0']-.14),(.19,Q['testa0']-.08)],56,True); A('sifone',oggetto('testa',V,F,m)); V,F=tornio([(.19,Q['testa0']),(.19,Q['pesca']),(.165,Q['pesca']),(.165,Q['testa0'])],40,True); A('sifone',oggetto('pescante',V,F,m))

    A('attacco',tubo([(-1.35,0,Q['tee']+.1),(-1.35,-.02,Q['tee']+.42)],.13,24,m)); A('attacco',tubo([(-1.35,-.02,Q['tee']+.36),(-1.35,-.02,Q['tee']+.70)],[.10]*2,24,m))

    z=Q['esce']; A('scarico',tubo(curva([(.36,0,z),(1.25,0,z-.02),(1.25,2.6,z-.10)],.05,.38),.20,32,m)); g=ghiera('ghiera',0,-.13,.13,.31,.205,m); g.rotation_euler=(0,math.pi/2,0); g.location=(.62,0,z); A('ghiera',g); V,F=tornio([(.205,-.03),(.42,-.03),(.46,.0),(.46,.02),(.205,.02)],48,True); r=oggetto('rosone',V,F,m); r.rotation_euler=(math.pi/2,0,0); r.location=(1.25,2.52,z-.10); A('scarico',r)
    return O
def bicchiere(m,origine=True):
    H=Q['testa1']-Q['fondo']; n=112; V=[];F=[]; Z=[(0,.445),(-.03,.455),(-.26,.455),(-.30,.43),(-.34,.405),(-H+.22,.385),(-H+.08,.33),(-H+.01,.20),(-H,.001)]
    for k,(z,R) in enumerate(Z):
        for i in range(n): a=2*math.pi*i/n; q=R*(1+(.05*(1 if (i%8) in(0,1,2) else 0) if k in(1,2) else 0)); V.append((q*math.cos(a),q*math.sin(a),z))
    I=[(-H+.03,.001),(-H+.04,.19),(-H+.10,.30),(-H+.24,.352),(-.12,.372),(0,.385)]
    for z,R in I:
        for i in range(n): a=2*math.pi*i/n; V.append((R*math.cos(a),R*math.sin(a),z))
    k=len(Z)+len(I)
    for q in range(k):
        for i in range(n): j=(i+1)%n; w=(q+1)%k; F.append((q*n+i,q*n+j,w*n+j,w*n+i))
    o=oggetto('bicchiere',V,F,m); e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=math.radians(40); o['nome']='bicchiere'; o.location=(0,0,Q['testa1']+.10); return o
def guarnizione(m):
    V,F=tornio([(.33,-.018),(.395,-.018),(.40,0),(.395,.018),(.33,.018)],56,True); o=oggetto('guarnizione',V,F,m); o['nome']='guarnizione'; return o
def bacinella(c='#3aa3b5',d=(1.75,1.25,1.15)):
    m,n=mat('bacinella',c=lin(c),r=.33,sss=.08); A=[]; w,h,H=d
    for q,z,r in ((-.11,0,.27),(-.07,.03,.32),(.03,H-.055,.45),(.095,H-.055,.5),(.11,H-.03,.5),(.095,H,.5),(.02,H,.44),(.0,H-.02,.42),(-.10,.07,.30),(-.14,.035,.26)): P=rr(w+q,h+q,r,10,10); A.append(np.c_[P,np.full(len(P),z)])
    V,F=anelli(A); n_=len(A[0]); F.append(tuple(reversed(range(n_)))); F.append(tuple(range(len(V)-n_,len(V)))); o=oggetto('bacinella',V,F,m); o['nome']='bacinella'; return o
def secchio(c='#e06a1c'):
    m,_=mat('secchio',c=lin(c),r=.42); f,_=mat('ferro',c=(.6,.6,.6),m=1.0,r=.3); H=2.6; V,F=tornio([(.001,0),(.92,0),(.96,.04),(1.26,H-.16),(1.34,H-.14),(1.36,H-.02),(1.33,H),(1.28,H),(1.24,H-.04),(.93,.06),(.001,.05)],72); o=oggetto('secchio',V,F,m); o['nome']='secchio'; P=[(1.36*math.cos(a),1.36*math.sin(a)*math.cos(1.25),H-.12+1.36*math.sin(a)*math.sin(1.25)*-.0) for a in np.linspace(math.pi,0,2)]
    M=[(1.36*math.cos(a),-1.42*math.sin(a)*math.cos(.35),H-.12-1.42*math.sin(a)*math.sin(.35)) for a in np.linspace(0,math.pi,40)]; h=tubo(M,.028,12,f,'manico_secchio'); h.parent=o; h['nome']='secchio'; g=tubo(M[17:23],.075,16,m,'impugnatura'); g.parent=o; g['nome']='secchio'; return o
def ventosa_wc():
    g=bpy.data.materials.get('gomma_nera')
    if not g: g=gomma(); g.name='gomma_nera'; n=N(g); [n.t.links.remove(l) for l in list(n.b.inputs['Base Color'].links)]; n.su('Base Color',(.022,.022,.024,1)); n.su('Subsurface Weight',0)
    E=[(.32,-.52),(.335,-.50),(.34,-.40),(.36,-.18),(.42,-.06),(.60,.0),(.70,.03),(.72,.08),(.70,.16),(.665,.30),(.60,.44),(.50,.55),(.37,.625),(.25,.665),(.205,.71),(.195,.82),(.19,.98),(.165,1.02),(.125,1.03)]; I=[(.125,.98),(.13,.75),(.12,.63),(.30,.57),(.44,.47),(.53,.34),(.58,.20),(.50,.08),(.36,.0),(.30,-.16),(.29,-.40),(.29,-.51)]
    V,F=tornio(E+I,96,True); o=oggetto('coppa_wc',V,F,g); V,F=tornio([(.001,.70),(.11,.70),(.112,.9),(.112,4.62),(.108,4.72),(.085,4.79),(.045,4.82),(.001,4.825)],40); h=oggetto('manico_wc',V,F,legno('manico2','#b98a55')); h.parent=o; o['nome']='ventosa_wc'; h['nome']='ventosa_wc'; return o
