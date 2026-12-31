
for _p in ('/home/claude/corso/lezioni/N05/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
AY=Vector((.6427,-.7661,0)); VY={1:(-14.4,84.5,24.),2:(-20.4,79.4,24.),3:(-20.5,79.4,16.),4:(-14.4,84.5,16.)}; CN6=((24,78,104),(-19,84,19),46,8,(-18,84,22)); VT=tuple(f'l.filtro.vite_{i}' for i in range(1,5))
@ripresa
def n06_manometri(): Z=lineaN(((-22,138,112),(-30,106,18),38,8,(-30,111,21))); ago_n(Z,'l.man_a.lancetta',6.,0.); ago_n(Z,'l.man_b.lancetta',3.4,0.); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def n06_dopo():
    Z=lineaN(((-22,138,112),(-30,106,18),38,8,(-30,111,21))); ago_n(Z,'l.man_a.lancetta',6.,0.)
    def anim(f): ago_n(Z,'l.man_b.lancetta',3.4+2.4*sm(fra(f,6,40)),0.)
    return dict(n=48,anim=anim,camp=10,lastra=72,mobili=Z.oggetti('l.man_b.lancetta'),mar=.03)
def ySez(P,x,y,k=1.,su=1,sporco=0.):
    T=tinta_taglio; q=lambda Q: [(x+a*k,y+su*b*k) for a,b in Q]; bl,in_,aq,ve=T('ghb',BLU9),T('int9',(.10,.12,.14)),T('acq1',(.16,.42,.52)),T('tubv',(.05,.24,.12)); polig(P,q([(-5.2,-2.0),(5.2,-2.0),(5.2,2.0),(-5.2,2.0)]),bl,.010,'filtro9'); u=(.64,-.77); n=(.77,.64); c0=(-1.6,.6); pt=lambda a,b: (c0[0]+a*u[0]+b*n[0],c0[1]+a*u[1]+b*n[1]); polig(P,q([pt(0,-2.0),pt(7.6,-2.0),pt(7.6,2.0),pt(0,2.0)]),bl,.011,'filtro9'); polig(P,q([(-9.6 if k>.9 else -6.4,-1.55),(9.6 if k>.9 else 6.4,-1.55),(9.6 if k>.9 else 6.4,1.55),(-9.6 if k>.9 else -6.4,1.55)]),aq,.006,'acqua'); polig(P,q([pt(-.6,-1.5),pt(6.9,-1.5),pt(6.9,1.5),pt(-.6,1.5)]),aq,.0062,'acqua'); [polig(P,q([(e*5.2,-1.95),(e*(9.6 if k>.9 else 6.4),-1.95),(e*(9.6 if k>.9 else 6.4),1.95),(e*5.2,1.95)]),ve,.012,'tubo_n') for e in (1,-1)]
    return q,pt
@ripresa
def n06_dentro():
    P=foglio_s(((0,-.6,42),(0,-.6,0),56,11,(0,0,0))); T=tinta_taglio; q,pt=ySez(P,0,0); me=T('ret9',(.78,.80,.82)); [tratti_p(P,q([pt(a,b),pt(a+.34,b)]),.16,me,-.004,'cestello9') for b in (-1.05,1.05) for a in np.arange(-.3,6.3,.62)]; tratti_p(P,q([pt(6.5,-1.05),pt(6.5,1.05)]),.18,me,-.004,'cestello9'); tratti_p(P,q([(-1.9,-1.55),pt(-.3,-1.05)]),.16,me,-.004,'cestello9'); tratti_p(P,q([(.2,1.55),pt(-.3,1.05)]),.16,me,-.004,'cestello9'); co=T('ghi9',GHI9); polig(P,q([pt(7.5,-2.5),pt(8.1,-2.5),pt(8.1,2.5),pt(7.5,2.5)]),co,.0,'coperchio_f9'); rg=np.random.default_rng(4); D=[]
    for i in range(70): a=6.2-abs(rg.normal(0,1))*2.4; b=rg.uniform(-.85,.85); a=max(.4,a); D.append((a,polig(P,[(q([pt(a,b)])[0][0]+dx,q([pt(a,b)])[0][1]+dy) for dx,dy in cerchio_p(0,0,rg.uniform(.10,.26),8)],T('sab%d'%(i%3),((.42,.17,.06),(.30,.13,.06),(.22,.12,.08))[i%3]),-.006,'sporco9')))
    D.sort(key=lambda t:-t[0]); M1=Mano_s(P,-7.4,4.3,1.6,10); M2=Mano_s(P,7.4,4.3,1.6,10); [nastro_l(P,[(x,1.9),(x,2.8)],.36,T('zin9',(.58,.60,.62)),.013,'tubo_n') for x in (-7.4,7.4)]; W=Sciame(P,[(-9.6,0),(-2.6,.1),(-.4,-.6),(1.6,.1),(4.,.0),(9.6,0)],16,.13,T('bolle_t',(.86,.93,.97)),-.012,'acqua',5,.5); S=Sciame(P,[(-9.6,.2),(-2.4,.2),q([pt(2.0,0)])[0],q([pt(5.6,.1)])[0]],7,.17,T('sab0',(.42,.17,.06)),-.013,'sporco9',4,.4)
    def anim(f): t=fra1(f,6,78); [setattr(o,'hide_render',i>t*len(D)) for i,(a,o) in enumerate(D)]; M1.posa(6.); M2.posa(5.8-2.4*t**1.4); W.posa(f/(30.+34*t)); S.posa(f/38.,t<1)
    return dict(n=88,anim=anim,camp=8,lastra=48,mobili=[o for _,o in D]+[M2.o]+W.o+S.o,mar=.03)
@ripresa
def n06_viti():
    Z=lineaN(CN6); A_,u=attrezzo('chiave_fissa'); Q=AY.to_track_quat('Z','Y').to_matrix().to_4x4(); O=(1,3,2,4)
    def anim(f):
        t0=0
        for k,i in enumerate(O): a=sm(fra(f,20+k*10,38+k*10)); Z.metti(f'l.filtro.vite_{i}',Matrix.Translation(AY*(13*a))@Matrix.Translation(Vector(VY[i]))@Matrix.Rotation(12*a,4,AY)@Matrix.Translation(-Vector(VY[i]))@Z.MW[f'l.filtro.vite_{i}']); [setattr(o,'hide_render',a>=1) for o in Z.oggetti(f'l.filtro.vite_{i}')]
        e=1-sm(fra(f,2,10))+sm(fra(f,20,28)); posa_chiave(u,Vector(VY[1]),AY,(0,0,1),50*sm(fra(f,11,19))-58,alto=1.2+15*e,entra=(4*e,0,9*e)); s=sm(fra(f,70,94)); [Z.metti(i,Matrix.Translation(AY*(9*s)+Vector((3*s,-9*s,5*s)))@Z.MW[i]) for i in ('l.filtro.tappo','l.filtro.guarn')]
    return dict(n=98,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.chiave_fissa')+Z.oggetti(*VT,'l.filtro.tappo','l.filtro.guarn'),mar=.03)
@ripresa
def n06_cestello():
    Z=lineaN(CN6,via=VT+('l.filtro.tappo','l.filtro.guarn'))
    def anim(f): s=sm(fra(f,4,48)); d=AY*(22*s)+Vector((2*s*s,-1*s*s,9*s*s)); [Z.metti(i,Matrix.Translation(d)@Z.MW[i]) for i in ('l.filtro.cestello','l.filtro.sporco') if i in Z.P]
    return dict(n=56,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('l.filtro.cestello','l.filtro.sporco'),mar=.03)
@ripresa
def n06_verso():
    P=foglio_s(((0,0,46),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; D=[]; rg=np.random.default_rng(3)
    for x,su in ((-7.2,1),(7.2,-1)):
        q,pt=ySez(P,x,1.6 if su>0 else -2.4,.72,su); me=T('ret9',(.78,.80,.82)); [tratti_p(P,q([pt(a,b),pt(a+.34,b)]),.13,me,-.004,'cestello9') for b in (-1.05,1.05) for a in np.arange(-.3,6.3,.62)]
        for i in range(16):
            a,b=pt(rg.uniform(3.6,6.0),rg.uniform(-.8,.8)); p=q([(a,b)])[0]; o=polig(P,[(p[0]+dx,p[1]+dy) for dx,dy in cerchio_p(0,0,rg.uniform(.10,.20),8)],T('sab%d'%(i%3),((.42,.17,.06),(.30,.13,.06),(.22,.12,.08))[i%3]),-.008,'sporco9'); L=[p,q([pt(7.8,rg.uniform(-.8,.8))])[0],(q([pt(8.4,0)])[0][0]+rg.uniform(-.7,.7),-7.0+rg.uniform(0,.8))] if su>0 else [p,q([pt(1.0,rg.uniform(-.6,.6))])[0],q([(rg.uniform(-.8,1.4),rg.uniform(-1.4,-.9))])[0],q([(rg.uniform(3,6.2),rg.uniform(-1.4,-.9))])[0]]; D.append((o,o.matrix_world.copy(),p,L,rg.uniform(0,12)))
        testo_p(P,x+(-2.6 if su>0 else -2.6),-5.6 if su>0 else 5.4,.85,'GIUSTO' if su>0 else 'SBAGLIATO',T('si9' if su>0 else 'no9',(.45,.85,.50) if su>0 else (.95,.35,.25)),-.03,'gradi5')
    def anim(f):
        for o,m,p,L,r in D: t=fra1(f,10+r,44+r); k=t*(len(L)-1); i=min(len(L)-2,int(k)); w=k-i; x=L[i][0]*(1-w)+L[i+1][0]*w; y=L[i][1]*(1-w)+L[i+1][1]*w; o.matrix_world=Matrix.Translation(v3(x-p[0],y-p[1],0))@m
    return dict(n=64,anim=anim,camp=8,lastra=48,mobili=[d[0] for d in D],mar=.03)
