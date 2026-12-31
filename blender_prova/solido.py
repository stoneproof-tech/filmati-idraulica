



from shapely.geometry import Polygon,MultiPolygon,box
from shapely.ops import unary_union,polygonize
from shapely import affinity
from mathutils.geometry import tessellate_polygon
def _ricorda(nome,iL,iw):
    f=globals().get(nome)
    if f is None or getattr(f,'ric',0): return
    def g_(P,*a,**k):
        o=f(P,*a,**k)
        try: L=[tuple(map(float,q[:2])) for q in a[iL]]; w=a[iw]; w=float(np.mean(w)) if hasattr(w,'__len__') else float(w); var=hasattr(a[iw],'__len__') and float(np.ptp(np.array(a[iw],float)))>.12*w; d=k.get('d',a[iw+2] if len(a)>iw+2 else 0.); LIN[o.name]=dict(L=[tuple(P(x,y,d)) for x,y in L],w=w*K,var=var,tratti=nome=='tratti_p')
        except Exception: pass
        return o
    g_.ric=1; globals()[nome]=g_
LIN={}
for _n,_i,_j in (('nastro_l',0,1),('tratti_p',0,1)): _ricorda(_n,_i,_j)
GAS_=('vapor','vapore','nuvola','aria','gas','fumo','puzza','condensa_a')
def _cl(o):
    n=str(o.get('nome') or '').lower(); c=Rilievo.classe(None,o)
    if n.startswith(GAS_) and c not in('segno',): return 'gas'
    return c
def _col(o): m=o.material_slots[0].material; e=_emis(m); return tuple(min(1.,x*max(.45,e[3])/.62) for x in e[:3])
pieno=lambda c,k=1.55: tuple(min(.80,x**k) for x in c)
def _geo(o):
    me=o.data; me.calc_loop_triangles(); V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); t=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',t); return V.reshape(-1,3).astype(float),t.reshape(-1,3)
def _poli(o,M):
    V,t=_geo(o); W_=V@M[:3,:3].T+M[:3,3]
    if len(t)>2500: return None,float(W_[:,1].mean())
    P=[Polygon(W_[q][:,[0,2]]) for q in t]; g=unary_union([p.buffer(0) if not p.is_valid else p for p in P if p.area>1e-10]); e=1e-4; return g.buffer(e,join_style=2).buffer(-e,join_style=2),float(W_[:,1].mean())
def _parti(g): return [p for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon' and p.area>1e-7]
def _da_curva(g,mezzo,smusso,y):
    c=bpy.data.curves.new('sol','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=mezzo; c.bevel_depth=smusso; c.bevel_resolution=1; c.offset=-smusso; k=0
    for p in _parti(g):
        p=p.simplify(4e-4)
        for r in [p.exterior]+list(p.interiors):
            q=list(r.coords)[:-1]
            if len(q)<3: continue
            z=c.splines.new('POLY'); z.points.add(len(q)-1); z.use_cyclic_u=True; k+=1
            for t,(a,b) in zip(z.points,q): t.co=(a,b,0,1)
    if not k: bpy.data.curves.remove(c); return None
    o=bpy.data.objects.new('sol',c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); bpy.data.curves.remove(c); me.transform(Matrix.Translation((0,y,0))@Matrix.Rotation(math.pi/2,4,'X')); return me
def _giro3(P,c,verso,n=56,meta=False):
    V=[]; F=[]; d=Vector((verso[0],0,verso[1])).normalized(); s=Vector((-d.z,0,d.x)); b=Vector((0,1,0)); m=n+1 if meta else n; T=[(math.pi if meta else 2*math.pi)*i/n for i in range(m)]
    for r,l in P: V+=[tuple(Vector((c[0],0,c[1]))+d*l+(s*math.cos(a)+b*math.sin(a))*r) for a in T]
    for i in range(len(P)-1):
        for j in range(m-1 if meta else m): k=(j+1)%m; F.append((i*m+j,i*m+k,(i+1)*m+k,(i+1)*m+j))
    if not meta: F+=[tuple(range(m)),tuple(reversed(range((len(P)-1)*m,len(P)*m)))]
    me=bpy.data.meshes.new('sol'); me.from_pydata(V,[],F); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return me
def _tubo_meta(R,r,c,verso,l,n=40):
    me=_giro3([(r,0),(R,0),(R,l),(r,l),(r,0)],c,verso,n,True); V=len(me.vertices); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary],sides=0); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return me
