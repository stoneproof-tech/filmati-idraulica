
for _p in ('/home/claude/corso/lezioni/B14/riprese.py','/home/claude/corso/lezioni/comuni/pompa.py'): exec(compile(open(_p).read(),_p,'exec'),globals())
Q15=(-64.,31.6,55.)
C15_T=((-6,118,300),(-14,70,8),37,11,(-10,70,4)); C15_O=((-43,40,103),(-55.5,31.4,55),52,8,(-60,31,56)); C15_P=((-26,50,126),(-55,24.5,46),46,9,(-64,30,54))
def scena15(cam,bar=0.,tappi=True): cantiere(cam); O,A=tubi15(); P=Pompa15(); P.q.metti(bar); return O,A,P
@ripresa
def b15_impianto(): scena15(C15_T); return dict(n=1,anim=lambda f:None,camp=18,lastra=92)
@ripresa
def b15_tappi():
    _,A,P=scena15(((66,150,62),(48.5,140,3),46,8,(48,142,4))); a=A['doccia']
    def anim(f): e=1-sm(fra(f,3,24)); k=sum(sm(fra(f,b,b+12)) for b in (26,42,58))/3; a.tappo(k,(3*e,1*e,16*e))
    return dict(n=76,anim=anim,camp=8,lastra=52,mobili=a.tappi,mar=.03)
@ripresa
def b15_sfiata():
    _,A,P=scena15(((63,147,50),(48.6,139.5,3.5),48,8,(48,142,5))); a=A['doccia']; w,n=mat('spr15',c=(.95,.98,1.),r=.10); n.b.inputs['Alpha'].default_value=.62; n.b.inputs['IOR'].default_value=1.333; rg=np.random.default_rng(5); N_=1500; T0=np.sort(np.r_[rg.uniform(18,60,520),rg.uniform(60,96,N_-520)]); G=[(rg.uniform(0,2*math.pi),rg.uniform(45,150),rg.uniform(.022,.075),rg.uniform(6,40)) for _ in range(N_)]; bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=8,v_segments=6,radius=1.); U=np.array([v.co[:] for v in bm.verts]); F_=[tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); k=len(U); me=bpy.data.meshes.new('acqua'); me.from_pydata(np.zeros((N_*k,3)).tolist(),[],[tuple(j+i*k for j in f) for i in range(N_) for f in F_]); me.materials.append(w); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new('acqua',me); bpy.context.scene.collection.objects.link(o); o['nome']='acqua'
    la,m=mat('velo15',c=(.80,.90,.95),r=.03); m.b.inputs['Alpha'].default_value=.34; m.b.inputs['IOR'].default_value=1.6; rv=np.random.default_rng(3); vl=lofta([sezione([(1.0+(.10+.03*math.sin(j*.9)+.03*rv.uniform())*math.exp(-(t/(.62+.10*math.sin(j*.5)))**2)*(1 if abs(t)<1.5 else 0),t) for t in np.linspace(-1.5,1.5,24)],48,140.6-j*.32,ZP) for j in range(40)],la,'acqua'); orl=cil('acqua',[(1.75,2.30),(2.05,2.42),(1.95,2.62),(1.5,2.66)],la,40,True); orl.matrix_world=a.F; orl['nome']='acqua'
    def anim(f):
        a.tappo(1-.10*sm(fra(f,8,18))+.10*sm(fra(f,104,114))); V=np.zeros((N_,k,3))
        for i,(t,(g,v,d,z)) in enumerate(zip(T0,G)):
            aria=t<60; ok=(math.sin(t*1.3)>-.2) if aria else True; u=(f-t)/24.; vv=v*(1.0 if aria else .28); x=48+1.9*math.cos(g)+vv*math.cos(g)*u; y=142+1.9*math.sin(g)+vv*math.sin(g)*u-490*u*u; zz=ZP+2.5+z*max(0,u)*(1 if aria else .4)
            if not(ok and 0<=u<.42): V[i]=(0,0,-50); continue
            s_=d*K*(1. if aria else 1.5); dr=Vector((vv*math.cos(g),-z*.5,vv*math.sin(g)-980*u)); q=min(9.,1+dr.length/28); R=dr.to_track_quat('Z','Y').to_matrix(); V[i]=(U*np.array([s_,s_,s_*q]))@np.array(R).T+np.array(v3(x,y,max(.3,zz)))
        me.vertices.foreach_set('co',V.reshape(-1)); me.update(); vl.hide_render=orl.hide_render=not(54<f<112)
    return dict(n=120,anim=anim,camp=8,lastra=52,mobili=[o,vl,orl]+a.tappi,mar=.04)
