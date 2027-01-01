# DOVE VA IL BRACCIO: dalla presa (mano + pomello, legati) si trova come girare il tappo e il polso, perché il braccio venga dal basso e si vedano pollice e indice.
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from presa import *
CAMA=dict(p=np.array([-13.,80.,84.]),R=np.array([[.997,-.051,.05],[0,.701,.713],[-.071,-.711,.699]]),f=40/18)      # la telecamera della ripresa (cm: x destra, y alto, z verso chi guarda); colonne: destra, su, indietro
def schermo(P,spec=1):                                     # dove cade un punto nel quadro: -1..1 in largo, -1..1 in alto (16:9)
    v=(np.asarray(P,float)-CAMA['p'])@CAMA['R']; d=-v[...,2]; return np.stack([v[...,0]/d*CAMA['f'],v[...,1]/d*CAMA['f']*16/9,d],-1)
def polso_da(M,fh,x0=(0,0)):                               # flessione e deviazione che portano l'avambraccio lungo fh (sistema della mano)
    fh=nz(fh); r=least_squares(lambda x: (rot((0,0,1),-x[1])@rot((0,1,0),x[0])).T@M.fa-fh,x0,x_scale=[10,10]); return r.x
def scegli(M,Rg,tg,p,pom,fa,cam,libero=True,peso=(1,1,1),quanti=1):      # Rg,tg: dalla mano al pomello. pom: dove sta la cima del pomello nella scena. fa: verso dell'avambraccio. -> K (come è girato il tappo), polso
    best=[]; c=nz(np.asarray(cam)-pom)
    for ps in range(-90,95,5):
        for al in ((-6,-3,0,3,6,9,12,15,18,21) if libero else (0,)):
            for be in ((-12,-8,-4,0,4,8,12) if libero else (0,)):
                K=rot((1,0,0),al)@rot((0,0,1),be)@rot((0,1,0),ps); R=K@Rg; fh=R.T@nz(fa)
                ch=R.T@c; co=6*max(0,.66-ch[1])**2+6*max(0,ch[2]-.35)**2+3*max(0,-.35-ch[2])**2; co=co*peso[1]+peso[2]*(((al-9)/12)**2*.25+(be/9)**2*.35 if libero else 0); best.append((co,ps,al,be,K,R,fh))
    best.sort(key=lambda a:a[0]); O=[]
    for co,ps,al,be,K,R,fh in best[:900]:
        if co>best[0][0]+3: break
        fl,de=polso_da(M,fh); O.append((co+peso[0]*(((fl+9)/17)**2+((de-2)/11)**2),ps,al,be,K,R,(fl,de)))
    O.sort(key=lambda a:a[0]); return O[:quanti]
