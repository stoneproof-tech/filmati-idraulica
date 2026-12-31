
for _p in ('/home/claude/corso/lezioni/N09/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CL0=((60,140,240),(-10,95,0),32,9,(-7,95,10)); AD=Vector((.64,-.77,0)).normalized()
def disc0(cam=CL0,via=(),mostra=()):
    Z=importa('N10',togli=('cas','telo'),nomi={'muro':'muro_ind','fascia':'muro_ind','pavimento':'pavimento'}); luce_bagno(forza=.8); area('davanti',v3(cam[0][0]+60,cam[0][1]+70,cam[0][2]+40),v3(*cam[1]),(9,9),900,(1,.98,.95)); [Z.mostra(i,False) for i in ('d.kit',)+tuple(via) if i in Z.P and i not in mostra]; [Z.mostra(i,True) for i in mostra if i in Z.P]; [Z.libera(i) for i in ('d.valv_m.leva','d.valv_v.leva','d.filtro.tappo','d.filtro.rete','d.man_m.lancetta','d.man_v.lancetta') if i in Z.P and Z.P[i].parent is not None]; [ago_rosso(Z,i) for i in ('d.man_m.lancetta','d.man_v.lancetta')]; cam_cm(*cam); return Z
@ripresa
def n10_linea(): disc0(); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def n10_kit(): disc0(((34,128,130),(-6,106,12),40,9,(-6,104,16)),mostra=('d.kit',)); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def n10_valvole():
    Z=disc0(((26,132,190),(-16,99,8),36,9,(-16,99,12)))
    def anim(f): gira_p(Z,'d.valv_v.leva',(39,102.4,10),(0,1,0),-math.radians(90)*sm(fra(f,6,28))); gira_p(Z,'d.valv_m.leva',(-72,102.4,10),(0,1,0),-math.radians(90)*sm(fra(f,36,58)))
    return dict(n=66,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('d.valv_v.leva','d.valv_m.leva'),mar=.03)
@ripresa
def n10_filtro():
    Z=disc0(((-8,74,84),(-41,89,9),48,8,(-41,89,12))); A_,u=attrezzo('chiave_rullino'); Q=AD.to_track_quat('Z','Y').to_matrix().to_4x4(); c=Vector((-39.5,86.7,10))
    def anim(f): e1=1-sm(fra(f,2,14)); e2=sm(fra(f,44,54)); g,h,al=corse(f,16,2,75.); posa_chiave(u,c,AD,(0,0,1),h-8,alto=.6+13*e1+1.2*al+3*e2,via=16*e2,entra=(4*e1,0,9*e1+6*e2)); w0=sm(fra(f,42,60)); gt=math.radians(g)+w0*4.4; q=fra1(f,16,60); t=.35*g/150+.65*w0; s=sm(fra(f,60,76)); w=sm(fra(f,66,90)); Z.metti('d.filtro.tappo',Matrix.Translation(AD*(2.2*t+9*s)+Vector((4*s,-6*s,6*s)))@Matrix.Translation(c)@Matrix.Rotation(gt,4,AD)@Matrix.Translation(-c)@Z.MW['d.filtro.tappo']); Z.metti('d.filtro.rete',Matrix.Translation(AD*(13*w)+Vector((1*w,0,7*w*w)))@Z.MW['d.filtro.rete'])
    return dict(n=96,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.chiave_rullino')+Z.oggetti('d.filtro.tappo','d.filtro.rete'),mar=.03)
@ripresa
def n10_perche():
    P=foglio_s(((0,0,44),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ve,aq,vl=T('tubv',(.05,.24,.12)),T('acq1',(.16,.42,.52)),T('vel9',(.52,.60,.05)); polig(P,[(-13,-7.6),(13,-7.6),(13,-5.0),(-13,-5.0)],T('ter1',(.30,.20,.12)),.02,'terra1'); L=[(-13,-6.3),(13,-6.3)]; nastro_l(P,L,1.3,ve,.012,'tubo_n'); W=[nastro_l(P,L,.86,aq,.008,'acqua')]
    polig(P,[(-11.4,-5.0),(-5.4,-5.0),(-5.4,.2),(-11.4,.2)],T('casa5',(.80,.74,.62)),.01,'casa5'); polig(P,[(-12.2,.2),(-4.6,.2),(-8.4,2.8)],T('tet5',(.60,.22,.13)),.009,'casa5'); nastro_l(P,[(-9.8,-6.0),(-9.8,-2.4),(-8.6,-2.4)],.5,ve,.006,'tubo_n'); simbolo(P,'rubinetto',-7.6,-2.6,.7,-.004)
    nastro_l(P,[(.2,-6.0),(.2,-1.2),(3.0,-1.2)],.5,ve,.006,'tubo_n'); H=curva2([(3.0,-1.2),(4.4,-1.2),(4.8,.8),(5.8,.8),(6.2,-3.4)],1.); nastro_l(P,H,.55,T('gial9',(.75,.62,.08)),.004,'gomma9g'); polig(P,[(4.2,-5.0),(9.0,-5.0),(9.6,-2.0),(3.6,-2.0)],T('sis',(.20,.22,.25)),.007,'vasca_v9'); polig(P,[(4.4,-4.8),(8.8,-4.8),(9.25,-2.5),(3.95,-2.5)],vl,.0065,'veleno9'); testo_p(P,6.6,-3.8,.70,'VELENO',T('sc3',(.97,.97,.95)),-.03,'veleno9'); polig(P,[(11.0,-5.0),(12.2,-5.0),(12.2,-2.6),(11.0,-2.6)],T('sir',(.78,.10,.05)),.0,'idrante9'); testo_p(P,10.9,-1.6,.62,'IDRANTE',T('sc3',(.97,.97,.95)),-.03,'idrante9'); fr=freccia_p(P,[(4.6,-6.3),(10.4,-6.3)],.30,T('ge1',(.95,.85,.35)),-.01,'verso9')
    LL=[(6.2,-3.6),(5.8,.8),(4.8,.8),(4.4,-1.2),(.2,-1.2),(.2,-6.2),(-4.0,-6.3),(-9.8,-6.2),(-9.8,-2.4),(-7.4,-2.4)]; V=Sciame(P,LL,26,.17,vl,-.012,'veleno9',4,.12)
    def anim(f): [setattr(o,'hide_render',f<6) for o in fr]; k=fra1(f,10,64); V.posa(f/90.,f>10); [setattr(o,'hide_render',True) for o in V.o if False]
    return dict(n=76,anim=anim,camp=8,lastra=48,mobili=V.o+fr,mar=.03)
class DiscS:
    def __init__(s,P,x=0.,y=0.,k=1.):
        T=tinta_taglio; s.P,s.k,s.x,s.y=P,k,x,y; q=s.q=lambda Q: [(x+a*k,y+b*k) for a,b in Q]; ot,aq,in_,ac=T('ott1',(.80,.58,.20)),T('acq1',(.16,.42,.52)),T('int9',(.10,.12,.14)),T('acs2',(.62,.64,.67)); sp_=T('spo5',(.36,.34,.24)); polig(P,q([(-7.4,-2.2),(-1.4,-2.2),(-1.4,-4.4),(1.4,-4.4),(1.4,-2.2),(7.4,-2.2),(7.4,2.2),(-7.4,2.2)]),ot,.010,'corpo_d9'); s.c=[polig(P,q([(a,-1.7),(b,-1.7),(b,1.7),(a,1.7)]),aq,.006,'acqua') for a,b in ((-11.5,-3.2),(3.0,11.5))]; s.m=polig(P,q([(-3.2,-1.7),(3.0,-1.7),(3.0,1.7),(-3.2,1.7)]),aq,.006,'acqua'); s.mv=polig(P,q([(-3.2,-1.7),(3.0,-1.7),(3.0,1.7),(-3.2,1.7)]),in_,.0065,'camera9'); [polig(P,q([(e*7.4,-2.1),(e*11.5,-2.1),(e*11.5,2.1),(e*7.4,2.1)]),T('tubv',(.05,.24,.12)),.012,'tubo_n') for e in (1,-1)]; polig(P,q([(-.8,-4.4),(.8,-4.4),(.8,-1.7),(-.8,-1.7)]),in_,.007,'scarico9')
        for xx in (-3.2,3.0): [polig(P,q([(xx-.35,e*1.7),(xx+.05,e*1.7),(xx+.05,e*.95),(xx-.35,e*.95)]),ot,.002,'sede9v') for e in (1,-1)]
        s.v=[]; 
        for xx,n in ((-3.2,'prima_v9'),(3.0,'seconda_v9')): s.v.append([(o,o.matrix_world.copy()) for o in (polig(P,q([(xx+.08,-1.25),(xx+.42,-1.25),(xx+.42,1.25),(xx+.08,1.25)]),ac,-.002,n),polig(P,q([(xx+.42,-.14),(xx+2.1,-.14),(xx+2.1,.14),(xx+.42,.14)]),ac,-.002,n))])
        s.pz=polig(P,q([(-1.15,-2.15),(1.15,-2.15),(1.15,-1.75),(-1.15,-1.75)]),ac,-.003,'valv_scarico9'); s.p0=s.pz.matrix_world.copy(); s.G=Sciame(P,q([(0,-1.2),(0,-2.6),(0,-4.4),(.05,-7.4)]),14,.17*k,aq,-.006,'acqua',4,.35*k); s.F=Sciame(P,q([(-11.4,0),(-3.6,0),(-1.6,.9),(1.6,.9),(3.0,.0),(11.4,0)]),18,.13*k,T('bolle_t',(.86,.93,.97)),-.006,'acqua',5,.55*k)
    def posa(s,f,a1,a2,sc,flusso): [setattr(o,'matrix_world',Matrix.Translation(v3(a*.85*s.k,0,0))@m) for L,a in zip(s.v,(a1,a2)) for o,m in L]; s.pz.matrix_world=Matrix.Translation(v3(0,.75*sc*s.k,0))@s.p0; s.G.posa(f/14.,sc>.3); s.F.posa(f/34.,flusso); s.m.hide_render=sc>.6; s.mv.hide_render=not(sc>.6)
    def oggetti(s): return [o for L in s.v for o,_ in L]+[s.pz,s.m,s.mv]+s.G.o+s.F.o
@ripresa
def n10_dentro():
    P=foglio_s(((0,-.3,40),(0,-.3,0),56,11,(0,0,0))); D=DiscS(P,0,.4,1.05); M=[Mano_s(P,x,5.2,1.25,8) for x in (-9.0,9.0)]
    def anim(f): c=sm(fra(f,34,46)); D.posa(f,1-c,1-c,sm(fra(f,42,52)),f<36); M[0].posa(5.-4.2*sm(fra(f,30,46))); M[1].posa(4.)
    return dict(n=84,anim=anim,camp=8,lastra=48,mobili=D.oggetti()+[m.o for m in M],mar=.03)
@ripresa
def n10_prova():
    P=foglio_s(((0,-.3,40),(0,-.3,0),56,11,(0,0,0))); T=tinta_taglio; D=DiscS(P,0,-1.4,.92); bi=T('sc3',(.97,.97,.95)); cx,cy=0.,5.0; polig(P,cerchio_p(cx,cy,2.0,44),T('sis',(.20,.22,.25)),-.002,'diff9'); polig(P,cerchio_p(cx,cy,1.75,42),T('sib',(.92,.92,.90)),-.004,'diff9'); an=lambda v: math.radians(215-250*v/.6); A=[(cx+1.55*math.cos(t),cy+1.55*math.sin(t)) for t in np.linspace(an(0),an(.14),12)]; nastro_l(P,A,.26,T('sir',(.78,.10,.05)),-.006,'diff9'); ag=polig(P,[(0,-.09),(1.45,0),(0,.09)],T('sis',(.20,.22,.25)),-.008,'diff9'); a0=ag.matrix_world.copy(); N_=[(v,testo_p(P,6.4,5.0,1.1,('%.2f bar'%v).replace('.',','),bi,-.03,'valore9')) for v in (.45,.38,.32,.26,.20,.18)]; nastro_l(P,[(-5.4,.8),(-5.4,5.0),(-2.0,5.0)],.30,T('sir',(.78,.10,.05)),-.001,'tubicino_r9'); nastro_l(P,[(-1.0,.7),(-1.0,3.2)],.30,T('blu6',(.05,.22,.70)),-.001,'tubicino_b9')
    def anim(f): v=.45-.27*fra1(f,20,62); D.posa(f,0,0,.45*sm(fra(f,58,64)),False); ag.matrix_world=Matrix.Translation(v3(cx,cy,0))@Matrix.Rotation(-an(v),4,'Y')@a0; j=min(range(6),key=lambda i: abs(N_[i][0]-v)); [setattr(o,'hide_render',i!=j) for i,(_,o) in enumerate(N_)]
    return dict(n=78,anim=anim,camp=8,lastra=48,mobili=D.oggetti()+[ag]+[o for _,o in N_],mar=.03)
