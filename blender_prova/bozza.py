
import runpy
m=runpy.run_path(f'/home/claude/corso/lezioni/{LEZ}/scaletta.py'); D={}
def su(im,*f):
    if not im.startswith('foto:'): D.setdefault(im,set()).update(int(x) for x in f)
for _,Q in m['CAPITOLI']:
    for r in Q:
        if r['t']=='V': su(r['img'],r['i'])
        else: su(r['img'],r['a'],int(r['a']+(r['b']-r['a'])*.5),r['b'])
RIFAI=os.environ.get('RIFAI','').split('+')
for nome in D:
    if os.path.exists(OUT+nome+'/fatto') or nome not in R: print('salto',nome,flush=True); continue
    B=f'/tmp/bo/{nome}/'; os.makedirs(B,exist_ok=True); rp=f'/home/claude/corso/lezioni/{nome[:3].upper()}/riprese.py'; vec=lambda q: not os.path.exists(q) or os.path.exists(rp) and os.path.getmtime(q)<os.path.getmtime(rp); fs=[f for f in sorted(D[nome]) if nome in RIFAI or vec(B+f'{f:04d}.jpg')]
    if not fs: continue
    try:
        t=time.time(); pulisci(); d=prendi(nome); S=bpy.context.scene; motore_clip(480,270,4); n=math.ceil(d['n']/PASSO)
        for f in fs:
            d['anim'](min(f,n-1)*PASSO); S.render.filepath=TMP+f'bo_{LEZ}.png'; bpy.ops.render.render(write_still=True); z=cv2.imread(S.render.filepath)
            if f>n-1: cv2.putText(z,f'FUORI: ultimo {n-1}',(150,140),0,.7,(0,0,255),2)
            cv2.imwrite(B+f'{f:04d}.jpg',z,[1,90])
        print(nome,len(fs),'immagini',round(time.time()-t),'s; fotogrammi',n,flush=True)
    except Exception as e: import traceback; print('!!',nome,traceback.format_exc()[-900:],flush=True)
