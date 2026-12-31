
for _p in ('/home/claude/corso/lezioni/O01/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
@ripresa
def o04_piastrella():
    import random; Z=importa('D02',togli=('asciugamano','lavabo.acqua','lavabo.mulinello','telo')); luce_bagno(); cam_cm((30,62,150),(6,4,82),46,7,(8,1,86)); A_,c=attrezzo('chiave_rullino'); H=Vector((10.,0,84.)); g=random.Random(4)
    bi,_=mat('biscotto4',c=(.50,.22,.11),r=.95); cr,_=mat('crepa4',c=(.16,.11,.09),r=.9); sm_,_=mat('scheggia4',c=(.80,.79,.76),r=.30)
    pi,n_=mat('pia_bianca4',c=(.74,.74,.71),r=.16,coat=.4); fu,_=mat('fuga4',c=(.30,.29,.27),r=.9); scatola('piastrelle',v3(8,.12,84),(24.,24.,.02*K),fu)['nome']='piastrelle'
    for i in range(-4,5):
        for j in range(-4,5): q=scatola('piastrelle',v3(8+20*i-3,.0,84+20*j+4),(19.7*K,19.7*K,.9*K),pi,.12*K); q['nome']='piastrelle'; q.location.z=(-.12+.0)*K+.0
    R_=[1.9*(.62+.55*g.random()) for _ in range(13)]; V=[v3(H.x+r*1.25*math.cos(2*math.pi*i/13),.36,H.z+r*math.sin(2*math.pi*i/13)) for i,r in enumerate(R_)]; ch=oggetto('scheggia9',V,[tuple(range(13))],bi,False); ch['nome']='scheggia9'; C=[ch]
    for a,L in ((25,6.5),(118,5.2),(205,7.5),(292,4.6)):
        q=[(H.x+1.7*math.cos(math.radians(a)),H.z+1.5*math.sin(math.radians(a)))]; [q.append((q[-1][0]+L/5*math.cos(math.radians(a+g.uniform(-28,28))),q[-1][1]+L/5*math.sin(math.radians(a+g.uniform(-28,28))))) for _ in range(5)]; l=Linea([(x,.355,z) for x,z in q],r=.010,nome='scheggia9',m=cr); l.metti(1.); C.append(l.o)
    S=[]
    for k in range(7): s=g.uniform(.35,.8); o=oggetto('scheggia9',[Vector(p)*s*K for p in ((-.6,-.4,0),(.7,-.3,0),(.1,.7,0),(0,.05,.42))],[(0,2,1),(0,1,3),(1,2,3),(2,0,3)],sm_ if k%2 else bi,False); o['nome']='scheggia9'; a=g.uniform(0,6.28); S.append((o,math.cos(a)*g.uniform(.5,1.3),g.uniform(1.0,1.9),math.sin(a)*g.uniform(.4,1.1),g.uniform(-40,40)))
    def anim(f):
        t=max(0.,min(1.,(f-3)/11)); q=max(0.,f-14); y=.62+44*(1-t*t); th=math.radians(96-62*t) if f<14 else math.radians(34)*max(0.,1-q/7)**1.0*(1 if q<7 else 0)+math.radians(6)*max(0.,math.sin(math.pi*min(1,max(0,(q-7)/6)))); sl=sm(min(1,q/12)); y=y if f<14 else .62+1.6*math.sin(math.pi*min(1,q/6))*(q<6)
        c.matrix_basis=W0@Matrix.Translation(H+Vector((-8.5*sl,y+.33,-7.5*sl)))@Matrix.Rotation(math.radians(24+16*sl),4,'Y')@Matrix.Rotation(-th,4,'Z')
        for o in C: o.hide_render=f<14
        for o,vx,vy,vz,w in S: T=min(q,2*vy/.17); o.hide_render=f<14; o.matrix_world=Matrix.Translation(v3(H.x+vx*T,.40+max(0.,vy*T-.085*T*T),H.z+vz*T))@Matrix.Rotation(math.radians(w*T),4,'Z')@Matrix.Rotation(math.radians(w*T*.7*(vy*T-.085*T*T>.05)),4,'X')
    return dict(n=56,anim=anim,camp=10,lastra=60,mobili=A_.oggetti('a.chiave_rullino')+C+[o for o,*_ in S],mar=.04)
exec(compile(open('/home/claude/corso/lezioni/O04/nuove18.py').read(),'nuove18.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/O04/nuove27.py').read(),'nuove27.py','exec'),globals())
