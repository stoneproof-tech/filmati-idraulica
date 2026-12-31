


import faulthandler; faulthandler.enable()
import sys; sys.path[:0]=['/home/claude/corso/blender_prova','/home/claude/corso/acqua','/home/claude/corso/fabbrica']; LEZ,CHE,*A=sys.argv[1:]; sys.argv=['gira.py']; g=globals();

def _libera():
    try:
        d='/sys/fs/cgroup/memory'+next(l.split(':',2)[2].strip() for l in open('/proc/self/cgroup') if ':memory:' in l)+'/'; q=dict(x.split() for x in open(d+'memory.stat'))
        return (int(open(d+'memory.limit_in_bytes').read())-int(open(d+'memory.usage_in_bytes').read())+int(q['total_inactive_file'])+int(q['total_active_file']))//1048576
    except Exception: return next(int(x.split()[1])//1024 for x in open('/proc/meminfo') if x.startswith('MemAvailable'))
def _vivo(p):
    try: return open(f'/proc/{p}/stat').read().rsplit(')',1)[1].split()[0] not in 'ZX'
    except Exception: return False
def _posto():
    import os,time,fcntl
    try: open('/proc/self/oom_score_adj','w').write('0' if CHE=='gira' else '600')
    except Exception: pass
    try: open('/proc/self/autogroup','w').write('-12' if CHE=='gira' else '-3')
    except Exception: pass
    if CHE in('gira','nomi','controprova') or os.environ.get('CONSEGNATA'): return None
    D='/tmp/fila_prove/'; os.makedirs(D,exist_ok=True); io=os.getpid(); t0=time.time(); detto=0
    try: PR=open('/tmp/fila_prove_prima').read().split()
    except Exception: PR=[]
    k_=min([PR.index(x) for x in (LEZ,'VERO' if os.environ.get('VERO') else '-') if x in PR]+[len(PR)]); mio=f'{k_:02d}_{t0:.2f}_{io}'; open(D+mio,'w').write(LEZ+' '+' '.join(A)[:120])
    while time.time()-t0<14400:
        for x in os.listdir(D):
            if not _vivo(x.rsplit('_',1)[1]):
                try: os.remove(D+x)
                except OSError: pass
        try: N=int(open('/tmp/fila_prove_posti').read())
        except Exception: N=2
        L=sorted(os.listdir(D)); solo=[x[5:] for x in os.listdir('/tmp') if x.startswith('solo_')]
        if solo: L=[x for x in L if open(D+x).read().split()[0] in solo] if any(os.path.exists(D+x) for x in L) else L
        if mio in L[:1]:
            for k in range(N+(1 if k_<2 else 0)):
                f=open(f'/tmp/posto_prova_{k}','w')
                try: fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
                except OSError: f.close(); continue
                if _libera()<(1250 if os.environ.get('PIENO') or os.environ.get('VERO') else 950): f.close(); break
                os.remove(D+mio); print(f'è il mio turno (aspettato {time.time()-t0:.0f} s)',flush=True); return f
        if not detto: print('in fila per la prova: riparto da solo quando tocca a me (non è un errore; davanti a me',max(0,L.index(mio) if mio in L else len(L)),')…',flush=True); detto=1
        time.sleep(2)
    print('troppo tempo in fila: riprova',flush=True); os._exit(75)
_POSTO=_posto()
exec(compile(open('/home/claude/corso/blender_prova/gira.py').read().split("if __name__=='__main__':")[0],'gira.py','exec'),g)
for q in ('dopo.py',): exec(compile(open(QUI+q).read(),q,'exec'),g)
import flusso as FX, importa as IM; R_ACQUA={}
[exec(compile(open('/home/claude/corso/lezioni/comuni/'+q).read(),q,'exec'),g) for q in ('base.py','taglio.py','sporco.py')]
if os.environ.get('VERO'): exec(compile(open('/home/claude/corso/lezioni/comuni/'+('vero_vecchio.py' if os.environ.get('VERO_VECCHIO') else 'vero.py')).read(),'vero.py','exec'),g); prepara_vero(LEZ)
for q in (f'/home/claude/corso/lezioni/{LEZ}/riprese.py',):
    if os.path.exists(q): exec(compile(open(q).read(),q,'exec'),g)
avvolgi_chiavi(R)
if os.environ.get('VERO'): avvolgi_vero(R,LEZ)
if os.environ.get('SOLIDO'): exec(compile(open(QUI+'solido.py').read(),'solido.py','exec'),g)
if CHE not in('gira','nomi','controprova') and not os.environ.get('PIENO'):
    def motore_clip(w,h,c,_mc=getattr(motore_clip,'vero_',motore_clip)):
        _mc(w,h,c)
        if w<=960: r=bpy.context.scene.render; r.use_simplify=True; bpy.context.scene.cycles.texture_limit_render='512'; r.use_persistent_data=False
    motore_clip.vero_=motore_clip.__defaults__[0]
_pu=pulisci
def pulisci(): _pu(); IM._MM.clear(); IM._IMG.clear()
def foglio_(I,usc):
    I=list(I); c=3 if len(I)>4 else 2
    while len(I)%c and len(I)>1: I.append(I[-1]*0)
    if I: cv2.imwrite(f'/tmp/{usc}.jpg',I[0] if len(I)==1 else np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]),[1,90])
