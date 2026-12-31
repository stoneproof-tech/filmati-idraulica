
class Quadro:
    def __init__(s,x=0.,y=150.,nomi=('GENERALE','LUCI','PRESE','CUCINA','BOILER')):
        s.O=O=[]; s.x,s.y=x,y; s.L=[]; s.nomi=nomi; ne,_=mat('qua_n',c=(.025,.025,.03),r=.45); et,_=mat('qua_e',c=(.90,.90,.87),r=.30,coat=.25); zf=7.75
        def pezzo(tipo,id_,px,py,pz): A_,c=attrezzo(tipo); c.matrix_basis=W0@Matrix.Translation((x+px,y+py,pz)); L=A_.oggetti('a.'+tipo); [o.__setitem__('nome',id_) for o in L]; O.extend(L); return c,L
        pezzo('centr9','quadro',0,0,0)
        for i,n_ in enumerate(nomi):
            id_='generale_q' if i==0 else 'inter_'+n_.lower(); cx=-7.11 if i==0 else -1.80+3.54*(i-1); w=7.08 if i==0 else 3.54; pezzo('diff9' if i==0 else 'inter9',id_,cx,0,zf); lx=cx-1.77 if i==0 else cx; e,L=pezzo('levad9' if i==0 else 'levai9',id_,lx,0,zf-.45); s.L.append((e,v3(x+lx,y,zf-.45),id_,max(L,key=lambda q:len(q.data.vertices))))
            t=scatola('etichetta_q',v3(x+cx,y+3.35,6.66),((w-.22)*K,.010,1.06*K),et,.004); t['nome']='etichetta_q'; O.append(t); O.append(testo12(n_,.080 if i==0 else .058,ne,Matrix.Translation(v3(x+cx,y+3.35,6.715))@Matrix.Rotation(math.pi/2,4,'X'),'etichetta_q'))
            if i==0: pezzo('tasto9','tasto_t',cx+1.90,-1.30,zf-.12)
        [s.leva(i,1.) for i in range(len(nomi))]; s.oggetti=O
    def leva(s,i,k): e,p,_,_=s.L[i]; e.matrix_basis=W0@Matrix.Translation(in_cm(p))@Matrix.Rotation(math.radians(38-76*k),4,'X')
def muro_q(cam,luce=1.,c=(.66,.62,.55)):
    luce_stanza('apartment',200,.50,[('finestra',v3(-85,215,110),v3(0,150,0),(5,5),1000*luce,(1,.985,.95)),('riempi',v3(95,175,90),v3(0,150,0),(5,5),300*luce,(.95,.97,1))]); m,n=mat('muro_q',c=c,r=.9); t=n('ShaderNodeTexNoise',{'Scale':16.0,'Detail':6.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.14,'Distance':.02}); n.su('Normal',b.outputs[0]); q=scatola('muro',v3(0,150,-1),(30,.2,30),m,.0); q['nome']='muro'; cam_cm(*cam)
class Blocco_q:
    def __init__(s,Q,i=0,cartello=('NON TOCCARE','lavori in corso')):
        if 'Figura' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/tavolo.py').read(),'tavolo.py','exec'),globals())
        s.p=in_cm(Q.L[i][1]); s.G=[]; s.oggetti=[]
        for tipo,id_ in (('blocco9','blocco_q'),('lucch9','lucchetto')): A_,c=attrezzo(tipo); L=A_.oggetti('a.'+tipo); [o.__setitem__('nome',id_) for o in L]; s.G.append((c,L)); s.oggetti+=L
        I=Image.new('RGB',(1100,820),(247,246,241)); d=ImageDraw.Draw(I); T=lambda y,t,h,c,f='uib': d.text((550,y),t,font=car(f,h),fill=c,anchor='mm'); d.rounded_rectangle((18,18,1082,802),46,outline=(24,24,26),width=9); d.rounded_rectangle((46,150,1054,452),26,fill=(186,24,18)); T(300,cartello[0],132,(252,251,247)); T(545,cartello[1],96,(24,24,26)); T(690,'Idraulica Rossi   tel. 000 000 000',50,(70,74,80),'ui'); d.ellipse((502,46,598,142),fill=(126,128,130)); d.ellipse((526,70,574,118),fill=(20,20,22))
        F=Figura('cart_q',1100,820); F.metti(I,'c'); m,n=mat('cart_q',r=.38,coat=.2); t=F.nodo(n('ShaderNodeTexImage',extension='EXTEND')); n.su('Base Color',t.outputs[0]); s.F=F; w,h=9.6,7.16; f=piano_foto('cartello_q',w,h,.42,0.,m); f.matrix_world=Matrix.Translation((0,-.0045,0))@Matrix.Rotation(math.pi/2,4,'X'); bi,_=mat('cart_b',c=(.86,.86,.83),r=.5); r=scatola('cartello_q',(0,0,0),((w-.5)*K,.008,(h-.5)*K),bi,.0)
        ny,_=mat('spago9',c=(.80,.78,.70),r=.7); S=[(0.,2.76,.20),(.10,3.3,.35),(.42,4.6,.55),(.78,6.2,.62),(.92,7.4,.45),(.72,8.1,.10),(.42,8.0,-.45),(.30,7.2,-.70),(.24,5.6,-.55),(.10,3.6,-.25),(0.,2.76,-.05)]; co=tubo([Vector(v3(a,b,c)) for a,b,c in dolce9(S)],.009,8,ny,'cartello_q'); L=[f,r,co]; [o.__setitem__('nome','cartello_q') for o in L]; g=gruppo_t(L,None); s.G.append((g,L)); s.oggetti+=L; s.posa(1,1,1)
    def posa(s,kb,kl,kc):
        x,y,z=s.p
        for (g,L),k,o,d in zip(s.G,(kb,kl,kc),((0,-.60,1.42),(0,-2.37,1.87),(-.95,-12.2,2.75)),((0,-7,13),(5,-10,15),(-5,-9,15))):
            M=Matrix.Translation((x+o[0]+d[0]*(1-k),y+o[1]+d[1]*(1-k),z+o[2]+d[2]*(1-k)))
            if g is s.G[2][0]: g.matrix_world=Matrix.Translation(v3(*M.translation))
            else: g.matrix_basis=W0@M
            [setattr(q,'hide_render',k<=0) for q in L]
