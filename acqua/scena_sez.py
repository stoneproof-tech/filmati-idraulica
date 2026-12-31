
import math,sys,os,subprocess,time,shutil
D='/home/claude/corso/acqua/'; PASSO=1.25; T=16; K=T*5; NF=101
sm=lambda t:(lambda u:u*u*(3-2*u))(min(1,max(0,t)))
def ciclo(f,T,giu=.42): t=(f%T)/T; return sm(t/giu) if t<giu else 1-sm((t-giu-.06)/(.34)) if t>giu+.06 else 1
def g(f): return ciclo(f,T)*1.3-.3 if f<K else (-.3+.3*sm((f-K)/6))
def amp(f): return min(1,.45+.14*(f//T)) if f<K else 0
def tappo(f): a=min(1,.45+.14*(f/T)); return (-.055*max(0,g(f))+.095*max(0,-g(f)))*a*1.3 if f<K else 0
def colonna(f): a=min(1,.45+.14*(f/T)); return -.30*g(f)*a
def portata(f): u=(f-K); return -9.4*sm((u+.6)/5.5)
def scrivi(q,n=NF,pre=14,ss=5):
    N=(n-1)*2+1; R=[]; v0=0
    for k in range(N):
        f=k/2*PASSO; f0=max(0,f-PASSO/2); A=(.17/.42)**2
        v=(colonna(f)-colonna(f0))*24*A if f<K else portata(f)*A
        R.append((v,tappo(f),.012))
    open(q,'w').write(f'{N} {pre} {ss} {int(K/PASSO*2)}\n'+'\n'.join('%.5f %.5f %.4f'%r for r in R)); return N
if __name__=='__main__':
    q=D+'part/sez/'; shutil.rmtree(q,ignore_errors=True); os.makedirs(q); N=scrivi(D+'part/sez.txt'); t=time.time(); subprocess.run([D+'sezione',D+'part/sez.txt',q[:-1]],check=True); print(N,'passi in',round(time.time()-t),'s')
