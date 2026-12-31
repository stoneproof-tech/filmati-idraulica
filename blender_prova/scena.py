
import bpy, bmesh, math, json, os, base64, numpy as np
from mathutils import Vector, Matrix, Euler
QUI='/home/claude/corso/blender_prova/'; APP='/home/claude/corso/app/'; TMP=QUI+'tmp/'; os.makedirs(TMP,exist_ok=True)
lin=lambda h:[((int(h[i:i+2],16)/255)/12.92 if int(h[i:i+2],16)/255<=.04045 else ((int(h[i:i+2],16)/255+.055)/1.055)**2.4) for i in(1,3,5)]
def pulisci(): bpy.ops.wm.read_factory_settings(use_empty=True)
def trama(n,s):
    q=f'{TMP}{n}_{s}.png'
    if not os.path.exists(q):
        import cv2; cv2.imwrite(q,cv2.imread(f'{APP}tex/{n}_{s}.webp',cv2.IMREAD_UNCHANGED))
    i=bpy.data.images.load(q,check_existing=True); i.colorspace_settings.name='sRGB' if s=='c' else 'Non-Color'; return i
def hdr(n):
    q=f'{TMP}{n}.exr'
    if not os.path.exists(q): open(q,'wb').write(base64.b64decode(open(f'{APP}hdr/{n}.exr.txt').read()))
    return bpy.data.images.load(q,check_existing=True)
class N:
    def __init__(s,m): m.use_nodes=True; s.t=m.node_tree; s.n=s.t.nodes; s.b=next((x for x in s.n if x.type=='BSDF_PRINCIPLED'),None); s.o=next(x for x in s.n if x.type=='OUTPUT_MATERIAL')
    def __call__(s,tipo,ing=None,**k):
        x=s.n.new(tipo)
        for a,v in k.items(): setattr(x,a,v)
        for a,v in (ing or {}).items():
            i=x.inputs[a]
            if hasattr(v,'node'): s.t.links.new(v,i)
            else: i.default_value=v
        return x
    def su(s,nome,v):
        i=s.b.inputs[nome]
        if hasattr(v,'node'): s.t.links.new(v,i)
        else: i.default_value=v
def mat(nome,**k):
    m=bpy.data.materials.new(nome); n=N(m)
    for a,v in k.items(): n.su({'c':'Base Color','m':'Metallic','r':'Roughness','sss':'Subsurface Weight','coat':'Coat Weight','spec':'Specular IOR Level','tr':'Transmission Weight','ior':'IOR','em':'Emission Strength'}[a],(*v,1) if a=='c' and len(v)==3 else v)
    return m,n
def oggetto(nome,V,F,m=None,liscio=True,uv=None):
    assert max(max(f) for f in F)<len(V), nome
    me=bpy.data.meshes.new(nome); me.from_pydata([tuple(map(float,v)) for v in V],[],[tuple(map(int,f)) for f in F]); me.update()
    if liscio: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o)
    if m: me.materials.append(m)
    return o
def rr(hw,hd,r,n=14,lato=16):
    r=min(r,hw-1e-3,hd-1e-3); P=[]
    for cx,cy,a0 in ((hw-r,hd-r,0),(-hw+r,hd-r,90),(-hw+r,-hd+r,180),(hw-r,-hd+r,270)):
        for i in range(n+1): a=math.radians(a0+90*i/n); P.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    Q=[]; m=n+1
    for c in range(4):
        Q+=P[c*m:(c+1)*m]; a,b=P[(c+1)*m-1],P[((c+1)*m)%len(P)]
        for j in range(1,lato): Q.append((a[0]+(b[0]-a[0])*j/lato,a[1]+(b[1]-a[1])*j/lato))
    return np.array(Q)
def anelli(R,chiudi=False):
    n=len(R[0]); V=np.concatenate(R); F=[]
    for k in range(len(R)-1):
        for i in range(n): a=k*n+i; b=k*n+(i+1)%n; F.append((a,b,b+n,a+n))
    if chiudi: F.append(tuple(range((len(R)-1)*n,len(R)*n)))
    return V,F
def tornio(P,n=64,chiuso=False):
    V=[]; F=[]; m=len(P)
    for r,z in P:
        for i in range(n): a=2*math.pi*i/n; V.append((r*math.cos(a),r*math.sin(a),z))
    for k in range(m-1 if not chiuso else m):
        q=(k+1)%m
        for i in range(n): j=(i+1)%n; F.append((k*n+i,k*n+j,q*n+j,q*n+i))
    return V,F
