import ctypes
try: _RAST=ctypes.CDLL('/home/claude/corso/blender_prova/c/rast.so').rast; _RAST.restype=None
except Exception: _RAST=None



SOG_F,SOG_M,AREA_B,AREA_H=17.,38.,.0004,.0003
TIPI_R=('MESH','CURVE','FONT','SURFACE')
def _stato(O=None):
    bpy.context.view_layer.update(); r={}
    for o in bpy.data.objects:
        if o.type not in TIPI_R or o.name.startswith('__telo'): continue
        me=o.data; V=0
        if o.type=='MESH': a=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',a); V=(len(a),float(np.dot(a[::7],np.arange(1,len(a[::7])+1,dtype=np.float32)%97.)) if len(a) else 0.)
        r[o.name]=(np.array(o.matrix_world),not o.hide_render,V if V else me.name)
    return r
def _forma(a,b): return a==b if isinstance(a,str) or isinstance(b,str) else a[0]==b[0] and abs(a[1]-b[1])<=2e-4*(1+abs(a[1]))
def _uguali(a,b): return a.keys()==b.keys() and all(a[k][1]==b[k][1] and (not a[k][1] or (_forma(a[k][2],b[k][2]) and np.abs(a[k][0]-b[k][0]).max()<1e-4)) for k in a)
def _si_vede_dentro(o):
    for q in o.material_slots:
        m=q.material
        if m is None or m.node_tree is None: continue
        for n in m.node_tree.nodes:
            if n.type in('BSDF_GLASS','BSDF_REFRACTION','BSDF_TRANSPARENT'): return True
            if n.type=='BSDF_PRINCIPLED':
                for k,v0 in (('Transmission Weight',.05),('Alpha',None)):
                    i=n.inputs.get(k)
                    if i is None: continue
                    if i.is_linked or (i.default_value>v0 if v0 is not None else i.default_value<.98): return True
    return False
def _riempi_dif(D,V):
    h,w=D.shape[:2]; a,b=w//4,h//4; v=cv2.resize(V.astype(np.float32),(a,b),interpolation=cv2.INTER_AREA); d=cv2.resize(D*V[...,None],(a,b),interpolation=cv2.INTER_AREA); ok=v>.5; d=d/np.maximum(v,1e-3)[...,None]*ok[...,None]; o=None
    for s in (2.,5.,12.,30.):
        n=cv2.GaussianBlur(ok.astype(np.float32),(0,0),s); m=cv2.GaussianBlur(d,(0,0),s)/np.maximum(n,1e-4)[...,None]; o=m if o is None else np.where((n0>.06)[...,None],o,m); n0=n if s==2. else np.maximum(n0,n)
    o=np.where(ok[...,None],d,o)
    for _ in range(50): o=np.where(ok[...,None],d,cv2.blur(o,(3,3)))
    return cv2.resize(o,(w,h),interpolation=cv2.INTER_LINEAR)
