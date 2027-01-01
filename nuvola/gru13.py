# le tre riprese con la telecamera che sale e scende: python3 nuvola/gru13.py VERSIONE PRIMO_GRUPPO [RIS CAMPI]
import json,sys
V,G0=sys.argv[1],int(sys.argv[2]); RIS,CA=(sys.argv[3:5]+['1280x720','40'])[:2] if len(sys.argv)>4 else ('1280x720','40'); q='/home/claude/filmati-idraulica/nuvola/lavori.json'; J=json.load(open(q)); av=[]; T=[]
for a,QU in enumerate(('giu1','su','giu')):
    F=[x/2 for x in range(91)]
    for b in range(5):
        L=F[round(b*91/5):round((b+1)*91/5)]; n=f's13g{a}{b}'; k=str(G0+len(av)); av.append(k); T.append((n,QU,L)); J['gruppi'][k]=[{'nome':n,'lez':'E13','v':V,'comando':f"QUALE={QU} NOME={n} SOLI={','.join(f'{x:g}' for x in L)} RIS={RIS} CAMPI={CA} CONSEGNATA=1 VERO=1 python3 giri.py E13 esegui /home/claude/corso/lezioni/E13/gru13.py",'cartelle':[n],'n':len(L),'peso':len(L)*20}]
J['avvia']=av; json.dump(J,open(q,'w'),ensure_ascii=False,indent=0); json.dump(T,open('/home/claude/corso/gru13.json','w')); print(len(av),'gruppi')
