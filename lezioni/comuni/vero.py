




import builtins as _bi, hashlib as _ha, fcntl as _fc
VECCHIE=set()
VERO_NO={'d12_allenta','d12_svita','d12_nuovo','d12_stringe'}
FOGLI=('ic_','ch_','tav_','o02_','o03_'); FOGLI_SI={'o02_muro'}
FOGLI_NOMI={'a02_112','a02_dico','e10_vicino','n14_registro','n16_curva','n16_euro','n16_piano','n16_scorta','o01_giro','o01_porta','o01_telefono','o04_danno','o04_fine','o04_messaggio','o04_parla','o04_spiega','o06_elenco','o06_ordine','o06_via'}
QV='/home/claude/corso/lezioni/comuni/'; TV=QV+'vero_tex/'; SPORCO=1.; MANI_V=[]; PULITE={'O05':.35,'A01':.6,'A06':.6,'A07':.6}
# ---------------------------------------------------------------- nodi in breve
_vs=lambda v: hasattr(v,'node')
def _vmix(n,k,a,b,tipo='MIX'):
    x=n('ShaderNodeMix',data_type='RGBA',blend_type=tipo)
    for i,v in ((0,k),(6,a),(7,b)):
        if _vs(v): n.t.links.new(v,x.inputs[i])
        else: x.inputs[i].default_value=(tuple(v)+(1.,))[:4] if i else v
    return x.outputs[2]
def _vmf(n,k,a,b):
    x=n('ShaderNodeMix',data_type='FLOAT')
    for i,v in ((0,k),(2,a),(3,b)): n.t.links.new(v,x.inputs[i]) if _vs(v) else setattr(x.inputs[i],'default_value',float(v))
    return x.outputs[0]
def _vm(n,op,a,b=0.): return n('ShaderNodeMath',{0:a,1:b},operation=op).outputs[0]
def _vr(n,v,a,b,A=0.,B=1.): return n('ShaderNodeMapRange',{'Value':v,'From Min':a,'From Max':b,'To Min':A,'To Max':B},interpolation_type='SMOOTHSTEP').outputs[0]
def _vsrc(n,nome): i=n.b.inputs[nome]; return i.links[0].from_socket if i.links else (tuple(i.default_value) if hasattr(i.default_value,'__len__') else float(i.default_value))
def _vimg(nome): i=bpy.data.images.load(TV+nome+'.png',check_existing=True); i.colorspace_settings.name='Non-Color'; return i
def _vtex(n,nome,co,scatola): t=n('ShaderNodeTexImage',{'Vector':co}); t.image=_vimg(nome); t.projection='BOX' if scatola else 'FLAT'; t.projection_blend=.25 if scatola else 0.; return n('ShaderNodeSeparateColor',{0:t.outputs[0]}).outputs[:3]
def _vcoord(n,cm,mondo,f=1.,sposta=(0,0,0)):
    if not mondo: return n('ShaderNodeVectorMath',{0:n('ShaderNodeVectorMath',{0:n('ShaderNodeTexCoord').outputs['Object'],1:(f/cm,)*3},operation='MULTIPLY').outputs[0],1:tuple(sposta)},operation='ADD').outputs[0]
    g=n('ShaderNodeNewGeometry'); p=n('ShaderNodeSeparateXYZ',{0:g.outputs['Position']}).outputs; q=n('ShaderNodeSeparateXYZ',{0:g.outputs['True Normal']}).outputs; l=_vm(n,'MAXIMUM',_vm(n,'SQRT',_vm(n,'ADD',_vm(n,'MULTIPLY',q[0],q[0]),_vm(n,'MULTIPLY',q[1],q[1]))),1e-4); u=_vm(n,'DIVIDE',_vm(n,'SUBTRACT',_vm(n,'MULTIPLY',p[1],q[0]),_vm(n,'MULTIPLY',p[0],q[1])),l); piano=_vm(n,'GREATER_THAN',_vm(n,'ABSOLUTE',q[2]),.7); s=10./cm
    return n('ShaderNodeCombineXYZ',{0:_vm(n,'ADD',_vm(n,'MULTIPLY',_vmf(n,piano,u,p[0]),s),sposta[0]),1:_vm(n,'ADD',_vm(n,'MULTIPLY',_vmf(n,piano,p[2],p[1]),s),sposta[1])}).outputs[0]
def _vbump(n,h,dist,forza=1.):
    v=_vsrc(n,'Normal'); b=n('ShaderNodeBump',{'Height':h,'Strength':forza,'Distance':dist}); _vs(v) and n.t.links.new(v,b.inputs['Normal']); n.su('Normal',b.outputs[0])
VANGOLI=os.environ.get('VANGOLI','1')!='0'
def _vangoli(n,cm=4.,camp=3):
    if not VANGOLI: return 0.
    a=n('ShaderNodeAmbientOcclusion',{'Distance':cm/10.}); a.samples=camp; a.only_local=False; a.inside=False; return _vr(n,a.outputs['AO'],.80,.30)
def _vbordo(n,f,g,mm=1.1,camp=3):
    if os.environ.get('SENZA_BORDI'): return None
    b=n('ShaderNodeBevel',{'Radius':mm/100.}); b.samples=camp; d=n('ShaderNodeVectorMath',{0:b.outputs[0],1:n('ShaderNodeNewGeometry').outputs['Normal']},operation='DOT_PRODUCT').outputs[1]; return _vm(n,'MULTIPLY',_vr(n,d,.992,.86),_vr(n,g,.30,.62,.40,1.))
# ---------------------------------------------------------------- che cosa è ogni materiale
_VR=(('no',('acqua','acq_','acqs','vetro','vet_','vetrin','goccia','getto','bolla','schiuma','buio','schermo','sch_','led','lcd','stampa','foglio','carta','quadrante','quad','eti','et_','targ','guant','pelle','peli','capell','melma','marcio','sbollato','muffa','lurido','macchia','pozza','taglio','tagl','riga','segno','scritt','cifra','disegno','cielo','fiamma','fumo','vapore','luce','lamp','polvere','grafite','orlo','setol','id','retro','ombra','bagnat','umido','sangue','blatta','ragnatela','erba','foglie','terra','casa_','fondale','setola','inch','sigillante')),
     ('fuga',('fuga','fug_')),('piastrella',('piastrell','gres','graniglia','mattonell','cotto','pia_','cer_b','tess')),('muro',('muro','intonaco','pittura','parete','par_','gesso','malta','cemento','cem','stucco','rasat','soffitto')),
     ('cromo',('cromo','crom','cro_','specchi')),('ottone',('ottone','ott','nichel','bronzo')),('rame',('rame','ram_')),('acciaio',('acciaio','inox','acc_','zinc','zin_','alu','ferro','ghisa','lamiera','lam','latta','piombo','stagno','molla','vite','bussola','treccia','rete','brunito','brun')),
     ('ceramica',('ceramica','cer_','cer','smalto','vaso')),('gomma',('gomma','gom','epdm','silicone','sil')),('legno',('legno','rovere','truc','manico','banco','tavolo','parquet','abete')),('plastica',('plast','pvc','pp','pe_','pe','multi','ppr','abs','nylon','laccato','bianco','grigio','nero','rosso','blu','giallo','verde','arancio','tub','cassa','leva','pom','tappo','tap','ghiera','spento','mob','anta')))
