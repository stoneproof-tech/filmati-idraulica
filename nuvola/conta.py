# quali gruppi partono: quelli scritti in «avvia» (se manca, tutti), tolti quelli che hanno già tutte le riprese pronte. Lo legge GitHub all'inizio di ogni giro
import json,urllib.request,os
g=json.load(open('nuvola/lavori.json')); A=sorted(g.get('avvia') or g['gruppi'])
try:
    R=os.environ.get('GITHUB_REPOSITORY','stoneproof-tech/filmati-idraulica'); q=lambda u: json.load(urllib.request.urlopen(urllib.request.Request('https://api.github.com/repos/'+R+u,headers={'User-Agent':'filmati'}),timeout=30)); i=q('/releases/tags/'+g['pagina'])['id']; P=set(); p=1
    while p<30:
        a=q(f'/releases/{i}/assets?per_page=100&page={p}'); P|={x['name'] for x in a if x['state']=='uploaded'}; p+=1
        if len(a)<100: break
    B=[k for k in A if any(f"{x['nome']}.v{x['v']}.tar" not in P for x in g['gruppi'][k])]
except Exception: B=A
print(json.dumps(B or A[:1]))
