# mette in lavori.json i pezzi del filmato dei due tappi: python3 nuvola_tappi.py PREFISSO VERSIONE RIS CAMPI PRIMO_GRUPPO
import json,sys,re
P,V,RIS,CA,G0=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],int(sys.argv[5]); N=254; NP=32; q='/home/claude/filmati-idraulica/nuvola/lavori.json'; J=json.load(open(q))
T=[list(range(round(i*N/NP),round((i+1)*N/NP))) for i in range(NP)]; A=[]
for g in range(NP//2):
    k=str(G0+g); A.append(k); J['gruppi'][k]=[{'nome':f'{P}{i:02d}','lez':'E04','v':V,'comando':f"SOLI={','.join(map(str,T[i]))} NOME={P}{i:02d} RIS={RIS} CAMPI={CA} VERO=1 CONSEGNATA=1 python3 giri.py E04 esegui /home/claude/corso/lezioni/E04/tappi_gira.py",'cartelle':[f'{P}{i:02d}'],'n':len(T[i]),'peso':len(T[i])*10} for i in (g,NP-1-g)]
J['avvia']=A; json.dump(J,open(q,'w'),ensure_ascii=False,indent=0); print(A,len(sum(T,[])))
