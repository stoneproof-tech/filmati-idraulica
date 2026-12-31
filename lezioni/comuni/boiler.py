
def sagoma(y0,y1,w,r,n=12): return [(cx+r*math.cos(math.radians(a+90*j/n)),cy+r*math.sin(math.radians(a+90*j/n))) for cx,cy,a in ((w-r,y1-r,0),(-w+r,y1-r,90),(-w+r,y0+r,180),(w-r,y0+r,270)) for j in range(n+1)]
def _larga(y,y0,y1,w,r): d=min(y-y0,y1-y); return w if d>=r else w-r+math.sqrt(max(0.,r*r-(r-max(0.,d))**2))
def nastro_l(P,L,w,m,d=0.,nome='taglio'):
    L=[tuple(map(float,q)) for i,q in enumerate(L) if i==0 or math.hypot(q[0]-L[i-1][0],q[1]-L[i-1][1])>1e-6]; n=len(L); W=list(w)[:n] if hasattr(w,'__len__') else [w]*n; A=[];B=[]
    if n<2: L=[L[0],(L[0][0]+1e-3,L[0][1])]; n=2; W=[W[0]]*2
    N_=[]
    for a,b in zip(L,L[1:]): q=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; N_.append((-(b[1]-a[1])/q,(b[0]-a[0])/q))
    for i,(x,y) in enumerate(L):
        p,q=N_[max(0,i-1)],N_[min(n-2,i)]; nx,ny=p[0]+q[0],p[1]+q[1]; h=math.hypot(nx,ny); nx,ny=(nx/h,ny/h) if h>1e-6 else p; k=1/max(.5,nx*p[0]+ny*p[1]); A.append((x+nx*W[i]/2*k,y+ny*W[i]/2*k)); B.append((x-nx*W[i]/2*k,y-ny*W[i]/2*k))
    return striscia(P,A,B,m,d,nome)
def colore_t(t):
    C=((0,(.13,.40,.58)),(.35,(.30,.46,.58)),(.6,(.66,.42,.42)),(1.,(.80,.20,.12)))
    for (a,p),(b,q) in zip(C,C[1:]):
        if t<=b: u=(t-a)/(b-a); return tuple(round(x+(y-x)*u,2) for x,y in zip(p,q))
    return C[-1][1]
