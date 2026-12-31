
for _p in ('/home/claude/corso/lezioni/A07/riprese.py','/home/claude/corso/lezioni/comuni/quadro.py','/home/claude/corso/lezioni/comuni/dpi.py'): exec(compile(open(_p).read(),_p,'exec'),globals())
C8_T=((26,66,158),(0,30,26),40,9,(0,28,34)); C8_B=((30,52,112),(4,14,36),44,8,(6,10,44)); CAS8=('cas.candeggina','cas.spray','cas.scarichi','cas.straccio','cas.carta','cas.spugna','cas.corrente','cas.blatta')
def casino8(cam=C8_T,via=(),aperte=True,mob=True,pozza=True,torcia=True):
    Z=importa('A08',togli=('asciugamano',),nomi={'fisso':'piastrelle','muro':'piastrelle','muro_sx':'piastrelle'}); luce_bagno(); spina8(Z); [Z.mostra(i,False) for i in via if i in Z.P]
    if not mob: [Z.mostra(i,False) for i in Z.P if i.split('.')[0]=='mob']
    if not pozza: Z.mostra('cas.pozza',False)
    ante8(Z,1. if aperte else 0.); torcia and torcia_luce((26,78,150),(0,24,28),46); cam_cm(*cam); return Z
def spina8(Z):
    if 'cas.corrente' not in Z.P: return
    bi,_=mat('plastica_sp',c=(.86,.86,.84),r=.42); ac,_=mat('ottone_sp',c=(.75,.62,.34),m=1.,r=.28); bpy.context.view_layer.update(); O=[]
    from scipy.interpolate import CubicSpline
    cavo=next(o for o in Z.oggetti('cas.corrente') if o.type=='MESH' and len(o.data.vertices)==2739); mc=cavo.data.materials[0]; Z.O['cas.corrente'].remove(cavo); bpy.data.objects.remove(cavo); Q=np.array([(-26.2,1.75,57.4),(-21,1.3,59.6),(-14,.5,60.5),(-9.5,.48,56),(-10.5,.48,50),(-7,.48,45.5),(-2,.6,45.5),(2.2,.95,47.5)]); q_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; Q=CubicSpline(q_,Q)(np.linspace(0,q_[-1],120)); fi=tubo([tuple(v3(*p)) for p in Q],.043,12,mc,'cas.corrente'); fi['nome']='cas.corrente'; a,b=Q[-1],Q[-1]+(Q[-1]-Q[-4]); u=(b-a)/np.linalg.norm(b-a); u[1]=0; M=Matrix.Translation(v3(*a))@Vector((u[0],-u[2],u[1])).to_track_quat('Z','X').to_matrix().to_4x4(); O.append(fi)
    c=cil('cas.corrente',[(.001,0),(.55,0),(.62,.5),(1.35,1.3),(1.62,2.2),(1.62,3.3),(1.5,3.45),(.001,3.45)],bi,48); c.matrix_world=M@Matrix.Diagonal((.62,1,1,1)); O.append(c)
    for k in (-1,0,1): q=cil('cas.corrente',[(.001,3.4),(.2,3.4),(.2,5.2),(.12,5.35),(.001,5.35)],ac,20); q.matrix_world=M@Matrix.Translation((0,.95*k*K,0)); O.append(q)
    e=Z.P['cas.corrente']
    for o in O: M=o.matrix_world.copy(); o['nome']='cas.corrente'; o.parent=e; o.matrix_parent_inverse=e.matrix_world.inverted(); o.matrix_basis=M; Z.O['cas.corrente'].append(o)
def ante8(Z,k):
    for i,s_,x in (('mob.anta_sx',-1,-31.1),('mob.anta_dx',1,31.1)): Z.muovi(i,asse=(0,1,0),ang=s_*math.radians(-108)*(1-k))
@ripresa
def a08_apri():
    Z=casino8(C8_T,aperte=False)
    def anim(f): ante8(Z,sm(fra(f,6,42)))
    return dict(n=52,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('mob.anta_sx','mob.anta_dx'),mar=.04)
@ripresa
def a08_blatta(): casino8(((40,24,92),(24,4,46),52,8,(26,1,48))); return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
@ripresa
def a08_foto():
    casino8(((8,58,176),(2,32,40),44,3.6,(4,40,132))); g=telefono3(Matrix.Translation(v3(3.5,41.5,134))@Matrix.Rotation(math.radians(-6),4,'X'),'a08_apri'); return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
@ripresa
def a08_dpi():
    banco_b(((3,36,60),(3.2,-8.6,-1.0),42,11,(3,-7,2)),False); posa_dpi(occhiali_dpi(),-15.5,-8.9,3.0,12); posa_dpi(maschera_dpi(),.5,-8.9,1.5,-10,-6)
    for x,z,g,s_,y in ((14.2,3.0,-14.,1,-8.95),(23.0,6.5,-30.,-1,-8.95)): A_,c=attrezzo('guanto9'); c.matrix_basis=W0@Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(g),4,'Y')@Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Diagonal((s_,1,1,1)); [o.__setitem__('nome','guanti') for o in A_.oggetti('a.guanto9')]
    return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def a08_generale():
    muro_q(((7,156,44),(-2.4,149.2,6),47,9,(-6,150,8)),1.35); Q=Quadro()
    def anim(f): Q.leva(0,1-sm(fra(f,8,20)))
    return dict(n=34,anim=anim,camp=10,lastra=72,mobili=[Q.L[0][3]],mar=.03)
