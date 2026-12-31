


import ctypes as _ct
try:
    _OMB=_ct.CDLL('/home/claude/corso/blender_prova/c/ombra.so'); _vp=_ct.c_void_p
    _OMB.prof.argtypes=[_ct.c_long,_vp,_vp,_vp,_ct.c_int,_ct.c_int,_vp]; _OMB.luce.argtypes=[_ct.c_long,_vp,_vp,_vp,_ct.c_int,_ct.c_int,_vp,_ct.c_double,_ct.c_double,_ct.c_double,_vp]; _OMB.rast_t.argtypes=[_ct.c_long,_vp,_vp,_vp,_ct.c_int,_ct.c_int,_vp,_vp,_vp,_ct.c_int,_ct.c_double]; _OMB.segui.argtypes=[_ct.c_long,_vp,_vp,_vp,_vp,_vp]; _OMB.prof.restype=_OMB.luce.restype=_OMB.rast_t.restype=_OMB.segui.restype=None
except Exception: _OMB=None
_pt=lambda a: a.ctypes.data_as(_ct.c_void_p)
try:
    _LC=_ct.CDLL('libc.so.6'); _LC.mallopt(-3,1<<20); _LC.mallopt(-1,16<<20)
except Exception: _LC=None
def _rendi(): _LC is not None and _LC.malloc_trim(0)
class Torcia:
    def __init__(s,M,raggio,cam,k,zf,K=16,R=1400,bias=(.012,.0015)):
        M=np.array(M,float); P=M[:3,3]; D=-M[:3,2]/np.linalg.norm(M[:3,2]); U=M[:3,0]/np.linalg.norm(M[:3,0]); V=np.cross(D,U); s.cam=np.array(cam,float); s.k=k; s.K=K; s.bias=bias; i=np.arange(K)+.5; r=np.sqrt(i/K)*raggio; a=i*2.399963229728653; x,y=np.meshgrid(np.arange(W,dtype=np.float32)+.5,np.arange(H,dtype=np.float32)+.5); s.dx,s.dy=(x-W/2)/(W*k),-(y-H/2)/(W*k)
        X=s.mondo(zf)[::16,::16].reshape(-1,3); X=X[zf[::16,::16].ravel()<900]; c=s.cam[:3,3]; Q=np.concatenate([c+(X-c)*q for q in (.45,.6,.8,1.)]); d=Q-P; z=d@D; ok=z>.25*np.linalg.norm(d,axis=1); u=(d@U)[ok]/z[ok]; v=(d@V)[ok]/z[ok]; b=[np.percentile(u,.3)-.03,np.percentile(u,99.7)+.03,np.percentile(v,.3)-.03,np.percentile(v,99.7)+.03]
        f=R/max(b[1]-b[0],b[3]-b[2]); s.w,s.h=int((b[1]-b[0])*f)+1,int((b[3]-b[2])*f)+1; s.MM=[]
        for r_,a_ in zip(r,a): L=P+U*r_*np.cos(a_)+V*r_*np.sin(a_); A=np.zeros((3,4)); A[2,:3]=D; A[2,3]=-D@L; A[0,:3]=(U-D*b[0])*f; A[0,3]=-(U@L-(D@L)*b[0])*f; A[1,:3]=(V-D*b[2])*f; A[1,3]=-(V@L-(D@L)*b[2])*f; s.MM.append(A)
    def mondo(s,z): return ((np.stack([s.dx*z,s.dy*z,-z],-1).astype(np.float32))@s.cam[:3,:3].T.astype(np.float32)+s.cam[:3,3].astype(np.float32)).astype(np.float32)
    def ferme(s,G):
        s.Z0=[np.full((s.h,s.w),1e6,np.float32) for _ in s.MM]
        for T,V in G: [_OMB.prof(T.size//3,_pt(T),_pt(V),_pt(A),s.w,s.h,_pt(Z)) for A,Z in zip(s.MM,s.Z0)]
    def vede(s,z,G):
        X=np.ascontiguousarray(s.mondo(z)); si=(z<900).astype(np.uint8); O=np.zeros((H,W),np.float32)
        for A,Z0 in zip(s.MM,s.Z0): Z=Z0.copy(); [_OMB.prof(T.size//3,_pt(T),_pt(V),_pt(A),s.w,s.h,_pt(Z)) for T,V in G]; _OMB.luce(W*H,_pt(X),_pt(si),_pt(A),s.w,s.h,_pt(Z),s.bias[0],s.bias[1],1./s.K,_pt(O))
        return O
_li=lambda I: (np.maximum(I,0.)/255.)**2.2
_sr=lambda L: 255.*np.maximum(L,0.)**(1/2.2)
def ricorda(s,g,I):
    if g in s.VISTI: return
    s.VISTI.add(g); x,_,z,d,_=s.X[g]; O=s.OM[g]; ok=(x==0)&(d>=5.)&(np.abs(z-s.zfe)<.0012*z+1e-5); K3=np.ones((5,5),np.uint8); lu=ok&(cv2.erode(O,K3)>.985); om=ok&(cv2.dilate(O,K3)<.015); F=I.astype(np.float32); s.LU[lu]=F[lu]; s.hL|=lu; s.BU[om]=F[om]; s.hB|=om
def dove(s,g,f,ii,Pm):
    M=s.MP[g][ii]; q=np.einsum('ijk,ik->ij',M[:,:,:3],Pm)+M[:,:,3]; mor=np.zeros(len(ii),bool)
    for i,k in s.morbidi.items():
        se=ii==i
        if not se.any(): continue
        mor|=se; V=s.VF[g].get(k); V0=s.VF[f].get(k)
        if V is None or V0 is None or len(V)!=len(V0): q[se]=(-1e4,-1e4,1.); continue
        a_=np.ascontiguousarray(Pm[se],np.float32); o=np.empty((len(a_),3)); PM=np.ascontiguousarray(s.PM,np.float64); _OMB.segui(len(a_),_pt(a_),_pt(s.TF[k]),_pt(V),_pt(PM),_pt(o)); q[se]=o
    return q,mor
SOG_A=6.
SOG_V=20.
def _lucido(o):
    for q in getattr(o,'material_slots',()):
        m=q.material
        if m is None or m.node_tree is None: continue
        for n in m.node_tree.nodes:
            if n.type=='BSDF_PRINCIPLED':
                me,ru,co=n.inputs['Metallic'],n.inputs['Roughness'],n.inputs.get('Coat Weight')
                if (me.is_linked or me.default_value>.5) and (ru.is_linked or ru.default_value<.5) or not ru.is_linked and ru.default_value<.16 or co is not None and not co.is_linked and co.default_value>.3: return True
    return False
def girati(s,f,gg):
    R=[]
    for k,i in s.i.items():
        if i in s.morbidi or not s.vis[f,i]: continue
        if i not in s.LUC: s.LUC[i]=k in bpy.data.objects and _lucido(bpy.data.objects[k])
        if not s.LUC[i]: continue
        A=s.ST[f][k][0][:3,:3] if k in s.ST[f] else None
        for g in gg:
            if A is None or k not in s.ST.get(g,{}): continue
            if abs(np.linalg.det(A))<1e-15: continue
            Q=np.linalg.solve(A.T,s.ST[g][k][0][:3,:3].T).T; c=(np.trace(Q)-1)/2
            if c<.99939: R.append(i); break
    return R
SOG_1=.10
def _spargi(D,V):
    h,w=V.shape; a,b=w//4,h//4; v=cv2.resize(V.astype(np.float32),(a,b),interpolation=cv2.INTER_AREA); d=cv2.resize((D*V[...,None]).astype(np.float32),(a,b),interpolation=cv2.INTER_AREA); Q=[(d,v)]
    while min(v.shape)>3: q=(max(1,v.shape[1]//2),max(1,v.shape[0]//2)); d,v=cv2.resize(d,q,interpolation=cv2.INTER_AREA),cv2.resize(v,q,interpolation=cv2.INTER_AREA); Q.append((d,v))
    d,v=Q[-1]; o=np.broadcast_to(d.sum((0,1))/max(1e-6,float(v.sum())),d.shape).astype(np.float32)
    for d,v in Q[::-1]: u=cv2.resize(o,(v.shape[1],v.shape[0]),interpolation=cv2.INTER_LINEAR); k=np.clip(v*4,0,1)[...,None]; o=d/np.maximum(v,1e-6)[...,None]*k+u*(1-k)
    return cv2.resize(o,(w,h),interpolation=cv2.INTER_LINEAR)
def resto(s):
    n=len(s.VISTI)
    if getattr(s,'rho_n',-1)!=n:
        ok=s.hL&s.hB; s.rho_n=n; s.RHO=None
        if ok.mean()>.003: s.RHO=np.clip(np.exp(_spargi(np.log((_li(s.BU)+3e-4)/(_li(s.LU)+3e-4)).astype(np.float32),ok)),.04,1.); s.rho_m=np.median(s.RHO[::8,::8].reshape(-1,3),0)
    return s.RHO
STIMA_F,STIMA_M=.012,.004
def grosse(inc):
    u=inc.astype(np.uint8); n,lb=cv2.connectedComponents(u,connectivity=8); m=cv2.erode(u,np.ones((3,3),np.uint8))>0; te=np.zeros(n,bool); te[np.unique(lb[m])]=True; te[0]=False; return te[lb]
def ricava_v(s,f,a,b,IA,IB,pia,r=3.5):
    idx,P,z,di,lab=s.X[f]; mo=idx>0; YX=np.nonzero(mo); fa=di<r; ii=idx[mo].astype(np.int64); Pm=P[mo]; t=(f-a)/(b-a) if b!=a else 0.; gx,gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); fuori=[]; Of=s.OM[f]; K3=np.ones((3,3),np.uint8)
    n_=np.zeros(int(lab.max())+1,np.int64); n_[lab[mo]]=np.arange(len(ii)); vic=n_[lab]; zm=z[mo]; davanti=(zm[vic]<z+.02*z) if len(ii) else np.zeros((H,W),bool); banda=fa&~mo&davanti; [ricorda(s,g,I) for g,I in ((a,IA),(b,IB))]
    for g,I in ((a,IA),(b,IB)):
        xa,Pa,za,da,_=s.X[g]; mx,my=gx.copy(),gy.copy(); va=(xa==0)&(da>=r)&(np.abs(za-z)<.0012*z+1e-5); w=np.zeros((H,W),bool)
        if len(ii):
            q,mor=dove(s,g,f,ii,Pm); u=q[:,0]/q[:,2]-.5; v=q[:,1]/q[:,2]-.5; mx[mo]=u; my[mo]=v; ru=np.clip(np.rint(u),0,W-1).astype(np.int64); rv=np.clip(np.rint(v),0,H-1).astype(np.int64); den=(q[:,2]>.05)&(u>-.6)&(u<W-.4)&(v>-.6)&(v<H-.4)&s.vis[g][ii]
            tol=7.*q[:,2]/(s.k*W)/s.sc[ii]; vm=den&(xa[rv,ru]==idx[mo])&np.where(mor,np.abs(za[rv,ru]-q[:,2])<7.*q[:,2]/(s.k*W),np.abs(Pa[rv,ru]-Pm).max(1)<tol); w[mo]=vm
            dx=np.zeros((H,W),np.float32); dy=dx.copy(); dx[mo]=u-YX[1]; dy[mo]=v-YX[0]; bx=dx[YX][vic[banda]]; by=dy[YX][vic[banda]]; mx[banda]+=bx; my[banda]+=by; w[banda]=vm[vic[banda]]
        J=cv2.remap(I,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); O=s.OM[g]; OJ=cv2.remap(O,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); fuori.append((J,w,va,I.astype(np.float32),xa==idx,da,cv2.dilate(np.abs(OJ-Of),K3),cv2.dilate(np.abs(O-Of),K3),OJ,O))
    (JA,wa,va,FA,ua,dA,eJa,eFa,OJa,Oa),(JB,wb,vb,FB,ub,dB,eJb,eFb,OJb,Ob)=fuori; ta,tb=1-t,t; sf=lambda A,B: cv2.blur(np.abs(A-B).max(2),(5,5)); st=lambda e: np.clip((SOG_1*1.6-e)/(SOG_1*.6),0,1)
    dJ=sf(JA,JB); dS=sf(FA,FB); mm=lambda X,Y,p,q: (X*(p*ta)[...,None]+Y*(q*tb)[...,None])/np.maximum(p*ta+q*tb,1e-6)[...,None]
    def luci(X,Y,ok,x,y):
        d=y-x; c=ok&(np.abs(d)>.30)&(Of>np.minimum(x,y)-.12)&(Of<np.maximum(x,y)+.12); k=np.clip((Of-x)/np.where(np.abs(d)<1e-3,1e-3,d),0,1)[...,None]; return c,_sr(_li(X)*(1-k)+_li(Y)*k)

    due=wa&wb; stesso=mo&ua&ub; pa,pb=wa*st(eJa),wb*st(eJb); so=pa*ta+pb*tb; scr=stesso&(~due|(dS+1.5<dJ))&(eFa<SOG_1)&(eFb<SOG_1); scr=cv2.medianBlur(scr.astype(np.uint8),5).astype(bool)&stesso; vd=mo&np.isin(idx,getattr(s,'vetro',[])); scr|=vd&stesso
    mossa=np.where((so>.02)[...,None],mm(JA,JB,pa,pb),mm(JA,JB,wa.astype(np.float32),wb.astype(np.float32))); cl,RL=luci(JA,JB,due,OJa,OJb); us=(so<.12)&cl; mossa[us]=RL[us]; bene=so>=.12
    schermo=FA*ta+FB*tb; sch=stesso&(so<=.02); mossa[sch]=schermo[sch]; ms=cv2.blur(scr.astype(np.float32),(7,7))[...,None]*mo[...,None]; ms=np.where(due[...,None],ms,scr[...,None].astype(np.float32)); mossa=mossa*(1-ms)+schermo*ms; okm=(wa|wb|scr|sch)&(mo|banda)

    qa,qb=va*st(eFa),vb*st(eFb); sq=qa*ta+qb*tb; ferma=np.where((sq>.02)[...,None],mm(FA,FB,qa,qb),mm(FA,FB,va.astype(np.float32),vb.astype(np.float32))); okf=sq>=.12; cf,RF=luci(FA,FB,va&vb,Oa,Ob); us=~okf&cf; ferma[us]=RF[us]; okf|=us; ent=(qa>.9)&(qb>.9)&~mo&~banda
    x0,_,z0,d0,_=s.X[0]; vp=(x0==0)&(d0>=r)&(np.abs(z0-z)<.0012*z+1e-5); pf=pia.astype(np.float32); D_=_riempi_dif(FB-FA,ent) if ent.mean()>.05 else None
    if D_ is not None:
        ka=np.clip(qa*ta/np.maximum(sq,1e-6),0,1)[...,None]; m_=((qa>.12)|(qb>.12))&~us; ferma=np.where(m_[...,None],ferma+D_*(t-(1-ka)),ferma)
    me=~okf&vp&(cv2.dilate(np.abs(s.OM[0]-Of),K3)<SOG_1); ferma[me]=pf[me]; ok2=okf|me; m2=~ok2&s.hL&s.hB&(np.abs(z-s.zfe)<.0012*z+1e-5); RM=_sr(_li(s.BU)*(1-Of)[...,None]+_li(s.LU)*Of[...,None]); ferma[m2]=RM[m2]; m3=~ok2&~m2&s.hL&(Of>.94)&(np.abs(z-s.zfe)<.0012*z+1e-5); ferma[m3]=s.LU[m3]; m4=~ok2&~m2&s.hB&(Of<.06)&(np.abs(z-s.zfe)<.0012*z+1e-5); ferma[m4]=s.BU[m4]; mem=me|m2|m3|m4
    if mem.any() and okf.any(): D2=_riempi_dif(ferma-(np.where(vp[...,None],pf,ferma)),okf&vp&~mo&~banda&(cv2.dilate(np.abs(s.OM[0]-Of),K3)<SOG_1)); ferma[me]=(pf+D2)[me]
    oks=okf|mem; sf_=np.zeros((H,W),bool); sm_=sf_
    if (~mo&~banda&~oks).any() or (mo&~scr&~bene&~cl).any():
        R_=resto(s)
        if R_ is not None:
            fc=lambda R,O: R+(1-R)*O[...,None]; vf=np.abs(z-s.zfe)<.0012*z+1e-5; g1=~oks&~mo&~banda&vf&(s.hL|s.hB); da_l=np.where(s.hL[...,None],s.LU,s.BU); X_=_sr(_li(da_l)*fc(R_,Of)/np.where(s.hL[...,None],1.,R_)); g2=~oks&~g1&~mo&~banda&(va|vb); da_v=np.where(va[...,None],FA,FB); X2=_sr(_li(da_v)*fc(R_,Of)/fc(R_,np.where(va,Oa,Ob)))
            if (g1|g2).mean()<STIMA_F: ferma[g1]=X_[g1]; ferma[g2]=X2[g2]; sf_=g1|g2; oks=oks|sf_
            g3=mo&~scr&~bene&~cl&(wa|wb); Rm=np.broadcast_to(s.rho_m,(H,W,3)).astype(np.float32)
            if g3.any() and g3.mean()<STIMA_M: X3=_sr(_li(np.where(wa[...,None],JA,JB))*fc(Rm,Of)/fc(Rm,np.where(wa,OJa,OJb))); mossa[g3]=X3[g3]; sm_=g3
    peso=np.where(mo,1.,np.where(banda,1-np.clip((di-1.2)/(r-1.2),0,1),0.)).astype(np.float32); peso=np.where(okm,peso,0.); solo=banda&~oks&okm; peso[solo]=1.; out=mossa*peso[...,None]+ferma*(1-peso[...,None])

    E_=lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n)); i1=mo&scr&(dS>SOG_V); i2=mo&~scr&bene&due&(np.minimum(pa,pb)>.5)&(dJ>SOG_V); i3=mo&~scr&~bene&~cl&~sm_; gi=girati(s,f,(a,b)) if hasattr(s,'LUC') else []; ig=mo&np.isin(idx,gi) if gi else mo&False; iv=(vd&~stesso)|(cv2.morphologyEx((vd&stesso&(dS>SOG_A)).astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31)))>0)&vd; i4=banda&due&(dJ>30)&(np.minimum(pa,pb)>.5); i5=mo&~scr&bene&~due
    rif=ent&(dS>SOG_V); i6=(cv2.morphologyEx(cv2.morphologyEx(rif.astype(np.uint8),cv2.MORPH_OPEN,E_(3)),cv2.MORPH_CLOSE,E_(15))>0)&~mo&~banda; i7=~mo&~banda&~oks; s.PERCHE=dict(girati=ig,acqua=iv,stimati_fermi=sf_,stimati_mossi=sm_,schermo=i1,mossi=i2,luce_mossa=i3,banda=i4,uno_solo=i5,fermi=i6,mai_visti=i7); s.VD,s.STE=vd,stesso; inc=i1|i2|i3|i4|i6|i7|iv|ig|(i5 if UNO_SOLO else i5&False)
    if getattr(s,'tr',None) is not None:
        so_=np.zeros((H,W),bool)
        for g in (f,a,b): so_|=np.unpackbits(s.T[g])[:H*W].reshape(H,W).astype(bool)
        dentro=s.tr&~mo; q8=(so_|(dentro&va&vb&(cv2.morphologyEx((dS>3.5).astype(np.uint8),cv2.MORPH_OPEN,E_(5))>0))).astype(np.uint8)
        if q8.any():
            G=cv2.dilate(q8,E_(23)); nc,lb,st_,_=cv2.connectedComponentsWithStats(G); X8=np.zeros((H,W),np.uint8)
            for i in range(1,nc):
                if int(q8[lb==i].sum())<70: continue
                cs,_h=cv2.findContours((lb==i).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); cv2.fillConvexPoly(X8,cv2.convexHull(np.vstack(cs)),1)
            inc|=(X8>0)&dentro
    s.fuori=grosse(inc); out=np.clip(out+.5,0,255).astype(np.uint8); vuoti=((mo&~okm)|(~mo&~oks&(peso<=0))|(i3&~sch)|i7)&~s.fuori
    if vuoti.any(): out=cv2.inpaint(out,vuoti.astype(np.uint8),2,cv2.INPAINT_TELEA)
    bo=cv2.morphologyEx(idx,cv2.MORPH_GRADIENT,K3)>0
    if bo.any(): bl=cv2.GaussianBlur(out,(3,3),.8); out[bo]=(out[bo].astype(np.float32)*.3+bl[bo].astype(np.float32)*.7+.5).astype(np.uint8)
    return out
UNO_SOLO=False

# ---------------------------------------------------------------- dentro al ricalco (in Blender)
def _fa_ombra(o): return o.type in TIPI_R and not o.hide_render and o.visible_shadow and not o.name.startswith(('peli','__telo')) and not _si_vede_dentro(o)
def _nel_mondo(re,o):
    n,T,P=re; M=np.array(o.matrix_world); return np.ascontiguousarray(T,np.int32),np.ascontiguousarray(P.reshape(-1,3)@M[:3,:3].T+M[:3,3],np.float32)
def _ombra_prepara(s):
    s.OM={}; s.to=None
    if _OMB is None or os.environ.get('OMBRA','1')=='0' or getattr(s,'lento',False) or not hasattr(s,'zf'): return
    o=s.S.objects.get('torcia_vera')
    if o is None or o.hide_render or o.data.energy<=0: return
    t=time.time(); muta=set(s.mossi)|set(s.forma)|set(s.nati); dg=bpy.context.evaluated_depsgraph_get(); s.zfe=np.where(s.zf<900,s.zf,0).astype(np.float32); s.to=Torcia(np.array(o.matrix_world),o.data.shadow_soft_size,np.array(s.S.camera.matrix_world),s.k,np.where(s.zf<900,s.zf,1e4)); s.to.ferme(_nel_mondo(q,x) for x in list(bpy.data.objects) if x.name not in muta and _fa_ombra(x) for q in (s._rete(x,dg),) if q[0])
    s.VISTI=set(); s.LU=np.zeros((H,W,3),np.float32); s.BU=np.zeros((H,W,3),np.float32); s.hL=np.zeros((H,W),bool); s.hB=np.zeros((H,W),bool); print('ombra della torcia: finestra',s.to.w,'x',s.to.h,'· preparata in',round(time.time()-t,1),'s',flush=True)
_mappa_0=Ricalco.mappa
def _numeri(s):
    piu=[k for k in s.forma+s.nati if k not in s.i]; n0=len(s.mossi)+1; m=n0+len(piu); n=len(s.MP); MP=np.zeros((n,m,3,4)); MP[:,:n0]=s.MP; sc=np.ones(m); sc[:n0]=s.sc; vis=np.zeros((n,m),bool); vis[:,:n0]=s.vis
    for j,k in enumerate(piu):
        s.i[k]=n0+j
        for f,q in s.ST.items():
            if k in q: MP[f,n0+j]=s.PM@q[k][0]; vis[f,n0+j]=q[k][1]
    s.MP,s.sc,s.vis,s.muta=MP,sc,vis,[]; s.morbidi={i:k for k,i in s.i.items() if k in s.forma or k in s.nati}; s.VF={}; s.TF={}; s.LUC={}; s.vetro=[i for k,i in s.i.items() if k in bpy.data.objects and _si_vede_dentro(bpy.data.objects[k])]
def _mappa_v(s,f,anche=None):
    if not hasattr(s,'OM'):
        _mappa_0(s,f,anche)
        try: _ombra_prepara(s)
        except Exception as e: import traceback; print('ombra della torcia non riuscita:',traceback.format_exc()[-400:],flush=True); s.to=None; s.OM={}
        if s.to is not None: _numeri(s)
    if s.to is None: return _mappa_0(s,f,anche) if f not in s.X else None
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); PM=np.ascontiguousarray(s.PM,np.float64); VF=s.VF[f]={}; G=[]; L=[]
    for k,i in s.i.items():
        o=bpy.data.objects.get(k)
        if o is None or not s.vis[f,i] or k.startswith('peli'): continue
        if i in s.morbidi: T,V=_nel_mondo(s._rete(o,dg),o); VF[k]=V; s.TF[k]=T; q=(T,V)
        else:
            if k not in s.reti: s.reti[k]=s._rete(o,dg)
            q=None
        if getattr(o,'visible_camera',True): L.append((k,i,q))
        if _fa_ombra(o): G.append(q or _nel_mondo(s.reti[k],o))
    def passa():
        s.ib[:]=0
        for k,i,q in L: _OMB.rast_t(q[0].size//3,_pt(q[0]),_pt(q[1]),_pt(PM),W,H,_pt(s.zb),_pt(s.ib),_pt(s.pb),i,.05) if q else s._passa(s.reti[k],s.MP[f,i],i)
    if s.tr is not None: s.zb[:]=s.zo; passa(); s.T[f]=np.packbits((s.ib>0)&(s.zf<s.zb-1e-4))
    s.zb[:]=s.zf; passa(); idx=s.ib.copy(); P=np.where((idx>0)[...,None],s.pb,0).astype(np.float32); z=s.zb.copy(); di,lab=cv2.distanceTransformWithLabels((idx==0).astype(np.uint8),cv2.DIST_L2,3,labelType=cv2.DIST_LABEL_PIXEL); s.X[f]=(idx,P,z,di.astype(np.float32),lab)
    s.OM[f]=s.to.vede(z,G); _rendi(); [Q.pop(x) for Q in (s.OM,s.VF) for x in list(Q) if x not in s.X and x!=0]
_ricava_p0=ricava_p
def _ricava_scelta(s,f,a,b,IA,IB,pia,r=3.5): return (ricava_v if getattr(s,'to',None) is not None and all(x in s.OM for x in (f,a,b,0)) else _ricava_p0)(s,f,a,b,IA,IB,pia,r)
def da_uno(s,f,a,IA,pia):
    im=ricava_v(s,f,a,a,IA,IA,pia); idx,_,_,di,_=s.X[f]; ac=s.VD&s.STE; return im,s.fuori|(di<3.5 if not ac.any() else cv2.distanceTransform((~((idx>0)&~ac)).astype(np.uint8),cv2.DIST_L2,3)<3.5)
def controlla(d,S,s,f,im,inc,file):
    C=S.cycles; w,h=W//5,H//5; S.render.resolution_x,S.render.resolution_y=w,h; S.render.use_border=False; C.samples=max(8,round(d['camp']*.75)); C.adaptive_threshold=.05; C.denoising_quality,C.denoising_prefilter='BALANCED','ACCURATE'; S.render.filepath=file; bpy.ops.render.render(write_still=True); L=cv2.imread(file).astype(np.float32); P_=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32); K3=np.ones((3,3),np.uint8)
    ok=cv2.resize(inc.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)<.01; rg=(cv2.dilate(P_,K3)-cv2.erode(P_,K3)).max(2); vb=(ok&(rg<40)).astype(np.float32); D=L-P_; g=lambda X: cv2.GaussianBlur(X,(0,0),3.5); m=g(D*vb[...,None])/np.maximum(g(vb),.02)[...,None]*np.clip(g(vb)*8,0,1)[...,None]
    R=cv2.blur(np.abs(D-m).max(2),(3,3)); ma=cv2.morphologyEx((ok&(R>np.where(rg<40,SOG_C,SOG_C*2.2))).astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); s.da_rifare=float(ma.mean()); s.schiarito=float(np.abs(m).mean())
    ac=getattr(s,'VD',None); ac=np.zeros((H,W),bool) if ac is None else ac; ac=ac|(s.tr if getattr(s,'tr',None) is not None else False)
    if ac.any(): aq=cv2.resize(ac.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)>.5; ma|=(cv2.dilate(cv2.morphologyEx((ok&aq&(cv2.blur(np.abs(D).max(2),(3,3))>SOG_A)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2),np.uint8)),K3)); m[aq]=np.clip(m[aq],-SOG_A,SOG_A); s.da_rifare=float(ma.mean())
    o=im.astype(np.float32)+cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR); return np.clip(o+.5,0,255).astype(np.uint8),inc|(cv2.resize(ma,(W,H),interpolation=cv2.INTER_NEAREST)>0)
