
for _p in ('/home/claude/corso/lezioni/I04/riprese.py','/home/claude/corso/lezioni/comuni/radiatore.py'): exec(compile(open(_p).read(),_p,'exec'),globals())
CI5=((-74,86,56),(-35.5,65.5,9),52,8,(-35,67,10)); PRE5=(0,3,14,.55)
@ripresa
def i05_stanza(): stanzaR(((64,96,214),(2,48,8),34,9,(0,50,12))); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
def gradi5(P,L):
    T=tinta_taglio
    for x,y,t,c in L: polig(P,[(x+a,y+b) for a,b in sagoma(-.62,.62,1.25,.30,5)],T('et5r',(.70,.10,.05)) if c else T('et5b',(.08,.30,.58)),-.030,'gradi5'); testo_p(P,x,y,.72,t,T('sc3',(.97,.97,.95)),-.036,'gradi5')
def stufa5(P,x,y,k,f,n=8): r=RadS(P,x,y,k,n); r.stato(f); return r
def tipo5(che,n=8):
    if che=='aria': return lambda i,u: 'aria' if u>.70 else .95-.25*max(0,(u-.45)/.25)
    if che=='fango': return lambda i,u: 'fango' if u<.40*math.exp(-((i-(n-1)/2)/(n*.27))**2) else (.95 if u>.62 or abs(i-(n-1)/2)>n*.33 else .95-1.1*max(0,(.62-u)/.4)*math.exp(-((i-(n-1)/2)/(n*.30))**2))
    if che=='valvola': return lambda i,u: .06
    return lambda i,u: .95-.12*(1-u)
@ripresa
def i05_mappa():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); stufa5(P,0,0,1.12,tipo5('aria')); gradi5(P,[(-4.8,3.0,'24°',False),(4.8,3.0,'24°',False),(-4.8,-3.4,'55°',True),(4.8,-3.4,'55°',True)]); return dict(n=1,anim=lambda f:None,camp=8,lastra=48)
@ripresa
def i05_tre():
    P=foglio_s(((0,-.2,42),(0,-.2,0),56,11,(0,0,0))); T=tinta_taglio; S=[]
    for x,c,t in ((-8.6,'aria','ARIA'),(0,'fango','FANGO'),(8.6,'valvola','VALVOLA')): RadS(P,x,.7,.80,6).stato(tipo5(c,6)); S.append(testo_p(P,x,-4.6,.95,t,T('sc3',(.97,.97,.95)),-.03,'gradi5'))
    def anim(f): [setattr(o,'hide_render',f<6+k*14) for k,o in enumerate(S)]
    return dict(n=52,anim=anim,camp=8,lastra=48,mobili=S,mar=.03)
@ripresa
def i05_aria():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); r=RadS(P,.4,0,1.12); S=[r.stato((lambda a: lambda i,u: 'aria' if u>a else .95-.20*max(0,(u-a+.25)/.25))(a)) for a in np.linspace(.70,1.02,10)]; x0=.4-1.12*r.w; y0=1.12*(r.H-.6); m=tinta_taglio('bolle_t',(.86,.93,.97)); A_=Sciame(P,[(x0+3.5,y0+.1),(x0-.2,y0),(x0-1.05,y0),(x0-3.0,y0+.7),(x0-4.6,y0+1.4)],26,.13,m,-.02,'aria_t',4,.10); W_=Sciame(P,[(x0-.6,y0),(x0-1.05,y0),(x0-1.7,y0-.7),(x0-2.1,y0-2.4),(x0-2.3,y0-5.5)],16,.13,tinta_taglio('rt_x',colore_t(.95)),-.02,'acqua',5,.05); K1=polig(P,[(x0-1.45,y0-.55),(x0-1.05,y0-.55),(x0-1.05,y0+.55),(x0-1.45,y0+.55)],tinta_taglio('ott1',(.80,.58,.20)),-.024,'chiave5'); k0=K1.matrix_world.copy(); c=v3(x0-1.25,y0,0)
    def anim(f): t=fra1(f,10,62); cambia(S,min(9,int(t*9.99))); K1.matrix_world=Matrix.Translation(c)@Matrix.Rotation(math.radians(80)*sm(fra(f,2,10))*(1-sm(fra(f,78,86))),4,'Y')@Matrix.Translation(-c)@k0; A_.posa(f/26.,10<f<62); W_.posa(f/16.,62<=f<80)
    return dict(n=92,anim=anim,camp=8,lastra=48,mobili=[o for L in S for o in L]+A_.o+W_.o+[K1],mar=.03)
