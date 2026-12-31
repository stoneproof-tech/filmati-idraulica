
for _p in ('/home/claude/corso/lezioni/I11/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
class Batteri:
    def __init__(s,P,x0,x1,y0,y1,n,r=.16,seme=3,d=-.004,nome='batteri12'):
        T=tinta_taglio; rg=np.random.default_rng(seme); s.B=[]; q=[(a*r*2.1,b*r) for a,b in sagoma(-.5,.5,.62,.48,5)]
        for i in range(n): a=polig(P,q,T('bat1',(.24,.62,.20)),d,nome); b=polig(P,q,T('bat2',(.40,.40,.38)),d,nome); s.B.append((a,b,a.matrix_world.copy(),rg.uniform(x0,x1),rg.uniform(y0,y1),rg.uniform(0,6.28),rg.uniform(0,6.28),i/n)); 
        s.y0=y0; s.o=[o for b in s.B for o in b[:2]]
    def posa(s,f,quanti=1.,morti=0.):
        for a,b,m0,x,y,g,h,u in s.B:
            v=u<quanti; k=max(0,min(1,(morti-u*.6)/.4)); yy=y+(s.y0-y)*k*k; M=Matrix.Translation(v3(x+.22*math.sin(f*.11+h)*(1-k),yy+.18*math.cos(f*.09+g)*(1-k),0))@Matrix.Rotation(g+.02*f*(1-k),4,'Y')@m0; a.matrix_world=M; b.matrix_world=M; a.hide_render=not(v and k<=0); b.hide_render=not(v and k>0)
def cartello_p(P,x,y,t,c=(.08,.30,.58),h=.72,w=None,d=-.03,nome='gradi5'):
    w=w or .36*len(t)*h*1.05+.45; polig(P,[(x+a,y+b) for a,b in sagoma(-h*.86,h*.86,w,.30,5)],tinta_taglio('ct_%.2f%.2f%.2f'%c,c),d,nome); testo_p(P,x,y,h,t,tinta_taglio('sc3',(.97,.97,.95)),d-.006,nome)
@ripresa
def i12_batteri():
    P=foglio_s(((0,-.2,36),(0,-.2,0),56,11,(0,0,0))); T=tinta_taglio; a=BoilerS(P,-5.0,.4); b=BoilerS(P,5.0,.4); a.acqua(1.,.45); b.acqua(1.,.95); [q.tubo_pieno(-1.75,colore_t(t)) for q,t in ((a,.45),(b,.95))]; [q.tubo_pieno(1.75,colore_t(0.)) for q in (a,b)]; cartello_p(P,-5.0,-6.1,'40°',(.70,.42,.06)); cartello_p(P,5.0,-6.1,'60°',(.70,.10,.05)); A_=Batteri(P,-6.9,-3.1,-2.6,4.0,64); B_=Batteri(P,3.1,6.9,-2.9,4.0,24,seme=5)
    def anim(f): A_.posa(f,min(1.,.08*2**(fra1(f,6,70)*3.7)),0.); B_.posa(f,1.,1.6*fra1(f,14,70))
    return dict(n=82,anim=anim,camp=8,lastra=48,mobili=A_.o+B_.o,mar=.03)
def barra12(P,y,t,s_,l,c): cartello_p(P,-8.6,y,t,(.70,.10,.05)); q=polig(P,[(-6.9,y-.55),(-6.9+l,y-.55),(-6.9+l,y+.55),(-6.9,y+.55)],tinta_taglio('ba%.2f'%c[0],c),-.01,'tempo12'); w=testo_p(P,-6.9+l+.4+.235*len(s_),y,.82,s_,tinta_taglio('sc3',(.97,.97,.95)),-.02,'tempo12'); return [q,w]
@ripresa
def i12_ustione():
    P=foglio_s(((0,0,36),(0,0,0),56,11,(0,0,0))); R_=[barra12(P,3.6,'60°','5 secondi',.9,(.80,.12,.06)),barra12(P,1.2,'55°','30 secondi',2.6,(.84,.34,.10)),barra12(P,-1.2,'50°','5 minuti',7.0,(.88,.60,.16)),barra12(P,-3.6,'40°','doccia sicura',12.2-1.2,(.24,.58,.30))]
    R_[3][1].matrix_world=Matrix.Translation(v3(-9.1,0,0))@R_[3][1].matrix_world
    def anim(f): [setattr(o,'hide_render',f<5+k*13) for k,L in enumerate(R_) for o in L]
    return dict(n=62,anim=anim,camp=8,lastra=48,mobili=[o for L in R_ for o in L],mar=.03)
@ripresa
def i12_miscelatore():
    P=foglio_s(((0,0,36),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ot=T('ott1',(.80,.58,.20)); ca,fr,mi=T('a12c',colore_t(1.)),T('a12f',colore_t(0.)),T('a12m',colore_t(.62)); polig(P,[(-3.0,-2.6),(3.0,-2.6),(3.0,2.6),(-3.0,2.6)],ot,.02,'miscelatore12'); [polig(P,Q,ot,.02,'miscelatore12') for Q in ([(-10.5,-1.7),(-3.0,-1.7),(-3.0,1.7),(-10.5,1.7)],[(3.0,-1.7),(10.5,-1.7),(10.5,1.7),(3.0,1.7)],[(-1.7,-6.4),(1.7,-6.4),(1.7,-2.6),(-1.7,-2.6)])]; polig(P,[(-10.5,-1.1),(-.6,-1.1),(-.6,1.1),(-10.5,1.1)],ca,.014,'acqua'); polig(P,[(-1.1,-6.4),(1.1,-6.4),(1.1,-.6),(-1.1,-.6)],fr,.013,'acqua'); polig(P,[(-.2,-2.0),(2.4,-2.0),(2.4,-1.1),(10.5,-1.1),(10.5,1.1),(2.4,1.1),(2.4,2.0),(-.2,2.0)],mi,.010,'acqua'); ce=[polig(P,[(.5,-1.5),(1.5,-1.5),(1.5,1.5),(.5,1.5)],T('cera6',(.88,.62,.20)),-.004,'cera_t')]; cu=[polig(P,[(-.75,-.35),(.5,-.35),(.5,.35),(-.75,.35)],T('acs2',(.62,.64,.67)),-.006,'cursore12')]; m1=T('bo12c',(.98,.62,.50)); m2=T('bo12f',(.62,.82,.95)); m3=T('bo12m',(.95,.84,.86)); A_=Sciame(P,[(-10.4,0),(-1.2,0),(-.2,.9)],14,.14,m1,-.010,'acqua',3,.55); B_=Sciame(P,[(0,-6.3),(0,-1.2),(.2,-.9)],8,.14,m2,-.010,'acqua',4,.55); C_=Sciame(P,[(.2,1.3),(1.9,1.4),(3.0,0),(10.4,0)],14,.14,m3,-.010,'acqua',5,.45); cartello_p(P,-7.2,2.9,'60°',(.70,.10,.05)); cartello_p(P,3.6,-4.8,'15°'); cartello_p(P,7.2,2.9,'40°',(.70,.42,.06)); k0=cu[0].matrix_world.copy()
    def anim(f): A_.posa(f/46.); B_.posa(f/40.); C_.posa(f/40.); cu[0].matrix_world=Matrix.Translation(v3(.14*math.sin(f*.12),0,0))@k0
    return dict(n=60,anim=anim,camp=8,lastra=48,mobili=A_.o+B_.o+C_.o+cu,mar=.03)
@ripresa
def i12_rami():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; cu=T('ram8',(.72,.36,.18)); ca=T('a12m2',colore_t(.85)); ti=T('a12t',colore_t(.40)); K_=[]
    def tubo_(L,m,w=1.0,d=.012): nastro_l(P,L,w,cu,d,'tubo_t'); return nastro_l(P,L,w-.36,m,d-.004,'acqua')
    tubo_([(-10.8,-4.2),(10.4,-4.2)],ca); [tubo_([(x,-4.0),(x,1.6)],ca,d=.010) for x in (-7.0,7.4)]; mo=[nastro_l(P,[(0,-3.7),(0,4.2)],1.0,cu,.0102,'ramo12'),nastro_l(P,[(0,-3.9),(0,4.0)],.64,ti,.006,'ramo12'),polig(P,[(-.62,4.1),(.62,4.1),(.62,4.8),(-.62,4.8)],T('tap12',(.45,.46,.48)),.004,'ramo12')]; Mm=[o.matrix_world.copy() for o in mo]
    for x in (-7.0,7.4): polig(P,[(x-1.4,1.5),(x+1.4,1.5),(x+1.1,2.2),(x-1.1,2.2)],T('ni1',(.66,.68,.70)),.0,'doccia12'); 
    ta=polig(P,[(-.62,-3.72),(.62,-3.72),(.62,-3.2),(-.62,-3.2)],T('tap13',(.24,.58,.30)),-.004,'tappo12'); W=Sciame(P,[(-10.7,-4.2),(10.3,-4.2)],14,.11,T('bolle_t',(.86,.93,.97)),-.008,'acqua',3,.18); Q=[Sciame(P,[(x,-3.8),(x,1.4)],5,.11,T('bolle_t',(.86,.93,.97)),-.008,'acqua',5,.18) for x in (-7.0,7.4)]; G=[Sciame(P,[(x+dx*.2,1.5),(x+dx,-1.6)],6,.09,T('a12g',(.60,.80,.92)),.002,'acqua',6+i,.10) for i,(x,dx) in enumerate([(x,dx) for x in (-7.0,7.4) for dx in (-1.6,-.9,.9,1.6)])]; B_=Batteri(P,-.18,.18,-2.8,3.7,30,.13,4,-.006); Mb=None
    def anim(f):
        s=sm(fra(f,70,96)); W.posa(f/60.); [q.posa(f/30.) for q in Q]; [g.posa(f/12.) for g in G]; B_.posa(f,min(1.,.12*2**(fra1(f,6,50)*3.1)),0.); D=Matrix.Translation(v3(0,9*s*s,0)); [setattr(o,'matrix_world',D@m) for o,m in zip(mo,Mm)]; [setattr(o,'matrix_world',D@o.matrix_world) for o in B_.o]; ta.hide_render=f<72
    return dict(n=106,anim=anim,camp=8,lastra=48,mobili=W.o+[o for q in Q+G for o in q.o]+B_.o+mo+[ta],mar=.03)
exec(compile(open('/home/claude/corso/lezioni/comuni/fogli_veri.py').read(),'fogli_veri.py','exec'),globals())
