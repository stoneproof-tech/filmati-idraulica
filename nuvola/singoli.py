# pochi fotogrammi mancanti, uno per computer: python3 nuvola/singoli.py PREFISSO VERSIONE RIS CAMPI PRIMO_GRUPPO k,k,k…
import json,sys
P,V,RIS,CA,G0=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],int(sys.argv[5]); q='/home/claude/filmati-idraulica/nuvola/lavori.json'; J=json.load(open(q)); A=[]
for g,k in enumerate(sys.argv[6].split(',')): A.append(str(G0+g)); J['gruppi'][A[-1]]=[{'nome':f'{P}{k}','lez':'E04','v':V,'comando':f"SOLI={k} NOME={P}{k} RIS={RIS} CAMPI={CA} VERO=1 CONSEGNATA=1 python3 giri.py E04 esegui /home/claude/corso/lezioni/E04/tappi_gira.py",'cartelle':[f'{P}{k}'],'n':1,'peso':10}]
J['avvia']=A; json.dump(J,open(q,'w'),ensure_ascii=False,indent=0); print(A)
