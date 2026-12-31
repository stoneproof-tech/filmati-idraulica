import sys; from clip import *
pulisci(); d=R['via'](); motore_clip(960,540,10); [d['anim'](i) for i in range(43)]; S=bpy.context.scene; C=S.cycles
def r(n,**k):
    for a,v in k.items(): setattr(C,a,v)
    d['anim'](43); S.render.filepath=TMP+f'vel_{n}.png'; t=time.time(); bpy.ops.render.render(write_still=True); print(n,round(time.time()-t,1),flush=True)
r('riscaldo',samples=1); r('base',samples=10); r('soglia',adaptive_threshold=.12,adaptive_min_samples=3)
for m in bpy.data.materials:
    if m.use_nodes:
        for n in m.node_tree.nodes:
            if n.type=='BSDF_PRINCIPLED': n.inputs['Subsurface Weight'].default_value=0; n.inputs['Coat Weight'].default_value=0
r('nosss'); r('noalbero',use_light_tree=False); r('rimbalzi',max_bounces=4,glossy_bounces=2,transmission_bounces=3); r('den',denoising_quality='FAST',denoising_prefilter='NONE'); r('sei',samples=6)