def _vtipo(m,nomi):
    if not m.use_nodes: return 'no',None
    b=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
    if b is None or not b.outputs[0].links: return 'no',None
    g=lambda k,v=0.: (lambda i: v if i is None or i.links else (i.default_value if not hasattr(i.default_value,'__len__') else tuple(i.default_value)))(b.inputs.get(k)); r=m.name.lower()
    if g('Transmission Weight')>.25 or b.inputs['Alpha'].links or g('Alpha',1.)<.97 or g('Emission Strength')>.05 and max(g('Emission Color',(0,0,0,1))[:3] or (0,))>.02: return 'no',b
    if any(x.type=='TEX_IMAGE' and x.image and ('disegn' in (x.image.filepath or '') or x.image.source=='GENERATED' or x.extension=='EXTEND') for x in m.node_tree.nodes): return 'no',b
    met=g('Metallic',0.) if not b.inputs['Metallic'].links else .5; col=g('Base Color',(.5,.5,.5,1))[:3]; ti=next((t for t,L in _VR if any(r.startswith(x) for x in L)),None)
    if ti in ('ottone','rame','cromo','acciaio') and met<.3 and not b.inputs['Metallic'].links: ti='plastica'
    if ti is None: ti=('ottone' if col[0]>col[2]*1.7 and col[1]>col[2]*1.25 else 'rame' if col[0]>col[2]*1.9 else 'cromo' if g('Roughness',.5)<.16 else 'acciaio') if met>.7 else 'plastica'
    if ti in ('plastica','no') and any(q.startswith(('muro','parete','soffitto')) for q in nomi) and ti!='no': ti='muro'
    return ti,b
_VCAL=(.80,.79,.745); _VPOL=(.42,.39,.33); _VNERO=(.045,.040,.034)
_FLISC=[1.]
_FMURO=[1.]
def _vveste(m,ti,b,f,grande,nuovo):
    if m.get('vero'): return
    m['vero']=ti; n=N(m); n.b=b; s=SPORCO*(1-.88*nuovo); c,r=_vsrc(n,'Base Color'),_vsrc(n,'Roughness'); se=(int(_ha.md5(m.name.encode()).hexdigest()[:6],16)%997)/997.; sp=(se,(se*7.3)%1,(se*3.1)%1)
    if ti=='muro':
        h,g,k=_vtex(n,'muro',_vcoord(n,120.,True,sposta=sp),False); c=_vmix(n,s,c,_vmix(n,g,(.895,.885,.865),(1.04,1.04,1.035)),'MULTIPLY'); c=_vmix(n,_vm(n,'MULTIPLY',k,.62*s),c,_VNERO); an=_vangoli(n); c=_vmix(n,_vm(n,'MULTIPLY',an,_vr(n,g,.25,.75,.62*s,.22*s)),c,(.20,.175,.135)) if _vs(an) else c; n.su('Base Color',c); n.su('Roughness',_vm(n,'MAXIMUM',r,.72)); _vbump(n,h,.20,.58*s*_FMURO[0])
    elif ti in ('piastrella','fuga'):
        K_,g,z=_vtex(n,'colate',_vcoord(n,90.,True,sposta=sp),False); a=_vr(n,g,.42,.86); K_=_vm(n,'MULTIPLY',K_,_vm(n,'LESS_THAN',_vm(n,'ABSOLUTE',n('ShaderNodeSeparateXYZ',{0:n('ShaderNodeNewGeometry').outputs['True Normal']}).outputs[2]),.7))
        if ti=='fuga': c=_vmix(n,_vm(n,'MULTIPLY',_vr(n,g,.30,.70,.35,1.),.55*s),c,(.13,.115,.09)); n.su('Base Color',c); return
        fu=_vr(n,r,.45,.75) if _vs(r) else 0.; c=_vmix(n,s,c,_vmix(n,a,(1.,1.,1.),(.87,.855,.81)),'MULTIPLY'); c=_vmix(n,_vm(n,'MULTIPLY',fu,_vr(n,g,.30,.75,.20*s,.72*s)),c,(.16,.14,.11)) if _vs(fu) else c; an=_vangoli(n,3.); c=_vmix(n,_vm(n,'MULTIPLY',an,_vr(n,g,.25,.75,.60*s,.20*s)),c,(.17,.15,.115)) if _vs(an) else c; c=_vmix(n,_vm(n,'MULTIPLY',K_,_vr(n,g,.38,.72,.03*s,.19*s)),c,_VCAL); c=_vmix(n,_vm(n,'MULTIPLY',z,.30*s),c,_VCAL); n.su('Base Color',c); n.su('Roughness',_vm(n,'ADD',_vm(n,'ADD',r,_vm(n,'MULTIPLY',K_,.40*s)),_vm(n,'ADD',_vm(n,'MULTIPLY',a,.10*s),_vm(n,'MULTIPLY',z,.35*s))))
    else:
        co=_vcoord(n,40. if grande else 26.,grande and ti!='cromo',f,sp); g,h,z=_vtex(n,'usura',co,not grande or ti=='cromo'); a=_vr(n,g,.45,.88); R=lambda *P: n.su('Roughness',_vm(n,'MINIMUM',(lambda x: [x:=_vm(n,'ADD',x,_vm(n,'MULTIPLY',v,k*s)) for v,k in P][-1])(r),1.))
        if ti=='cromo': n.su('Base Color',_vmix(n,_vm(n,'MULTIPLY',z,.34*s),_vmix(n,_vm(n,'MULTIPLY',a,.16*s),c,(.60,.60,.58)),(.74,.73,.69))); R((a,.09),(z,.45),(h,.16)); _vbump(n,h,.0015,.5*s)
        elif ti=='acciaio': K=_vmix(n,_vm(n,'MULTIPLY',a,.26*s),c,_vmix(n,1.,c,(.52,.50,.46),'MULTIPLY')); e=None if grande else _vbordo(n,f,h); n.su('Base Color',K if e is None else _vmix(n,_vm(n,'MULTIPLY',e,.62*s),K,(.62,.61,.59))); R((a,.17),(h,.12),(z,.18)); _vbump(n,h,.0011*_FLISC[0],.5*s)
        elif ti=='ottone': K=_vmix(n,_vm(n,'MULTIPLY',_vr(n,g,.36,.80),.62*s),c,_vmix(n,1.,c,(.40,.36,.30),'MULTIPLY')); e=None if grande else _vbordo(n,f,h); n.su('Base Color',K if e is None else _vmix(n,_vm(n,'MULTIPLY',e,.55*s),K,(.80,.62,.34))); R((a,.22),(h,.07),(z,.20)); _vbump(n,h,.0011,.5*s)
        elif ti=='rame': n.su('Base Color',_vmix(n,_vm(n,'MULTIPLY',_vr(n,g,.34,.78),.66*s),c,_vmix(n,1.,c,(.38,.30,.26),'MULTIPLY'))); R((a,.24),(h,.12),(z,.20)); _vbump(n,h,.002,.5*s)
        elif ti=='ceramica': n.su('Base Color',_vmix(n,_vm(n,'MULTIPLY',z,.10*s),_vmix(n,_vm(n,'MULTIPLY',a,.16*s),c,(.62,.58,.48)),_VCAL)); R((a,.07),(z,.22),(h,.10))
        elif ti=='gomma': n.su('Base Color',_vmix(n,_vm(n,'MULTIPLY',_vm(n,'MAXIMUM',_vm(n,'MULTIPLY',a,.55),z),.20*s),c,_VPOL)); R((a,.12),(z,.12))
        elif ti=='legno': n.su('Base Color',_vmix(n,_vm(n,'MULTIPLY',h,.30*s),_vmix(n,_vm(n,'MULTIPLY',a,.30*s),c,_vmix(n,1.,c,(.50,.44,.38),'MULTIPLY')),_vmix(n,1.,c,(1.6,1.55,1.45),'MULTIPLY'))); R((a,.14),(h,.22)); _vbump(n,h,-.004,.6*s)
        else: n.su('Base Color',_vmix(n,_vm(n,'MULTIPLY',z,.14*s),_vmix(n,_vm(n,'MULTIPLY',a,.075*s),c,_VPOL),_VPOL)); R((a,.14),(h,.20),(z,.18)); _vbump(n,h,-.0025,.5*s)
