# LA MANO MAKEHUMAN (MPFB, licenza CC0): prende il corpo di base, lo fa uomo adulto, e tiene solo il braccio destro dal gomito in giù. -> braccio.npz (cm; y in alto come nel corpo)
import json,gzip,numpy as np,sys
D='/home/claude/makehumancommunity/mpfb2/src/mpfb/data/'
V=[];VT=[];F=[];FT=[];G=[];g=''
for r in open(D+'3dobjs/base.obj'):
    p=r.split()
    if not p: continue
    if p[0]=='v': V.append([float(x) for x in p[1:4]])
    elif p[0]=='vt': VT.append([float(x) for x in p[1:3]])
    elif p[0]=='g': g=p[1]
    elif p[0]=='f': q=[x.split('/') for x in p[1:]]; F.append([int(x[0])-1 for x in q]); FT.append([int(x[1])-1 for x in q]); G.append(g)
V=np.array(V); VT=np.array(VT); print('punti',V.shape,'facce',len(F),'gruppi',len(set(G)))
def bersaglio(nome,q=1.):
    global V
    for r in gzip.open(D+'targets/'+nome+'.target.gz','rt'):
        if r.startswith('#') or not r.strip(): continue
        p=r.split(); V[int(p[0])]+=q*np.array([float(x) for x in p[1:4]])
for n,q in [('macrodetails/caucasian-male-young',1.),('macrodetails/universal-male-young-averagemuscle-averageweight',1.)]+[(a.split('=')[0],float(a.split('=')[1])) for a in sys.argv[1:]]: bersaglio(n,q)
V=V*10.                                                   # MakeHuman lavora in decimetri: qui centimetri
cubi={}
for f,g in zip(F,G):
    if g.startswith('joint-'): cubi.setdefault(g,set()).update(f)
centro={k:V[sorted(s)].mean(0) for k,s in cubi.items()}
R=json.load(open(D+'rigs/standard/rig.default.json')); R=R.get('bones',R)
W=json.load(open(D+'rigs/standard/weights.default.json')); W=W.get('weights',W)
def dove(h): return centro[h['cube_name']] if h['strategy']=='CUBE' else V[h['vertex_indices']].mean(0) if h['strategy']=='MEAN' else V[h['vertex_index']]
OSSA=['upperarm02.R','lowerarm01.R','lowerarm02.R','wrist.R']+[f'metacarpal{k}.R' for k in (1,2,3,4)]+[f'finger{a}-{b}.R' for a in (1,2,3,4,5) for b in (1,2,3)]
te=np.array([dove(R[o]['head']) for o in OSSA]); co=np.array([dove(R[o]['tail']) for o in OSSA]); pa=[OSSA.index(R[o]['parent']) if R[o]['parent'] in OSSA else -1 for o in OSSA]
P=np.zeros((len(V),len(OSSA)))
for o,l in W.items():
    for i,w in l:
        if o in OSSA: P[i,OSSA.index(o)]+=w
corpo=np.zeros(len(V),bool)
for f,g in zip(F,G):
    if g=='body': corpo[f]=True
si=corpo&(P[:,1:].sum(1)>.5)
FF=[(f,t) for f,t,g in zip(F,FT,G) if g=='body' and all(si[f])]
us=sorted({i for f,_ in FF for i in f}); nu={a:b for b,a in enumerate(us)}; f4=np.array([[nu[i] for i in f] if len(f)==4 else [nu[i] for i in f]+[-1] for f,_ in FF]); ft=np.array([list(t) if len(t)==4 else list(t)+[-1] for _,t in FF])
w=P[us]; w/=w.sum(1,keepdims=True)
np.savez('braccio.npz',V=V[us],F=f4,FT=ft,VT=VT,W=w,te=te,co=co,pa=pa,ossa=OSSA,orig=us)
print('braccio: punti',len(us),'facce',len(f4),'ossa',len(OSSA)); L=lambda a,b: round(float(np.linalg.norm(a-b)),2)
i=OSSA.index; print('avambraccio',L(te[i('lowerarm01.R')],te[i('wrist.R')]),'polso-nocca medio',L(te[i('wrist.R')],te[i('finger3-1.R')]),'nocche',L(te[i('finger2-1.R')],te[i('finger5-1.R')]))
