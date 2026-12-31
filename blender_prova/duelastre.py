


def _dl_scatta(S,w,h,camp,soglia,file,forte=True,bit='16'):
    C=S.cycles; r=S.render; r.use_border=False; r.use_crop_to_border=False; r.resolution_x,r.resolution_y=w,h; C.samples=camp; C.adaptive_threshold=soglia; C.denoising_quality,C.denoising_prefilter=('HIGH','ACCURATE') if forte else ('BALANCED','ACCURATE'); im=r.image_settings; q=im.color_depth; im.color_depth=bit; r.filepath=file; bpy.ops.render.render(write_still=True); im.color_depth=q; a=cv2.imread(file,cv2.IMREAD_UNCHANGED); a=a[...,:3]; return a.astype(np.float32)/257. if a.dtype==np.uint16 else a.astype(np.float32)
def _lucide_ferme(s,muta):
    dg=bpy.context.evaluated_depsgraph_get(); zb,ib,pb=s.zb,s.ib,s.pb; s.zb=np.full((H,W),1e4,np.float32); s.ib=np.zeros((H,W),np.uint16); s.pb=np.zeros((H,W,3),np.float32); n=0
    for o in list(bpy.data.objects):
        if o.type in TIPI_R and o.name not in muta and not o.hide_render and getattr(o,'visible_camera',True) and not o.name.startswith('__telo') and (_lucido(o) or _si_vede_dentro(o)): s._passa(s._rete(o,dg),s.PM@np.array(o.matrix_world),1); n+=1
    L=(s.ib>0)&(s.zb<=s.zf+1e-4); s.zb,s.ib,s.pb=zb,ib,pb; return L,n
def due_lastre(d,S,s,file):
    t=time.time(); muta=set(s.mossi)|set(s.forma)|set(s.nati); to=S.objects['torcia_vera']; d['anim'](0); nas=[o for o in bpy.data.objects if o.name in muta and not o.hide_render]
    for o in nas: o.hide_render=True
    try:
        s.SU=_dl_scatta(S,W,H,20,.03,file); e=to.data.energy; to.data.energy=0.
        try: s.GIU=_dl_scatta(S,W,H,20,.03,file)
        finally: to.data.energy=e
        s.OM0=s.to.vede(np.where(s.zf<900,s.zf,1e4).astype(np.float32),[]); s.LUCI,n=_lucide_ferme(s,muta)
    finally:
        for o in nas: o.hide_render=False
    print('due lastre in',round(time.time()-t),'s; pezzi fermi lucidi',n,'· parte di quadro',round(float(s.LUCI.mean()),3),flush=True)
def fermo_vero(s,f):
    k=np.where(s.OM0>.03,np.clip(s.OM[f]/np.maximum(s.OM0,.03),0,1),1.)[...,None]; a=_li(s.GIU); return _sr(a+(_li(s.SU)-a)*k)
