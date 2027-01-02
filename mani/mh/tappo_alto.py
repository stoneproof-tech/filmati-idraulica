# IL TAPPO PRESO DALL'ALTO, con le dita che scendono tutt'attorno: così il polso sta alto e il braccio passa sopra il bordo del lavabo.   python3 tappo_alto.py "pitch,roll,el,lat,dita;…" esce.pkl
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from lavabo13 import *
M=PresaG(1); M.prepara(); O=[]
for q_ in sys.argv[1].split(';'):
    a=q_.split(','); pitch,roll,el,lat=map(float,a[:4]); di=a[4]; zh=np.array([0,1.,0]); xh=np.array([0,0,-1.]); R=rot((1,0,0),-pitch)@np.c_[xh,np.cross(zh,xh),zh]@rot((1,0,0),roll); fa=nz(np.array([lat,math.sin(math.radians(el)),math.cos(math.radians(el))]))
    NU=dict(i=(9,18,40,24),m=(0,20,42,26),a=(-8,18,40,24),g=(-15,14,36,22),p=(32,-4,6,14,20)) if 'a' in di else dict(i=(7,22,38,22),m=(-3,24,40,24),a=(-6,46,58,32),g=(-9,50,60,34),p=(34,-4,6,14,20)); p=dict(NU); p['conca']=(4,8); p['polso']=(0.,0.,0.); b=None
    for lx in (13.5,15.0):
        T=-R@np.array([lx,.6,-4.4])
        try: co,R1,T1,p1,x=M.risolvi_g(TAP,R,T,vettore(p),NU,dita=di,giri=int(__import__('os').environ.get('GI','60')),fa=fa,kfa=1.2,opp=.4,evita=ceramica,kn=float(__import__('os').environ.get('KN','.8')),gu=.17)
        except Exception as e: print('no',q_,repr(e)[:80],flush=True); continue
        if b is None or co<b[0]: b=(co,R1,T1,p1)
    if b is None: continue
    co,R1,T1,p1=b; q=M.controlla(TAP,R1,T1,p1); RT=M.matrici(p1); f=R1@RT[0][M.oss.index('lowerarm01')]@M.fa; P=M.S[M.pelle_]@(M.base(p1)@R1.T+T1); O.append((co,q_,R1,T1,p1,q)); print(q_,round(co,2),{k:round(float(v),1) for k,v in q.items()},'cer',round(float(ceramica(P).min()),2),'W',T1,'dita',R1[:,0],'dorso',R1[:,2],'f',f,'bordo',round(luce_bordo(T1,f),1),'polso',np.array(p1['polso'])[:2],flush=True)
pickle.dump(sorted(O,key=lambda o:o[0]),open(sys.argv[2],'wb'))