class Ricalco:
    def __init__(s,d,n,D,mob,solo=None):
        bpy.context.view_layer.update(); S=s.S=bpy.context.scene; s.d,s.n,s.D,s.mob=d,n,D,mob; s.O=None; s.ST={}; s.RQ={}; FR=sorted(set(solo)|{0}) if solo is not None else list(range(n)); cam=S.camera; c0=np.array(cam.matrix_world); luci=[o for o in bpy.data.objects if o.type=='LIGHT']; l0=[(np.array(o.matrix_world),o.data.energy,o.hide_render) for o in luci]; s.ok=False
        for f in FR:
            d['anim'](f*PASSO); L=mob(f*PASSO) if callable(mob) else mob; s.ST[f]=_stato(s.O); s.RQ[f]=riquadro(S,L,d.get('mar',.03),d.get('ombra',(0,0,0,0))) if L else [d['bordo'][i] for i in range(4)] if d.get('bordo') else None
            if np.abs(np.array(cam.matrix_world)-c0).max()>1e-5: s.no='la telecamera si muove'; return
            if any(np.abs(np.array(o.matrix_world)-m).max()>1e-5 or abs(o.data.energy-e)>1e-6 or o.hide_render!=h for o,(m,e,h) in zip(luci,l0)): s.no='le luci cambiano'; return
        SV=list(s.ST.values()); A=s.ST[0]; tt=set().union(*SV); SE=[k for k in A if all(k in q for q in SV)]; s.nati=sorted(tt-set(SE)); s.mossi=[k for k in SE if any(q[k][1]!=A[k][1] or np.abs(q[k][0]-A[k][0]).max()>1e-5 for q in SV)]; s.forma=[k for k in SE if any(not _forma(q[k][2],A[k][2]) for q in SV)]
        if len(s.mossi)>500: s.no='troppi pezzi'; return
        for k in s.mossi:
            if k in bpy.data.objects and max(abs(v) for c in bpy.data.objects[k].bound_box for v in c)>127: s.no='pezzo troppo grande '+k; return
        for f in {FR[0],FR[len(FR)//2],FR[-1]}:
            d['anim'](f*PASSO)
            if not _uguali(_stato(s.O),s.ST[f]): s.no='la scena non torna uguale'; return
        q=lambda k,f: s.ST[f][k][1]
        s.i={k:i+1 for i,k in enumerate(s.mossi)}
        cd=cam.data; fx=cd.lens/cd.sensor_width; Mi=np.linalg.inv(c0); s.k=fx; P=np.array([[W*fx,0,-W*.5,0],[0,-W*fx,-H*.5,0],[0,0,-1,0]]); s.MP=np.zeros((n,len(s.mossi)+1,3,4)); s.sc=np.ones(len(s.mossi)+1); s.vis=np.zeros((n,len(s.mossi)+1),bool)
        for k,i in s.i.items():
            for f in FR: s.MP[f,i]=P@Mi@s.ST[f][k][0]; s.vis[f,i]=q(k,f)
            s.sc[i]=max(1e-6,abs(np.linalg.det(s.ST[0][k][0][:3,:3]))**(1/3))
        m=bpy.data.materials.new('ricalco'); t=m.node_tree; [t.nodes.remove(x) for x in list(t.nodes)]; nn=lambda tp,**k:(lambda x:([setattr(x,a,b) for a,b in k.items()],x)[1])(t.nodes.new(tp)); L=t.links.new
        def M(op,a,b): x=nn('ShaderNodeMath',operation=op); [L(v,x.inputs[j]) if hasattr(v,'node') else setattr(x.inputs[j],'default_value',v) for j,v in enumerate((a,b))]; return x.outputs[0]
        oi=nn('ShaderNodeObjectInfo').outputs['Object Index']; tc=nn('ShaderNodeTexCoord').outputs['Object']; sx=nn('ShaderNodeSeparateXYZ'); L(tc,sx.inputs[0]); zd=nn('ShaderNodeCameraData').outputs['View Z Depth']; se=M('MINIMUM',oi,1.); cifre=[M('MODULO',M('FLOOR',M('DIVIDE',oi,v),0.),8.) for v in (1.,8.,64.)]
        F=[M('MULTIPLY',se,M('ADD',M('ADD',sx.outputs[j],128.),M('MULTIPLY',cifre[j],256.))) for j in range(3)]; F[2]=M('ADD',F[2],M('MULTIPLY',M('SUBTRACT',1.,se),zd)); co=nn('ShaderNodeCombineXYZ'); [L(F[j],co.inputs[j]) for j in range(3)]; em=nn('ShaderNodeEmission'); L(co.outputs[0],em.inputs['Color']); u=nn('ShaderNodeOutputMaterial'); L(em.outputs[0],u.inputs[0]); s.m=m; s.X={}; s.ok=True
    def _rete(s,o,dg):
        e=o.evaluated_get(dg); me=e.to_mesh()
        try:
            me.calc_loop_triangles(); n=len(me.loop_triangles); T=np.empty(n*3,np.int32); me.loop_triangles.foreach_get('vertices',T); P=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',P); ok_=np.isfinite(P); P=P if ok_.all() else (print('ATTENZIONE: punti che non sono numeri in',o.name,int((~ok_).sum()),flush=True),np.nan_to_num(P,nan=0.,posinf=0.,neginf=0.))[1]; return n,T,P
        finally: e.to_mesh_clear()
    def _passa(s,re,M,ident):
        n,T,P=re
        if n: _RAST(ctypes.c_long(n),T.ctypes.data_as(ctypes.c_void_p),P.ctypes.data_as(ctypes.c_void_p),(ctypes.c_double*12)(*np.asarray(M,np.float64).ravel()),W,H,(ctypes.c_int*4)(0,W,0,H),s.zb.ctypes.data_as(ctypes.c_void_p),s.ib.ctypes.data_as(ctypes.c_void_p),s.pb.ctypes.data_as(ctypes.c_void_p),ident,ctypes.c_double(.05))
    def mappa(s,f,anche=None):
        if _RAST is None or getattr(s,'lento',False): return s.mappa_cycles(f)
        try:
            if not hasattr(s,'zf'):
                bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); s.zb=np.full((H,W),1e4,np.float32); s.ib=np.zeros((H,W),np.uint16); s.pb=np.zeros((H,W,3),np.float32); Mi=np.linalg.inv(np.array(s.S.camera.matrix_world)); s.PM=np.array([[W*s.k,0,-W*.5,0],[0,-W*s.k,-H*.5,0],[0,0,-1,0]])@Mi; s.reti={}; muta=set(s.mossi)|set(s.forma)|set(s.nati); s.muta=[k for k in s.forma+s.nati if k not in s.i]
                for o in list(bpy.data.objects):
                    if o.type in TIPI_R and o.name not in muta and not o.hide_render and getattr(o,'visible_camera',True) and not o.name.startswith('__telo'): s._passa(s._rete(o,dg),s.PM@np.array(o.matrix_world),0)
                s.zf=s.zb.copy(); s.T={}; s.tr=None; TR=[o for o in list(bpy.data.objects) if o.type in TIPI_R and o.name not in muta and not o.hide_render and getattr(o,'visible_camera',True) and not o.name.startswith('__telo') and _si_vede_dentro(o)]
                if TR:
                    nt={o.name for o in TR}; s.zb[:]=1e4; s.ib[:]=0
                    for o in list(bpy.data.objects):
                        if o.type in TIPI_R and o.name not in muta and o.name not in nt and not o.hide_render and getattr(o,'visible_camera',True) and not o.name.startswith('__telo'): s._passa(s._rete(o,dg),s.PM@np.array(o.matrix_world),0)
                    s.zo=s.zb.copy(); s.tr=s.zf<s.zo-1e-4
                    if s.tr.mean()<.002: s.tr=None
            if s.tr is not None:
                s.zb[:]=s.zo; s.ib[:]=0
                for k,i in s.i.items():
                    o=bpy.data.objects[k]
                    if not s.vis[f,i] or not getattr(o,'visible_camera',True): continue
                    if k in s.forma: bpy.context.view_layer.update(); r=s._rete(o,bpy.context.evaluated_depsgraph_get())
                    else:
                        if k not in s.reti: bpy.context.view_layer.update(); s.reti[k]=s._rete(o,bpy.context.evaluated_depsgraph_get())
                        r=s.reti[k]
                    s._passa(r,s.MP[f,i],i)
                s.T[f]=np.packbits((s.ib>0)&(s.zf<s.zb-1e-4))
            s.zb[:]=s.zf; s.ib[:]=0
            for k,i in s.i.items():
                if not s.vis[f,i]: continue
                o=bpy.data.objects[k]
                if not getattr(o,'visible_camera',True): continue
                if k in s.forma: bpy.context.view_layer.update(); r=s._rete(o,bpy.context.evaluated_depsgraph_get())
                else:
                    if k not in s.reti: bpy.context.view_layer.update(); s.reti[k]=s._rete(o,bpy.context.evaluated_depsgraph_get())
                    r=s.reti[k]
                s._passa(r,s.MP[f,i],i)
            if s.muta:
                bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
                for k in s.muta:
                    o=bpy.data.objects.get(k)
                    if o is not None and not o.hide_render and getattr(o,'visible_camera',True): s._passa(s._rete(o,dg),s.PM@np.array(o.matrix_world),0)
            idx=s.ib.copy(); P=np.where((idx>0)[...,None],s.pb,0).astype(np.float32); z=s.zb.copy(); di,lab=cv2.distanceTransformWithLabels((idx==0).astype(np.uint8),cv2.DIST_L2,3,labelType=cv2.DIST_LABEL_PIXEL); s.X[f]=(idx,P,z,di.astype(np.float32),lab)
        except Exception as e: print('mappa svelta non riuscita:',repr(e)[:200],flush=True); s.lento=True; return s.mappa_cycles(f)
    def mappa_cycles(s,f,anche=None):
        S=s.S; r=S.render; C=S.cycles; vl=bpy.context.view_layer; im=r.image_settings; st=(r.resolution_x,r.resolution_y,r.use_border,C.samples,C.use_denoising,C.pixel_filter_type,C.filter_width,S.camera.data.dof.use_dof,im.file_format,im.color_depth,im.color_mode,C.max_bounces)
        [setattr(o,'pass_index',s.i.get(o.name,0)) for o in bpy.data.objects if o.pass_index!=s.i.get(o.name,0)]
        q=s.RQ[f] or [0,.05,0,.05]; x0,x1,y0,y1=max(0,int(q[0]*W)),min(W,math.ceil(q[1]*W)),max(0,int((1-q[3])*H)),min(H,math.ceil((1-q[2])*H)); r.resolution_x,r.resolution_y=W,H; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=(x0+.2)/W,min(1,(x1+.2)/W),(H-y1+.2)/H,min(1,(H-y0+.2)/H); C.samples=1; C.use_denoising=False; C.pixel_filter_type='BOX'; C.filter_width=.01; S.camera.data.dof.use_dof=False; C.max_bounces=0; im.file_format='OPEN_EXR'; im.color_mode='RGB'; im.color_depth='32'; vl.material_override=s.m; r.filepath=s.D+'mappa.exr'; bpy.ops.render.render(write_still=True); vl.material_override=None
        r.resolution_x,r.resolution_y,r.use_border,C.samples,C.use_denoising,C.pixel_filter_type,C.filter_width,S.camera.data.dof.use_dof,im.file_format,im.color_depth,im.color_mode,C.max_bounces=st
        g=bpy.data.images.load(s.D+'mappa.exr',check_existing=False); gw,gh=g.size; c=g.channels; a_=np.empty(gw*gh*c,np.float32); g.pixels.foreach_get(a_); bpy.data.images.remove(g); a_=a_.reshape(gh,gw,c)[::-1,:,:3]; assert (gw,gh)==(x1-x0,y1-y0),'mappa di misura sbagliata'; a=np.zeros((H,W,3),np.float32); a[...,2]=1e4; a[y0:y1,x0:x1]=a_; mo=a[...,0]>1.; idx=np.zeros((H,W),np.uint16); P=np.zeros((H,W,3),np.float32); z=a[...,2].copy()
        if mo.any(): q=a[mo]; ci=np.floor(q/256.); idx[mo]=(ci@np.array([1,8,64],np.float32)+.5).astype(np.uint16); P[mo]=q-ci*256.-128.; ii=np.minimum(idx[mo],s.MP.shape[1]-1); z[mo]=np.einsum('ij,ij->i',s.MP[f][ii][:,2,:3],P[mo])+s.MP[f][ii][:,2,3]
        di,lab=cv2.distanceTransformWithLabels((idx==0).astype(np.uint8),cv2.DIST_L2,3,labelType=cv2.DIST_LABEL_PIXEL); s.X[f]=(idx,P,z,di.astype(np.float32),lab)
    def ricava(s,f,a,b,IA,IB,pia,r=3.5):
        idx,P,z,di,lab=s.X[f]; mo=idx>0; YX=np.nonzero(mo); fa=di<r; ii=idx[mo].astype(np.int64); Pm=P[mo]; t=(f-a)/(b-a); gx,gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); fuori=[]
        n_=np.zeros(int(lab.max())+1,np.int64); n_[lab[mo]]=np.arange(len(ii)); vic=n_[lab]
        zm=z[mo]; davanti=(zm[vic]<z+.02*z) if len(ii) else np.zeros((H,W),bool); banda=fa&~mo&davanti
        for g,I in ((a,IA),(b,IB)):
            xa,Pa,za,da,_=s.X[g]; mx,my=gx.copy(),gy.copy(); va=(xa==0)&(da>=r)
            if len(ii):
                M=s.MP[g][ii]; q=np.einsum('ijk,ik->ij',M[:,:,:3],Pm)+M[:,:,3]; u=q[:,0]/q[:,2]-.5; v=q[:,1]/q[:,2]-.5; mx[mo]=u; my[mo]=v; ru=np.clip(np.rint(u),0,W-1).astype(np.int64); rv=np.clip(np.rint(v),0,H-1).astype(np.int64); den=(u>-.6)&(u<W-.4)&(v>-.6)&(v<H-.4)&s.vis[g][ii]
                tol=7.*q[:,2]/(s.k*W)/s.sc[ii]; vm=den&(xa[rv,ru]==idx[mo])&(np.abs(Pa[rv,ru]-Pm).max(1)<tol); w=np.zeros((H,W),bool); w[mo]=vm
                dx=np.zeros((H,W),np.float32); dy=dx.copy(); dx[mo]=u-YX[1]; dy[mo]=v-YX[0]; bx=dx[YX][vic[banda]]; by=dy[YX][vic[banda]]; mx[banda]+=bx; my[banda]+=by; w[banda]=vm[vic[banda]]
            else: w=np.zeros((H,W),bool)
            J=cv2.remap(I,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); fuori.append((J,w,va,I.astype(np.float32)))
        (JA,wa,va,FA),(JB,wb,vb,FB)=fuori; ta,tb=(1-t),t
        def mesc(X,Y,p,q): A=p*ta; B=q*tb; s_=A+B; k=np.where(s_>0,A/np.maximum(s_,1e-6),0.)[...,None].astype(np.float32); return X*k+Y*(1-k),s_>0
        mossa,okm=mesc(JA,JB,wa.astype(np.float32),wb.astype(np.float32)); ferma,okf=mesc(FA,FB,va.astype(np.float32),vb.astype(np.float32)); x0,_,_,d0,_=s.X[0]; vp=(~okf)&(x0==0)&(d0>=r); ferma[vp]=pia[vp]; okf|=vp
        peso=np.where(mo,1.,np.where(banda,1-np.clip((di-1.2)/(r-1.2),0,1),0.)).astype(np.float32); peso=np.where(okm,peso,0.); solo=banda&~okf&okm; peso[solo]=1.; out=mossa*peso[...,None]+ferma*(1-peso[...,None]); buco=(mo&~okm)|(~mo&~okf&~(banda&okm))
        dm=cv2.blur(np.abs(JA-JB).max(2),(5,5)); df=cv2.blur(np.abs(FA-FB).max(2),(5,5)); male=((mo&wa&wb)&(dm>SOG_M))|((~mo&~banda&va&vb)&(df>SOG_F)); K=np.ones((3,3),np.uint8); buchi=cv2.erode(buco.astype(np.uint8),K); 
        if buco.any(): out8=np.clip(out+.5,0,255).astype(np.uint8); out=cv2.inpaint(out8,buco.astype(np.uint8),2,cv2.INPAINT_TELEA) if buco.mean()<.004 else out8
        else: out=np.clip(out+.5,0,255).astype(np.uint8)
        return out,float(male.mean()),float(buchi.mean())

