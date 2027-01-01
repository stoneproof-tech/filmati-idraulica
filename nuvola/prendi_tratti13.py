# scarica i pezzi pronti: python3 nuvola/prendi_tratti13.py PREFISSO CARTELLA
import sys,json,io,os,tarfile,urllib.request
P,D=sys.argv[1:3]; U='https://github.com/stoneproof-tech/filmati-idraulica/releases/download/filmati2/'; T=json.load(open('/home/claude/corso/tratti13.json')); os.makedirs(D,exist_ok=True); man=[]; er=[]
for n,x in T.items():
    if not n.startswith(P) or all(os.path.exists(f'{D}/{k:04d}.jpg') for k in x['f']): continue
    try: b=urllib.request.urlopen(f"{U}{n}.v{x['v']}.tar",timeout=120).read()
    except Exception:
        man.append(n[len(P):])
        try: er.append((n,urllib.request.urlopen(f'{U}{n}.log',timeout=30).read().decode(errors='ignore')[-400:]))
        except Exception: pass
        continue
    with tarfile.open(fileobj=io.BytesIO(b)) as z:
        for m in z.getmembers():
            f=os.path.basename(m.name)
            if m.isfile() and f.endswith('.jpg') and f[:-4].isdigit() and int(f[:-4])<len(x['f']): open(f"{D}/{x['f'][int(f[:-4])]:04d}.jpg",'wb').write(z.extractfile(m).read())
print('pronti',sum(1 for n in T if n.startswith(P))-len(man),'mancano',len(man),man[:12]); [print('ERRORE',*e) for e in er[:2]]
