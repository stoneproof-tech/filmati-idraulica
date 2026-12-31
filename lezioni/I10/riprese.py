
for _p in ('/home/claude/corso/lezioni/I09/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CI10=((40,134,82),(10.5,121.5,15),50,8,(10,122,18))
def pompa10(cam=CI10,via=()):
    Z=importa('I10',solo=('cald.pompa','cald.vite_pompa','cald.albero')); luce_bagno(forza=.8); area('davanti',v3(70,170,170),v3(10,120,14),(8,8),620,(1,.98,.95)); mu,_=mat('int10',c=(.62,.60,.56),r=.85); w=scatola('muro_casa',v3(0,130,-1),(30,.2,30),mu,.0); w['nome']='muro_casa'; bpy.context.view_layer.update(); V=np.concatenate([np.array([o.matrix_world@v.co for v in o.data.vertices]) for o in Z.oggetti('cald.pompa')])/K; y0,y1=V[:,2].min(),V[:,2].max(); x0=10.; z0=13.; cu,_=mat('ram10',c=(.52,.26,.15),m=1.,r=.26); ot,_=mat('ott10',c=(.60,.42,.16),m=1.,r=.28); ro,_=mat('lev10',c=(.55,.02,.015),r=.35,coat=.3); O=[]
    for a,b in ((y1-1.2,y1+60),(y0+1.2,y0-60)): O.append(tubo([v3(x0,a,z0),v3(x0,b,z0)],.11,32,cu,'tubo10'))
    for s_,y in ((1,y1),(-1,y0)):
        for h,r in ((0,2.3),(6.2,1.9)): c=cil('dado10',[(1.0,0),(r,0),(r,1.7),(1.0,1.7)],ot,6,True,False); c.matrix_world=Matrix.Translation(v3(x0,y+s_*h-(1.7 if s_<0 else 0),z0)); O.append(c)
        b=cil('valvola10',[(1.1,0),(1.75,.3),(2.1,2.),(2.1,3.),(1.75,4.6),(1.1,4.9)],ot,48,True); b.matrix_world=Matrix.Translation(v3(x0,y+s_*1.5-(4.9 if s_<0 else 0),z0)); O.append(b); l=scat('valvola10',x0-.6,x0+.6,y+s_*4.0-(4.6 if s_<0 else 0),y+s_*4.0+(4.6 if s_>0 else 0),z0+2.6,z0+3.0,ro,.18); O.append(l)
    [o.__setitem__('nome',o.name.split('.')[0]) for o in O]; [Z.mostra(i,False) for i in via if i in Z.P]; [Z.libera(i) for i in ('cald.vite_pompa','cald.albero') if Z.P[i].parent is not None]; affila(Z,'cald.pompa'); cam_cm(*cam); return Z
@ripresa
def i10_pompa(): pompa10(((58,140,120),(10,121,13),42,9,(10,122,16))); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def i10_vite():
    Z=pompa10(); c=Vector(in_cm(Z.centro('cald.vite_pompa'))); A_,u=attrezzo('cacciavite_taglio'); G=[goccia_mesh() for _ in range(3)]
    def anim(f):
        e=1-sm(fra(f,2,14)); t=fra1(f,16,56); fu=sm(fra(f,56,64)); s=sm(fra(f,60,76)); D=Vector((5*s,-3*s,1.2*t+9*s)); Z.metti('cald.vite_pompa',Matrix.Translation(c+D)@Matrix.Rotation(t*2*math.pi*2.5,4,'Z')@Matrix.Translation(-c)@Z.MW['cald.vite_pompa']); u.matrix_basis=W0@Matrix.Translation(c+Vector((3*e+7*fu,3*e+8*fu,.5+1.2*t+10*e+14*fu)))@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(-t*2*math.pi*2.5,4,'Y')
        for k,g in enumerate(G): w=(f-34-k*13)/24.; y=c.y-1.6-490*w*w; g.hide_render=not(w>=0 and y>96); g.location=v3(c.x+.2,y,c.z+.6); g.scale=(.034,.034,.044)
    return dict(n=84,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.cacciavite_taglio')+Z.oggetti('cald.vite_pompa')+G,mar=.03)
@ripresa
def i10_sblocca():
    Z=pompa10(((32,130,66),(10.3,121.7,17),58,8,(10,122,19)),via=('cald.vite_pompa',)); c=Vector(in_cm(Z.centro('cald.albero'))); A_,u=attrezzo('cacciavite_taglio')
    def anim(f):
        e=1-sm(fra(f,2,14)); g=0.
        for t0,t1,a,b in ((16,24,0,14),(24,32,14,-10),(32,40,-10,40),(40,50,40,-50),(50,62,-50,110),(62,86,110,470)):
            if f>=t0: g=a+(b-a)*sm(fra(f,t0,t1))
        g=math.radians(g); Z.metti('cald.albero',Matrix.Translation(c)@Matrix.Rotation(g,4,'Z')@Matrix.Translation(-c)@Z.MW['cald.albero']); u.matrix_basis=W0@Matrix.Translation(c+Vector((3*e,3*e,.35+10*e)))@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(-g,4,'Y')
    return dict(n=94,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.cacciavite_taglio')+Z.oggetti('cald.albero'),mar=.03)
class PompaS:
    def __init__(s,P,x,y,k=1.,crosta=True):
        T=tinta_taglio; s.P,s.x,s.y,s.k=P,x,y,k; q=s.q=lambda Q: [(x+a*k,y+b*k) for a,b in Q]; gh,aq,gi=T('ghi10',(.16,.34,.22)),T('avq2',colore_t(.7)),T('gir10',(.86,.70,.28)); polig(P,q(cerchio_p(0,0,3.6,64)),gh,.03,'circolatore_t'); [polig(P,q([(-1.5,s_*2.6),(1.5,s_*2.6),(1.5,s_*7.4),(-1.5,s_*7.4)]),gh,.03,'circolatore_t') for s_ in (1,-1)]; polig(P,q(cerchio_p(0,0,3.05,64)),aq,.026,'acqua'); [polig(P,q([(-1.0,s_*2.4),(1.0,s_*2.4),(1.0,s_*7.4),(-1.0,s_*7.4)]),aq,.024,'acqua') for s_ in (1,-1)]
        Q=[cerchio_p(0,0,.75,24)]
        for i in range(6): a=math.pi*2*i/6; Q.append([(math.cos(a+b)*r,math.sin(a+b)*r) for r,b in ((.6,-.25),(1.2,.02),(1.9,.32),(2.45,.62),(2.55,.52),(2.0,.20),(1.3,-.12),(.75,-.42))])
        s.g=quadri_p(P,[q(w) for w in Q],gi,.010,'girante10',True); s.al=polig(P,q(cerchio_p(0,0,.34,20)),T('acs2',(.62,.64,.67)),.004,'albero10'); s.ta=polig(P,q([(-.30,-.055),(.30,-.055),(.30,.055),(-.30,.055)]),T('sc4',(.05,.05,.06)),.002,'albero10'); s.M=[(o,o.matrix_world.copy()) for o in (s.g,s.al,s.ta)]; s.cr=[]
        if crosta:
            rg=np.random.default_rng(5)
            for i in range(22): a=rg.uniform(0,6.28); r=rg.uniform(2.35,3.0); s.cr.append(polig(P,q([(r*math.cos(a)+.24*(1+.4*math.sin(3*t))*math.cos(t),r*math.sin(a)+.24*(1+.4*math.sin(3*t))*math.sin(t)) for t in np.linspace(0,6.28,10)[:-1]]),T('cal9',(.86,.83,.74)),.006,'calcare_t'))
    def gira(s,a): c=v3(s.x,s.y,0); [setattr(o,'matrix_world',Matrix.Translation(c)@Matrix.Rotation(a,4,'Y')@Matrix.Translation(-c)@m) for o,m in s.M]
    def oggetti(s): return [o for o,_ in s.M]+s.cr
@ripresa
def i10_dentro():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); S=PompaS(P,0,0,.86); L=[(0,-6.2),(0,-2.2),(1.9,-1.2),(2.2,.6),(1.2,2.0),(0,2.6),(0,6.2)]; W=Sciame(P,L,24,.13,tinta_taglio('bolle_t',(.86,.93,.97)),-.004,'acqua',4,.34); D=[(o,o.matrix_world.copy(),i) for i,o in enumerate(S.cr)]
    def anim(f):
        g=0.
        for t0,t1,a,b in ((8,16,0,10),(16,24,10,-8),(24,32,-8,25),(32,40,25,-30),(40,50,-30,60)):
            if f>=t0: g=a+(b-a)*sm(fra(f,t0,t1))
        if f>54: g=60+(f-54)**2*.35 if f<74 else 60+140+(f-74)*14.
        S.gira(-math.radians(g))
        for o,m0,i in D: u=fra1(f,26+i*1.3,36+i*1.3); o.hide_render=u>=1; o.matrix_world=Matrix.Translation(v3(.3*u,1.6*u,0))@m0
        W.posa(max(0,f-60)/26.,f>60)
    return dict(n=104,anim=anim,camp=8,lastra=48,mobili=S.oggetti()+W.o,mar=.03)
@ripresa
def i10_giro():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; cu=T('ram8',(.72,.36,.18)); polig(P,[(-11.4,-3.2),(-7.4,-3.2),(-7.4,3.6),(-11.4,3.6)],T('boi1',(.86,.86,.85)),.01,'caldaia10'); polig(P,[(x-9.4,y-.6) for x,y in ((0,2.2),(.7,1.0),(.8,.2),(.4,-.5),(-.4,-.5),(-.8,.2),(-.5,.9))],T('fia10',(.98,.45,.10)),.004,'caldaia10'); r=RadS(P,6.2,0,.98,7,attacchi=False); w=.98*r.w; h=.98*(r.H-.6)
    M_=[(-7.4,h),(6.2-w,h)]; R_=[(6.2-w,-h),(-3.0,-h),(-7.4,-h)]; L1=[(-7.4,-2.6),(-6.6,-2.6),(-6.6,-h),(6.2-w,-h)]; L0=[(-7.4,2.8),(-6.6,2.8),(-6.6,h),(6.2-w,h)]
    for L in (L0,L1): nastro_l(P,L,.80,cu,.012,'tubo_t')
    def linea(L,ts,d=.006): return [nastro_l(P,[(L[0][0]+(L[-1][0]-L[0][0])*0,0)]*0+q,.50,tinta_taglio('rt_%.2f_%.2f_%.2f'%colore_t(round(t*8)/8),colore_t(round(t*8)/8)),d,'acqua') for q,t in ts]
    def pezzi(L,n,f): C=[(v.x,v.y) for v in curva([Vector((x,y,0)) for x,y in L],.2,.05)]; S_=np.r_[0,np.cumsum([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(C,C[1:])])]; X=np.interp(np.linspace(0,S_[-1],n+1),S_,[c[0] for c in C]); Y=np.interp(np.linspace(0,S_[-1],n+1),S_,[c[1] for c in C]); O=[nastro_l(P,[(X[i],Y[i]),(X[i+1],Y[i+1])],.50,tinta_taglio('rt_%.2f_%.2f_%.2f'%colore_t(round(max(0,min(1,f(i/n)))*8)/8),colore_t(round(max(0,min(1,f(i/n)))*8)/8)),.006,'acqua') for i in range(n)]; [o.__setitem__('liscio',1) for o in O]; return O
    ST=[]
    for k in np.linspace(0,1,8): fr=k*3.0; ST.append(pezzi(L0,14,lambda u: 1.-max(0,(u-.12-fr)*3.))+r.stato(lambda i,u: .92*max(0,min(1,(fr-1.05-(i/7.)*.5-(1-u)*.5)*2.2)))+pezzi(L1,14,lambda u: .70*max(0,min(1,(fr-2.05-(1-u)*.5)*2.4))))
    pm=[polig(P,cerchio_p(-3.6,-h,1.15,36),T('ghi10',(.16,.34,.22)),-.004,'circolatore_t')]; tr=polig(P,[(-3.6+a,-h+b) for a,b in ((.55,-.62),(.55,.62),(-.72,0))],T('sc3',(.97,.97,.95)),-.008,'circolatore_t'); t0=tr.matrix_world.copy(); c=v3(-3.6,-h,0); W=Sciame(P,[(-7.4,2.8),(-6.6,2.8),(-6.6,h),(6.2+w-.6,h),(6.2+w-.6,-h),(-6.6,-h),(-6.6,-2.6),(-7.4,-2.6)],26,.11,T('bolle_t',(.86,.93,.97)),-.012,'acqua',4,.10); X_=nastro_l(P,[(-4.5,-h+.9),(-2.7,-h-.9)],.34,T('all4',(.90,.10,.04)),-.014,'fermo10')
    def anim(f): k=fra1(f,22,88); cambia(ST,min(7,int(k*7.99))); X_.hide_render=f>=18; W.posa(max(0,f-20)/60.,f>20)
    return dict(n=100,anim=anim,camp=8,lastra=48,mobili=[o for L in ST for o in L]+W.o+[X_],mar=.03)
@ripresa
def i10_rimetti():
    d=i10_vite(); a0,n=d['anim'],d['n']; G=[o for o in d['mobili'] if o.name.startswith('goccia')]
    def anim(f): a0(max(0,n-1-f)); [setattr(g,'hide_render',True) for g in G]
    d.update(anim=anim,mobili=[o for o in d['mobili'] if o not in G]); return d
