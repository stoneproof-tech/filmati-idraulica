# il foglio bagnato: lo stesso fotogramma finale, con la macchia d'acqua sulla carta e la goccia appesa al bicchiere (dipinte sopra, perché succede solo se qualcosa va storto)
import cv2,numpy as np,sys
a=cv2.imread(sys.argv[1]).astype(np.float32); H,W=a.shape[:2]; rg=np.random.default_rng(4); Y,X=np.mgrid[0:H,0:W].astype(np.float32)
def rum(s,seme): r=np.random.default_rng(seme).normal(size=(H//s+3,W//s+3)).astype(np.float32); return cv2.resize(cv2.GaussianBlur(r,(0,0),1.1),(W+s*2,H+s*2),interpolation=cv2.INTER_CUBIC)[:H,:W]
n=rum(22,1)*.30+rum(7,2)*.07
def macchia(cx,cy,rx,ry,f=.80):
    global a
    d=np.hypot((X-cx)/rx,(Y-cy)/ry)+n; m=np.clip((1.-d)/.055,0,1); bordo=np.exp(-((d-.965)/.045)**2)*.10; k=1-m*(1-f)-bordo*(d<1.06); a*=k[...,None]**np.array([.97,1.,1.02],np.float32); luc=np.clip(1-np.hypot((X-cx+rx*.3)/(rx*.38),(Y-cy+ry*.28)/(ry*.30)),0,1)*m*.10; a=a+(255-a)*luc[...,None]
macchia(668,566,78,34,.84); macchia(752,540,13,6,.84); macchia(601,602,16,7,.84); macchia(716,606,8,4,.86)
# la goccia appesa sotto il bicchiere, e una che cade
def goccia(cx,cy,r,al):
    global a
    d=np.hypot((X-cx)/r,(Y-cy)/(r*al)); m=np.clip((1-d)/.18,0,1)[...,None]; base=np.array([150,152,150],np.float32)*(0.62+.5*np.clip((Y-cy)/(r*al),-1,1))[...,None]; a=a*(1-m*.86)+base*m*.86; l=np.clip(1-np.hypot((X-cx+r*.30)/(r*.28),(Y-cy+r*al*.25)/(r*al*.22)),0,1)[...,None]; a=a+(250-a)*l*.9
goccia(659,314,5.2,1.35); goccia(660,438,4.0,1.7)
if len(sys.argv)>3:                                      # seconda immagine: l'acqua viene dalla ghiera in alto e scende lungo il corpo
    def riga(P,w):                                       # un filo d'acqua sulla plastica: bordo scuro, luce in mezzo
        global a
        for (x0,y0),(x1,y1) in zip(P,P[1:]):
            t=np.clip((Y-y0)/max(1,(y1-y0)),0,1); d=np.abs(X-(x0+(x1-x0)*t)); k=((Y>=y0)&(Y<y1)).astype(np.float32); m=np.clip((w-d)/1.,0,1)*k; l=np.clip((w*.38-np.abs(X-(x0+(x1-x0)*t)+w*.3))/.8,0,1)*k; a=a*(1-.30*m[...,None]); a=a+(255-a)*(.62*l)[...,None]
    def liscia(P): y=np.array([p[1] for p in P],float); x=np.array([p[0] for p in P],float); q=np.linspace(y[0],y[-1],24); c=np.polyfit(y,x,len(P)-1); return list(zip(np.polyval(c,q),q))
    riga(liscia([(672,65),(675,92),(671,122),(673,160)]),3.); riga(liscia([(671,230),(673,258),(668,290),(662,311)]),2.7); goccia(672,67,5.0,1.25); goccia(673,158,4.4,1.5); goccia(624,64,4.2,1.3)
cv2.imwrite(sys.argv[2],np.clip(a,0,255).astype(np.uint8),[1,96])
