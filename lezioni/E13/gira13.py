# gira i fotogrammi scelti del filmato del sifone.  SOLI=0,18,36 NOME=s13_a CAMPI=64 RIS=1280x720 VERO=1 CONSEGNATA=1 python3 giri.py E13 esegui /home/claude/corso/lezioni/E13/gira13.py
exec(compile(open('/home/claude/corso/lezioni/E13/mh13.py').read(),'mh13.py','exec'),_U4); _U4['avvolgi_vero'](R,'E04') if 'avvolgi_vero' in _U4 and False else None; R['e13_mh']=_U4['R']['e13_mh']; avvolgi_vero(R,'E13')
import time
S_=sorted({int(x) for x in os.environ['SOLI'].split(',')}); NM=os.environ.get('NOME','s13_prova'); CA=int(os.environ.get('CAMPI','64')); W_,H_=[int(x) for x in os.environ.get('RIS','1280x720').split('x')]; D_=OUT+NM+'/'; os.makedirs(D_,exist_ok=True); png=bool(os.environ.get('PNG'))
pulisci(); d=prendi('e13_mh'); S=bpy.context.scene; motore_clip(W_,H_,CA); S.cycles.seed=7; t0=time.time()
if os.environ.get('ZOOM'):                                 # un pezzo del quadro più grande e più nitido: ZOOM=cx,cy,quanto (cx,cy da 0 a 1, y dall'alto)
    cx_,cy_,z_=[float(x) for x in os.environ['ZOOM'].split(',')]; r_=S.render; r_.resolution_x,r_.resolution_y=int(round(W_*z_)),int(round(H_*z_)); r_.use_border=r_.use_crop_to_border=True; r_.border_min_x,r_.border_max_x,r_.border_min_y,r_.border_max_y=cx_-.5/z_,cx_+.5/z_,1-cy_-.5/z_,1-cy_+.5/z_
for i,k in enumerate(S_):
    q=D_+(f'{k:04d}' if os.environ.get('NUMERI') else f'{i:04d}'); q+='.png' if png else '.jpg'
    if os.path.exists(q) and not os.environ.get('RIFAI'): continue
    d['anim'](k)
    if CA>0:
        S.render.filepath=TMP+f'tg_{os.getpid()}.png'; bpy.ops.render.render(write_still=True); z=cv2.imread(S.render.filepath); cv2.imwrite(q+'.t'+q[-4:],z,[] if png else [1,96]); os.replace(q+'.t'+q[-4:],q)
    print('SIFONE fotogramma',k,'->',os.path.basename(q),round(time.time()-t0),'s',flush=True)
open(D_+'fatto','w').write('1')
