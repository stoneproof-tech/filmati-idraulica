# pezzi di ripresa su tanti computer: python3 nuvola/pezziF.py VERSIONE PRIMO_GRUPPO QUANTI_COMPUTER FOTOGRAMMI_PER_PEZZO "PREFISSO|ENV|script.py|0-175" …     -> /home/claude/corso/pezziF.json
import json,sys,os
V,G0,NG,NF=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); q='/home/claude/filmati-idraulica/nuvola/lavori.json'; J=json.load(open(q)); R='/home/claude/corso/pezziF.json'; T=json.load(open(R)) if os.path.exists(R) else {}; L=[]
for a in sys.argv[5:]:
    P,env,sc,tr=a.split('|')
    for t in tr.split(','):
        t,ps=(t.split(':')+['1'])[:2]; da,al=map(int,t.split('-')); K=list(range(da,al+1,int(ps))); n=max(1,round(len(K)/NF)); L+=[(P,env,sc,K[round(i*len(K)/n):round((i+1)*len(K)/n)]) for i in range(n)]
NG=min(NG,len(L)); GR=[[] for _ in range(NG)]
for i,(P,env,sc,l) in enumerate(L):
    n=f'{P}{l[0]:04d}'; T[n]=dict(p=P,v=V,f=l); GR[i%NG].append({'nome':n,'lez':'F04','v':V,'comando':(f"python3 ../nuvola/maniche_quiF.py {os.environ['MAN']} && " if os.environ.get('MAN') else os.environ.get('PRIMA',''))+f"{env} SOLI={','.join(map(str,l))} NOME={n} RIS=1280x720 CAMPI={os.environ.get('CAMPI','30')} VERO=1 CONSEGNATA=1 python3 giri.py {'F04' if 'sezioni' in sc else 'E13'} esegui /home/claude/corso/lezioni/F04/{sc}",'cartelle':[n],'n':len(l),'peso':len(l)*10})
av=[]
for g in range(NG): k=str(G0+g); av.append(k); J['gruppi'][k]=GR[g]
J['avvia']=sorted(set(J.get('avvia') or [])|set(av)); json.dump(J,open(q,'w'),ensure_ascii=False,indent=0); json.dump(T,open(R,'w')); print(len(L),'pezzi su',NG,'computer;',sum(len(l[3]) for l in L),'fotogrammi')