def pezze_(M,lato=9,marg=16,fisso=.008):
    D=cv2.dilate(M.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*lato+1,2*lato+1)))
    if not D.any(): return [],D
    n,lab,st,_=cv2.connectedComponentsWithStats(cv2.dilate(D,np.ones((13,13),np.uint8))); R=[]
    for i in range(1,n):
        q=D*(lab==i); ys,xs=np.nonzero(q)
        if len(ys)==0: continue
        R.append([max(0,(xs.min()-marg)//4*4),min(W,-(-(xs.max()+1+marg)//4)*4),max(0,(ys.min()-marg)//4*4),min(H,-(-(ys.max()+1+marg)//4)*4)])
    ar=lambda r:(r[1]-r[0])*(r[3]-r[2])/(W*H); un=lambda a,b:[min(a[0],b[0]),max(a[1],b[1]),min(a[2],b[2]),max(a[3],b[3])]
    while len(R)>1:
        m=min(((ar(un(a,b))-ar(a)-ar(b),i,j) for i,a in enumerate(R) for j,b in enumerate(R) if i<j),key=lambda x:x[0])
        if m[0]>fisso and len(R)<=9: break
        a,b=R[m[1]],R[m[2]]; R=[r for k,r in enumerate(R) if k not in m[1:]]+[un(a,b)]
    return R,D

SOG_P=13.
def ricava_p(s,f,a,b,IA,IB,pia,r=3.5):
    idx,P,z,di,lab=s.X[f]; mo=idx>0; YX=np.nonzero(mo); fa=di<r; ii=idx[mo].astype(np.int64); Pm=P[mo]; t=(f-a)/(b-a); gx,gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); fuori=[]
    n_=np.zeros(int(lab.max())+1,np.int64); n_[lab[mo]]=np.arange(len(ii)); vic=n_[lab]; zm=z[mo]; davanti=(zm[vic]<z+.02*z) if len(ii) else np.zeros((H,W),bool); banda=fa&~mo&davanti
    for g,I in ((a,IA),(b,IB)):
        xa,Pa,za,da,_=s.X[g]; mx,my=gx.copy(),gy.copy(); va=(xa==0)&(da>=r)&(np.abs(za-z)<.0012*z+1e-5); w=np.zeros((H,W),bool)
        if len(ii):
            M=s.MP[g][ii]; q=np.einsum('ijk,ik->ij',M[:,:,:3],Pm)+M[:,:,3]; u=q[:,0]/q[:,2]-.5; v=q[:,1]/q[:,2]-.5; mx[mo]=u; my[mo]=v; ru=np.clip(np.rint(u),0,W-1).astype(np.int64); rv=np.clip(np.rint(v),0,H-1).astype(np.int64); den=(u>-.6)&(u<W-.4)&(v>-.6)&(v<H-.4)&s.vis[g][ii]
            tol=7.*q[:,2]/(s.k*W)/s.sc[ii]; vm=den&(xa[rv,ru]==idx[mo])&(np.abs(Pa[rv,ru]-Pm).max(1)<tol); w[mo]=vm
            dx=np.zeros((H,W),np.float32); dy=dx.copy(); dx[mo]=u-YX[1]; dy[mo]=v-YX[0]; bx=dx[YX][vic[banda]]; by=dy[YX][vic[banda]]; mx[banda]+=bx; my[banda]+=by; w[banda]=vm[vic[banda]]
        J=cv2.remap(I,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); fuori.append((J,w,va,I.astype(np.float32),xa==idx,da))
    (JA,wa,va,FA,ua,dA),(JB,wb,vb,FB,ub,dB)=fuori; ta,tb=1-t,t; sf=lambda A,B: cv2.blur(np.abs(A-B).max(2),(5,5))
    dJ=sf(JA,JB); dS=sf(FA,FB); due=wa&wb; stesso=mo&ua&ub; scr=stesso&(~due|(dS+1.5<dJ)); scr=cv2.medianBlur(scr.astype(np.uint8),5).astype(bool)&stesso
    med=lambda X,Y,p,q: (X*(p*ta)[...,None]+Y*(q*tb)[...,None])/np.maximum(p*ta+q*tb,1e-6)[...,None]
    mossa=med(JA,JB,wa.astype(np.float32),wb.astype(np.float32)); schermo=FA*ta+FB*tb; ms=cv2.blur(scr.astype(np.float32),(7,7))[...,None]*mo[...,None]; ms=np.where(due[...,None],ms,scr[...,None].astype(np.float32)); mossa=mossa*(1-ms)+schermo*ms; okm=(wa|wb|scr)&(mo|banda)
    x0,_,z0,d0,_=s.X[0]; vp=(x0==0)&(d0>=r)&(np.abs(z0-z)<.0012*z+1e-5); ferma=med(FA,FB,va.astype(np.float32),vb.astype(np.float32)); okf=va|vb; q=(~okf)&vp; pf=pia.astype(np.float32); ent=va&vb&~mo&~banda; uno_=va^vb
    if uno_.any() and ent.mean()>.05: D_=_riempi_dif(FB-FA,ent); A_=va&~vb; B_=vb&~va; ferma[A_]=(FA+D_*t)[A_]; ferma[B_]=(FB-D_*(1-t))[B_]
    if q.any(): D_=_riempi_dif(ferma-pf,okf&vp&~mo&~banda); ferma[q]=(pf+D_)[q]
    okf|=vp
    peso=np.where(mo,1.,np.where(banda,1-np.clip((di-1.2)/(r-1.2),0,1),0.)).astype(np.float32); peso=np.where(okm,peso,0.); solo=banda&~okf&okm; peso[solo]=1.; out=mossa*peso[...,None]+ferma*(1-peso[...,None])
    inc=(mo&scr&(dS>SOG_P))|(mo&~scr&due&(dJ>SOG_P))|(mo&~scr&~due)|(banda&due&(dJ>30))
    rif=~mo&~banda&va&vb&(dS>SOG_P); E_=lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n)); inc|=(cv2.morphologyEx(cv2.morphologyEx(rif.astype(np.uint8),cv2.MORPH_OPEN,E_(3)),cv2.MORPH_CLOSE,E_(41))>0)&~mo&~banda if rif.any() else rif
    if getattr(s,'tr',None) is not None:
        so=np.zeros((H,W),bool)
        for g in (f,a,b): so|=np.unpackbits(s.T[g])[:H*W].reshape(H,W).astype(bool)
        dentro=s.tr&~mo; q8=(so|(dentro&va&vb&(cv2.morphologyEx((dS>3.5).astype(np.uint8),cv2.MORPH_OPEN,E_(5))>0))).astype(np.uint8)
        if q8.any():
            G=cv2.dilate(q8,E_(23)); nc,lb,st_,_=cv2.connectedComponentsWithStats(G); X8=np.zeros((H,W),np.uint8)
            for i in range(1,nc):
                if int(q8[lb==i].sum())<70: continue
                cs,_h=cv2.findContours((lb==i).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); cv2.fillConvexPoly(X8,cv2.convexHull(np.vstack(cs)),1)
            inc|=(X8>0)&dentro
    uno=~mo&~banda&(va^vb); F1=np.where(va[...,None],FA,FB); inc|=uno&(sf(F1,pf)>SOG_P)&vp; inc|=uno&~vp; nes=~mo&~banda&~va&~vb; inc|=nes&~vp

    inc|=nes&vp&(cv2.blur((inc&~mo).astype(np.float32),(31,31))>.05)
    k=np.ones((3,3),np.uint8); inc=cv2.morphologyEx(inc.astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); s.fuori=inc>0
    out=np.clip(out+.5,0,255).astype(np.uint8)

    vuoti=(peso<=0)&~okf&~s.fuori
    if vuoti.any(): out=cv2.inpaint(out,vuoti.astype(np.uint8),2,cv2.INPAINT_TELEA)
    return out