def tubo(P,r,n=28,m=None,nome='tubo'):
    P=[Vector(p) for p in P]; R=[]; T0=None; up=None; rr_=r if hasattr(r,'__len__') else [r]*len(P)
    for i,p in enumerate(P):
        t=((P[i+1]-p) if i<len(P)-1 else (p-P[i-1])).normalized(); t=((P[i]-P[i-1]).normalized()+t).normalized() if 0<i<len(P)-1 else t
        if up is None: up=t.orthogonal().normalized()
        up=(up-t*up.dot(t)).normalized(); s=t.cross(up); R.append(np.array([p+up*(rr_[i]*math.cos(2*math.pi*k/n))+s*(rr_[i]*math.sin(2*math.pi*k/n)) for k in range(n)]))
    V,F=anelli(R); F.append(tuple(reversed(range(n)))); F.append(tuple(range(len(V)-n,len(V)))); return oggetto(nome,V,F,m)
def curva(C,passo=.05,smussa=.3):
    C=[Vector(c) for c in C]; O=[C[0]]
    for i in range(1,len(C)-1):
        a,b,c=C[i-1],C[i],C[i+1]; u=(a-b); v=(c-b); d=min(smussa,u.length*.49,v.length*.49); p,q=b+u.normalized()*d,b+v.normalized()*d; k=max(4,int(d*2/passo))
        O+= [p*(1-t)**2+b*2*t*(1-t)+q*t*t for t in [j/k for j in range(k+1)]]
    O.append(C[-1]); return O
# ---------- materiali ----------
def acciaio(nome='inox',ruvido=.25,riga=1.0,verso='x'):
    m,n=mat(nome,c=(.70,.695,.68),m=1.0); tc=n('ShaderNodeTexCoord'); ob=tc.outputs['Object']
    g1=n('ShaderNodeMapping',{'Vector':ob,'Scale':(1.0,120,120) if verso=='x' else (120,1.0,120)}); r1=n('ShaderNodeTexNoise',{'Vector':g1.outputs[0],'Scale':3.0,'Detail':4.0,'Roughness':.6})
    r2=n('ShaderNodeTexNoise',{'Vector':ob,'Scale':1.1,'Detail':3.0,'Roughness':.5}); r3=n('ShaderNodeTexNoise',{'Vector':ob,'Scale':9.0,'Detail':2.0})
    a=n('ShaderNodeMapRange',{'Value':r2.outputs[0],'From Min':.3,'From Max':.7,'To Min':ruvido-.02,'To Max':ruvido+.03}); b=n('ShaderNodeMapRange',{'Value':r1.outputs[0],'From Min':.3,'From Max':.7,'To Min':-.045,'To Max':.045}); s=n('ShaderNodeMath',{0:a.outputs[0],1:b.outputs[0]},operation='ADD'); n.su('Roughness',s.outputs[0])
    bu=n('ShaderNodeBump',{'Height':r1.outputs[0],'Strength':.045*riga,'Distance':.02}); b2=n('ShaderNodeBump',{'Height':r3.outputs[0],'Strength':.012,'Distance':.05,'Normal':bu.outputs[0]}); n.su('Normal',b2.outputs[0]); n.su('Anisotropic',.45); return m
def cromo():
    m,n=mat('cromo',c=(.86,.87,.88),m=1.0,r=.055); tc=n('ShaderNodeTexCoord'); r=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':6.0,'Detail':4.0}); a=n('ShaderNodeMapRange',{'Value':r.outputs[0],'From Min':.35,'From Max':.75,'To Min':.03,'To Max':.12}); n.su('Roughness',a.outputs[0]); return m
