
import re,os,json
_F='/home/claude/corso/foto_vere/'; _g={}
exec(compile(open(_F+'cercare.py').read(),'cercare.py','exec'),_g); FOTO_=_g['FOTO']; exec(compile(open(_F+'lezioni.py').read(),'lezioni.py','exec'),_g); LEZ_=_g['FOTO_LEZ']; ECC_=_g['FOTO_ECC']
_at=open('/home/claude/corso/lezioni/ATTREZZI/riprese.py').read(); ATT_=set(re.search(r"TUTTI='([^']*)'",_at)[1].split())|set('forbice_tubi cesoia tenda6 deumidificatore4 cuffie presa1 presa15 boccetta8 oliatore transenna'.split())
def esiste(n): n=n[6:] if n.startswith('video:') else n; return os.path.exists(_F+n+'.jpg') or os.path.exists(_F+n+'.mp4')
def del_pezzo(i,lez=None):
    e=ECC_.get(lez,{})
    if i in e: return e[i]
    for n,d,a,b,rx in FOTO_:
        if re.search(rx,i) and esiste(n): return n
def con_foto(CAPITOLI,SCHEDE,intro=None,lez=None):
    lez=lez or os.path.basename(os.getcwd()); base=LEZ_.get(lez) or intro; base=base if base and esiste(base) else None; m=0; ult=None
    for c,L in CAPITOLI:
        for e in L:
            if e['t']!='V' or e['img'].startswith('foto:'): continue
            if e.get('foto')=='': e['foto']=None; ult=None; continue
            if not e.get('foto'):
                ids=[x.split('@')[0] for o in e['cer'] for x in o['id'].split('+')]; f=next((SCHEDE[x][2] for x in ids if SCHEDE.get(x) and SCHEDE[x][2]),None) or next((q for q in (del_pezzo(x,lez) for x in ids) if q),None) or ((None if any(x.split('.')[0] in ATT_ for x in ids) else base) if ids else ult or base)
                if f and esiste(f): e['foto']=f
                else: m+=1
            ult=e.get('foto')
    return m
