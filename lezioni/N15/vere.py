
if 'Compressore9' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/officina.py').read(),'officina.py','exec'),globals())
@ripresa
def n15_vero():
    cantina(((-14,96,255),(0,42,36),50,11,(0,50,50))); C=Compressore9()
    def anim(f): C.gira(-math.radians(6.)*f); C.M.segna(round(7.2+.5*min(1,f/40.),2))
    return dict(n=30,anim=anim,camp=12,lastra=64,mobili=C.V+C.M.O[1:2],mar=.02)
@ripresa
def n15_bolle():
    cantina(((8.5,107,39),(2.4,100.5,12),50,8,(3.5,100,14))); az,_=mat('tub_a9',c=(.020,.12,.36),r=.30,coat=.5); ni,_=mat('nic9',c=(.66,.63,.57),m=1.,r=.24); y,z=100.,12.
    for a,b in ((-70,-2.2),(2.2,70)): o=lungo9(cil('tubo_a',[(1.25,0),(1.45,.05),(1.45,abs(b-a)-.05),(1.25,abs(b-a))],az,56),(a,y,z),(b,y,z)); o['nome']='tubo_a15'
    o=lungo9(cil('racc',[(1.5,-3.6),(1.9,-3.55),(1.9,3.55),(1.5,3.6)],ni,64,True),(0,y,z),(1,y,z)); o['nome']='raccordo3'
    for s_ in (-1,1): o=lungo9(cil('racc_d',[(1.5,0),(2.25,0),(2.5,.16),(2.5,1.75),(2.25,1.9),(1.62,2.2),(1.5,2.2)],ni,6,True,False),(s_*2.0,y,z),(s_*3.,y,z)); o['nome']='raccordo3'
    gr,_=mat('coll9',c=(.42,.43,.44),r=.4,m=.6)
    for x in (-17.,19.): o=lungo9(cil('collare9',[(1.46,-.9),(1.72,-.9),(1.72,.9),(1.46,.9)],gr,48,True),(x,y,z),(x+1,y,z)); o['nome']='tubo_a15'; o=lungo9(cil('stelo9',[(.001,0),(.45,0),(.45,10.3),(.001,10.3)],gr,20),(x,y,0),(x,y,10)); o['nome']='tubo_a15'
    rg=np.random.default_rng(5); S=[]
    for i in range(46):
        a=rg.uniform(.15,1.05)*math.pi; r=float(rg.uniform(.16,.52)); d=2.05+rg.uniform(-.25,.35); S.append((bolla9v(4.25+rg.uniform(-.25,.55),y+d*math.sin(a),z+d*math.cos(a)*(1 if rg.random()<.9 else -1),r),r,rg.uniform(4,15)))
    B=[(bolla9v(4.5,y+2.2,z+1.6,.1),(4.7,y+1.7,z+1.5),(.25,.95,.35),2.35,34,0),(bolla9v(4.3,y+2.,z+2.,.1),(4.0,y+1.2,z+2.1),(-.25,.55,.80),1.5,24,9),(bolla9v(4.9,y+1.4,z+2.,.1),(5.1,y+.3,z+2.2),(.55,.25,.80),1.15,19,4)]
    def anim(f):
        bpy.context.scene.cycles.transparent_max_bounces=48
        for o,r,t0 in S: k=sm(fra(f,t0,t0+5)); o.hide_render=k<.02; o.scale=(r*k+1e-3,)*3
        for o,p,d,rm,per,sf in B:
            t=(f-14+sf)%per if f>14-sf else -1; u=max(0.,min(1.,t/(per*.92))); r=rm*(.12+.88*u**.6); o.hide_render=t<0 or t>per*.92; o.scale=(r,)*3; o.location=v3(p[0]+d[0]*r,p[1]+d[1]*r,p[2]+d[2]*r)
    return dict(n=66,anim=anim,camp=14,lastra=64,mobili=[q[0] for q in S]+[q[0] for q in B],mar=.02)
