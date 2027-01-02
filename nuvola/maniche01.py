# le maniche dei gesti sopra il lavabo su tanti computer: python3 nuvola/maniche01.py VERSIONE PRIMO_GRUPPO A:right:0-168,128-320 …
import json,sys
V,G0=sys.argv[1],int(sys.argv[2]); q='/home/claude/filmati-idraulica/nuvola/lavori.json'; J=json.load(open(q)); av=[]; nomi=[]; g=G0
for a in sys.argv[3:]:
    che,lato,tr=a.split(':')
    for t in tr.split(','):
        da,al=map(int,t.split('-')); n=f'man01{che}_{lato}_{da:04d}'; k=str(g); g+=1; av.append(k); nomi.append((n,che,lato,da,al,V)); J['gruppi'][k]=[{'nome':n,'lez':'E13','v':V,'comando':f"mkdir -p fot/{n} && POSE=/home/claude/corso/mani/mh/pose01_{che}.npz python3 /home/claude/corso/mani/mh/stoffa13.py {lato} {da} {al} $PWD/fot/{n}/m.npz && touch fot/{n}/0000.jpg",'cartelle':[n],'n':1,'peso':(al-da)*10}]
J['avvia']=sorted(set(J.get('avvia') or [])|set(av)); json.dump(J,open(q,'w'),ensure_ascii=False,indent=0); json.dump(nomi,open('/home/claude/corso/maniche01.json','w')); print(len(nomi),'tratti, gruppi',av)