def _vvelo(m):
    if not m.use_nodes: return False
    for q in m.node_tree.nodes:
        if q.type=='BSDF_TRANSPARENT' and q.outputs[0].links: return True
        if q.type=='BSDF_PRINCIPLED' and (q.inputs['Alpha'].links or q.inputs['Alpha'].default_value<.97): return True
    return False
def superfici_vere(d,parla=False):
    U={}; TI={}
    for o in bpy.context.scene.objects:
        if o.type!='MESH' or str(o.get('nome','')).startswith(('mano','x_')): continue
        for sl in o.material_slots:
            if sl.material: U.setdefault(sl.material.name,[]).append(o)
    for k,O in U.items():
        m=bpy.data.materials[k]; nomi=[str(o.get('nome') or o.name).lower() for o in O]
        try:
            ti,b=_vtipo(m,nomi)
            if ti=='no': TI.setdefault('no',[]).append(k); continue
            D_=[(max(o.dimensions),sorted(o.dimensions)[1],sum(abs(x) for x in o.matrix_world.to_scale())/3) for o in O if len(o.data.vertices)]; f=float(np.median([q[2] for q in D_]))*10. if D_ else 10.; grande=bool(D_) and max(q[1] for q in D_)>6.
            nuovo=1. if 'nuov' in k.lower() or all('nuov' in x for x in nomi) else 0.; _FMURO[0]=.10 if any('soffitt' in x for x in nomi) else 1.; _FLISC[0]=.12 if any('calib' in x for x in nomi) else 1.; _vveste(m,ti,b,f,grande,nuovo); TI.setdefault(ti,[]).append(k)
        except Exception as e: print('vero, materiale',k,repr(e)[:160],flush=True)
    for o in bpy.context.scene.objects:
        try:
            if o.type=='MESH' and len(o.data.vertices) and o.material_slots and all(sl.material and _vvelo(sl.material) for sl in o.material_slots) and min(o.dimensions)<.03: o.visible_shadow=False
        except Exception: pass
    if parla: print('superfici:',' · '.join(f"{t}: {', '.join(sorted(L)[:14])}{'…' if len(L)>14 else ''}" for t,L in sorted(TI.items())),flush=True)
def chi_si_vede(S):
    cam,C,R_,U_,F_,hw=_vcam(S); dg=bpy.context.evaluated_depsgraph_get(); G={}; to=0.
    for y in np.linspace(-.85,.85,9):
        for x in np.linspace(-.9,.9,13):
            v=(F_+R_*x*hw+U_*y*hw*9/16).normalized(); ok,p,_n,_i,o,_m=S.ray_cast(dg,C,v); w=math.exp(-(x/.7)**2-(y/.8)**2); to+=w
            if ok: me=o.data; k=me.polygons[_i].material_index if o.type=='MESH' and _i<len(me.polygons) else 0; ma=o.material_slots[k].material if k<len(o.material_slots) else None; q=(str(o.get('nome') or o.name),ma.name if ma else '-'); G[q]=G.get(q,0)+w
    return {k:v/to for k,v in sorted(G.items(),key=lambda x:-x[1])}
# ---------------------------------------------------------------- la luce
def _vmisura(S,w=112,h=63,c=10):
    r=S.render; q=r.filepath,r.use_border; si=r.use_simplify,S.cycles.texture_limit_render; motore_clip(w,h,c); r.use_persistent_data=False; r.use_simplify=True; S.cycles.texture_limit_render='256'; S.cycles.seed=3; r.use_border=False; r.image_settings.file_format='HDR'; r.filepath=TMP+f'mis_{os.getpid()}.hdr'; bpy.ops.render.render(write_still=True); z=cv2.imread(r.filepath,cv2.IMREAD_ANYDEPTH|cv2.IMREAD_COLOR); os.remove(r.filepath); r.image_settings.file_format='PNG'; r.filepath,r.use_border=q; r.use_simplify,S.cycles.texture_limit_render=si; r.use_persistent_data=True; z=np.asarray(z,np.float32)[...,:3]; return z@np.array([.0722,.7152,.2126],np.float32)
def _vquanto(L):
    h,w=L.shape; Y,X=np.mgrid[0:h,0:w]; W_=np.exp(-(((X+.5)/w-.5)/.24)**2-(((Y+.5)/h-.5)/.30)**2).ravel(); i=np.argsort(L.ravel()); a=np.cumsum(W_[i]); return float(np.interp(.62*a[-1],a,L.ravel()[i]))
