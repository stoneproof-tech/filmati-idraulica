

if 'chiave_regola' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/chiave_regola.py').read(),'chiave_regola.py','exec'),globals())
if 'fila_attrezzi' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/fila.py').read(),'fila.py','exec'),globals())
chiave_regola('m05_chiave')
# ---------- la grana del guanto resta attaccata alla pelle: se no, quando la mano si muove, le scorre sopra (è il pezzo di mano_sb, per le mani Man10)
def grana5n(m):
    H=m.H; H.piega_braccio=None; H.scrivi({},np.diag([H.k,H.k,H.k,1.])); me=H.mo.data; V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); at=me.attributes.get('riposo5') or me.attributes.new('riposo5','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',V)
    for q in me.materials:
        t=q.node_tree; n=t.nodes.new('ShaderNodeAttribute'); n.attribute_name='riposo5'
        for l in [l for l in t.links if l.from_node.type=='NEW_GEOMETRY' and l.from_socket.name=='Position']: x=l.to_socket; t.links.remove(l); t.links.new(n.outputs['Vector'],x)
    return m
# ---------- le tre cose per gli imprevisti: la bottiglia dell'aceto, lo straccio, il filo di ferro con l'uncino
def etichetta5n(nome,r,y0,y1,a0,a1,disegna,chi,h=640):
    from PIL import Image,ImageDraw
    w=int(h*r*math.radians(a1-a0)/(y1-y0)); I=Image.new('RGB',(w,h),(246,244,236)); disegna(ImageDraw.Draw(I),w,h); A=np.ones((h,w,4),np.float32); A[...,:3]=np.asarray(I,np.float32)[::-1]/255.; im=bpy.data.images.new(nome,w,h); im.colorspace_settings.name='sRGB'; im.pixels.foreach_set(A.ravel()); im.update()
    m,n=mat(nome,c=(.9,.9,.86),r=.5); t=n('ShaderNodeTexImage',{'Vector':n('ShaderNodeTexCoord').outputs['UV']}); t.image=im; n.su('Base Color',t.outputs[0]); q=41; V=[]; U=[]
    for y,v in ((y0,0.),(y1,1.)):
        for i in range(q): a=math.radians(a0+(a1-a0)*i/(q-1)); V.append(tuple(v3(r*math.cos(a),y,-r*math.sin(a)))); U.append((i/(q-1),v))
    o=oggetto(nome,V,[(i,i+1,q+i+1,q+i) for i in range(q-1)],m); uv=o.data.uv_layers.new(name='UVMap'); J=np.empty(len(o.data.loops),np.int32); o.data.loops.foreach_get('vertex_index',J); uv.data.foreach_set('uv',np.array(U,np.float32)[J].ravel()); o['nome']=chi; return o
def aceto5n(tappo=True):
    ve,n=mat('aceto_v5n',c=(.86,.87,.74),r=.10,spec=.6); n.su('Transmission Weight',.45); ta=mat('aceto_t5n',c=(.05,.26,.12),r=.40)[0]
    O=[torn_s('aceto',[(0,0),(2.75,0),(3.05,.12),(3.20,.45),(3.20,12.4),(3.05,13.6),(2.55,15.1),(1.85,16.7),(1.45,18.0),(1.32,19.2),(1.32,20.2),(0,20.2)],ve)]; O+=[torn_s('aceto',[(0,20.0),(1.50,20.0),(1.55,20.15),(1.55,21.75),(1.42,21.95),(0,21.95)],ta)] if tappo else []
    def scrivi(d,w,h):
        from PIL import ImageFont
        f=lambda k: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',int(h*k)); d.rectangle((0,0,w,h*.13),fill=(24,92,48)); d.rectangle((0,h*.87,w,h),fill=(24,92,48))
        for t,k,y,c in (('ACETO',.24,.37,(24,92,48)),('BIANCO',.18,.65,(40,44,42))): F=f(k); d.text((w/2,h*y),t,font=F,fill=c,anchor='mm')
    return O+[etichetta5n('aceto_e5n',3.225,3.0,10.6,198,342,scrivi,'aceto')]
def filo5n():
    fe=mat('ferro_g5n',c=(.30,.29,.27),m=1.,r=.42)[0]; tubo_s([(0,47,0),(0,1.2,0),(.5,-1.6,0),(2.4,-2.3,0),(4.2,-1.3,0),(4.7,1.6,0)],.24,.1,fe,'filo_ferro',1.6,16,cavo=False)
# ---------- gli attrezzi e i pezzi nuovi, in fila: il pezzo numero k (da 0) si alza da 12k a 12k+12, e a 12k+6 sta fermo in alto
fila_attrezzi('m05_attrezzi',['chiave_rullino','pinza_becchi',('cacciavite_taglio',None,dict(scala=.74)),'calibro','torcia','guanti',('secchio',None,dict(scala=.60)),'carta',('aceto',lambda: aceto5n() and None,dict(dritto=True,gira=0)),('straccio',None,dict(scala=.80)),('filo_ferro',filo5n,dict(lato='z',gira=90))])
def _nuovo18(fa):
    def f(): fa(bpy.data.materials.get('gomma_v9') or mat('gomma_v9',c=(.035,.033,.032),r=.55)[0])
    return f
def copiglia18(m):
    G=[(-.082,-2.35),(-.082,.30)]+[(.22*math.cos(q),.64+.22*math.sin(q)) for q in np.linspace(math.radians(247),math.radians(-67),22)]+[(.082,.30),(.082,-2.05)]; lungo5('copiglia5',G,.078,0,mat('acc_v9',c=(.60,.61,.62),m=1.,r=.24)[0],14,0.)
PEZZI18=[('guarn9n',_nuovo18(lambda m: torn_s('guarn9n',[(0,0),(.95,0),(.995,.05),(.995,.55),(.95,.60),(0,.60)],m,n=96)),dict(lato='y',gira=0)),
 ('copiglia5',_nuovo18(copiglia18),dict(lato='z',gira=0)),
 ('guarnizione_parete',_nuovo18(lambda m: torn_s('guarnizione_parete',[(1.07,0),(1.86,0),(1.90,.04),(1.90,.21),(1.86,.25),(1.07,.25)],m,n=96)),dict(lato='y',gira=0)),
 ('guarn_flex5',_nuovo18(lambda m: torn_s('guarn_flex5',[(.46,0),(.90,0),(.93,.03),(.93,.17),(.90,.20),(.46,.20)],m,n=72)),dict(lato='y',gira=0)),
 ('retina5',lambda: retina5n(),dict(dritto=True,gira=0))]
