# le maniche del filmato del sifone, calcolate su tanti computer: python3 nuvola/maniche.py VERSIONE PRIMO_GRUPPO right:288-2036,2042-2076 left:172-226 …
import json,sys
V,G0=sys.argv[1],int(sys.argv[2]); q='/home/claude/filmati-idraulica/nuvola/lavori.json'; J=json.load(open(q)); L=[]; PASSO,SOPRA,PRIMA=290,40,12
for a in sys.argv[3:]:
    lato,tr=a.split(':')
    for t in tr.split(','):
        da,al=map(int,t.split('-')); da=max(0,da-PRIMA); n=max(1,round((al-da)/PASSO)); b=[round(da+(al-da)*i/n) for i in range(n+1)]
        L+=[(lato,b[i],min(b[i+1]+(SOPRA if i<n-1 else 2),2499)) for i in range(n)]
L.sort(key=lambda x:x[1]-x[2]); NG=min(16,len(L)); P=[[] for _ in range(NG)]
for l in L: min(P,key=lambda p:sum(x[2]-x[1] for x in p)).append(l)
av=[]; nomi=[]
for g,p in enumerate(P):
    k=str(G0+g); av.append(k); J['gruppi'][k]=[]
    for lato,da,al in p:
        n=f'man13_{lato}_{da:04d}'; nomi.append((n,lato,da,al)); J['gruppi'][k].append({'nome':n,'lez':'E13','v':V,'comando':f"mkdir -p fot/{n} && python3 /home/claude/corso/mani/mh/stoffa13.py {lato} {da} {al} $PWD/fot/{n}/m.npz && touch fot/{n}/0000.jpg",'cartelle':[n],'n':1,'peso':(al-da)*10})
J['avvia']=av; json.dump(J,open(q,'w'),ensure_ascii=False,indent=0); json.dump(nomi,open('/home/claude/corso/maniche13.json','w')); print(len(L),'tratti su',NG,'computer; il più lungo',max(x[2]-x[1] for x in L),'per computer al massimo',max(sum(x[2]-x[1] for x in p) for p in P))