def _vcam(S):
    cam=S.camera; bpy.context.view_layer.update(); M=cam.matrix_world; C=M.translation.copy(); R3=M.to_3x3(); R_,U_,F_=[(R3@Vector(v)).normalized() for v in ((1,0,0),(0,1,0),(0,0,-1))]; hw=cam.data.sensor_width/2/cam.data.lens; return cam,C,R_,U_,F_,hw
def _vraggio(S,dg,a,b):
    v=b-a; l=v.length; v=v/l; p=a.copy(); fatto=0.
    for _ in range(8):
        ok,x,_n,_i,o,_m=S.ray_cast(dg,p,v,distance=max(1e-3,l-fatto-.02))
        if not ok: return None
        q=[s.material.name.lower() for s in o.material_slots if s.material] if o.type=='MESH' else []
        if o.hide_render or not o.visible_shadow or any(k.startswith(('acqua','vetro','vet','goccia','getto','chiaro')) for k in q): fatto+=(x-p).length+.004; p=x+v*.004; continue
        return x
    return None
def torcia_vera(S,D=None):
    cam,C,R_,U_,F_,hw=_vcam(S); dg=bpy.context.evaluated_depsgraph_get(); G=[]
    for y in (-.62,-.31,0,.31,.62):
        for x in (-.70,-.42,-.2,0,.2,.42,.70):
            v=(F_+R_*x*hw+U_*y*hw*9/16).normalized(); p=C.copy(); q=_vraggio(S,dg,p,p+v*400.)
            if q is not None: G.append((q,math.exp(-(x/.45)**2-(y/.5)**2),(q-C).dot(F_)))
    fd=cam.data.dof.focus_distance if cam.data.dof.use_dof and cam.data.dof.focus_object is None else 0.; me=float(np.average([g[2] for g in G],weights=[g[1] for g in G])) if G else 8.; D=D or (fd if .3*me<fd<1.6*me else me); T=C+F_*D; best=None
    for i,(a,b,c) in enumerate(((-.42,.36,.24),(-.30,.40,.10),(-.34,.24,.02),(-.20,.26,.0),(.36,.36,.20),(.0,.34,.05),(-.14,.12,-.02),(.14,.14,-.02),(0.,.05,-.01))):
        P=C+(R_*a+U_*b+F_*c)*D
        if _vraggio(S,dg,C,P) is not None: continue
        w=sum(g[1] for g in G) or 1.; ve=sum(g[1] for g in G if _vraggio(S,dg,P,g[0]+(P-g[0]).normalized()*.03) is None)/w; r0=(T-P).length; br=sum(g[1] for g in G if (g[0]-P).length<.42*r0)/w; v=ve-.9*br-.045*i
        if best is None or v>best[0]: best=(v,P,ve,br,i)
    if best is None: best=(0,C+U_*.05*D,0,0,-1)
    return best[1],T,D,best
def _vluci(S):
    L=[o for o in S.objects if o.type=='LIGHT' and not o.hide_render and o.data.energy>0 and not o.name.startswith('torcia_vera')]; m=max([o.data.energy for o in L] or [0]); return [o for o in L if o.data.type in ('AREA','SUN') or o.data.energy>.2*m]
def _vchiave(S,L0,W0_,P): return _ha.md5(repr([round(float(v),3) for v in list(np.array(S.camera.matrix_world).ravel())+[S.camera.data.lens]+[e for _,e in L0]+[e for _,e in W0_]+list(P)]).encode()).hexdigest()[:14]
def _vscritte():
    try: return json.load(open(QV+'vero_luci.json'))
    except Exception: return {}
def _vgia(S,L0,W0_):
    g=_vscritte().get('t'+_vchiave(S,L0,W0_,())); return None if g is None else (Vector(g[0]),Vector(g[1]),g[2],(0,0,g[3],0,g[4]),g[5])
def _vprima(d,S):
    return _vquanto(_vmisura(S))
