
class Girante_s:
    def __init__(s,P,x,y,k=1.,motore=True):
        T=tinta_taglio; s.x,s.y=x,y; q=lambda Q: [(x+a*k,y+b*k) for a,b in Q]; bl=T('pom9',(.16,.30,.55)); 
        if motore: polig(P,q([(1.4,-1.35),(4.6,-1.35),(4.6,1.35),(1.4,1.35)]),bl,.006,'pompa_t'); [polig(P,q([(1.9+i*.55,-1.35),(2.1+i*.55,-1.35),(2.1+i*.55,1.35),(1.9+i*.55,1.35)]),T('pom8',(.10,.20,.40)),.004,'pompa_t') for i in range(5)]; polig(P,q([(1.2,-1.9),(4.6,-1.9),(4.6,-1.55),(1.2,-1.55)]),T('sis',(.20,.22,.25)),.004,'pompa_t')
        polig(P,q(cerchio_p(0,0,2.0,44)),bl,.002,'pompa_t'); s.ac=polig(P,q(cerchio_p(0,0,1.65,40)),T('acq1',(.16,.42,.52)),0.,'acqua'); s.ar=polig(P,q(cerchio_p(0,0,1.65,40)),T('ari2',(.72,.80,.86)),.0004,'aria3'); Q=[cerchio_p(0,0,.42,18)]
        for i in range(6): a=2*math.pi*i/6; Q.append([(math.cos(a+b)*r,math.sin(a+b)*r) for r,b in ((.35,-.25),(.8,.10),(1.25,.42),(1.32,.30),(.9,-.02),(.45,-.42))])
        s.g=quadri_p(P,[q(w) for w in Q],T('gir10',(.86,.70,.28)),-.004,'girante10',True); s.m0=s.g.matrix_world.copy(); s.piena(True)
    def piena(s,si): s.ac.hide_render=not si; s.ar.hide_render=si
    def gira(s,a): c=v3(s.x,s.y,0); s.g.matrix_world=Matrix.Translation(c)@Matrix.Rotation(a,4,'Y')@Matrix.Translation(-c)@s.m0
def pallone9(cx,cy,R,h,n=48,sch=.86):
    u=.26+.735*h; a,b=R*u,R*sch*u; y0=cy-R*sch; return [(cx+a*math.sin(t)*(1-.55*(1-u)*(.5+.5*math.cos(t))),y0+b-b*math.cos(t)) for t in np.linspace(0,2*math.pi,n+1)[:-1]]
