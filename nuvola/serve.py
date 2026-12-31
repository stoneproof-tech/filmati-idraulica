# c'è ancora qualcosa da girare in questo gruppo? Se è già tutto fatto il computer si libera subito, senza installare niente
import json,sys,os,urllib.request
G=json.load(open('nuvola/lavori.json')); R=os.environ.get('GITHUB_REPOSITORY','stoneproof-tech/filmati-idraulica')
def c_e(n):
    try: urllib.request.urlopen(urllib.request.Request(f"https://github.com/{R}/releases/download/{G['pagina']}/{n}",method='HEAD'),timeout=30); return True
    except Exception: return False
M=[q['nome'] for q in G['gruppi'].get(sys.argv[1],[]) if not c_e(f"{q['nome']}.v{q['v']}.tar")]; print('da girare:',M or 'niente'); sys.exit(0 if M else 3)
