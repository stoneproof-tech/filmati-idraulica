

from PIL import Image,ImageDraw,ImageFont
import functools
if 'Campo' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/parete.py').read(),'parete.py','exec'),globals())
_CA='/home/claude/corso/fabbrica/caratteri/'; CAR={'ui':'/usr/share/fonts/opentype/inter/Inter-Medium.otf','uib':'/usr/share/fonts/opentype/inter/Inter-Bold.otf','st':'/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf','stb':'/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf','mano':_CA+'kalam-latin-400-normal.ttf','manob':_CA+'kalam-latin-700-normal.ttf','firma':_CA+'caveat-latin-700-normal.ttf'}
@functools.lru_cache(None)
def car(k,s): return ImageFont.truetype(CAR[k],int(s))
def righe_testo(t,f,w):
    R=[]; r=''
    for p in t.split(' '):
        q=(r+' '+p).strip()
        if f.getlength(q)<=w or not r: r=q
        else: R.append(r); r=p
    return R+[r] if r else R
class Figura:
    def __init__(s,nome,w,h): s.nome,s.w,s.h=nome,w,h; s.im=None; s.nodi=[]; s.fatta=None; s.metti(Image.new('RGB',(w,h),(128,128,128)))
    def nodo(s,t): s.nodi.append(t); t.image=s.im; return t
    def metti(s,p,chiave=None):
        if chiave is not None and chiave==s.fatta: return
        s.fatta=chiave; a=np.asarray(p.convert('RGB').resize((s.w,s.h)) if p.size!=(s.w,s.h) else p.convert('RGB'),np.float32)[::-1]/255.; b=np.ones((s.h,s.w,4),np.float32); b[...,:3]=a; im=bpy.data.images.new(s.nome,s.w,s.h,alpha=False); im.colorspace_settings.name='sRGB'; im.pixels.foreach_set(b.ravel()); im.update(); v=s.im; s.im=im
        for n in s.nodi: n.image=im
        if v: bpy.data.images.remove(v)
def _tondo(w,h,r,d=0.,n=10):
    P=[]; q=max(.01,r-d)
    for cx,cz,a0 in ((w/2-r,-(h/2-r),-90),(w/2-r,h/2-r,0),(-(w/2-r),h/2-r,90),(-(w/2-r),-(h/2-r),180)): P+=[(cx+q*math.cos(math.radians(a0+90*i/n)),cz+q*math.sin(math.radians(a0+90*i/n))) for i in range(n+1)]
    return P
def lastra_tonda(nome,w,h,s,r,m,sm=.12,y0=0.,id_=None,liscio=True):
    k=5; L=[(sm*(1-math.sin(math.pi/2*i/k)),y0+sm*(1-math.cos(math.pi/2*i/k))) for i in range(k+1)]+[(sm*(1-math.cos(math.pi/2*i/k)),y0+s-sm*(1-math.sin(math.pi/2*i/k))) for i in range(k+1)]; V=[]; F=[]; n=None
    for d,y in L: P=_tondo(w,h,r,d); n=len(P); V+=[tuple(v3(x,y,z)) for x,z in P]
    for i in range(len(L)-1): F+=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for j in range(n)]
    F+=[tuple(range(n)),tuple(range((len(L)-1)*n,len(L)*n))]; o=oggetto(nome,V,F,m,liscio); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); o['nome']=id_ or nome
    if liscio: q=o.modifiers.new('n','WEIGHTED_NORMAL') if False else None; [setattr(p_,'use_smooth',False) for p_ in o.data.polygons if len(p_.vertices)>6]
    return o
def piano_foto(nome,w,h,r,y,m,id_=None):
    P=_tondo(w,h,r) if r>0 else [(w/2,-h/2),(w/2,h/2),(-w/2,h/2),(-w/2,-h/2)]; V=[tuple(v3(x,y,z)) for x,z in P]; o=oggetto(nome,V,[tuple(range(len(P)))],m,False); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); [f.normal_flip() for f in bm.faces if f.normal.z<0]; bm.to_mesh(o.data); bm.free(); u=o.data.uv_layers.new(name='UV'); L=np.empty(len(o.data.loops),int); o.data.loops.foreach_get('vertex_index',L); u.data.foreach_set('uv',np.array([(x/w+.5,.5-z/h) for x,z in P])[L].ravel()); o['nome']=id_ or nome; return o
