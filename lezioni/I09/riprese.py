
for _p in ('/home/claude/corso/lezioni/I07/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CI9=((34,104,84),(9,104,20),46,8,(12,106,24)); CI9M=((24,116,62),(15.5,112.4,27),56,8,(16,113,27.6))
def caldaia9(cam=CI9,via=(),luce=.62):
    Z=importa('I09',togli=('telo','cas'),nomi={'muro':'piastrelle','muro_lato':'piastrelle'}); luce_bagno(forza=luce); [Z.mostra(i,False) for i in via if i in Z.P]; 'cald.mantello' in Z.P and 'cald.mantello' not in via and (Z.mostra('cald.mantello',True),Z.__dict__.__setitem__('avanti',4.95)); [Z.libera(i) for i in ('cald.man.lancetta','cald.carico','vs_mandata.leva','vs_ritorno.leva') if i in Z.P and Z.P[i].parent is not None]; ago_rosso(Z,'cald.man.lancetta'); [(Z.MW.__setitem__(i,Matrix.Translation((0,0,Z.avanti))@Z.MW[i]),Z.metti(i,Z.MW[i])) for i in ('cald.man','cald.man.lancetta') if hasattr(Z,'avanti') and i in Z.P]; cam_cm(*cam); return Z
def ago9(Z,bar,b0=None,mx=4.): b0=lettura(Z,'cald.man.lancetta',mx); c=Vector((16,113.8,27.7)); Z.metti('cald.man.lancetta',Matrix.Translation(c)@Matrix.Rotation(-math.radians(270/mx*(bar-b0)),4,'Z')@Matrix.Translation(-c)@Z.MW['cald.man.lancetta'])
@ripresa
def i09_caldaia(): caldaia9(((46,120,196),(2,118,12),36,9,(4,118,26))); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def i09_valvole(): caldaia9(((22,92,92),(1,96,12),44,9,(0,96,14))); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def i09_lancetta():
    Z=caldaia9(CI9M)
    def anim(f): ago9(Z,.4+2.6*(sm(fra(f,8,40))-sm(fra(f,58,86))))
    return dict(n=94,anim=anim,camp=10,lastra=72,mobili=Z.oggetti('cald.man.lancetta'),mar=.03)
@ripresa
def i09_carica():
    Z=caldaia9(((36,110,80),(13.6,108,24),52,8,(14,109,26))); c=Vector(in_cm(Z.centro('cald.carico')))
    def anim(f): g=sm(fra(f,4,16))-sm(fra(f,56,68)); Z.metti('cald.carico',Matrix.Translation(c)@Matrix.Rotation(-g*math.radians(150),4,'Y')@Matrix.Translation(-c)@Z.MW['cald.carico']); ago9(Z,.5+.8*fra1(f,14,60))
    return dict(n=76,anim=anim,camp=10,lastra=72,mobili=Z.oggetti('cald.man.lancetta','cald.carico'),mar=.03)
@ripresa
def i09_chiudi():
    Z=caldaia9(((22,92,92),(1,96,12),44,9,(0,96,14)))
    def anim(f):
        for k,(i,x) in enumerate((('vs_mandata.leva',-16),('vs_ritorno.leva',16))): c=Vector((x,94,14.9)); Z.metti(i,Matrix.Translation(c)@Matrix.Rotation(math.pi/2*sm(fra(f,4+k*22,24+k*22)),4,'Z')@Matrix.Translation(-c)@Z.MW[i])
    return dict(n=56,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('vs_mandata.leva','vs_ritorno.leva'),mar=.03)
class VasoS:
    def __init__(s,P,x,y,r=3.0,rotta=False,seme=2):
        T=tinta_taglio; s.P=P; a_=T('vasr',(.70,.10,.05)); cu=T('ram8',(.72,.36,.18)); aq=T('avq2',colore_t(.7)); q=.86; el=lambda R,n=48: [(x+R*math.cos(t),y+R*q*math.sin(t)) for t in np.linspace(0,2*math.pi,n+1)[:-1]]; polig(P,el(r),a_,.02,'vaso2',[el(r*.95)]); polig(P,el(r*.95),T('ari2',(.72,.80,.86)) if not rotta else aq,.016,'aria2' if not rotta else 'acqua'); [polig(P,[(x+e*.42,y-r*q-1.6),(x+e*.62,y-r*q-1.6),(x+e*.62,y-r*q+.1),(x+e*.42,y-r*q+.1)],cu,.004,'tubo_t') for e in (1,-1)]; polig(P,[(x-.42,y-r*q-1.6),(x+.42,y-r*q-1.6),(x+.42,y-r*q+.25),(x-.42,y-r*q+.25)],aq,.013,'acqua')
        polig(P,[(x-.22,y+r*q-.05),(x+.22,y+r*q-.05),(x+.22,y+r*q+.62),(x-.22,y+r*q+.62)],T('ott1',(.80,.58,.20)),.003,'valvolina9'); s.A=[];s.B=[]; go=T('gomv',(.12,.12,.13)); R=r*.94; X=np.linspace(-R,R,41); s.x,s.y,s.r,s.q=x,y,r,q
        for h in np.linspace(-.62*r,.55*r,14):
            lo=[(x+a,y-q*math.sqrt(max(0,R*R-a*a))) for a in X]; me_=[(x+a,max(y-q*math.sqrt(max(0,R*R-a*a))+.05,y+h*max(0,math.cos(a/R*math.pi/2))**.8)) for a in X]; s.A.append(polig(P,lo+me_[::-1],aq,.012,'acqua')); s.B.append(nastro_l(P,me_,.15,go,-.002,'membrana2') if not rotta else quadri_p(P,[[(p[0],p[1]-.08),(w[0],w[1]-.08),(w[0],w[1]+.08),(p[0],p[1]+.08)] for i,(p,w) in enumerate(zip(me_,me_[1:])) if not 21<=i<=26],go,-.002,'membrana2'))
        s.posa(.2)
    def posa(s,k): j=max(0,min(13,int(round(k*13)))); [setattr(o,'hide_render',i!=j) for L in (s.A,s.B) for i,o in enumerate(L)]
    def oggetti(s): return s.A+s.B
@ripresa
def i09_vaso():
    P=foglio_s(((0,-.2,40),(0,-.2,0),56,11,(0,0,0))); a=VasoS(P,-7.6,.6); b=VasoS(P,3.4,.6); M1=Mano_s(P,-2.6,3.6,1.45,4,3); M2=Mano_s(P,8.4,3.6,1.45,4,3); T=tinta_taglio; [polig(P,[(x-3.4,-5.6),(x+7.0,-5.6),(x+7.0,-3.5),(x-3.4,-3.5)],T('avq2',colore_t(.7)),.022,'acqua') for x in (-7.6,3.4)]; [polig(P,[(x-3.4,y0),(x+7.0,y0),(x+7.0,y0+.3),(x-3.4,y0+.3)],T('ram8',(.72,.36,.18)),.010,'tubo_t') for x in (-7.6,3.4) for y0 in (-5.9,-3.5)]; ot=T('ott1',(.80,.58,.20)); polig(P,[(9.2,-3.2),(9.9,-3.2),(9.9,-1.6),(9.2,-1.6)],ot,.002,'sicurezza9'); polig(P,[(9.9,-2.7),(10.7,-2.7),(10.7,-3.0),(10.3,-3.0),(10.3,-2.2),(9.9,-2.2)],ot,.002,'sicurezza9'); G=Sciame(P,[(10.5,-3.0),(10.6,-4.4),(10.8,-6.4)],9,.15,T('avq2',colore_t(.7)),-.01,'acqua',4,.10)
    def anim(f): k=sm(fra(f,8,52)); a.posa(.18+.45*k); b.posa(.92+.06*k); M1.posa(1.2+.5*k); M2.posa(1.2+min(1.85,2.4*k)+(.06*math.sin(f*1.3) if k>.8 else 0)); G.posa(f/12.,k>.78)
    return dict(n=80,anim=anim,camp=8,lastra=48,mobili=a.oggetti()+b.oggetti()+[M1.o,M2.o]+G.o,mar=.03)
@ripresa
def i09_valvolina():
    P=foglio_s(((0,.6,38),(0,.6,0),56,11,(0,0,0))); a=VasoS(P,-5.4,-.4); b=VasoS(P,5.4,-.4,rotta=True); a.posa(.70); b.posa(.92); T=tinta_taglio; y1=-.4+3.0*.86+.6; A_=Sciame(P,[(-5.4,y1),(-5.3,y1+1.4),(-5.0,y1+3.2)],16,.12,T('bolle_t',(.86,.93,.97)),-.01,'aria3',3,.42); W_=Sciame(P,[(5.4,y1),(5.8,y1+1.6),(6.8,y1+2.0),(7.9,y1+.6),(8.6,y1-2.6)],20,.16,T('nera9',(.09,.08,.08)),-.01,'acqua',4,.10); C=[]
    for x in (-5.4,5.4): o=polig(P,[(x-1.5,y1+.05),(x+.12,y1+.05),(x+.12,y1+.45),(x-.4,y1+.55),(x-5.0,y1+3.2),(x-5.3,y1+2.7)],T('acs2',(.62,.64,.67)),-.02,'cacciavite9'); C.append((o,o.matrix_world.copy()))
    def anim(f):
        for k,(o,m0) in enumerate(C): e=1-sm(fra(f,4+k*34,14+k*34))+sm(fra(f,28+k*34,36+k*34)); o.matrix_world=Matrix.Translation(v3(-2.6*e,1.6*e,0))@m0
        A_.posa(f/14.,14<f<30); W_.posa(f/16.,48<f<66); a.posa(.70+.06*fra1(f,14,30))
    return dict(n=76,anim=anim,camp=8,lastra=48,mobili=A_.o+W_.o+[c[0] for c in C]+a.oggetti(),mar=.03)
@ripresa
def i09_gonfia():
    P=foglio_s(((.6,.4,38),(.6,.4,0),56,11,(0,0,0))); T=tinta_taglio; a=VasoS(P,-3.6,-.6,3.4); M=Mano_s(P,1.5,3.5,1.45,4); y1=-.6+3.4*.86+.6; nastro_l(P,curva2([(-3.6,y1),(-3.6,5.6),(4.0,5.6),(4.0,-5.4),(5.9,-5.4)],1.0),.34,T('gom9b',(.10,.10,.11)),-.006,'pompetta9'); polig(P,[(1.36,4.8),(1.64,4.8),(1.64,5.6),(1.36,5.6)],T('gom9b',(.10,.10,.11)),-.005,'pompetta9'); A_=Sciame(P,[(-3.6,y1+.5),(-3.6,y1-.4),(-3.6,y1-1.6)],12,.12,T('bolle_t',(.86,.93,.97)),-.012,'aria3',3,.30); H_=[polig(P,[(5.7,-5.8),(7.1,-5.8),(7.1,.6),(5.7,.6)],T('pom9',(.16,.30,.55)),0.,'pompetta9'),polig(P,[(6.2,.6),(6.6,.6),(6.6,2.0),(6.2,2.0)][:0] or [(6.22,-3.0),(6.58,-3.0),(6.58,1.6),(6.22,1.6)],T('acs2',(.62,.64,.67)),.004,'pompetta9'),polig(P,[(5.3,1.45),(7.5,1.45),(7.5,1.95),(5.3,1.95)] if False else [(5.2,.95),(7.6,.95),(7.6,1.35),(5.2,1.35)],T('gom9b',(.10,.10,.11)),-.002,'pompetta9')]; Mh=[o.matrix_world.copy() for o in H_]; M.posa(0)
    def anim(f): u=fra1(f,8,72); g=abs(math.sin(f*.24)) if 8<f<72 else 0.; [setattr(H_[k],'matrix_world',Matrix.Translation(v3(0,-(1-g)*0-.0+ (g-1)*.0 + (.0 if k==0 else .75*g),0))@Mh[k]) for k in (1,2)]; a.posa(.86-.66*u); M.posa(1.0*u); A_.posa(f/12.,8<f<72)
    return dict(n=84,anim=anim,camp=8,lastra=48,mobili=a.oggetti()+[M.o]+A_.o+H_,mar=.03)
