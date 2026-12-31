
import cairocffi as ca
def tela(W,H,sf=(.965,.96,.94)):
    s=ca.ImageSurface(ca.FORMAT_ARGB32,W,H); c=ca.Context(s); c.set_source_rgb(*sf); c.paint(); return s,c
def scrivi_c(c,t,x,y,h,col=(.08,.08,.09),b=False,fam='DejaVu Sans',centro=False):
    c.set_source_rgb(*col); c.select_font_face(fam,ca.FONT_SLANT_NORMAL,ca.FONT_WEIGHT_BOLD if b else ca.FONT_WEIGHT_NORMAL); c.set_font_size(h)
    if centro: e=c.text_extents(t); x=x-e[2]/2-e[0]
    c.move_to(x,y); c.show_text(t)
def m_img(p,nome,r=.75,spec=.3,luce=0.):
    im=bpy.data.images.load(p,check_existing=False); m=bpy.data.materials.new(nome); q=N(m); t=q('ShaderNodeTexImage'); t.image=im; q.su('Base Color',t.outputs[0]); q.b.inputs['Roughness'].default_value=r
    if luce: q.su('Emission Color',t.outputs[0]); q.su('Emission Strength',luce)
    return m
def piano_img(p,w,h,nome,r=.75,onda=.02,luce=0.,nx=9,ny=9):
    m=m_img(p,nome,r,luce=luce); V=[((i/(nx-1)-.5)*w*K,(j/(ny-1)-.5)*h*K,onda*K*math.sin(i*.9+j*.6)) for j in range(ny) for i in range(nx)]; F=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]; me=bpy.data.meshes.new(nome); me.from_pydata(V,[],F); u=me.uv_layers.new(); [setattr(u.data[l.index],'uv',((l.vertex_index%nx)/(nx-1),(l.vertex_index//nx)/(ny-1))) for l in me.loops]; me.materials.append(m); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; [setattr(q,'use_smooth',True) for q in me.polygons]; return o
def a_terra(o,x,y,z,giro=0.): o.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(giro),4,'Z'); return o
def in_piedi(o,x,y,z,ry=0.,inc=0.): o.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(ry),4,'Z')@Matrix.Rotation(math.pi/2-math.radians(inc),4,'X'); return o
GES=(.93,.93,.88); GIA=(.98,.86,.35); ROS_G=(.95,.42,.36); CEL=(.55,.80,.95); VER_G=(.55,.88,.55)
def gesso(c,seme=1):
    pass
def lavagna_img(p,disegno,W=1500,H=900):
    s,c=tela(W,H,(.045,.115,.085)); rg=np.random.default_rng(3)
    for i in range(26): x,y=rg.uniform(0,W),rg.uniform(0,H); g=ca.RadialGradient(x,y,10,x,y,rg.uniform(160,420)); a=rg.uniform(.02,.055); g.add_color_stop_rgba(0,.8,.85,.8,a); g.add_color_stop_rgba(1,.8,.85,.8,0); c.set_source(g); c.paint()
    c.set_line_cap(ca.LINE_CAP_ROUND); c.set_line_join(ca.LINE_JOIN_ROUND); disegno(c,W,H); s.flush(); A=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4).copy(); gr=rg.integers(0,255,(H,W),np.uint8); L=A[...,:3].max(2); T=(L>120)&(gr<52); A[T,:3]=(A[T,:3]*.55+np.array([22,30,12])*.45).astype(np.uint8); cv2.imwrite(p,A[...,:3]); return p
def lavagna(p,cam=((0,10,66),(0,9.4,0),40,12,(0,9,0)),w=52.,h=31.2):
    luce_stanza('apartment',200,.50,[('finestra',(-7,-10,9),(0,0,1),(5,5),900,(1,.985,.95)),('riempi',(8,-9,7),(0,0,1),(5,5),300,(.95,.97,1))]); m,n=mat('muro_lv',c=(.62,.58,.51),r=.9); t=n('ShaderNodeTexNoise',{'Scale':18.0,'Detail':6.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.12,'Distance':.02}); n.su('Normal',b.outputs[0]); q=scatola('muro',v3(0,10,-2.2),(20,.2,12),m,.0); q['nome']='muro'; le=legno_c('legno_lv',(.24,.12,.055),(.44,.26,.13),0,.35,.3); o=in_piedi(piano_img(p,w,h,'lavagna',.62,0.),0,10,0); R=1.3
    for x,y,a,b_ in ((0,10+h/2+R/2,w+2*R,R),(0,10-h/2-R/2,w+2*R,R),(-w/2-R/2,10,R,h),(w/2+R/2,10,R,h)): z=scatola('cornice',v3(x,y,.1),(a*K,.16,b_*K),le,.03); z['nome']='cornice'
    z=scatola('cornice',v3(0,10-h/2-R-.2,1.6),(w*K*.6,.32,.05),le,.02); z['nome']='cornice'; [tubo([v3(x,10-h/2-R+.45,1.6),v3(x+4.2,10-h/2-R+.45,1.9)],.035,14,mat('gesso'+str(i),c=c,r=.95)[0],'gessetto').__setitem__('nome','gessetto') for i,(x,c) in enumerate(((-8,(.9,.9,.86)),(-1,(.9,.75,.25)),(5,(.85,.35,.3))))]; cam_cm(*cam); return o
def croce_g(c,x,y,r,col=ROS_G,s=13): c.set_source_rgb(*col); c.set_line_width(s); c.move_to(x-r,y-r); c.line_to(x+r,y+r); c.move_to(x+r,y-r*.96); c.line_to(x-r,y+r); c.stroke()
def goccia_g(c,x,y,r,col=CEL): c.set_source_rgb(*col); c.move_to(x,y-r*1.5); c.curve_to(x+r*.5,y-r*.6,x+r,y-r*.1,x+r,y+r*.35); c.arc(x,y+r*.35,r,0,math.pi); c.curve_to(x-r,y-r*.1,x-r*.5,y-r*.6,x,y-r*1.5); c.fill()
