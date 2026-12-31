
import shutil
pulisci(); d=R['f01_come'](); S=bpy.context.scene; motore_clip(W,H,10); C=S.cycles; d['anim'](0); C.samples=44; C.adaptive_threshold=.03; C.denoising_quality='HIGH'; S.render.resolution_x,S.render.resolution_y=W,H; S.render.use_border=False; q=TMP+'intero_lato.png'; S.render.filepath=q; bpy.ops.render.render(write_still=True); z=cv2.imread(q)
for n_ in ('f01_come','f01_perde'):
    if os.path.isdir(OUT+n_): cv2.imwrite(OUT+n_+'/intero.jpg',z,[1,95])
cv2.imwrite('/tmp/intero_lato.jpg',z,[1,92]); print('INTERO lato fatto',flush=True)