class AutoS:
    def __init__(s,P,x=0.,y=0.,k=1.,aria=True,mx=6):
        T=tinta_taglio; s.P,s.k=P,k; q=s.q=lambda Q: [(x+a*k,y+b*k) for a,b in Q]; cu,aq=T('zin9',(.58,.60,.62)),T('acq1',(.16,.42,.52)); polig(P,q([(-11.6,-5.2),(-6.4,-5.2),(-6.4,3.4),(-6.75,3.4),(-6.75,-4.85),(-11.25,-4.85),(-11.25,3.4),(-11.6,3.4)]),T('ser9',(.20,.36,.30)),.004,'serbatoio9'); polig(P,q([(-11.25,-4.85),(-6.75,-4.85),(-6.75,1.8),(-11.25,1.8)]),aq,.006,'acqua')
        for L in ([(-6.9,-3.6),(-2.9,-3.6)],[(-1.2,-2.0),(-1.2,1.0),(10.4,1.0),(10.4,3.6)],[(3.9,1.0),(3.9,2.2)]): nastro_l(P,q(L),.72*k,cu,.010,'tubo_t'); nastro_l(P,q(L),.44*k,aq,.008,'acqua')
        s.po=Girante_s(P,x-1.2*k,y-3.6*k,.86*k); s.M=Mano_s(P,x+.6*k,y+3.1*k,1.25*k,mx); polig(P,q([(.5,1.0),(.7,1.0),(.7,2.0),(.5,2.0)]),cu,.003,'tubo_t'); s.pr=[polig(P,q([(-3.9,2.2),(-1.6,2.2),(-1.6,4.4),(-3.9,4.4)]),T('sis',(.20,.22,.25)),-.002,'pressostato9'),polig(P,q([(-2.75,1.0),(-1.2,1.0),(-1.2,1.3),(-2.45,1.3),(-2.45,2.2),(-2.75,2.2)]),cu,.002,'tubo_t')]; s.lu=[polig(P,q(cerchio_p(-2.75,3.3,.55,24)),T(n_,c),-.006,'pressostato9') for n_,c in (('lu0',(.40,.10,.08)),('lu1',(.25,.90,.35)))]
        r=2.6; cx,cy=3.9,4.6; s.cx,s.cy,s.r=cx,cy,r; el=lambda R: [(cx+R*math.cos(t),cy+R*.86*math.sin(t)) for t in np.linspace(0,2*math.pi,49)[:-1]]; polig(P,q(el(r)),T('vasb',(.16,.34,.62)),.004,'vaso9',[q(el(r*.95))]); polig(P,q(el(r*.95)),T('ari2',(.72,.80,.86)) if aria else aq,.003,'aria2' if aria else 'acqua'); s.A=[];s.B=[]; R=r*.94; X=np.linspace(-R,R,37)
        for h in np.linspace(0,1,16): PL=pallone9(cx,cy,r*.94,h); s.A.append(polig(P,q(PL),aq,.002,'acqua')); s.B.append(nastro_l(P,q(PL+PL[:2]),.15*k,T('gomv',(.12,.12,.13)),-.001,'membrana2'))
        s.ru=simbolo(P,'rubinetto',x+10.9*k,y+3.9*k,.95*k,-.004)[-1]; s.ru.hide_render=True; s.ge=Sciame(P,q([(11.62,3.0),(11.64,1.2),(11.68,-1.6)]),9,.14*k,aq,-.008,'acqua',4,.05*k); L=[(-6.9,-3.6),(-2.9,-3.6),(-1.2,-3.6),(-1.2,1.0),(10.4,1.0),(10.4,3.6)]; s.fl=Sciame(P,q(L),16,.10*k,T('bolle_t',(.86,.93,.97)),-.012,'acqua',5,.10*k); s.fv=Sciame(P,q([(3.9,3.2),(3.9,1.0),(10.4,1.0),(10.4,3.6)]),8,.10*k,T('bolle_t',(.86,.93,.97)),-.012,'acqua',6,.10*k); s.an=0.; s.vaso(.6); s.stato(False)
    def vaso(s,h): j=max(0,min(15,int(round(h*15)))); [setattr(o,'hide_render',i!=j) for L in (s.A,s.B) for i,o in enumerate(L)]
    def stato(s,su): s.lu[0].hide_render=su; s.lu[1].hide_render=not su
    def posa(s,f,bar,acc,aperto,h=None,giri=None): s.M.posa(bar); s.stato(acc); s.vaso(h if h is not None else max(0,min(1,(bar-1.2)/2.4+.12))); s.po.gira(-(giri if giri is not None else (f*.55 if acc else 0))); s.fl.posa(f/52.,acc); s.fv.posa(f/30.,aperto and not acc); s.ge.posa(f/10.,aperto)
    def oggetti(s): return s.A+s.B+s.lu+[s.M.o,s.po.g]+s.ge.o+s.fl.o+s.fv.o
