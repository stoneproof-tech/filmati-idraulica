# SI PREPARA IL WATER (F04), tutta di seguito: le due mani stendono un asciugamano vecchio davanti al water, la sinistra posa il secchio, la destra toglie tre brocche d'acqua e le versa nel secchio.
# cm, secondi; x destra, y alto dal pavimento, z verso chi lavora; la sinistra è allo specchio.
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from gesti_f4 import *; from prese_a4 import RBR,HBR,MAN; from scipy.interpolate import PchipInterpolator,CubicHermiteSpline
PA=pickle.load(open('/home/claude/corso/mani/mh/prese_a4.pkl','rb')); GL,GJ=[(o[2],np.array(o[3],float),vet(o[4])) for o in (PA['asciu'],PA['brocca'])]; GJ=(GJ[0],GJ[1]-np.array([.8,0,0]),GJ[2])      # la brocca da 2 litri è più stretta di 8 millimetri
TA=dict(ent=.15,su=1.15,alto=1.75,giu=2.75,fondo=3.45,apre=3.6,molla=3.95,via=4.7, s_ent=4.9,s_sop=6.2,s_giu=6.9,s_apre=7.1,s_molla=7.45,s_via=8.7, b_ent=6.9,b0=8.35,ciclo=5.1,fine=0.); TA['fuori']=TA['b0']+3*TA['ciclo']+.35; TA['fine']=TA['fuori']+.25
SEC=np.array([-35.,.7,61.]); HSE=26.; BAIL=14.2             # il secchio: dove sta, quanto è alto, quanto sale il manico
LIV0,CAL=35.8,1.5                                         # l'acqua all'inizio; quanto scende a ogni brocca
def perno(G,ax,f0,p):                                      # mette la presa del manico tondo (AXF, in cima) su un altro manico: ax = la direzione del manico (dalla parte del pollice), f0 = dove punta la mano, p = dove sta la cima
    a0=AXF; x0=nz(G[0][:,0]-a0*(G[0][:,0]@a0)); B0=np.c_[x0,a0,np.cross(x0,a0)]; a=nz(np.array(ax,float)); x=nz(np.array(f0,float)-a*(np.array(f0,float)@a)); B=np.c_[x,a,np.cross(x,a)]; Q=B@B0.T; return Q@G[0],np.array(p,float)+Q@(G[1]-(BF+AXF*LF)),G[2]
# ---- l'asciugamano: le due mani tengono gli angoli vicini
LX=30.5                                                      # a che distanza dal centro prende ogni mano
def lembo(t):                                              # -> dove sta il punto preso (mano destra), e di quanto il telo scende davanti alle dita (0 = piatto, 90 = pende)
    T=TA; L=[(T['ent'],(25.,42.,122.,70.)),(T['su'],(LX,47.,92.,78.)),(T['alto'],(LX,58.,77.,40.)),(T['giu'],(LX+.5,19.,95.,12.)),(T['fondo'],(LX+.5,6.5,99.5,4.))]; X=np.array([q for _,q in L]); q=PchipInterpolator([a for a,_ in L],X)(min(max(t,L[0][0]),L[-1][0])); return q[:3],q[3]
def conL(t): p,g=lembo(t); Q=RX(-g*.55); pu=np.array([0,0,-2.6]); return Q@GL[0],p+Q@(GL[1]-pu),GL[2],0.
AL=np.r_[2,22,18,8, 0,22,18,8, -2,24,20,10, -6,26,22,12, 20,-24,0,8,12, 2,6].astype(float)
def telo(t,s):                                             # s=1 destra, -1 sinistra: fanno la stessa cosa, la sinistra un niente dopo
    T=TA; t=t-(0. if s>0 else .04)
    if t<=T['apre']: return conL(t)
    R,W,v,_=conL(T['apre']); ap=AL*.55+v*.45; D=(R,W+np.array([0,.6,2.6]),ap); E=(RX(-8)@R,W+np.array([7.,13.,34.]),RIL_)
    if t<T['molla']: return via_((R,W,v),D,fr_(t,T['apre'],T['molla']))+(0.,)
    return via_(D,E,fr_(t,T['molla']-.1,T['via']),2.)+(0.,)
from gesti04 import RIL as RIL_
# ---- il secchio, portato dalla sinistra per il manico (coordinate vere; la mano è allo specchio)
def secchio_p(t):
    T=TA; L=[(T['s_ent'],(-44.,27.,112.)),(T['s_ent']+.75,(-38.,17.,80.)),(T['s_sop'],tuple(SEC+np.array([0,7.,1.]))),(T['s_giu'],tuple(SEC))]; X=np.array([q for _,q in L],float); return PchipInterpolator([a for a,_ in L],X)(min(max(t,L[0][0]),L[-1][0]))
