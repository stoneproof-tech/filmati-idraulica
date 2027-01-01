# gira i fotogrammi scelti del filmato dei due tappi.  SOLI=0,18,36 NOME=tappi_a CAMPI=64 VERO=1 CONSEGNATA=1 python3 giri.py E04 esegui /home/claude/corso/lezioni/E04/tappi_gira.py
exec(compile(open('/home/claude/corso/lezioni/E04/mani_mh.py').read(),'mani_mh.py','exec'),globals()); avvolgi_vero(R,'E04')
import time
S_=sorted({int(x) for x in os.environ['SOLI'].split(',')}); NM=os.environ.get('NOME','tappi_prova'); CA=int(os.environ.get('CAMPI','64')); W_,H_=[int(x) for x in os.environ.get('RIS','1280x720').split('x')]; D_=OUT+NM+'/'; os.makedirs(D_,exist_ok=True); png=bool(os.environ.get('PNG'))
pulisci(); d=prendi('e04_tappi'); S=bpy.context.scene; motore_clip(W_,H_,CA); S.cycles.seed=7; t0=time.time()
for i,k in enumerate(S_):
    q=D_+(f'{k:04d}' if os.environ.get('NUMERI') else f'{i:04d}'); q+='.png' if png else '.jpg'
    if os.path.exists(q) and not os.environ.get('RIFAI'): continue
    d['anim'](k); 
    if os.environ.get('SALVA'): bpy.ops.wm.save_as_mainfile(filepath=os.environ['SALVA']+f'_{k:04d}.blend',copy=True)
    if CA>0:
        S.render.filepath=TMP+f'tg_{os.getpid()}.png'; bpy.ops.render.render(write_still=True); z=cv2.imread(S.render.filepath); cv2.imwrite(q+'.t'+q[-4:],z,[] if png else [1,96]); os.replace(q+'.t'+q[-4:],q)
    print('TAPPI fotogramma',k,'->',os.path.basename(q),round(time.time()-t0),'s',flush=True)
open(D_+'fatto','w').write('1')
