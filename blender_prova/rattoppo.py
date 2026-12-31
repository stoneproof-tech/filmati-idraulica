


import glob,re
_ZZ=[]; _imp_=importa
def importa(*a,**k): z=_imp_(*a,**k); _ZZ.append(z); return z
n_=os.environ['RIP']; chi=os.environ['CHI'].split(','); gi=float(os.environ.get('GIRI','-.25')); D_=OUT+n_+'/'; pulisci(); d=prendi(n_,True); n=math.ceil(d['n']/PASSO); S=bpy.context.scene; motore_clip(W,H,d['camp']); C=S.cycles; d['anim'](float(os.environ.get('F0','0'))*PASSO)
if d.get('esposizione'): S.view_settings.exposure=d['esposizione']
Z=[o for o in _ZZ if chi[0] in o.P][-1]; Ob=[o for c in chi for o in Z.oggetti(c)]
r=riquadro(S,Ob,.012,(0,0,0,0)); x0,x1,y0,y1=max(0,int(r[0]*W)-6),min(W,int(r[1]*W)+6),max(0,int((1-r[3])*H)-6),min(H,int((1-r[2])*H)+6); print('riquadro',x0,x1,y0,y1)
S.render.resolution_x,S.render.resolution_y=W,H; C.samples=48; C.adaptive_threshold=.01; C.denoising_quality='HIGH'; C.denoising_prefilter='ACCURATE'; S.render.use_border=True; S.render.use_crop_to_border=True; S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y=(x0+.2)/W,min(1,(x1+.2)/W),(H-y1+.2)/H,min(1,(H-y0+.2)/H)
def foto_(nome): S.render.filepath=D_+nome; bpy.ops.render.render(write_still=True); z=cv2.imread(D_+nome); os.remove(D_+nome); return z
a=foto_('rt_a.png'); [Z.muovi(c,giri=gi) for c in chi]; b=foto_('rt_b.png'); a,b=[cv2.resize(q,(x1-x0,y1-y0)) if q.shape[:2]!=(y1-y0,x1-x0) else q for q in (a,b)]
dif=cv2.absdiff(a,b).max(2); k=(cv2.GaussianBlur(dif,(0,0),1.2)>7).astype(np.uint8); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); k=cv2.dilate(k,np.ones((7,7),np.uint8)); m=cv2.GaussianBlur(k.astype(np.float32),(0,0),2.2); m[0,:]=m[-1,:]=0; m[:,0]=m[:,-1]=0; m=m[...,None]
J=sorted(q for q in glob.glob(D_+'*.jpg') if re.search(r'/\d{4}m?\.jpg$',q)); da_,a_=[int(x) for x in os.environ.get('TRA','0,9999').split(',')]; J=[q for q in J if da_<=int(re.search(r'/(\d{4})m?\.jpg$',q).group(1))<=a_]; f0_=int(os.environ.get('F0','0')); r0=cv2.imread(D_+f'{f0_:04d}.jpg')[y0:y1,x0:x1]; fatti=[]; no=[]; gu=cv2.GaussianBlur(r0,(0,0),3.0)
for q in J:
    I_=cv2.imread(q); z=I_[y0:y1,x0:x1]; e=cv2.absdiff(cv2.GaussianBlur(z,(0,0),3.0),gu).max(2)
    if (e[k>0]>30).mean()>.03: no.append(q[-9:-4]); continue
    o=z.astype(np.float32); lum=(o[k==0].mean(0)-a[k==0].astype(np.float32).mean(0)) if (k==0).sum()>50 else 0
    I_[y0:y1,x0:x1]=np.clip(o*(1-m)+(b.astype(np.float32)+lum)*m+.5,0,255).astype(np.uint8); cv2.imwrite(D_+'tmp.jpg',I_,[1,95]); os.replace(D_+'tmp.jpg',q); fatti.append(q[-9:-4])
open(D_+'rattoppo.txt','a').write(f"{os.environ['CHI']} {gi} fatti {len(fatti)} no {no}\n"); print(n_,'corretti',len(fatti),'non toccati (ci passa qualcosa davanti)',no)
w=np.hstack([r0,cv2.imread(D_+f'{f0_:04d}.jpg')[y0:y1,x0:x1]]); cv2.imwrite(f'/tmp/rt_{n_}.jpg',cv2.resize(w,None,fx=max(1,int(500/w.shape[1]*2)),fy=max(1,int(500/w.shape[1]*2)),interpolation=cv2.INTER_CUBIC),[1,92])
