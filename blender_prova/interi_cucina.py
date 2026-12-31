

import sys,shutil,time as _t; A=sys.argv[1:]; sys.argv=['gira.py']; g=globals(); exec(compile(open('/home/claude/corso/blender_prova/gira.py').read().split("if __name__=='__main__':")[0],'gira.py','exec'),g)
for q in ('dopo.py','vera.py','vera_sez.py','vera_ferme.py','vera_sotto.py'): exec(compile(open(QUI+q).read(),q,'exec'),g)
PV='prova' in A; A=[a for a in A if a!='prova']; NOMI=A or ['vera_unione','vera_aperta','vera_chiusa','vera_copre','vera_sez','sez_cade','sez_filo','sez_piena','sez_prova']
def telecamera_di(nome):
    pulisci()
    if nome=='vera_sez': cam_stretta()
    else: d=R[nome](); d['anim'](0)
    bpy.context.view_layer.update(); c=bpy.context.scene.camera; return [list(r) for r in c.matrix_world],c.data.lens,(c.data.dof.use_dof,c.data.dof.aperture_fstop,c.data.dof.focus_distance if c.data.dof.focus_object is None else (c.matrix_world.translation-c.data.dof.focus_object.matrix_world.translation).length),bpy.context.scene.view_settings.exposure
def stanza_intera():
    global luce_n
    l_=luce_n; luce_n=lambda: luce_studio(); S=sotto_n(); luce_n=l_
    for o in list(bpy.data.objects):
        if o.name.startswith('sopra'): o.hide_render=True
    leg=legno('piano_i','#b98d5e'); nm(scatola('piano_f',(-2.,-2.62,-.20),(19.,.10,.40),leg,.02),'piano'); nm(scatola('piano_s',(-9.3,0,-.20),(6.1,5.2,.40),leg,.02),'piano'); nm(scatola('piano_d',(5.4,0,-.20),(6.1,5.2,.40),leg,.02),'piano')
    fr,_=mat('frontale_i',c=(.66,.655,.63),r=.42); nm(scatola('fr_s',(-9.2,-2.62,-3.9),(5.12,.10,6.9),fr,.02),'mobile'); nm(scatola('fr_d',(5.42,-2.62,-3.9),(5.16,.10,6.9),fr,.02),'mobile'); fo,_=mat('fondo_s',c=(.155,.185,.215),r=.95); scatola('fondo',(-2,3.3,-3),(40,.1,24),fo)
    bpy.context.view_layer.update(); gh=[o for o in S.O['ghiera'] if abs((o.matrix_world@(sum((Vector(c) for c in o.bound_box),Vector())/8)).z+2.67)<.09 and abs(o.matrix_world.translation.x)<.5]; [setattr(o,'hide_render',True) for o in gh[1:]]
    ino=S.ino; est=rr(4.32,2.52,.20,10); A_=[np.c_[est[:,0]*(4.32+o)/4.32-1.95,est[:,1]*(2.52+o)/2.52+.27,np.full(len(est),z)] for o,z in ((-.03,PIANO),(-.012,PIANO-.004),(-.002,PIANO-.014),(.004,PIANO-.030),(.004,-.004))]; V,F=anelli(A_); oggetto('bordo',V,F,ino)['nome']='lavello'; return S
FATTE={}
for n_ in NOMI:
    D_=OUT+n_+'/'
    try: cam=telecamera_di(n_)
    except Exception as e: print('!!',n_,repr(e)[:200],flush=True); continue
    k=json.dumps([[round(x,3) for x in r] for r in cam[0]]+[cam[1]])
    if k in FATTE: shutil.copy(FATTE[k],D_+'intero.jpg') if not PV else None; print(n_,'come',FATTE[k],flush=True); continue
    if not PV and os.path.exists(D_+'intero.jpg') and _t.time()-os.path.getmtime(D_+'intero.jpg')<7200: FATTE[k]=D_+'intero.jpg'; print(n_,'già fatto',flush=True); continue
    pulisci(); stanza_intera(); S=bpy.context.scene; c=S.camera
    if c is None: camera((0,-14,0),(0,0,-2),50,22,(0,0,-3)); c=S.camera
    c.constraints.clear() if hasattr(c,'constraints') else None; c.parent=None; c.matrix_world=Matrix(cam[0]); c.data.lens=cam[1]; c.data.dof.use_dof=False; S.view_settings.exposure=cam[3]; bpy.context.view_layer.update()
    motore_clip(W,H,8); C=S.cycles; w=640 if PV else W; S.render.resolution_x,S.render.resolution_y=w,w*9//16; C.samples=8 if PV else 20; C.adaptive_threshold=.05 if PV else .03; C.denoising_quality='BALANCED' if PV else 'HIGH'; C.denoising_prefilter='ACCURATE'; S.render.use_border=False; S.render.filepath=D_+'intero.png'; t=time.time(); bpy.ops.render.render(write_still=True); z=cv2.imread(D_+'intero.png'); os.remove(D_+'intero.png')
    f='/tmp/ic_'+n_+'.jpg' if PV else D_+'intero.jpg'; cv2.imwrite(f,z,[1,95]); FATTE[k]=f; print(n_,'INTERO',round(time.time()-t),'s',flush=True)

import fcntl
if not PV:
    f='/home/claude/corso/coda/viste.json'; q=open(f+'.lucchetto','w'); fcntl.flock(q,fcntl.LOCK_EX); X=json.load(open(f)) if os.path.exists(f) else {}; X.update({n:'taglio' for n in NOMI}); json.dump(X,open(f+'_','w'),indent=0); os.replace(f+'_',f); q.close()
