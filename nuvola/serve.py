# c'è ancora qualcosa da girare in questo gruppo? Se è già tutto fatto, o se lo sta già facendo un altro computer, questo si libera subito, senza installare niente
import json,sys,os,urllib.request
G=json.load(open('nuvola/lavori.json')); R=os.environ.get('GITHUB_REPOSITORY','stoneproof-tech/filmati-idraulica'); g=sys.argv[1]
def c_e(n):
    try: urllib.request.urlopen(urllib.request.Request(f"https://github.com/{R}/releases/download/{G['pagina']}/{n}",method='HEAD'),timeout=30); return True
    except Exception: return False
def api(u):
    t=os.environ.get('GH_TOKEN'); return json.load(urllib.request.urlopen(urllib.request.Request(f'https://api.github.com/repos/{R}/{u}',headers={'Authorization':'Bearer '+t} if t else {}),timeout=30))
def altro():                                              # lo stesso gruppo in un altro giro, partito prima
    io=os.environ.get('GITHUB_RUN_ID','0'); mio=None; A=[]
    for r in api('actions/runs?per_page=30')['workflow_runs']:
        if r['status']=='completed': continue
        p=1; n=0
        while True:
            d=api(f"actions/runs/{r['id']}/jobs?per_page=100&page={p}"); n+=len(d['jobs']); p+=1
            for j in d['jobs']:
                if j['name']==f'gira ({g})' and j['status']=='in_progress':
                    if str(r['id'])==io: mio=(j['started_at'],j['id'])
                    else: A.append((j['started_at'],j['id']))
            if n>=d['total_count'] or not d['jobs']: break
    return bool(A) and (mio is None or min(A)<mio)
M=[q['nome'] for q in G['gruppi'].get(g,[]) if not c_e(f"{q['nome']}.v{q['v']}.tar")]
if M:
    try:
        if altro(): print('lo sta già facendo un altro computer'); sys.exit(3)
    except SystemExit: raise
    except Exception as e: print('non so se lo fa già un altro:',repr(e)[:150])
print('da girare:',M or 'niente'); sys.exit(0 if M else 3)