def rovere_doghe(nome='rovere_d',doga=13.5):
    m=bpy.data.materials.get(nome)
    if m: return m
    m,n=mat(nome,r=.40,coat=.18); g=n('ShaderNodeNewGeometry'); s=n('ShaderNodeSeparateXYZ',{0:g.outputs['Position']}); M=lambda op,a,b: n('ShaderNodeMath',{0:a,1:b},operation=op).outputs[0]; d=M('DIVIDE',s.outputs[1],doga*K); f=M('FLOOR',d,0.); u=M('FRACT',d,0.); no=n('ShaderNodeTexWhiteNoise',{'W':f},noise_dimensions='1D').outputs[0]
    v=n('ShaderNodeCombineXYZ',{0:M('ADD',M('MULTIPLY',s.outputs[0],.33),M('MULTIPLY',no,37.)),1:M('MULTIPLY',s.outputs[1],4.6),2:M('MULTIPLY',no,11.)}).outputs[0]; a=n('ShaderNodeTexNoise',{'Vector':v,'Scale':1.35,'Detail':9.,'Roughness':.62,'Distortion':1.1}).outputs[0]; b=n('ShaderNodeTexNoise',{'Vector':v,'Scale':11.,'Detail':5.,'Roughness':.7}).outputs[0]; w=M('ADD',M('MULTIPLY',a,.78),M('MULTIPLY',b,.22)); c=n('ShaderNodeValToRGB',{0:w}); e=c.color_ramp.elements; e[0].position=.34; e[0].color=(.175,.098,.050,1); e[1].position=.66; e[1].color=(.44,.295,.170,1); x=e.new(.50); x.color=(.315,.200,.110,1)
    t=n('ShaderNodeMapRange',{'Value':no,'To Min':.80,'To Max':1.10}).outputs[0]; bo=M('MINIMUM',u,M('SUBTRACT',1.,u)); gi=n('ShaderNodeMapRange',{'Value':bo,'From Min':.0,'From Max':.012,'To Min':.30,'To Max':1.}).outputs[0]; k=n('ShaderNodeVectorMath',{0:c.outputs[0],1:n('ShaderNodeCombineXYZ',{0:M('MULTIPLY',t,gi),1:M('MULTIPLY',t,gi),2:M('MULTIPLY',t,gi)}).outputs[0]},operation='MULTIPLY'); n.su('Base Color',k.outputs[0]); bu=n('ShaderNodeBump',{'Height':w,'Strength':.10,'Distance':.01}); n.su('Normal',bu.outputs[0]); r=n('ShaderNodeMapRange',{'Value':w,'From Min':.3,'From Max':.7,'To Min':.50,'To Max':.34}); n.su('Roughness',r.outputs[0]); return m
def tavolo_vero(cam,luce=1.,tazza=True,giro=325,amb=.75):
    luce_stanza('apartment',giro,amb,[('finestra',(-9,-3,8),(0,0,0),(5,5),900*luce,(1,.985,.95)),('riempi',(8,-8,7),(0,0,0),(6,6),260*luce,(.95,.97,1)),('dietro',(2,9,6),(0,0,0),(7,2.4),260*luce,(1,.96,.90))])
    o=scatola('tavolo',v3(0,-1.6,-2),(17.,10.4,.32),rovere_doghe(),.03); o['nome']='tavolo'
    if tazza: tazza_caffe(-21.5,-15.5)
    cam_cm(*cam)
def tazza_caffe(x,z,nome='tazza_c'):
    ce,_=mat('ceramica_t',c=(.80,.79,.76),r=.12,coat=.6); ca,_=mat('caffe_t',c=(.030,.014,.006),r=.06,spec=.6); V,F=tornio([(.001*K,.35*K),(2.6*K,.35*K),(3.05*K,.75*K),(3.55*K,2.6*K),(3.75*K,8.3*K),(3.85*K,8.45*K),(4.0*K,8.35*K),(3.95*K,7.9*K),(3.80*K,2.4*K),(3.2*K,.25*K),(2.7*K,.0),(.001*K,.0)],72); o=oggetto('tazza',V,F,ce); o['nome']=nome; o.location=v3(x,0,z); V,F=tornio([(3.68*K,6.7*K),(.001*K,6.7*K)],64); q=oggetto('caffe',V,F,ca); q['nome']=nome; q.location=v3(x,0,z); t=tubo([v3(x+3.6*math.cos(a)*0+3.7+1.9*math.sin(a),4.4+2.3*math.cos(a),z) for a in np.linspace(.12,math.pi-.12,24)],.042,14,ce,'manico'); t.location=(0,0,0); t['nome']=nome; [setattr(v_,'co',v_.co+Vector((x*K-x*K,0,0))) for v_ in ()]; return o