def bail(t): return 100.*ss(fr_(t,TA['s_molla']-.05,TA['s_molla']+.5))      # quanto il manico è caduto di lato
def conS(t):
    p=secchio_p(t)*np.array([-1.,1,1]); return perno(GA,(-1.,0,0),(-.05,-1.,-.42),p+np.array([-4.6,HSE+BAIL-.2,0]))+(0.,)
def sinS(t):
    T=TA
    if t<=T['s_apre']: return conS(t)
    R,W,v,_=conS(T['s_apre']); ap=LARGA*.7+v*.3; D=(R,W+np.array([.3,-.4,1.6]),ap); D2=(R,W+np.array([2.,4.,8.]),ap); E=(RX(-10)@R,W+np.array([8.,8.,46.]),RIL_)
    if t<T['s_molla']: return via_((R,W,v),D,fr_(t,T['s_apre'],T['s_molla']))+(0.,)
    u=fr_(t,T['s_molla'],T['s_via']); X=misto(D,D2,s5(u/.5)); q=misto(X,E,s5((u-.25)/.75)); return q+(0.,)
# ---- la brocca
def brocca(t):                                             # -> base, inclinazione (gradi, verso sinistra), giro attorno a y
    T=TA; F0=(56.,46.,96.,8.,0.); u=t-T['b0']; c=T['ciclo']; L=[(T['b_ent'],F0),(T['b0']-.55,(24.,50.,58.,30.,-10.))]
    for k in range(3):
        l=LIV0-k*CAL; l2=l-CAL; b=T['b0']+k*c
        su=(0.,.1,.75)[k]; L+=[(b+.10,(9.,l+13.,46.,80.,-30.)),(b+.75,(7.,l+4.1+su,44.4,97.,-40.)),(b+1.0,(6.8,l+.6+su,44.6,84.,-40.)),(b+1.45,(5.6,l-4.0+su,43.4,62.,-40.)),(b+1.68,(4.5,l-4.3+su,43.,45.,-40.)),(b+1.95,(4.,l+.8,43.,24.,-36.)),(b+2.45,(3.,l+13.5,45.,3.,-24.)),(b+3.15,(-15.5,42.,57.,16.,-4.)),(b+3.45,(-17.,42.,60.5,58.,0.)),(b+3.95,(-17.5,43.,61.,86.,0.)),(b+4.45,(-17.,44.5,61.,104.,0.)),(b+4.75,(-14.5,46.,60.,92.,-6.))]
    L.append((T['fuori'],F0)); X=np.array([q for _,q in L],float); tt=[a for a,_ in L]; q=PchipInterpolator(tt,X)(min(max(t,tt[0]),tt[-1])); return q[:3],q[3],q[4]
def M_brocca(t): p,g,y=brocca(t); return RY(y)@RZ(g),p
def conB(t): Q,p=M_brocca(t); return Q@GJ[0],p+Q@GJ[1],GJ[2],0.
def livello(t):                                            # l'acqua del water: scende mentre la brocca si riempie
    T=TA; l=LIV0
    for k in range(3): b=T['b0']+k*T['ciclo']; l-=CAL*ss(fr_(t,b+.72,b+1.72))
    return l
def versa(t):                                              # (quale brocca, quanto ne ha versata 0..1)
    T=TA
    for k in range(3):
        b=T['b0']+k*T['ciclo']
        if t<b+4.9: return k,ss(fr_(t,b+3.42,b+4.5))
    return 2,1.
TEMPI['A']=TA
def mano_A(h,t):
    T=TA
    if h==0: return telo(t,1) if t<(T['via']+T['b_ent'])/2 else conB(t)
    return telo(t,-1) if t<4.8 else sinS(t)
def fuori_A(h,t):
    T=TA
    if h==0: return t<T['ent']-.02 or T['via']+.02<t<T['b_ent']-.02 or t>T['fuori']+.02
    return t<T['ent']-.02 or 4.72<t<T['s_ent']-.02 or t>T['s_via']+.02
_m,_f=mano_,fuori_
def mano_(che,h,t): return mano_A(h,t) if che=='A' else _m(che,h,t)
def fuori_(che,h,t): return fuori_A(h,t) if che=='A' else _f(che,h,t)