# ---------- la fascetta: un anello di metallo, la scatoletta con la vite, e la testa della vite che gira. Il pezzo sta in piedi, con il fondo della retina nell'origine
def fascetta5n(ang,fa):
    a=math.radians(ang); u=Vector((math.sin(a),math.cos(a),0)); r=Vector((math.cos(a),-math.sin(a),0)); z=Vector((0,0,1)); c=r*(3.16*K)+z*(1.8*K); M=Matrix((u,-r,z)).transposed().to_4x4(); nero=mat('taglio_v5n',c=(.02,.02,.02),r=.8)[0]
    O=[cil('fasc5',[(2.64,1.3),(2.74,1.3),(2.74,2.3),(2.64,2.3)],fa,72,True)]; b=scatola('vite5',(0,0,0),(.140,.090,.118),fa,.018); b.matrix_world=Matrix.Translation(c)@M; O.append(b); e=bpy.data.objects.new('vite_c5n',None); bpy.context.scene.collection.objects.link(e); Q=Matrix((r,u.cross(r),u)).transposed().to_4x4()
    g=cil('vite5',[(.001,-.95),(.27,-.95),(.27,.95),(.001,.95)],fa,24); t=cil('vite5',[(.001,.72),(.42,.72),(.42,1.12),(.36,1.20),(.001,1.20)],fa,6,liscio=False); s=scatola('vite5',(0,0,1.165*K),(.70*K,.12*K,.10*K),nero,0); T=[g,t,s]; [setattr(o,'parent',e) for o in T]; gira=lambda q: setattr(e,'matrix_basis',Matrix.Translation(c)@Q@Matrix.Rotation(-math.radians(q),4,'Z')); gira(0.); O+=[e]+T; [o.__setitem__('nome','retina5') for o in O if o.type=='MESH']
    return O,gira,np.array([c.x,c.z,-c.y])/K+np.array([u.x,u.z,-u.y])*1.13,np.array([u.x,u.z,-u.y])
def retina5n():
    re5=mat('rete5n',c=(.66,.67,.68),m=1.,r=.30)[0]; fa=mat('fasc5n',c=(.60,.61,.62),m=1.,r=.28)[0]; o=rete_tubo5(2.62,3.2,re5); o['nome']='retina5'; fascetta5n(112.,fa)
fila_attrezzi('m05_pezzi',PEZZI18,dove='tavolo',aria=1.7)
def _vicino18(f,k):
    def m05_pezzi(): d=f(); bpy.context.scene.camera.data.lens*=k; return d
    return m05_pezzi
ripresa(_vicino18(R['m05_pezzi'],1.03))
# ---------- tre dita, una sopra l'altra, fra l'acqua e il buco del troppopieno: ripresa ferma, vista da dentro
@ripresa
def m05_dita():
    y=80.4; S=Serb5(((-30,112,96),(50,86.2,44.5),74,16,(51,84,42)),coperchio=False,chiuso=True); S.livello(y); S.flusso(0,0,0); S.v.braccio(S.v.su_acqua(y)); M=_spazio_chiave(); H=M['Man10']('left')
    H.posa(np.array([10,4,6,3,0,4,6,3,-10,4,6,3,-10,78,88,50,-10,10,0,20,20],float),M['palmo_a'](H,(0,-.10,-1),(1,0,0),np.array([51.05,83.4,48.])),np.array([40.,118.,90.])); return dict(n=1,anim=lambda f: None,camp=14,lastra=64)
# ---------- due fermi immagine, dalla stessa parte di m05_dado2
def _senza_mani5n(f0):
    d=m05_dado2(); d['anim'](f0); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.get('nome') in ('mano','chiave_rullino')]; return d
def calcare5n(o,k=.52,nome='calcare5n'):
    m,n=mat(nome,r=.75); g=n('ShaderNodeTexCoord').outputs['Object']; t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':9.,'Detail':8.,'Roughness':.72}); q=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=q.color_ramp.elements; e[0].position=k-.10; e[0].color=(.42,.31,.15,1); e[1].position=k+.03; e[1].color=(.83,.82,.77,1); n.su('Base Color',q.outputs[0]); u=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':k-.10,'From Max':k+.03,'To Min':1.,'To Max':0.}); n.su('Metallic',u.outputs[0]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.9,'Distance':.05}); n.su('Normal',b.outputs[0]); o.data=o.data.copy(); o.data.materials.clear(); o.data.materials.append(m); return m
def crosta5n(x0,x1,r0,r1,m,seme=4,nome='dado_carico'):
    rg=np.random.default_rng(seme); a=np.arange(80)*2*np.pi/80; V=[]; q=9; h=rg.normal(0,1,(q,9)); h=cv2.resize(np.c_[h,h[:,:1]].astype(np.float32),(81,q),interpolation=cv2.INTER_CUBIC)[:,:80]
    for i in range(q): u=i/(q-1); r=r0+(r1-r0)*math.sin(math.pi*min(1,.15+.85*u))**.7*(.55+.30*np.clip(h[i]+.3*np.cos(a+math.pi),-1,1.6)); V.append(np.c_[np.full(80,x0+(x1-x0)*u),YV5+np.sin(a)*r,40+np.cos(a)*r])
    V=np.concatenate(V); o=oggetto('crosta5n',[tuple(v3(*p)) for p in V],[(i*80+j,i*80+(j+1)%80,(i+1)*80+(j+1)%80,(i+1)*80+j) for i in range(q-1) for j in range(80)],m); o['nome']=nome; return o
