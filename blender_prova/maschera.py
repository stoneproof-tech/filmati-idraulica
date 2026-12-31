
def materiale_id():
    mid=bpy.data.materials.get('id_clic')
    if mid: return mid
    mid=bpy.data.materials.new('id_clic'); q=N(mid); q.n.remove(q.b); L=q.t.links; oi=q('ShaderNodeObjectInfo'); em=q('ShaderNodeEmission',{'Color':oi.outputs['Color']}); g=q('ShaderNodeNewGeometry'); p=q('ShaderNodeAttribute'); p.attribute_type='OBJECT'; p.attribute_name='taglio_p'; n=q('ShaderNodeAttribute'); n.attribute_type='OBJECT'; n.attribute_name='taglio_n'
    d=q('ShaderNodeVectorMath',{0:g.outputs['Position'],1:p.outputs['Vector']},operation='SUBTRACT'); e=q('ShaderNodeVectorMath',{0:d.outputs[0],1:n.outputs['Vector']},operation='DOT_PRODUCT'); c=q('ShaderNodeMath',{0:e.outputs['Value'],1:1e-5},operation='GREATER_THAN'); tr=q('ShaderNodeBsdfTransparent'); mx=q('ShaderNodeMixShader',{0:c.outputs[0]}); L.new(em.outputs[0],mx.inputs[1]); L.new(tr.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],q.o.inputs[0]); return mid
def maschera_di(ids,D,f,via=('schiuma','schiuma_getto','bolla_aria','getto','getto_b','goccia')):
    S=bpy.context.scene; C=S.cycles; r=S.render; vl=bpy.context.view_layer; mid=materiale_id(); ve=[(o,o.hide_render) for o in bpy.data.objects if o.name.split('.')[0] in via]; [setattr(o,'hide_render',True) for o,_ in ve]; st=(r.resolution_x,r.resolution_y,r.use_border,C.samples,C.use_denoising,C.pixel_filter_type,C.filter_width,S.camera.data.dof.use_dof,S.view_settings.view_transform,S.view_settings.look,S.view_settings.exposure)
    for o in bpy.data.objects: v=ids.index(o['nome'])+1 if o.get('nome') in ids else 0; o.color=(v%32*8/255,v//32*8/255,0,1)
    r.resolution_x,r.resolution_y=320,180; r.use_border=False; C.samples=1; C.use_denoising=False; S.view_settings.look='None'; S.view_settings.view_transform='Raw'; S.view_settings.exposure=0; r.dither_intensity=0; C.pixel_filter_type='BOX'; C.filter_width=.01; S.camera.data.dof.use_dof=False; vl.material_override=mid; r.filepath=D+'id.png'
    from mathutils.geometry import tessellate_polygon; TMP_=[]; FA_=[]
    for n_,F_ in list(globals().get('FACCE',{}).items()):
        o=bpy.data.objects.get(n_)
        if o is None or o is not F_.o or o.hide_render: continue
        FA_.append(o); o.hide_render=True; co,_=cv2.findContours((F_.M>.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
        for c in co:
            c=cv2.approxPolyDP(c,1.2,True)[:,0,:].astype(float)
            if len(c)<3 or cv2.contourArea(c.astype(np.float32))<12: continue
            V=[tuple(F_.P(F_.u0+(x+.5)*F_.r,F_.v0+(y+.5)*F_.r,-.02)) for x,y in c]; T=tessellate_polygon([[Vector((x,y,0)) for x,y in c]]); q_=oggetto('acqua_mappa',V,[tuple(t) for t in T],None,False); q_['nome']=o['nome']; q_.color=o.color; TMP_.append(q_)
    for n_,M_ in list(globals().get('MURIT',{}).items()):
        o=bpy.data.objects.get(n_)
        if o is None or o is not getattr(M_,'o',None) or o.hide_render: continue
        FA_.append(o); o.hide_render=True; al=M_.A[...,3]>.5; lab=np.where(al,1,0).astype(np.uint8); nn=[o['nome']]
        for u0,u1,v0,v1,z_ in getattr(M_,'Z',[]): a_,b_,e_,f_=M_._k(u0,u1,v0,v1); nn.append(z_); q_=lab[e_:f_,a_:b_]; q_[q_>0]=len(nn)
        for i_,z_ in enumerate(nn,1):
            if z_ not in ids: continue
            v=ids.index(z_)+1; co,hi=cv2.findContours((lab==i_).astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_SIMPLE)
            for k_,c in enumerate(co):
                if hi[0][k_][3]>=0: continue
                L_=[c]; j_=hi[0][k_][2]
                while j_>=0: L_.append(co[j_]); j_=hi[0][j_][0]
                L_=[cv2.approxPolyDP(x,1.,True)[:,0,:].astype(float) for x in L_]; L_=[x for x in L_ if len(x)>=3 and cv2.contourArea(x.astype(np.float32))>=10]
                if not L_: continue
                V=[tuple(M_.P(M_.u0+(x+.5)*M_.r,M_.v0+(y+.5)*M_.r,M_.d+.02)) for q in L_ for x,y in q]; T=tessellate_polygon([[Vector((x,y,0)) for x,y in q] for q in L_]); q_=oggetto('muro_mappa',V,[tuple(t) for t in T],None,False); q_['nome']=z_; q_.color=(v%32*8/255,v//32*8/255,0,1); TMP_.append(q_)
    mondo_=S.world; S.world=None
    def scatto(): bpy.ops.render.render(write_still=True); zz=cv2.imread(D+'id.png').astype(np.float32); return (np.round(zz[...,2]/8)+32*np.round(zz[...,1]/8)).astype(np.uint8)
    A=scatto(); aq=[i+1 for i,n in enumerate(ids) if n.startswith('acqua')]; q=np.isin(A,aq)
    if q.any():
        ac=[(o,o.hide_render) for o in bpy.data.objects if str(o.get('nome')).startswith('acqua') and not o.hide_render]; [setattr(o,'hide_render',True) for o,_ in ac]; B=scatto(); [setattr(o,'hide_render',h) for o,h in ac]; area={v:float((B==v).mean()) for v in np.unique(B[q])}
        for v,a in area.items():
            if v and a<.10 and float((q&(B==v)).sum())/max(1,int((B==v).sum()))>.6: A[q&(B==v)]=v
    [setattr(o,'hide_render',False) for o in FA_]; [bpy.data.meshes.remove(q_.data) for q_ in TMP_]
    S.world=mondo_
    vl.material_override=None; r.resolution_x,r.resolution_y,r.use_border,C.samples,C.use_denoising,C.pixel_filter_type,C.filter_width,S.camera.data.dof.use_dof,S.view_settings.view_transform,S.view_settings.look,S.view_settings.exposure=st; r.dither_intensity=1; [setattr(o,'hide_render',h) for o,h in ve]; cv2.imwrite(D+f'm{f:04d}.png',A); return A

_mas0=maschera_di
def maschera_di(*a,**k):
    Z=[o for o in bpy.data.objects if o.get('zona')]; [setattr(o,'hide_render',False) for o in Z]
    try: return _mas0(*a,**k)
    finally: [setattr(o,'hide_render',True) for o in Z]
