# scarica i pezzi pronti del filmato dei due tappi e li mette in ordine: python3 nuvola_prendi.py PREFISSO VERSIONE CARTELLA
import sys,os,io,tarfile,urllib.request
P,V,D=sys.argv[1:4]; N=254; NP=32; os.makedirs(D,exist_ok=True); U='https://github.com/stoneproof-tech/filmati-idraulica/releases/download/filmati2/'; man=[]; err=[]
T=[list(range(round(i*N/NP),round((i+1)*N/NP))) for i in range(NP)]
for i,t in enumerate(T):
    if all(os.path.exists(f'{D}/{k:04d}.jpg') for k in t): continue
    n=f'{P}{i:02d}'
    try: b=urllib.request.urlopen(f'{U}{n}.v{V}.tar',timeout=60).read()
    except Exception:
        man.append(i)
        try: e=urllib.request.urlopen(f'{U}{n}.log',timeout=30).read().decode(errors='ignore'); err.append((n,e[-600:]))
        except Exception: pass
        continue
    with tarfile.open(fileobj=io.BytesIO(b)) as z:
        for m in z.getmembers():
            f=os.path.basename(m.name)
            if m.isfile() and f.endswith('.jpg') and f[:-4].isdigit() and int(f[:-4])<len(t): open(f'{D}/{t[int(f[:-4])]:04d}.jpg','wb').write(z.extractfile(m).read())
print('pronti',NP-len(man),'mancano',man); [print('ERRORE',*e) for e in err[:2]]
