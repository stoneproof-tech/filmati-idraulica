
exec(open('/home/claude/corso/blender_prova/gesti.py').read().split('SOLO_=')[0].split('import runpy')[0]); 
_t=open('/home/claude/corso/blender_prova/gesti.py').read(); _i=_t.index('FLUIDI='); _j=_t.index('SOLO_='); exec(compile(_t[_i:_j],'gesti.py','exec'),globals())
for q in os.environ['DOVE'].split('+'):
    im,k,fs=q.split(':'); pulisci(); d=prendi(im); S=bpy.context.scene; motore_clip(480,270,4); cam=S.camera; tx=cam.data.sensor_width/2/cam.data.lens; ty=tx*9/16
    for i in [int(x) for x in fs.split(',')]:
        d['anim'](i*PASSO); bpy.context.view_layer.update(); ci=cam.matrix_world.inverted(); b=[9,9,-9,-9]; fm=0
        for o in S.objects:
            if o.type!='MESH' or o.hide_render or nm_GS(o).replace('a.','').split('#')[0]!=k: continue
            r=punti_GS(o,ci,tx,ty)
            if r and r[0]>0: fm=max(fm,r[0]); b=[min(b[0],r[1][0]),min(b[1],r[1][1]),max(b[2],r[1][2]),max(b[3],r[1][3])]
        print('RIQ',im,k,i,'non si vede' if fm<=0 else '(%.2f,%.2f,%.2f,%.2f) dentro %.0f%%'%((b[0]+1)/2,1-(b[3]+1)/2,(b[2]+1)/2,1-(b[1]+1)/2,fm*100),flush=True)
