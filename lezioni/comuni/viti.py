




def dente(u):
    u=u%1.; return 0. if u<.22 else (u-.22)/.28 if u<.50 else 1. if u<.72 else 1-(u-.72)/.28
def fila(y0,y1,r,passo,per=8):
    n=max(2,int(abs(y1-y0)/passo*per)); return [(r,y0+(y1-y0)*i/n,'f') for i in range(n+1)]
def vite_s(nome,P,m,filo,n=96,liscio=True):
    q=len(P); V=[]; Y=[p[1] for p in P if len(p)>2]; a_,b_=min(Y),max(Y); pa,al,de,fs=filo['passo'],filo['alto'],filo.get('dentro',False),filo.get('fase',0.); sf=filo.get('sfuma',.5*pa)
    for i in range(n):
        t=2*math.pi*i/n
        for p in P:
            r,y=p[0],p[1]
            if len(p)>2: k=min(1.,(y-a_)/sf+.0001,(b_-y)/sf+.0001) if sf else 1.; d=1-(1-dente(y/pa-i/n+fs))*max(0.,k); r=r+al*d if de else r-al*d
            V.append(tuple(v3(r*math.cos(t),y,-r*math.sin(t))))
    F=[(i*q+j,i*q+(j+1)%q,((i+1)%n)*q+(j+1)%q,((i+1)%n)*q+j) for i in range(n) for j in range(q)]; o=oggetto(nome,V,F,m,liscio); o['nome']=nome; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); [setattr(e,'smooth',e.calc_face_angle(0)<.6) for e in bm.edges]; bm.to_mesh(o.data); bm.free(); return o
def unisci(o,*Q):
    bpy.context.view_layer.update(); bm=bmesh.new(); bm.from_mesh(o.data); mi=o.matrix_world.inverted()
    for q in Q: me=q.data.copy(); me.transform(mi@q.matrix_world); bm.from_mesh(me); bpy.data.meshes.remove(me)
    bm.to_mesh(o.data); bm.free(); [bpy.data.objects.remove(q) for q in Q]; return o
def scava_m(o,taglia):
    for t in taglia: q=o.modifiers.new('b','BOOLEAN'); q.operation='DIFFERENCE'; q.object=t; q.solver='MANIFOLD'; t.hide_render=True
    bpy.context.view_layer.update(); d=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(d)); assert len(me.polygons)>5,('taglio vuoto',o.name); o.modifiers.clear(); o.data=me; [bpy.data.objects.remove(t) for t in taglia]
    bm=bmesh.new(); bm.from_mesh(o.data); [setattr(e,'smooth',len(e.link_faces)==2 and e.calc_face_angle(0)<.6) for e in bm.edges]; [setattr(f,'smooth',True) for f in bm.faces]; bm.to_mesh(o.data); bm.free(); return o