def _liscia(me,gradi=35):
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    try: me.set_sharp_from_angle(angle=math.radians(gradi))
    except Exception: pass
    return me
_M3={}
def _mat3(cl,c,taglio=False):
    k=(cl,tuple(round(x,2) for x in c),taglio); nome='s3_%s_%02x%02x%02x%s'%(cl,*[int(255*x) for x in c],'t' if taglio else ''); m=bpy.data.materials.get(nome)
    if m: return m
    r,g,b=c; su=(r+g+b)/3; giallo=r>.40 and b<.55*r and .58*r<g; rosa=r>.40 and b<.48*r and .34*r<g<=.58*r
    if cl=='acqua':
        q=max(c); f=tuple(x/q for x in c); m=acqua_tagliata_l(nome,1.35,tuple(.42*x*q+.02 for x in f),tuple(.45+.45*x for x in f)); m.name=nome; return m
    if cl=='gas':
        m=bpy.data.materials.new(nome); n=N(m); n.n.remove(n.b); tr=n('ShaderNodeBsdfTransparent'); df=n('ShaderNodeBsdfDiffuse',{'Color':(*[min(1,.55+.5*x) for x in c],1)}); gp=n('ShaderNodeNewGeometry').outputs['Position']; t=n('ShaderNodeTexNoise',{'Vector':gp,'Scale':5.,'Detail':5.}); q=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.25,'From Max':.80,'To Min':.07,'To Max':.24}); a=n('ShaderNodeMixShader',{0:q.outputs[0]}); n.t.links.new(tr.outputs[0],a.inputs[1]); n.t.links.new(df.outputs[0],a.inputs[2]); n.t.links.new(a.outputs[0],n.o.inputs[0]); return m
    if taglio: m,n=mat(nome,c=tuple(min(.70,.015+.88*x) for x in pieno(c,1.5)),m=.35 if cl=='metallo' else 0.,r=.55); return m
    if cl=='metallo': m,n=mat(nome,c=(.62,.44,.17) if giallo else (.70,.33,.18) if rosa else tuple(min(.70,.20+.60*x) for x in c),m=1. if giallo or rosa else .85,r=.27); return m
    if cl=='gomma': m,n=mat(nome,c=tuple(max(.018,x) for x in pieno(c)),r=.55); return m
    if cl=='buio': m,n=mat(nome,c=tuple(.35*x+.01 for x in c),r=.9); return m
    if cl=='carta': m,n=mat(nome,c=tuple(min(.80,x*.85) for x in c),r=.9); return m
    if cl in('cemento','mattone','legno'):
        c=pieno(c,1.35)
        m,n=mat(nome,c=c,r=.92 if cl!='legno' else .5); gp=n('ShaderNodeNewGeometry').outputs['Position']; v=n('ShaderNodeVectorMath',{0:gp,1:(9.,9.,.9) if cl=='legno' else (1.,1.,1.)},operation='MULTIPLY').outputs[0]; t=n('ShaderNodeTexNoise',{'Vector':v,'Scale':4. if cl=='legno' else 14.,'Detail':8.}); w=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=w.color_ramp.elements; e[0].position=.32; e[1].position=.70; e[0].color=(*[x*.62 for x in c],1); e[1].color=(*[min(1,x*1.28) for x in c],1); n.su('Base Color',w.outputs[0]); bu=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.5 if cl!='legno' else .12,'Distance':.02}); n.su('Normal',bu.outputs[0]); return m
    m,n=mat(nome,c=pieno(c),r=.36 if cl=='plastica' else .40,coat=.18); return m