def colpi15(P,f,T,b0,b1): k=0; n_=0; [None for _ in ()]; v=sum(sm(fra(f,t,t+9)) for t in T)/len(T); g=sum(sm(fra(f,t,t+9))-sm(fra(f,t+9,t+16)) for t in T); P.leva(g); return b0+(b1-b0)*v
@ripresa
def b15_pompa():
    _,A,P=scena15(C15_P); T=(8,26,44,62,80,98)
    def anim(f): P.q.metti(colpi15(P,f,T,2.0,11.0))
    return dict(n=118,anim=anim,camp=8,lastra=52,mobili=P.leva_o+[P.stelo,P.q.l],mar=.03)
@ripresa
def b15_rubinetto():
    _,A,P=scena15(((-34,40,98),(-58.5,24.5,53),50,8,(-58,22,54)),11.)
    def anim(f): P.rubinetto(1-sm(fra(f,12,34)))
    return dict(n=44,anim=anim,camp=8,lastra=52,mobili=P.rub,mar=.03)
def sezione(L,x,y,z): return [v3(x+r*math.sin(t),y,z+r*math.cos(t)) for r,t in L]
def lofta(S,m,nome): k=len(S[0]); o=oggetto(nome,[p for q in S for p in q],[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(len(S)-1) for j in range(k-1)],m); o['nome']=nome; return o
def oro15(x=-49.,y=31.6,z=55.,r=6.6): return Orologio(x,y,z,r,2.)
@ripresa
def b15_mezzora():
    _,A,P=scena15(C15_O,11.); P.rubinetto(0.); O=oro15()
    def anim(f): t=sm(fra(f,8,54)); O.ore(9+.5*t); P.q.metti(11-.7*t+.7*sm(fra(f,66,84)))
    return dict(n=94,anim=anim,camp=8,lastra=52,mobili=O.h+[P.q.l],mar=.03)
@ripresa
def b15_dueore():
    _,A,P=scena15(C15_O,11.); P.rubinetto(0.); O=oro15()
    def anim(f): t=sm(fra(f,8,60)); O.ore(9.5+2*t); P.q.metti(11-.1*t)
    return dict(n=70,anim=anim,camp=8,lastra=52,mobili=O.h+[P.q.l],mar=.03)
@ripresa
def b15_scende():
    _,A,P=scena15(C15_O,11.); P.rubinetto(0.); O=oro15()
    def anim(f): t=sm(fra(f,8,60)); O.ore(9.5+.34*t); P.q.metti(11-3.0*t)
    return dict(n=70,anim=anim,camp=8,lastra=52,mobili=O.h+[P.q.l],mar=.03)
@ripresa
def b15_carta():
    _,A,P=scena15(((24,52,56),(6.5,38,3),46,8,(6,38,4)),9.); o,bagna_=carta1()
    def anim(f): s=1-sm(fra(f,3,26)); o.location=v3(6+1.2+9*s,Y0_-1.5-2*s,4.4+13*s); o.rotation_euler=(-.10,.05+.12*math.sin(f*.4)*(1-s),.08); o.scale=(.62,.62,.62); bagna_(-1. if f<30 else -.05+.52*sm(fra(f,30,72)))
    return dict(n=80,anim=anim,camp=8,lastra=52,mobili=[o],mar=.04)
@ripresa
def b15_scarica():
    _,A,P=scena15(((-34,42,104),(-60,27,53),46,8,(-60,28,54)),9.); P.rubinetto(0.)
    def anim(f): P.rubinetto(sm(fra(f,10,30))); P.q.metti(9*(1-sm(fra(f,22,48))))
    return dict(n=58,anim=anim,camp=8,lastra=52,mobili=P.rub+[P.q.l],mar=.03)
def foglio15(p='/tmp/foglio15.png'):
    import cairocffi as ca
    W,H=1000,1414; s=ca.ImageSurface(ca.FORMAT_ARGB32,W,H); c=ca.Context(s); c.set_source_rgb(.965,.96,.94); c.paint(); c.set_source_rgb(.08,.08,.09); f=lambda t,x,y,h,b=False,col=(.08,.08,.09),fam='DejaVu Sans': (c.set_source_rgb(*col),c.select_font_face(fam,ca.FONT_SLANT_NORMAL,ca.FONT_WEIGHT_BOLD if b else ca.FONT_WEIGHT_NORMAL),c.set_font_size(h),c.move_to(x,y),c.show_text(t))
    f('PROVA DI PRESSIONE',90,150,62,True); f('impianto acqua fredda e calda',90,205,34); bl=(.02,.05,.38); fm='Comic Relief'
    for i,(a,b) in enumerate((('Data','24 dicembre'),('Casa','via Roma 12'),('Inizio','ore 9:30     11,0 bar'),('Fine','ore 11:30    10,9 bar'),('Calo','0,1 bar  (massimo 0,2)'),('Esito','SUPERATA'),('Foto','sì, all’inizio e alla fine'),('Firma',''))):
        y=350+i*122; f(a,90,y,40,True); c.set_source_rgb(.6,.6,.6); c.set_line_width(3); c.move_to(290,y+16); c.line_to(910,y+16); c.stroke(); f(b,310,y,54,True,bl,fm)
    c.set_source_rgb(*bl); c.set_line_width(6); y=350+7*122; c.move_to(320,y); [c.curve_to(320+k*62+18,y-70+(k%2)*34,320+k*62+40,y+24,320+k*62+62,y-14+(k%3)*8) for k in range(7)]; c.stroke(); s.write_to_png(p); return p