@ripresa
def a08_multipresa():
    Z=casino8(((-14,56,136),(-27,8,50),42,8,(-38,2,52)))
    def anim(f): t=sm(fra(f,6,44)); Z.metti('cas.corrente',Matrix.Translation((-36*t,14*math.sin(math.pi*min(1,t*1.1))+0*t,24*t))@Z.MW['cas.corrente']); Z.mostra('cas.corrente',t<.985)
    return dict(n=52,anim=anim,camp=8,lastra=60,mobili=Z.oggetti('cas.corrente'),mar=.04)
@ripresa
def a08_svuota():
    Z=casino8(C8_T,('cas.corrente','cas.blatta')); O=[('cas.candeggina',(-52,6,62)),('cas.spray',(-46,6,70)),('cas.scarichi',(56,6,64)),('cas.straccio',(52,4,70)),('cas.carta',(48,6,60)),('cas.spugna',(-44,6,60))]
    def anim(f):
        for k,(i,d) in enumerate(O): t=sm(fra(f,4+k*15,24+k*15)); Z.muovi(i,su=(d[0]*t,13*math.sin(math.pi*t),d[2]*min(1,t*1.5))); Z.mostra(i,t<.985)
    return dict(n=106,anim=anim,camp=8,lastra=60,mobili=Z.oggetti(*[i for i,_ in O]),mar=.04)
@ripresa
def a08_pannello():
    Z=casino8(((22,52,128),(0,14,30),44,8,(0,9,34)),CAS8[:4]+CAS8[4:]); A_,c=attrezzo('leva')
    def anim(f):
        e=1-sm(fra(f,3,18)); a=sm(fra(f,20,40)); v=sm(fra(f,48,78)); c.matrix_basis=W0@Matrix.Translation((8+8*e,8.4+1.0*a,41.5+22*e+30*sm(fra(f,42,52))))@Matrix.Rotation(math.radians(-64+34*a),4,'X'); Z.muovi('mob.fondo',su=(0,5.5*a*(1-v)+7*math.sin(math.pi*v*.9)+3*v,70*v),asse=(1,0,0),ang=math.radians(-9)*a*(1-v)); Z.mostra('mob.fondo',v<.985); [setattr(o,'hide_render',f>52) for o in A_.oggetti('a.leva')]
    return dict(n=84,anim=anim,camp=8,lastra=60,mobili=A_.oggetti('a.leva')+Z.oggetti('mob.fondo'),mar=.04)
@ripresa
def a08_mobile():
    Z=casino8(((70,120,232),(0,32,44),40,9,(0,34,50)),CAS8+('mob.fondo',)); I=[i for i in Z.P if i.split('.')[0]=='mob' and i!='mob.fondo']; ante8(Z,0); Z.mostra('mob.fondo',False); [Z.libera(i) for i in ()]
    def anim(f): t=sm(fra(f,4,46)); Z.muovi('mob',su=(0,0,78*t))
    return dict(n=54,anim=anim,camp=8,lastra=60,mobili=Z.oggetti(*I),mar=.04)
@ripresa
def a08_asciuga():
    Z=casino8(((30,74,140),(4,8,42),44,8,(6,2,46)),CAS8,mob=False,pozza=False); w=PozzaT((6,.05,46),7,forma=(1.5,1.0,.2),alto=.30); A_,c=attrezzo('straccio')
    def anim(f): t=sm(fra(f,14,78)); q=1-sm(fra(f,2,12))+sm(fra(f,80,92)); a=t*2*math.pi*2.2; R=20*(1-t)+2; c.matrix_basis=W0@Matrix.Translation((6+1.3*R*math.cos(a)+18*q,1.2+16*q,46+.8*R*math.sin(a)+16*q))@Matrix.Rotation(a*.4,4,'Y'); w.posa(25*(1-t))
    return dict(n=96,anim=anim,camp=8,lastra=60,mobili=A_.oggetti('a.straccio')+[w.o],mar=.04)
@ripresa
def a08_goccia():
    Z=casino8(((19,60,43),(7.3,56.2,6),56,8,(8.0,57,6.5)),CAS8,mob=False,pozza=False,torcia=False); torcia_luce((-30,60,24),(7.5,56,6),30); g=goccia_mesh(); q=goccia_mesh(); p0=(8.9,59.6,6.9)
    def anim(f): u=f%34; r=.09+.19*min(1,u/26.); g.location=v3(p0[0],p0[1]-r*.8,p0[2]); g.scale=(r*K,)*3; g.hide_render=u>26; w=(u-26)/24.; y=p0[1]-.5-490*w*w; q.hide_render=not(w>=0 and y>38); q.location=v3(p0[0],y,p0[2]); q.scale=(.028,.028,.034)
    return dict(n=68,anim=anim,camp=10,lastra=60,mobili=[g,q],mar=.03)
