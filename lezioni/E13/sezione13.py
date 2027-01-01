# LA SEZIONE: sopra il sifone trasparente (ripresa vera, telecamera ferma) si disegna il taglio a metà: tubo di mezzo, acqua, verso dell'acqua, puzza che non passa. Tutto proiettato con la stessa telecamera, quindi combacia.
import numpy as np, cv2, math
C=np.array([1.,-10.5,89.5]); nz=lambda v: np.asarray(v,float)/np.linalg.norm(v); D=nz(np.array([-1.2,-53.6,4.5])-C); R_=nz(np.cross(D,(0,1.,0))); U_=np.cross(R_,D); F_=41.5/18
def pr(P,W=1280,H=720,S=1): P=np.atleast_2d(np.asarray(P,float)); P=np.c_[P,np.zeros(len(P))] if P.shape[1]==2 else P; d=(P-C)@D; return np.c_[(1+(P-C)@R_/d*F_)*W/2*S,(1-(P-C)@U_/d*F_*16/9)*H/2*S]
RT,RE,FT=1.62,1.96,-48.6                                 # tubo di mezzo: raggio dentro e fuori, dove finisce
rb=lambda y: 3.14*math.sqrt(max(0.,1-(max(0.,-48.4-y)/2.75)**2))
YU,RU,XU=-36.95,1.58,12.6                               # l'uscita: altezza, raggio, fin dove si vede dritta
LIV0=YU-RU+.12                                            # il livello che resta sempre
ss=lambda a: (lambda a:a*a*(3-2*a))(min(1.,max(0.,a)))
def lungo(P,s):                                           # un punto e la direzione a distanza s lungo una linea spezzata
    P=np.asarray(P,float); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; s=min(max(s,0),L[-1]-1e-6); i=int(np.searchsorted(L,s,'right')-1); u=(s-L[i])/max(1e-9,L[i+1]-L[i]); return P[i]*(1-u)+P[i+1]*u,nz(P[i+1]-P[i]),L[-1]
def curva(P,n=14):                                        # smussa una spezzata
    P=np.asarray(P,float)
    for _ in range(4): Q=[P[0]]; [Q.extend((.75*a+.25*b,.25*a+.75*b)) for a,b in zip(P,P[1:])]; Q.append(P[-1]); P=np.array(Q)
    return P
V1=curva([(-.75,-26.),(-.75,-47.5),(-1.0,-49.6),(-2.45,-49.0),(-2.55,-46.),(-2.55,-40.2)]); V2=curva([(.75,-26.),(.75,-47.5),(1.0,-49.6),(2.45,-49.0),(2.55,-46.),(2.55,-39.2),(3.2,-37.5),(6.,-37.5),(12.4,-37.5)])
def disegna(I,f,entra=1.,corre=1.,puzza=0.,S=2):           # I: il fotogramma; f: tempo in secondi; entra: quanto si vede il taglio; corre: quanta acqua passa; puzza: le nuvolette
    H,W=I.shape[:2]; B=I.astype(np.float32); T=cv2.resize(I,(W*S,H*S),interpolation=cv2.INTER_CUBIC).astype(np.float32); p=lambda Q: np.round(pr(Q,W,H,S)*16).astype(np.int32)
    def piena(Q,c,a,T): L=np.zeros(T.shape[:2],np.uint8); cv2.fillPoly(L,[p(Q)],255,cv2.LINE_AA,4); m=(L.astype(np.float32)/255*a)[...,None]; return T*(1-m)+np.array(c[::-1],np.float32)*m
    liv=LIV0+.95*corre; on=lambda x: .07*math.sin(x*2.3+f*7)*corre; blu=(38,132,214); ys=np.r_[np.linspace(-51.14,-48.4,22),np.linspace(-48.,liv,12)]; fo=[(rb(y),y) for y in ys]
    inter=fo+[(x,liv+on(x)) for x in np.linspace(fo[-1][0],-fo[-1][0],15)]+[(-a,b) for a,b in fo[::-1]]
    T=piena(inter,blu,.78,T)
    # l'uscita: l'acqua corre sul fondo del tubo
    if corre>.02: T=piena([(3.0,YU-RU+.05),(XU,YU-RU+.05),(XU+.9,YU-RU+.22),(XU+1.5,YU-RU+.55)]+[(x,liv+on(x)-.10*(x-3)/9) for x in np.linspace(XU+1.3,3.0,18)],blu,.78*min(1,corre*2),T)
    # il tubo di mezzo: due pareti bianche, dentro l'acqua che scende
    T=piena([(-RT,-26.),(RT,-26.),(RT,FT),(-RT,FT)],(96,104,110),.55,T); ta=liv if corre<.02 else -26.
    T=piena([(-RT,liv),(RT,liv),(RT,FT-.02),(-RT,FT-.02)],blu,.92,T)
    if corre>.02: T=piena([(-RT*.92,-26.),(RT*.92,-26.),(RT*.92,liv),(-RT*.92,liv)],(64,154,228),.85*min(1,corre*2),T)
    for s in (-1,1): T=piena([(s*RT,-26.),(s*RE,-26.),(s*RE,FT),(s*RT,FT)],(245,247,248),.96,T)
    # le frecce bianche che camminano con l'acqua
    if corre>.02:
        for V in (V1,V2):
            L=lungo(V,0)[2]; q=(f*9.)%4.2
            while q<L:
                c,d,_=lungo(V,q); n=np.array([-d[1],d[0]]); a=.95*min(1,q/2.)*min(1,(L-q)/1.6)*min(1,corre*2); g=.62
                if a>.03: T=piena([c+d*g,c-d*g*.55+n*g*.85,c-d*g*.15,c-d*g*.55-n*g*.85],(255,255,255),a,T)
                q+=4.2
    # la puzza arriva dal muro, tocca l'acqua e torna indietro
    if puzza>.01:
        for j in range(4):
            u=((f*.42+j*.25)%1.); x=12.4-8.6*min(1.,u/.62) if u<.62 else 3.8+2.6*(u-.62)/.38; y=-36.6+.55*math.sin(u*9+j); a=puzza*.8*min(1,u/.12)*(1 if u<.62 else 1-(u-.62)/.38)
            for k,(dx,dy,r) in enumerate(((0,0,.62),(.62,.22,.48),(-.58,.15,.46),(.1,.5,.45))): th=np.linspace(0,2*np.pi,22); T=piena(np.c_[x+dx+r*np.cos(th),y+dy+r*.8*np.sin(th)],(150,168,70),a*.62,T)
    Z=cv2.resize(T,(W,H),interpolation=cv2.INTER_AREA); return np.clip(B*(1-entra)+Z*entra,0,255).astype(np.uint8)
if __name__=='__main__':
    import sys; I=cv2.imread(sys.argv[1]); I=cv2.resize(I,(1280,720)); cv2.imwrite(sys.argv[2],cv2.vconcat([cv2.hconcat([disegna(I,1.3)[:360,400:1000],disegna(I,1.55)[:360,400:1000]]),cv2.hconcat([disegna(I,2.,corre=0)[:360,400:1000],disegna(I,3.1,corre=0,puzza=1.)[:360,400:1000]])]))