@ripresa
def b15_foglio():
    banco_b(((.8,17,23),(.8,-8.9,3.3),45,10,(0,-8.8,3.5)),False); im=bpy.data.images.load(foglio15()); m=bpy.data.materials.new('foglio15'); q=N(m); t=q('ShaderNodeTexImage'); t.image=im; q.su('Base Color',t.outputs[0]); q.b.inputs['Roughness'].default_value=.75; w,h=14.0,19.8; V=[v3(x*w,-8.93+.02*math.sin(x*5+y*3),3.0-y*h) for y in (-.5,-.25,0,.25,.5) for x in (-.5,-.25,0,.25,.5)]; F=[(j*5+i,j*5+i+1,(j+1)*5+i+1,(j+1)*5+i) for j in range(4) for i in range(4)]; me=bpy.data.meshes.new('foglio15'); me.from_pydata(V,[],F); u=me.uv_layers.new(); [setattr(u.data[l.index],'uv',((l.vertex_index%5)/4,(l.vertex_index//5)/4)) for l in me.loops]; me.materials.append(m); o=bpy.data.objects.new('foglio15',me); bpy.context.scene.collection.objects.link(o); o['nome']='foglio15'; [setattr(p,'use_smooth',True) for p in me.polygons]; o.rotation_euler=(0,0,.06); A_,c=attrezzo('pennarello'); c.matrix_basis=W0@Matrix.Translation((8.6,-8.4,9.5))@Matrix.Rotation(math.radians(-20),4,'Y')@Matrix.Rotation(math.radians(-90),4,'X'); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def b15_aria():
    sala_sez(((0,0,17.5),(0,0,0),52,11,(0,0,0)),(.62,.60,.57)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; pa=T('mul15',(.93,.93,.91)); bo=T('bor15',(.30,.32,.34)); aq=T('acq1',(.16,.42,.52)); ro=T('fre9',(.80,.10,.05)); XF=5.3; Q={}
    for y0 in (1.55,-1.55):
        for s_ in (1,-1): polig(P,[(-3.6,y0+s_*.72),(XF+.3,y0+s_*.72),(XF+.3,y0+s_*1.02),(-3.6,y0+s_*1.02)],pa,0.,'tubo15'); [polig(P,[(-3.6,y0+s_*r),(XF+.3,y0+s_*r),(XF+.3,y0+s_*(r+.035)),(-3.6,y0+s_*(r+.035))],bo,-.004,'tubo15') for r in (.70,1.0)]
        polig(P,[(XF,y0-.72),(XF+.3,y0-.72),(XF+.3,y0+.72),(XF,y0+.72)],T('tap15',(.70,.08,.05)),-.006,'tappo15'); polig(P,[(-3.8,y0-.72),(XF,y0-.72),(XF,y0+.72),(-3.8,y0+.72)],aq,.03,'acqua'); q=Quadrante15((-4.35,y0,.4),1.12,'lancetta_a' if y0>0 else 'manometro15'); q.metti(11); Q[y0]=q
    ch=T('ari15',(.93,.95,.96)); y0=1.55; B=[polig(P,[(XF-.02-L*t,y0+.70-1.02*(L/4.4)**.35*math.sqrt(max(0,1-t**2.6))*.62) for t in np.linspace(0,1,26)]+[(XF-.02,y0+.70)],ch,.01,'bolla15') for L in np.linspace(4.4,1.9,16)]
    def anim(f): t=sm(fra(f,10,44)); j=int(round(t*15)); [setattr(o,'hide_render',i!=j) for i,o in enumerate(B)]; Q[1.55].metti(11-2.6*t)
    return dict(n=54,anim=anim,camp=8,lastra=44,mobili=B+[Q[1.55].l],mar=.03)
