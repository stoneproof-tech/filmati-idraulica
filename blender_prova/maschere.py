
import sys; from clip import *
ACQ='sale cesto straccio entra colpo colpi via svuota brocca soda altro_cesto troppo troppo_fermo libera prova_acqua riempi brocche'.split()
for nome in sys.argv[1:]:
    pulisci(); d=R[nome](); n=math.ceil(d['n']/PASSO); S=bpy.context.scene; D=OUT+nome+'/'; motore_clip(320,180,1); C=S.cycles; t=time.time(); d['anim'](0); ids=sorted({o['nome'] for o in bpy.data.objects if 'nome' in o}); json.dump({'nomi':ids,'n':n},open(D+'nomi.json','w'))
    C.samples=1; C.use_denoising=False; C.use_adaptive_sampling=False; S.view_settings.look='None'; S.view_settings.view_transform='Raw'; C.pixel_filter_type='BOX'; C.filter_width=.01; S.camera.data.dof.use_dof=False; S.render.use_border=False; S.render.dither_intensity=0
    mid=bpy.data.materials.new('id'); q=N(mid); q.n.remove(q.b); oi=q('ShaderNodeObjectInfo'); em=q('ShaderNodeEmission',{'Color':oi.outputs['Color']}); q.t.links.new(em.outputs[0],q.o.inputs[0])
    if nome in ACQ:
        ri=bpy.data.materials.new('rifr'); q=N(ri); q.n.remove(q.b); g=q('ShaderNodeBsdfRefraction',{'Color':(1,1,1,1),'Roughness':0.0,'IOR':1.333}); q.t.links.new(g.outputs[0],q.o.inputs[0]); S.world.node_tree.nodes['Background'].inputs[1].default_value=0
        for l in [o for o in bpy.data.objects if o.type=='LIGHT']: l.hide_render=True
        for o in bpy.data.objects:
            if o.type!='MESH': continue
            b=o.name.split('.')[0]
            for i in range(len(o.data.materials)): o.data.materials[i]=ri if b=='acqua' else mid
    prima={}
    for f in range(n):
        d['anim'](f*PASSO)
        if f%6: continue
        for o in bpy.data.objects: v=(ids.index(o['nome'])+1)*8/255 if 'nome' in o and o['nome'] in ids else 0; o.color=(v,v,v,1)
        via=('schiuma','schiuma_getto','bolla_aria','goccia','getto','acqua_c','acqua_b') if nome in ACQ else ('schiuma','schiuma_getto','bolla_aria','getto','getto_b')+(() if nome in('sez_cade','sez_filo','sez_piena','sez_prova') else ('acqua',)); ve=[(o,o.hide_render) for o in bpy.data.objects if o.name.split('.')[0] in via]; [setattr(o,'hide_render',True) for o,_ in ve]
        if nome not in ACQ: bpy.context.view_layer.material_override=mid
        S.render.filepath=D+f'm{f:04d}.png'; bpy.ops.render.render(write_still=True); bpy.context.view_layer.material_override=None; [setattr(o,'hide_render',h) for o,h in ve]
    print('mappe',nome,round(time.time()-t,1),'s',flush=True)