def dolce9(P,n=6):
    P=np.asarray(P,float); m=len(P); O=[]
    for i in range(m-1):
        a,b,c,d=(P[min(max(i+k,0),m-1)] for k in (-1,0,1,2))
        for t in np.arange(n)/n: O.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return O+[P[-1]]
def in_cm(v): return (v.x/K,v.z/K,-v.y/K)
def lcd_tester(scritta):
    from PIL import Image,ImageDraw; W_,H_=900,520; I=Image.new('RGB',(W_,H_),(171,183,157)); d=ImageDraw.Draw(I); [d.line((0,y,W_,y),fill=tuple(int(c*(1.03-.10*y/H_)) for c in (171,183,157))) for y in range(H_)]; q=scritta.split(' '); n=q[0]; un=q[1] if len(q)>1 else ''; n='0.0' if n=='0' else n; sc,sp=(27,33,28),(160,172,147)
    A=dict(a=((0,0),(1,0)),b=((1,0),(1,.5)),c=((1,.5),(1,1)),d=((0,1),(1,1)),e=((0,.5),(0,1)),f=((0,0),(0,.5)),g=((0,.5),(1,.5))); C={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg','-':'g','O':'abcdef','L':'def'}; w,h,s=118,250,17; y0=165
    def cifra(x,ch):
        for k,((u,v),(u2,v2)) in A.items():
            P=lambda a,b: (x+a*w+(1-b)*h*.11,y0+b*h); (xa,ya),(xb,yb)=P(u,v),P(u2,v2); L=math.hypot(xb-xa,yb-ya); tx,ty=(xb-xa)/L,(yb-ya)/L; xa+=tx*10; ya+=ty*10; xb-=tx*10; yb-=ty*10; nx,ny=-ty*s,tx*s; d.polygon([(xa,ya),(xa+tx*s+nx,ya+ty*s+ny),(xb-tx*s+nx,yb-ty*s+ny),(xb,yb),(xb-tx*s-nx,yb-ty*s-ny),(xa+tx*s-nx,ya+ty*s-ny)],fill=sc if k in C.get(ch,'') else sp)
    cif=[c for c in n if c not in '.,']; pu=[k for k,c in enumerate(n) if c in '.,']; X=[60+i*168 for i in range(4)]; cif=[' ']*(4-len(cif))+cif; pos=(4-len(n.replace('.','').replace(',','')))+pu[0]-1 if pu else -1
    for i,c in enumerate(cif): cifra(X[i],c)
    for i in range(3): r=21; x=X[i]+w+25; y=y0+h-6; d.ellipse((x-r,y-r,x+r,y+r),fill=sc if i==pos else sp)
    f=lambda z,b=True: car('uib' if b else 'ui',z); d.text((805,y0+h-70),un or 'V',font=f(150),fill=sc,anchor='mm'); un in ('V','') and d.text((805,y0+38),'~',font=f(150),fill=sc,anchor='mm'); d.text((60,72),'AUTO',font=f(58),fill=sc,anchor='lm'); d.rounded_rectangle((770,46,850,94),8,outline=sc,width=8); d.rectangle((850,58,862,82),fill=sc); d.rectangle((784,60,824,80),fill=sc); d.line((60,462,840,462),fill=sc,width=5); [d.line((60+k*19.5,462,60+k*19.5,462-(26 if k%10==0 else 13)),fill=sc,width=4) for k in range(41)]; return I
def vetro_lcd():
    m=bpy.data.materials.get('vetro_lcd')
    if m: return m
    m,n=mat('vetro_lcd',c=(1,1,1)); x=n('ShaderNodeMixShader',{0:.02}); L=n.t.links; L.new(n('ShaderNodeBsdfTransparent').outputs[0],x.inputs[1]); L.new(n('ShaderNodeBsdfGlossy',{1:.05}).outputs[0],x.inputs[2]); L.new(x.outputs[0],n.o.inputs[0]); return m
def tester_su(p,scritta='0 V',colore=(.02,.02,.02),su=True):
    if 'Figura' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/tavolo.py').read(),'tavolo.py','exec'),globals())
    A_,c=attrezzo('tester_sotto' if su else 'tester'); O=A_.oggetti('a.'+('tester_sotto' if su else 'tester')); G=Matrix.Rotation(math.pi,4,'Z') if su else Matrix.Identity(4); cx,cy=(13.8,1.6) if su else (-13.8,7.0); F=Figura('lcd_'+scritta,900,520); F.metti(lcd_tester(scritta),scritta); globals()['LCD_T']=F; m,n=mat('lcd_t'+scritta,r=.60,spec=.15); tx=F.nodo(n('ShaderNodeTexImage',extension='EXTEND')); n.su('Base Color',tx.outputs[0]); W90=Matrix.Rotation(math.pi/2,4,'X'); t=piano_foto('tester',6.02,3.58,.18,0.,m); t.matrix_world=Matrix.Translation((0,0,0))@W90; a=piano_foto('vetro_t',6.05,3.61,.18,0.,vetro_lcd()); a.matrix_world=Matrix.Translation((0,-.012,0))@W90; [q.__setitem__('nome','tester') for q in (a,t)]; g=gruppo_t([a,t],None)
    K_,k=attrezzo('tmano9'); Ok=K_.oggetti('a.tmano9'); un=scritta.split(' ')[-1]; gradi=38. if un in ('OL','Ω') or 'Ω' in scritta else -38.; ky=7.0 if su else 1.6
    def posa(p): M=Matrix.Translation(p)@G; c.matrix_basis=W0@M; g.matrix_world=Matrix.Translation(v3(*(M@Vector((cx,cy,3.25))))); k.matrix_basis=W0@Matrix.Translation(M@Vector((cx,ky,.20)))@Matrix.Rotation(math.radians(-gradi),4,'Z')
    posa(p); return O+Ok+[a,t],posa
class Tester_testo:
    pass

def ago_rosso(Z,ident,perno=None,L=None):
    m,n=mat('ago_r',c=(.75,.03,.015),r=.4); n.su('Emission Color',(.8,.04,.02,1)); n.b.inputs['Emission Strength'].default_value=.5
    for o in Z.oggetti(ident):
        for s_ in o.material_slots: s_.link='OBJECT'; s_.material=m
    for o in Z.oggetti(ident.rsplit('.',1)[0]):
        if any(s_.material and s_.material.name.startswith('vetro') for s_ in o.material_slots): o.hide_render=True; o['vetrino']=1
def lettura(Z,ident,mx):
    L=Z.__dict__.setdefault('letture',{})
    if ident not in L:
        bpy.context.view_layer.update(); O=[o for o in Z.oggetti(ident) if o.type=='MESH' and len(o.data.vertices)]; o=min(O,key=lambda q:max(q.dimensions)); C=np.array([o.matrix_world@Vector(c) for c in o.bound_box]).mean(0); V=np.concatenate([np.array([q.matrix_world@v.co for v in q.data.vertices]) for q in O]); d=V-C; j=int(np.argmax(np.hypot(d[:,0],d[:,2]))); a=math.degrees(math.atan2(d[j,2],d[j,0])); L[ident]=((225-a)%360)/270*mx
    return L[ident]
def affila(Z,*ids,gradi=32):
    import bmesh
    for i in ids:
        for o in Z.oggetti(i):
            if o.type!='MESH' or not len(o.data.polygons) or o.data.get('affilato'): continue
            b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5); b.to_mesh(o.data); b.free(); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.data.set_sharp_from_angle(angle=math.radians(gradi)); o.data['affilato']=1; o.data.update()