def acqua(sporca=.30,nome='acqua',ruv=.0,tinta=(.40,.385,.31),bianca=0):
    m=bpy.data.materials.new(nome); n=N(m); n.n.remove(n.b); L=n.t.links
    gl=n('ShaderNodeBsdfGlass',{'Color':(.95,.965,.945,1),'Roughness':ruv,'IOR':1.333}); df=n('ShaderNodeBsdfDiffuse',{'Color':(*tinta,1)}); tl=n('ShaderNodeBsdfTranslucent',{'Color':(*tinta,1)}); md=n('ShaderNodeMixShader',{0:.35}); L.new(df.outputs[0],md.inputs[1]); L.new(tl.outputs[0],md.inputs[2])
    gs=n('ShaderNodeBsdfGlossy',{'Color':(1,1,1,1),'Roughness':.0}); fr=n('ShaderNodeFresnel',{'IOR':1.333}); vel=n('ShaderNodeMixShader',{0:fr.outputs[0]}); L.new(md.outputs[0],vel.inputs[1]); L.new(gs.outputs[0],vel.inputs[2])
    mx=n('ShaderNodeMixShader',{0:sporca}); L.new(gl.outputs[0],mx.inputs[1]); L.new(vel.outputs[0],mx.inputs[2])
    tr=n('ShaderNodeBsdfTransparent',{'Color':(.88,.89,.85,1)}); lp=n('ShaderNodeLightPath'); o=n('ShaderNodeMath',{0:lp.outputs['Is Shadow Ray'],1:lp.outputs['Is Diffuse Ray']},operation='MAXIMUM'); mf=n('ShaderNodeMixShader',{0:o.outputs[0]}); L.new(mx.outputs[0],mf.inputs[1]); L.new(tr.outputs[0],mf.inputs[2]); L.new(mf.outputs[0],n.o.inputs[0]); return m
TORBIDO=(.45,.415,.275)
def nebbia(m,k=1.25,colore=None,massimo=.93):
    n=N(m); 
    if m.get('nebbia'): return m
    m['nebbia']=1; L=n.t.links; vecchio=n.o.inputs[0].links[0].from_socket; lp=n('ShaderNodeLightPath'); e=n('ShaderNodeMath',{0:lp.outputs['Ray Length'],1:-k},operation='MULTIPLY'); x=n('ShaderNodeMath',{0:e.outputs[0]},operation='EXPONENT'); u=n('ShaderNodeMath',{0:1.0,1:x.outputs[0]},operation='SUBTRACT'); q=n('ShaderNodeMath',{0:u.outputs[0],1:massimo},operation='MULTIPLY'); f=n('ShaderNodeMath',{0:q.outputs[0],1:lp.outputs['Is Transmission Ray']},operation='MULTIPLY')
    nz=n('ShaderNodeCombineXYZ',{2:1.0}); d=n('ShaderNodeBsdfDiffuse',{'Color':(*(colore or TORBIDO),1),'Normal':nz.outputs[0]}); em=n('ShaderNodeEmission',{'Color':(*(colore or TORBIDO),1),'Strength':.50}); ad=n('ShaderNodeMixShader',{0:.45}); L.new(d.outputs[0],ad.inputs[1]); L.new(em.outputs[0],ad.inputs[2]); mx=n('ShaderNodeMixShader',{0:f.outputs[0]}); L.new(vecchio,mx.inputs[1]); L.new(ad.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],n.o.inputs[0]); return m
def annebbia(k=1.25,no=('acqua','bolla','schiuma','goccia','getto')):
    for m in bpy.data.materials:
        if m.use_nodes and not any(m.name.startswith(x) for x in no): nebbia(m,k)
def gomma():
    m,n=mat('gomma',c=lin('#7d1f17'),r=.42,sss=.06,spec=.45); n.su('Subsurface Radius',(.9,.25,.15)); n.su('Subsurface Scale',.08); tc=n('ShaderNodeTexCoord'); r=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':22.0,'Detail':5.0}); b=n('ShaderNodeBump',{'Height':r.outputs[0],'Strength':.10,'Distance':.02}); n.su('Normal',b.outputs[0]); a=n('ShaderNodeMapRange',{'Value':r.outputs[0],'From Min':.3,'From Max':.7,'To Min':.30,'To Max':.52}); n.su('Roughness',a.outputs[0])
    c=n('ShaderNodeMix',{0:r.outputs[0]},data_type='RGBA'); c.inputs[6].default_value=(*lin('#6d1a13'),1); c.inputs[7].default_value=(*lin('#8f2a1d'),1); n.su('Base Color',c.outputs[2]); return m
def legno(nome='manico',colore='#c99a63'):
    m,n=mat(nome,r=.38,coat=.25); tc=n('ShaderNodeTexCoord'); g=n('ShaderNodeMapping',{'Vector':tc.outputs['Object'],'Scale':(9,9,.55)}); r=n('ShaderNodeTexNoise',{'Vector':g.outputs[0],'Scale':3.2,'Detail':8.0,'Roughness':.65,'Distortion':.6}); c=n('ShaderNodeValToRGB',{0:r.outputs[0]}); b=lin(colore); c.color_ramp.elements[0].position=.32; c.color_ramp.elements[0].color=(b[0]*.55,b[1]*.48,b[2]*.40,1); c.color_ramp.elements[1].position=.62; c.color_ramp.elements[1].color=(*b,1); n.su('Base Color',c.outputs[0]); bu=n('ShaderNodeBump',{'Height':r.outputs[0],'Strength':.07,'Distance':.02}); n.su('Normal',bu.outputs[0]); return m