def luce_vera(d,nome,parla=False,a0=None):
    S=bpy.context.scene
    if S.get('luce_vera') or S.camera is None: return
    d['anim'](0) if callable(d.get('anim')) else None; L=_vluci(S); WB=[x for x in S.world.node_tree.nodes if x.type=='BACKGROUND'] if S.world and S.world.use_nodes else []
    if not L and not WB: return
    L0=[(o,o.data.energy) for o in L]; W0_=[(x,x.inputs[1].default_value) for x in WB if not x.inputs[1].links]; gia=_vgia(S,L0,W0_); P,T,D,scelta=gia[:4] if gia else a0['posto'] if isinstance(a0,dict) else torcia_vera(S); cm=D*10.; q=max(0.,min(1.,(cm-110.)/220.)); k=.26+.22*q
    ch=_vchiave(S,L0,W0_,P)
    li=bpy.data.lights.new('torcia_vera','SPOT'); li.color=(1.,.955,.89); li.shadow_soft_size=min(.42,max(.10,.018*D)); li.spot_size=min(2.7,2*math.atan(S.camera.data.sensor_width/2/S.camera.data.lens*1.28)+.32); li.spot_blend=.75; o=bpy.data.objects.new('torcia_vera',li); S.collection.objects.link(o); o.location=P; o.rotation_euler=(T-P).to_track_quat('-Z','Y').to_euler(); S['luce_vera']=1
    G_=_vscritte()
    if gia: e=gia[4]
    elif ch in G_: e=G_[ch]
    else:
        li.energy=0.; o.hide_render=True; a0=a0['chiaro'] if isinstance(a0,dict) and a0.get('chiaro') else _vprima(d,S)
        for x,_ in L0: x.hide_render=True
        for x,_ in W0_: x.inputs[1].default_value=0.
        o.hide_render=False; e1=60.*D*D; li.energy=e1; m1=_vmisura(S); a1=_vquanto(m1); e=float(np.clip(e1*(1.18-k)*a0/max(1e-6,a1),e1*.02,e1*40)); [setattr(x,'hide_render',False) for x,_ in L0]
        try:
            f=open(QV+'vero_luci.json.l','w'); _fc.flock(f,_fc.LOCK_EX)
            G_=_vscritte(); G_[ch]=round(e,1); open(QV+'vero_luci.json.n','w').write(json.dumps(G_)); os.replace(QV+'vero_luci.json.n',QV+'vero_luci.json'); f.close()
        except Exception: pass
    if not gia:
        try:
            f=open(QV+'vero_luci.json.l','w'); _fc.flock(f,_fc.LOCK_EX); g_=_vgia(S,L0,W0_)
            if g_: P,T,D,scelta,e=g_; li.shadow_soft_size=min(.42,max(.10,.018*D)); o.location=P; o.rotation_euler=(T-P).to_track_quat('-Z','Y').to_euler(); k=.26+.22*max(0.,min(1.,(D*10.-110.)/220.))
            else: G_=_vscritte(); G_['t'+_vchiave(S,L0,W0_,())]=[[round(float(v),5) for v in P],[round(float(v),5) for v in T],round(float(D),5),round(float(scelta[2]),3),int(scelta[4]),round(float(e),1)]; open(QV+'vero_luci.json.n','w').write(json.dumps(G_)); os.replace(QV+'vero_luci.json.n',QV+'vero_luci.json')
            f.close()
        except Exception as ex: print(nome,'vero, torcia non scritta:',repr(ex)[:150],flush=True)
    li.energy=e*float(d.get('vero_luce',1.)); o.hide_render=False
    for x,v in L0: x.data.energy=v*k
    for x,v in W0_:
        n=x.id_data.nodes; w=n.new('ShaderNodeLightPath'); m_=n.new('ShaderNodeMath'); m_.operation='MAXIMUM'; g=n.new('ShaderNodeMix'); g.data_type='FLOAT'; g.inputs[2].default_value=v*k*.85; g.inputs[3].default_value=v*min(1.,k*1.9); x.id_data.links.new(w.outputs['Is Glossy Ray'],m_.inputs[0]); x.id_data.links.new(w.outputs['Is Camera Ray'],m_.inputs[1]); x.id_data.links.new(m_.outputs[0],g.inputs[0]); x.id_data.links.new(g.outputs[0],x.inputs[1])
    kt='t'+_vchiave(S,[(x,v) for x,v in L0],[(x,v) for x,v in W0_],())
    if len(_vscritte().get(kt,()))<7 and not d.get('vero_luce'):
        try:
            e_=e
            for _ in range(2):
                p99=float(np.percentile(_vmisura(S),99))
                if p99<=2.6: break
                li.energy*=max(.35,2.5/p99); e=li.energy
            f=open(QV+'vero_luci.json.l','w'); _fc.flock(f,_fc.LOCK_EX); G_=_vscritte(); G_[ch]=round(e,1)
            if kt in G_: G_[kt]=G_[kt][:5]+[round(float(e),1),1]
            if 1:
                open(QV+'vero_luci.json.n','w').write(json.dumps(G_)); os.replace(QV+'vero_luci.json.n',QV+'vero_luci.json'); f.close()
            if e!=e_: print(nome,f'vero: torcia abbassata, da {e_:.0f} a {e:.0f} (bianco bruciato)',flush=True)
        except Exception as ex: print(nome,'vero, bianchi:',repr(ex)[:150],flush=True)
    if callable(d.get('anim')):
        a0_,cam=d['anim'],S.camera; M0=np.array(cam.matrix_world); TO=np.array(Matrix.LocRotScale(o.location,o.rotation_euler.to_quaternion(),(1,1,1))); IM0=np.linalg.inv(M0); U_={x.name:v*k for x,v in L0}; mosso=[False]
        def anim(f):
            a0_(f); M=np.array(cam.matrix_basis if cam.parent is None else cam.matrix_world)
            if np.abs(M-M0).max()>1e-4 or mosso[0]: o.matrix_world=Matrix((M@IM0@TO).tolist()); mosso[0]=True
            for x,_ in L0:
                e_=x.data.energy
                if abs(e_-U_[x.name])>1e-5*max(1.,abs(U_[x.name])): U_[x.name]=e_*k; x.data.energy=e_*k
        d['anim']=anim
    if parla or os.environ.get('VERO_PARLA'): print(nome,f'torcia a {cm:.0f} cm dal pezzo, posto {scelta[4]} (vede {scelta[2]*100:.0f}%), forza {li.energy:.0f}, luce di prima al {k*100:.0f}%',flush=True)
# ---------------------------------------------------------------- l'acqua dei serbatoi (27/12, scelta dal regista): chiara, prende colore con la profondità, sposta quello che ha dietro e si specchia. Le gocce, i getti e l'acqua dentro alle valvole tagliate restano com'erano
ACQUA_LATI=os.environ.get('ACQUA_LATI','tutti')
def _macqua(nome='acqua_vera'):
    m=bpy.data.materials.get(nome)
    if m: return m
    m=bpy.data.materials.new(nome); m.use_nodes=True; t=m.node_tree; [t.nodes.remove(x) for x in list(t.nodes)]; L=t.links.new
    def n(tipo,**k):
        x=t.nodes.new('ShaderNode'+tipo)
        for i,v in k.items(): q=x.inputs[int(i[1:])] if i[0]=='_' and i[1:].isdigit() else x.inputs[i.replace('_',' ')]; L(v,q) if hasattr(v,'node') else setattr(q,'default_value',v)
        return x
    def ma(op,a,b=0.): x=n('Math',_0=a,_1=b); x.operation=op; return x.outputs[0]
    g=n('NewGeometry'); no=n('TexNoise',Vector=g.outputs['Position'],Scale=1.4,Detail=2.); bu=n('Bump',Height=no.outputs[0],Strength=.10,Distance=.02).outputs[0]
    s=n('SeparateXYZ',_0=g.outputs['True Normal']).outputs; v=ma('SUBTRACT',1.,ma('MULTIPLY',2.,g.outputs['Backfacing'])); pelo=ma('MAXIMUM',ma('GREATER_THAN',ma('MULTIPLY',s[2],v),.5),ma('LESS_THAN',ma('MULTIPLY',s[1],v),-.5))
    ri=n('BsdfRefraction',IOR=1.333,Roughness=0.).outputs[0]; gl=n('BsdfGlossy',Roughness=.03,Normal=bu).outputs[0]; fr=n('Fresnel',IOR=1.333,Normal=bu).outputs[0]; tr=n('BsdfTransparent').outputs[0]; ve=n('MixShader',_0=fr,_1=ri,_2=gl).outputs[0]; lp=n('LightPath').outputs
    if ACQUA_LATI=='bagnati': ve=n('MixShader',_0=pelo,_1=n('BsdfTransparent',Color=(.62,.84,.88,1.)).outputs[0],_2=ve).outputs[0]
    q=ma('MAXIMUM',lp['Is Shadow Ray'],lp['Is Diffuse Ray']); o=n('OutputMaterial',Surface=n('MixShader',_0=q,_1=ve,_2=tr).outputs[0],Volume=n('VolumeAbsorption',Color=(0.,.74,.86,1.),Density=.06).outputs[0]); return m