class PozzoS:
    def __init__(s,P,x=0.,y=0.,k=1.,colore=(.36,.34,.24)):
        T=tinta_taglio; s.P,s.k=P,k; q=s.q=lambda Q: [(x+a*k,y+b*k) for a,b in Q]; s.x,s.y=x,y; ce=T('cem9',(.50,.49,.46)); s.aq=T('acn%.2f'%colore[0],colore); pv=T('pvc9',(.44,.45,.47)); polig(P,q([(-6.4,-6.6),(6.4,-6.6),(6.4,1.6),(5.6,1.6),(5.6,-5.8),(-5.6,-5.8),(-5.6,1.6),(-6.4,1.6)]),ce,.010,'pozzetto9'); [polig(P,q([(e*6.4,.9),(e*11.8,.9),(e*11.8,1.6),(e*6.4,1.6)]),ce,.010,'pavimento_t') for e in (1,-1)]; polig(P,q([(-11.8,-1.6),(-5.6,-1.6),(-5.6,-1.3),(-11.8,-1.3)]),pv,.004,'arrivo9'); polig(P,q([(-11.8,-.5),(-5.6,-.5),(-5.6,-.2),(-11.8,-.2)]),pv,.004,'arrivo9')
        s.W=[polig(P,q([(-5.6,-5.8),(5.6,-5.8),(5.6,-5.8+h),(-5.6,-5.8+h)]),s.aq,.006,'acqua') for h in np.linspace(.6,7.2,24)]; s.hh=np.linspace(.6,7.2,24); gr=T('gh9',(.24,.34,.28)); polig(P,q([(.2,-5.7),(3.4,-5.7),(3.4,-5.2),(3.0,-5.0),(3.0,-2.9),(.6,-2.9),(.6,-5.0),(.2,-5.2)]),gr,-.002,'pompa9'); polig(P,q([(1.2,-2.9),(2.4,-2.9),(2.2,-2.3),(1.4,-2.3)]),gr,-.002,'pompa9'); s.gi=Girante_s(P,x+1.8*k,y-5.0*k+.35*k,.0001,False) if False else None
        s.L=[(3.0,-4.6),(4.4,-4.6),(4.4,4.0),(4.4,6.4)]; nastro_l(P,q(s.L),.80*k,pv,.002,'tubo_t'); s.fl=Sciame(P,q(s.L),14,.13*k,T('bolle_t',(.86,.93,.97)),-.012,'acqua',5,.16*k); s.ar=Sciame(P,q([(-11.6,-.9),(-5.4,-.95),(-4.9,-1.6),(-4.7,-4.0)]),14,.15*k,s.aq,-.008,'acqua',4,.10*k); s.ct=nastro_l(P,q(curva2([(1.8,-2.3),(1.8,.2),(1.2,2.6)],.8)),.12*k,T('sis',(.20,.22,.25)),-.004,'cavo9')
        ro=T('sir',(.78,.10,.05)); s.ga=polig(P,q([(a*.95,b*.55) for a,b in cerchio_p(0,0,1.,26)]),ro,-.010,'galleggiante9'); s.g0=s.ga.matrix_world.copy(); s.cv=[]; s.fis=(0.4,-1.6)
        for h in s.hh: gx,gy=s.pos(h); s.cv.append(nastro_l(P,q([s.fis,(gx+.8,gy)]),.12*k,T('sis',(.20,.22,.25)),-.006,'cavo9'))
        s.lu=[polig(P,q(cerchio_p(1.8,-4.0,.42,20)),T(n_,c),-.006,'pompa9') for n_,c in (('lu0',(.40,.10,.08)),('lu1',(.25,.90,.35)))]
    def pos(s,h): y=-5.8+h; d=2.6; dy=max(-2.4,min(2.0,y+.05-s.fis[1])); return s.fis[0]-math.sqrt(max(.2,(d+.8)**2-dy*dy)),s.fis[1]+dy
    def livello(s,h,fermo=None): j=int(np.argmin(np.abs(s.hh-h))); [setattr(o,'hide_render',i!=j) for i,o in enumerate(s.W)]; hh=s.hh[j] if fermo is None else fermo; i2=int(np.argmin(np.abs(s.hh-hh))); [setattr(o,'hide_render',i!=i2) for i,o in enumerate(s.cv)]; gx,gy=s.pos(hh); a=math.atan2(gy-s.fis[1],s.fis[0]-gx); s.ga.matrix_world=Matrix.Translation(v3(s.x+gx*s.k,s.y+gy*s.k,0))@Matrix.Rotation(a,4,'Y')@s.g0
    def pompa(s,f,su,arriva=True): s.lu[0].hide_render=su; s.lu[1].hide_render=not su; s.fl.posa(f/22.,su); s.ar.posa(f/20.,arriva)
    def oggetti(s): return s.W+s.cv+[s.ga]+s.lu+s.fl.o+s.ar.o