def guanto(colore='#1f4fae'):
    m,n=mat('guanto',c=lin(colore),r=.36,sss=.08,spec=.5); n.su('Subsurface Radius',(.2,.4,1)); n.su('Subsurface Scale',.05); tc=n('ShaderNodeTexCoord'); r=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':42.0,'Detail':4.0}); g=n('ShaderNodeMapping',{'Vector':tc.outputs['Object'],'Scale':(1.2,1.2,3.2)}); w=n('ShaderNodeTexNoise',{'Vector':g.outputs[0],'Scale':3.4,'Detail':3.0,'Distortion':1.2}); b1=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.22,'Distance':.06}); b2=n('ShaderNodeBump',{'Height':r.outputs[0],'Strength':.10,'Distance':.01,'Normal':b1.outputs[0]}); n.su('Normal',b2.outputs[0]); a=n('ShaderNodeMapRange',{'Value':w.outputs[0],'From Min':.3,'From Max':.7,'To Min':.28,'To Max':.46}); n.su('Roughness',a.outputs[0]); return m
def pelle():
    m,n=mat('pelle',c=(.62,.36,.255),r=.46,sss=.14); n.su('Subsurface Radius',(1.0,.32,.16)); n.su('Subsurface Scale',.09); tc=n('ShaderNodeTexCoord'); r=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':3.0,'Detail':6.0}); v=n('ShaderNodeTexVoronoi',{'Vector':tc.outputs['Object'],'Scale':70.0}); b=n('ShaderNodeBump',{'Height':v.outputs[0],'Strength':.12,'Distance':.01}); n.su('Normal',b.outputs[0]); c=n('ShaderNodeMix',{0:r.outputs[0]},data_type='RGBA'); c.inputs[6].default_value=(.66,.39,.28,1); c.inputs[7].default_value=(.58,.31,.22,1); n.su('Base Color',c.outputs[2]); return m
def tela(colore='#8fb7c9',scala=26):
    m,n=mat('panno',c=lin(colore),r=.72,sss=.05); tc=n('ShaderNodeTexCoord'); w=n('ShaderNodeTexWave',{'Vector':tc.outputs['UV'],'Scale':scala*1.0,'Distortion':.6}); w2=n('ShaderNodeTexWave',{'Vector':tc.outputs['UV'],'Scale':scala*1.0,'Distortion':.6},bands_direction='Y'); s=n('ShaderNodeMath',{0:w.outputs[1],1:w2.outputs[1]},operation='ADD'); b=n('ShaderNodeBump',{'Height':s.outputs[0],'Strength':.35,'Distance':.02}); n.su('Normal',b.outputs[0]); return m
# ---------- pezzi ----------
HW,HD,RA=1.70,2.02,.74; PIANO=.034; FONDO=-1.86; CX=[0.0,-3.90]
def profilo_vasca():
    R=[]; f=.09; R.append((0,PIANO));
    for i in range(1,7): a=math.radians(90*i/6); R.append((f*math.sin(a),PIANO-f*(1-math.cos(a))))
    for i in range(1,9): t=i/8; R.append((f+.055*t,PIANO-f-(1.40-.09)*t))
    z=R[-1][1]; g=.44
    for i in range(1,11): a=math.radians(90*i/10); R.append((f+.055+g*(1-math.cos(a)),z-g*math.sin(a)))
    return R
def vasca(cx,m):
    A=[]; ang=None
    for d,z in profilo_vasca(): q=rr(HW-d,HD-d,max(.30,RA-d*.75)); A.append(np.c_[q[:,0]+cx,q[:,1],np.full(len(q),z)])
    q=A[-1]; n=len(q); d0=np.c_[q[:,0]-cx,q[:,1]]; z0=q[0,2]
    th=np.arctan2(d0[:,1],d0[:,0]); c=np.c_[np.cos(th)*.60,np.sin(th)*.60]
    for i in range(1,13): t=i/12; e=t*t*(3-2*t)*.35+t*.65; p=d0*(1-e)+c*e; A.append(np.c_[p[:,0]+cx,p[:,1],np.full(n,z0-.055*t)])
    zd=z0-.055; 
    for r,z in ((.585,zd-.03),(.575,zd-.05),(.555,zd-.055)): A.append(np.c_[np.cos(th)*r+cx,np.sin(th)*r,np.full(n,z)])
    V,F=anelli(A); o=oggetto('vasca',V,F,m); return o,A[0],zd-.055