def provini(nomi,fs,w,camp,usc):
    I=[]
    for nome in nomi:
        try:
            pulisci(); d=prendi(nome); S=bpy.context.scene; motore_clip(w,w*9//16,camp); n=math.ceil(d['n']/PASSO); mob=d.get('mobili'); q0=None; G=None
            try:
                L0=(mob(0) if callable(mob) else mob) or []
                if not d.get('cycles') and all(piatto1(o) for o in L0) and set(analisi(d)[1])<={'muro'} and tutta_piatta(d,n): G=(Disegno if os.environ.get('PIATTO') else Rilievo)(w,w*9//16)
            except Exception as e: print('disegno svelto no:',repr(e)[:200],flush=True)
            for f in ([0] if n==1 else fs):
                f=min(f,n-1); t=time.time(); d['anim'](f*PASSO); L=mob(f*PASSO) if callable(mob) else mob; r=riquadro(S,L,d.get('mar',.03),d.get('ombra',(0,0,0,0))) if L else d.get('bordo'); S.render.filepath=TMP+f'pv_{usc}.png'; z=G.quadro() if G else (bpy.ops.render.render(write_still=True),cv2.imread(TMP+f'pv_{usc}.png'))[1]; h=w*9//16
                if r: cv2.rectangle(z,(int(r[0]*w),int((1-r[3])*h)),(int(r[1]*w)-1,int((1-r[2])*h)-1),(0,0,255),1)
                cv2.putText(z,f'{nome} {f}/{n}',(6,16),0,.5,(0,255,255),1); I.append(z); foglio_(I,usc+'_'); print(nome,f,round(time.time()-t,1),'s',flush=True)
        except Exception as e: import traceback; print('!!',nome,traceback.format_exc()[-700:],flush=True)
    foglio_(I,usc)
if CHE=='acqua': [(pulisci(),R_ACQUA[x]()) for x in A]
elif CHE=='prova': provini(A[0].split('+'),[int(x) for x in A[1].split(',')],int(A[2]) if len(A)>2 else 480,int(A[3]) if len(A)>3 else 6,A[4] if len(A)>4 else 'pv')
elif CHE=='gira': [gira(x) for x in A]
elif CHE=='controprova': [controprova(x) for x in A]
elif CHE=='esegui': exec(compile(open(A[0]).read(),A[0],'exec'),g)
elif CHE=='nomi': print(' '.join(k for k in R if k.startswith('ic_' if LEZ=='ATTREZZI' else LEZ.lower()+'_')))
elif CHE=='icone':
    for x in ([k for k in R if k.startswith('ic_')] if not A else A):
        D=OUT+x+'/'
        if os.path.exists(D+'0000.jpg'): continue
        try: pulisci(); d=R[x](); os.makedirs(D,exist_ok=True); motore_clip(480,270,10); d['anim'](0); bpy.context.scene.render.filepath=TMP+'ic.png'; bpy.ops.render.render(write_still=True); cv2.imwrite(D+'0000.jpg',cv2.imread(TMP+'ic.png'),[1,93]); open(D+'fatto','w').write('1'); print(x,flush=True)
        except Exception as e: print('!!',x,e,flush=True)
