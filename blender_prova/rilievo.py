

def _rumore(w,h,s,seme,sx=1.,sy=1.):
    g=np.random.default_rng(seme); a=g.standard_normal((max(2,int(h/s/sy)),max(2,int(w/s/sx)))).astype(np.float32); return cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC)
class Rilievo(Disegno):
    E=1.5
    def __init__(s,w,h):
        super().__init__(w,h); s.W2,s.H2=int(w*s.E),int(h*s.E); a,b=s.W2,s.H2; s.u=s.W2/1920.; s.cassa={}; s.cl={}
        s.fondo=cv2.resize(s.muro,(a,b),interpolation=cv2.INTER_AREA).astype(np.float32); Y,X=np.mgrid[0:b,0:a].astype(np.float32); v=1.10-.34*np.clip(np.hypot((X/a-.42)/.75,(Y/b-.36)/.8),0,1.2)**2; s.fondo*=v[...,None]
        s.R=dict(spazz=_rumore(a,b,1.2,1,26,1)*.6+_rumore(a,b,2.5,2,40,1)*.5,grana=_rumore(a,b,1.6,3)*.6+_rumore(a,b,4,4)*.5,cem=_rumore(a,b,1.8,5)*.35+_rumore(a,b,7,6)*.45+_rumore(a,b,34,7)*.7,legno=_rumore(a,b,2.2,8,30,1)*.6+_rumore(a,b,9,9,16,1)*.7,acqua=_rumore(a,b,46,10,2.2,.8)*.7+_rumore(a,b,16,11,3,.8)*.3)
        for o in s.fig: s.cl[o.name]=s.classe(o)
        s.pareti=set(); L=[]
        for z,o,p,t,c in s.pose()+[]:
            q=(p*np.array([s.W2,s.H2],np.float32)).astype(np.float32); (x,y),(l1,l2),an=cv2.minAreaRect(q); an=an if l1>=l2 else an+90; L.append((o.name,x,y,max(l1,l2)+1e-3,min(l1,l2)+1e-3,math.radians(an%180),tuple(c)))
        for i,a in enumerate(L):
            if a[3]/a[4]<2.: continue
            for b in L[i+1:]:
                if a[6]!=b[6] or abs(a[4]-b[4])>.12*a[4] or abs(a[3]-b[3])>.12*a[3] or abs(math.sin(a[5]-b[5]))>.05: continue
                dx,dy=b[1]-a[1],b[2]-a[2]; lu=abs(dx*math.cos(a[5])+dy*math.sin(a[5])); pe=abs(-dx*math.sin(a[5])+dy*math.cos(a[5]))
                if lu<.6*a[3] and 1.2*a[4]<pe<9*a[4]: s.pareti|={a[0],b[0]}
    def classe(s,o):
        m=o.material_slots[0].material; n=m.name.lower(); r,g,b=_emis(m)[:3]; q=(r+g+b)/3; sa=max(r,g,b)-min(r,g,b); p=n[:3]
        if p in('acq','at_','bol','goc','sap') or str(o.get('nome')).startswith('acqua') and not(sa<.09 and q>.8): return 'acqua'
        if n[:4] in('buio',) or p in('vuo',) or n in('int9',) and q<.2: return 'buio'
        if q>.6 and p in('car','mes','fog','pag','fum','pap'): return 'carta'
        if p in('sc3','sc4','sig','no9','si9','ge1','ro1','cor','evi','pen','noc'): return 'segno'
        if p=='leg' or p=='ban': return 'legno'
        if p in('cem','mas','int','mal','sol','sab','ter','cal','clc','mur','par','pav','str','spo') : return 'mattone' if r-b>.24 and q<.45 and p in('mur',) else 'cemento'
        if p in('mat','tet','par','rug') : return 'mattone'
        if p in('pvc','pvt','pti','pla','mul','pex','ppr','tub','pe1','pe2','pe6','pe9','sib','boi','vas','iso','gua') and not(p=='gua'): return 'plastica'
        if p in('gom','ros','gua','oga','sep'): return 'gomma'
        if r>.55 and .34<g<.74 and b<.42 and r-b>.28: return 'metallo'
        if r>.6 and .28<g<.45 and b<.32: return 'metallo'
        if sa<.09 and .34<q<.82: return 'metallo'
        if sa<.09 and q<.16: return 'gomma'
        return 'vernice'
    def forma(s,o,p,t,c,z):
        """prepara un pezzo: ritaglio, colore, maschera, ombra (tenuto in memoria finché non si muove)"""
        k=np.array([s.W2,s.H2],np.float32); q=p*k; x0,y0=np.floor(q.min(0)-26*s.u-3).astype(int); x1,y1=np.ceil(q.max(0)+30*s.u+3).astype(int); x0,y0=max(0,x0),max(0,y0); x1,y1=min(s.W2,x1),min(s.H2,y1)
        if x1-x0<2 or y1-y0<2: return None
        w,h=x1-x0,y1-y0; M=np.zeros((h*2,w*2),np.uint8); a=np.round(((q-[x0,y0])*2-.5)*16).astype(np.int32); [cv2.fillConvexPoly(M,v,255,cv2.LINE_8,4) for v in a[t]]; A=cv2.resize(M,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255.; m=(A>.5).astype(np.uint8)
        if not m.any(): m=(A>.02).astype(np.uint8)
        cl=s.cl[o.name]; u=s.u; D=cv2.distanceTransform(cv2.copyMakeBorder(m,1,1,1,1,cv2.BORDER_CONSTANT,value=0),cv2.DIST_L2,5)[1:-1,1:-1]; R=float(D.max()); C=np.empty((h,w,3),np.float32); C[:]=c; R_={x:y[y0:y1,x0:x1] for x,y in s.R.items()}
        sottile=R<5.2*u; stampa=R<10*u and max(c)<128 and max(c)-min(c)<26 and cl in('segno','vernice'); b_=q[s.B[o.name]] if len(s.B[o.name]) else None; L=np.array([-.52,-.70,.55],np.float32); L/=np.linalg.norm(L); luce=np.ones((h,w),np.float32); spec=np.zeros((h,w),np.float32); solido=None
        if cl!='segno' and not sottile or cl in('metallo','plastica','acqua') and R>2.2*u:
            ar=float(m.sum()); pt=np.argwhere(m)[:,::-1].astype(np.float32); ce,(l1,l2),an=cv2.minAreaRect(pt if len(pt)<20000 else pt[::max(1,len(pt)//20000)]); lo,co=max(l1,l2)+1,min(l1,l2)+1; pieno=ar/(lo*co)
            if lo/co<1.12 and .74<pieno<.83 and cl in('metallo','plastica','vernice','acqua','gomma') and R<150*u: solido='palla'
            elif lo/co>2.1 and pieno>.93 and cl in('metallo','plastica') and 13*u<co<150*u and not o.get('taglio') and o.name not in s.pareti: solido='tubo'
            if o.get('fuso'): solido='fuso'
            if solido:
                Y,X=np.mgrid[0:h,0:w].astype(np.float32); X-=ce[0]; Y-=ce[1]
                if solido=='palla': r=lo/2; nx,ny=X/r,Y/r
                elif solido=='fuso':
                    n_=A.sum(0).astype(np.float32); ys=(A*np.arange(h,dtype=np.float32)[:,None]).sum(0)/np.maximum(n_,1e-3); ok_=np.where(n_>n_.max()*.5)[0]; ia=np.clip(np.arange(w),ok_[0]+2,ok_[-1]-2); hh=np.maximum(n_[ia]/2,1.); ys=ys[ia]; e=np.clip((Y+ce[1]-ys[None])/hh[None],-1,1); hs=cv2.GaussianBlur(hh[None],(0,0),11*u,borderType=cv2.BORDER_REPLICATE)[0]; pd=np.gradient(hs)[None]; nx=-np.repeat(np.clip(pd,-.8,.8)*.75,h,0)*np.sqrt(np.clip(1-e*e,0,1)); ny=e*np.sqrt(1-np.clip(nx*nx,0,.8))
                else: an_=math.radians(an if l1>=l2 else an+90); vx,vy=-math.sin(an_),math.cos(an_); e=np.clip((X*vx+Y*vy)/(co/2),-1,1); nx,ny=e*vx,e*vy
                nz=np.sqrt(np.clip(1-nx*nx-ny*ny,0.,1)); d=nx*L[0]+ny*L[1]+nz*L[2]; luce=.50+.66*np.clip(d,0,1)+.10*np.clip(-ny*0-nz*0+(ny>.6)*(ny-.6),0,1); hv=np.array([L[0],L[1],L[2]+1.]); hv/=np.linalg.norm(hv); sp=np.clip(nx*hv[0]+ny*hv[1]+nz*hv[2],0,1); spec=sp**(38 if cl in('metallo','acqua') else 26)*(.62 if cl in('metallo','acqua') else .34 if cl=='plastica' else .22)
        if cl in('acqua','buio') and not solido:
            if cl=='acqua':
                Y=np.linspace(0,1,h,dtype=np.float32)[:,None]; luce=1.13-.34*np.repeat(Y,w,1)+.035*R_['acqua']; su=((m>0)&(np.r_[np.zeros((max(1,round(2.2*u)),w),np.uint8),m[:-max(1,round(2.2*u))]]==0)).astype(np.float32); su=cv2.GaussianBlur(su,(0,0),1.0*u); spec=su*(.55 if R>8*u else .3)
            f=1-A; dx,dy=round(5*u),round(8*u); g=cv2.GaussianBlur(np.pad(f,((dy,0),(dx,0)),constant_values=1.)[:h,:w],(0,0),7*u); luce=luce*(1-(.40 if cl=='acqua' else .72)*np.clip(g*1.25,0,1)*(R>9*u))
        elif not solido and cl!='segno' and R>1.6*u and not stampa:
            bw=float(np.clip(R*.38,1.5*u,(7.5 if cl!='carta' else 2.2)*u)); H=np.clip(D/bw,0,1); H=np.sqrt(np.clip(1-(1-H)**2,0,1)); H=cv2.GaussianBlur(H,(0,0),.9*u); gx=cv2.Sobel(H,cv2.CV_32F,1,0,ksize=3)*bw/8*1.2; gy=cv2.Sobel(H,cv2.CV_32F,0,1,ksize=3)*bw/8*1.2; no=np.sqrt(gx*gx+gy*gy+1); d=(-gx*L[0]*-1*-1-gy*L[1]*-1*-1+L[2])/no; kb={'metallo':.95,'plastica':.75,'vernice':.75,'cemento':.55,'mattone':.6,'legno':.6,'gomma':.6,'carta':.35}.get(cl,.6); luce=1+kb*(d-L[2]); spec=np.clip(d-.82,0,1)*{'metallo':1.5,'plastica':.8,'vernice':.8,'gomma':.3}.get(cl,0.)
            Y,X=np.mgrid[0:h,0:w].astype(np.float32); luce*=1.05-.10*((Y+y0)/s.H2)-.04*((X+x0)/s.W2)
        if cl=='metallo': luce=luce*(1+.045*R_['spazz']); C*=1.03
        elif cl=='cemento': luce=luce*(1+.075*R_['cem'])
        elif cl=='mattone': luce=luce*(1+.085*R_['cem']+.03*R_['grana'])
        elif cl=='legno': luce=luce*(1+.10*R_['legno'])
        elif cl=='gomma': luce=luce*(1+.035*R_['grana'])
        elif cl=='carta': luce=luce*(1+.012*R_['grana'])
        elif cl in('plastica','vernice'): luce=luce*(1+.010*R_['grana'])
        C=C*luce[...,None]+255*spec[...,None]; al=A*(.90 if cl=='acqua' and not sottile else 1.); om=None
        if (cl not in('acqua','buio') or solido=='palla') and not stampa:
            f=min(1.,R/(9*u)); so,sf=(10*u*f+1.2*u),(7*u*f+1.0*u)
            if o.get('fermo_ombra'): so,sf=so*.6,sf*.6
            dx,dy=round(so*.62),round(so); g=np.pad(A,((dy,0),(dx,0)))[:h,:w]; om=cv2.GaussianBlur(g,(0,0),sf)*(.50 if cl!='segno' else .34)
        return x0,y0,x1,y1,np.clip(C,0,255),al,om
    def quadro(s):
        I=s.fondo.copy(); usati=set()
        for z,o,p,t,c in s.pose():
            k=(o.name,round(float(p.sum()),5),round(float((p*p[::-1]).sum()),5),round(float(p[0,0]),5)); f=s.cassa.get(k)
            if f is None and k not in s.cassa: f=s.cassa[k]=s.forma(o,p,t,c,z)
            usati.add(k)
            if f is None: continue
            x0,y0,x1,y1,C,al,om=f; Q=I[y0:y1,x0:x1]
            if om is not None: Q*=(1-om)[...,None]
            Q+=(C-Q)*al[...,None]
        for k in [k for k in s.cassa if k not in usati]: s.cassa.pop(k)
        return cv2.resize(np.clip(I,0,255).astype(np.uint8),(s.w,s.h),interpolation=cv2.INTER_AREA)