def panno5n(x0,x1,R,m,nome='straccio',seme=6):
    rg=np.random.default_rng(seme); n,k=210,26; f=lambda a,b: cv2.resize(rg.normal(0,1,(a,b)).astype(np.float32),(k,n),interpolation=cv2.INTER_CUBIC); L1,GI,L2=3.0,2*math.pi*1.42,4.6; u=np.linspace(0,1,n); T=L1+GI*R+L2; s_=u*T; P=np.zeros((n,k,3)); w=np.linspace(0,1,k); pi_=f(16,5); on=f(40,4)
    for i in range(n):
        if s_[i]<L1: a=0.; giu=L1-s_[i]; z,y=R+.10,-giu
        elif s_[i]<L1+GI*R: a=(s_[i]-L1)/R; giu=0.; q=R+.15*a/(2*math.pi)*1.5; z,y=q*math.cos(a),q*math.sin(a)
        else: a=GI; giu=s_[i]-L1-GI*R; q=R+.15*1.42*1.5; z,y=q*math.cos(a)-.35*giu*math.sin(a)*0-.10*giu,q*math.sin(a)-giu*.98
        dv=1. if giu==0 else 1.+.10*giu; ap=1.15*math.exp(-((math.atan2(math.sin(a+.25),math.cos(a+.25)))/.75)**2) if giu==0 else .55
        xs=x0+(x1-ap-x0)*w; c=(xs-xs.mean())/dv+xs.mean(); ru=.085*pi_[i]*(1 if giu==0 else 1.6)+.035*on[i]+.05*np.abs(np.sin(c*4.2+a*1.3+pi_[i]*1.2)); cz,cy=(math.cos(a),math.sin(a)) if giu==0 else (1.,0.); P[i]=np.c_[c,YV5+y+ru*cy,40+z+ru*cz]
    o=oggetto('panno5n',[tuple(v3(*p)) for p in P.reshape(-1,3)],[(i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1) for i in range(n-1) for j in range(k-1)],m); o['nome']=nome; q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.016; q.offset=1.; q=o.modifiers.new('l','SUBSURF'); q.levels=q.render_levels=1; return o
def bagnato5n():
    m,n=mat('straccio5n',c=(.40,.42,.43),r=.42,spec=.5); g=n('ShaderNodeTexCoord').outputs['Object']; t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':3.2,'Detail':4.}); c=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=c.color_ramp.elements; e[0].position=.35; e[0].color=(.27,.29,.31,1); e[1].position=.68; e[1].color=(.50,.52,.53,1); n.su('Base Color',c.outputs[0]); v=n('ShaderNodeTexNoise',{'Vector':g,'Scale':70.,'Detail':2.}); b=n('ShaderNodeBump',{'Height':v.outputs[0],'Strength':.35,'Distance':.006}); n.su('Normal',b.outputs[0]); return m
@ripresa
def m05_aceto():
    _senza_mani5n(0.); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.get('nome') in ('flessibile5','dado_flex5','guarn_flex5')]; cam_cm((-75,107,87),(-60.2,95.2,42),50,13,(-58,95,42)); da=next(o for o in bpy.data.objects if o.get('nome')=='dado_carico' and o.type=='MESH' and not o.hide_render); m=calcare5n(da); crosta5n(-56.35,-55.02,1.30,2.15,m); crosta5n(-58.95,-58.3,.95,1.22,m,9)
    panno5n(-58.85,-55.70,1.72,bagnato5n()); B=np.array([-70.6,87.6,34.]); O=aceto5n(); [setattr(o,'matrix_world',Matrix.Translation(v3(*B))@Matrix.Rotation(math.radians(-10),4,'Z')@Matrix.Scale(.80,4)) for o in O]
    N5=_spazio_chiave(); H=N5['Man10']('left'); g,T=H.pugno(B+np.array([0,14.6,0]),(0,1,0),(-.40,0,-.92),1.40,u0=.5); H.posa(g,T,np.array([-106.,112.,26.])); return dict(n=1,anim=lambda f: None,camp=16,lastra=72)
@ripresa
def m05_crepa():
    S=Serb5(((-88,102,70),(-55,96.2,41.6),74,14,(-55,94,40)),coperchio=False,chiuso=True); [bpy.data.objects.remove(o) for o in S.v.C+S.v.B+[S.v.dado]+S.fl.O]; S.livello(64.); S.flusso(0,0,0); [setattr(o,'hide_render',True) for o in (S.g1,S.g2)]; area('luce_cr',v3(-120,150,120),v3(-55,94,40),(5,5),700,(1,.98,.95))
    X=-55.02; cr=mat('crepa5n',c=(.006,.010,.008),r=.9)[0]; L_=[]
    for nm,c_,al in (('segno_r5n',(.24,.38,.31),.30),('sbianca5n',(.30,.46,.38),.34)): m_,n_=mat(nm,c=c_,r=.75); n_.su('Alpha',al); L_.append(m_)
    seg,ch=L_; V,F=tornio([(1.5*K,0),(.001*K,0)],40); bu=oggetto('buio5n',V,F,mat('buio5n',c=(.004,.006,.005),r=1.)[0]); bu.matrix_world=Matrix.Translation(v3(-53.3,YV5,40))@Matrix.Rotation(math.pi/2,4,'Y'); bu['nome']='serbatoio9'
    def nastro(P,W_,x,m,nome): P=np.array(P,float); t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; q=np.c_[-t[:,1],t[:,0]]; A=P+q*np.array(W_)[:,None]; B=P-q*np.array(W_)[:,None]; V=[tuple(v3(x,a[1],a[0])) for a in A]+[tuple(v3(x,a[1],a[0])) for a in B]; k=len(P); o=oggetto(nome,V,[(i,i+1,k+i+1,k+i) for i in range(k-1)],m,False); o['nome']='crepa5'; return o
    a=np.arange(72)*2*np.pi/72; V=[tuple(v3(X+.008,YV5+q*math.sin(t),40+q*math.cos(t))) for q in (1.20,1.78) for t in a]; o=oggetto('segno_r5n',V,[(i,(i+1)%72,72+(i+1)%72,72+i) for i in range(72)],seg,False); o['nome']='serbatoio9'
    for seme,ang,L,w in ((3,58.,7.6,.075),(8,232.,2.6,.045)):
        rg=np.random.default_rng(seme); n=26; g=math.radians(ang); P=[(40+1.16*math.cos(g),YV5+1.16*math.sin(g))]; k=g
        for i in range(n): k=k*.72+(g+rg.normal(0,.55))*.28; P.append((P[-1][0]+L/n*math.cos(k),P[-1][1]+L/n*math.sin(k)))
        u=np.linspace(0,1,n+1); W_=w*(1-u)**.65*(1+.35*np.sin(u*37))+.012; nastro(P,W_*2.6+.05,X-.004,ch,'sbianca5n'); nastro(P,W_,X-.012,cr,'crepa5n')
    return dict(n=1,anim=lambda f: None,camp=16,lastra=72)
