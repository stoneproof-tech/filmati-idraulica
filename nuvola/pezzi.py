# divide un filmato in pezzi per tanti computer: python3 nuvola/pezzi.py LEZ SCRIPT PREFISSO VERSIONE RIS CAMPI PRIMO_GRUPPO DA A PASSO QUANTI_PEZZI [per computer]
import json,sys
L,SC,P,V,RIS,CA,G0,DA,A,PA,NP=sys.argv[1:12]; PC=int(sys.argv[12]) if len(sys.argv)>12 else 2; G0,DA,A,PA,NP=map(int,(G0,DA,A,PA,NP)); q='/home/claude/filmati-idraulica/nuvola/lavori.json'; J=json.load(open(q)); K=list(range(DA,A+1,PA)); T=[K[round(i*len(K)/NP):round((i+1)*len(K)/NP)] for i in range(NP)]; av=[]; NG=NP//PC
for g in range(NG):
    k=str(G0+g); av.append(k); J['gruppi'][k]=[{'nome':f'{P}{i:03d}','lez':L,'v':V,'comando':f"SOLI={','.join(map(str,T[i]))} NOME={P}{i:03d} RIS={RIS} CAMPI={CA} VERO=1 CONSEGNATA=1 python3 giri.py {L} esegui {SC}",'cartelle':[f'{P}{i:03d}'],'n':len(T[i]),'peso':len(T[i])*10} for i in range(g,NP,NG)]
J['avvia']=av; json.dump(J,open(q,'w'),ensure_ascii=False,indent=0); json.dump(dict(P=P,V=V,T=T),open(f'/home/claude/corso/pezzi_{P}{V}.json','w')); print(av[0],'-',av[-1],len(K),'fotogrammi, per pezzo',len(T[0]))
