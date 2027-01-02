# LA BACINELLA VERSATA NEL WATER, vista dagli occhi di chi la tiene: la bacinella e l'acqua si muovono come prima (f04_sec), cambiano mani, corpo e telecamera. Sistema: cm, x destra, y alto, z verso chi guarda (muro a z=0).
import sys,pickle,math,os; sys.path.insert(0,'/home/claude/corso/mani/mh'); from sifone13 import *; from tappi import slerpR
np.set_printoptions(precision=1,suppress=True); F='/home/claude/corso/mani/mh/water13.pkl'
va=lambda i,a,b: (lambda t: t*t*t*(t*(6*t-15)+10))(min(1.,max(0.,(i-a)/max(1e-6,b-a)))); T4=lambda p: np.block([[np.eye(3),np.array(p,float)[:,None]],[np.zeros((1,3)),np.ones((1,1))]]); R4=lambda w,g: (lambda M: (M.__setitem__((slice(0,3),slice(0,3)),rot(w,g)),M)[1])(np.eye(4))
# LAB: il punto del bordo da cui esce l'acqua, sopra l'angolo arrotondato della bacinella vera (37 x 27 x 11,5 cm)
LAB=np.array([-17.2,11.5,-11.1]); SEC=96; N24=int(SEC*2/1.25/1.0)
def dove(i): e=va(i,0,12); u=va(i,(SEC-22)/1.25,(SEC-4)/1.25); a=(2+13*e+74*min(1.,max(0.,(i-12.4)/38.)))*(1-.93*u); return T4((46-32.3*e+34*u,70-9.3*e+14*u,44))@R4((0,0,1),a)@R4((0,1,0),90-48.)@T4(-LAB),a      # i: dodicesimi di secondo
BAC=T4((0,72.6,-1.5))                                      # dal sistema delle prese (ORLO di sifone13) a quello della bacinella
SPEC=np.diag([-1.,1,1,1])
def sdf_bacinella(): return [estruso([(-16.4,-72.6),(16.4,-72.6),(18.45,-61.3),(-18.45,-61.3)],-12.,15.),ORLO]      # [mano destra: il fondo, mano sinistra: l'orlo]
if __name__=='__main__':
    M=PresaG(1); M.prepara(); P=[]
    for i_ in (25,45,65,85):
        for z in (0.,5.,9.):
            try: P+=orlo(M,np.array([18.5,-42.,68.]),zc=(z,),inc=(i_,),parla='orlo_w')
            except Exception as e: print('no',i_,z,repr(e)[:80])
    pickle.dump(P,open(F,'wb')); print(len(P))
