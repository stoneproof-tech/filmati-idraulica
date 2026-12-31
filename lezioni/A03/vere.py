
if 'tavolo_vero' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/tavolo.py').read(),'tavolo.py','exec'),globals())
FOTO3=(('foto_tubo','d04_goccia',40,'tubo','sempre, acqua pulita'),('foto_scarico','e02_gocciola',45,'scarico','solo quando si usa'),('foto_condensa','c01_condensa',0,'condensa','goccioline sul freddo'),('foto_schizzi','d01_poca',30,'schizzi','mentre ci si lava'))
def stampa3(nome,file,x,z,gradi,titolo,sotto,segno=None,seme=7,w=12.4,h=10.6):
    W=64; C=Foglio(w,h,x,z,gradi,.05,seme,nome,W,.30); I=C.vuoto((252,252,250)); q=Image.open(file).convert('RGB'); a,b=int((w-.9)*W),int(7.15*W); r=max(a/q.width,b/q.height); q=q.resize((int(q.width*r)+1,int(q.height*r)+1),Image.LANCZOS); q=q.crop(((q.width-a)//2,(q.height-b)//2,(q.width-a)//2+a,(q.height-b)//2+b)); I.paste(q,(int(.45*W),int(.45*W))); d=ImageDraw.Draw(I)
    d.text((.8*W,7.45*W),titolo,font=car('manob',1.38*W),fill=(20,24,30)); d.text((.85*W,9.02*W),sotto,font=car('mano',.98*W),fill=(28,54,140))
    if segno=='x':
        rg=np.random.default_rng(seme)
        for (x0,y0),(x1,y1) in (((1.5,1.2),(w-1.6,6.9)),((w-1.5,1.0),(1.6,7.0))):
            P=[(x0+(x1-x0)*t+.10*math.sin(t*5+seme)+rg.normal(0,.010),y0+(y1-y0)*t+.12*math.sin(t*4+1+seme)) for t in np.linspace(0,1,40)]; [d.ellipse((px*W-.20*W,py*W-.20*W,px*W+.20*W,py*W+.20*W),fill=(196,24,20)) for a_,b_ in zip(P,P[1:]) for t in np.linspace(0,1,9) for px,py in (((a_[0]+(b_[0]-a_[0])*t),(a_[1]+(b_[1]-a_[1])*t)),)]
    if segno=='o':
        P=[(w/2+(w/2-.75)*(1+.012*t)*math.cos(t),4.05+3.35*(1+.010*t)*math.sin(t)) for t in np.linspace(-2.0,4.55,150)]; [d.ellipse((px*W-.17*W,py*W-.17*W,px*W+.17*W,py*W+.17*W),fill=(20,140,64)) for a_,b_ in zip(P,P[1:]) for t in np.linspace(0,1,5) for px,py in (((a_[0]+(b_[0]-a_[0])*t),(a_[1]+(b_[1]-a_[1])*t)),)]
    C.mostra(I); return C
def quattro3v(via=(),questa=None):
    tavolo_vero(((3,47,30),(.4,0,0),50,9,(0,.4,0)),tazza=False); L=[]
    for i,(n,r,f,t,s_) in enumerate(FOTO3): x,z=(-6.75,6.75)[i%2],(-5.75,5.75)[i//2]; L.append(stampa3(n,foto_di(r,f),x,z,(1.6,-1.2,-1.0,1.8)[i],t,s_,'x' if i in via else 'o' if i==questa else None,i+3))
    inquadra([C.dove(a*C.ppc,b*C.ppc) for C in L for a in (.1,C.w-.1) for b in (.1,C.h-.1)],(.03,.90,.42),marg=(.05,.035)); P_=Penna(col=(.45,.012,.010) if questa is None else (.02,.25,.08)); P_.giu(15.6,3.2,82); return dict(n=1,anim=lambda f: None,camp=16,lastra=88)
@ripresa
def a03_quattro(): return quattro3v()
@ripresa
def a03_due(): return quattro3v((0,2))
@ripresa
def a03_una(): return quattro3v((0,2,3),1)
