# gira le riprese di un gruppo, due alla volta, e le manda. Se una non riesce, manda il suo diario e va avanti.
import json,os,sys,subprocess,time,tarfile,threading,queue,urllib.request
G=json.load(open('nuvola/lavori.json')); R=os.environ.get('GITHUB_REPOSITORY',''); TAG=G.get('pagina','filmati'); B='/home/claude/corso/blender_prova/'; Q=queue.Queue(); persi=[]; os.makedirs('/tmp/man',exist_ok=True); inizio=time.time()
def gh(*a,volte=6):
    for i in range(volte):
        r=subprocess.run(['gh',*a,'-R',R],capture_output=True,text=True)
        if r.returncode==0: return True
        time.sleep(3+7*i)
    print('gh non riesce:',a[:3],r.stderr[-300:],flush=True); return False
def c_e(n):                                                # già fatta in un giro prima
    try: urllib.request.urlopen(urllib.request.Request(f'https://github.com/{R}/releases/download/{TAG}/{n}',method='HEAD'),timeout=30); return True
    except Exception: return False
if subprocess.run(['gh','release','view',TAG,'-R',R],capture_output=True).returncode: subprocess.run(['gh','release','create',TAG,'-R',R,'--title','Filmati','--notes','Fotogrammi calcolati'],capture_output=True)
def lavora():
    while True:
        try: l=Q.get_nowait()
        except queue.Empty: return
        n=l['nome']; v=l.get('v','1'); arch=f"{n}.v{v}.tar"
        if c_e(arch): print('già fatta',arch,flush=True); continue
        t=time.time(); log=f'/tmp/man/{n}.log'; e=dict(os.environ,OMP_NUM_THREADS='2',PYTHONFAULTHANDLER='1',**l.get('amb',{})); CA=l.get('cartelle') or [n]
        conta=lambda: sum(len([x for x in os.listdir(B+'fot/'+c) if x.endswith('.jpg')]) for c in CA if os.path.isdir(B+'fot/'+c)); prima=-1; ok=False
        if l.get('da'):                                      # 31/12: una ripresa già fatta: si prendono i suoi fotogrammi, si confrontano con il vero, si rifanno solo quelli sbagliati
            try:
                z=f'/tmp/man/{n}.da.tar'; urllib.request.urlretrieve(f"https://github.com/{R}/releases/download/{TAG}/{l['da']}",z)
                with tarfile.open(z) as q: q.extractall(B+'fot/',filter='data')
                os.remove(z); [os.remove(B+f'fot/{c}/controprova.json') for c in CA if os.path.exists(B+f'fot/{c}/controprova.json')]
            except Exception as e: print(n,'non si scarica:',repr(e)[:200],flush=True); continue
        for tenta in range(14):                              # se cade per un errore di memoria riparte da dov'era; si ferma solo se non va più avanti
            r=subprocess.run(['bash','-c',l['comando']],cwd=B,env=e,stdout=open(log,'a'),stderr=subprocess.STDOUT); ok=r.returncode==0 and os.path.exists(B+f'fot/{n}/0000.jpg')
            if ok: break
            q=conta(); print(n,'caduta al tentativo',tenta+1,'con',q,'immagini',flush=True)
            if q<=prima and tenta>1: break
            prima=q
        m=round((time.time()-t)/60,1); print(n,'FATTA' if ok else 'ERRORE',m,'minuti,',conta(),'immagini',flush=True)
        if ok:
            a='/tmp/man/'+arch
            with tarfile.open(a,'w') as z:
                for c in CA:
                    if os.path.isdir(B+'fot/'+c): [z.add(os.path.join(B,'fot',c,x),arcname=c+'/'+x) for x in sorted(os.listdir(B+'fot/'+c)) if x not in('pezzo.png','lastra.png') and os.path.isfile(os.path.join(B,'fot',c,x))]
            if not gh('release','upload',TAG,a,'--clobber'): persi.append(n)
            os.remove(a)
        else: gh('release','upload',TAG,log,'--clobber'); print(open(log,errors='ignore').read()[-2500:],flush=True)
for l in G['gruppi'][sys.argv[1]]: Q.put(l)
F=[threading.Thread(target=lavora) for _ in range(int(G.get('insieme',2)))]; [f.start() for f in F]; [f.join() for f in F]
print('finito in',round((time.time()-inizio)/60,1),'minuti')
if persi: print('NON MANDATI:',persi); sys.exit(1)      # una pagina di GitHub tiene al massimo 1000 pezzi: se è piena si cambia «pagina» in lavori.json
