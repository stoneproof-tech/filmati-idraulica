
import sys; A=sys.argv[1:]; sys.argv=['gira.py']; g=globals(); exec(compile(open('/home/claude/corso/blender_prova/gira.py').read().split("if __name__=='__main__':")[0],'gira.py','exec'),g)
for q in ('dopo.py','vera.py','vera_sez.py','vera_ferme.py'): exec(compile(open(QUI+q).read(),q,'exec'),g)
exec(open(QUI+'cerchi.py').read().split("ACQUA=None\n")[0].split('import world_to_camera_view as wcv\n')[1],g); ACQUA=None
def proietta(P): S=bpy.context.scene; bpy.context.view_layer.update(); C=S.camera.matrix_world.translation; Q=[wcv(S,S.camera,appare(p,C,ACQUA)) for p in P]; return [q.x for q in Q],[1-q.y for q in Q]
def ell(P,m=1.12,mx=.008,my=.014): x,y=proietta(P); return [round((min(x)+max(x))/2,4),round((min(y)+max(y))/2,4),round((max(x)-min(x))/2*m+mx,4),round((max(y)-min(y))/2*m+my,4)]
cer=lambda r,z,x=0,y=0:[(x+r*math.cos(a),y+r*math.sin(a),z) for a in np.linspace(0,6.28,40)]
CN=cer(.665,APP_Z+.05)+cer(.45,APP_Z+.36)+cer(.2,APP_Z+.83); DALL='alto'
CERCHI={'vera_entra':{'bolle':[(-.72,-.15,LIV),(.02,-.15,LIV),(-.34,.30,LIV),(-.34,-.52,LIV)],'ventosa_giu':CN},'vera_colpo':{'bordo':cer(.69,APP_Z+.02),'ventosa':CN+cer(.13,APP_Z+3.5)},'vera_colpi':{},'vera_via':{'ventosa':CN+cer(.13,APP_Z+3.5)},'vera_soda':{'ventosa':CN},'vera_copre':{'due_dita':[(.32,0,LIV),(.32,0,APP_Z+.435)]},'vera_sez':{'tubo_dx':[(-.28,0,-3.1),(.28,0,-3.1),(0,0,-2.45),(0,0,-3.75)]},'vera_unione':{'giunto':[(-.55,0,-3.02),(.35,0,-3.02),(-.1,0,-2.62),(-.1,0,-3.42)]},'vera_aperta':{'spruzzo':[(-4.35,0,-.8),(-3.45,0,-.8),(-3.9,0,-.05),(-3.9,0,-1.05)]},'vera_chiusa':{}}
ACQ={'vera_entra':{10:(0,-3.9),44:(0,-3.9),73:(0,-3.9)},'vera_colpo':{0:(0,-3.9),30:(0,-3.9),60:(0,-3.9)},'vera_colpi':{0:(0,-3.9)},'vera_via':{0:(0,-3.9),99:(-3.9,)},'vera_soda':{0:(0,-3.9)},'vera_unione':{49:None},'vera_aperta':{0:None,5:None},'vera_chiusa':{0:None},'vera_copre':{33:None},'vera_sez':{0:None,63:None}}
def leggi_j(q): return json.load(open(q)) if os.path.exists(q) else {}
for nome in A:
    pulisci(); d=R[nome](); n=math.ceil(d['n']/PASSO); S=bpy.context.scene; D=OUT+nome+'/'; os.makedirs(D,exist_ok=True); motore_clip(320,180,1); C=S.cycles; t=time.time(); d['anim'](0); sotto_=nome in('vera_borsa','vera_due') ; tagl=nome in('vera_sez','vera_copre','vera_unione','vera_aperta','vera_chiusa'); alto=not(sotto_ or tagl); ids=sorted({o['nome'] for o in bpy.data.objects if 'nome' in o})
    O=leggi_j('/home/claude/corso/ventosa/cerchi.json'); ACQUA=LIV if alto else None
    for k,P in CERCHI.get(nome,{}).items(): s_=k in('due_dita','bordo'); O[f'{nome}|{k}']=ell(P,1.0 if s_ else 1.12,.0 if k=='due_dita' else .008,.0 if k=='due_dita' else .014)
    json.dump(O,open('/home/claude/corso/ventosa/cerchi.json','w'),indent=0); E=leggi_j('/home/claude/corso/ventosa/acqua.json')
    for i,cx in ACQ.get(nome,{}).items():
        Q_=[[(x-1.9,0,LIV),(x+1.9,0,LIV),(x+1.9,0,-2.3),(x-1.9,0,-2.3)] for x in (0,-3.9)] if cx is None else [[(x_+x,y,LIV) for x,y in rr(1.52,1.80,.6)][::2] for x_ in cx]; E[f'{nome}{i}']=[[[round(q.x,3),round(1-q.y,3)] for q in W_c] for W_c in ([wcv(S,S.camera,Vector(p)) for p in P] for P in Q_) if all(q.z>0 for q in W_c)]
    json.dump(E,open('/home/claude/corso/ventosa/acqua.json','w'),separators=(',',':'))
    json.dump({'nomi':ids,'n':n},open(D+'nomi.json','w')); C.samples=1; C.use_denoising=False; C.use_adaptive_sampling=False; S.view_settings.look='None'; S.view_settings.view_transform='Raw'; C.pixel_filter_type='BOX'; C.filter_width=.01; S.camera.data.dof.use_dof=False; S.render.use_border=False; S.render.dither_intensity=0
    mid=bpy.data.materials.new('id'); q=N(mid); q.n.remove(q.b); oi=q('ShaderNodeObjectInfo'); em=q('ShaderNodeEmission',{'Color':oi.outputs['Color']}); q.t.links.new(em.outputs[0],q.o.inputs[0])
    if alto:
        ri=bpy.data.materials.new('rifr'); q=N(ri); q.n.remove(q.b); gl=q('ShaderNodeBsdfRefraction',{'Color':(1,1,1,1),'Roughness':0.0,'IOR':1.333}); q.t.links.new(gl.outputs[0],q.o.inputs[0]); S.world.node_tree.nodes['Background'].inputs[1].default_value=0
        for l in [o for o in bpy.data.objects if o.type=='LIGHT']: l.hide_render=True
        for o in bpy.data.objects:
            if o.type!='MESH': continue
            for i in range(len(o.data.materials)): o.data.materials[i]=ri if o.name.split('.')[0] in('acqua','acqua_v') else mid
    via=('schiuma','schiuma_getto','bolla_aria','goccia','getto','gocce_p','particella','briciola_s') if alto else ('acqua','acqua_v','acqua_t','acqua_i','particella','goccia','briciola_s','schiuma','bolla_aria')
    for f in range(0,n,6):
        d['anim'](f*PASSO)
        for o in bpy.data.objects: v=(ids.index(o['nome'])+1)*8/255 if 'nome' in o and o['nome'] in ids else 0; o.color=(v,v,v,1)
        ve=[(o,o.hide_render) for o in bpy.data.objects if o.name.split('.')[0] in via]; [setattr(o,'hide_render',True) for o,_ in ve]
        if not alto: bpy.context.view_layer.material_override=mid
        S.render.filepath=D+f'm{f:04d}.png'; bpy.ops.render.render(write_still=True); bpy.context.view_layer.material_override=None; [setattr(o,'hide_render',h) for o,h in ve]
    print('mappe',nome,len(ids),'oggetti',round(time.time()-t,1),'s',flush=True)
