# il filmato del sifone a pezzi su tanti computer: python3 nuvola/tratti13.py PREFISSO VERSIONE RIS CAMPI PRIMO_GRUPPO FOTOGRAMMI_PER_PEZZO 0-1137,1461-1591 [zoom]
import json,sys,os
P,V,RIS,CA,G0,NF=sys.argv[1:7]; G0,NF=int(G0),int(NF); q='/home/claude/filmati-idraulica/nuvola/lavori.json'; J=json.load(open(q)); R='/home/claude/corso/tratti01.json'; T=json.load(open(R)) if os.path.exists(R) else {}; L=[]
passo=int(os.environ.get('PASSO','1'))
for t in sys.argv[7].split(','):
    a,b=map(int,t.split('-')); K=[k for k in range(a,b+1) if k%passo==0]; n=max(1,round(len(K)/NF)); L+=[K[round(i*len(K)/n):round((i+1)*len(K)/n)] for i in range(n)]
L=[l for l in L if l]; NG=min(16,len(L)); GR=[[] for _ in range(NG)]; es='python3 ../nuvola/maniche_qui.py && '
for i,l in enumerate(L):
    n=f'{P}{l[0]:04d}'; T[n]=dict(v=V,f=l); GR[i%NG].append({'nome':n,'lez':'E13','v':V,'comando':es+f"SOLI={','.join(map(str,l))} NOME={n} RIS={RIS} CAMPI={CA} VERO=1 CONSEGNATA=1 python3 giri.py E13 esegui /home/claude/corso/lezioni/E01/gira01.py",'cartelle':[n],'n':len(l),'peso':len(l)*10})
if len(sys.argv)>8:
    for i,(k,z) in enumerate({878:'.585,.55,2.4',1168:'.53,.36,2.4',1440:'.575,.54,2.4'}.items()):
        n=f'{P}z{k:04d}'; GR[i%NG].append({'nome':n,'lez':'E13','v':V,'comando':es+f"ZOOM={z} SOLI={k} NOME={n} RIS={RIS} CAMPI=160 VERO=1 CONSEGNATA=1 python3 giri.py E13 esegui /home/claude/corso/lezioni/E01/gira01.py",'cartelle':[n],'n':1,'peso':30})
av=[]
for g in range(NG): k=str(G0+g); av.append(k); J['gruppi'][k]=GR[g]
J['avvia']=sorted(set(J.get('avvia') or [])|set(av)); json.dump(J,open(q,'w'),ensure_ascii=False,indent=0); json.dump(T,open(R,'w')); print(len(L),'pezzi su',NG,'computer;',sum(map(len,L)),'fotogrammi; al massimo per computer',max(sum(x['n'] for x in g) for g in GR))