def piletta(cx,z,m,scuro):
    V,F=tornio([(.555,z),(.53,z+.012),(.47,z+.008),(.435,z-.03),(.42,z-.10),(.41,z-.42),(.36,z-.52),(.20,z-.56),(.19,z-.60)],72); o=oggetto('piletta',V,F,m); o.location=(cx,0,0); o['nome']='piletta'
    V,F=tornio([(.19,z-.58),(.001,z-.58)],48); q=oggetto('buio',V,F,scuro); q.location=(cx,0,0); q['nome']='piletta'; return o
def cestello(m,scuro):
    V,F=tornio([(.001,-.30),(.20,-.30),(.30,-.27),(.345,-.20),(.365,-.04),(.40,.004),(.445,.012),(.445,.022),(.398,.016),(.355,-.03),(.335,-.19),(.29,-.255),(.20,-.283),(.001,-.283)],72); o=oggetto('cestello',V,F,m); T=[]
    for r,k in ((.115,8),(.20,14),(.275,20)):
        for i in range(k): a=2*math.pi*i/k; T.append((r*math.cos(a),r*math.sin(a),-.28,.026,.10,None))
    bm=bmesh.new()
    for x,y,zz,r,h,_ in T: bmesh.ops.create_cone(bm,cap_ends=True,segments=12,radius1=r,radius2=r,depth=h*2,matrix=Matrix.Translation((x,y,zz)))
    for i in range(18): a=2*math.pi*i/18; bmesh.ops.create_cone(bm,cap_ends=True,segments=8,radius1=.022,radius2=.022,depth=.3,matrix=Matrix.Translation((.35*math.cos(a),.35*math.sin(a),-.12))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(math.pi/2,4,'Y')@Matrix.Scale(2.4,4,(1,0,0)))
    me=bpy.data.meshes.new('fori'); bm.to_mesh(me); bm.free(); f=bpy.data.objects.new('fori',me); bpy.context.scene.collection.objects.link(f); f.hide_render=True; f.hide_viewport=False
    b=o.modifiers.new('buchi','BOOLEAN'); b.object=f; b.operation='DIFFERENCE'; b.solver='EXACT'; dg=bpy.context.evaluated_depsgraph_get(); n=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=n; bpy.data.objects.remove(f)
    V,F=tornio([(.001,.20),(.055,.20),(.085,.175),(.085,.13),(.045,.10),(.04,-.02),(.10,-.24),(.10,-.29),(.001,-.29)],36); p=oggetto('pomello',V,F,scuro); p.parent=o; o['nome']='cestello'; p['nome']='cestello'; return o
def parete_y(z,dietro=True):
    P=profilo_vasca(); zs=[p[1] for p in P][::-1]; ds=[p[0] for p in P][::-1]; return HD-float(np.interp(z,zs,ds))
def troppopieno(cx,z,m,scuro):
    y=parete_y(z)-.004; R=rr(.26,.062,.06,10,6)
    def an(s,p): return np.c_[R[:,0]*(1+s/.26)+cx,np.full(len(R),y-p),R[:,1]*(1+s/.062)+z]
    V,F=anelli([an(.075,-.004),an(.072,.012),(an(.05,.020)),an(.018,.016),an(0,.002),an(-.004,-.05)]); o=oggetto('troppopieno',V,F,m); o['nome']='troppopieno'
    V=np.vstack([an(-.002,.0045)]); q=oggetto('tp_buio',V,[tuple(range(len(V)))],scuro,False); q['nome']='troppopieno'; return o,(cx,y,z)
