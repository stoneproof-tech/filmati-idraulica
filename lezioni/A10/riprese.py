
for _p in ('/home/claude/corso/lezioni/A08/riprese.py','/home/claude/corso/lezioni/comuni/borsa.py','/home/claude/corso/lezioni/comuni/furgone.py'): exec(compile(open(_p).read(),_p,'exec'),globals())
C10=((16,86,92),(0,12.8,0),54,11,(0,18,2))
def stanza10(cam=C10): banco_b(cam,False,luce=1.25); [setattr(o,'location',o.location+Vector((0,0,0))) for o in ()]
@ripresa
def a10_disordine(): stanza10(); borsa(y=-9,divisori=False); rinfusa(-9); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def a10_ordine(): stanza10(); borsa(y=-9); ordinata(-9); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def a10_dietro(): stanza10(((-8,58,46),(-6,13,-7),46,10,(-6,16,-8))); borsa(y=-9); ordinata(-9); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def a10_davanti(): stanza10(((1,63,49),(.2,14.5,-1),43,10,(1,14,2))); borsa(y=-9); ordinata(-9); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def a10_prende():
    stanza10(((14,78,84),(-6,18,-2),42,10,(-8,20,-8))); borsa(y=-9); O=ordinata(-9); K_=[o for o in O if o.get('nome')=='chiave_rullino']; r=K_[0]
    while r.parent: r=r.parent
    b=r.matrix_basis.copy()
    def anim(f):
        t=sm(fra(f,6,30)); u=sm(fra(f,26,46)); w=sm(fra(f,64,82)); [setattr(o,'hide_render',bool(w>.985)) for o in K_ if o.type=='MESH']
        r.matrix_basis=W0@Matrix.Translation((9*u+62*w,27*t-3*u-16*w,36*u+8*w))@Matrix.Translation((-8,17.5,-8.6))@Matrix.Rotation(math.radians(-28)*u,4,'Z')@Matrix.Translation((8,-17.5,8.6))@W0.inverted()@b
    return dict(n=86,anim=anim,camp=8,lastra=64,mobili=K_,mar=.04)
@ripresa
def a10_cerca():
    stanza10(); borsa(y=-9,divisori=False); O=rinfusa(-9); G={}
    for o in O:
        r=o
        while r.parent: r=r.parent
        G.setdefault(r.name,(r,r.matrix_basis.copy() if r.type=='EMPTY' else r.matrix_world.copy(),[]))[2].append(o)
    rg=np.random.default_rng(8); D=[(rg.uniform(-1,1),rg.uniform(.4,1.4),rg.uniform(-1,1),rg.uniform(0,6),rg.uniform(-.10,.10)) for _ in G]
    def anim(f):
        for (r,b,_),(dx,dy,dz,ph,ro) in zip(G.values(),D): k=max(0,math.sin(f*.22+ph))*sm(fra(f,4,16))*(1-sm(fra(f,66,82))); M=Matrix.Translation(v3(1.3*dx*k,1.6*dy*k,1.2*dz*k)); (setattr(r,'matrix_basis',M@b) if r.type=='EMPTY' else setattr(r,'matrix_world',M@b))
    return dict(n=86,anim=anim,camp=8,lastra=64,mobili=O,mar=.05)
@ripresa
def a10_furgone_no(): furgone(); carico_disordinato(); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def a10_furgone_si(): furgone(); carico_ordinato(); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def a10_frenata():
    furgone(); O=carico_disordinato(); G={}
    for o in O:
        if o.get('nome')=='scaffale': continue
        r=o
        while r.parent: r=r.parent
        G.setdefault(r.name,(r,r.matrix_world.copy(),[]))[2].append(o)
    rg=np.random.default_rng(4); D=[(rg.uniform(.5,1.),rg.uniform(-.5,.5),rg.uniform(-.4,.4)) for _ in G]
    def anim(f):
        t=sm(fra(f,8,30)); 
        for (r,b,_),(q,a,c) in zip(G.values(),D): z=b.translation.y/K; lim=max(0,232-z); d=min(lim,120*q*t); R=Matrix.Translation(b.translation)@Matrix.Rotation(a*t,4,'X')@Matrix.Rotation(c*t,4,'Y')@Matrix.Translation(-b.translation); r.matrix_world=Matrix.Translation((0,d*K,10*K*math.sin(math.pi*t)*q))@R@b
    return dict(n=44,anim=anim,camp=8,lastra=64,mobili=[o for _,_,L in G.values() for o in L],mar=.05)