def acqua_vera(S):
    try: S.cycles.volume_biased=True
    except Exception: pass
    for o in S.objects:
        if o.type!='MESH' or not o.name.startswith(('acqua5','vasca5')): continue
        for i,m in enumerate(o.data.materials):
            if m is not None and m.name.startswith('acq5') and not m.name.startswith('acq5t'):
                o.data.materials[i]=_macqua(); V=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); q=V[:,2]<V[:,2].min()+1e-5
                if q.sum()<len(q) and not o.data.get('fondo'): V[q,2]-=.004*np.ptp(V[:,2]); o.data.vertices.foreach_set('co',V.ravel()); o.data.update(); o.data['fondo']=1
# ---------------------------------------------------------------- le mani
def _vveste_mano(n0,s):
    m,n=mat('guanto_v',r=.7); at=lambda q: n('ShaderNodeAttribute',attribute_name=q).outputs['Fac']; g=n('ShaderNodeAttribute',attribute_name='riposo_v').outputs['Vector']; ma,pa,la=at('manica_v'),at('palmo'),at('giro_v'); k=s.k/.1; no=lambda sc,de=5.,r=.6,w=0.: n('ShaderNodeTexNoise',{'Vector':g,'Scale':sc/k,'Detail':de,'Roughness':r,'W':w},noise_dimensions='4D').outputs[0]; ra=lambda v,a,b,A=0.,B=1.: n('ShaderNodeMapRange',{'Value':v,'From Min':a,'From Max':b,'To Min':A,'To Max':B}).outputs[0]
    vo=n('ShaderNodeTexVoronoi',{'Vector':g,'Scale':95./k}).outputs[0]; c1=no(9.); c2=no(70.,4.); pq=ra(_vm(n,'ADD',pa,_vm(n,'MULTIPLY',c1,.30)),.58,.66); wa=n('ShaderNodeTexWave',{'Vector':g,'Scale':17./k,'Distortion':.6,'Detail':1.},bands_direction='Z').outputs[1]
    mg=_vmix(n,ra(vo,.0,.7),(.0150,.0150,.0165),(.0055,.0055,.0062)); gm=_vmix(n,c1,(.0085,.0085,.009),(.019,.019,.020)); gu=_vmix(n,pq,mg,gm); bi=_vmix(n,no(60.,3.),(.52,.51,.49),(.80,.79,.77)); t,f,w=no(5.5,6.),n('ShaderNodeTexVoronoi',{'Vector':g,'Scale':58./k}).outputs[0],no(26.,5.)
    pe=_vmix(n,ra(t,.30,.70),(.345,.172,.110),(.480,.268,.182)); pe=_vmix(n,ra(no(2.2,3.,.5,9.),.42,.75,0,.55),pe,(.40,.158,.108)); pe=_vmix(n,ra(no(34.,4.,.6,2.),.50,.72,0,.40),pe,(.30,.130,.080)); pe=_vmix(n,ra(la,.42,.12,0,.45),pe,(.56,.335,.245))
    gs=n('ShaderNodeVectorMath',{0:n('ShaderNodeVectorMath',{0:g,1:(1.,.30,1.)},operation='MULTIPLY').outputs[0],1:n('ShaderNodeVectorMath',{0:n('ShaderNodeTexNoise',{'Vector':g,'Scale':5.5/k,'Detail':2.}).outputs[1],1:(.16*k,.05*k,.16*k)},operation='MULTIPLY').outputs[0]},operation='ADD').outputs[0]; ve=n('ShaderNodeMapRange',{'Value':n('ShaderNodeTexVoronoi',{'Vector':gs,'Scale':4.0/k},feature='DISTANCE_TO_EDGE').outputs[0],'From Min':.150,'From Max':.0},interpolation_type='SMOOTHERSTEP').outputs[0]; ve=_vm(n,'MULTIPLY',ve,n('ShaderNodeMapRange',{'Value':no(3.1,2.,.5,4.),'From Min':.42,'From Max':.66},interpolation_type='SMOOTHERSTEP').outputs[0]); pe=_vmix(n,_vm(n,'MULTIPLY',ve,.30),pe,(.235,.165,.150))
    vl=n('ShaderNodeTexVoronoi',{'Vector':g,'Scale':11./k}); le=_vm(n,'MULTIPLY',ra(vl.outputs[0],.085,.055),ra(n('ShaderNodeSeparateColor',{0:vl.outputs[1]}).outputs[0],.70,.72)); pe=_vmix(n,_vm(n,'MULTIPLY',le,.62),pe,(.16,.070,.042)); q1,q2,q3=ra(ma,.34,.36),ra(ma,.74,.76),ra(ma,1.10,1.12); tr=n('ShaderNodeTexVoronoi',{'Vector':g,'Scale':120./k}).outputs[0]; pe=_vmix(n,q3,pe,_vmix(n,ra(no(3.,6.,.65,5.),.32,.70),(.026,.034,.052),(.058,.074,.104))); n.su('Base Color',_vmix(n,q2,_vmix(n,q1,gu,bi),pe))
    n.su('Roughness',_vmf(n,q2,_vmf(n,q1,_vmf(n,pq,.93,ra(no(13.,5.,.6,5.),.35,.70,.50,.70)),.9),_vmf(n,q3,ra(no(7.,4.,.6,3.),.35,.65,.47,.62),.94))); n.su('Subsurface Weight',_vmf(n,q3,_vmf(n,q2,0.,.16),0.)); n.su('Subsurface Radius',(.10,.035,.018)); n.su('Sheen Weight',_vmf(n,q2,_vmf(n,pq,.035,0.),0.)); n.su('Specular IOR Level',_vmf(n,q3,_vmf(n,q2,_vmf(n,pq,.22,.36),.33),.18))
    hm=_vmf(n,ra(ma,.08,.16),vo,wa); hg=_vmf(n,.45,_vmf(n,.5,c1,no(27.,6.,.65,8.)),c2); hp=_vmf(n,q3,_vm(n,'ADD',_vm(n,'MULTIPLY',_vmf(n,.5,f,w),.30),_vm(n,'MULTIPLY',ve,.44)),_vm(n,'ADD',_vm(n,'MULTIPLY',tr,.50),_vm(n,'MULTIPLY',no(4.,4.,.6,7.),1.6))); b0=n('ShaderNodeBump',{'Height':_vmf(n,q2,_vmf(n,q1,_vmf(n,pq,hm,hg),wa),hp),'Strength':.55,'Distance':.0105*k}); b1=n('ShaderNodeBump',{'Height':no(3.6,4.,.55,3.),'Strength':_vmf(n,q3,_vmf(n,q2,.5,.10),.5),'Distance':.030*k,'Normal':b0.outputs[0]}); n.su('Normal',b1.outputs[0]); return m
