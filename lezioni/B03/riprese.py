
for _p in ('/home/claude/corso/lezioni/B02/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
def flacone3(beccuccio=True):
    r,_=mat('flac_r',c=(.60,.025,.02),r=.38,coat=.25); b,_=mat('flac_b',c=(.88,.88,.86),r=.4); w,_=mat('flac_e',c=(.90,.90,.88),r=.5); O=[cil('flacone3',[(.001,0),(.11,0),(.16,.3),(.42,2.6),(.55,2.7),(.55,3.0),(1.0,3.05),(1.05,3.15),(1.05,4.5),(.95,4.6),(.6,4.6)],b,40),cil('flacone3',[(.6,4.55),(1.55,5.3),(1.75,5.7),(1.75,11.6),(1.55,11.9),(.001,11.9)],r,48),cil('flacone3',[(1.76,6.6),(1.76,10.8)],w,48)]; t=testo12('FILETTI',.055,mat('flac_t',c=(.55,.02,.02),r=.5)[0],Matrix.Identity(4),'flacone3'); t2=testo12('ACQUA POTABILE',.026,mat('flac_t2',c=(.02,.05,.25),r=.5)[0],Matrix.Identity(4),'flacone3')
    E=gruppo_t(O,'flacone3')
    for q,z in ((t,9.4),(t2,8.0)): q.parent=E; q.matrix_basis=Matrix.Translation((0,-.178,z*K))@Matrix.Rotation(math.pi,4,'Y')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(0,4,'Z'); O.append(q)
    return O,E
@ripresa
def b03_banco():
    base1(((7,24,44),(4.2,-3.0,2),46,9,(3,-2,3))); V=Valvola_b(); V.E.matrix_world=Matrix.Translation(v3(9.5,-7.2,9))@Matrix.Rotation(.35,4,'Z'); O,E=flacone3(); E.matrix_world=Matrix.Translation(v3(17.8,2.9,4))@Matrix.Rotation(math.pi,4,'Y'); return dict(n=1,anim=lambda f:None,camp=16,lastra=76)
def panno_b():
    m,n=mat('panno8',c=(.72,.74,.76),r=.95); tc=n('ShaderNodeTexCoord'); w=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':16.0,'Detail':5.0}); b=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.6,'Distance':.03}); n.su('Normal',b.outputs[0]); a=cil('panno',[(1.12,-1.0),(1.45,-1.1),(1.55,-.2),(1.45,.6),(1.56,1.0),(1.12,1.0)],m,56,True)
    for v in a.data.vertices: q=math.atan2(v.co.y,v.co.x); k=1+.07*math.sin(q*5+1)+.04*math.sin(q*13+v.co.z*30); v.co.x*=k; v.co.y*=k
    nx,ny=16,22; V=[]
    for l in (0,1):
        for j in range(ny):
            for i in range(nx): u_,w_=i/(nx-1)-.5,j/(ny-1); V.append((-(1.36+4.6*w_)*K,(.55+.30*math.sin(u_*9+w_*3)*(.3+w_)+.12*l)*K,u_*(2.0+1.2*w_)*K))
    F=[(l*nx*ny+j*nx+i,l*nx*ny+j*nx+i+1,l*nx*ny+(j+1)*nx+i+1,l*nx*ny+(j+1)*nx+i) for l in (0,1) for j in range(ny-1) for i in range(nx-1)]; c=oggetto('panno',V,F,m); return [a,c],gruppo_t([a,c],'panno')
@ripresa
def b03_sgrassa():
    base1(((4.5,13,26),(1.2,.0,0),50,8,(.9,.4,.9))); O,E=panno_b()
    def anim(f): v=1-sm(fra(f,3,18)); u=sm(fra(f,58,74)); t=fra(min(56,max(18,f)),18,56); E.matrix_world=Matrix.Translation(v3(.9+.4*math.sin(t*9)+7*(v+u),2*(v+u),3*(v+u)))@Matrix.Rotation(-math.sin(t*13)*.9,4,'X')@Matrix.Rotation(math.pi/2,4,'Y')
    return dict(n=78,anim=anim,camp=8,lastra=52,mobili=O,mar=.03)
def liquido3(m=None,nome='liquido3'):
    m=m or mat('liq3',c=(.55,.03,.02),r=.06,coat=.8,sss=.15)[0]; n=int(5.2*60); th=np.linspace(0,5.2*2*math.pi,n); x=1.38-.1814*th/(2*math.pi); L=[(xx,(1.045+(1.4-xx)/32)*math.sin(a),(1.045+(1.4-xx)/32)*math.cos(a)) for xx,a in zip(x,th)]; q=Linea(L,.0115,m,nome,.12,n=8); q.th=th; return q
@ripresa
def b03_stendi():
    base1(((4.5,12,24),(1.4,.4,0),50,8,(.9,.5,.9))); Q=liquido3(); O,E=flacone3()
    def anim(f):
        t=fra(min(104,max(14,f)),14,104); a=t*5.2*2*math.pi; x=1.38-.1814*t*5.2; r=1.10+(1.4-x)/32; v=1-sm(fra(f,2,12))+sm(fra(f,106,120)); Q.metti(t if f>14 else 0); b=.55*math.sin(a*.5)*0+.35; y,z=r*math.cos(.55),r*math.sin(.55); E.matrix_world=W0@asse_y((x+3*v,y+.02+4*v,z+.02+6*v),(.42,.66,.62),0)@W0.inverted()
        Q.o.matrix_world=Matrix.Translation((0,0,0))
    return dict(n=124,anim=anim,camp=8,lastra=52,mobili=O+[Q.o],mar=.03)
@ripresa
def b03_mano():
    base1(B_M); Q=liquido3(); V=Valvola_b()
    def anim(f):
        if f<26: e=1-sm(fra(f,2,24)); V.posa(1.76+11*e,0,2.5*e,3*e); return
        a=2.0*fra(min(58,f),28,58) if f<58 else 2.0-.5*sm(fra(f,60,72)) if f<74 else 1.5+1.7*fra(min(104,f),76,104); a=max(0,a); V.posa(1.76-.1814*a,360*a)
    return dict(n=112,anim=anim,camp=8,lastra=52,mobili=V.oggetti+[Q.o],mar=.03)
@ripresa
def b03_orienta():
    base1(((8,20,38),(2.6,1.5,0),46,8,(2,.5,.8))); liquido3(); V=Valvola_b(); A_,c=attrezzo('chiave_rullino')
    def anim(f): g=sm(fra(f,16,36))*70-sm(fra(f,50,66))*25; v=1-sm(fra(f,2,14))+sm(fra(f,72,86)); x=AMANO-.12-.0005*g; V.posa(x,-45+g); chiave_x(c,x+.68,-70+g,(1*v,5*v,10*v))
    return dict(n=90,anim=anim,camp=8,lastra=52,mobili=V.oggetti+A_.oggetti('a.chiave_rullino'),mar=.03)
@ripresa
def b03_dentro():
    sala_sez(((.05,.80,5.7),(.05,.80,0),62,14,(.05,.8,0))); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; G,X=filetti1(P); G=G[::-1]; n=len(G); ml=bpy.data.materials.new('liq_s3'); q=N(ml); q.n.remove(q.b); e=q('ShaderNodeEmission',{'Color':(.90,.10,.06,1),'Strength':.8}); q.t.links.new(e.outputs[0],q.o.inputs[0]); C=[polig(P,g,ml,.0,'liquido3') for g in G]; ac=T('acq1',(.16,.42,.52)); W=[polig(P,[(-1.85,.30),(X+.68,.30),(X+.68,-.3),(-1.85,-.3)],ac,.05,'acqua'),polig(P,[(X,.30),(X+.68,.30),(X+.68,.705),(X,.705)],ac,.02,'acqua')]
    def anim(f): k=fra(f,4,24)*n; [setattr(o,'hide_render',bool(n-1-i>k)) for i,o in enumerate(C)]; t=sm(fra(f,30,50)); e.inputs[0].default_value=(.90-.52*t,.10-.06*t,.06-.03*t,1); [setattr(o,'hide_render',bool(f<54)) for o in W]
    return dict(n=62,anim=anim,camp=8,lastra=40,mobili=C+W,mar=.03)
@ripresa
def b03_aspetta():
    base1(((9,22,42),(4.5,-1.5,0),46,9,(5,-1,2))); liquido3(); V=Valvola_b(); V.posa(AMANO-.15,0); O_=Orologio(13.5,-.6,2,7.2,14); O,E=flacone3(); E.matrix_world=Matrix.Translation(v3(1.5,-7.4,15))@Matrix.Rotation(math.radians(70),4,'Z')@Matrix.Rotation(math.radians(90),4,'X')
    def anim(f): O_.ore(9+12*fra(min(56,max(4,f)),4,56)**1.0*1.0)
    return dict(n=60,anim=anim,camp=8,lastra=52,mobili=O_.h,mar=.03)
@ripresa
def b03_carta():
    base1(((7,16,32),(1.8,-.3,0),48,8,(1.2,0,.9))); V=Valvola_b(); V.posa(AMANO-.15,0); o,bagna_=carta1(); bagna_(-1)
    def anim(f): s=1-sm(fra(f,3,26)); a=.5*math.sin(max(0,f-28)*.14); o.location=v3(FINE+.2+8*s,-.4-3*s+.5*a,1.95+9*s); o.rotation_euler=(.12+.5*a,.05,.08); o.scale=(.36,.36,.36)
    return dict(n=54,anim=anim,camp=8,lastra=52,mobili=[o],mar=.03)