def solidifica(d,nome=''):
    S=bpy.context.scene; cam=S.camera; bpy.context.view_layer.update(); n=max(1,math.ceil(d['n']/PASSO)); L=d.get('mobili'); FM=callable(L)
    D_=-cam.matrix_world.translation.y; cx,cz=cam.matrix_world.translation.x,cam.matrix_world.translation.z; Wp=D_*36./cam.data.lens; k=Wp/5.04; fig=[o for o in bpy.data.objects if o.type=='MESH' and piatto1(o) and o.get('nome')!='muro']; ST={o:[] for o in fig}

    for f in sorted({0,n-1}|set(range(0,n,max(1,n//24)))):
        d['anim'](f*PASSO); bpy.context.view_layer.update()
        for o in fig: ST[o].append((f,o.hide_render,np.array(o.matrix_world,float)))
    d['anim'](0); bpy.context.view_layer.update(); I={}
    for o in fig:
        q=next(((f,M) for f,h,M in ST[o] if not h and abs(np.linalg.det(M[:3,:3]))>1e-7),None) or next(((f,M) for f,h,M in ST[o] if abs(np.linalg.det(M[:3,:3]))>1e-7),None)
        if q is None: continue
        fermo=all(h==ST[o][0][1] and np.abs(M-ST[o][0][2]).max()<1e-5 for f,h,M in ST[o]); sta=all(np.abs(M-ST[o][0][2]).max()<1e-5 for f,h,M in ST[o]); g,y=_poli(o,q[1]); I[o]=dict(casa=str(o.get('nome')).startswith(('casa','terra','muro','tetto','palazzo','stanza','torre')),M=q[1],g=g,y=y,cl=_cl(o),c=_col(o),fermo=fermo,sta=sta)
    od=sorted(I,key=lambda o:-I[o]['y']); 
    for i,o in enumerate(od): I[o]['i']=i

    def rett(g):
        a=g.minimum_rotated_rectangle; q=np.array(a.exterior.coords)[:4]; e1,e2=q[1]-q[0],q[2]-q[1]; l1,l2=np.hypot(*e1),np.hypot(*e2); lu,co,v=(l1,l2,e1/l1) if l1>=l2 else (l2,l1,e2/l2); return lu,co,v,q.mean(0),g.area/max(1e-9,a.area)
    PA=[]; usati=set()
    for o in od:
        q=I[o]
        if q['g'] is None or q['g'].is_empty or q['cl'] in('acqua','buio','gas','segno','carta','cemento','mattone','legno') or not q['fermo'] or len(_parti(q['g']))!=1: continue
        if any(I[p]['cl'] in('acqua','buio','gas') and I[p]['i']>q['i'] and I[p]['g'] is not None and I[p]['g'].intersection(q['g']).area>.35*q['g'].area for p in od): continue
        r=rett(q['g'])
        if r[4]>.93 and r[0]>2.2*r[1]: PA.append((o,)+r)
    TU=[]
    for i,a in enumerate(PA):
        if a[0] in usati: continue
        best=None
        for b in PA[i+1:]:
            if b[0] in usati or I[a[0]]['c']!=I[b[0]]['c'] or abs(a[2]-b[2])>.15*a[2] or abs(a[1]-b[1])>.15*a[1] or abs(a[3][0]*b[3][1]-a[3][1]*b[3][0])>.04: continue
            dd=b[4]-a[4]; lu=abs(dd@a[3]); pe=abs(dd[0]*a[3][1]-dd[1]*a[3][0])
            if lu<.1*a[1] and 1.3*a[2]<pe<16*a[2] and (best is None or pe<best[1]):
                fra_=Polygon([tuple(a[4]-a[3]*a[1]*.48),tuple(a[4]+a[3]*a[1]*.48),tuple(b[4]+a[3]*a[1]*.48),tuple(b[4]-a[3]*a[1]*.48)]).buffer(-a[2]*.55); pieno_=sum(I[p]['g'].intersection(fra_).area for p in od if p not in(a[0],b[0]) and I[p]['g'] is not None and I[p]['fermo'] and I[p]['cl'] not in('acqua','buio','gas','segno') and not I[p]['g'].buffer(.003*Wp).contains(unary_union([I[a[0]]['g'],I[b[0]]['g']])))
                nn_=np.array([-a[3][1],a[3][0]]); nn_=nn_*(1 if dd@nn_>0 else -1); la_=lambda c_,s_: Polygon([tuple(c_+s_*nn_*a[2]*.6-a[3]*a[1]*.46),tuple(c_+s_*nn_*a[2]*.6+a[3]*a[1]*.46),tuple(c_+s_*nn_*pe*.9+a[3]*a[1]*.46),tuple(c_+s_*nn_*pe*.9-a[3]*a[1]*.46)]); vu_=lambda g_: sum(I[p]['g'].intersection(g_).area for p in od if I[p]['g'] is not None and I[p]['cl'] in('acqua','buio')); de_=vu_(fra_); fu_=max(vu_(la_(a[4],-1)),vu_(la_(b[4],1)))
                if pieno_<.12*max(1e-9,fra_.area) and not fu_>1.3*de_+.10*fra_.area: best=(b,pe)
        if best:
            b,pe=best; usati|={a[0],b[0]}; c=(a[4]+b[4])/2; v=np.array(a[3]); l=(a[1]+b[1])/2; TU.append((a[0],b[0],pe/2+a[2]/2,pe/2-a[2]/2,c-v*l/2,v,l))
    def metti(o,me,ms):
        if me is None: return
        gia=len(me.materials)>1 and len(ms)>1; me.materials.clear(); [me.materials.append(m) for m in ms]
        if len(ms)>1 and not gia:
            ys=[p.center.y for p in me.polygons if p.normal.y<-.98]; y0=min(ys) if ys else 0; [setattr(p,'material_index',1) for p in me.polygons if p.normal.y<-.98 and p.center.y<y0+.004*k]
        me.transform(Matrix(I[o]['M'].tolist()).inverted()); liscio=len(me.polygons)>5; _liscia(me) if liscio else None; o.data=me; o['solido']=1
        for s in o.material_slots: s.link='DATA'
    for a,b,R,r,c,v,l in TU:
        q=I[a]; metti(a,_tubo_meta(R,r,c,v,l),[_mat3(q['cl'],q['c']),_mat3(q['cl'],q['c'],True)]); b.scale=(0,0,0) if False else b.scale; I[b]['via']=1; b['via3']=1
    vuo=lambda o: I[o]['cl'] in('acqua','buio','gas'); VUO=[o for o in od if vuo(o) and I[o]['g'] is not None and not I[o]['g'].is_empty]; PIE=[o for o in od if not vuo(o) and I[o]['cl']!='segno' and I[o]['g'] is not None and not I[o]['g'].is_empty]
    fermi_=unary_union([I[o]['g'] for o in PIE if I[o]['fermo']]) if PIE else None; dat=lambda ob: (ob.data,bpy.data.objects.remove(ob))[0]

    ASS={1:[],0:[]}
    def simm3(g,v): a,b_,c,e=g.bounds; m=(a+c)/2 if v else (b_+e)/2; q=affinity.scale(g,-1 if v else 1,1 if v else -1,origin=(m,0) if v else (0,m)); return g.intersection(q).area/max(1e-9,g.union(q).area),m
    for o in PIE:
        q=I[o]
        if not q['fermo'] or q['cl'] in('cemento','mattone','legno','carta') or q['g'].area<2e-4*Wp*Wp: continue
        q['si']={v:simm3(q['g'],v) for v in (1,0)}; [ASS[v].append(m) for v,(a,m) in q['si'].items() if a>.965]
    def tondo_(q):
        pz_=_parti(q['g']); bb=q['g'].bounds
        if q.get('casa'): return None
        if len(pz_)>1 and sum(p.area for p in pz_)<.30*(bb[2]-bb[0])*(bb[3]-bb[1]): return None
        C=[(sum(abs(m-x)<.004*Wp for x in ASS[v]),v,m) for v,(a,m) in (q.get('si') or {}).items() if a>.965]; C.sort(reverse=True); return C[0] if C and C[0][0]>=2 else None
    def semp(g):
        O=[]
        for p in _parti(g):
            if not p.interiors: O.append(p); continue
            c=Polygon(p.interiors[0]).representative_point(); a,b_,d_,e=p.bounds; O+=semp(p.difference(box(c.x-1e-5,b_-1,c.x+1e-5,e+1)))
        return O
    def girato3(g,v,ax,y):
        h=g.intersection(box(ax,-99,99,99) if v else box(-99,ax,99,99)); bm=bmesh.new(); n=0
        for p in semp(h):
            q=list(p.simplify(4e-4).exterior.coords)
            if len(q)<4: continue
            me=_giro3([(max(0.,(x-ax) if v else (z-ax)),(z if v else x)) for x,z in q],(ax,0) if v else (0,ax),(0,1) if v else (1,0),64,True); bm.from_mesh(me); n+=1
        if not n: return None
        bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary],sides=0); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('sol'); bm.to_mesh(me); bm.free(); me.transform(Matrix.Translation((0,y,0))); return me
    for o in PIE:
        g_=I[o]['g']; a,b_,c,e=g_.bounds; pz=_parti(g_)
        if len(pz)==1 and abs((c-a)-(e-b_))<.06*(c-a) and .74<Polygon(pz[0].exterior).area/max(1e-9,(c-a)*(e-b_))<.83 and (c-a)>.20*Wp: o['disco3']=1
    fatte=set(); PR={}
    for o in od:
        l=LIN.get(o.name)
        if l and l['tratti']: PR.setdefault(tuple((round(x,3),round(z,3)) for x,_,z in l['L']),[]).append(o)
    for L_ in PR.values():
        if len(L_)>1: [p.__setitem__('via3',1) for p in sorted(L_,key=lambda p: LIN[p.name]['w'])[1:]]
    FR={}
    def davanti(o,g,parte=.05):
        q=I[o]; y=-q['i']*.0011*k; z=y
        for p,(f_,gp) in FR.items():
            if I[p]['i']<q['i'] and f_<z and gp.intersection(g).area>(parte*min(gp.area,g.area) if parte<.2 else parte*g.area): z=f_
        return z-.0011*k if z<y else y
    for o in od:
        q=I[o]; g=q['g']; y=-q['i']*.0011*k; cl=q['cl']
        if o in usati or o.get('via3') or g is None or g.is_empty: continue
        if cl=='segno':
            Mi=Matrix(q['M'].tolist()); me=o.data.copy(); me.transform(Mi.inverted()@Matrix.Translation((0,-(len(od)+3)*.0011*k-.13*k-q['y'],0))@Mi); o.data=me; continue
        a,b_,c,e=g.bounds; w,h=c-a,e-b_; mi=min(w,h); m=_mat3(cl,q['c']); mt=_mat3(cl,q['c'],True) if cl not in('acqua','gas','buio') else m; pz=_parti(g); l=LIN.get(o.name)
        ce=((a+c)/2,(b_+e)/2); r=(w+h)/4; tondo=len(pz)==1 and not pz[0].interiors and abs(w-h)<.10*max(w,h) and .74<g.area/max(1e-9,w*h)<.83

        if l and not l['var'] and cl not in('buio','gas') and np.abs(np.linalg.det(q['M'][:3,:3])-1)<.05:
            C=[Vector((x,0,z)) for x,_,z in l['L']]; A_=np.array([(v.x,v.z) for v in C]); R=l['w']/2; M0=np.array(o.matrix_world)
            if l['tratti'] and (len(C)>=6 and 'moll' in str(o.get('nome')) or len(C)>=8):
                d0=A_[-1]-A_[0]; ax=np.array([1.,0.]) if abs(d0[0])>abs(d0[1]) else np.array([0.,1.]); pe=np.array([ax[1],ax[0]]); al=A_@ax; tr=A_@pe; am=(tr.max()-tr.min())/2; me_=(tr.max()+tr.min())/2; gi=(len(C)-1)/2.; N_=int(gi*26); s0=1 if tr[1]>me_ else -1; T_=np.linspace(0,1,N_+1); Pp=[Vector((*(lambda q_: (q_[0],0.,q_[1]))(ax*(al[0]+(al[-1]-al[0])*t)+pe*(me_-s0*am*math.cos(2*math.pi*gi*t))),)) for t in T_]
                for v,t in zip(Pp,T_): v.y=-am*math.sin(2*math.pi*gi*t)*.98
                metti(o,dat(tubo(Pp,R,12,m,'sol')),[m]); fatte.add(o); continue
            if cl!='acqua' or (R*2<.05*Wp and (fermi_ is None or g.intersection(fermi_).area<.3*g.area)):
                IN=[p for p in VUO if p.name in LIN and I[p]['i']>q['i'] and .25*l['w']<LIN[p.name]['w']<.97*l['w'] and I[p]['g'].intersection(g).area>.5*I[p]['g'].area and I[p]['sta']] if cl!='acqua' else []
                pw=max(.02,R*.35); sm=min(.95,R*2.4) if not l['tratti'] else .02; Lc=[(v.x,v.z) for v in C]
                if IN:
                    r_=max(LIN[p.name]['w'] for p in IN)/2; ob=mezzo_tubo('sol',Lc,R,r_,m,mt,18,pw,sm); me=dat(ob); me.transform(Matrix.Translation((0,y,0))); o['doppio']=1; metti(o,me,[m,mt] if len(me.materials)>1 else [m]); fatte.add(o)
                    for p in IN:
                        qp=I[p]; mp=_mat3(qp['cl'],qp['c']); Lp=[(x,z) for x,_,z in LIN[p.name]['L']]
                        if qp['cl']=='acqua' and p not in fatte: ob=mezzo_tubo('sol',Lp,LIN[p.name]['w']/2*.995,0,mp,mp,18,pw,sm); me=dat(ob); me.transform(Matrix.Translation((0,y-.002*k,0))); metti(p,me,[mp]); fatte.add(p)
                        elif p not in fatte: metti(p,_da_curva(qp['g'],0,0,y+.0),[_mat3('gas',(.2,.2,.2))]); fatte.add(p); p['via3']=1
                    continue
                if o in fatte: continue
                Pp=curva(C,pw,sm) if len(C)>2 and not l['tratti'] else C; ob=tubo(Pp,R,20 if R>.01*Wp else 12,m,'sol'); me=dat(ob); y1=davanti(o,g,.35); me.transform(Matrix.Translation((0,y1-R*.25,0))); metti(o,me,[m]); fatte.add(o); FR[o]=(y1-R*1.25,g); continue
        if o in fatte: continue
        if tondo and r<.10*Wp and cl in('metallo','plastica','vernice','gomma','acqua'):
            sop=[p for p in od if I[p]['i']>q['i'] and p is not o and I[p]['g'] is not None and I[p]['g'].intersection(g).area>.025*g.area and not(I[p]['cl']=='acqua' and I[p]['g'].area<.02*g.area)]; disco=cl!='acqua' and len(sop)>1 and sum(I[p]['g'].intersection(g).area for p in sop)>.12*g.area or 'mano' in str(o.get('nome')) or 'contat' in str(o.get('nome'))
            if not disco:
                me=bpy.data.meshes.new('sol'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=28 if r>.012*Wp else 12,v_segments=16 if r>.012*Wp else 8,radius=r); bm.to_mesh(me); bm.free(); me.transform(Matrix.Translation((ce[0],y-(0 if r>.02*Wp else r*.6),ce[1]))); metti(o,me,[m]); continue
            fo=min(.40*k,r*.8); sm=min(.02*k,r*.10); y1=davanti(o,g); fo+=y-y1; metti(o,_da_curva(g,fo/2-sm,sm,y1+fo/2),[m]); continue
        if cl=='gas': metti(o,_da_curva(g,0,0,y),[m]); continue
        if cl=='acqua':
            me=_da_curva(g,0,0,y)
            if me is not None and w>.045*Wp and h>.012*Wp:
                X_=[x for p in pz for x,z in p.exterior.coords if abs(z-e)<.003*Wp]
                if X_ and max(X_)-min(X_)>.55*w: bm=bmesh.new(); bm.from_mesh(me); vs=[bm.verts.new(p) for p in ((min(X_),y,e),(max(X_),y,e),(max(X_),y+.42*k,e),(min(X_),y+.42*k,e))]; bm.faces.new(vs); bm.to_mesh(me); bm.free()
            metti(o,me,[m]); continue
        if cl=='buio':
            me=_da_curva(g,0,0,(.42*k if mi>.05*Wp else .16*Wp*min(1.,mi/(.10*Wp)))+y); metti(o,me,[m]); continue
        lu,co,v,cc,pi=rett(g); lungo=pi>.93 and lu>2.4*co and co>.004*Wp and cl in('metallo','plastica') and not o.get('taglio')
        if q['fermo']:
            C=[I[p]['g'] for p in VUO if I[p]['i']>q['i'] and I[p]['g'].area>3e-5*Wp*Wp and I[p]['sta'] and I[p]['g'].intersects(g)]; cav=unary_union(C).intersection(g) if C else None
        else: cav=None
        if cav is not None and cav.area<.0002*Wp*Wp: cav=None
        if cl in('metallo','plastica','vernice','gomma') and q['fermo']:
            t=tondo_(q) if not any(p.get('disco3') and I[p]['g'].buffer(.004*Wp).contains(g) for p in PIE) else None
            if t and not(lungo and cav is None): vis=g.difference(cav.buffer(1e-4)) if cav is not None else g; me=girato3(vis,t[1],t[2],y); metti(o,me,[m,mt]); 
            if t and not(lungo and cav is None): continue
        if lungo and cav is None:
            R=co/2; s_=min(R*.22,.004*Wp); me=_giro3([(R-s_,0),(R,s_),(R,lu-s_),(R-s_,lu)],cc-np.array(v)*lu/2,v,40); y1=davanti(o,g,.35); me.transform(Matrix.Translation((0,y1,0))); metti(o,me,[m]); FR[o]=(y1-R,g); continue
        fo={'cemento':1.35,'mattone':1.35,'legno':.55,'carta':.02}.get(cl); fo=fo*k if fo else min(.75*k,max(.035*k,mi*.62)); sm=min(.010*k,fo*.25,mi*.10)
        bu=[Polygon(r_) for p in pz for r_ in p.interiors]; bu=unary_union([x for x in bu if any(I[p]['g'].intersection(x).area>.3*min(x.area,I[p]['g'].area) for p in VUO)]) if bu and q['fermo'] else None; bu=bu if bu is not None and not bu.is_empty else None
        if cav is not None or bu is not None:
            f2=max(fo,.45*k); me=_da_curva(g.difference(cav.buffer(1e-4)) if cav is not None else g,f2/2-sm,sm,y+f2/2); bk=_da_curva((g if bu is None else unary_union([g,bu])).buffer(-.002*k),.01*k,0,y+f2)
            if me is not None and bk is not None:
                bm=bmesh.new(); bm.from_mesh(me); bm.from_mesh(bk); bm.to_mesh(me); bm.free()
            metti(o,me,[m,mt]); continue
        y1=davanti(o,g)
        if y1==y and q['fermo'] or y1==y and mi<.16*Wp:
            for p in PIE:
                if I[p]['i']<q['i'] and I[p]['g'].area>6*g.area and I[p]['g'].intersection(g).area>.985*g.area and p.get('disco3'): y1=y-min(.10*k,mi*.45); break
        fo+=y-y1; metti(o,_da_curva(g,max(0,fo/2-sm),sm,y1+fo/2),[m]); FR[o]=(y1,g) if y1<y-1e-9 else (y,g)

    dx,dz=-.107*D_,.107*D_; cam.location=(cx+dx,-D_,cz+dz); cam.rotation_euler=(math.pi/2,0,0); cam.constraints.clear() if hasattr(cam,'constraints') else None; cam.data.shift_x=-dx/Wp; cam.data.shift_y=-dz/Wp; cam.data.dof.use_dof=False
    for o in list(bpy.data.objects):
        if o.type=='LIGHT': bpy.data.objects.remove(o)
        elif o.get('nome')=='muro' or o.name.startswith('retro'): o.hide_render=True
    _luci3(cx,cz,k); fm,_=mat('s3_fondo',c=(.125,.165,.19),r=.9); fo=scatola('fondo3',(cx,1.9*k,cz),(40*k,.05*k,40*k),fm); fo['nome']='muro'
    if any(o.get('via3') for o in fig):
        via=[o for o in fig if o.get('via3')]; an=d['anim']
        def anim(f,an=an): an(f); [setattr(o,'hide_render',True) for o in via]
        d['anim']=anim
    d['cycles']=True; d['camp']=max(8,d.get('camp',8)); d['ombra']=(.03,.05,.06,.03); d['anim'](0); return d
def _luci3(cx,cz,k):
    luce=.72
    def L_(n,p,dim,en,c):
        l=bpy.data.lights.new(n,'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=dim[0]*k,dim[1]*k; l.energy=en*k*k; l.color=c; o=bpy.data.objects.new(n,l); o.location=(cx+p[0]*k,p[1]*k,cz+p[2]*k); o.rotation_euler=(Vector((cx,0,cz))-o.location).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o)
    L_('grande',(-5.5,-9,7.5),(6,6),1500*luce,(1,.985,.96)); L_('riempi',(7,-8,2),(5,5),420*luce,(.95,.97,1)); L_('alto',(0,-1,9),(7,3),420*luce,(1,.98,.95))
if os.environ.get('SOLIDO'):
    _prendi0=prendi
    def prendi(nome,*a,**k): LIN.clear(); return solidifica(_prendi0(nome,*a,**k),nome)


if 'Sciame' in globals() and not getattr(Sciame,'vero',0):
    class Sciame_vero(Sciame):
        vero=1
        def __init__(s,P,L,n,r,m,d=-.02,nome='acqua',seme=3,largo=.1):
            ac=nome in('acqua','perdita','getto','goccia','acqua_in','acqua_out')
            if not ac: super().__init__(P,L,n,r,m,d,nome,seme,largo); return
            super().__init__(P,L,int(n*3.2),r*.44,m,d,nome,seme,largo*1.15); rg=np.random.default_rng(seme+50)
            for i,(o,m0,u0,dx,dy) in enumerate(s.B): k=float(rg.uniform(.45,1.35)); o['bolla']=1; s.B[i]=(o,m0,u0,dx,dy); [setattr(v,'co',(v.co.x*k,v.co.y*k,v.co.z*k)) for v in o.data.vertices]
    Sciame=Sciame_vero
    _sol0=solidifica
    def solidifica(d,nome=''):
        z=_sol0(d,nome); m=bpy.data.materials.get('bolla_v')
        if not m: m,_=mat('bolla_v',c=(.80,.90,.94),r=.06,coat=.6); b=next(q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'); b.inputs['Transmission Weight'].default_value=.62; b.inputs['IOR'].default_value=1.33
        for o in bpy.data.objects:
            if o.get('bolla') and o.type=='MESH': o.data.materials.clear(); o.data.materials.append(m)
        return z
