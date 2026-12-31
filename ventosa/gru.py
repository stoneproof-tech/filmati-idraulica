

import math,os,time,json
N_GRU=40; QU=os.environ['QUALE']; NO=os.environ['NOME']; DA,AA=int(os.environ.get('DA','0')),int(os.environ.get('A',str(N_GRU-1))); OU=OUT+NO+'/'; os.makedirs(OU,exist_ok=True); LW,LH=int(os.environ.get('LARGO','1280')),int(os.environ.get('LARGO','1280'))*9//16; CAMP_=int(os.environ.get('CAMP','32')); U4=_U4; TMG=TMP+f'gru_{os.getpid()}'
CA_=((.10,-8.95,-1.05),(-.12,-.45,-5.36),41.5); CK_=U4['CK_']
def strada(i):
    u=i/(N_GRU-1); e=u*u*u*(u*(6*u-15)+10); u=1-e if QU.startswith('giu') else e; P,T_=[[a*(1-u)+b*u for a,b in zip(CA_[k],CK_[k])] for k in (0,1)]; P[1]-=.55*math.sin(math.pi*u); return P,T_
FF_=[x/2 for x in range(2*DA,2*AA+1) if x%2==0 or x<2*AA]; FF_=[float(x) for x in os.environ['SOLI'].split(',')] if os.environ.get('SOLI') else FF_; FF_=[f for f in FF_ if not os.path.exists(OU+(f'{int(f)-DA:04d}.jpg' if f==int(f) else f'{int(f)-DA:04d}m.jpg'))]
def telecamera(i): P,T_=strada(i); c=bpy.context.scene.camera; c.location=P; c.rotation_mode='QUATERNION'; c.rotation_quaternion=(Vector(T_)-Vector(P)).to_track_quat('-Z','Y'); c.data.lens=CA_[2]; c.data.dof.use_dof=False; bpy.context.view_layer.update()
def bordo_basso(i):
    from bpy_extras.object_utils import world_to_camera_view as wv
    telecamera(i); c=bpy.context.scene.camera; y=[]
    for x in np.linspace(-5,5,21):
        for q in (-3.04,-2.88): v=wv(bpy.context.scene,c,Vector((x,q,-1.76))); y.append(1-v.y if v.z>0 else (-9 if strada(i)[0][2]<-1.76 else 9))
    return min(y),max(y)
def scatta(S,file,trasp):
    r=S.render; r.resolution_x,r.resolution_y=LW,LH; r.resolution_percentage=100; r.use_border=False; r.film_transparent=trasp; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA' if trasp else 'RGB'; S.cycles.samples=CAMP_; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.03; S.cycles.use_denoising=True; r.filepath=file; bpy.ops.render.render(write_still=True); return cv2.imread(file,cv2.IMREAD_UNCHANGED)
t0=time.time(); V_={}
for lato in ('sotto','sopra'):
    REG.clear(); pulisci()
    if lato=='sotto':
        F_=U4['FETTE_']; q=0. if QU=='giu1' else U4['TR0_']-1.; k=max(j for j,(a,b) in enumerate(F_) if a<=q); nome=f'e04_u{k:02d}'; d=prendi(nome); d['anim']((q-F_[k][0])*PASSO)
    else: nome='e04_k1' if QU=='giu1' else 'e04_k2'; d=prendi(nome); d['anim']((50. if QU=='giu1' else 0. if QU=='su' else U4['KT_']['fine'])*PASSO); po=scatola('porta_u',(2.84,-5.02,-3.6),(.20,5.06,7.4),bpy.data.materials.get('frontale_u'),.02); po.is_holdout=True
    S=bpy.context.scene; motore_clip(LW,LH,d['camp'])
    if d.get('esposizione'): S.view_settings.exposure=d['esposizione']
    for i in FF_:
        a,b=bordo_basso(i)
        if lato=='sotto': serve=a<1.75
        else: serve=b>-.04
        if not serve: continue
        if lato=='sopra' and QU=='giu2': U4['getto_posa'](d['banco'],1.,-1.84,(U4['KT_']['fine']+i)*1.25)
        telecamera(i); t=time.time(); V_[(lato,i)]=f'{TMG}_{lato}_{int(i*2):03d}.png'; scatta(S,V_[(lato,i)],lato=='sopra'); print('GRU',NO,lato,i,'bordo',round(a,2),round(b,2),round(time.time()-t,1),'s',flush=True)
for i in FF_:
    A_=cv2.imread(V_[('sotto',i)])[:,:,:3].astype(np.float32) if ('sotto',i) in V_ else None; K_=cv2.imread(V_[('sopra',i)],cv2.IMREAD_UNCHANGED).astype(np.float32) if ('sopra',i) in V_ else None
    if K_ is None: Z=A_
    else: al=K_[:,:,3:]/255.; Z=K_[:,:,:3]*al+(A_ if A_ is not None else K_[:,:,:3])*(1-al)
    j=int(i)-DA; cv2.imwrite(OU+'t.jpg',np.clip(Z,0,255).astype(np.uint8),[1,95]); os.replace(OU+'t.jpg',OU+(f'{j:04d}.jpg' if i==int(i) else f'{j:04d}m.jpg'))
for q in V_.values(): os.path.exists(q) and os.remove(q)
open(OU+'fatto','w').write('gru'); print('GRU',NO,'FATTA',len(FF_),'fotogrammi in',round(time.time()-t0),'s',flush=True)
