





KM_MP=1.6
class ManoPenna:
    def __init__(s,S,G,d,n,D,pia,altri,base=None,camp=None):
        s.S,s.G,s.D,s.altri,s.base=S,list(G),D,list(altri),base; s.radice=G[0].parent; s.camp=camp or d.get('camp_mano') or max(24,d.get('lastra',30)); s.L=[]; s.K=[]
        s.st=[]
        for t in range(2*n): d['anim'](t/2*PASSO); bpy.context.view_layer.update(); s.L.append(s.radice.matrix_world.copy()); s.st.append(tuple(bool(q.hide_render) for q in s.G))
        T=np.array([tuple(M.translation) for M in s.L]); s.y0=float(T[:,2].min()); giu=T[:,2]-s.y0<.012; pas=np.r_[9.,np.linalg.norm(np.diff(T,axis=0),axis=1),9.]; su_=(~giu)&((pas[:-1]<1e-4)|(pas[1:]<1e-4))
        M0=s.L[0].copy(); IM=np.linalg.inv(np.array(s.radice.matrix_world)); rg=np.random.default_rng(3); Q={}
        for q in s.G:
            if q.type!='MESH' or q.name.startswith('peli'): continue
            V=np.empty(len(q.data.vertices)*3,np.float32); q.data.vertices.foreach_get('co',V); A=IM@np.array(q.matrix_world); Q[q.name]=V.reshape(-1,3)@A[:3,:3].T+A[:3,3]
        m=max(Q.values(),key=len); s.Q=np.r_[[[0,0,0],[0,0,.45],[0,0,1.3]],m[rg.choice(len(m),160,False)]]; s.pq=np.r_[[60.,12.,6.],np.ones(160)]
        s.tutti={z: np.concatenate([Q[q.name] for q,h in zip(s.G,z) if not h and q.name in Q] or [np.zeros((1,3))]) for z in set(s.st)}

        den=[]
        for M,z in zip(s.L,s.st): p=s._pix(s._mondo(M,s.tutti[z][::7])); den.append(bool(((p[:,0]>-6)&(p[:,0]<W+6)&(p[:,1]>-6)&(p[:,1]<H+6)).any()))
        s.fuori=[not x for x in den]; sc=np.full(2*n,-1); C=[]; i=0
        def va(k,P,z): dx,dy=(P-C[k][:2]).T; return C[k][2]==z and C[k][3]==s.y0 and float(np.hypot(dx,1.5*dy).max())<.50 and s._ci_sta(C[k][:2],P)
        while i<2*n:
            if su_[i] and not s.fuori[i]:
                j=i
                while j+1<2*n and su_[j+1] and pas[j+1]<1e-4: j+=1
                k=next((k for k in range(len(C)) if C[k][2]==s.st[i] and np.linalg.norm(T[i]-np.array((C[k][0],C[k][1],C[k][3])))<.02),None)
                if k is None: C.append((*T[i,:2],s.st[i],float(T[i,2]))); k=len(C)-1
                sc[i:j+1]=k; i=j+1; continue
            if not giu[i] or s.fuori[i]: i+=1; continue
            j=i
            while j+1<2*n and giu[j+1] and not s.fuori[j+1] and s.st[j+1]==s.st[i]: j+=1
            P=T[i:j+1,:2]; l=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))] if len(P)>1 else np.zeros(1); lar=float(np.hypot(*(P.max(0)-P.min(0)))); np_=max(1,math.ceil(lar/.95)); di=np.minimum(np_-1,((P[:,0]-P[:,0].min())/max(1e-6,np.ptp(P[:,0]))*np_).astype(int)) if np_>1 else np.zeros(len(P),int)
            for u in range(np_):
                ix=np.where(di==u)[0]
                if not len(ix): continue
                k=next((k for k in range(len(C)) if va(k,P[ix],s.st[i])),None)
                if k is None: C.append((*((P[ix].min(0)+P[ix].max(0))/2),s.st[i],s.y0)); k=len(C)-1
                sc[i+ix]=k
            i=j+1
        for z in set(s.st):
            v=[t for t in range(2*n) if not s.fuori[t] and s.st[t]==z]
            if v and not any(c[2]==z for c in C): C.append((*T[v[len(v)//2],:2],z,s.y0))
        for t in np.where(sc<0)[0]:
            u=[k for k in range(len(C)) if C[k][2]==s.st[t]] or list(range(len(C))); o=[k for k in u if s._ci_sta(C[k][:2],T[t:t+1,:2])] or [min(u,key=lambda k: C[k][0]-C[k][1])]; sc[t]=min(o,key=lambda k: float(np.hypot(*(T[t,:2]-np.array(C[k][:2])))))
        E=np.zeros((2*n+2,len(C)),np.float32); E[1:-1][np.arange(2*n),sc]=1; E[0],E[-1]=E[1],E[-2]; s.pesi=(E[:-2]+2*E[1:-1]+E[2:])/4; s.C=C
        s.piab=None; print('mano e penna:',len(C),'posti per',2*n,'mezzi fotogrammi',flush=True)
        for c in C: M=M0.copy(); M.translation=(float(c[0]),float(c[1]),float(c[3])); s.K.append(s._posto(M,c[2],float(c[3])))
    def _mondo(s,M,Q): A=np.array(M); return Q@A[:3,:3].T+A[:3,3]
    def _pix(s,P):
        c=s.S.camera; R=np.array(c.matrix_world.normalized().inverted()); q=P@R[:3,:3].T+R[:3,3]; k=c.data.lens/c.data.sensor_width; z=np.maximum(1e-3,-q[:,2]); return np.c_[(.5+q[:,0]/z*k)*W,(.5-q[:,1]/z*k*W/H)*H]
    def _ci_sta(s,c,P):
        z=np.zeros((len(P)+1,3)); z[:,2]=s.y0; z[0,:2]=c; z[1:,:2]=P; q=s._pix(z); return bool((q[0,0]-q[1:,0]).max()<(KM_MP-1)/2*W*.92 and (q[0,1]-q[1:,1]).max()<(KM_MP-1)/2*H*.92)
    def _gira(s,piena,camp,reg,rgba):
        S=s.S; r=S.render; C=S.cycles; ca=S.camera.data; im=r.image_settings; v=(ca.sensor_width,r.film_transparent,im.color_mode); w,h=(W,H) if piena else (W//2,H//2); r.resolution_x,r.resolution_y=round(w*KM_MP),round(h*KM_MP); ca.sensor_width=v[0]*KM_MP; r.film_transparent=rgba; im.color_mode='RGBA' if rgba else 'RGB'; C.samples=camp; C.adaptive_threshold=.03 if piena else .05; C.denoising_quality,C.denoising_prefilter=('HIGH','ACCURATE') if piena else ('BALANCED','ACCURATE')
        r.use_border=r.use_crop_to_border=True; X,Y=r.resolution_x,r.resolution_y; x0,x1,y0,y1=max(0,int(reg[0]*X)//2*2),min(X,-(-math.ceil(reg[1]*X)//2)*2),max(0,int(reg[2]*Y)//2*2),min(Y,-(-math.ceil(reg[3]*Y)//2)*2); r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=(x0+.2)/X,min(1,(x1+.2)/X),(Y-y1+.2)/Y,min(1,(Y-y0+.2)/Y); r.filepath=s.D+'mano.png'
        try: bpy.ops.render.render(write_still=True)
        finally: ca.sensor_width,r.film_transparent,im.color_mode=v
        z=cv2.imread(s.D+'mano.png',cv2.IMREAD_UNCHANGED); os.remove(s.D+'mano.png'); z=cv2.resize(z,(x1-x0,y1-y0)) if z.shape[:2]!=(y1-y0,x1-x0) else z; return z.astype(np.float32),x0,y0
    def _posto(s,M,z_,h_):
        S=s.S; s.base and s.base(); s.radice.matrix_world=M; via={q:q.hide_render for q in s.altri+s.G}; [setattr(q,'hide_render',True) for q in s.altri]; [setattr(q,'hide_render',h) for q,h in zip(s.G,z_)]; bpy.context.view_layer.update()
        p=s._pix(s._mondo(M,s.tutti[z_])); e=(KM_MP-1)/2; X=(p[:,0]/W+e)/KM_MP; Y=(p[:,1]/H+e)/KM_MP; cl=lambda v: float(np.clip(v,0,1)); g={q.name for q in s.G}; vc={q:q.visible_camera for q in S.objects if q.type=='MESH' and q.name not in g}; [setattr(q,'visible_camera',False) for q in vc]
        try: z,x0,y0=s._gira(True,s.camp,(cl(X.min()-.008),cl(X.max()+.008),cl(Y.min()-.012),cl(Y.max()+.012)),True)
        finally: [setattr(q,'visible_camera',v) for q,v in vc.items()]
        al=z[...,3]/255.; im=np.dstack([z[...,:3]*al[...,None],al*255.]); re=(cl(X.min()-.085),cl(X.max()+.06),cl(Y.min()-.10),cl(Y.max()+.10)); A,xa,ya=s._gira(False,max(16,s.camp//2),re,False); [setattr(q,'hide_render',True) for q in s.G]
        if s.piab is None: s.piab=s._gira(False,max(24,s.camp),(0,1,0,1),False)[0]
        [setattr(q,'hide_render',v) for q,v in via.items()]; h,w=A.shape[:2]; B=s.piab[ya:ya+h,xa:xa+w]; m=np.zeros((round(H*KM_MP),round(W*KM_MP)),np.float32); m[y0:y0+al.shape[0],x0:x0+al.shape[1]]=al; m=cv2.resize(m,(round(W//2*KM_MP),round(H//2*KM_MP)),interpolation=cv2.INTER_AREA)[ya:ya+h,xa:xa+w]; f=(m<.004).astype(np.float32); f=cv2.erode(f,np.ones((3,3),np.uint8)); ra=np.clip(A/np.maximum(5.,B),.2,1.04); b=lambda q,k: cv2.GaussianBlur(q,(0,0),k); n1,n2,n3=b(f,1.3),b(f,5.),b(f,22.); o=[b(ra*f[...,None],k)/np.maximum(1e-4,n_)[...,None] for k,n_ in ((1.3,n1),(5.,n2),(22.,n3))]; t1=np.clip(n1*2.2-.2,0,1)[...,None]; t2=np.clip(n2*5-.2,0,1)[...,None]; om=o[0]*t1+(o[1]*t2+np.where((n3<1e-3)[...,None],1.,o[2])*(1-t2))*(1-t1)
        q_=16; bo=np.ones((h,w),np.float32); bo[:q_]=0; bo[-q_:]=0; bo[:,:q_]=0; bo[:,-q_:]=0; bo=b(np.pad(bo,20,mode='edge'),6.)[20:-20,20:-20]; om=1+(om-1)*bo[...,None]
        return dict(M=M,im=np.clip(im+.5,0,255).astype(np.uint8),x=x0,y=y0,om=((om-1)*4096).astype(np.int16),xo=xa,yo=ya,p=s._pix(s._mondo(M,s.Q)),t=s._terra(M,h_),h=h_)
    def _terra(s,M,h_): t=M.translation; return s._pix(np.array([(t.x+a,t.y+b,h_) for a,b in ((-1.,-1.),(1.,-1.),(1.,1.),(-1.,1.))]))
    def metti(s,z,f=None):
        t=int(np.clip(round(f/PASSO*2),0,len(s.L)-1))
        if s.fuori[t]: return z
        M=s.L[t]; pt=s._pix(s._mondo(M,s.Q)); al=np.zeros((H,W),np.float32); P=np.zeros((H,W,3),np.float32); om=np.zeros((H,W,3),np.float32); e=(KM_MP-1)/2
        for q,w in zip(s.K,s.pesi[t]):
            if w<=.01: continue
            U=np.c_[q['p'],np.ones(len(pt))]*s.pq[:,None]**.5; X=np.linalg.lstsq(U,pt*s.pq[:,None]**.5,rcond=None)[0].T; X[:,2]+=pt[0]-X@np.r_[q['p'][0],1.]
            A=X@np.array([[1,0,q['x']-e*W],[0,1,q['y']-e*H],[0,0,1.]]); u=cv2.warpAffine(q['im'],A,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=0).astype(np.float32); al+=w*u[...,3]/255.; P+=w*u[...,:3]
            Mo=cv2.getPerspectiveTransform(q['t'].astype(np.float32),s._terra(M,q['h']).astype(np.float32))@np.array([[2,0,2*q['xo']-e*W+.5],[0,2,2*q['yo']-e*H+.5],[0,0,1.]]); om+=w*cv2.warpPerspective(q['om'].astype(np.float32)/4096.,Mo,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
        al=np.clip(al,0,1); return np.clip(z*(1+om)*(1-al)[...,None]+P,0,255)
if 'fai_penna' in globals() and not getattr(globals()['fai_penna'],'con_mano',0):
    _fai_penna_mp=fai_penna
    def fai_penna(S,G,d,n,D,rendi,pia,altri,K=4,base=None,carta=None): return ManoPenna(S,G,d,n,D,pia,altri,base) if d.get('mano_penna') else _fai_penna_mp(S,G,d,n,D,rendi,pia,altri,K,base,carta)
    fai_penna.con_mano=1
