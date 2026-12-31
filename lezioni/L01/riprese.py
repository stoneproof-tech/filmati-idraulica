
for _p in ('/home/claude/corso/lezioni/I12/riprese.py','/home/claude/corso/lezioni/comuni/rete.py'): exec(compile(open(_p).read(),_p,'exec'),globals())
@ripresa
def l01_bolletta():
    P=foglio_s(((0,0,34),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ca=T('car1',(.93,.92,.88)); gr=T('gri1',(.55,.55,.54)); ne=T('sc4',(.05,.05,.06)); bl=T('sil',(.14,.42,.62)); polig(P,[(-5.6,-5.9),(5.6,-5.9),(5.6,5.9),(-5.6,5.9)],ca,0.,'bolletta1'); polig(P,[(-5.6,4.2),(5.6,4.2),(5.6,5.9),(-5.6,5.9)],bl,-.002,'bolletta1'); testo_p(P,-.9,5.0,.82,'ACQUEDOTTO',T('sc3',(.97,.97,.95)),-.01,'bolletta1'); goccia_p(P,4.3,4.75,.42,T('sc3',(.97,.97,.95)),-.01,'bolletta1'); [polig(P,[(-4.8,y),(-4.8+l,y),(-4.8+l,y+.22),(-4.8,y+.22)],gr,-.004,'bolletta1') for y,l in ((3.2,5.2),(2.6,7.6),(2.0,6.4))]; testo_p(P,-2.2,.62,.62,'Numero letto',ne,-.01,'bolletta1'); polig(P,[(1.6,.2),(5.0,.2),(5.0,1.1),(1.6,1.1)],T('ca2',(.98,.90,.62)),-.004,'letto1'); testo_p(P,3.3,.65,.62,'1.204 m³',ne,-.01,'letto1'); testo_p(P,-3.0,-.8,.62,'Consumo',gr,-.01,'bolletta1'); testo_p(P,3.3,-.8,.62,'210 m³',gr,-.01,'bolletta1'); polig(P,[(-4.8,-4.9),(5.0,-4.9),(5.0,-2.3),(-4.8,-2.3)],T('ros1',(.80,.10,.05)),-.004,'totale1'); testo_p(P,0,-3.6,1.7,'900 €',T('sc3',(.97,.97,.95)),-.01,'totale1'); return dict(n=1,anim=lambda f:None,camp=8,lastra=48)
@ripresa
def l01_conti():
    P=foglio_s(((0,0,34),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bi=T('sc3',(.97,.97,.95)); sc=T('la1',(.08,.12,.11)); polig(P,[(-9.2,-5.6),(9.2,-5.6),(9.2,5.6),(-9.2,5.6)],T('leg6',(.36,.24,.14)),.004,'lavagna1'); polig(P,[(-8.8,-5.2),(8.8,-5.2),(8.8,5.2),(-8.8,5.2)],sc,0.,'lavagna1'); R_=[[testo_p(P,-4.6,3.6,1.05,'ore 9',T('ge1',(.95,.85,.35)),-.01,'conti1'),testo_p(P,3.4,3.6,1.05,'1.204,350',bi,-.01,'conti1')],[testo_p(P,-4.6,1.7,1.05,'ore 10',T('ge1',(.95,.85,.35)),-.01,'conti1'),testo_p(P,3.4,1.7,1.05,'1.204,370',bi,-.01,'conti1')],[polig(P,[(-7.8,.62),(7.8,.62),(7.8,.74),(-7.8,.74)],bi,-.008,'conti1'),testo_p(P,0,-.55,1.15,"20 litri in un'ora",T('ro1',(.98,.45,.30)),-.01,'conti1')],[testo_p(P,0,-2.4,.95,'480 al giorno',bi,-.01,'conti1')],[testo_p(P,0,-4.0,.95,"175 metri cubi l'anno",bi,-.01,'conti1')]]
    def anim(f): [setattr(o,'hide_render',f<4+k*13) for k,L in enumerate(R_) for o in L]
    return dict(n=74,anim=anim,camp=8,lastra=48,mobili=[o for L in R_ for o in L],mar=.03)
class CasaL:
    def __init__(s,P,x=0.,y=0.,k=1.,rami=('giardino','lavatrice','boiler','wc'),perde='wc'):
        T=tinta_taglio; s.P=P; q=s.q=lambda Q: [(x+a*k,y+b*k) for a,b in Q]; cu=T('ram8',(.72,.36,.18)); aq=T('acq1',(.16,.42,.52)); s.k=k; s.perde=perde; polig(P,q([(-12.4,-7.4),(12.4,-7.4),(12.4,-4.4),(-12.4,-4.4)]),T('ter1',(.30,.20,.12)),.03,'terra1'); polig(P,q([(-3.6,-4.4),(11.2,-4.4),(11.2,4.4),(-3.6,4.4)]),T('casa5',(.80,.74,.62)),.028,'casa5'); polig(P,q([(-4.4,4.4),(12.0,4.4),(3.8,7.0)]),T('tet5',(.60,.22,.13)),.027,'casa5')
        s.L0=[(-10.0,-5.8),(-2.4,-5.8),(-2.4,-2.6),(10.0,-2.6)]; nastro_l(P,q(s.L0),.62*k,cu,.014,'tubo_t'); nastro_l(P,q(s.L0),.36*k,aq,.012,'acqua'); s.con=Contatore_s(P,x-10.0*k,y-5.8*k,1.05*k); s.gen=Chiave_s(P,x-2.4*k,y-3.8*k,.50*k); s.gen.apri(1); s.va={}; s.xr={}
        for i,r in enumerate(rami[::-1]):
            xx=.2+i*3.1; s.xr[r]=xx; nastro_l(P,q([(xx,-2.6),(xx,.7)]),.52*k,cu,.013,'tubo_t'); nastro_l(P,q([(xx,-2.6),(xx,.6)]),.28*k,aq,.011,'acqua'); simbolo(P,r,x+xx*k,y+2.2*k,.95*k,-.004); v=Chiave_s(P,x+xx*k,y-.9*k,.42*k,colore=(.10,.40,.72)); v.apri(1); s.va[r]=v
        m=T('bolle_t',(.86,.93,.97)); L=s.L0[:3]+[(s.xr['wc'],-2.6),(s.xr['wc'],.6)] if perde=='wc' else [(-10,-5.8),(-6.4,-5.8)]; s.sc=Sciame(P,q(L),16 if perde=='wc' else 6,.11*k,m,-.008,'acqua',3,.05*k); s.go=[goccia_p(P,x+(s.xr['wc']+.35)*k,y+(1.0)*k,.17*k,T('sil',(.14,.42,.62)),-.03) for _ in range(2)] if perde=='wc' else []
        if perde=='terra': [polig(P,q([(-6.4+r*math.cos(t)*1.5,-6.0+r*math.sin(t)*.72) for t in np.linspace(0,2*math.pi,25)[:-1]]),T('bag%d'%i,c),.020-.001*i,'perdita') for i,(r,c) in enumerate(((1.5,(.20,.17,.13)),(1.0,(.14,.20,.22)),(.55,(.14,.32,.42))))]
        s.mg=[g.matrix_world.copy() for g in s.go]
    def corre(s,f,si,a=None):
        s.sc.posa(f/34.,si)
        for i,g in enumerate(s.go): u=((f+i*8)%16)/16.; g.hide_render=not si; g.matrix_world=Matrix.Translation(v3(.25*u*s.k,-1.4*u*u*s.k+.9*s.k*(1-u)*0,0))@s.mg[i]
    def oggetti(s): return s.sc.o+s.go+[s.con.o,s.gen.o]+[v.o for v in s.va.values()]
@ripresa
def l01_valvola():
    P=foglio_s(((0,.1,40),(0,.1,0),56,11,(0,0,0))); a=CasaL(P,-6.5,.6,.50); b=CasaL(P,6.5,.6,.50,perde='terra'); T=tinta_taglio; Q=[(cartello_x(P,-6.5,-4.9,'DENTRO CASA',(.70,.42,.06)),0),(cartello_x(P,6.5,-4.9,'FUORI, SOTTO TERRA',(.70,.10,.05)),1)]; st=[0.]
    def anim(f):
        k=1-sm(fra(f,20,34)); [q.gen.apri(k) for q in (a,b)]; a.corre(f,k>.3); b.corre(f,True); a.con.gira(-.16*(f if f<27 else 27+3.5*(1-math.exp(-(f-27)/4.)))); b.con.gira(-.16*f); [setattr(o,'hide_render',f<48) for L,_ in Q for o in L]
    return dict(n=74,anim=anim,camp=8,lastra=48,mobili=a.oggetti()+b.oggetti()+[o for L,_ in Q for o in L],mar=.03)
def cartello_x(P,x,y,t,c,h=.66): prima=set(bpy.data.objects); cartello_p(P,x,y,t,c,h); return [o for o in bpy.data.objects if o not in prima]
@ripresa
def l01_rami():
    P=foglio_s(((0,-.2,40),(0,-.2,0),56,11,(0,0,0))); a=CasaL(P,0,0,1.); O_=('giardino','lavatrice','boiler','wc'); T0=(10,30,50,70)
    def anim(f):
        for r,t in zip(O_,T0): a.va[r].apri(1-sm(fra(f,t,t+10)))
        a.corre(f,f<76); a.con.gira(-.17*(f if f<76 else 76+4.*(1-math.exp(-(f-76)/4.))))
    return dict(n=98,anim=anim,camp=8,lastra=48,mobili=a.oggetti(),mar=.03)
exec(compile(open('/home/claude/corso/lezioni/comuni/fogli_veri.py').read(),'fogli_veri.py','exec'),globals())
