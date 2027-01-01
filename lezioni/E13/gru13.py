# LA TELECAMERA SALE E SCENDE senza tagli: da sotto al lavello (fine della ripresa del sifone) fino alle due vasche piene (inizio del filmato dei tappi), e ritorno.  QUALE=su|giu NOME=… SOLI=0,0.5,1 … python3 giri.py E13 esegui …/gru13.py
import math,os,time
N_GRU=46; QU=os.environ['QUALE']; NO=os.environ['NOME']; OU=OUT+NO+'/'; os.makedirs(OU,exist_ok=True); LW,LH=[int(x) for x in os.environ.get('RIS','1280x720').split('x')]; CAMP_=int(os.environ.get('CAMPI','64')); TMG=TMP+f'gru_{os.getpid()}'; FF_=[float(x) for x in os.environ['SOLI'].split(',')]
A_=((.10,-8.95,-1.05),(-.12,-.45,-5.36),41.5); B_=((-1.3,-8.4,8.0),(-1.9,0.,-.57),40.) if QU!='giu1' else ((.30,-7.7,7.3),(-.95,.80,.42),41.5)
def strada(i):
    u=i/(N_GRU-1); e=u*u*u*(u*(6*u-15)+10); u=1-e if QU.startswith('giu') else e; P,T_=[[a*(1-u)+b*u for a,b in zip(A_[k],B_[k])] for k in (0,1)]; P[1]-=.55*math.sin(math.pi*u); return P,T_,A_[2]*(1-u)+B_[2]*u
def telecamera(i): P,T_,l=strada(i); c=bpy.context.scene.camera; c.location=P; c.rotation_mode='QUATERNION'; c.rotation_quaternion=(Vector(T_)-Vector(P)).to_track_quat('-Z','Y'); c.data.lens=l; c.data.dof.use_dof=False; bpy.context.view_layer.update()
def bordo_basso(i):
    from bpy_extras.object_utils import world_to_camera_view as wv
    telecamera(i); c=bpy.context.scene.camera; y=[]
    for x in np.linspace(-5,5,21):
        for q in (-3.04,-2.88): v=wv(bpy.context.scene,c,Vector((x,q,-1.76))); y.append(1-v.y if v.z>0 else (-9 if strada(i)[0][2]<-1.76 else 9))
    return min(y),max(y)
def scatta_g(file,trasp):
    S=bpy.context.scene; r=S.render; r.resolution_x,r.resolution_y=LW,LH; r.resolution_percentage=100; r.use_border=False; r.film_transparent=trasp; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA' if trasp else 'RGB'; S.cycles.samples=CAMP_; S.cycles.seed=7; S.cycles.use_denoising=True; r.filepath=file; bpy.ops.render.render(write_still=True)
t0=time.time(); V_={}
for lato in ('sotto','sopra'):
    REG.clear(); pulisci()
    if lato=='sotto': exec(compile(open('/home/claude/corso/lezioni/E13/mh13.py').read(),'mh13.py','exec'),_U4); R['e13_mh']=_U4['R']['e13_mh']; avvolgi_vero(R,'E13'); d=prendi('e13_mh'); d['anim'](0 if QU=='giu1' else 2498)
    else:
        if QU=='giu1': d=prendi('e04_k1'); d['anim'](50.*PASSO)
        else:
            exec(compile(open('/home/claude/corso/lezioni/E04/mani_mh.py').read(),'mani_mh.py','exec'),globals()); avvolgi_vero(R,'E04'); d=prendi('e04_tappi'); d['anim'](0 if QU=='su' else 253)
            m_,_=mat('frontale_u',c=(.60,.57,.52),r=.45)      # il frontale del mobile, uguale a quello della prima discesa
            for x_ in (-9.0,-4.65,-.30,4.05,8.4): o=scatola('frontale',(x_,-2.96,-1.09),(4.32,.16,1.34),m_,.02); o['nome']='mobile'
        po=scatola('porta_u',(2.84,-5.02,-3.6),(.20,5.06,7.4),bpy.data.materials.get('frontale_u'),.02); po.is_holdout=True
    motore_clip(LW,LH,CAMP_)
    for i in FF_:
        a,b=bordo_basso(i)
        if not (a<1.75 if lato=='sotto' else b>-.04): continue
        t=time.time(); telecamera(i); V_[(lato,i)]=f'{TMG}_{lato}_{int(i*2):03d}.png'; scatta_g(V_[(lato,i)],lato=='sopra'); print('GRU',NO,lato,i,'bordo',round(a,2),round(b,2),round(time.time()-t,1),'s',flush=True)
for n,i in enumerate(FF_):
    A=cv2.imread(V_[('sotto',i)])[:,:,:3].astype(np.float32) if ('sotto',i) in V_ else None; K_=cv2.imread(V_[('sopra',i)],cv2.IMREAD_UNCHANGED).astype(np.float32) if ('sopra',i) in V_ else None
    if K_ is None: Z=A
    else: al=K_[:,:,3:]/255.; Z=K_[:,:,:3]*al+(A if A is not None else K_[:,:,:3])*(1-al)
    cv2.imwrite(OU+'t.jpg',np.clip(Z,0,255).astype(np.uint8),[1,96]); os.replace(OU+'t.jpg',OU+f'{n:04d}.jpg')
for q in V_.values(): os.path.exists(q) and os.remove(q)
open(OU+'fatto','w').write('gru'); print('GRU',NO,'FATTA',len(FF_),'fotogrammi in',round(time.time()-t0),'s',flush=True)
