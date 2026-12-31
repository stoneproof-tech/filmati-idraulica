
def colora(n,c): return tinta_taglio(n,c)
class Contatore_s:
    def __init__(s,P,x,y,r=.95):
        T=tinta_taglio; s.x,s.y=x,y; polig(P,[(x-r*1.35,y-r*.42),(x+r*1.35,y-r*.42),(x+r*1.35,y+r*.42),(x-r*1.35,y+r*.42)],T('ott1',(.80,.58,.20)),-.006,'contatore_t'); polig(P,cerchio_p(x,y,r,40),T('con1',(.16,.34,.60)),-.010,'contatore_t'); polig(P,cerchio_p(x,y,r*.82,36),T('man2',(.90,.90,.87)),-.012,'contatore_t'); s.o=quadri_p(P,[[(x+r*.62*math.cos(a-.30),y+r*.62*math.sin(a-.30)),(x+r*.62*math.cos(a+.30),y+r*.62*math.sin(a+.30)),(x+r*.10*math.cos(a+1.4),y+r*.10*math.sin(a+1.4)),(x+r*.10*math.cos(a-1.4),y+r*.10*math.sin(a-1.4))] for a in np.linspace(0,2*math.pi,7)[:-1]],T('rot1',(.80,.05,.03)),-.016,'rotellina_t',True); s.m0=s.o.matrix_world.copy()
    def gira(s,a): c=v3(s.x,s.y,0); s.o.matrix_world=Matrix.Translation(c)@Matrix.Rotation(a,4,'Y')@Matrix.Translation(-c)@s.m0
def goccia_p(P,x,y,r,m,d=-.02,nome='acqua'): L=[(x+r*math.cos(t),y+r*math.sin(t)) for t in np.linspace(math.radians(-200),math.radians(20),18)]+[(x,y+r*2.1)]; return polig(P,L,m,d,nome)
def simbolo(P,che,x,y,k=1.,d=-.02):
    T=tinta_taglio; q=lambda Q: [(x+a*k,y+b*k) for a,b in Q]; bi,sc,bl,ro,ve,gi=T('sib',(.92,.92,.90)),T('sis',(.20,.22,.25)),T('sil',(.14,.42,.62)),T('sir',(.78,.10,.05)),T('siv',(.18,.55,.26)),T('sig',(.95,.78,.12)); N=che; O=[]; A=lambda Q,m,dd=0.: O.append(polig(P,q(Q),m,d-dd,N))
    if che=='wc': A([(-1.0,.1),(-.35,.1),(-.35,1.5),(-1.0,1.5)],bi); A([(-.6,.15),(1.0,.15),(.75,-.65),(.1,-.85),(.15,-1.4),(-.6,-1.4)],bi,.002)
    elif che=='boiler': A(sagoma(-1.4,1.4,.85,.45,6),bi); A(cerchio_p(0,-.9,.16,12),ro,.003)
    elif che=='lavatrice': A([(-1.0,-1.35),(1.0,-1.35),(1.0,1.35),(-1.0,1.35)],bi); A(cerchio_p(0,-.1,.72,26),sc,.003); A(cerchio_p(0,-.1,.54,24),bl,.005); A([(-.8,.9),(-.1,.9),(-.1,1.12),(-.8,1.12)],sc,.003)
    elif che=='giardino': A([(-.12,-1.4),(.12,-1.4),(.12,.0),(-.12,.0)],T('leg6',(.36,.24,.14))); [A(cerchio_p(a,b,r,18),ve,.002) for a,b,r in ((0,.65,.75),(-.55,.25,.5),(.55,.25,.5))]
    elif che=='corrente': A([(.25,1.45),(-.75,-.15),(-.05,-.15),(-.35,-1.45),(.75,.30),(.05,.30)],gi)
    elif che=='valvola': A([(-1.3,-.55),(1.3,-.55),(1.3,.05),(-1.3,.05)],T('ott1',(.80,.58,.20))); A(cerchio_p(0,-.25,.55,22),T('ott1',(.80,.58,.20)),.002); A([(-.16,-.2),(.16,-.2),(.16,1.4),(-.16,1.4)],ro,.004)
    elif che=='rubinetto': A([(-1.2,.55),(-1.2,-.05),(.5,-.05),(.5,-.75),(1.0,-.75),(1.0,.55)],T('ni1',(.66,.68,.70))); A([(-.6,.55),(-.2,.55),(-.2,.95),(-.6,.95)],T('ni1',(.66,.68,.70)),.001); A([(-.95,.95),(.15,.95),(.15,1.2),(-.95,1.2)],ro,.002); O.append(goccia_p(P,x+.75*k,y-1.25*k,.20*k,bl,d-.003,N))
    elif che=='vicino': [ (A(cerchio_p(a,.75,.38,18),c),A([(a-.55,.25),(a+.55,.25),(a+.62,-.95),(a-.62,-.95)],c)) for a,c in ((-.65,T('pe1',(.72,.45,.22))),(.65,T('pe2',(.30,.42,.60))))]
    elif che=='foto': A([(-1.2,-.85),(1.2,-.85),(1.2,.65),(-1.2,.65)],sc); A([(-.45,.65),(.45,.65),(.32,.98),(-.32,.98)],sc); A(cerchio_p(0,-.1,.58,24),bi,.003); A(cerchio_p(0,-.1,.40,22),bl,.005)
    elif che=='pompa': A([(-.75,-1.3),(.75,-1.3),(.75,.4),(-.75,.4)],T('gi2',(.86,.62,.10))); A([(-.5,.4),(.5,.4),(.5,.85),(-.5,.85)],sc,.001); O.append(nastro_l(P,q(curva2([(.7,-.9),(1.35,-.9),(1.35,1.2),(.2,1.2)],.4)),.18*k,sc,d-.002,N))
    return O
