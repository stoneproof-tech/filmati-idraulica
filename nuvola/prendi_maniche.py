# scarica le maniche pronte: python3 nuvola/prendi_maniche.py VERSIONE
import sys,json,io,tarfile,urllib.request
V=sys.argv[1]; U='https://github.com/stoneproof-tech/filmati-idraulica/releases/download/filmati2/'; man=[]
for n,lato,da,al in json.load(open('/home/claude/corso/maniche13.json')):
    try: b=urllib.request.urlopen(f'{U}{n}.v{V}.tar',timeout=180).read()
    except Exception: man.append(n); continue
    with tarfile.open(fileobj=io.BytesIO(b)) as z:
        m=[x for x in z.getmembers() if x.name.endswith('/m.npz') and x.isfile()][0]; open(f'/home/claude/corso/lezioni/E13/manica13_{lato}_{da:04d}.npz','wb').write(z.extractfile(m).read())
print('mancano',man)