def inquadra(P,da=(.075,.82,.56),mm=50,f=9,marg=(.05,.07),fuoco=None,sposta=(0,0)):
    d=Vector(da).normalized(); w=-d; r=w.cross(Vector((0,1,0))).normalized(); u=r.cross(w); hx=18./mm; hy=hx*9/16; P=[Vector(p) for p in P]; T=sum(P,Vector((0,0,0)))/len(P); s=50.
    for _ in range(60):
        C=T+d*s; X=[(p-C).dot(r)/((p-C).dot(w)*hx) for p in P]; Y=[(p-C).dot(u)/((p-C).dot(w)*hy) for p in P]; T=T+r*((max(X)+min(X))/2*hx*s)+u*((max(Y)+min(Y))/2*hy*s); s*=(max((max(X)-min(X))/2/(1-2*marg[0]),(max(Y)-min(Y))/2/(1-2*marg[1])))**.7
    T=T-r*(sposta[0]*hx*s)-u*(sposta[1]*hy*s); C=T+d*s; o=bpy.context.scene.camera; o.location=v3(*C); o.rotation_euler=(v3(*T)-v3(*C)).to_track_quat('-Z','Y').to_euler(); o.data.lens=mm; o.data.dof.aperture_fstop=f; o.data.dof.focus_distance=(v3(*(fuoco or T))-v3(*C)).length; return C,T
class Telefono:
    W,H=686,1470
    def __init__(s,x=0.,z=0.,gradi=0.,lum=1.25,nome='telefono',y=0.):
        te,_=mat('tel_t',c=(.030,.032,.036),m=.9,r=.32); ve,_=mat('tel_v',c=(.004,.004,.005),r=.05,spec=.6); s.f=Figura('schermo',s.W,s.H); m=bpy.data.materials.new('schermo_m'); n=N(m); n.su('Base Color',(.002,.002,.002,1)); n.su('Roughness',.07); t=s.f.nodo(n('ShaderNodeTexImage',extension='EXTEND')); n.su('Emission Color',t.outputs[0]); n.su('Emission Strength',lum); s.lum=n.b
        s.O=[lastra_tonda('tel_corpo',7.32,15.3,.82,1.28,te,.20,0.,nome),lastra_tonda('tel_vetro',7.12,15.1,.05,1.18,ve,.02,.80,nome),piano_foto('tel_schermo',6.86,14.70,1.02,.857,m,nome)]; V,F=tornio([(.15*K,0),(.001*K,0)],28); b=oggetto('tel_foro',V,F,ve); b.location=v3(0,.859,-6.85); b['nome']=nome; s.O.append(b); s.p=bpy.data.objects.new('telefono',None); bpy.context.scene.collection.objects.link(s.p); [setattr(o,'parent',s.p) for o in s.O]; s.posa(x,z,gradi,y)
    def posa(s,x,z,gradi=0.,y=0.): s.p.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(gradi),4,'Z')
    def mostra(s,p,chiave=None): s.f.metti(p,chiave)
class Foglio:
    def __init__(s,w=21.,h=29.7,x=0.,z=0.,gradi=0.,y=.03,seme=2,nome='foglio9',ppc=50,ruga=1.,tinta=(1,1,1)):
        s.w,s.h=w,h; s.ppc=ppc; s.f=Figura('foglio',int(w*ppc),int(h*ppc)); m,n=mat('carta_f_%d'%seme,r=.72,sss=.08); t=s.f.nodo(n('ShaderNodeTexImage',extension='EXTEND')); q=n('ShaderNodeVectorMath',{0:t.outputs[0],1:tuple(.93*c for c in tinta)},operation='MULTIPLY'); n.su('Base Color',q.outputs[0]); g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':60.,'Detail':4.}); b=n('ShaderNodeBump',{'Height':g.outputs[0],'Strength':.10,'Distance':.004}); n.su('Normal',b.outputs[0])
        nx,nz=30,42; X=np.linspace(-w/2,w/2,nx); Z=np.linspace(-h/2,h/2,nz); V=[]; U=[]
        for z_ in Z:
            for x_ in X: u,v=x_/w*2,z_/h*2; a=.10*(rum(x_*.10+seme,z_*.08,seme,3)+.35)*ruga+.55*max(0,u-.80)**2*max(0,v-.72)**1*22*ruga+.35*max(0,-u-.86)*max(0,-v-.80)*30*ruga; V.append(tuple(v3(x_,max(0.,a),z_))); U.append((x_/w+.5,.5-z_/h))
        F=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(nz-1) for i in range(nx-1)]; F=[f[::-1] for f in F]; s.o=oggetto('foglio',V,F,m,True); u_=s.o.data.uv_layers.new(name='UV'); L=np.empty(len(s.o.data.loops),int); s.o.data.loops.foreach_get('vertex_index',L); u_.data.foreach_set('uv',np.array(U)[L].ravel()); so=s.o.modifiers.new('s','SOLIDIFY'); so.thickness=.0014; so.offset=1; s.o['nome']=nome; s.posa(x,z,gradi,y)
    def posa(s,x,z,gradi=0.,y=.03): s.M=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(gradi),4,'Z'); s.o.matrix_world=s.M
    def mostra(s,p,chiave=None): s.f.metti(p,chiave)
    def dove(s,px,py,alto=0.):
        q=s.M@v3(px/s.ppc-s.w/2,alto,py/s.ppc-s.h/2); return Vector((q.x/K,q.z/K,-q.y/K))
    def vuoto(s,c=(250,249,245)): return Image.new('RGB',(int(s.w*s.ppc),int(s.h*s.ppc)),c)