def _vmano(Base,ns=None):
    class ManoVera(Base):
        LUN=(.6,1.7,2.9,4.05,4.20,4.72,4.86,4.92,6.4,8.6,11.6,16.,22.6,22.7,24.4,64.); GON=(1.01,.965,.985,1.03,1.115,1.115,1.05,.885,.882,.925,1.005,1.115,1.225,1.41,1.53,1.86); NP=1500
        def __init__(s,lato='right',k=.1,**q):
            s.vera=not any(x in q for x in ('colore','dorso','manica')); s.pe=None; super().__init__(lato,k,**q)
            if s.vera and s._mia():
                me=s.mo.data; n=len(s.S.V); m=len(s.orlo); s._peli(m); A=lambda nm,ti,v: me.attributes.new(nm,ti,'POINT').data.foreach_set('vector' if ti=='FLOAT_VECTOR' else 'value',np.asarray(v,np.float32).ravel()); A('manica_v','FLOAT',np.r_[np.zeros(n),np.repeat([.2]*4+[.5]*3+[1.]*6+[2.]*3,m)]); lat=np.zeros(len(me.vertices)); lat[n:]=np.tile(np.abs(s.fi)/math.pi,s.anelli); A('giro_v','FLOAT',lat); pb=getattr(s,'piega_braccio',None); s.piega_braccio=None; ManoVera.scrivi(s,{},np.diag([s.k,s.k,s.k,1.])); V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); A('riposo_v','FLOAT_VECTOR',V); s.piega_braccio=pb; MANI_V.append(s)
        def _mia(s): mm=s.mo.data.materials; return bool(len(mm)) and mm[0] is not None and mm[0].name.startswith('guanto_v')
        def _guanto(s,*a): return (bpy.data.materials.get('guanto_v') or _vveste_mano(None,s)) if s.vera else super()._guanto(*a)
        def _forma(s,q):
            b=lambda a,w: np.exp(-((((np.degrees(s.fi)-a+180)%360)-180)/w)**2); e=lambda c,w: math.exp(-((q-c)/w)**2); u=lambda a,l: (lambda x: x*x*(3-2*x))(min(1.,max(0.,(q-a)/l))); return 1+.105*e(7.4,1.5)*b(128,30)+.040*e(6.4,2.4)*(b(-12,13)+.7*b(16,12))-.030*e(6.6,2.)*b(-60,22)+.115*u(9,9)*b(-78,44)+.080*u(10,9)*b(38,42)+.050*u(11,9)*b(165,42)-.045*u(9,9)*b(118,26)+.008*np.sin(5*s.fi+q)
        def _peli(s,m):
            e=s.S.V[s.orlo]*100; e=e-e.mean(0); e[:,1]=0; e/=np.linalg.norm(e,axis=1)[:,None]; s.fi=np.arctan2(e@s.A,e@s.P); g=np.random.default_rng(12 if s.dx else 21); N_=60 if 'RIP' in os.environ else s.NP; q=g.uniform(5.05,22.3,N_*5); i=g.uniform(0,m,N_*5); f=np.interp(i,np.arange(m+1),np.unwrap(np.r_[s.fi,s.fi[0]])); a=np.degrees(np.abs((f+math.pi)%(2*math.pi)-math.pi)); d=.05+.95*np.clip((a-48)/70,0,1)**1.3; d*=.35+.65*np.clip((q-5.)/4.,0,1); ok=np.where(g.random(N_*5)<d)[0][:N_]; q,i=q[ok],i[ok]; n=len(q); s.ph=dict(q=q,i=i,l=g.uniform(.55,1.55,n),el=np.radians(g.uniform(14,40,n)),lat=g.normal(.35,.30,n),cur=g.normal(0,.28,n),r=g.uniform(.0052,.0088,n))
            nt,nn=5,3; b=(np.arange(n)*nt*nn)[:,None]; F=np.concatenate([np.c_[b+t_*nn+j_,b+t_*nn+(j_+1)%nn,b+(t_+1)*nn+(j_+1)%nn,b+(t_+1)*nn+j_] for t_ in range(nt-1) for j_ in range(nn)]); me=bpy.data.meshes.new('peli_v'); me.from_pydata([(0,0,0)]*(n*nt*nn),[],F.tolist()); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); pm=bpy.data.materials.get('peli_v') or mat('peli_v',c=(.030,.017,.010),r=.42,spec=.35)[0]; me.materials.append(pm); o=bpy.data.objects.new('peli_v',me); bpy.context.scene.collection.objects.link(o); o['nome']=s.mo.get('nome','mano'); o.parent=s.mo; s.pe=o; s.O.append(o)
        def scrivi(s,R,T):
            if not (s.vera and s.pe is not None and s._mia()): return super().scrivi(R,T)
            S=s.S; M=S.posa(R); V=S.pelle(M)*100; F=S.F; N_=np.zeros_like(V); a=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])*s.seg; [np.add.at(N_,F[:,i],a) for i in range(3)]; N_/=np.linalg.norm(N_,axis=1)[:,None]+1e-9; V=V+N_*.10; o=V[s.orlo]; c=o.mean(0); ax=np.array([0,1.,0]); d=o-c; d=d-np.outer(d@ax,ax); L=[V]; b_=getattr(s,'piega_braccio',None)
            if b_ is not None: q_=np.linalg.inv(np.array(T)[:3,:3]/s.k)@np.array(b_,float); q_/=np.linalg.norm(q_)
            p_=c.copy(); u0=0.; C_,R_=[],[]; th=np.linspace(0,2*math.pi,len(d),endpoint=False)

            an_,la_=0.,None
            if b_ is not None:
                an_=math.acos(float(np.clip(q_@ax,-1,1))); la_=q_-ax*(q_@ax); la_=la_/(np.linalg.norm(la_)+1e-9); an_=an_ if an_<1.31 else 1.31+.45*(an_-1.31); fo_=(lambda x: x*x*(3-2*x))(min(1.,max(0.,(an_-.60)/.40)))
            for q,g in zip(s.LUN,s.GON):
                h=0. if b_ is None else min(1.,max(0.,(q-1.)/9.)); v_=ax*(1-h)+(q_*h if b_ is not None else 0); v_=v_/np.linalg.norm(v_)
                if b_ is not None and fo_>0: x_=min(1.,max(0.,(q+.3)/4.35)); x_=an_*(x_-.40*math.sin(2*math.pi*x_)/(2*math.pi)); w_=ax*math.cos(x_)+la_*math.sin(x_); v_=v_*(1-fo_)+w_*fo_; v_=v_/np.linalg.norm(v_)
                p_=p_+v_*(q-u0); u0=q; on=(1+.034*np.sin(3*th+q*1.9)+.022*np.sin(5*th-q*2.7+1.)+.012*np.sin(9*th+q) if q>22.65 else s._forma(q)) if q>5 else 1+.012*np.sin(5*th+q*3); dd=d*(g*on)[:,None]; dd=dd-np.outer(dd@v_,v_); L.append(p_+dd); C_.append(p_.copy()); R_.append(dd)
            W=np.concatenate(L); W=(np.c_[W,np.ones(len(W))]@np.array(T).T)[:,:3]; s.mo.data.vertices.foreach_set('co',W.astype(np.float32).ravel()); s.mo.data.update(); s._pettina(np.array(C_),np.array(R_),np.array(T,float)); s.M=M; return M
        def _pettina(s,C,D_,Tm):
            h=s.ph; Lu=np.array(s.LUN); r=np.clip(np.searchsorted(Lu,h['q'],side='right')-1,0,len(Lu)-2); w=((h['q']-Lu[r])/(Lu[r+1]-Lu[r]))[:,None]; m=D_.shape[1]; i0=np.floor(h['i']).astype(int)%m; i1=(i0+1)%m; v=(h['i']-np.floor(h['i']))[:,None]; X=C[:,None]+D_; P0=(X[r,i0]*(1-v)+X[r,i1]*v)*(1-w)+(X[r+1,i0]*(1-v)+X[r+1,i1]*v)*w; ax=C[r+1]-C[r]; ax/=np.linalg.norm(ax,axis=1)[:,None]; tg=(X[r,i1]-X[r,i0])*(1-w)+(X[r+1,i1]-X[r+1,i0])*w; tg-=ax*(tg*ax).sum(1)[:,None]; tg/=np.linalg.norm(tg,axis=1)[:,None]; no=np.cross(tg,ax); ce=C[r]*(1-w)+C[r+1]*w; no*=np.sign((no*(P0-ce)).sum(1))[:,None]; ul=tg*np.sign((tg@s.A))[:,None]; a=-ax+ul*h['lat'][:,None]; a/=np.linalg.norm(a,axis=1)[:,None]; bi=np.cross(no,a)
            t=np.linspace(0,1,5)[None,:,None]; l,el=h['l'][:,None,None],h['el'][:,None,None]; Q=P0[:,None]-no[:,None]*.03+a[:,None]*l*np.cos(el)*t+no[:,None]*l*np.sin(el)*(t-.62*t*t)+bi[:,None]*l*h['cur'][:,None,None]*t*t; rr=(h['r'][:,None]*np.array([1.,1.,.9,.65,.25])[None])[:,:,None,None]; an=np.arange(3)*2*math.pi/3; U=bi[:,None,None]*np.cos(an)[None,None,:,None]+no[:,None,None]*np.sin(an)[None,None,:,None]; Z=(Q[:,:,None]+U*rr).reshape(-1,3); Z=(np.c_[Z,np.ones(len(Z))]@Tm.T)[:,:3]; s.pe.data.vertices.foreach_set('co',Z.astype(np.float32).ravel()); s.pe.data.update()
    ManoVera.__name__='Mano'; return ManoVera