SOG_C=11.
_sr_=open('/home/claude/corso/blender_prova/ricalco.py').read(); _sr_=_sr_[_sr_.index('def calcola_incerti'):]
for _a,_b in (('def calcola_incerti','def pezza_nitida'),("S.render.resolution_x,S.render.resolution_y=960,540; C.samples=max(5,round(d['camp']*.75))","S.render.resolution_x,S.render.resolution_y=W,H; C.samples=d['camp']+4"),("'BALANCED','ACCURATE'","'HIGH','ACCURATE'"),("z=cv2.addWeighted(z,1.45,cv2.GaussianBlur(z,(0,0),1.2),-.45,0); o=im","o=im")): assert _sr_.count(_a)==1,_a; _sr_=_sr_.replace(_a,_b)
exec(compile(_sr_,'ombra.py (pezza nitida)','exec'),globals())
def quadro_vero(d,S,s,f,a,V,pia,fermo,file):
    if fermo:
        hL,hB=s.hL,s.hB; s.hL=np.zeros((H,W),bool); s.hB=s.hL.copy(); n_=s.__dict__.get('rho_n'); s.rho_n=-1
        try: im,inc=da_uno(s,f,0,pia,pia)
        finally: s.hL,s.hB=hL|s.hL,hB|s.hB; s.rho_n=-1
    else: im,inc=da_uno(s,f,a,V[a],pia)
    im,inc=controlla(d,S,s,f,im,inc,file); return (pezza_nitida if fermo else calcola_incerti)(d,S,s,im,inc,file) if inc.any() else (im,0.)
def aggancia_ombra(): Ricalco.mappa=_mappa_v; Ricalco.ricava_p=_ricava_scelta