def lavello():
    m=acciaio(); scuro,_=mat('nero',c=(.012,.012,.013),r=.55); bordi=[]; zf=0
    for cx in CX: o,b,zf=vasca(cx,m); o['nome']='vasca'; bordi.append(b); piletta(cx,zf,m,scuro)
    PX,PY=-1.95,.27; W2,D2=4.32,2.52; est=rr(W2,D2,.20,10); bm=bmesh.new()
    def anello(P): vs=[bm.verts.new((float(p[0]),float(p[1]),float(p[2]))) for p in P]; return [bm.edges.new((vs[i],vs[(i+1)%len(vs)])) for i in range(len(vs))],vs
    E,ve=anello(np.c_[est[:,0]*(W2-.03)/W2+PX,est[:,1]*(D2-.03)/D2+PY,np.full(len(est),PIANO)]); 
    for b in bordi: e,_=anello(b); E+=e
    bmesh.ops.triangle_fill(bm,use_beauty=True,use_dissolve=False,edges=E); me=bpy.data.meshes.new('piastra'); bm.normal_update(); 
    for f in bm.faces:
        if f.normal.z<0: f.normal_flip()
        f.smooth=True
    bm.to_mesh(me); bm.free(); me.materials.append(m); o=bpy.data.objects.new('piastra',me); bpy.context.scene.collection.objects.link(o)
    A=[]; 
    for off,z in ((-.03,PIANO),(-.012,PIANO-.004),(-.002,PIANO-.014),(.004,PIANO-.030),(.004,-.004)): A.append(np.c_[est[:,0]*(W2+off)/W2+PX,est[:,1]*(D2+off)/D2+PY,np.full(len(est),z)])
    V,F=anelli(A); oggetto('bordo',V,F,m)['nome']='lavello'; o['nome']='lavello'; tp=troppopieno(0,-.42,m,scuro); return m,zf,scuro,tp
def rubinetto(verso,m):
    b=Vector((-1.95,2.32,PIANO)); 
    V,F=tornio([(.27,0),(.27,.05),(.235,.09),(.225,.12),(.225,1.62),(.215,1.68),(.18,1.72),(.001,1.72)],56); o=oggetto('base',V,F,m); o.location=b
    d=Vector((verso[0],verso[1],0))-Vector((b.x,b.y,0)); L=d.length; d.normalize(); z=b.z+1.70; P=curva([b+Vector((0,0,1.6)),b+Vector((0,0,2.75)),b+d*L*.52+Vector((0,0,3.35)),b+d*L*.98+Vector((0,0,2.72)),b+d*L+Vector((0,0,2.30))],.05,.62); tubo(P,.125,36,m,'bocca'); e=P[-1]; V,F=tornio([(.135,.12),(.15,.10),(.15,-.10),(.14,-.13),(.118,-.13),(.112,-.10)],40); a=oggetto('aeratore',V,F,m); a.location=e

    l=b+Vector((.22,-.04,1.28)); V,F=tornio([(.001,.22),(.15,.22),(.165,.19),(.165,-.05)],40); q=oggetto('testa',V,F,m); q.location=l; q.rotation_euler=(0,math.pi/2,0); tubo(curva([l+Vector((.16,0,.02)),l+Vector((.24,-.02,.30)),l+Vector((.34,-.05,1.02))],.05,.12),[.055]*99 if False else .052,20,m,'leva'); return e
def ventosa():
    g=gomma(); E=[(.62,.0),(.655,.015),(.665,.06),(.655,.12),(.635,.22),(.60,.33),(.545,.44),(.465,.54),(.36,.615),(.25,.655),(.205,.70),(.195,.80),(.19,.98),(.165,1.02),(.125,1.03)]; I=[(.125,.98),(.13,.75),(.12,.62),(.30,.56),(.42,.47),(.50,.36),(.555,.24),(.585,.12),(.59,.05),(.60,.01)]
    V,F=tornio(E+I,96,True); o=oggetto('coppa',V,F,g); o.shape_key_add(name='Basis'); V=np.array(V)
    k=o.shape_key_add(name='giu'); z=V[:,2]; r=np.hypot(V[:,0],V[:,1]); t=np.clip(z/.66,0,1); nz=np.where(z<.66,z*(1-.52*t**.7),z-.66*.52); gonf=1+.16*np.sin(np.clip(z/.6,0,1)*math.pi); 
    for i in range(len(V)): k.data[i].co=(V[i,0]*gonf[i],V[i,1]*gonf[i],nz[i])
    k=o.shape_key_add(name='su'); nz=np.where(z<.66,z*(1+.10*t),z+.066); s=1-.05*np.sin(np.clip(z/.6,0,1)*math.pi)
    for i in range(len(V)): k.data[i].co=(V[i,0]*s[i],V[i,1]*s[i],nz[i])
    V,F=tornio([(.001,.70),(.11,.70),(.112,.9),(.112,4.62),(.108,4.72),(.085,4.79),(.045,4.82),(.001,4.825)],40); h=oggetto('manico',V,F,legno()); return o,h