@ripresa
def i05_chiavetta():
    Z=stanzaR(CI5); Z.libera('sfiato.vite') if Z.P['sfiato.vite'].parent is not None else None; c=Vector(in_cm(Z.centro('sfiato.vite'))); A_,u=attrezzo('chiave_sfiato'); G=bicch6(c[0]-3.4,c[1]-14.,c[2],3.4,10.); b=(c[0]-.9,c[1]-.7,c[2]); m=acqua(sporca=.9,nome='nera8',tinta=(.16,.15,.14)); J=GettiD([b],[(-16,-8,0)],[.16],m=m,fondo=c[1]-12.8,n=24,k=10,rompi=1.2,seme=3)
    def anim(f): e=1-sm(fra(f,2,14)); g=math.pi*(sm(fra(f,16,26))-sm(fra(f,66,76))); u.matrix_basis=W0@Matrix.Translation((c[0]-.4-8*e,c[1]+1*e,c[2]+6*e))@Matrix.Rotation(g,4,'X')@Matrix.Rotation(math.pi/2,4,'Z'); Z.metti('sfiato.vite',Matrix.Translation(c)@Matrix.Rotation(g,4,'X')@Matrix.Translation(-c)@Z.MW['sfiato.vite']); J.posa(f,sm(fra(f,40,46)),da=40,fino=72)
    return dict(n=84,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.chiave_sfiato')+Z.oggetti('sfiato.vite')+[J.o],mar=.03)
@ripresa
def i05_ordine():
    P=foglio_s(((0,.1,40),(0,.1,0),56,11,(0,0,0))); T=tinta_taglio; mu=T('casa5',(.80,.74,.62)); ta=T('tet5',(.60,.22,.13)); so=T('sol5',(.42,.36,.30)); polig(P,[(-8.2,-6.0),(8.2,-6.0),(8.2,3.6),(-8.2,3.6)],mu,.02,'casa5'); polig(P,[(-9.2,3.6),(9.2,3.6),(0,7.0)],ta,.018,'casa5'); [polig(P,[(-8.2,y),(8.2,y),(8.2,y+.32),(-8.2,y+.32)],so,.012,'casa5') for y in (-3.1,.3)]; polig(P,[(-8.2,-6.0),(8.2,-6.0),(8.2,-5.72),(-8.2,-5.72)],so,.012,'casa5'); V=[]; N_=[]
    for k,(x,y) in enumerate(((-4.6,-4.35),(3.4,-4.35),(-4.6,-1.0),(3.4,-1.0),(-4.6,2.35),(3.4,2.35))):
        r=RadS(P,x,y,.26,8,attacchi=False); V.append((r.stato(tipo5('aria')),r.stato(tipo5('ok')))); N_.append((polig(P,cerchio_p(x+2.6,y,.62,24),T('num5',(.10,.42,.22)),-.02,'numero5'),testo_p(P,x+2.6,y,.80,str(k+1),T('sc3',(.97,.97,.95)),-.03,'numero5')))
    def anim(f):
        for k,((a,b),q) in enumerate(zip(V,N_)): s=f>=8+k*11; [setattr(o,'hide_render',s) for o in a]; [setattr(o,'hide_render',not s) for o in b]; [setattr(o,'hide_render',not s) for o in q]
    return dict(n=84,anim=anim,camp=8,lastra=48,mobili=[o for a,b in V for o in a+b]+[o for q in N_ for o in q],mar=.03)