# ---------- la levetta della pompa, con il dito. Gli stessi fotogrammi di prima: 0 accesa, 27 spenta. All'indietro si riaccende
_POMPA5N=dict(g=[5.4, 24.4, 32.3, 13.7, 0.7, 74.0, 82.8, 45.9, -0.0, 77.5, 85.0, 47.6, -0.0, 80.0, 84.5, 47.6, 22.0, 34.0, 6.0, 34.0, 34.0],T=[[0.0779, 0.2912, 0.9535, 13.4336], [0.2684, -0.9272, 0.2612, 143.6259], [0.9602, 0.2356, -0.1504, 12.7727], [0.0, 0.0, 0.0, 1.0]],go=[34.0, 118.0, 40.0])
_CART5N=dict(g=[-1.2, 16.6, 52.6, 8.1, 10.5, 27.0, 62.5, 34.7, 16.0, 47.9, 46.3, 55.0, -8.1, 67.5, 38.7, 20.9, 23.6, 29.9, 45.0, 16.0, 42.9],T=[[-0.0243, 0.7226, 0.6908, 11.1241], [0.4124, -0.6222, 0.6654, 139.3948], [0.9107, 0.3011, -0.2828, 11.8381], [0.0, 0.0, 0.0, 1.0]],go=[44.0, 120.0, 36.0])
_NASTRO5N=dict(g=[8.1, 12.0, 0.0, 0.0, 16.0, -12.0, 63.9, 0.0, 1.2, 86.9, 58.5, 26.2, -5.7, 80.3, 60.6, 29.1, 20.0, 14.0, 6.0, 14.0, 14.0],T=[[-0.0075, 0.621, 0.7838, 13.5553], [0.4419, -0.7011, 0.5597, 139.1484], [0.897, 0.3505, -0.2691, 9.9583], [0.0, 0.0, 0.0, 1.0]],go=[44.0, 118.0, 38.0])
def cartello5n():
    if 'Figura' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/tavolo.py').read(),'tavolo.py','exec'),globals())
    X0_,X1_,Y0_,Y1_,ZP=-1.5,11.5,139.7,146.1,6.70; nx,ny=14,14; xs,ys=np.linspace(X0_,X1_,nx),np.linspace(Y1_,Y0_,ny); XY=np.array([(x,y) for y in ys for x in xs]); I=np.arange(nx*ny).reshape(ny,nx)
    im=Image.new('RGB',(1300,640),(250,250,247)); d=ImageDraw.Draw(im); d.rounded_rectangle((16,16,1284,624),22,outline=(190,22,16),width=12)
    for y,t,h,c in ((222,'NON ACCENDERE',170,(190,22,16)),(446,'LAVORI IN CORSO',132,(22,22,24))):
        while d.textlength(t,font=car('uib',h))>1180: h-=2
        d.text((650,y),t,font=car('uib',h),fill=c,anchor='mm')
    Fg=Figura('cart5n',1300,640); Fg.metti(im,'c'); m,n=mat('cart5n',r=.62,sss=.05); t=Fg.nodo(n('ShaderNodeTexImage',extension='EXTEND')); n.su('Base Color',t.outputs[0]); o=oggetto('cartello_q',[(0,0,0)]*(nx*ny),np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4).tolist(),m); u=o.data.uv_layers.new(name='UV'); q=np.empty(len(o.data.loops),int); o.data.loops.foreach_get('vertex_index',q); UV=np.c_[(XY[:,0]-X0_)/(X1_-X0_),(XY[:,1]-Y0_)/(Y1_-Y0_)]; u.data.foreach_set('uv',UV[q].ravel()); w=o.modifiers.new('s','SOLIDIFY'); w.thickness=.0025; w.offset=0.
    nm=mat('nastro5n',c=(.66,.57,.38),r=.72,sss=.05)[0]; na=oggetto('cartello_q',[(0,0,0)]*(12*2),[(i,i+1,12+i+1,12+i)[::-1] for i in range(11)],nm); XN=np.array([(x,y) for y in (145.2,147.0) for x in np.linspace(-.2,10.2,12)]); w=na.modifiers.new('s','SOLIDIFY'); w.thickness=.0025; w.offset=0.; [z.__setitem__('nome','cartello_q') for z in (o,na)]
    def posa(d,L):
        for ob,Q,su in ((o,XY,.03),(na,XN,.055)): z=ZP+su+L*np.clip((Y1_-Q[:,1])/(Y1_-Y0_),0,1)**1.5; ob.data.vertices.foreach_set('co',(np.c_[Q[:,0]+d[0],-(z+d[2]),Q[:,1]+d[1]]*K).astype(np.float32).ravel()); ob.data.update()
    return [o,na],posa,im
@ripresa
def m05_pompa():
    muro_q(((13,154,48),(.4,147.4,6),45,9,(0,148,7)),1.35); Q=Quadro(nomi=('GENERALE','SCALE','CITOFONO','CANCELLO','POMPA')); N5=_spazio_chiave(); H=grana5n(N5['Man10']('right')); g0,T0,go=np.array(_POMPA5N['g'],float),np.array(_POMPA5N['T'],float),np.array(_POMPA5N['go'],float); CA,foglio,im_=cartello5n(); PB,PN=[tuple(np.array(q[k],float) for k in ('g','T','go')) for q in (_CART5N,_NASTRO5N)]; apri=N5['APRE10']; giu5=np.array([.8,-2.6,.3])
    def punta(k): a=math.radians(76*k-38); return np.array([0,1.24*math.sin(a)+.10*math.cos(a),1.24*math.cos(a)-.10*math.sin(a)])
    def sp(P,d,ap=0.): T=P[1].copy(); T[:3,3]+=d; g=P[0].copy(); g[16:]+=apri[16:]*ap; return g,T,P[2]+np.array(d)*.8
    def anim(f):
        i=f/1.25; k=1-sm(fra(f,8,20)); Q.leva(4,k); via=bool(i<27.4); [setattr(o,'hide_render',via) for o in CA]
        if i<27:
            v=1-sm(fra(f,.6,7.6))+sm(fra(f,20.5,32.5)); T=T0.copy(); d=punta(k)-punta(.5)+np.array([8.5,-17.,7.])*v; T[:3,3]+=d; g=g0.copy(); g[1:4]-=np.array([10,8,4])*min(1.,v*4); H.posa(g,T,go+d*np.array([.8,.8,.8])); [setattr(o,'hide_render',bool(v>.985)) for o in H.O]; return
        q=lambda a,b: sm(min(1.,max(0.,(i-a)/(b-a)))); d=np.array([26.,-25.,15.])*(1-q(27.4,34.6))+np.array([0,0,2.6])*(1-q(33.4,36.)); foglio(d,2.7*(1-q(38.,40.4)))
        A=sp(PB,d); C=sp(PB,giu5,1.); N0=sp(PN,np.array([-3.2,0,0]))
        if i<36.2: g,T,e=A
        elif i<38.4: k_=q(36.2,38.4); g,T,e=[a*(1-k_)+b*k_ for a,b in zip(A,C)]
        elif i<41.6: g,T,e=N5['passa10']((i-38.4)/3.2,C,N0,arco=(0,.4,2.2),apre=.25)
        else: g,T,e=sp(PN,np.array([-3.2+8.4*q(41.6,46.2),0,0])+np.array([20.,-23.,15.])*q(46.6,51.6))
        H.posa(g,T,e); [setattr(o,'hide_render',bool(i<27.6 or i>51.4)) for o in H.O]
    return dict(n=67,anim=anim,camp=10,lastra=72,mobili=[Q.L[4][3]]+H.O+CA,mar=.03,fuori_no=('mano','inter_pompa'),scritta_bozza=dict(o=CA[0],img=lambda f: im_))