def grumo9(nome,c,s,m,seme=3,giro=0.):
    n,k=72,40; rg=np.random.default_rng(seme); W=[(rg.uniform(1.2,3.6,3),rg.uniform(0,6.28),rg.uniform(.05,.13)) for _ in range(9)]; V=[]; F=[]
    for j in range(k+1):
        b=-math.pi/2+math.pi*j/k
        for i in range(n): a=2*math.pi*i/n; d=np.array((math.cos(b)*math.cos(a),math.sin(b),math.cos(b)*math.sin(a))); r=1+sum(h*math.sin(d@w+f) for w,f,h in W); V.append(tuple(v3(*(d*r*np.array(s)))))
    F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k) for i in range(n)]; o=oggetto(nome,V,F,m); [setattr(p,'use_smooth',True) for p in o.data.polygons]; o.matrix_world=Matrix.Translation(v3(*c))@Matrix.Rotation(math.radians(giro),4,'Z'); o['nome']=nome; return o
LAMA10=dict(p=(1.5,14.2,5.2),giro=152.,su=7.)
@ripresa
def a10_lama():
    stanza10(((5,80,42),(1.6,11.5,1.4),53,11,(1,13,3))); borsa(y=-9,divisori=False); O=rinfusa(-9); [setattr(o,'hide_render',True) for o in O if o.get('nome') in ('cutter','pasta7','flessibili')]
    v_,_=mat('vaso_p',c=(.03,.22,.08),r=.35,coat=.3); w_,_=mat('vaso_b',c=(.86,.86,.84),r=.4); B=Matrix.Translation(v3(14.2,12.2,-1.2))@Matrix.Rotation(math.radians(-52),4,'Z')@Matrix.Rotation(math.radians(72),4,'X'); Q=[cil('pasta7',[(.001,0),(2.6,0),(2.7,.15),(2.7,3.9),(2.55,4.0),(2.45,3.9),(2.45,2.9),(.001,2.7)],v_,64),cil('pasta7',[(2.72,.6),(2.72,2.9)],w_,64)]
    for q in Q: q.matrix_world=B; q['nome']='pasta7'
    t_=testo12('PASTA',.095,v_,B@Matrix.Translation((0,-.274,.17))@Matrix.Rotation(math.pi/2,4,'X'),'pasta7'); pv=pasta_v10(); grumo9('pasta7',(11.0,11.8,1.2),(1.9,1.6,1.9),pv,5); grumo9('pasta7',(9.8,11.0,2.3),(2.6,.95,1.9),pv,3,18.); grumo9('pasta7',(8.0,10.55,3.0),(2.7,.55,1.4),pv,8,24.); grumo9('pasta7',(6.2,10.4,3.5),(1.5,.38,.7),pv,11,10.)
    A_,c=attrezzo('cutter'); C_=A_.oggetti('a.cutter'); L_=[o for o in C_ if o.type=='MESH' and len(o.data.vertices) and min(v.co.y for v in o.data.vertices)<1.2 and max(v.co.y for v in o.data.vertices)<5.]; B_=[(o,o.matrix_basis.copy()) for o in L_]; [o.__setitem__('nome','cutter') for o in C_]; print('LAMA',len(L_),len(C_))
    def anim(f):
        d=2.75*sm(fra(f,6,26)); u=sm(fra(f,36,62)); x,y,z=LAMA10['p']; c.matrix_basis=W0@Matrix.Translation((x+34*u,y+16*u,z+10*u))@Matrix.Rotation(math.radians(LAMA10['giro']),4,'Y')@Matrix.Rotation(math.radians(LAMA10['su']*(1-u)),4,'Z')@Matrix(((0,1,0,0),(1,0,0,0),(0,0,-1,0),(0,0,0,1)))
        for o,b in B_: o.matrix_basis=Matrix.Translation((0,d,0))@b
    return dict(n=66,anim=anim,camp=8,lastra=76,mobili=C_,mar=.04)
