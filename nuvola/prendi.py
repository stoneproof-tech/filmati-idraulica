# scarica i pezzi pronti: python3 nuvola/prendi.py PREFISSO VERSIONE CARTELLA
import sys,os,io,json,tarfile,urllib.request
P,V,D=sys.argv[1:4]; T=json.load(open(f'/home/claude/corso/pezzi_{P}{V}.json'))['T']; os.makedirs(D,exist_ok=True); U='https://github.com/stoneproof-tech/filmati-idraulica/releases/download/filmati2/'; man=[]; er=[]
for i,t in enumerate(T):
    if all(os.path.exists(f'{D}/{k:04d}.jpg') for k in t): continue
    n=f'{P}{i:03d}'
    try: b=urllib.request.urlopen(f'{U}{n}.v{V}.tar',timeout=90).read()
    except Exception:
        man.append(i)
        try: er.append((n,urllib.request.urlopen(f'{U}{n}.log',timeout=30).read().decode(errors='ignore')[-500:]))
        except Exception: pass
        continue
    with tarfile.open(fileobj=io.BytesIO(b)) as z:
        for m in z.getmembers():
            f=os.path.basename(m.name)
            if m.isfile() and f.endswith('.jpg') and f[:-4].isdigit() and int(f[:-4])<len(t): open(f'{D}/{t[int(f[:-4])]:04d}.jpg','wb').write(z.extractfile(m).read())
print('pronti',len(T)-len(man),'mancano',man); [print('ERRORE',*e) for e in er[:2]]