# ---------- la retina in fondo al troppopieno, con le mani: la sinistra la porta su, la destra stringe la vite. Gli stessi fotogrammi di prima (3-60) e lo stesso quadro di m05_retina2, che viene subito dopo
_RET5N=dict(g=[2.2, 15.9, 22.5, 15.3, -6.5, 12.6, 48.5, 33.2, -2.9, 46.0, 59.8, 34.4, -3.8, 52.0, 61.6, 34.6, 5.7, -10.1, 2.4, 55.0, -9.1],T=[[-0.0416, -0.1954, 0.9799, 0.7363], [0.9966, -0.0779, 0.0268, -1.5389], [0.0711, 0.9776, 0.1979, 7.0526], [0.0, 0.0, 0.0, 1.0]],go=[-12.0, 1.0, 46.0])
@ripresa
def m05_retina():
    S=Serb5(C5RT_SB); S.livello(YC5); S.flusso(0,0,0); S.v.braccio(S.v.su_acqua(YC5)); area('luce_sc',v3(150,150,165),v3(66,12,42),(6,5),1150,(1,.97,.92)); re5=mat('rete5',c=(.66,.67,.68),m=1.,r=.30)[0]; fa=mat('fasc5',c=(.60,.61,.62),m=1.,r=.28)[0]; scarico_sb(S,0.); M=_spazio_chiave()
    O=[rete_tubo5(2.62,3.2,re5)]; F,gira,pv,u=fascetta5n(131.,fa); O+=F; e=bpy.data.objects.new('rete_c',None); bpy.context.scene.collection.objects.link(e); [setattr(o,'parent',e) for o in O if o.parent is None]; [o.__setitem__('nome','retina5') for o in O if o.type=='MESH']; O=[o for o in O if o.type=='MESH']
    A_,c=attrezzo('cacciavite_taglio'); OC=A_.oggetti('a.cacciavite_taglio'); L=grana5n(M['Man10']('left')); D=grana5n(M['Man10']('right')); gL,TL,goL=np.array(_RET5N['g'],float),np.array(_RET5N['T'],float),np.array(_RET5N['go'],float); q0=np.array([74,13.4,40.]); sc=1.; rot=lambda a,g: np.array(Matrix.Rotation(math.radians(g),3,Vector(a)))
    x=np.cross(u,[0,1.,0]); x/=np.linalg.norm(x); RC=np.c_[x,u,np.cross(x,u)]; pv=pv+q0; vp=np.array([.62,.60,-.50]); vp-=u*(vp@u); vp/=np.linalg.norm(vp); hc=pv+u*15.*sc; _pr=json.load(open('/home/claude/corso/lezioni/F01/prese18.json'))['cacciavite']; gD=np.array(_pr[0],float); TB=np.linalg.inv(np.array([[1,0,0,58.],[0,1,0,72.],[0,0,1,5.72],[0,0,0,1]]))@np.array(_pr[1],float); apri=M['APRE10']
    def BC(fi): a=math.radians(fi); e1=x*math.cos(a)+np.cross(u,x)*math.sin(a); B=np.eye(4); B[:3,:3]=np.c_[e1,np.cross(u,e1),u]; B[:3,3]=pv; return B
    CI=[(35,40.5),(43.5,49),(52,57.5)]; TIENE=lambda f: 1-max([sm(fra(f,b,b+1.2))*(1-sm(fra(f,b+2.6,b+3.4))) for _,b in CI[:2]]+[0.])
    def anim(f):
        w=1-sm(fra(f,3.75,15)); su=1-sm(fra(f,9,22)); q=q0+np.array([1.6*w,-3.5*su,4.6*w]); e.matrix_world=Matrix.Translation(v3(*q)); giu=sm(fra(f,60.5,65)); v=sm(fra(f,63,74)); d=np.array([0,-2.7,0])*giu+np.array([-.68,.04,.73])*64*v; T=TL.copy(); T[:3,3]+=q+d; L.posa(gL+apri*.9*sm(fra(f,59,62.5)),T,goL+q+d); [setattr(o,'hide_render',bool(v>.97)) for o in L.O]
        k=sum(sm(fra(f,a,b)) for a,b in CI); h=95*(k-sum(sm(fra(f,b+.8,b+3.2)) for _,b in CI[:2])); gira(95*k); v=1-sm(fra(f,23,33))+sm(fra(f,58.5,69)); d=u*(5.*min(1.,v*5))+np.array([.86,.16,.42])*62*v; fi=float(os.environ.get('H0RT','190'))+47.5-h; T=BC(fi)@TB; T[:3,3]+=d; D.posa(gD+apri*.45*(1-TIENE(f)),T,np.array(eval(os.environ.get('GORT','(124.,20.,82.)')))+d); via=bool(v>.97); [setattr(o,'hide_render',via) for o in D.O+OC]
        Q_=np.eye(4); Q_[:3,:3]=rot(-u,95*k)@RC; Q_[:3,3]=pv+d; c.matrix_basis=W0@Matrix(Q_)@Matrix.Scale(sc,4)
    return dict(n=76,anim=anim,camp=10,lastra=60,mobili=O+OC+L.O+D.O,mar=.03,fuori_no=('mano','cacciavite_taglio'))
# ---------- due foto (27/12, dopo la terza prova): i tre rubinetti insieme, e il serbatoio da fuori quando il lavoro è finito
@ripresa
def m05_rubinetti():
    S=Serb5(((-6,205,285),(-14,52,38),44,16,(-10,70,45)),coperchio=False,chiuso=True); leva_rub_sb(S,0.); scarico_sb(S,0.); S.livello(YC5); S.flusso(0,0,0); S.v.braccio(S.v.su_acqua(YC5)); [setattr(o,'hide_render',True) for o in (S.g1,S.g2)]; return dict(n=1,anim=lambda f: None,camp=14,lastra=64)