def mano(nome,m,mp,centro=(0,0,0)):
    D=json.load(open(QUI+'mani.json')); d=D[nome]; P=np.array(d['P']).reshape(-1,3)/10; V=np.c_[P[:,0],-P[:,2],P[:,1]]; T=np.array(D['T']).reshape(-1,3); T=T[:,[0,2,1]] if d['sin'] else T
    o=oggetto(nome,V,T,m); g=lambda q: Vector((q[0]/10,-q[2]/10,q[1]/10)); p,z,x,y=g(d['polso']),g(d['z']),g(d['x']),g(d['y']); az,ax,ay=(z-p).normalized(),(x-p).normalized(),(y-p).normalized(); ce=p+ax*(.011 if not d['sin'] else .011)-ay*.004
    def tronco(Z,RX,RY,mm,nn,n=48,onda=0):
        R=[np.array([ce+az*zz+ax*(math.cos(2*math.pi*i/n)*rx*(1+onda*math.sin(zz*23+3*2*math.pi*i/n)))+ay*(math.sin(2*math.pi*i/n)*ry*(1+onda*math.sin(zz*19+2*2*math.pi*i/n))) for i in range(n)]) for zz,rx,ry in zip(Z,RX,RY)]; V,F=anelli(R); return oggetto(nn,V,F,mm)
    zc=np.linspace(-.06,.42,16); a=tronco(zc,np.interp(zc,[-.06,.05,.42],[.262,.283,.325]),np.interp(zc,[-.06,.05,.42],[.185,.203,.255]),m,'polsino',56,.018); B=[]
    for i in range(65): t=2*math.pi*i/64; B.append(ce+az*.425+ax*math.cos(t)*.328+ay*math.sin(t)*.258)
    b=tubo(B,.022,12,m,'orlo'); zf=np.linspace(.30,3.2,34); f=tronco(zf,np.interp(zf,[.3,1.2,2.2,3.2],[.285,.36,.44,.46]),np.interp(zf,[.3,1.2,2.2,3.2],[.222,.31,.41,.44]),mp,'braccio',56,.006)
    e=bpy.data.objects.new(nome+'_perno',None); bpy.context.scene.collection.objects.link(e)
    for q in (o,a,b,f): q.parent=e
    for q in (o,): 
        s=q.modifiers.new('liscia','SUBSURF'); s.levels=0; s.render_levels=1
    e.location=centro; return e
def cucina():

    m,n=mat('piano',r=.42,coat=.12); tc=n('ShaderNodeTexCoord'); g=n('ShaderNodeMapping',{'Vector':tc.outputs['Object'],'Scale':(1/9,1/9,1),'Rotation':(0,0,0)}); t=n('ShaderNodeTexImage',{'Vector':g.outputs[0]},image=trama('rovere','c')); q=n('ShaderNodeTexImage',{'Vector':g.outputs[0]},image=trama('rovere','n')); nm=n('ShaderNodeNormalMap',{'Strength':.5,'Color':q.outputs[0]}); n.su('Normal',nm.outputs[0]); h=n('ShaderNodeHueSaturation',{'Color':t.outputs[0],'Saturation':.82,'Value':.95}); n.su('Base Color',h.outputs[0])
    A,B,C,D,x0,x1,y0,y1=-11,8,-3.1,3.05,-6.18,2.28,-2.16,2.70; 
    for a,b,c,d in ((A,x0,C,D),(x1,B,C,D),(x0,x1,C,y0),(x0,x1,y1,D)): V=[(a,c,0),(b,c,0),(b,d,0),(a,d,0),(a,c,-.4),(b,c,-.4),(b,d,-.4),(a,d,-.4)]; o=oggetto('piano',V,[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],m,False)

    p,np_=mat('piastrella',c=(.80,.79,.76),r=.07,coat=.4); tc=np_('ShaderNodeTexCoord'); rn=np_('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':1.4,'Detail':2.0}); bu=np_('ShaderNodeBump',{'Height':rn.outputs[0],'Strength':.10,'Distance':.05}); np_.su('Normal',bu.outputs[0]); fu,_=mat('fuga',c=(.42,.40,.37),r=.85); oggetto('muro',[(-12,3.06,-.1),(9,3.06,-.1),(9,3.06,9),(-12,3.06,9)],[(0,1,2,3)],fu,False)
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(1.97,.09,.97),verts=bm.verts); bmesh.ops.bevel(bm,geom=[e for e in bm.edges],offset=.022,segments=3,affect='EDGES',profile=.5); me=bpy.data.meshes.new('piastrella'); bm.to_mesh(me); bm.free(); me.materials.append(p); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); rg=np.random.default_rng(4)
    for r in range(7):
        for c in range(11): o=bpy.data.objects.new('piastrella',me); o.location=(-11+c*2+(1 if r%2 else 0),3.05,.53+r*1.0); o.rotation_euler=(rg.normal()*.004,rg.normal()*.002,rg.normal()*.005); bpy.context.scene.collection.objects.link(o)
