# scarica le tre riprese con la telecamera che si muove: python3 nuvola/prendi_gru13.py VERSIONE CARTELLA
import sys,json,io,os,tarfile,urllib.request
V,D=sys.argv[1:3]; U='https://github.com/stoneproof-tech/filmati-idraulica/releases/download/filmati2/'; man=[]
for n,q,F in json.load(open('/home/claude/corso/gru13.json')):
    if os.path.exists(f'{D}/{n}/{len(F)-1:04d}.jpg'): continue
    try: b=urllib.request.urlopen(f'{U}{n}.v{V}.tar',timeout=120).read()
    except Exception: man.append(n); continue
    os.makedirs(f'{D}/{n}',exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(b)) as z:
        for m in z.getmembers():
            f=os.path.basename(m.name)
            if m.isfile() and f.endswith('.jpg') and f[:-4].isdigit(): open(f'{D}/{n}/{f}','wb').write(z.extractfile(m).read())
print('mancano',man)