def retina_su5n(p=.36,r=.043):
    re5=mat('rete5v',c=(.86,.87,.88),m=1.,r=.42)[0]; fa=mat('fasc5',c=(.60,.61,.62),m=1.,r=.28)[0]; F,g,_,_=fascetta5n(131.,fa); g(285.); O=[rete_tubo5(2.62,3.2,re5,p,r)]+F; e=bpy.data.objects.new('rete_c',None); bpy.context.scene.collection.objects.link(e); [setattr(o,'parent',e) for o in O if o.parent is None]; [o.__setitem__('nome','retina5') for o in O if o.type=='MESH']; e.matrix_world=Matrix.Translation(v3(74,13.2,40)); return O
def vero5n(): S=Serb5(((122,54,158),(62,30,38),36,16,(74,18,42)),intero=True); S.livello(YC5); S.v.braccio(S.v.su_acqua(YC5)); S.flusso(0,0,0); leva_rub_sb(S,1.); scarico_sb(S,0.); retina_su5n(); [setattr(o,'hide_render',True) for o in (S.g1,S.g2)]; area('luce_sc',v3(150,150,165),v3(70,12,38),(6,5),1150,(1,.97,.92)); return S
@ripresa
def m05_vero():
    vero5n(); return dict(n=1,anim=lambda f: None,camp=14,lastra=64)
# ---------- «asciuga per terra»: lo stesso posto e la stessa telecamera di m05_vero. La mano porta via la chiazza con lo straccio, in tre passate; alla fine è uguale a m05_vero
def stoffa5n(lx,lz,strati,sp,m,seme=3,ns=26):
    P=[]; r=sp*.5; rg=np.random.default_rng(seme)
    for k in range(strati):
        y=sp*.5+k*sp; d=lz/2-r-rg.uniform(0,.35); q=np.linspace(-d,d,14); P+=[(z,y) for z in (q if k%2==0 else q[::-1])]
        if k<strati-1: t=1 if k%2==0 else -1; P+=[(t*(d+r*math.sin(a)),y+r-r*math.cos(a)) for a in np.linspace(0,math.pi,7)[1:-1]]
    P=np.array(P); X=np.linspace(-lx/2,lx/2,ns); G=np.stack([np.broadcast_to(X,(len(P),ns)),np.repeat(P[:,1:],ns,1),np.repeat(P[:,:1],ns,1)],-1).copy(); G[...,1]+=.10*sp*np.sin(X*.55+seme)[None]*(P[:,1:]/(sp*strati)); G[...,0]+=.18*np.sin(P[:,1]*5.)[:,None]*np.sign(X)[None]*(np.abs(X)>lx*.45); I=np.arange(len(P)*ns).reshape(len(P),ns)
    o=oggetto('straccio',[tuple(v3(*p)) for p in G.reshape(-1,3)],np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4).tolist(),m); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=sp*.86*K; q.offset=0.; o['nome']='straccio'; return o
def cotone5n(c=(.085,.18,.31)):
    m,n=mat('cotone5n',c=c,r=.96,sss=.04); g=n('ShaderNodeTexCoord').outputs['Object']; t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':26.,'Detail':5.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.75,'Distance':.02}); n.su('Normal',b.outputs[0]); h=n('ShaderNodeHueSaturation',{'Color':(*c,1),'Value':1.}); q=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.3,'From Max':.7,'To Min':.72,'To Max':1.22}); n.t.links.new(q.outputs[0],h.inputs['Value']); n.su('Base Color',h.outputs[0]); return m
PASSA5N=((6.,75.,11.5),(14.5,103.,11.5),(16.5,104.5,22.8),(24.5,79.,22.8),(26.8,94.5,36.6),(33.5,106.5,36.6))
def straccio_dove5n(i):
    P=PASSA5N; a,b=next(((a,b) for a,b in zip(P,P[1:]) if a[0]<=i<=b[0]),(P[0],P[0]) if i<P[0][0] else (P[-1],P[-1])); u=0. if a is b else (i-a[0])/(b[0]-a[0]); e=.45*u+.55*sm(u) if abs(a[2]-b[2])<.1 else sm(u); return a[1]+(b[1]-a[1])*e,a[2]+(b[2]-a[2])*e,(.5*math.sin(math.pi*u) if abs(a[2]-b[2])>.1 else 0.)
@ripresa
def m05_asciuga():
    vero5n(); rg=np.random.default_rng(12); xs,zs=np.arange(63.3,115.5,.7),np.arange(3.,46.,.7); X,Z=np.meshgrid(xs,zs); I=np.arange(X.size).reshape(X.shape); GO=[(74.5,12.,6.2),(84.,13.5,8.4),(94.5,14.5,8.),(96.,24.,8.6),(92.5,33.,6.4),(104.,18.5,5.4),(101.,30.5,4.4)]+[(68.6,9.,1.5),(110.,22.,1.5),(107.5,28.5,1.2),(88.,24.5,2.),(104.5,37.,1.4),(98.,41.,1.1),(111.,13.,1.1)]
    fz=sum((1. if r>3 else 1.5)*np.exp(-((X-a)**2+(Z-b)**2)/(r*r)) for a,b,r in GO); M=np.clip((fz-.52)/.16,0,1); M=M*M*(3-2*M); M[(X<84.)&(Z>30.)]=0.; M[(Z<5.)|(X<66.)]=0.
    BG=oggetto('acqua',[(0,0,0)]*X.size,np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4).tolist(),None); BG['nome']='acqua'; BG.data.attributes.new('umido','FLOAT','POINT'); m,n=mat('chiazza5n',c=(.30,.36,.40)); L_=n.t.links; at=n('ShaderNodeAttribute',attribute_name='umido').outputs['Fac']; w=n('ShaderNodeLayerWeight',{0:.50}); rf=n('ShaderNodeMapRange',{'Value':w.outputs['Facing'],'From Min':.30,'From Max':.95,'To Min':.04,'To Max':.62}); bu=n('ShaderNodeBsdfTransparent',{0:(.40,.40,.39,1)}); lu=n('ShaderNodeBsdfGlossy',{0:(1,1,1,1),1:.035}); x1=n('ShaderNodeMixShader',{0:rf.outputs[0]}); L_.new(bu.outputs[0],x1.inputs[1]); L_.new(lu.outputs[0],x1.inputs[2]); x2=n('ShaderNodeMixShader',{0:at}); L_.new(n('ShaderNodeBsdfTransparent').outputs[0],x2.inputs[1]); L_.new(x1.outputs[0],x2.inputs[2]); L_.new(x2.outputs[0],n.o.inputs[0])
    BG.data.materials.append(m); BG.data.polygons.foreach_set('use_smooth',[True]*len(BG.data.polygons))
    X_,Z_,M_=X.ravel(),Z.ravel(),M.ravel(); tw=np.full(X.size,33.4); bo=rg.normal(0,.35,X.size); fatto=np.zeros(X.size,bool)
    for t in np.arange(6,33.5,.06): x,z,a=straccio_dove5n(t); k=(~fatto)&(np.abs(X_-x)<9.9+bo)&(np.abs(Z_-z)<7.4+bo)&(a<.2); tw[k]=t; fatto|=k
    M_=M_*fatto
    ST=stoffa5n(20.,15.,4,.42,cotone5n()); H=mano_sb('right'); ch,qh=fascia_sb(H,2500.)
    def anim(f):
        i=f/1.25; u=M_*(1-np.clip((i-tw)/.7,0,1)); BG.data.attributes['umido'].data.foreach_set('value',u.astype(np.float32)); BG.data.vertices.foreach_set('co',(np.c_[X_,-Z_,np.where(u>.01,.02+.12*u,-.4)]*K).astype(np.float32).ravel()); BG.data.update()
        x,z,su_=straccio_dove5n(i); ve=(1-min(1.,max(0.,(i-1)/5.)))**2; vi=sm((i-34.)/5.); d=Vector((36,34,66))*ve+Vector((40,34,70))*vi; ST.matrix_world=Matrix.Translation(v3(x+d.x,.03+su_+d.y,z+d.z))@Matrix.Rotation(math.radians(5*math.sin(i*.5)-6),4,'Z'); via=bool(i<1.02 or i>38.9); ST.hide_render=via
        metti_l_sb(H,qh,ch,(x+1.4+d.x,1.80+su_+d.y,z+1.6+d.z),(-.46,0,-.89),(0,-1,0),(.44,.46,.77),70.); H.mo.hide_render=via
    return dict(n=52,anim=anim,camp=10,lastra=64,mobili=[BG,ST]+H.O,mar=.03,fuori_no=('mano','straccio'),ombra=(.05,.05,.06,.03))
