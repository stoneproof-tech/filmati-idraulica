
for _p in ('/home/claude/corso/lezioni/I08/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CI11=((22,98,116),(0,74,-4),36,9,(0,75,-2)); CI11F=((4,104,62),(-8,88.5,-4),50,8,(-8,89,-3)); CI11T=((-2,82,60),(-16,63,-4),50,8,(-17,64,-2))
def coll11(cam=CI11,via=()):
    Z=importa('I11',togli=('cas','telo'),nomi={'muro':'muro_casa','muro_lato':'muro_casa'}); luce_bagno(forza=.8); area('davanti',v3(70,160,190),v3(0,74,0),(8,8),640,(1,.98,.95)); [Z.mostra(i,False) for i in via if i in Z.P]; [Z.libera(i) for i in Z.P if (i.startswith(('col.gall','col.test','col.fl','col.sfv')) or i.endswith('.leva')) and Z.P[i].parent is not None]; cam_cm(*cam); return Z
@ripresa
def i11_collettore(): coll11(); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def i11_flussometri(): Z=coll11(CI11F); [Z.metti('col.gall_%d'%i,Matrix.Translation((0,d,0))@Z.MW['col.gall_%d'%i]) for i,d in ((1,.9),(2,-.9),(3,-1.2),(4,-.8),(5,-1.0))]; return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def i11_testina():
    Z=coll11(CI11T); c=Vector((-20,62,-4))
    def anim(f): t=min(1,max(0,fra(f,4,40))); s=sm(fra(f,42,60)); Z.metti('col.test_1',Matrix.Translation(c+Vector((-2*s,1.6*t+9*s,6*s)))@Matrix.Rotation(t*2*math.pi*2.4,4,'Y')@Matrix.Translation(-c)@Z.MW['col.test_1'])
    return dict(n=66,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('col.test_1'),mar=.03)
@ripresa
def i11_sale():
    Z=coll11(CI11F,via=('col.test_1',)); [Z.metti('col.gall_%d'%i,Matrix.Translation((0,d,0))@Z.MW['col.gall_%d'%i]) for i,d in ((2,-.9),(3,-1.2),(4,-.8),(5,-1.0))]
    def anim(f): Z.metti('col.gall_1',Matrix.Translation((0,.9-1.9*sm(fra(f,8,36))+.05*math.sin(f*.5)*(f>36),0))@Z.MW['col.gall_1'])
    return dict(n=52,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('col.gall_1'),mar=.03)
def stanza11(P,x,y,l,h,f,n=7,passo=None,w=.30,d=-.004):
    m=.55; X0,X1,Y0,Y1=x+m,x+l-m,y+m,y+h-m; L=[]
    for i in range(n): yy=Y1-(Y1-Y0)*i/(n-1); L+= [(X0,yy),(X1,yy)] if i%2==0 else [(X1,yy),(X0,yy)]
    C=[(v.x,v.y) for v in curva([Vector((a,b,0)) for a,b in L],.14,min(.45,(Y1-Y0)/(n-1)*.49))]; S_=np.r_[0,np.cumsum([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(C,C[1:])])]; N=26; O=[]
    for i in range(N): a,b=S_[-1]*i/N,S_[-1]*(i+1.03)/N; k=[a]+[s for s in S_ if a<s<b]+[min(b,S_[-1])]; Q=list(zip(np.interp(k,S_,[c[0] for c in C]),np.interp(k,S_,[c[1] for c in C]))); t=round(max(0,min(1,f((i+.5)/N)))*8)/8; o=nastro_l(P,Q,w,tinta_taglio('rt_%.2f_%.2f_%.2f'%colore_t(t),colore_t(t)),d,'tubo11'); o['liscio']=1; O.append(o)
    return O,C
def tratto_l(X,Y,S_,a,b):
    k=[a]+[s for s in S_ if a<s<b]+[max(a+1e-3,min(b,S_[-1]))]; return list(zip(np.interp(k,S_,X),np.interp(k,S_,Y)))
def pianta11(P):
    T=tinta_taglio; pv=T('pvm11',(.52,.46,.38)); mu=T('mur11',(.86,.84,.78)); Q=[(-10.4,.3,6.4,4.6),(-3.6,.3,7.2,4.6),(4.0,.3,6.4,4.6),(-10.4,-4.9,10.2,4.8),(.2,-4.9,10.2,4.8)]; polig(P,[(-10.8,-5.3),(10.8,-5.3),(10.8,5.3),(-10.8,5.3)],mu,.02,'casa11'); [polig(P,[(x,y),(x+l,y),(x+l,y+h),(x,y+h)],pv,.014,'pavimento11') for x,y,l,h in Q]; return Q
@ripresa
def i11_pianta():
    P=foglio_s(((0,0,36),(0,0,0),56,11,(0,0,0))); Q=pianta11(P); W=[]
    for k,(x,y,l,h) in enumerate(Q):
        O,C=stanza11(P,x,y,l,h,(lambda u: .85-.35*u) if k else (lambda u: .0),7 if k!=1 else 7); 
        if k: W.append(Sciame(P,C,14,.09,tinta_taglio('bolle_t',(.86,.93,.97)),-.012,'acqua',k+3,.04))
    def anim(f): [w.posa(f/90.) for w in W]
    return dict(n=60,anim=anim,camp=8,lastra=48,mobili=[o for w in W for o in w.o],mar=.03)
@ripresa
def i11_aria():
    P=foglio_s(((0,0,30),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; polig(P,[(-9.2,-4.9),(9.2,-4.9),(9.2,4.9),(-9.2,4.9)],T('pvm11',(.52,.46,.38)),.014,'pavimento11'); O,C=stanza11(P,-9.2,-4.9,18.4,9.8,lambda u: .0,7,w=.62); C2=[]; S_=np.r_[0,np.cumsum([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(C,C[1:])])]; X=[c[0] for c in C]; Y=[c[1] for c in C]; ar=T('ari2',(.72,.80,.86)); B=[]
    for u in np.linspace(.42,1.0,30): q=nastro_l(P,tratto_l(X,Y,S_,S_[-1]*max(0,u-.10),S_[-1]*u),.50,ar,-.010,'aria_t'); q['liscio']=1; B.append(q)
    H_=[]
    for u in np.linspace(.0,1.0,24): q=nastro_l(P,tratto_l(X,Y,S_,0,S_[-1]*max(.02,u)),.62,T('rt_c11',colore_t(.85)),-.007,'tubo11'); q['liscio']=1; H_.append(q)
    def anim(f): t=fra1(f,18,74); j=min(29,int(t*29.99)); [setattr(o,'hide_render',i!=j or t>=1) for i,o in enumerate(B)]; u=.42+.58*t-.10; k=min(23,int(max(0,u if t>0 else 0)*23.99)) if t<1 else 23; [setattr(o,'hide_render',i!=k or t<=0) for i,o in enumerate(H_)]
    return dict(n=84,anim=anim,camp=8,lastra=48,mobili=B+H_,mar=.03)
@ripresa
def i11_strato():
    P=foglio_s(((0,-.3,34),(0,-.3,0),56,11,(0,0,0))); T=tinta_taglio; [polig(P,[(-10.5,a),(10.5,a),(10.5,b),(-10.5,b)],T(n_,c),.02,k) for a,b,n_,c,k in ((-6.2,-4.6,'sol11',(.42,.38,.34),'solaio11'),(-4.6,-2.4,'iso11',(.86,.76,.44),'isolante11'),(-2.4,1.2,'mas2',(.55,.54,.51),'massetto_t2'),(1.2,1.9,'pia11',(.62,.36,.26),'piastrella_t2'))]
    for x in (-7.5,-2.5,2.5,7.5): polig(P,cerchio_p(x,-1.55,.80,32),T('pex11',(.80,.80,.76)),.004,'tubo11'); polig(P,cerchio_p(x,-1.55,.60,28),T('avq3',colore_t(.75)),.002,'acqua')
    C=[Sciame(P,[(x+dx*.5,-.7),(x+dx,.8),(x+dx*1.2,2.0),(x+dx*1.2,5.2)],9,.12,T('cal6',(.98,.45,.16)),-.010,'calore6',k+2,.18) for k,(x,dx) in enumerate([(x,dx) for x in (-7.5,-2.5,2.5,7.5) for dx in (-1.1,0.,1.1)])]
    def anim(f): [c.posa(f/80.+i*.08) for i,c in enumerate(C)]
    return dict(n=60,anim=anim,camp=8,lastra=48,mobili=[o for c in C for o in c.o],mar=.03)