def cartellina(x,z,gradi=0.,w=23.5,h=33.,nome='cartellina9'):
    m,_=mat('cart_t',c=(.16,.085,.045),r=.5,coat=.12); a,_=mat('cart_m',c=(.70,.71,.72),m=1.,r=.24); O=[lastra_tonda('cart',w,h,.32,.9,m,.08,0.,nome)]; q=lastra_tonda('molla',11.5,2.6,.35,.6,a,.12,.42,nome); q.location=v3(0,0,-h/2+1.5); r=lastra_tonda('molla2',7.6,1.7,.8,.5,a,.2,.70,nome); r.location=v3(0,0,-h/2+.9); O+=[q,r]; p=bpy.data.objects.new('cartellina',None); bpy.context.scene.collection.objects.link(p); [setattr(o,'parent',p) for o in O]; p.matrix_world=Matrix.Translation(v3(x,0,z))@Matrix.Rotation(math.radians(gradi),4,'Z'); return O
class Penna:
    def __init__(s,col=(.015,.045,.23),nome='penna9'):
        c,_=mat('biro_c',c=col,r=.22,coat=.5); g,_=mat('biro_g',c=(.035,.035,.038),r=.6); a,_=mat('biro_a',c=(.78,.78,.79),m=1.,r=.15); q=lambda P,m: (lambda VF: oggetto('biro',VF[0],VF[1],m))(tornio([(r*K,y*K) for r,y in P],40)); pu,_=mat('biro_p',c=(.30,.27,.22),m=1.,r=.34); s.O=[q([(.001,0),(.030,.02),(.050,.16),(.13,.62)],pu),q([(.13,.62),(.22,1.0),(.34,1.55)],pu),q([(.34,1.55),(.42,1.8),(.44,2.6),(.44,4.6),(.41,4.9)],g),q([(.41,4.9),(.43,5.0),(.43,12.4),(.40,12.6)],c),q([(.40,12.6),(.41,12.7),(.41,13.0),(.22,13.05),(.22,13.7),(.18,13.85),(.001,13.87)],a)]; cl=scatola('clip',(0,-.052,1.12),(.020,.008,.34),a,.004); s.O.append(cl); s.p=bpy.data.objects.new('penna',None); bpy.context.scene.collection.objects.link(s.p); [(setattr(o,'parent',s.p),o.__setitem__('nome',nome)) for o in s.O]
    def posa(s,p,incl=38.,verso=-52.,su=0.,giro=0.):
        a,b=math.radians(incl),math.radians(verso); d=Vector((math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a))); R_=Vector((0,0,1)).rotation_difference(d).to_matrix().to_4x4(); s.p.matrix_world=Matrix.Translation(v3(p[0],p[1]+su,p[2]))@R_@Matrix.Rotation(giro,4,'Z')
    def giu(s,x,z,gradi=0.): s.p.matrix_world=Matrix.Translation(v3(x,.45,z))@Matrix.Rotation(math.radians(gradi),4,'Z')@Matrix.Rotation(math.radians(90),4,'Y')
# ---------- quello che si legge sullo schermo ----------
TX=(24,30,36); GR=(120,130,138)
TASTI=('qwertyuiop','asdfghjkl','zxcvbnm')
def tastiera(d,W,y0,H,giu=''):
    d.rectangle((0,y0,W,H),fill=(205,210,215)); h=(H-y0-60)/4.; F=car('ui',44)
    for j,r in enumerate(TASTI):
        w=W/10.; x0=(W-len(r)*w)/2
        for i,c in enumerate(r): x=x0+i*w; y=y0+18+j*h; p=c==giu; d.rounded_rectangle((x+5,y+5,x+w-5,y+h-11),9,fill=(150,196,172) if p else (252,252,252)); d.text((x+w/2,y+(h-6)/2),c,font=F,fill=TX,anchor='mm')
    y=y0+18+3*h; p=giu==' '; [d.rounded_rectangle((a+5,y+5,b-5,y+h-11),9,fill=c) for a,b,c in ((0,W*.2,(176,183,190)),(W*.2,W*.8,(150,196,172) if p else (252,252,252)),(W*.8,W,(176,183,190)))]; d.text((W*.1,y+(h-6)/2),'123',font=car('ui',32),fill=TX,anchor='mm'); d.text((W*.9,y+(h-6)/2),'invio',font=car('ui',28),fill=TX,anchor='mm'); y=y0+18+2*h; d.rounded_rectangle((5,y+5,W*.13,y+h-11),9,fill=(176,183,190)); d.rounded_rectangle((W*.87,y+5,W-5,y+h-11),9,fill=(150,196,172) if giu=='<' else (176,183,190)); c=(W*.935,y+(h-6)/2); d.line((c[0]-15,c[1],c[0]+15,c[1]),fill=TX,width=4); d.line((c[0]-15,c[1],c[0]-4,c[1]-10),fill=TX,width=4); d.line((c[0]-15,c[1],c[0]-4,c[1]+10),fill=TX,width=4)