# ---------- il secchio sotto il tubo flessibile: la mano lo porta per il manico, lo appoggia, e il manico cade da solo
def manico5n(se,k):
    for q in se.children: q.matrix_parent_inverse=Matrix.Identity(4); q.matrix_basis=Matrix.Translation((0,0,2.48))@Matrix.Rotation(math.radians(-110*k),4,'X')@Matrix.Translation((0,0,-2.48))
@ripresa
def m05_secchio():
    S=Serb5(((-146,108,262),(-72,49,46),37,11,(-76,40,50)),coperchio=False,chiuso=True); S.livello(64.); S.flusso(0,0,0); S.v.braccio(S.v.su_acqua(64.)); se=secchio('#26282b'); [setattr(o,'hide_render',True) for o in (S.g1,S.g2)]; N5=_spazio_chiave(); H=grana5n(N5['Man10']('right',90.)); B=np.array([-78.,0.,61.]); g,T0=H.pugno(np.array([0,39.,0]),(-1,0,0),(0,.60,-.80),.80,u0=.7); g[16:21]=[19,20,5,39,44]; go=np.array([12.,78.,24.]); apri=N5['APRE10']
    def anim(f):
        i=f/1.25; q=lambda a,b: sm(min(1.,max(0.,(i-a)/(b-a)))); d=np.array([-92.,30.,44.])*(1-q(.8,8.6))+np.array([0,13.,0])*(1-q(6.4,11.2)); c=B+d; dond=.10*math.sin((i-1)*.9)*(1-q(7.,11.)); se.matrix_world=Matrix.Translation(v3(*c))@Matrix.Translation((0,0,3.9))@Matrix.Rotation(dond,4,'Y')@Matrix.Translation((0,0,-3.9)); u=min(1.,max(0.,(i-15.2)/3.6)); manico5n(se,1-u*u); via=bool(i<.9); [setattr(o,'hide_render',via) for o in [se]+list(se.children)]
        v=q(15.6,23.); w=np.array([5.,58.,40.])*v+np.array([0,.9,-1.6])*q(13.4,15.4); T=T0.copy(); T[:3,3]+=c+w; H.posa(g+apri*.95*q(12.6,14.8),T,go+c+w*.9); H.mo.hide_render=bool(via or v>.985)
    return dict(n=32,anim=anim,camp=10,lastra=60,mobili=[se]+list(se.children)+H.O,mar=.03,fuori_no=('mano','secchio'),ombra=(.05,.05,.06,.03))
# ---------- la palla su e giù, prima di stringere il dado: il tubo flessibile è ancora staccato, e pende dove l'ha lasciato m05_dado2
def appeso5n(S):
    [bpy.data.objects.remove(o) for o in S.fl.O]; D=S.D; y=YV5; c0=Capo6(D); c1=Capo6(D,c0); e0=Vector((-86.7,y+7,40)); c1.posa(verso_x5((-86.82,y+7,40),(-1,0,0))); d1=Vector((-.12,-.36,.925)).normalized(); q1=Vector((-70.8,80.0,46.)); tp=Vector((XV5+PT5,y,40)); cd=Corda5(e0-Vector((.6,0,0)),(1,0,0),28.8)
    for s in (0,.25,.5,.75,1.): d=Vector((1,0,0)).lerp(d1,s).normalized(); X_=cd.passo(tp.lerp(q1,s)+Vector((1.4,-.8,1.))*math.sin(math.pi*s)-d*2.1,d)
    flessibile_t([(0,0,0),(1,0,0),(2,0,0)],.71,'flessibile5',q=150).posa(X_); c0.posa(verso_x5(tuple(q1),tuple(d1)))
@ripresa
def m05_muovi():
    S=Serb5(eval(_evm('CAM5MU','((-17,122,154),(-40.5,87,40),48,13,(-38,90,41))')),coperchio=False,chiuso=True); becco_sb(S); appeso5n(S); y=85.6; S.livello(y); S.flusso(0,0,0); a0=S.v.su_acqua(y); a7=S.v.su_acqua(74.); H=ManoPallaSB(S.v,'left')
    def anim(f):
        i=f/1.25; q=lambda a,b: sm(min(1.,max(0.,(i-a)/(b-a)))); a=a0+(-.66-a0)*q(15,26)+(.06+.66)*q(27.5,43.5)+(a0-.06)*q(46,51.5); v=1-q(2.6,11.6)+q(53.,60.4); ap=1-q(11.,14.4)+q(51.6,54.4); u=(a-a7)/(.06-a7); S.v.braccio(a); h=math.radians(-8+22*u); G=lambda w: tuple(Matrix.Rotation(math.radians(22*u),3,'Z')@Vector(w)); H.posa(a,(math.cos(h),math.sin(h),.10),G((-.15,-1,-.12)),G((.34,.66,.67)),Vector((.30,.86,.42))*(112*v)+Vector((3.6*ap,-.6*ap,0)),ap)
    return dict(n=77,anim=anim,camp=10,lastra=56,mobili=S.v.B+H.O,mar=.03,fuori_no=('mano','palla_gall9','braccio9'))