def muffa_chiara(O):
    for o in O:
        for s in o.material_slots:
            m=s.material.copy(); s.link='OBJECT'; s.material=m
            for n in m.node_tree.nodes:
                if n.type=='VALTORGB': e=n.color_ramp.elements; e[0].color=(.10,.115,.085,1); e[-1].color=(.47,.50,.40,1)
@ripresa
def a08_muffa():
    Z=casino8(((34,60,120),(2,30,4),44,8,(2,30,1)),CAS8,mob=False,pozza=False); A_,c=attrezzo('spruzzino'); B_,s_=attrezzo('straccio'); muffa_chiara(Z.oggetti('cas.muffa')); S=Svanisce(Z.oggetti('cas.muffa')); ne=palline([tuple(v3(*p)) for p in np.random.default_rng(3).normal((0,0,0),(.9,.9,.5),(60,3))],[.10*K]*60,mat('neb8',c=(.95,.97,1.),r=.2)[0],'spruzzo8'); ne.active_material.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.35
    def anim(f):
        q=1-sm(fra(f,2,16))+sm(fra(f,50,62)); x=-10+22*sm(fra(f,18,48)); c.matrix_basis=W0@Matrix.Translation((x+16*q,32+4*math.sin(f*.2)-34*q,17+30*q)); u=(f%8)/8.; ne.hide_render=not(18<f<48 and u<.75); ne.location=v3(x,32+4*math.sin(f*.2)-2*u,16-14*u); k_=1.2+4.6*u; ne.scale=(k_,k_,k_)
        t=sm(fra(f,70,116)); e=1-sm(fra(f,60,70))+sm(fra(f,118,130)); s_.matrix_basis=W0@Matrix.Translation((2+16*math.sin(t*16),46-32*t-60*e,3.4+40*e))@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Rotation(t*3,4,'Y'); S and S.metti(1-t)
    return dict(n=134,anim=anim,camp=8,lastra=60,mobili=A_.oggetti('a.spruzzino')+B_.oggetti('a.straccio')+[ne]+Z.oggetti('cas.muffa'),mar=.04)
@ripresa
def a08_soda():
    from PIL import Image,ImageDraw,ImageFont
    banco_b(((2,17,74),(1.0,3.6,0),42,11,(-2,0,2)),False); w,_=mat('hdpe',c=(.90,.90,.88),r=.32,sss=.15); A=[]
    for z,x,y,r in ((0,.40,.27,.18),(.05,.43,.30,.2),(1.75,.43,.30,.2),(2.05,.34,.24,.2),(2.25,.17,.16,.15),(2.36,.15,.15,.14)): q=rr(x,y,r,10,8); A.append(np.c_[q,np.full(len(q),z)])
    V,F=anelli(A); b=oggetto('soda',V,F,w); V,F=tornio([(.175,2.34),(.19,2.36),(.19,2.66),(.17,2.70),(.001,2.70)],40); t=oggetto('tappo_s',V,F,mat('tappo_r',c=(.55,.03,.02),r=.35)[0])
    f_=lambda s,g=True: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if g else ''),s); im=Image.new('RGB',(900,1100),(246,244,238)); d=ImageDraw.Draw(im); d.rectangle((0,0,900,330),fill=(196,38,30)); d.text((450,120),'DISGORGANTE',font=f_(104),fill='white',anchor='mm'); d.text((450,245),'alla soda caustica',font=f_(62),fill='white',anchor='mm'); d.polygon([(450,400),(690,640),(450,880),(210,640)],fill='white',outline=(200,20,20)); d.line([(450,400),(690,640),(450,880),(210,640),(450,400)],fill=(200,20,20),width=26); d.text((450,640),'!',font=f_(300),fill=(20,20,20),anchor='mm'); d.text((450,965),'PERICOLO',font=f_(80),fill=(20,20,20),anchor='mm'); d.text((450,1045),'corrosivo',font=f_(70),fill=(20,20,20),anchor='mm'); q=TMP+'etichetta8.png'; im.save(q)
    m,n=mat('etich',r=.35); tx=n('ShaderNodeTexImage',image=bpy.data.images.load(q)); n.su('Base Color',tx.outputs[0]); l=oggetto('etic',[(-.40,-.306,.18),(.40,-.306,.18),(.40,-.306,1.62),(-.40,-.306,1.62)],[(0,1,2,3)],m,False); uv=l.data.uv_layers.new(name='UV'); [setattr(uv.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]
    for o in (b,t,l): o.location=v3(-8.5,Y_BANCO,1.0); o.rotation_euler=(0,0,.16); o['nome']='disgorgante'
    posa_dpi(occhiali_dpi(),11.,-8.9,5.0,-10); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