Y_TAST=940
def schermo_chat(nome,M,f,scrive=(),sotto='in linea',ora='9:41',tast=True):
    W,H=Telefono.W,Telefono.H; fo=Y_TAST if tast else H; I=Image.new('RGB',(W,H),(226,230,232)); d=ImageDraw.Draw(I); F_=car('ui',50); B=[]
    for t0,l,t in M:
        if f<t0: continue
        if t.startswith('img:'):
            f_,_,q=t[4:].partition('|'); m_=Image.open(f_).convert('RGB'); a=[float(z) for z in q.split(',')] if q else (0,0,1,1); m_=m_.crop((int(a[0]*m_.width),int(a[1]*m_.height),int(a[2]*m_.width),int(a[3]*m_.height))); h_=int(m_.height*470/m_.width); B.append((t0,l,m_.resize((470,h_)),486,h_+16)); continue
        R=righe_testo(t,F_,560); w=max(F_.getlength(r) for r in R)+56; B.append((t0,l,R,w,len(R)*60+40))
    s=''; giu=''
    for a,b,t,cz in scrive:
        if a<=f<b:
            n=int(round(len(t)*min(1.,(f-a)/max(1.,(cz if cz else b)-a-2)))); giu=t[n-1:n].lower() if n else ''
            if cz and f>=cz: n=int(round(len(t)*max(0.,1-(f-cz)/max(1.,b-cz-1)))); giu='<'
            s=t[:n]
    G_=car('ui',44); Rs=righe_testo(s,G_,440) if s else []; hb=max(96,32+len(Rs)*52); ba=fo-22; t_=sum(b[4]+22 for b in B); y=216 if t_<ba-hb-20-216 else ba-hb-20-t_
    for t0,l,R,w,h in B:
        k=min(1.,(f-t0)/5.); k=k*k*(3-2*k); dy=(1-k)*40; x=26 if l=='sx' else W-26-w; c=(255,255,255) if l=='sx' else (190,230,206); c=tuple(int(a+(b-a)*k) for a,b in zip((226,230,232),c)); d.rounded_rectangle((x,y+dy,x+w,y+h+dy),26,fill=c); tc=tuple(int(a+(b-a)*k) for a,b in zip((226,230,232),TX)); [d.text((x+28,y+dy+14+i*60),r,font=F_,fill=tc) for i,r in enumerate(R)] if isinstance(R,list) else I.paste(R,(int(x+8),int(y+dy+8))); y+=h+22
    d.rectangle((0,ba-hb-16,W,fo),fill=(226,230,232)); d.rounded_rectangle((20,ba-hb,W-128,ba),34,fill=(255,255,255)); d.ellipse((W-116,ba-96,W-20,ba),fill=(38,140,96)); d.polygon([(W-84,ba-68),(W-44,ba-48),(W-84,ba-28)],fill=(255,255,255))
    if Rs: [d.text((48,ba-hb+14+i*52),r,font=G_,fill=TX) for i,r in enumerate(Rs)]; x_=48+G_.getlength(Rs[-1])+5; (int(f)//6)%2==0 and d.rectangle((x_,ba-hb+18+(len(Rs)-1)*52,x_+5,ba-hb+66+(len(Rs)-1)*52),fill=(38,140,96))
    else: d.text((50,ba-74),'Scrivi un messaggio',font=car('ui',38),fill=(160,168,174))
    d.rectangle((0,0,W,196),fill=(30,58,76)); d.ellipse((W/2-16,34,W/2+16,66),fill=(4,4,5)); d.text((52,26),ora,font=car('uib',30),fill=(235,240,243)); d.rounded_rectangle((W-104,32,W-56,56),6,outline=(235,240,243),width=3); d.rectangle((W-100,36,W-70,52),fill=(235,240,243)); d.ellipse((44,84,136,176),fill=(214,120,60)); q=''.join(p[0] for p in nome.replace('Signora','').replace('Signor','').split()[:2]).upper(); d.text((90,130),q,font=car('uib',42),fill=(255,255,255),anchor='mm'); d.text((160,84),nome,font=car('uib',44),fill=(255,255,255)); d.text((160,138),sotto,font=car('ui',30),fill=(178,198,208))
    if tast: tastiera(d,W,Y_TAST,H,giu)
    return I
def schermo_promemoria(titolo,righe,f,q0=6):
    W,H=Telefono.W,Telefono.H; I=Image.new('RGB',(W,H),(246,246,243)); d=ImageDraw.Draw(I); d.text((52,26),'18:20',font=car('uib',30),fill=TX); d.text((50,120),'Promemoria',font=car('uib',58),fill=TX); y=250; d.rounded_rectangle((34,y,W-34,y+150+len(righe)*78),30,fill=(255,255,255)); d.ellipse((66,y+42,118,y+94),outline=(220,110,40),width=6); n=int(max(0,(f-q0)*1.3)); d.text((146,y+38),titolo[:n],font=car('uib',44),fill=TX); n-=len(titolo)
    for i,r in enumerate(righe):
        if n<=0: break
        d.text((146,y+112+i*74),r[:n],font=car('ui',40),fill=(196,88,24) if i==len(righe)-1 else GR); n-=len(r)
    return I
# ---------- quello che si legge sulla carta ----------
def testo_mano(d,x,y,t,s,u=1.,c=(18,40,120),k='mano'):
    F_=car(k,s); w=F_.getlength(t); q=u*w; n=0
    while n<len(t) and F_.getlength(t[:n+1])<=q: n+=1
    d.text((x,y),t[:n],font=F_,fill=c); return x+q,y+s*.95+math.sin(q*.13)*s*.16
def spunta_mano(d,x,y,s,u,c=(18,40,120)):
    P=[(x,y+s*.5),(x+s*.36,y+s*.95),(x+s*1.15,y-s*.25)]; l=[math.dist(P[0],P[1]),math.dist(P[1],P[2])]; q=u*sum(l)
    if q<=0: return P[0]
    if q<l[0]: k=q/l[0]; e=(P[0][0]+(P[1][0]-P[0][0])*k,P[0][1]+(P[1][1]-P[0][1])*k); d.line([P[0],e],fill=c,width=max(3,int(s*.11))); return e
    k=min(1,(q-l[0])/l[1]); e=(P[1][0]+(P[2][0]-P[1][0])*k,P[1][1]+(P[2][1]-P[1][1])*k); d.line([P[0],P[1],e],fill=c,width=max(3,int(s*.11)),joint='curve'); return e
# ---------- la penna che scrive: una lista di gesti, uno dopo l'altro ----------
BLU=(18,40,120); ROSSO=(176,28,22); NERO=(24,28,34); VERDE=(20,110,60)
def W_(t0,t1,x,y,t,s=1.1,c=BLU,k='mano'): return ('w',t0,t1,x,y,t,s,c,k)
def L_(t0,t1,*P,c=ROSSO,g=.09): return ('l',t0,t1,P,c,g)
def O_(t0,t1,cx,cy,rx,ry,c=ROSSO,g=.10): return ('o',t0,t1,cx,cy,rx,ry,c,g)
def evid(t0,t1,x0,y0,x1,y1,c=(255,226,64)): return ('e',t0,t1,x0,y0,x1,y1,c)
def disegna_gesti(I,G,f,W):
    d=ImageDraw.Draw(I); pu=None; giu=False
    for g in G:
        t0,t1=g[1],g[2]; u=min(1.,max(0.,(f-t0)/max(1e-6,t1-t0))); k=g[0]
        if k=='w':
            _,_,_,x,y,t,s,c,ca=g; q=testo_mano(d,x*W,y*W,t,s*W,u,c,ca) if u>0 else (x*W,(y+s*.9)*W)
        elif k=='l':
            P,c,gr=g[3],g[4],g[5]; S=[math.dist(a,b) for a,b in zip(P,P[1:])]; r=u*sum(S); q=(P[0][0]*W,P[0][1]*W); Q=[q]
            for a,b,l in zip(P,P[1:],S):
                if r<=0: break
                e=min(1.,r/max(1e-6,l)); q=((a[0]+(b[0]-a[0])*e)*W,(a[1]+(b[1]-a[1])*e)*W); Q.append(q); r-=l
            if len(Q)>1: d.line(Q,fill=c,width=max(2,int(gr*W)),joint='curve')
        elif k=='o':
            _,_,_,cx,cy,rx,ry,c,gr=g; m=int(64*u); Q=[((cx+rx*(1+.03*math.sin(a*2.3))*math.cos(a))*W,(cy+ry*(1+.04*math.cos(a*1.7))*math.sin(a))*W) for a in np.linspace(-2.2,-2.2+6.6*u,max(2,m))]; q=Q[-1] if u>0 else ((cx+rx*math.cos(-2.2))*W,(cy+ry*math.sin(-2.2))*W)
            if u>0: d.line(Q,fill=c,width=max(2,int(gr*W)),joint='curve')
        elif k=='e':
            _,_,_,x0,y0,x1,y1,c=g; q=((x0+(x1-x0)*u)*W,(y0+y1)/2*W)
            if u>0: b=(int(x0*W),int(y0*W),int(q[0]),int(y1*W)); p=I.crop(b); a=np.asarray(p,np.float32)*np.array(c,np.float32)/255.; I.paste(Image.fromarray(a.astype(np.uint8)),b[:2])
        if f>=t0 or pu is None: pu=(q[0]/W,q[1]/W); giu=t0<=f<=t1
    return pu,giu
def penna_su_gesti(G,f):
    prima=[g for g in G if g[2]<f]; ora=[g for g in G if g[1]<=f<=g[2]]; dopo=[g for g in G if g[1]>f]; V=Image.new('RGB',(4,4)); fine=lambda g: disegna_gesti(V,[g],g[2],40)[0]; inizio=lambda g: disegna_gesti(V,[g],g[1],40)[0]
    if ora: return disegna_gesti(V,[ora[-1]],f,40)[0],0.
    if prima and dopo: a,b=prima[-1],dopo[0]; u=sm((f-a[2])/max(1e-6,b[1]-a[2])); p,q=fine(a),inizio(b); return (p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u),1.5*math.sin(math.pi*u)
    if dopo: q=inizio(dopo[0]); u=min(1.,(dopo[0][1]-f)/10.); return (q[0]+3.2*u,q[1]+2.4*u),1.8*u
    p=fine(prima[-1]); u=sm(min(1.,(f-prima[-1][2])/12.)); return (p[0]+5.5*u,p[1]+3.5*u),2.2*u
def quadretti(I,W,passo=.5,c=(196,208,222)): d=ImageDraw.Draw(I); w,h=I.size; [d.line((i*passo*W,0,i*passo*W,h),fill=c,width=1) for i in range(int(w/W/passo)+1)]; [d.line((0,i*passo*W,w,i*passo*W),fill=c,width=1) for i in range(int(h/W/passo)+1)]; return I
def zona_gesti(G):
    X=[]; Y=[]
    for g in G:
        if g[0]=='w': _,_,_,x,y,t,h,_,ca=g; X+=[x,x+car(ca,100).getlength(t)/100*h]; Y+=[y,y+h*1.35]
        elif g[0]=='l': X+=[p[0] for p in g[3]]; Y+=[p[1] for p in g[3]]
        elif g[0]=='o': X+=[g[3]-g[5],g[3]+g[5]]; Y+=[g[4]-g[6],g[4]+g[6]]
        elif g[0]=='e': X+=[g[3],g[5]]; Y+=[g[4],g[6]]
    return min(X),min(Y),max(X),max(Y)
def angoli(C,z): return [C.dove(a*C.ppc,b*C.ppc) for a in (z[0],z[2]) for b in (z[1],z[3])]
def scrive(n,C,B,G,altro=None,incl=42,verso=-46,zona=None,anche=(),da=(.06,.82,.57),marg=(.055,.075),**k):
    P_=Penna(); z=zona_gesti(G); z=(min(z[0],zona[0]),min(z[1],zona[1]),max(z[2],zona[2]),max(z[3],zona[3])) if zona else z; inquadra(angoli(C,(z[0]-.5,z[1]-.4,z[2]+.6,z[3]+.9))+list(anche),da,marg=marg)
    def anim(f):
        I=B.copy(); disegna_gesti(I,G,f,C.ppc); C.mostra(I,round(f*2)); (x,y),su=penna_su_gesti(G,f); P_.posa(C.dove(x*C.ppc,y*C.ppc),incl,verso,su); altro and altro(f)
    def img(f): I=B.copy(); disegna_gesti(I,G,f,C.ppc); return I
    return dict(n=n,anim=anim,camp=10,lastra=30,mobili=[C.o]+P_.O+list(k.pop('mobili',())),mar=.02,ombra=(.05,.03,.05,.02),schermo=dict(o=C.o,f=C.f,img=img,modo='carta',tinta='carta9'),**k)
class Calcolatrice:
    def __init__(s,x,z,gradi=0.,nome='calcolatrice9'):
        co,_=mat('calc_c',c=(.050,.055,.062),r=.42); te,_=mat('calc_t',c=(.70,.70,.68),r=.45); ta,_=mat('calc_s',c=(.18,.19,.20),r=.45); ar,_=mat('calc_a',c=(.75,.25,.04),r=.42); s.f=Figura('lcd',520,130); m,n=mat('lcd_m',r=.16,coat=.7); t=s.f.nodo(n('ShaderNodeTexImage',extension='EXTEND')); n.su('Base Color',t.outputs[0]); s.O=[lastra_tonda('calc',10.2,14.6,1.5,1.0,co,.25,0.,nome),piano_foto('lcd',8.2,2.05,.12,1.512,m,nome)]; s.O[1].location=v3(0,0,-5.1)
        for j in range(5):
            for i in range(4):
                q=lastra_tonda('tasto',1.75,1.35,.42,.25,ar if i==3 else ta if j==0 else te,.10,1.42,nome); q.location=v3(-3.3+i*2.2,0,-2.6+j*1.95); s.O.append(q); g='C±%÷789×456−123+0,.='[j*4+i]; e=testo_su(g,.62,(.95,.95,.95) if (i==3 or j==0) else (.04,.04,.05)); e.location=v3(-3.3+i*2.2,1.852,-2.6+j*1.95); s.O.append(e)
        s.p=bpy.data.objects.new('calcolatrice',None); bpy.context.scene.collection.objects.link(s.p); [(setattr(o,'parent',s.p),o.__setitem__('nome',nome)) for o in s.O]; s.p.matrix_world=Matrix.Translation(v3(x,0,z))@Matrix.Rotation(math.radians(gradi),4,'Z'); s.mostra('0')
    def mostra(s,t): I=Image.new('RGB',(520,130),(176,190,168)); d=ImageDraw.Draw(I); d.text((500,64),t,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',92),fill=(22,26,24),anchor='rm'); s.f.metti(I,t)
def testo_su(t,h,c,nome='scritta9',font='/usr/share/fonts/opentype/inter/Inter-Bold.otf'):
    k=bpy.data.curves.new('t','FONT'); k.body=t; k.size=h*1.38*K; k.align_x='CENTER'; k.align_y='CENTER'; 
    try: k.font=bpy.data.fonts.load(font,check_existing=True)
    except Exception: pass
    m=bpy.data.materials.get('scr_%s'%str(c)) or mat('scr_%s'%str(c),c=c,r=.5)[0]; k.materials.append(m); o=bpy.data.objects.new('testo',k); bpy.context.scene.collection.objects.link(o); o['nome']=nome; return o
def foto_su_carta(file,x,z,gradi=0.,w=15.,h=10.,y=.05,nome='foto9',seme=7,bordo=.45):
    F_=Foglio(w,h,x,z,gradi,y,seme,nome,60,.35); I=F_.vuoto((252,252,250)); q=Image.open(file).convert('RGB'); a,b=int((w-2*bordo)*60),int((h-2*bordo)*60); r=max(a/q.width,b/q.height); q=q.resize((int(q.width*r)+1,int(q.height*r)+1)); q=q.crop(((q.width-a)//2,(q.height-b)//2,(q.width-a)//2+a,(q.height-b)//2+b)); I.paste(q,(int(bordo*60),int(bordo*60))); F_.mostra(I); return F_
def documento(titolo,righe,w=21.,h=29.7,ppc=48,testata='Idraulica Rossi',colore=(24,74,104),fine=None,ts=.95,passo=1.55,y0=6.2):
    I=Image.new('RGB',(int(w*ppc),int(h*ppc)),(250,249,245)); d=ImageDraw.Draw(I); W=ppc; d.rectangle((0,0,w*W,.55*W),fill=colore); d.text((1.8*W,1.2*W),testata,font=car('stb',.86*W),fill=colore); d.text(((w-1.8)*W,1.32*W),'via Roma 12, tel. 000 000 000',font=car('st',.52*W),fill=(110,116,122),anchor='ra'); d.line((1.8*W,2.5*W,(w-1.8)*W,2.5*W),fill=(170,176,182),width=2); d.text((1.8*W,3.2*W),titolo,font=car('stb',1.35*W),fill=(22,26,32)); y=y0; Y=[]
    for r in righe:
        t,v=(r if isinstance(r,tuple) else (r,None)); gr=v is True; d.text((1.8*W,y*W),t,font=car('stb' if gr else 'st',ts*W),fill=(28,32,38)); isinstance(v,str) and d.text(((w-1.8)*W,y*W),v,font=car('stb',ts*W),fill=(28,32,38),anchor='ra'); Y.append(y); y+=passo
    fine and fine(d,W,y); return I,Y

def biglietto(x,z,gradi=0.,nome='numero9'):
    B=Foglio(8.5,5.5,x,z,gradi,.06,9,nome,110,.15); I=B.vuoto((252,252,250)); d=ImageDraw.Draw(I); W=110; d.rectangle((0,0,.55*W,5.5*W),fill=(24,74,104)); d.text((1.1*W,.75*W),'Idraulica Rossi',font=car('stb',.80*W),fill=(24,74,104)); d.text((1.1*W,1.85*W),'impianti e riparazioni',font=car('st',.48*W),fill=(84,90,98)); d.text((1.1*W,3.25*W),'tel. 000 000 000',font=car('stb',.88*W),fill=(22,26,32)); B.mostra(I); return B
def foto_di(nome,f):
    import glob; D_='/home/claude/corso/blender_prova/fot/'+nome+'/'; q=D_+'%04d.jpg'%f; L=sorted(glob.glob(D_+'[0-9][0-9][0-9][0-9].jpg')); return q if os.path.exists(q) else (L[-1] if L else '/home/claude/corso/foto_vere/sifone.jpg')