class BoilerS:
    Y0,Y1,W,R=-3.83,4.03,2.20,.72
    def __init__(s,P,x=0.,y=0.,k=1.,anodo=1.,calcare=0.,fango=0.,ruggine=False,pelle='boiler_t',seme=3):
        s.P=P; s.k=k; s.q=lambda Q: [(x+a*k,y+b*k) for a,b in Q]; T=tinta_taglio; s.x,s.y=x,y; bi,sc,ac=T('boi1',(.86,.86,.85)),T('boi2',(.86,.74,.42)),T('boi3',(.36,.38,.41) if not ruggine else (.40,.24,.15)); rg=np.random.default_rng(seme); q=s.q
        polig(P,q(sagoma(-4.6,4.8,2.95,1.05)),bi,.040,pelle,[q(sagoma(-4.35,4.55,2.72,.95))]); polig(P,q(sagoma(-4.35,4.55,2.72,.95)),sc,.036,'schiuma_t',[q(sagoma(-3.95,4.15,2.32,.8))]); polig(P,q(sagoma(-3.95,4.15,2.32,.8)),ac,.032,'serbatoio_t',[q(sagoma(s.Y0,s.Y1,s.W,s.R))]); polig(P,q([(-1.15,-4.62),(1.15,-4.62),(1.15,-3.80),(-1.15,-3.80)]),ac,.020,'flangia_t'); polig(P,q([(-1.15,-4.62),(1.15,-4.62),(1.15,-4.42),(-1.15,-4.42)]),T('boi4',(.62,.64,.67)),.018,'flangia_t')
        cu=T('ram8',(.72,.36,.18)); s.res_l=[(-.20,-4.5),(-.20,-1.35),(-.12,-1.02),(.12,-.90),(.36,-1.02),(.44,-1.35),(.44,-4.5)]; L=curva([Vector((a,b,0)) for a,b in s.res_l],.08,.25); s.res_c=[(v.x,v.y) for v in L]; s.res={}; s.polo=nastro_l(P,q([(.86,-4.5),(.86,-1.9)]),.13*k,cu,.010,'termostato_t')
        if anodo>.5: s.anodo=polig(P,q([(-1.12,-4.5),(-.78,-4.5),(-.78,.9),(-1.12,.9)]),T('ano8',(.74,.76,.78)),.010,'anodo_t')
        elif anodo>=0: s.anodo=nastro_l(P,q([(-.95,-4.5),(-.95,.9)]),.05*k,T('boi3b',(.30,.31,.33)),.010,'anodo_t'); [polig(P,q([(-.95+(.10+.07*math.sin(3*t+c))*math.cos(t),c+(.17+.05*math.cos(2*t))*math.sin(t)) for t in np.linspace(0,2*math.pi,11)[:-1]]),T('ano8',(.74,.76,.78)),.009,'anodo_t') for c in (-3.6,-2.2,.35)]
        if calcare>0: w=[(.17+calcare*(.55+.45*math.sin(i*.9)*math.sin(i*.37)))*k for i in range(len(s.res_c))]; nastro_l(P,q(s.res_c),w,T('cal9',(.86,.83,.74)),.012,'calcare_t')
        if fango>0: xs=np.linspace(-1,1,25); h=s.Y0+fango; polig(P,q([(u*_larga(s.Y0+.02,s.Y0,s.Y1,s.W,s.R),s.Y0+.02) for u in xs]+[(_larga(y_,s.Y0,s.Y1,s.W,s.R),y_) for y_ in np.linspace(s.Y0+.05,h,5)]+[(u*_larga(h,s.Y0,s.Y1,s.W,s.R),h+.10*math.sin(u*9)+rg.uniform(-.05,.05)) for u in xs[::-1]]+[(-_larga(y_,s.Y0,s.Y1,s.W,s.R),y_) for y_ in np.linspace(h,s.Y0+.05,5)]),T('fan9',(.52,.42,.28)),.014,'fango_t')
        for x_,top,c in ((-1.75,3.55,(.60,.14,.10)),(1.75,-3.0,(.13,.30,.62))): a=T('tub_%d'%(x_>0),c); [polig(P,q([(x_+e*.16,-6.6),(x_+e*.25,-6.6),(x_+e*.25,top),(x_+e*.16,top)]),a,.008,'tubo_caldo_t' if x_<0 else 'tubo_freddo_t') for e in (-1,1)]
        s.dentro={x_:(x_,top) for x_,top in ((-1.75,3.55),(1.75,-3.0))}; s.resistenza(0.)
    def resistenza(s,r,rotta=False):
        i=round(r*5) if not rotta else 'x'; [o.__setattr__('hide_render',True) for L in s.res.values() for o in L]
        if i not in s.res:
            c=(.44,.45,.47) if i in(0,'x') else tuple(a+(b-a)*i/5 for a,b in zip((.44,.36,.34),(1.,.33,.05))); m=tinta_taglio('res_%s'%i,c,.62+(0 if i=='x' else .22*i)); C=s.q(s.res_c); n=len(C); s.res[i]=[nastro_l(s.P,C,.17*s.k,m,.006,'resistenza_t')] if not rotta else [nastro_l(s.P,C[:n//2-3],.17*s.k,m,.006,'resistenza_t'),nastro_l(s.P,C[n//2+3:],.17*s.k,m,.006,'resistenza_t')]
        [setattr(o,'hide_render',False) for o in s.res[i]]; return s.res[i]
    def acqua(s,liv,temp,d=.024,bande=12):
        h=s.Y0+(s.Y1-s.Y0)*liv; E=np.linspace(s.Y0+.01,h,bande+1); O=[]; f=temp if callable(temp) else (lambda u: temp)
        for a,b in zip(E,E[1:]):
            u=((a+b)/2-s.Y0)/(s.Y1-s.Y0); c=colore_t(f(u)); e_=b+(.0 if b==E[-1] else .02); an=(0.,.015,.06,.14,.25,.40,.60,.80,1.); Y=np.array(sorted({float(a),float(e_)}|{float(y_) for t_ in an for y_ in (s.Y0+s.R*t_,s.Y1-s.R*t_) if a<y_<e_})); O.append(polig(s.P,s.q([(_larga(y_,s.Y0,s.Y1,s.W,s.R),y_) for y_ in Y]+[(-_larga(y_,s.Y0,s.Y1,s.W,s.R),y_) for y_ in Y[::-1]]),tinta_taglio('at_%.2f_%.2f_%.2f'%c,c),d,'acqua'))
        [o.__setitem__('liscio',1) for o in O]; return O
    def tubo_pieno(s,x_,c,y0=-6.6): X,top=s.dentro[x_]; return polig(s.P,s.q([(X-.16,y0),(X+.16,y0),(X+.16,top),(X-.16,top)]),tinta_taglio('at_%.2f_%.2f_%.2f'%c,c),.007,'acqua')
class Mano_s:
    def __init__(s,P,x,y,r=1.1,mx=10,rosso=None,d=-.02,nome='manometro_t'):
        s.P,s.x,s.y,s.r,s.mx=P,x,y,r,mx; T=tinta_taglio; C=lambda q,n=40: [(x+q*math.cos(t),y+q*math.sin(t)) for t in np.linspace(0,2*math.pi,n+1)[:-1]]; polig(P,C(r),T('man1',(.10,.11,.12)),d,nome); polig(P,C(r*.88),T('man2',(.90,.90,.87)),d-.002,nome); s.nome=nome
        an=lambda v: math.radians(225-270*v/mx)
        if rosso: A=np.linspace(an(rosso),an(mx),14); striscia(P,[(x+r*.84*math.cos(a),y+r*.84*math.sin(a)) for a in A],[(x+r*.66*math.cos(a),y+r*.66*math.sin(a)) for a in A],T('man3',(.80,.10,.05)),d-.003,nome)
        for v in range(mx+1): a=an(v); l=.62 if v%(5 if mx>=10 else 1)==0 else .72; nastro_l(P,[(x+r*l*math.cos(a),y+r*l*math.sin(a)),(x+r*.84*math.cos(a),y+r*.84*math.sin(a))],r*.05,T('man1',(.10,.11,.12)),d-.004,nome)
        L=[(-.18*r,-.045*r),(-.18*r,.045*r),(.70*r,.015*r),(.70*r,-.015*r)]; s.o=polig(P,L,T('man4',(.75,.05,.03)),d-.008,nome); polig(P,[(x+a*.09*r,y+b*.09*r) for a,b in [(math.cos(t),math.sin(t)) for t in np.linspace(0,2*math.pi,13)[:-1]]],T('man1',(.10,.11,.12)),d-.010,nome); s.m0=s.o.matrix_world.copy(); s.an=an; s.posa(0)
    def posa(s,v): c=v3(s.x,s.y,0); s.o.matrix_world=Matrix.Translation(c)@Matrix.Rotation(-s.an(max(0,min(s.mx,v))),4,'Y')@s.m0
def tratti_p(P,L,w,m,d=0.,nome='taglio'):
    V=[];F=[]
    for (a,b),(c,e) in zip(L,L[1:]):
        q=math.hypot(c-a,e-b) or 1; nx,ny=-(e-b)/q*w/2,(c-a)/q*w/2; i=len(V); V+=[(a+nx,b+ny),(c+nx,e+ny),(c-nx,e-ny),(a-nx,b-ny)]; F.append((i,i+1,i+2,i+3))
    for x,y in L: i=len(V); V+=cerchio_p(x,y,w/2,10); F.append(tuple(range(i,i+10)))
    A=np.array(V); o=oggetto(nome,P.molti(A[:,0],A[:,1],np.full(len(A),d)).tolist(),F,m,False); o['nome']=nome; o['liscio']=1; return o
def cerchio_p(x,y,r,n=28): return [(x+r*math.cos(t),y+r*math.sin(t)) for t in np.linspace(0,2*math.pi,n+1)[:-1]]
def molla_s(P,x0,x1,y,w,m,n=9,d=-.004,nome='molla_t'):
    L=[(x0,y-w/2)]+[(x0+(x1-x0)*(i+.5)/n,y+(w/2 if i%2==0 else -w/2)) for i in range(n)]+[(x1,y-w/2 if n%2 else y+w/2)]; return [tratti_p(P,L,.22,tinta_taglio('mol_s',(.10,.11,.13)),d,nome),tratti_p(P,L,.14,m,d-.001,nome)]
class ValvolaS:
    def __init__(s,P,x,y=0.,granello=False,k=1.):
        T=tinta_taglio; s.P=P; q=s.q=lambda Q: [(x+a*k,y+b*k) for a,b in Q]; ot,go,ac,aq=T('ott1',(.80,.58,.20)),T('gomv',(.12,.12,.13)),T('acs2',(.62,.64,.67)),T('acq1',(.16,.42,.52)); s.g=.24 if granello else 0.
        polig(P,q([(-4.2,-5.4),(-3.7,-5.4),(-3.7,4.2),(-4.2,4.2)]),ot,0.,'valvola_sic'); polig(P,q([(-2.5,4.2),(-2.0,4.2),(-2.0,1.9),(3.3,1.9),(3.3,-1.9),(.55,-1.9),(.55,-5.4),(.05,-5.4),(.05,-1.4),(2.8,-1.4),(2.8,1.4),(-2.0,1.4),(-2.0,.62),(-2.5,.62)]),ot,0.,'valvola_sic'); polig(P,q([(-2.5,-.62),(-2.0,-.62),(-2.0,-1.4),(-1.35,-1.4),(-1.35,-5.4),(-1.85,-5.4),(-1.85,-1.9),(-2.0,-1.9),(-2.5,-1.9),(-2.5,-5.4),(-2.5,-5.4)]),ot,0.,'valvola_sic'); polig(P,q([(-3.7,-5.4),(-2.5,-5.4),(-2.5,4.2),(-3.7,4.2)]),aq,.01,'acqua'); polig(P,q([(-2.5,-.62),(-1.98,-.62),(-1.98,.62),(-2.5,.62)]),aq,.01,'acqua')
        s.pi=[polig(P,q([(-1.98,-.85),(-1.60,-.85),(-1.60,.85),(-1.98,.85)]),go,-.004,'gomma_sic'),polig(P,q([(-1.60,-.95),(-1.30,-.95),(-1.30,-.20),(-.3,-.20),(-.3,.20),(-1.30,.20),(-1.30,.95),(-1.60,.95)]),ac,-.003,'pistone_sic')]; s.m0=[o.matrix_world.copy() for o in s.pi]; s.k=k; s.mo=[molla_s(P,x+(-1.30+.55*j/6.)*k,x+2.8*k,y,1.5*k,ac,11,-.002,'molla_sic') for j in range(7)]
        s.ac=[]
        for y1 in np.linspace(-1.2,-5.4,8): s.ac.append(polig(P,q([(-1.98,.55),(-1.5,.55),(-1.5,-.95),(-1.05,-1.35),(-.72,-1.6),(-.72,y1),(-1.12,y1),(-1.12,-1.45),(-1.98,-1.35)]),aq,.004,'acqua'))
        if granello: polig(P,q([(-1.86+.13*math.cos(t)*(1+.2*math.sin(3*t)),-.45+.15*math.sin(t)) for t in np.linspace(0,2*math.pi,12)[:-1]]),T('sab3t',(.62,.22,.07)),-.010,'granello_sic')
        s.apri(0)
    def apri(s,k,cade=1.):
        d=max(s.g,.55*k)*s.k; [setattr(o,'matrix_world',Matrix.Translation(v3(d,0,0))@m) for o,m in zip(s.pi,s.m0)]; j=min(6,int(round(max(s.g,.55*k)/.55*6))); [setattr(o,'hide_render',i!=j) for i,L in enumerate(s.mo) for o in L]; a=max(s.g,.55*k)>.03; w=min(7,int(cade*7.99)); [setattr(o,'hide_render',not(a and i==w)) for i,o in enumerate(s.ac)]
    def oggetti(s): return s.pi+[o for L in s.mo for o in L]+s.ac
def testo_p(P,x,y,h,s,m,d=-.03,nome='scritta_t'):
    cu=bpy.data.curves.new('tp','FONT'); cu.body=s; cu.size=h*1.38; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.resolution_u=3; o=bpy.data.objects.new('tp',cu); bpy.context.scene.collection.objects.link(o); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); V=np.array([v.co[:] for v in me.vertices]); q=oggetto(nome,P.molti(V[:,0]+x,V[:,1]+y,np.full(len(V),d)).tolist(),[tuple(p.vertices) for p in me.polygons],m,False); q['nome']=nome; q['liscio']=1; return q
def freccia_p(P,L,w,m,d=-.03,nome='freccia_t',punta=2.4):
    (a,b),(c,e)=L[-2],L[-1]; q=math.hypot(c-a,e-b) or 1; ux,uy=(c-a)/q,(e-b)/q; T=(c-ux*w*punta*.9,e-uy*w*punta*.9); o1=nastro_l(P,list(L[:-1])+[T],w,m,d,nome); o2=polig(P,[(c,e),(T[0]-uy*w*punta/2,T[1]+ux*w*punta/2),(T[0]+uy*w*punta/2,T[1]-ux*w*punta/2)],m,d,nome); return [o1,o2]
class Chiave_s:
    def __init__(s,P,x,y,r=.42,verticale=True,colore=(.75,.05,.03),nome='rubinetto_t'):
        T=tinta_taglio; polig(P,cerchio_p(x,y,r),T('ott1',(.80,.58,.20)),-.012,nome); polig(P,cerchio_p(x,y,r*.72),T('ott3',(.55,.40,.14)),-.013,nome); s.c=(x,y); s.v=verticale; s.o=polig(P,[(x-.11,y-r*1.7),(x+.11,y-r*1.7),(x+.11,y+r*1.7),(x-.11,y+r*1.7)],T('chi_%.2f'%colore[0],colore),-.016,nome); s.m0=s.o.matrix_world.copy(); s.apri(0)
    def apri(s,k): c=v3(*s.c,0); a=(0 if s.v else math.pi/2)+(1-k)*math.pi/2; s.o.matrix_world=Matrix.Translation(c)@Matrix.Rotation(a,4,'Y')@Matrix.Translation(-c)@s.m0
