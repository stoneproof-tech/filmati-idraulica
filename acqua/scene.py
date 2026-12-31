
import math,sys,os,subprocess,time,shutil,numpy as np
D='/home/claude/corso/acqua/'; PASSO=1.25; LIV=-.95; APP_Z=-1.857; ZF=-1.916
sm=lambda t:(lambda u:u*u*(3-2*u))(min(1,max(0,t))); fra=lambda f,a,b:(f-a)/(b-a); mix=lambda a,b,t:a+(b-a)*t
def ciclo(f,T,giu=.42): t=(f%T)/T; return sm(t/giu) if t<giu else 1-sm((t-giu-.06)/(.34)) if t>giu+.06 else 1
def entra(f):
    a=sm(fra(f,2,40)); r=sm(fra(f,58,82)); inc=math.radians(27)*(1-r); zi=APP_Z+.66*math.sin(inc)+.012*(1-r); return mix(1.5,.30,a)*(1-r),mix(-.6,-.08,a)*(1-r),mix(2.6,zi,a) if r<=0 else zi,inc,0
def colpo(f): g=sm(fra(f,6,30))-sm(fra(f,44,56))-.9*math.exp(-((f-60)/5)**2); return 0,0,APP_Z,0,g
def colpi(f): return 0,0,APP_Z,0,(ciclo(f,15)*1.3-.3)*min(1,max(0,(f+30)/10))
def via(f): u=max(0,f-7); return .02*u,-.012*u,APP_Z+min(6.0,.0035*u**2.1),0,-.9*sm(fra(f,2,8))*(1-sm(fra(f,9,13)))
S=dict(entra=dict(p=entra,n=74,f0=0,bolle=(-.34,-.05,64,102,260)),colpo=dict(p=colpo,n=61,f0=0),colpi=dict(p=colpi,n=48,f0=0,prima=24),via=dict(p=via,n=100,f0=0,apri=10.0,vu=17.0,gi=2.2))
def scrivi(nome,q):
    d=S[nome]; pr=d.get('prima',0); N=(d['n']-1+pr)*2+1; R=[d['p']((k/2-pr)*PASSO) for k in range(N)]; ap=-1 if 'apri' not in d else int(d['apri']/PASSO*2+pr*2); open(q,'w').write(f'{LIV} {N} 26 {ap} 0 {d.get("vu",0)} {d.get("gi",0)} {" ".join(map(str,d.get("bolle",(0,0,0,-1,0))))}\n'+'\n'.join(' '.join(f'{v:.5f}' for v in r) for r in R)); return N,pr
if __name__=='__main__':
    nome=sys.argv[1]; q=f'{D}part/{nome}/'; shutil.rmtree(q,ignore_errors=True) if q.startswith(D+'part/') else None; os.makedirs(q,exist_ok=True); N,pr=scrivi(nome,D+f'part/{nome}.txt'); t=time.time(); subprocess.run([D+'acqua_b',D+f'part/{nome}.txt',q[:-1]],check=True); print(nome,N,'passi in',round(time.time()-t),'s',round(sum(os.path.getsize(q+f) for f in os.listdir(q))/1e6),'MB')
