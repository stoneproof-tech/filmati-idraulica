
for _p in ('/home/claude/corso/lezioni/I01/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CI2=((34,88,72),(10.5,99.5,25),52,8,(10.5,100,26))
@ripresa
def i02_gocciola():
    Z=boiler2(CI2,aperto=False,stretta=.74); Z.metti('scarico_sic',Matrix.Translation((0,-2.2,0))@Z.MW['scarico_sic']); p0=(12.0,95.4,28.0); g=goccia_mesh(); h=goccia_mesh()
    def anim(f): u=f%34; r=.10+.20*min(1,u/27.); g.location=v3(p0[0],p0[1]-r*.8,p0[2]); g.scale=(r*K,)*3; g.hide_render=u>27; w=(u-27)/24.; y=p0[1]-.4-490*w*w; h.hide_render=not(w>=0 and y>p0[1]-5); h.location=v3(p0[0],y,p0[2]); h.scale=(.030,.030,.038)
    return dict(n=68,anim=anim,camp=10,lastra=72,mobili=[g,h],mar=.03)
@ripresa
def i02_leva():
    Z=boiler2(CI2,aperto=False,stretta=.74); Z.libera('gruppo.sicurezza') if Z.P['gruppo.sicurezza'].parent is not None else None; Z.metti('scarico_sic',Matrix.Translation((0,-2.2,0))@Z.MW['scarico_sic']); p0=(12.0,95.5,28.0); c=Vector(in_cm(Z.centro('gruppo.sicurezza'))); J=GettiD([p0],[(0,-60,0)],[.30],m=acqua(sporca=.25,nome='chiara9',tinta=(.72,.86,.92)),fondo=p0[1]-14,n=26,k=12,rompi=2.,seme=3)
    def anim(f): a=sm(fra(f,6,20))*(1-sm(fra(f,48,62))); Z.metti('gruppo.sicurezza',Matrix.Translation(c)@Matrix.Rotation(-a*math.pi/2,4,'Z')@Matrix.Translation(-c)@Z.MW['gruppo.sicurezza']); J.posa(f,a,da=9,fino=60)
    return dict(n=70,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('gruppo.sicurezza')+[J.o],mar=.03)
@ripresa
def i02_cresce():
    sala_sez(((.6,-.6,35),(.6,-.6,0),56,11,(0,0,0)),(.055,.075,.095)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); a=BoilerS(P,-2.6,.6); a.tubo_pieno(-1.75,colore_t(.7)); a.tubo_pieno(1.75,colore_t(0.)); W=[a.acqua(1.,(lambda k: lambda u: min(1.,k*(.45+.75*u)))(k)) for k in np.linspace(0,.95,8)]; a.resistenza(.4); T=tinta_taglio; ot,aq=T('ott1',(.80,.58,.20)),T('acq1',(.16,.42,.52)); polig(P,[(-1.25,-4.9),(-.45,-4.9),(-.45,-5.0),(.7,-5.0),(.7,-5.7),(-.45,-5.7),(-.45,-5.9),(-1.25,-5.9)],ot,-.004,'gruppo'); polig(P,[(.35,-5.7),(.62,-5.7),(.62,-6.0),(.35,-6.0)],ot,-.005,'gruppo')
    ve=T('bot2',(.55,.62,.66)); polig(P,[(3.0,-5.9),(5.2,-5.9),(5.2,-2.9),(4.45,-2.2),(4.45,-1.5),(4.33,-1.5),(4.33,-2.25),(5.08,-2.95),(5.08,-5.78),(3.12,-5.78),(3.12,-2.95),(3.87,-2.25),(3.87,-1.5),(3.75,-1.5),(3.75,-2.2),(3.0,-2.9)],ve,-.002,'bottiglia2'); B=[polig(P,[(3.12,-5.78),(5.08,-5.78),(5.08,-5.78+h),(3.12,-5.78+h)],aq,-.001,'acqua') for h in np.linspace(.08,2.7,12)]; tb=nastro_l(P,curva2([(.48,-6.0),(.48,-6.35),(1.6,-6.35),(2.2,-5.2),(2.6,-1.4),(3.3,-.55),(4.1,-.75),(4.1,-1.9)]),.20,T('tub2',(.70,.74,.76)),-.006,'tubino2'); G=[polig(P,[(.10*math.cos(t),.13*math.sin(t)) for t in np.linspace(0,2*math.pi,12)[:-1]],aq,-.008,'acqua') for _ in range(2)]; M0=[g.matrix_world.copy() for g in G]
    def anim(f):
        j=min(7,int(fra1(f,4,76)*8)); [setattr(o,'hide_render',i!=j) for i,L in enumerate(W) for o in L]; k=min(11,int(fra1(f,14,80)*12)); [setattr(o,'hide_render',f<14 or i!=k) for i,o in enumerate(B)]
        for i,g in enumerate(G): u=((f+i*6)%12)/12.; y=-1.95-2.9*u*u; g.hide_render=not(12<f<80 and y>-5.7+2.7*k/11.); g.matrix_world=Matrix.Translation(v3(4.1,y,0))@M0[i]
    return dict(n=88,anim=anim,camp=8,lastra=48,mobili=[o for L in W for o in L]+B+G,mar=.03)
def curva2(L,s=.7): return [(v.x,v.y) for v in curva([Vector((x,y,0)) for x,y in L],.10,s)]
@ripresa
def i02_molla():
    sala_sez(((.6,-.3,30),(.6,-.3,0),56,11,(0,0,0)),(.055,.075,.095)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); V=ValvolaS(P,-.6,-.2); M=Mano_s(P,5.6,3.0,1.5,10,7)
    def anim(f): v=3+5.0*sm(fra(f,6,40))-4.6*sm(fra(f,58,76)); a=sm((v-6.6)/1.3) if v>6.6 else 0.; M.posa(v); V.apri(a,fra1(f,34,46))
    return dict(n=84,anim=anim,camp=8,lastra=48,mobili=V.oggetti()+[M.o],mar=.03)
@ripresa
def i02_granello():
    sala_sez(((.6,-.3,30),(.6,-.3,0),56,11,(0,0,0)),(.055,.075,.095)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); V=ValvolaS(P,-.6,-.2,True); M=Mano_s(P,5.6,3.0,1.5,10,7); M.posa(3)
    def anim(f): V.apri(0,fra1(f,4,22))
    return dict(n=34,anim=anim,camp=8,lastra=48,mobili=V.oggetti(),mar=.03)
@ripresa
def i02_vaso():
    sala_sez(((0,-.8,33),(0,-.8,0),56,11,(0,0,0)),(.055,.075,.095)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; bi,go,ar,aq,cu=T('vas1',(.80,.82,.84)),T('gomv',(.12,.12,.13)),T('ari2',(.72,.80,.86)),T('acq1',(.16,.42,.52)),T('ram8',(.72,.36,.18)); y0=1.0; el=lambda r,q=1.,n=48: [(r*math.cos(t),y0+r*q*math.sin(t)) for t in np.linspace(0,2*math.pi,n+1)[:-1]]
    polig(P,el(4.2,.86),bi,.02,'vaso2',[el(4.0,.85)]); polig(P,el(4.0,.85),ar,.016,'aria2'); polig(P,[(-7.5,-5.2),(7.5,-5.2),(7.5,-4.9),(.55,-4.9),(.55,-2.2),(.28,-2.2),(.28,-4.9+.0),(.28,-4.9),(-.28,-4.9),(-.28,-2.2),(-.55,-2.2),(-.55,-4.9),(-7.5,-4.9)],cu,0.,'tubo_t'); polig(P,[(-7.5,-6.4),(7.5,-6.4),(7.5,-6.1),(-7.5,-6.1)],cu,0.,'tubo_t'); polig(P,[(-7.5,-6.1),(7.5,-6.1),(7.5,-5.2),(-7.5,-5.2)],aq,.01,'acqua'); polig(P,[(-.28,-5.3),(.28,-5.3),(.28,-2.0),(-.28,-2.0)],aq,.011,'acqua'); A=[];B=[]
    for h in np.linspace(-1.9,1.5,12):
        X=np.linspace(-3.94,3.94,41); lo=[(x,y0-.85*math.sqrt(max(0,16-x*x))) for x in X]; me_=[(x,max(y0-.85*math.sqrt(max(0,16-x*x))+.05,y0+h*math.cos(x/3.94*math.pi/2)**.8*(1.) - (0 if h>0 else 0))) for x in X]; A.append(polig(P,lo+me_[::-1],aq,.012,'acqua')); B.append(nastro_l(P,me_,.16,go,-.002,'membrana2'))
    def anim(f): j=int(sm(fra(f,6,54))*11); [setattr(o,'hide_render',i!=j) for L in (A,B) for i,o in enumerate(L)]
    return dict(n=62,anim=anim,camp=8,lastra=48,mobili=A+B,mar=.03)
@ripresa
def i02_svita():
    Z=boiler2(((36,86,76),(11,101,25),50,8,(11,102,26)),aperto=False,via=('flex_bf','scarico_sic'),stretta=.74); G=('gruppo','gruppo.dado','gruppo.rubinetto','gruppo.sicurezza'); [Z.libera(i) for i in G if i in Z.P and Z.P[i].parent is not None]; A_,u=attrezzo('chiave_rullino'); c=Vector((12,0,25))
    def anim(f):
        k1,rt,k2,li=sm(fra(f,16,26)),sm(fra(f,27,34)),sm(fra(f,35,45)),sm(fra(f,50,68)); e=1-sm(fra(f,2,14)); fu=sm(fra(f,46,56)); s=sm(fra(f,70,86)); a=-math.radians(60*(k1+k2)+360*li); g=-math.radians(70*(k1-rt+k2)); lo=.9*math.sin(math.pi*fra1(f,27,34)); giu=Vector((0,-.2*(k1+k2)-1.3*li-14*s,2*s)); M=Matrix.Translation(c+giu)@Matrix.Rotation(a,4,'Y')@Matrix.Translation(-c); [Z.metti(i,(M if i=='gruppo.dado' else Matrix.Translation(giu))@Z.MW[i]) for i in G if i in Z.P]; posa_chiave(u,(12,105.0-.2*(k1+k2),25),(0,-1,0),(.62,0,.78),60*(k1-rt+k2),via=2.6*lo+24*fu,entra=(16*e,-3*e,14*e))
    return dict(n=94,anim=anim,camp=8,lastra=64,mobili=Z.oggetti(*[i for i in G if i in Z.P])+A_.oggetti('a.chiave_rullino'),mar=.03)