# ---------- il calibro, con le mani: la sinistra tiene la valvola sul palmo, la destra tiene il calibro e spinge il cursore con il pollice. Gli stessi fotogrammi di prima (0 fermo, 44 chiuso). La valvola sta dieci centimetri sopra il tavolo, come quando la tieni in mano
_MIS5N=dict(g=[-16.0, 49.2, 60.6, 30.9, -16.0, 69.2, 50.7, 20.0, -4.2, 58.0, 55.4, 29.0, -4.9, 60.0, 57.5, 30.9, 16.7, 14.4, 27.1, 14.3, 25.4],T=[[0.6079, 0.5496, -0.573, 7.6044], [-0.7288, 0.0999, -0.6774, -1.5292], [-0.315, 0.8294, 0.4613, 11.4298], [0.0, 0.0, 0.0, 1.0]],go=[28.0, -3.0, 34.0])
@ripresa
def m05_misura():
    SU=10.; tavolo5(((3.4,24.5+SU,19.4),(3.4,1.7+SU,2.2),40,13,(2.5,2+SU,0))); D=mats5(); P=pezzi5v(D,LB5,punta=PT5,film=True); via5(P,'parete','rondella','dado','dado_tubo','gomma_tubo','tubo','acqua'); T0,g=posa_t5(); G=Matrix.Rotation(math.pi,4,'Z')@T0; G=tra5(-1.2,0,0)@G; G=Matrix.Translation(v3(0,SU,0))@G; [mette5(o,G) for o in P.values()]
    C_=Calibro_b('metro5'); q=G@Vector(v3(PT5+1.7,0,0)); ax=(G.to_3x3()@Vector((-1,0,0))).normalized(); st={}; R3=Matrix((ax,ax.cross(Vector((0,0,1))).normalized()*-1,Vector((0,0,1)))).transposed(); up=R3.col[0].cross(R3.col[1]).normalized(); B=Matrix((ax,-up,up.cross(ax))).transposed().to_4x4()
    M=_spazio_chiave(); L=grana5n(M['Man10']('left',50.)); R_=grana5n(M['Man10']('right',50.)); su=np.array([0,SU,0]); gl,Tl=L.pugno(np.array([-6.4,1.96,0])+su,(-1,0,0),(0,-.98,.10),1.47); gl[16:21]=[43.4, 37.7, -22.0, 60.0, 29.0]; L.posa(gl,Tl,np.array([-14,-2,38.])+su); gr,Tr,gor=[np.array(_MIS5N[k],float) for k in ('g','T','go')]; axc=np.array([ax.x,ax.z,-ax.y])
    def anim(f):
        t=sm(fra(f,22,42)); d=3.3-(3.3-2*R12)*t; e=1-sm(fra(f,2,18)); C_.apri(d); s=f'{d*10:.1f}'.replace('.',',') if t<1 else '21,0'
        if st.get('s')!=s: st['s']=s; C_.testo(s)
        C_.E.matrix_world=Matrix.Translation(q+ax*((3.35-1.5+9*e)*K)+Vector((0,0,(3.0*e)*K)))@B@Matrix.Translation((0,0,d/2*K)); w=axc*9*e+np.array([0,3.*e,(d-2*R12)/2])+su; T=Tr.copy(); T[:3,3]+=w; R_.posa(gr,T,gor+w)
    return dict(n=62,anim=anim,camp=10,lastra=60,mobili=lambda f: C_.oggetti+([C_.C] if C_.C else [])+R_.O,fuori_no=('metro5','mano'),mar=.03)
# ---------- la valvola caduta nell'acqua: la mano tiene il filo di ferro, il braccio scende dall'alto. Gli stessi fotogrammi di prima (2 la palla galleggia, 54 la valvola è fuori)
@ripresa
def m05_ripesca():
    S=Serb5(((62,148,264),(-6,87,38),50,11,(-6,72,34)),coperchio=False,chiuso=True,staccato=True); y=58.; S.livello(y); S.flusso(0,0,0); S.v.braccio(0.); bpy.context.view_layer.update(); OO=S.v.C+S.v.B; p=S.v.p; b=Vector(v3(p[0]+LB,p[1],p[2])); W_=[o.matrix_world.copy() for o in OO]; [setattr(o,'hide_render',False) for o in OO]
    A=math.radians(63); fe=mat('ferro_g5',c=(.30,.29,.27),m=1.,r=.42)[0]; gk=tubo_s([(0,62,0),(0,1.2,0),(.5,-1.6,0),(2.4,-2.3,0),(4.2,-1.3,0),(4.7,1.6,0)],.24,.1,fe,'gancio5',1.6,16,cavo=False); xb,zb=-6.,34.; a_=6.6
    H=grana5n(_spazio_chiave()['Man10']('right',90.)); g,T0=H.pugno(np.array([0,34.,0]),(0,1,0),(.55,.1,-.83),.55,u0=.7); g[16:21]=[19,20,5,39,44]; go=np.array([34,66.,18.])
    def anim(f):
        d=sm(fra(f,4,22)); su=sm(fra(f,30,62)); on=.35*math.sin(f*.21)*(1-su); q=Matrix.Translation(v3(xb,y+1.0+on+38*su,zb))@Matrix.Rotation(-A*(1-.10*su),4,'Y')@Matrix.Translation(-b)
        for o,m in zip(OO,W_): o.matrix_world=q@m
        e=q@(b+Vector(v3(-a_,0,0))-Vector(v3(0,0,0))); w=np.array([e.x/K-2.2-9*(1-d),e.z/K+2.1+46*(1-d),zb]); gk.matrix_world=Matrix.Translation(v3(*w)); T=T0.copy(); T[:3,3]+=w; H.posa(g,T,go+w)
    return dict(n=76,anim=anim,camp=8,lastra=48,mobili=OO+[gk]+H.O,mar=.03,fuori_no=('mano','gancio5'))