def _vgomma(d):
    if os.environ.get('SENZA_GOMMA'): return
    import sys as _sy; '/home/claude/corso/lezioni/comuni' in _sy.path or _sy.path.append('/home/claude/corso/lezioni/comuni'); import gomma_vera; L=getattr(_bi,'MANI_TUTTE',[]); gomma_vera.metti_gomma(d,list(L)); L.clear()
def _vmani_a_posto(d):
    L=[]
    for s in MANI_V:
        try: s.mo.name,s.pe.name; L.append(s)
        except ReferenceError: pass
    MANI_V[:]=L
    if not L or not callable(d.get('anim')): return bool(L)
    a0=d['anim']
    def anim(f):
        a0(f)
        for s in L: s.pe.hide_render=bool(s.mo.hide_render or not s._mia())
    d['anim']=anim; return True
# ---------------------------------------------------------------- tutto insieme
def vero(d,nome,parla=False):
    if not isinstance(d,dict) or d.get('vero') is False or nome in VERO_NO: return d
    if (nome.startswith(FOGLI) and nome not in FOGLI_SI or nome in FOGLI_NOMI) and not d.get('vero'): return d
    S=bpy.context.scene
    if S.get('vero'): return d
    try:
        mo,st=analisi(d)
        if not d.get('cycles') and mo and set(st)<={'muro'}: return d
    except Exception: pass
    S['vero']=1; parla=parla or bool(os.environ.get('VERO_PARLA'))
    if parla:
        try: print(nome,'si vede:',' · '.join(f'{a}/{b} {v*100:.0f}%' for (a,b),v in list(chi_si_vede(S).items())[:7]),flush=True)
        except Exception as e: print('si vede:',repr(e)[:150])
    A0={}
    if d.get('vero')!='superfici' and S.camera is not None:
        try:
            d['anim'](0) if callable(d.get('anim')) else None; bpy.context.view_layer.update(); L_=[(o,o.data.energy) for o in _vluci(S)]; W_=[(x,x.inputs[1].default_value) for x in S.world.node_tree.nodes if x.type=='BACKGROUND' and not x.inputs[1].links] if S.world and S.world.node_tree else []; A0['posto']=torcia_vera(S)
            if (L_ or W_) and _vchiave(S,L_,W_,A0['posto'][0]) not in _vscritte(): A0['chiaro']=_vprima(d,S)
        except Exception as e: print(nome,'vero, misura:',repr(e)[:200],flush=True); A0={}
    for q,f in (('gomma',lambda: _vgomma(d)),('mani',lambda: _vmani_a_posto(d)),('acqua',lambda: acqua_vera(S)),('superfici',lambda: superfici_vere(d,parla)),('luce',lambda: d.get('vero')!='superfici' and luce_vera(d,nome,parla,A0 or None))):
        try: f()
        except Exception as e: import traceback; print(nome,'vero,',q,'non riuscito:',traceback.format_exc()[-600:],flush=True)
    return d
def vero_acceso(lez): return (lez not in VECCHIE or os.environ.get('VERO')=='2') and not os.environ.get('SENZA_VERO')
def prepara_vero(lez): globals().__setitem__('SPORCO',PULITE.get(lez,1.)); setattr(_bi,'VESTI_MANO',_vmano if vero_acceso(lez) else None)
_DENTRO=[0]
def avvolgi_vero(R,lez):
    if not vero_acceso(lez): return
    for k,f in list(R.items()):
        if getattr(f,'vera',0): continue
        def g_(f=f,k=k):
            if _DENTRO[0]: return f()
            _DENTRO[0]=1; S=bpy.context.scene; S['tagliato']=0
            try: d=f()
            finally: _DENTRO[0]=0

            if bpy.context.scene.get('tagliato') and isinstance(d,dict) and not d.get('vero'): d['vero']='superfici'
            return vero(d,k)
        g_.avvolta=1; g_.vera=1; g_.__wrapped__=f; R[k]=g_
