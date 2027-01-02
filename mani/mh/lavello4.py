# IL LAVELLO DI CUCINA VISTO DA CHI STA IN PIEDI: distanza dall'acciaio (cm, positiva dove si può stare). x destra, y alto, z verso chi guarda. Vasca di destra: centro (0,0); di sinistra: (-39,0). Per la mano sinistra (allo specchio) x cambia segno.
import sys,pickle,math,os; sys.path.insert(0,'/home/claude/corso/mani/mh'); from sifone13 import *; from tappi import slerpR
np.set_printoptions(precision=1,suppress=True)
HW_,HD_,RA_,PIANO_,FONDO_=17.0,20.2,7.4,.34,-18.57
def _w(x,z,cx):                                            # quanto si è dentro la pianta della vasca (cm)
    a=np.abs(x-cx)-(HW_-1.35-6.05); b=np.abs(z)-(HD_-1.35-6.05); return 6.05-(np.hypot(np.maximum(a,0),np.maximum(b,0))+np.minimum(np.maximum(a,b),0))
def acciaio_(P,sp=1.):
    P=np.asarray(P,float); x,y,z=P[...,0]*sp,P[...,1],P[...,2]; w=np.maximum(_w(x,z,0.),_w(x,z,-39.)); so=y-PIANO_; fo=y-FONDO_
    sopra=np.where(w<0,so,np.hypot(np.maximum(so,0),np.maximum(w,0))); sotto=np.minimum(w,fo); d=np.where(so>=0,sopra,np.where(w<0,np.maximum(w,-9.),sotto)); av=z-31.5; return np.where(av>0,np.where(so>0,np.hypot(so,av),av),d)      # davanti al piano (z>31,5) c'è l'aria: lì sta chi lavora
acc_d=lambda P: acciaio_(P); acc_s=lambda P: acciaio_(P,-1.)
def ellisse(c,r):                                          # lo straccio appallottolato: un ellissoide (distanza quasi esatta)
    c=np.array(c,float); r=np.array(r,float)
    def f(P): q=(np.asarray(P,float)-c)/r; k0=np.linalg.norm(q,axis=-1); k1=np.linalg.norm(q/r,axis=-1)+1e-9; return k0*(k0-1)/k1
    return f
RS=([0,4,8,13,18,26],[3.2,4.6,6.0,6.8,5.6,5.6])
def luce4(W,f,F=acc_d,lim=26.): s=np.arange(3.,lim,1.); P=W+nz(f)*s[:,None]; return float((F(P)-np.interp(s,*RS)).min())
