# LE VISTE TAGLIATE A METÀ della lezione della ventosa, a 24 fotogrammi al secondo.  SEZ=U|A|C|Z SOLI=… NOME=… python3 giri.py E04 esegui /home/claude/corso/lezioni/E04/sezioni04.py
# U: l'acqua sale nelle due vasche unite (0-99); A: l'altro scarico aperto, un giro di 36; C: chiuso, un giro di 36; Z: l'acqua nel sifone va avanti e indietro, poi il tappo si rompe (0-200, serve acqua/part/sez: python3 acqua/scena_sez.py)
import pysplashsurf
SEZ_=os.environ.get('SEZ','U'); MV['L']=4.56; _ns=globals()
if SEZ_=='Z':
    _s=open(QUI+'vera_sez.py').read(); _i=_s.index('def vera_sez():'); _f=_s[_i:_s.index('# ---------- le altre sezioni')]; _p=_s[_s.index('def posa_sez(S,k):'):_s.index('def pezzi_veri(')]
    _p=_p.replace('def posa_sez(S,k):','def posa_sez24(S,k):').replace("d=np.load(f'{PELLE}sez/{int(k):04d}.npz'); V,F,G=d['V'].astype(float),d['F'],d['S']","V,F,G=pelle24(k)").replace('{2*int(k):04d}','{int(k):04d}'); assert 'pelle24(k)' in _p
    sys.path.insert(0,'/home/claude/corso/acqua'); import pelle_sez as PSZ
    def pelle24(k): V,F,S=PSZ.pelle(np.fromfile(f'/home/claude/corso/acqua/part/sez/{int(k):04d}.bin',np.float32).reshape(-1,3)); return V.astype(float),F,S
    a='k=min(100,round(f/PASSO)); f=k*PASSO; B_,G_,rz=posa_sez(S,k)'; assert a in _f; _f=_f.replace(a,'j=min(200,int(round(f))); f=j*PASSO/2; B_,G_,rz=posa_sez24(S,j)').replace('return dict(n=100*PASSO+.5,anim=anim,bordo=(.26,1.0,.01,.99),camp=8)','return dict(n=201,anim=anim,camp=8)').replace('def vera_sez():','def sez04():')
    exec(compile(_p+_f,'sez24','exec'),_ns)
else:
    def sez04():
        d=dict(U=vera_unione,A=vera_aperta,C=vera_chiusa)[SEZ_](); an=d['anim']; q=PASSO/2 if SEZ_=='U' else 22.5/36; return dict(n=100 if SEZ_=='U' else 36,anim=lambda k: an(min(61.,k*q) if SEZ_=='U' else (k%36)*q),camp=8)
R['sez04']=sez04; _s=open('/home/claude/corso/lezioni/E04/tappi_gira.py').read(); _s=_s[_s.index('import time'):].replace("prendi('e04_tappi')","prendi('sez04')").replace("'TAPPI fotogramma'","'SEZIONE fotogramma'"); exec(compile(_s,'gira_s','exec'))