Ricalco.ricava_p=ricava_p

class TeloP:
    P=4
    def __init__(s,cam,vicino):
        cd=cam.data; s.cam=cam; s.D=max(cd.clip_start*1.5,min(vicino*.6,1.5)); s.k=cd.sensor_width/cd.lens*s.D; s.me=bpy.data.meshes.new('__telo'); s.o=bpy.data.objects.new('__telo',s.me); bpy.context.scene.collection.objects.link(s.o); s.o.matrix_world=cam.matrix_world.copy()
        m=bpy.data.materials.new('__telo'); m.use_nodes=True; t=m.node_tree; [t.nodes.remove(x) for x in list(t.nodes)]; e=t.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value=(.09,.09,.09,1); e.inputs['Strength'].default_value=1.; u=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0],u.inputs[0]); s.me.materials.append(m)
        for a in ('visible_diffuse','visible_glossy','visible_transmission','visible_volume_scatter','visible_shadow'): setattr(s.o,a,False)
        s.o.hide_render=True; ds=cd.dof; s.sf=0 if not ds.use_dof else int(math.ceil(cd.lens*.001/(2*ds.aperture_fstop)/s.k*W))
    def metti(s,serve):
        q=s.P; c=serve[:H//q*q,:W//q*q].reshape(H//q,q,W//q,q).any((1,3)); ys,xs=np.nonzero(c); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; F=[]; ape={}
        for y in range(max(0,y0-2),min(H//q,y1+2)):
            r=~c[y]; r=np.concatenate([[False],r,[False]]); r[:max(0,x0-2)+1]=False; r[min(W//q,x1+2)+1:]=False; d=np.flatnonzero(r[1:]!=r[:-1]); ora={}
            for a,b in zip(d[::2],d[1::2]): ora[(a,b)]=ape.pop((a,b),y)
            F+=[(a,b,ya,y) for (a,b),ya in ape.items()]; ape=ora
        F+=[(a,b,ya,min(H//q,y1+2)) for (a,b),ya in ape.items()]; V=[]
        for a,b,c0,c1 in F:
            for px,py in ((a,c0),(b,c0),(b,c1),(a,c1)): V.append(((px*q/W-.5)*s.k,(.5*H/W-py*q/W)*s.k,-s.D))
        m=s.me.materials[0]; s.me.clear_geometry(); s.me.from_pydata(V,[],[(4*i,4*i+1,4*i+2,4*i+3) for i in range(len(F))]); s.me.update(); s.o.hide_render=not F; s.o.matrix_world=s.cam.matrix_world.copy(); return (x0*q,x1*q,y0*q,y1*q),float(c.mean())
    def via(s): s.o.hide_render=True

def calcola_incerti(d,S,RC,im,inc,file):
    C=S.cycles
    if getattr(RC,'telo',None) is None: RC.telo=TeloP(S.camera,float(min(RC.X[g][2].min() for g in RC.X)))
    v=RC.telo; E=lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); I8=inc.astype(np.uint8); (x0,x1,y0,y1),q=v.metti(cv2.dilate(I8,E(16+v.sf))>0); w0=np.clip(cv2.GaussianBlur(cv2.dilate(I8,E(8)).astype(np.float32),(0,0),2.4),0,1)
    S.render.resolution_x,S.render.resolution_y=960,540; C.samples=max(5,round(d['camp']*.75)); C.adaptive_threshold=.05; C.denoising_quality,C.denoising_prefilter='BALANCED','ACCURATE'; S.render.use_border=True; S.render.use_crop_to_border=True
    S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y=(x0+.2)/W,min(1,(x1+.2)/W),(H-y1+.2)/H,min(1,(H-y0+.2)/H); S.render.filepath=file; bpy.ops.render.render(write_still=True); v.via(); z=cv2.imread(file)
    if z.shape[:2]!=(y1-y0,x1-x0): z=cv2.resize(z,(x1-x0,y1-y0),interpolation=cv2.INTER_LANCZOS4)
    z=cv2.addWeighted(z,1.45,cv2.GaussianBlur(z,(0,0),1.2),-.45,0); o=im.astype(np.float32); g=w0[y0:y1,x0:x1,None]; zf=z.astype(np.float32); A_=o[y0:y1,x0:x1]

    an=((cv2.dilate(I8,E(15))>0)&(cv2.dilate(I8,E(7))==0))[y0:y1,x0:x1]; D_=cv2.blur(A_-zf,(7,7)); an&=np.abs(D_).max(2)<14
    if an.sum()>200 and min(an.shape)>16: zf=zf+np.clip(_riempi_dif(D_,an),-14,14)
    o[y0:y1,x0:x1]=A_*(1-g)+zf*g; return np.clip(o+.5,0,255).astype(np.uint8),q
