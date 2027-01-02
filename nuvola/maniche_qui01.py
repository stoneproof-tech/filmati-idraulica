# sul computer di GitHub: prende le maniche già calcolate di una ripresa (lista in nuvola/maniche01.json).   python3 maniche_qui01.py A|B
import json,os,io,tarfile,urllib.request,fcntl,sys
D='/home/claude/corso/'; J=json.load(open(D+'nuvola/maniche01.json')); U='https://github.com/stoneproof-tech/filmati-idraulica/releases/download/filmati2/'
with open('/tmp/maniche01.lucchetto','w') as L:
    fcntl.flock(L,fcntl.LOCK_EX)
    for n,che,lato,da,al,v in J:
        q=D+f'lezioni/E01/manica01{che}_{lato}_{da:04d}.npz'
        if che not in sys.argv[1] or os.path.exists(q): continue
        for t in range(5):
            try: b=urllib.request.urlopen(f'{U}{n}.v{v}.tar',timeout=180).read(); break
            except Exception as e: err=e; b=None
        if b is None: print('manica che manca',n,err); sys.exit(1)
        with tarfile.open(fileobj=io.BytesIO(b)) as z: m=[x for x in z.getmembers() if x.name.endswith('/m.npz') and x.isfile()][0]; open(q+'.t','wb').write(z.extractfile(m).read()); os.replace(q+'.t',q)