def oggetti():
    v,_=mat('verde',c=(.05,.32,.09),r=.12,tr=.75,ior=1.38); t,_=mat('tappo',c=(.85,.86,.85),r=.35); et,_=mat('etichetta',c=(.86,.84,.78),r=.5); A=[]
    for z,x,y,r in ((0,.40,.26,.2),(.05,.42,.28,.22),(1.3,.42,.28,.22),(1.65,.36,.25,.22),(1.9,.20,.18,.17),(2.0,.15,.15,.145)): q=rr(x,y,r,10); q=q if not A else q; A.append((q,z))
    n=min(len(a[0]) for a in A); R=[]
    for q,z in A: i=np.linspace(0,len(q),n,endpoint=False).astype(int); R.append(np.c_[q[i],np.full(n,z)])
    V,F=anelli(R); o=oggetto('flacone',V,F,v); o.location=(2.95,2.45,0); o.rotation_euler=(0,0,.3); V,F=tornio([(.17,2.0),(.17,2.16),(.10,2.20),(.06,2.34),(.001,2.35)],32); o=oggetto('tappo',V,F,t); o.location=(2.95,2.45,0)
    s,n=mat('spugna',c=(.78,.62,.12),r=.95); tc=n('ShaderNodeTexCoord'); vo=n('ShaderNodeTexVoronoi',{'Vector':tc.outputs['Object'],'Scale':14.0}); b=n('ShaderNodeBump',{'Height':vo.outputs[0],'Strength':.9,'Distance':.05}); n.su('Normal',b.outputs[0]); k,_=mat('abrasivo',c=(.05,.22,.08),r=.95)
    for z,h,mm in ((.15,.30,s),(.34,.08,k)):
        bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(1.0,.62,h),verts=bm.verts); bmesh.ops.bevel(bm,geom=[e for e in bm.edges],offset=.03,segments=2,affect='EDGES'); me=bpy.data.meshes.new('spugna'); bm.to_mesh(me); bm.free(); me.materials.append(mm); o=bpy.data.objects.new('spugna',me); o.location=(3.55,1.25,z); o.rotation_euler=(0,0,.5); bpy.context.scene.collection.objects.link(o)
def luce():
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; t=w.node_tree; bg=next(n for n in t.nodes if n.type=='BACKGROUND'); e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=hdr('apartment'); mp=t.nodes.new('ShaderNodeMapping'); tc=t.nodes.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['Generated'],mp.inputs[0]); mp.inputs['Rotation'].default_value=(0,0,math.radians(200)); t.links.new(mp.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.75
    def area(n,p,verso,dim,w_,c):
        l=bpy.data.lights.new(n,'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=dim; l.energy=w_; l.color=c; o=bpy.data.objects.new(n,l); o.location=p; o.rotation_euler=(Vector(verso)-Vector(p)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
    area('finestra',(-11,-3.5,9),(0,0,-.5),(9,11),2600,(1.0,.965,.91)); area('sottopensile',(0,2.5,6.6),(0,.6,-1),(9,.5),240,(1.0,.86,.68))
def camera(da,verso,mm=50,f=2.8,fuoco=None):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o; o.location=da; o.rotation_euler=(Vector(verso)-Vector(da)).to_track_quat('-Z','Y').to_euler(); c.lens=mm; c.sensor_width=36; c.dof.use_dof=True; c.dof.focus_distance=(Vector(fuoco or verso)-Vector(da)).length; c.dof.aperture_fstop=f; return o
def motore(w,h,campioni=48,soglia=.025):
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=campioni; c.use_adaptive_sampling=True; c.adaptive_threshold=soglia; c.adaptive_min_samples=12; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='ACCURATE'; c.max_bounces=8; c.diffuse_bounces=2; c.glossy_bounces=4; c.transmission_bounces=6; c.transparent_max_bounces=8; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4; c.sample_clamp_direct=0; c.blur_glossy=.6
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.render.use_persistent_data=True; s.render.image_settings.file_format='PNG'; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=.0; s.render.threads_mode='FIXED'; s.render.threads=2; s.render.fps=24