def pasta_v10():
    m,n=mat('pasta10',c=(.105,.215,.06),r=.30,coat=.35,sss=.12); o=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':o.outputs['Object'],'Scale':9.0,'Detail':4.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.55,'Distance':.04}); n.su('Normal',b.outputs[0]); return m
@ripresa
def a10_pulisce():
    exec(compile(open('/home/claude/corso/lezioni/comuni/tavolo.py').read(),'tavolo.py','exec'),globals()); tavolo_vero(((5,38,34),(0,1.0,-.6),46,12,(0,1,0)),tazza=False); A_,c=attrezzo('chiave_rullino'); B_,p=attrezzo('panno'); c.matrix_basis=W0@eval(__import__('os').environ.get('PCH','Matrix.Translation((10,1.1,1.))@Matrix.Rotation(math.radians(6),4,"Y")')); bpy.context.view_layer.update(); O=A_.oggetti('a.chiave_rullino'); T=bvh_mondo(O); rg=np.random.default_rng(4); m=[mat('grasso10%d'%i,c=q,r=.35,coat=.4)[0] for i,q in enumerate(((.045,.035,.022),(.42,.38,.27),(.02,.018,.014)))]; R_=[]; from mathutils import Vector as V_
    for i in range(700):
        x,z=rg.uniform(-17,18),rg.uniform(-6,7); h=T.ray_cast(v3(x,30,z),V_((0,0,-1)),50)[0]
        if h is None or len(R_)>120: continue
        o=goccia_mesh('sporco11'); o.data.materials.clear(); o.data.materials.append(m[i%3]); s=rg.uniform(.06,.34); o.location=h; o.scale=(s*K,s*K*rg.uniform(.6,1.5),s*K*.22); o.rotation_euler=(0,0,rg.uniform(0,3)); o['nome']='sporco11'; R_.append((x,o))
    def anim(f):
        t=fra(min(80,max(12,f)),12,80); x=-19+39*t; v=1-sm(fra(f,1,12))+sm(fra(f,82,94)); p.matrix_basis=W0@Matrix.Translation((x+1.6*math.sin(f*1.1)*(1-v)+8*v,2.7+12*v,.8+8*v))@Matrix.Rotation(math.radians(10*math.sin(f*.5)),4,'Y')@Matrix.Scale(.62,4); [setattr(o,'hide_render',x0<x-1.5 and f>12) for x0,o in R_]
    return dict(n=98,anim=anim,camp=8,lastra=60,mobili=B_.oggetti('a.panno')+[o for _,o in R_],mar=.03)
@ripresa
def a10_lista():
    exec(compile(open('/home/claude/corso/lezioni/O01/vere.py').read(),'O01/vere.py','exec'),globals())
    def fine(d,W,y): [(d.ellipse((1.9*W,(yy+.35)*W,2.4*W,(yy+.85)*W),fill=(84,90,98)),d.line((3.2*W,(yy+1.25)*W,19.2*W,(yy+1.25)*W),fill=(170,176,182),width=2)) for yy in (5.9,7.9,9.9)]
    return su_foglio(70,C_DOC,'Da comprare',(),gesti=[W_(6,24,3.4,5.75,'Guarnizioni da mezzo pollice',1.0),W_(30,44,3.4,7.75,'Teflon, 2 rotoli',1.0),W_(48,62,3.4,9.75,'Pasta sigillante',1.0)],fine=fine,giu=12.)
exec(compile(open('/home/claude/corso/lezioni/A10/nuove18.py').read(),'nuove18.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/A10/nuove27.py').read(),'nuove27.py','exec'),globals())
