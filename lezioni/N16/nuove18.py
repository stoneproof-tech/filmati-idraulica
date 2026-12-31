

if 'fila_attrezzi' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/fila.py').read(),'fila.py','exec'),globals())
_M18={**globals()}; exec(compile(open('/home/claude/corso/lezioni/N16/mani18.py').read(),'mani18.py','exec'),_M18)
Man18,orienta18,palmo18,passa18,nel18,cil18,tronco18,unione18,slerp18,dB18,G_MOLLE18=[_M18[k] for k in ('Man10','orienta','palmo_a','passa10','nel','cil_','tronco_','unione_','slerpT','dB','G_MOLLE')]
import os
def solo_bozza18(**k): return k if os.environ.get('RIP') or os.environ.get('RIP18') or os.environ.get('CARTA') else {}
def scrive18(H,p,d,giu=(0,-1,0),dist=5.4,r=.5,braccio=None,manica=34.):
    S=H.S; rot4=_M18['rot4']; ix=lambda n: S.nomi.index(n)
    if not hasattr(H,'_scr'):
        R={}
        for f,g in (('index-finger',(46,40,14)),('middle-finger',(56,56,26)),('ring-finger',(66,74,40)),('pinky-finger',(70,78,42))):
            for x,a in zip(('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal'),g): R[f+x]=rot4('x',-a)
        M=S.posa(R); t=M[ix('index-finger-tip')]; c=t[:3,3]*100-t[:3,1]*(.62+r)+t[:3,2]*.5; w=M[ix('index-finger-phalanx-proximal')][:3,3]*100-H.A*(1.25+r)-H.P*.9; a=(w-c)/np.linalg.norm(w-c); rg=np.random.default_rng(4); ni=t[:3,3]*100-c; ni=ni-a*(ni@a); ni/=np.linalg.norm(ni)
        def costo(g):
            Q=S.posa({**R,'thumb-metacarpal':rot4('y',g[0])@rot4('x',-g[1])@rot4('z',g[4]),'thumb-phalanx-proximal':rot4('x',-g[2]),'thumb-phalanx-distal':rot4('x',-g[3])}); e=0.
            for n_,s0,q,pe in (('thumb-tip',.2,.80,3.),('thumb-phalanx-distal',2.8,1.0,1.)): b=Q[ix(n_)][:3,3]*100-c; s_=b@a; l=b-a*s_; di=np.linalg.norm(l); e+=pe*((di-r-q)**2*(1 if di>r+q else 6)+.10*(s_-s0)**2)+pe*.6*(1+(l/di)@ni)
            return e+.0003*sum(x*x for x in g)
        g=np.array([20.,20.,25.,20.,0.]); c0=costo(g); s_=20.
        for it in range(1500):
            q=np.clip(g+rg.normal(0,s_,5),(-50,-30,-10,-10,-45),(50,65,65,70,45)); c1=costo(q)
            if c1<c0: g,c0=q,c1
            if it%250==249: s_*=.6
        R.update({'thumb-metacarpal':rot4('y',g[0])@rot4('x',-g[1])@rot4('z',g[4]),'thumb-phalanx-proximal':rot4('x',-g[2]),'thumb-phalanx-distal':rot4('x',-g[3])}); H._scr=(R,c,a)
    R,c,a=H._scr; d=Vector(d).normalized(); g_=Vector(giu); g_=(g_-d*g_.dot(d)).normalized(); A_=Vector(H.A); A_=(A_-Vector(a)*A_.dot(Vector(a))).normalized(); m0=np.array(Matrix((Vector(a),A_,Vector(a).cross(A_)))).T; w=np.array(Matrix((dB18(d),dB18(g_),dB18(d).cross(dB18(g_))))).T; Q=w@m0.T; T=np.eye(4); T[:3,:3]=Q*K; T[:3,3]=np.array(v3(*(Vector(p)+d*dist)))-Q@c*K
    if braccio is not None: H.piega_braccio=tuple(dB18(Vector(braccio).normalized()))
    H.scrivi(R,T); _M18['allunga10'](H,manica); return T
# ---------- i fogli: quello che serve a tutti (si usa anche in O01, O02 e O03)
def zone18(C,Z): return [zona9(C,i,*q) for i,q in Z.items()]
def giusto18(t,h,w,k='mano'):
    l=car(k,200).getlength(t)/200.; return min(h,w/l)
def riga18(t0,t1,x,y,t,w,h=1.,c=BLU,k='mano'): return W_(t0,t1,x,y+(h-giusto18(t,h,w,k))*.55,t,giusto18(t,h,w,k),c,k)
def posa_penna18(G,F,x,y,c=(250,249,245)):
    return sorted(list(G)+[L_((f-.45)*1.25,(f+.45)*1.25,(x,y),(x+.03,y),c=c,g=.02) for f in F],key=lambda g:g[1])
def spunta18(t0,t1,x,y,s=1.,c=BLU): return L_(t0,t1,(x,y+s*.5),(x+s*.36,y+s*.95),(x+s*1.15,y-s*.25),c=c,g=.12)
def griglia18(d,W,X,Y,testate,s=.70,fondo=(222,226,222)):
    d.rectangle((X[0]*W,Y[0]*W,X[-1]*W,Y[1]*W),fill=fondo); [d.line((x*W,Y[0]*W,x*W,Y[-1]*W),fill=(110,116,122),width=2) for x in X]; [d.line((X[0]*W,y*W,X[-1]*W,y*W),fill=(110,116,122),width=2) for y in Y]
    [d.text(((a+b)/2*W,(Y[0]+Y[1])/2*W),t,font=car('stb',s*W),fill=NERO,anchor='mm') for a,b,t in zip(X,X[1:],testate)]
def stampa18(d,W,x,y,t,s=.80,k='st',c=(60,66,72),a=None): d.text((x*W,y*W),t,font=car(k,s*W),fill=c,**({'anchor':a} if a else {}))
def filo18(d,W,x0,x1,y): d.line((x0*W,y*W,x1*W,y*W),fill=(150,156,162),width=2)
def testata18(d,W,t='Idraulica Rossi',c=(24,74,104),w=21.): d.rectangle((0,0,w*W,.55*W),fill=c); d.text((1.4*W,.95*W),t,font=car('stb',.78*W),fill=c); d.text(((w-1.4)*W,1.05*W),'via Roma 12, tel. 000 000 000',font=car('st',.52*W),fill=(110,116,122),anchor='ra')
# ---------- 6. I pezzi che si consumano, fuori dalla scatola: il cuscinetto (con il suo numero), la tenuta, le guarnizioni. Un fotogramma solo
def me18(n,**k): return bpy.data.materials.get(n) or mat(n,**k)[0]
def cuscinetto18(x,z,gradi=0.,nome='cuscinetto16',sigla='6306'):
    ac=me18('acc_cu18',c=(.60,.61,.62),m=1.,r=.20); lu=me18('acc_pi18',c=(.78,.79,.80),m=1.,r=.07); ga=me18('acc_ga18',c=(.42,.40,.36),m=1.,r=.34); H=.95; a=.10
    def anello(r0,r1,go,fuori):
        g=[(go+(-1 if fuori else 1)*.0,0)]; k=np.linspace(-.42,.42,9); q=[(go+(.62*math.cos(math.asin(t/.62))-.62*math.cos(math.asin(.42/.62)))*(1 if fuori else -1),t) for t in k]
        P=[(r1-a,-H),(r1,-H+a),(r1,H-a),(r1-a,H),(r0+.05,H)]+[(r0,H-.05),(r0,.42)]+[(x_,y_) for x_,y_ in q[::-1]]+[(r0,-.42),(r0,-H+.05),(r0+.05,-H)] if fuori else [(r0+a,-H),(r0,-H+a),(r0,H-a),(r0+a,H),(r1-.05,H)]+[(r1,H-.05),(r1,.42)]+[(x_,y_) for x_,y_ in q[::-1]]+[(r1,-.42),(r1,-H+.05),(r1-.05,-H)]
        return P
    O=[cil('cus_fuori',anello(2.98,3.60,2.98,True),ac,96,True),cil('cus_dentro',anello(1.50,2.10,2.10,False),ac,96,True)]
    for i in range(8):
        t=2*math.pi*i/8+.2; bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=36,v_segments=24,radius=.615*K); me=bpy.data.meshes.new('palla18'); bm.to_mesh(me); bm.free(); me.materials.append(lu); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o_=bpy.data.objects.new('palla18',me); bpy.context.scene.collection.objects.link(o_); o_.location=v3(2.54*math.cos(t),0,2.54*math.sin(t)); O.append(o_)
    V=[]; n=240
    for s_ in (1,-1):
        V=[]; F=[]
        for i in range(n):
            t=2*math.pi*i/n; u=((t-.2)/(2*math.pi/8)+.5)%1-.5; al=abs(u)*(2*math.pi/8)*2.54; h=math.sqrt(max(0.,.70**2-al**2)) if al<.70 else 0.; h=max(.045,h); V+=[tuple(v3(r*math.cos(t),s_*(h+d_),r*math.sin(t))) for r,d_ in ((2.30,0.),(2.80,0.),(2.80,.055),(2.30,.055))]
        for i in range(n): j=(i+1)%n; F+=[(i*4+k,i*4+(k+1)%4,j*4+(k+1)%4,j*4+k) for k in range(4)]
        o_=oggetto('gabbia18',V,F,ga,True); bm=bmesh.new(); bm.from_mesh(o_.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o_.data); bm.free(); o_.data.set_sharp_from_angle(angle=.7); O.append(o_)
    t=testo_su(sigla,.42,(.05,.05,.055),'sigla16'); t.location=v3(0,H+.004,3.29); O.append(t); t2=testo_su('6306',.30,(.06,.06,.065),nome); t2.location=v3(0,H+.004,-3.28); t2.rotation_euler=(0,0,math.pi); O.append(t2)
    p=bpy.data.objects.new('cus18',None); bpy.context.scene.collection.objects.link(p)
    for o_ in O: o_.parent=p; o_['nome']=o_.get('nome') if o_.get('nome')=='sigla16' else nome
    p.matrix_world=Matrix.Translation(v3(x,H,z))@Matrix.Rotation(math.radians(gradi),4,'Z'); return p,O
def scatola_aperta18(x,z,gradi,lx=12.0,lz=9.2,h=7.0):
    ca,n=mat('cartone18',c=(.44,.30,.17),r=.88); g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':3.,'Detail':6.}); q=n('ShaderNodeValToRGB',{0:g.outputs[0]}); e=q.color_ramp.elements; e[0].position=.25; e[0].color=(.39,.265,.15,1); e[1].position=.78; e[1].color=(.47,.33,.195,1); n.su('Base Color',q.outputs[0]); O=[]; s=.28
    for c,d in (((0,s/2,0),(lx,s,lz)),((0,h/2,-lz/2),(lx,h,s)),((0,h/2,lz/2),(lx,h,s)),((-lx/2,h/2,0),(s,h,lz)),((lx/2,h/2,0),(s,h,lz))): o_=scatola('scatola18',v3(*c),(d[0]*K,d[2]*K,d[1]*K),ca,.012); O.append(o_)
    for asse,seg,l,w,ang in (('X',-1,lx,lz*.48,38),('X',1,lx,lz*.48,24),('Y',-1,lz,lz*.46,34),('Y',1,lz,lz*.46,46)):
        o_=scatola('aletta18',(0,0,0),((l*K,w*K,s*K) if asse=='X' else (w*K,l*K,s*K)),ca,.010); a_=math.radians(ang); M=Matrix.Translation(v3(0,h,seg*lz/2) if asse=='X' else v3(seg*lx/2,h,0)); M=M@(Matrix.Rotation(seg*a_,4,'X') if asse=='X' else Matrix.Rotation(seg*a_,4,'Y'))@Matrix.Translation((0,-seg*w/2*K,0) if asse=='X' else (seg*w/2*K,0,0)); o_.matrix_world=M; O.append(o_)
    p=bpy.data.objects.new('sca18',None); bpy.context.scene.collection.objects.link(p); bpy.context.view_layer.update()
    for o_ in O: m_=o_.matrix_world.copy(); o_.parent=p; o_.matrix_parent_inverse=Matrix.Identity(4); o_.matrix_basis=m_; o_['nome']='scatola'
    p.matrix_world=Matrix.Translation(v3(x,0,z))@Matrix.Rotation(math.radians(gradi),4,'Z'); return p,O
def tenuta18(x,z,nome='tenuta16'):
    ac=me18('acc_te18',c=(.66,.67,.68),m=1.,r=.18); gr=me18('grafite18',c=(.028,.028,.031),r=.30,spec=.5); ce=me18('ceramica18',c=(.80,.78,.73),r=.16,coat=.4); go=me18('gomma_o18',c=(.022,.022,.024),r=.46); O=[]
    O.append(cil('te_base',[(1.55,0),(2.55,0),(2.62,.07),(2.62,.40),(2.55,.47),(1.55,.47)],ac,80,True)); n=220; L=[v3(2.12*math.cos(t),.47+.13+1.05*u,2.12*math.sin(t)) for u,t in ((i/(n-1),2*math.pi*3.2*i/(n-1)) for i in range(n))]; m=tubo(L,.013,10,ac,'te_molla'); O.append(m)
    O+=[cil('te_coppa',[(1.60,1.72),(2.50,1.72),(2.56,1.78),(2.56,2.42),(2.50,2.48),(2.22,2.48),(2.22,2.30),(1.60,2.30)],ac,80,True),cil('te_nero',[(1.62,2.30),(2.18,2.30),(2.18,2.72),(2.10,2.80),(1.70,2.80),(1.62,2.72)],gr,80,True)]
    F=[cil('te_bianco',[(1.62,0),(2.36,0),(2.36,.62),(2.28,.70),(1.70,.70),(1.62,.62)],ce,80,True),cil('te_gomma',[(2.36,.04),(2.78,.04),(2.86,.12),(2.86,.40),(2.78,.48),(2.36,.48)],go,80,True)]
    for o_ in O: o_.location=v3(x-1.0,0,z-1.6)
    for o_ in F: o_.location=v3(x+2.6,0,z+3.4)
    [o_.__setitem__('nome',nome) for o_ in O+F]; return O+F
@ripresa
def n16_ricambi():
    tavolo_vero(((2,30,26),(0,0,0),50,14,(0,1,3)),tazza=False); scatola_aperta18(4.2,-10.2,9); cuscinetto18(-7.6,2.6,-6)
    tenuta18(3.4,3.6); go=me18('gomma_o18',c=(.022,.022,.024),r=.46)
    for x,z,r,f in ((13.4,.2,2.5,.30),(16.6,5.4,1.7,.24),(12.4,6.4,1.25,.20)): q=cil('oring18',[(r+f*math.cos(a),f+f*math.sin(a)) for a in np.linspace(0,2*math.pi,18)[:-1]],go,80,True); q.location=v3(x,0,z); q['nome']='guarnizione16'
    inquadra([(-12.0,0,7.6),(19.0,0,8.2),(-8.0,0,-15.0),(13.6,9.5,-15.5),(-11.6,0,-1.6),(18.6,0,0)],(.02,.70,.71),marg=(.03,.04),mm=50,f=16,fuoco=(-2,1,2)); return dict(n=1,anim=lambda f: None,camp=20,lastra=110)

SEG16=Vector((39.6,62+13.06*math.sin(math.radians(20)),30+13.06*math.cos(math.radians(20)))); NOR16=Vector((0,math.sin(math.radians(20)),math.cos(math.radians(20))))
def vede18(u,v,nome):
    sc=bpy.context.scene; c=sc.camera; F=[c.matrix_world@q_ for q_ in c.data.view_frame(scene=sc)]; o_=c.matrix_world.translation; lo=min(range(4),key=lambda i:((c.matrix_world.inverted()@F[i]).x)+((c.matrix_world.inverted()@F[i]).y)); L=[c.matrix_world.inverted()@q_ for q_ in F]; x0,x1=min(q_.x for q_ in L),max(q_.x for q_ in L); y0,y1=min(q_.y for q_ in L),max(q_.y for q_ in L); p_=c.matrix_world@Vector((x0+(x1-x0)*u,y1-(y1-y0)*v,L[0].z)); h=bvh_mondo([q_ for q_ in sc.objects if q_.get('nome')==nome and q_.type=='MESH']).ray_cast(o_,(p_-o_).normalized(),500)[0]
    return Vector((h.x/K,h.z/K,-h.y/K))
def segno18():
    m=me18('penna_n18',c=(.012,.012,.014),r=.55); u=Vector((1,0,0)); w=NOR16.cross(u).normalized(); O=[]; r=lambda P,F: O.append(oggetto('segno16',[tuple(v3(*(SEG16+u*a+w*b))) for a,b in P],F,m,False)); n=48; r([(q*math.cos(2*math.pi*i/n),q*math.sin(2*math.pi*i/n)) for i in range(n) for q in (1.02,1.26)],[(2*i,2*i+1,(2*i+3)%(2*n),(2*i+2)%(2*n)) for i in range(n)]); [r([(a*.72+b*.10,a*.72*s_-b*.10*s_) if s_<0 else (a*.72-b*.10,a*.72+b*.10) for a,b in ((-1,-1),(-1,1),(1,1),(1,-1))],[(0,1,2,3)]) for s_ in (1,-1)]; [o_.__setitem__('nome','segno16') for o_ in O]; return O
class Termo18:
    def __init__(s):
        s.A,s.c=attrezzo('termometro'); s.O=s.A.oggetti('a.termometro'); s.f=Figura('disp16',300,330); m=bpy.data.materials.new('disp16_m'); n=N(m); n.su('Base Color',(.004,.006,.005,1)); n.su('Roughness',.25); t=s.f.nodo(n('ShaderNodeTexImage',extension='EXTEND')); n.su('Emission Color',t.outputs[0]); n.su('Emission Strength',1.05); q=piano_foto('disp16',2.9,3.2,.22,0.,m,'numero16'); q.parent=s.c; q.matrix_parent_inverse=Matrix.Identity(4); q.matrix_basis=Matrix.Translation((0,15.68,.55))@W0.inverted(); s.O=s.O+[q]
        V=np.concatenate([np.array([tuple(o_.matrix_basis@v.co) for v in o_.data.vertices]) for o_ in s.A.oggetti('a.termometro') if o_.name=='a_termometro.002']); c=V.mean(0); w,U=np.linalg.eigh(np.cov((V-c).T)); a=U[:,2]; a=a*(1 if a[2]>0 else -1); s.man=Vector(c)-Vector(a)*.4; s.asse=Vector(a)
        la=me18('laser18',c=(.9,.02,.01),r=.4); n2=N(la); n2.su('Emission Color',(1.,.03,.015,1)); n2.su('Emission Strength',9.); s.l=oggetto('laser16',[(.055*math.cos(2*math.pi*i/20),.055*math.sin(2*math.pi*i/20),0) for i in range(20)],[tuple(range(20))],la,False); s.l['nome']='laser16'; s.l.visible_shadow=False
        s.H=Man18('right'); s.g,s.T0=s.H.pugno(np.array(s.man),-np.array(s.asse),(0,1.,0),1.52); s.mob=s.O+[s.l]+s.H.O
    def numero(s,t):
        I=Image.new('RGB',(300,330),(168,214,120)); d=ImageDraw.Draw(I); d.rounded_rectangle((6,6,294,324),26,outline=(96,132,66),width=5); d.text((150,58),'gradi',font=car('uib',44),fill=(38,58,26),anchor='mm'); d.text((150,196),t,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',178),fill=(18,30,12),anchor='mm'); s.f.metti(I,t)
    def dove(s,b,d,dist):
        d=Vector(d).normalized(); h=Vector((0,-1,0)); h=(h-d*h.dot(d)).normalized(); M=Matrix((d.cross(h),d,h)).transposed().to_4x4(); M.translation=Vector(b)+d*(dist-2.5); return M
    def posa(s,M,go): s.c.matrix_basis=W0@M; s.H.posa(s.g,np.array(M)@s.T0,go)
def mix18(A,B,u): a,b=A.to_quaternion(),B.to_quaternion(); M=a.slerp(b,u).to_matrix().to_4x4(); M.translation=A.translation.lerp(B.translation,u); return M
PV16=Vector((-26.,140.,49.2)); CVA16=eval(__import__('os').environ.get('CAM16V','((-62,176,146),(-19,148,44),50,14,(-26,150,49))'))
def scatola_sdf18(c,h):
    c,h=np.array(c,float),np.array(h,float)
    def f(P): q=np.abs(P-c)-h; return np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)
    return f
class LevaMano18:
    def __init__(s,p,r,largo=3.2,sp=.8,go=(16,112,118)):
        s.p=np.array(p,float); s.go=np.array(go,float); H=s.H=Man18('right'); c=s.p+np.array([0,r,0]); x=largo; ct={'t':(c+[-x,-1.0,.1],(1,0,0)),'i':(c+[x,2.6,.1],(-1,0,0)),'m':(c+[x,.4,.1],(-1,0,0)),'a':(c+[x,-1.8,.1],(-1,0,0))}; D=np.array([-.05,.10,-1.]); T0=palmo18(H,D,(-.45,.0,-.9),c+[2.2,-.4,7.6]); s.g,s.T=H.prendi(ct,T0,scatola_sdf18(c,(x,10.,sp)),go=s.go,dice='mano sulla leva',polso=60.); s.O=H.O
    def posa(s,gradi,via=0.,apre=0.,da=(.35,-.10,.93)):
        a=math.radians(gradi); R=np.eye(4); R[:2,:2]=[[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]; X=np.eye(4); X[:3,3]=s.p; Y=np.eye(4); Y[:3,3]=-s.p; T=X@R@Y@s.T; u=np.array(da,float); u/=np.linalg.norm(u); T[:3,3]+=u*via; s.H.posa(s.g+_M18['APRE10']*apre,T,s.go+u*via*.7)
# ---------- 2. Un numero al mese, sullo stesso foglio. La pressione la scrive la mano (n16_scrive); poi lo zero delle gocce (a 8), i gradi del cuscinetto e del muro (gennaio finito a 22), e gli altri tre mesi (74)
def foglio_curva18():
    tavolo_vero(((3.0,36,24),(.4,0,-1.0),50,9,(0,0,-1)),tazza=False); C=Foglio(21,29.7,0,8.4,-1.2,ppc=48,seme=3,nome='misura16',ruga=.7); W=C.ppc; B=quadretti(C.vuoto(),W); yy=lambda t: 11.4-(t-40)*.27; x0,x1=4.3,19.8; X=(6.2,10.1,14.0,17.9); T=(45,47,53,62)
    for y0_,y1_,co,t_ in ((yy(70),yy(60),(255,205,190),'DA 60: SI CAMBIA'),(yy(70)-1.05,yy(70),(248,140,122),'DA 70: SI FERMA SUBITO')):
        p=B.crop((int(x0*W),int(y0_*W),int(x1*W),int(y1_*W))); a=np.asarray(p,np.float32)*np.array(co,np.float32)/255.; B.paste(Image.fromarray(a.astype(np.uint8)),(int(x0*W),int(y0_*W))); d=ImageDraw.Draw(B); d.text(((x0+.3)*W,(y0_+.17)*W),t_,font=car('stb',.70*W),fill=(140,30,20))
    d.line((x0*W,yy(70)*W,x0*W,yy(40)*W),fill=NERO,width=5); d.line((x0*W,yy(40)*W,x1*W,yy(40)*W),fill=NERO,width=5)
    [d.text(((x0-.3)*W,yy(t)*W),f'{t}°',font=car('st',.76*W),fill=(70,76,82),anchor='rm') for t in (40,50,60,70)]; [d.text((x*W,(yy(40)+.95)*W),m,font=car('st',.80*W),fill=(50,56,62),anchor='ms') for x,m in zip(X,('gennaio','febbraio','marzo','aprile'))]; stampa18(d,W,1.3,1.1,'Pompa 1: i gradi del cuscinetto',.95,'stb',NERO)
    [d.line((1.2*W,y*W,x1*W,y*W),fill=(150,156,162),width=2) for y in (12.75,14.2,15.65,17.1)]; stampa18(d,W,x0-.3,13.5,'muro',.78,'stb',(22,110,58),'rm'); stampa18(d,W,x0-.3,14.95,'pressione',.66,'stb',BLU,'rm'); stampa18(d,W,x0-.3,16.4,'gocce',.78,'stb',BLU,'rm'); G=[]; t=lambda a,b: (a*1.25,b*1.25)
    for k,(x,g,m) in enumerate(zip(X,T,(18,19,20,21))):
        c=ROSSO if g>60 else BLU; s=24+(k-1)*16.5; pu,nu,mu,ba,ze=((9.5,11.),(12,16),(17.5,20.5),(-30,-26),(3.6,6.4)) if not k else ((s+3.4,s+4.6),(s+5,s+8),(s+8.6,s+10.6),(s+11.2,s+13.8),(s+14.3,s+15.4)); k and G.append(L_(*t(s,s+3),(X[k-1],yy(T[k-1])),(x,yy(g)),c=BLU,g=.10)); G+=[O_(*t(*pu),x,yy(g),.17,.17,c,.22),W_(*t(*nu),x-1.0,yy(g)-1.75,f'{g}°',1.25,c,'manob'),W_(*t(*mu),x-.62,12.93,f'{m}°',1.05,VERDE,'manob'),W_(*t(*ba),x-1.35,14.42,'3,1 bar',.92,BLU,'manob'),W_(*t(*ze),x-.32,15.83,'0',1.05,BLU,'manob')]
    zone18(C,{'limite9':(x0,yy(70),x1,yy(60)),'aprile16':(X[3]-1.4,yy(62)-1.75,X[3]+1.7,yy(62)+.45),'muro16':(1.1,12.75,x1,14.2),'pressione16':(1.1,14.2,x1,15.65),'gocce18':(1.1,15.65,x1,17.1)}); return C,B,sorted(G,key=lambda g:g[1]),dict(zona=(1.0,.9,19.8,17.15),da=(.05,.84,.56),marg=(.045,.04))
@ripresa
def n16_curva(): C,B,G,k=foglio_curva18(); return scrive(94,C,B,posa_penna18(G,(2,8,22,74),20.55,17.4),**k)

@ripresa
def n16_scrive(): C,B,G,k=foglio_curva18(); g=G[0]; return scrive_mano18(26,C,B,[(g[0],6*1.25,13*1.25)+tuple(g[3:])],k,_M18['Mano']('right',k=K),(.3,5.5),(14,20))
# ---------- 3. Il messaggio al cliente: il numero, il limite, il pezzo che c'è già, il giorno. La sinistra tiene il telefono, l'indice della destra scrive e poi tocca il bottone verde. fermi: 0 (non scrive ancora), 63 (la risposta)
@ripresa
def n16_avviso(): T='Pompa 1: il cuscinetto è a 62 gradi, il limite è 60. Il pezzo l’abbiamo in magazzino. La fermiamo lunedì mattina?'; return chat_mano(80,'Signor Aldo',((50,'dx',T),(66,'sx','Va bene. Lunedì alle 8.')),((9,48,T,0),))
# ---------- 4. Il piano: che cosa, ogni quanto, chi. In fondo il prezzo, che cosa resta fuori, la data e le firme: è il contratto. Sotto c'è la copia gialla

@ripresa
def n16_piano():
    tavolo_vero(((3,47,30),(.4,0,-5.6),50,9,(0,.4,-5)),tazza=False); cartellina(0,1.2,1.5); C2=Foglio(21,29.7,.75,2.15,.2,y=.38,ppc=8,seme=7,nome='copia16',ruga=.3,tinta=(1.,.90,.52)); C2.mostra(C2.vuoto()); C=Foglio(21,29.7,0,1.6,1.5,y=.42,ppc=48,seme=4,nome='documento',ruga=.5); B=C.vuoto(); d=ImageDraw.Draw(B); W=C.ppc; X=(1.1,6.3,14.8,19.9); Y=[4.3,5.4]+[5.4+1.55*k for k in range(1,5)]
    stampa18(d,W,1.2,2.55,'PIANO DI MANUTENZIONE',1.05,'stb',NERO); stampa18(d,W,19.7,2.75,'Pompa 1, mulino',.90,'mano',BLU,'ra'); griglia18(d,W,X,Y,('OGNI QUANTO','CHE COSA','CHI'),.68); [stampa18(d,W,1.4,y+.38,t,.80,'stb',NERO) for t,y in zip(('Ogni giorno','Ogni mese','Ogni sei mesi','Ogni anno'),Y[1:])]
    stampa18(d,W,1.2,12.45,'Prezzo di un anno',.80,'stb',NERO); filo18(d,W,7.6,19.8,13.45); stampa18(d,W,1.2,14.0,'NON è compreso',.80,'stb',NERO); filo18(d,W,7.6,19.8,15.0); stampa18(d,W,1.2,15.55,'Pezzo di scorta',.80,'stb',NERO); filo18(d,W,7.6,19.8,16.55); [(filo18(d,W,x,x+w,19.25),stampa18(d,W,x+w/2,19.4,t,.62,'st',(96,102,108),'mt')) for x,w,t in ((1.3,4.2,'data'),(6.4,6.5,'chi fa la manutenzione'),(13.6,6.3,'il cliente'))]
    r=lambda i: Y[1+i]+.22
    G=[riga18(4,11,6.6,r(0),'rumore, pavimento asciutto',7.9),riga18(13,19,15.1,r(0),'chi lavora lì',4.6),riga18(22,31,6.6,r(1),'gradi, pressione, gocce',7.9),riga18(33,36,15.1,r(1),'io',4.8),riga18(39,49,6.6,r(2),'valvole: chiudo e riapro',7.9),riga18(51,54,15.1,r(2),'io',4.8),riga18(59,68,6.6,r(3),'prova del disconnettore',7.9),riga18(70,75,15.1,r(3),'il tecnico',4.8),
       riga18(79,97,7.8,12.15,'12 visite × 45 € = 540 €, più IVA',11.8,1.08),riga18(102,116,7.8,13.75,'ricambi, prova, chiamate di notte',11.8,1.05,ROSSO),riga18(121,133,7.8,15.30,'cuscinetto 6306, ordinato oggi',11.8,1.08),riga18(138,145,1.5,18.05,'14 gennaio',3.9,1.0),riga18(148,157,6.7,17.45,'Mario Rossi',6.0,1.6,BLU,'firma'),riga18(172,181,13.9,17.45,'Aldo Neri',5.7,1.6,BLU,'firma')]
    zone18(C,{'giorno16':(1.1,Y[1],19.9,Y[2]),'mese16':(1.1,Y[2],19.9,Y[3]),'seimesi16':(1.1,Y[3],19.9,Y[4]),'anno16':(1.1,Y[4],19.9,Y[5]),'prezzo16':(1.0,12.0,19.9,13.6),'escluso16':(1.0,13.7,19.9,15.15),'scorta18':(1.0,15.25,19.9,16.7),'data16':(1.2,17.9,5.6,20.1),'firme16':(6.3,17.1,20.0,20.1)}); return scrive(188,C,B,posa_penna18(G,(2,16,46,61,94,108,148),20.05,19.7),cambi=((125.8,137.4,(.34,.27,.17)),),zona=(.9,2.0,20.1,19.9),anche=[C.dove(10.5*W,-1.0*W),C.dove(22.0*W,18.5*W)],da=(.04,.86,.51),marg=(.05,.035))
# ---------- 5. Il rapporto di aprile, riga per riga: il numero, il limite, che cosa faccio. La casella del cuscinetto resta vuota: si cambia lunedì. Sotto c'è la copia gialla

@ripresa
def n16_rapporto():
    tavolo_vero(((2.6,39,26),(.4,0,-.2),50,9,(0,0,0)),tazza=False); C2=Foglio(21,29.7,.85,9.0,-.8,y=.012,ppc=8,seme=7,nome='copia16',ruga=.25,tinta=(1.,.90,.52)); C2.mostra(C2.vuoto()); C=Foglio(21,29.7,0,8.6,1.0,y=.05,ppc=48,seme=4,nome='rapporto16',ruga=.6); B=C.vuoto(); d=ImageDraw.Draw(B); W=C.ppc; testata18(d,W); X=(1.0,5.6,9.0,12.6,18.4,20.1); Y=[6.0,7.0]+[7.0+1.5*k for k in range(1,4)]
    stampa18(d,W,1.4,2.2,'Rapporto di manutenzione',1.15,'stb',NERO); [(stampa18(d,W,x,3.72,t,.60,'st',(96,102,108)),filo18(d,W,x,x+w,5.35)) for x,w,t in ((1.4,6.0,'cliente'),(8.2,4.8,'macchina'),(14.0,5.6,'data'))]; griglia18(d,W,X,Y,('CHE COSA','NUMERO','LIMITE','CHE COSA FACCIO','✓'),.60)
    q=lambda x,y: d.rounded_rectangle((x*W,y*W,(x+.95)*W,(y+.95)*W),5,outline=(60,66,72),width=4); d.rectangle((X[4]*W+3,Y[0]*W+3,X[5]*W-3,Y[1]*W-3),fill=(222,226,222)); d.text(((X[4]+X[5])/2*W,(Y[0]+Y[1])/2*W),'FATTO',font=car('stb',.50*W),fill=NERO,anchor='mm'); [q(X[4]+.38,y+.28) for y in Y[1:-1]]
    stampa18(d,W,1.4,12.75,'Prossima visita',.80,'stb',NERO); filo18(d,W,7.0,13.4,13.75); [(filo18(d,W,x,x+7.6,16.15),stampa18(d,W,x+3.8,16.3,t,.62,'st',(96,102,108),'mt')) for x,t in ((1.4,'chi ha fatto il lavoro'),(11.9,'il cliente'))]
    G=[riga18(4,10,1.6,4.28,'Mulino Neri',5.6,.95),riga18(13,18,8.4,4.28,'Pompa 1',4.4,.95),riga18(21,26,14.2,4.28,'14 aprile',5.2,.95)]; R=(('cuscinetto','62°','sotto 60°','si cambia lunedì 19',(30,36,38,42,45,51,55,66),ROSSO),('pressione','3,1 bar','da 3 a 3,5','niente',(71,77,79,84,86,91,93,97,100,103),BLU),('gocce','0','non un filo','niente',(107,110,112,114,116,118,120,124,127,129),BLU))
    for (a,b,c,e,t,co),y in zip(R,Y[1:]): G+=[riga18(t[0],t[1],X[0]+.25,y+.22,a,4.2,.98),riga18(t[2],t[3],X[1]+.3,y+.16,b,2.9,1.12,co,'manob'),riga18(t[4],t[5],X[2]+.25,y+.22,c,3.2,.98),riga18(t[6],t[7],X[3]+.25,y+.22,e,5.4,.98,co)]+([spunta18(t[8],t[9],X[4]+.44,y+.36,.80)] if len(t)>8 else [])
    G+=[riga18(135,143,7.2,12.55,'14 maggio, ore 8',6.0,1.0),riga18(147,157,2.0,14.25,'Mario Rossi',7.0,1.7,BLU,'firma'),riga18(171,181,12.5,14.25,'Aldo Neri',7.0,1.7,BLU,'firma')]
    zone18(C,{'numeri16':(X[1],Y[1],X[2],Y[-1]),'faccio16':(X[3],Y[1],X[4],Y[2]),'casella16':(X[4],Y[1],X[5],Y[2]),'spunte16':(X[4],Y[2],X[5],Y[-1]),'visita16':(1.2,12.4,13.6,13.95),'firme16':(1.2,14.1,19.8,17.0)}); return scrive(188,C,B,posa_penna18(G,(2,22,54,104,148),20.4,16.4),cambi=((125.8,136.6,(.34,.27,.17)),),zona=(.6,.4,20.6,16.7),anche=[C.dove(22.2*W,16.*W)],da=(.04,.86,.51),marg=(.045,.035))
# ---------- 6. Il libretto della pompa, aperto: a sinistra il disegno, a destra i dati. Un fotogramma solo
@ripresa
def n16_libretto():
    tavolo_vero(((1.2,30,17),(.4,0,-.2),50,9,(4,0,0)),tazza=False); A_=Foglio(14.8,21.,-7.42,.10,.5,y=.10,ppc=70,seme=5,nome='libretto18',ruga=.35); C=Foglio(14.8,21.,7.42,.10,-.5,y=.10,ppc=70,seme=6,nome='libretto18',ruga=.35); W=70
    I=A_.vuoto((247,246,240)); d=ImageDraw.Draw(I); S_=lambda *P,w=5,f=None: (d.polygon([(x*W,y*W) for x,y in P],fill=f) if f else None,d.line([(x*W,y*W) for x,y in P+P[:1]],fill=(44,54,66),width=w)); stampa18(d,W,1.3,1.4,'POMPA 1',1.15,'stb',(24,74,104)); stampa18(d,W,1.3,2.85,'Libretto di uso e manutenzione',.66,'st',(90,96,102))
    f1,f2,f3=(214,222,230),(236,224,190),(226,229,232); S_((1.4,14.6),(13.4,14.6),(13.4,15.6),(1.4,15.6),f=f1); S_((7.6,9.4),(12.9,9.4),(12.9,14.0),(7.6,14.0),f=f3); [d.line((7.6*W,y*W,12.9*W,y*W),fill=(120,130,140),width=3) for y in (10.1,10.8,11.5,12.2,12.9,13.5)]; S_((9.2,8.6),(11.2,8.6),(11.2,9.4),(9.2,9.4),f=f3); S_((8.2,14.0),(12.2,14.0),(12.2,14.6),(8.2,14.6),f=f1); S_((5.6,10.2),(7.5,10.2),(7.5,13.4),(5.6,13.4),f=f2); d.ellipse((2.0*W,9.6*W,5.0*W,14.0*W),fill=f1,outline=(44,54,66),width=5); S_((4.6,11.0),(5.6,11.0),(5.6,12.6),(4.6,12.6),f=f1); S_((2.8,6.4),(4.2,6.4),(4.2,9.8),(2.8,9.8),f=f1); S_((2.4,6.0),(4.6,6.0),(4.6,6.5),(2.4,6.5),f=f1); S_((1.0,11.0),(2.1,11.0),(2.1,12.6),(1.0,12.6),f=f1); S_((2.6,13.7),(4.4,13.7),(4.4,14.6),(2.6,14.6),f=f1)
    [(d.line((a*W,b*W,x*W,(y-.1)*W),fill=(176,28,22),width=4),stampa18(d,W,x,y,t,.62,'stb',(176,28,22),'mt')) for a,b,x,y,t in ((8.0,11.8,9.2,16.6,'cuscinetto'),(5.1,11.8,4.4,16.6,'tenuta'))]; A_.mostra(I); stampa18(d,W,7.4,19.6,'12',.60,'st',(120,126,132),'mt')
    B=C.vuoto((247,246,240)); d=ImageDraw.Draw(B); stampa18(d,W,1.2,1.4,'I dati da tenere a mente',.88,'stb',(24,74,104)); Y=[3.0+2.92*k for k in range(6)]; [d.line((1.2*W,y*W,13.6*W,y*W),fill=(150,156,162),width=3) for y in Y]
    for y,(a,b) in zip(Y,(('Cuscinetto del motore','6306'),('Tenuta meccanica','24 B'),('Guarnizioni','serie completa 118'),('Temperatura del cuscinetto','60 °C: si cambia'),('Pressione','da 3 a 3,5 bar'))): stampa18(d,W,1.3,y+.30,a,.70,'st',(80,86,92)); stampa18(d,W,1.3,y+1.18,b,1.02 if '60' in b else 1.20,'stb',NERO)
    stampa18(d,W,7.8,Y[3]+1.18,'70 °C: si ferma',1.02,'stb',(168,26,20))
    stampa18(d,W,7.4,19.6,'13',.60,'st',(120,126,132),'mt'); C.mostra(B); zone18(C,{'sigla16':(1.0,Y[0]+.2,13.7,Y[1]-.1),'siglat18':(1.0,Y[1]+.2,13.7,Y[2]-.1),'siglag18':(1.0,Y[2]+.2,13.7,Y[3]-.1),'limite18':(1.0,Y[3]+1.0,7.3,Y[4]-.35),'ferma18':(7.5,Y[3]+1.0,13.8,Y[4]-.35),'bar18':(1.0,Y[4]+.2,13.7,Y[5]-.1)})
    inquadra([A_.dove(x*W,y*W) for x in (.2,14.8) for y in (.6,18.6)]+[C.dove(x*W,y*W) for x in (0,14.8) for y in (.4,20.2)],(.02,.66,.75),marg=(.02,.025),mm=50,f=16,fuoco=(4,0,0)); return dict(n=1,vero='superfici',anim=lambda f: None,camp=20,lastra=110,**solo_bozza18(schermo=dict(o=C.o,img=lambda f: B),C=C,zona=None,img=lambda f: B,G=()))

def veste_fogli18():
    g=globals(); _scrive_18=g['scrive']
    if getattr(_scrive_18,'fogli18',0): return
    def scrive(*a,**k):
        ma=k.pop('mano',None); ca=k.pop('cambi',()); to=k.pop('tocchi',()); ink=k.pop('inchiostro',INCHIOSTRO18); pe=k.pop('penna',None); k.setdefault('vero','superfici')
        if globals().get('LEZ') in MANO_LEZ18:
            if 'G' in k: k['G']=inchiostro18(k['G'],ink)
            else: a=a[:3]+(inchiostro18(a[3],ink),)+a[4:]
        d=_scrive_18(*a,**k)
        for m_ in {s_.material for o in d['mobili'] if pe and o.get('nome')=='penna9' for s_ in o.material_slots if s_.material and s_.material.name.startswith('biro_c')}: next(q for q in m_.node_tree.nodes if q.type=='BSDF_PRINCIPLED').inputs['Base Color'].default_value=(*pe,1)
        return mano_sulla_penna18(d,cambi=ca,tocchi=to) if (ma if ma is not None else globals().get('LEZ') in MANO_LEZ18) else d
    scrive.fogli18=1; g['scrive']=scrive

MANO_LEZ18=('N16','O01','O02','O03')
INCHIOSTRO18=(18,40,120)
def inchiostro18(G,c=INCHIOSTRO18): return [g if g[0]=='e' or g[-2]==(250,249,245) else tuple(g[:-2])+(c,g[-1]) for g in G]
def tocco18(L,i,b):
    def arco(p,q,u,h): p,q=np.array(p,float),np.array(q,float); r=p+(q-p)*sm(u); r[1]=(p[1]+(q[1]-p[1])*(sm(min(1.,1.8*u)) if q[1]>p[1] else sm(max(0.,(u-.45)/.55))))+h*math.sin(math.pi*u); return r
    C=[]
    for t in sorted(L): C[-1].append(t) if C and t[0]-C[-1][-1][0]<12 else C.append([t])
    for c in C:
        a,z=c[0][0]-4.6,c[-1][0]+6.2
        if not a<i<z: continue
        if i<c[0][0]: return arco(b,c[0][1],(i-a)/4.6,1.2)
        for k,(t,P) in enumerate(c):
            if t<=i<=t+1.: return np.array(P,float)
            if k+1<len(c) and i<c[k+1][0]: return arco(P,c[k+1][1],(i-t-1.)/(c[k+1][0]-t-1.),.9)
        return arco(c[-1][1],b,(i-c[-1][0]-1.)/5.2,1.2)
def mano_sulla_penna18(d,giu=(.80,-.58,.15),dist=3.5,r=.42,braccio=(.55,.10,.83),cambi=(),mano1=None,tocchi=()):


    pe=[o for o in d['mobili'] if o.get('nome')=='penna9']; pp=pe[0].parent; d['anim'](0); bpy.context.view_layer.update(); M0=pp.matrix_world.copy(); t=M0.translation; a=M0.to_3x3()@Vector((0,0,1)); HH=[]
    for k in range(len(cambi)+1):
        H=mano1 if mano1 is not None and not k else _M18['grana_ferma'](_M18['Mano']('right',k=K)); k and _MT['_nuda_mt'](H,cambi[k-1][2]); scrive18(H,np.array((t.x,t.z,-t.y))/K,np.array((a.x,a.z,-a.y)),giu,dist,r,braccio); H.mo.parent=pp; H.mo.matrix_parent_inverse=M0.inverted(); HH.append(H)
        for o in H.O: o['nome']='penna9'
    base=d['anim']
    def anim(f):
        base(f); i=f/1.25; v=0.; chi=0
        for k,(a_,b_,_) in enumerate(cambi): m_=(a_+b_)/2.; chi=k+1 if i>=m_ else chi; v=max(v,sm(fra(i,a_,m_)) if i<m_ else 1-sm(fra(i,m_,b_)))
        if v>0: pp.matrix_world=Matrix.Translation(v3(17.*v,9.*v,25.*v))@pp.matrix_world
        if tocchi:
            t_=pp.matrix_world.translation; q=tocco18(tocchi,i,np.array((t_.x,t_.z,-t_.y))/K)
            if q is not None: M_=pp.matrix_world.copy(); M_.translation=v3(*q); pp.matrix_world=M_
        for k,H in enumerate(HH): H.mo.hide_render=k!=chi
    if cambi or tocchi: d['anim']=anim; anim(0)
    d['mobili']=list(d['mobili'])+[o for H in HH for o in H.O]; d['mano_penna']=1; d['fuori_no']=tuple(d.get('fuori_no') or ())+('penna9',); return d
veste_fogli18()
if 'fai_penna' in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/mano_penna.py').read(),'mano_penna.py','exec'),globals())
def penna_a_riposo18(f,n,F,x,y,che='scrive',dopo=6.25,**tinta):
    g=globals(); s0=g[che]; G2=lambda G: posa_penna18(inchiostro18([(q[0],q[1]+dopo,q[2]+dopo)+tuple(q[3:]) for q in G]),F,x,y)
    def s1(_,*a,**k):
        k.update(tinta)
        if 'G' in k: k['G']=G2(k['G'])
        elif 'gesti' in k: k['gesti']=G2(k['gesti'])
        else: a=a[:2]+(G2(a[2]),)+a[3:]
        return s0(n,*a,**k)
    g[che]=s1
    try: d=f()
    finally: g[che]=s0
    d.setdefault('vero','superfici'); return d if d.get('mano_penna') or g.get('LEZ') not in MANO_LEZ18 else mano_sulla_penna18(d)
# ---------- gli aiuti per le mani (gli stessi di O01, che si carica dopo): una presa che segue il pezzo. M: come si è mosso il pezzo (cm); via: quanto la mano è lontana; apre: quanto le dita sono aperte
tra18,rot18,APRE18=_M18['tra'],_M18['rot'],_M18['APRE10']
class Presa18:
    def __init__(s,lato,T0,ct=None,sdf=None,go=(0,0,0),da=(0,0,1),presa=None,**k):
        s.H=Man18(lato); s.go=np.array(go,float); s.da=np.array(da,float)/np.linalg.norm(da); s.O=s.H.O
        if presa: s.g,s.T=s.H.pugno(*presa,**k)
        else: s.g,s.T=s.H.prendi({a:(np.array(b,float),np.array(c,float)) for a,(b,c) in ct.items()},T0(s.H),sdf,go=s.go,**k)
    def posa(s,M=None,via=0.,apre=0.,segue=.5): T=np.array((np.eye(4) if M is None else M)@s.T); d=T[:3,3]-s.T[:3,3]; T[:3,3]+=s.da*via; s.H.posa(s.g+APRE18*apre,T,s.go+d*segue+s.da*via*.8)
def fermo18(p,n): p=np.array(p,float); n=np.array(n,float)/np.linalg.norm(n); return lambda P:(P-p)@n
def zona3d18(nome,*P): o=oggetto('zona9',[tuple(v3(*p)) for p in P],[(0,1,2,3)],None,False); o['nome']=nome; o['zona']=1; o.hide_render=True; return o
def cam18(k,s): return eval(os.environ.get(k,s))
def disco18(nome,c,r,m,chi,n=96):
    A=[2*math.pi*i/n for i in range(n)]; o=oggetto(nome,[tuple(v3(c[0]+r*math.cos(a),c[1]+r*math.sin(a),c[2])) for a in A],[tuple(range(n))],m,False); u=o.data.uv_layers.new(name='UV'); L=np.empty(n,int); o.data.loops.foreach_get('vertex_index',L); u.data.foreach_set('uv',np.array([(.5+.5*math.cos(A[j]),.5+.5*math.sin(A[j])) for j in L]).ravel()); o['nome']=chi; return o
def carta_img18(nome,I,r=.55):
    f=Figura(nome,I.width,I.height); m=bpy.data.materials.new(nome+'_m'); n=N(m); n.su('Roughness',r); t=f.nodo(n('ShaderNodeTexImage',extension='EXTEND')); n.su('Base Color',t.outputs[0]); f.metti(I,'fissa'); return m
# ---------- la mano che scrive: come scrive(), ma la penna la tiene una mano. arriva e parte: (da, a) in fotogrammi girati

def scrive_mano_intera18(n,C,B,G,k,H,arriva,parte,of=(22.,7.,26.),giu=(.80,-.58,.15),dist=3.5,braccio=(.55,.10,.83)):
    _M18['grana_ferma'](H); d=scrive(n,C,B,G,mano=False,**k); base=d['anim']; pe=[o for o in d['mobili'] if o is not C.o]; pp=pe[0].parent; a,b=math.radians(42),math.radians(-46); ax=np.array((math.sin(a)*math.cos(b),math.cos(a),-math.sin(a)*math.sin(b))); W=C.ppc
    def anim(f):
        i=f/1.25; base(f); (x,y),su=penna_su_gesti(G,f); v=(1-sm(fra(i,*arriva)))+sm(fra(i,*parte)); q=np.array(of)*v; pp.matrix_world=Matrix.Translation(v3(*q))@pp.matrix_world; scrive18(H,np.array(C.dove(x*W,y*W))+np.array((0,su,0))+q,ax,giu,dist,.42,braccio)
    sc=d.pop('schermo'); d.update(anim=anim,mobili=[C.o]+pe+H.O,fuori_no=('mano','penna9'),lastra=44,**solo_bozza18(schermo=sc)); return d
def scrive_mano18(n,C,B,G,k,H,arriva,parte,of=(22.,7.,26.),giu=(.80,-.58,.15),dist=3.5,braccio=(.55,.10,.83)):
    if globals().get('LEZ') not in MANO_LEZ18: return scrive_mano_intera18(n,C,B,G,k,H,arriva,parte,of,giu,dist,braccio)

    d=mano_sulla_penna18(scrive(n,C,B,G,mano=False,**k),giu,dist,.42,braccio,mano1=_M18['grana_ferma'](H)); base=d['anim']; pp=next(o for o in d['mobili'] if o.get('nome')=='penna9').parent
    def anim(f):
        i=f/1.25; base(f); v=(1-sm(fra(i,*arriva)))+sm(fra(i,*parte)); q=np.array(of)*v; pp.matrix_world=Matrix.Translation(v3(*q))@pp.matrix_world
    d.update(anim=anim); return d
# ---------- la mano con il telefono: la fa lezioni/comuni/mano_telefono.py (chat_mano, telefono_mano, TelefonoInMano). La usano anche O01, O02 e O03, che caricano questo file
if 'chat_mano' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/mano_telefono.py').read(),'mano_telefono.py','exec'),globals())
# ---------- 9. Il manometro da vicino: 3,1 bar con la pompa che gira, e la lancetta che scende quando si ferma. All'indietro è la pompa che riparte

QC18=(-14.35,104.,38.645)
def quadrante18(q=1000,rc=2.88):
    I=Image.new('RGB',(q,q),(248,248,244)); d=ImageDraw.Draw(I); W=q/2/rc; p=lambda r,a: (q/2+r*W*math.cos(a),q/2-r*W*math.sin(a))
    for k in range(61): a=math.radians(225-4.5*k); d.line((*p(1.74 if k%10==0 else 1.92 if k%5==0 else 2.02,a),*p(2.20,a)),fill=(22,25,30),width=11 if k%10==0 else 7 if k%5==0 else 5)
    for k in range(7): a=math.radians(225-45*k); d.text(p(2.53,a),str(k),font=car('stb',.56*W),fill=(22,25,30),anchor='mm')
    d.text((q/2,q/2+1.15*W),'bar',font=car('stb',.52*W),fill=(22,25,30),anchor='mm'); return I
@ripresa
def n16_pressione():
    Z=pompa7(cam18('CAM16P','((-12.4,106.4,66.0),(-14.35,103.9,38.6),60,11,(-14.35,104,38.7))')); I=quadrante18(); [x.__setattr__('hide_render',True) for x in Z.oggetti('p.man_m') if x.material_slots[0].material.name.startswith('vetro')]; o=disco18('quadrante18',QC18,2.88,carta_img18('quad18',I),'quadrante18'); L=Z.oggetti('p.man_m.lancetta'); bpy.context.view_layer.update()
    V=np.concatenate([np.array([tuple(x.matrix_world@v.co) for v in x.data.vertices]) for x in L])/K; V=np.c_[V[:,0]-QC18[0],V[:,2]-QC18[1]]; u=V[np.argmax((V**2).sum(1))]; a0=math.atan2(u[1],u[0])
    def anim(f): i=f/1.25; b=3.1*(1-sm(fra(i,1.5,14.5))); gira_p(Z,'p.man_m.lancetta',(QC18[0],QC18[1],38.72),(0,0,1),math.radians(225-45*b)-a0)
    return dict(n=21,anim=anim,camp=10,lastra=80,mobili=L,mar=.02,**solo_bozza18(schermo=dict(o=o,img=lambda f: I)))
# ---------- 10. Fermarla davvero: la mano gira la manopola del quadro verso sinistra, la luce verde si spegne, il lucchetto rosso passa nel buco della manopola, e la chiave va via. La luce rossa resta spenta sempre: si accende solo per un guasto

CMN18=np.array((120.,130.,-26.))
class Lucch18:
    H=3.4; ARCO=3.3
    def __init__(s,chi='lucchetto',chi_k='chiave18'):
        ro=me18('plast_l18',c=(.46,.020,.014),r=.40,coat=.2); ac=me18('acc_l18',c=(.70,.71,.73),m=1.,r=.16); ot=me18('ott_l18',c=(.60,.43,.16),m=1.,r=.26); h,a=s.H,s.ARCO
        c=scatola('luc_corpo',tuple(v3(0,-h/2,0)),(3.8*K,1.5*K,h*K),ro,.028); f=cil('luc_fondo',[(.001,-h-.10),(.78,-h-.10),(.84,-h-.04),(.84,-h+.1),(.001,-h+.1)],ot,48); s.corpo=[c,f]
        P=[(-1.25,-.9,0)]+[(-1.25,y,0) for y in np.linspace(-.6,a-.2,8)]+[(-1.25*math.cos(t),a+1.25*math.sin(t),0) for t in np.linspace(0,math.pi,17)]+[(1.25,y,0) for y in np.linspace(a-.2,-2.2,10)]; t_=tubo([v3(*p) for p in P],.27*K,24,ac,'luc_arco'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=20,v_segments=12,radius=.27*K); me=bpy.data.meshes.new('luc_punta'); bm.to_mesh(me); bm.free(); me.materials.append(ac); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); u=bpy.data.objects.new('luc_punta',me); bpy.context.scene.collection.objects.link(u); u.location=v3(-1.25,-.9,0); s.arco=[t_,u]
        r=cil('chi_anello',[(.42,-.11),(1.04,-.11),(1.08,-.07),(1.08,.07),(1.04,.11),(.42,.11)],ot,48,True); r.matrix_world=nel18(tra18(0,-h-1.75,0)@rot18((1,0,0),90)); g=scatola('chi_lama',tuple(v3(0,-h+.35,0)),(.62*K,.19*K,2.5*K),ot,.004); s.chiave=[r,g]; [o.__setitem__('nome',chi) for o in s.corpo+s.arco]; [o.__setitem__('nome',chi_k) for o in s.chiave]; bpy.context.view_layer.update(); s.O=s.corpo+s.arco+s.chiave; s.B={o:o.matrix_world.copy() for o in s.O}
    def posa(s,arco,corpo,chiave): [o.__setattr__('matrix_world',nel18(M)@s.B[o]) for L,M in ((s.arco,arco),(s.corpo,corpo),(s.chiave,chiave)) for o in L]
def buca18(o,p,asse,r,l=6.):
    ta=cil('taglio18',[(.001,-l/2),(r,-l/2),(r,l/2),(.001,l/2)],o.data.materials[0],40); a=Vector(asse).normalized(); q=Vector((0,1,0)).rotation_difference(a).to_matrix().to_4x4(); ta.matrix_world=nel18(tra18(*p)@np.array(q)); m=o.modifiers.new('buco','BOOLEAN'); m.object=ta; m.operation='DIFFERENCE'; m.solver='EXACT'; bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data=me; bpy.data.objects.remove(ta); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=.55)
def quadro18(Z):
    c=CMN18; bpy.context.view_layer.update()
    for o in Z.oggetti('p.sezionatore'):
        if max((o.matrix_world@v.co).z for v in o.data.vertices)/K>133: o.hide_render=True; o['nome']='vecchia18'
    b=scatola('manopola18',tuple(v3(*c)),(2.*K,2.4*K,7.4*K),me18('plast_l18',c=(.46,.020,.014),r=.40,coat=.2),.034); b['nome']='p.sezionatore'; bpy.context.view_layer.update(); buca18(b,(120,130-2.75,-25.95),(1,0,0),.40); B0=b.matrix_world.copy()
    for t,x,y in (('I',120,134.02),('O',115.98,130)): e=testo_su(t,.62,(.03,.03,.035),'p.quadro'); e.rotation_euler=(math.pi/2,0,0); e.location=v3(x,y,-27.26)
    acc=[o for o in Z.oggetti('p.quadro') if any(s.material and s.material.name.startswith('led_') for s in o.material_slots)]; L=[]
    for o in acc: k=o.copy(); bpy.context.scene.collection.objects.link(k); v='verde' in o.material_slots[0].material.name; k.material_slots[0].link='OBJECT'; k.material_slots[0].material=me18('spenta_v18' if v else 'spenta_r18',c=(.010,.060,.018) if v else (.085,.008,.006),r=.16,coat=.5); o['nome']=k['nome']='luci18' if v else 'lucer18'; L.append((o,k,v))
    def luci(on): [(setattr(o,'hide_render',not(on and v)),setattr(k,'hide_render',bool(on and v))) for o,k,v in L]
    def gira(t): Mk=rot18((0,0,1),90*t,c); b.matrix_world=nel18(Mk)@B0; gira_p(Z,'p.sezionatore',tuple(c),(0,0,1),math.radians(90)*t); return Mk
    return gira,luci,[b]+Z.oggetti('p.sezionatore')+[o for x in L for o in x[:2]]
# ---------- 10a. Tutta la pompa, da lontano. fermi: 0 (gira: luce verde accesa), 1 (ferma: manopola di traverso, luci spente, lucchetto messo; le due leve lungo il tubo), 2 (come 1, ma con le due leve di traverso: l'acqua è chiusa)
@ripresa
def n16_sala():
    Z=pompa7(((120,170,320),(14,88,0),32,9,(14,88,10))); gira,luci,mo=quadro18(Z); L=Lucch18(); M0=tra18(124.0,127.8,-25.95); L.posa(M0,M0,M0)
    Z.libera('p.valv_m.leva') if Z.P['p.valv_m.leva'].parent is not None else None
    def anim(f): st=f/1.25>.5; ch=math.radians(-90. if f/1.25>1.5 else 0.); gira_p(Z,'p.valv_m.leva',tuple(PV16),(0,0,1),ch); gira_p(Z,'p.valv_a.leva',tuple(PVA18),(0,1,0),ch); gira(1. if st else 0.); luci(not st); [setattr(o,'hide_render',not st) for o in L.O]; [setattr(o,'hide_render',True) for o in L.chiave]
    return dict(n=3,anim=anim,camp=20,lastra=92,mobili=mo+L.O+Z.oggetti('p.valv_m.leva','p.valv_a.leva'),mar=.02)
@ripresa
def n16_ferma():
    Z=pompa7(cam18('CAM16F','((103,137,45),(121,123.6,-27),50,10,(121.5,128,-25))')); q=lambda i,a,b: sm(fra(i,a,b)); c=CMN18; gira,luci,mo=quadro18(Z)
    L=Lucch18(); M0=tra18(124.0,127.8,-25.95); pan=fermo18((0,0,-28),(0,0,1))
    pz=np.array((120.,128.2,-25.1)); GA,GB=np.array((131.,95.,26.)),np.array((156.,125.,26.)); DA=np.array((.36,-.52,.77)); DB=np.array((.80,-.20,.56))
    H=Presa18('right',lambda m: palmo18(m,(0,.60,-.80),(0,-.80,-.60),pz+(0,-3.4,7.6)),{'t':(pz+(-1.,.0,0),(1,0,0)),'i':(pz+(1.,.7,0),(-1,0,0)),'m':(pz+(1.,-.9,.1),(-1,0,0))},unione18(scatola_sdf18(c,(1.,3.7,1.2)),pan,tronco18(c+(0,0,-1.3),(0,0,1),2.6,0,1.1)),go=GA,g0=np.array([-6,42,30,24, -4,50,55,18, -6,40,46,26, 0,48,54,32, 18,16,-4,20,8],float),dice='la manopola',polso=60.)
    co=M0[:3,3]; cb=co+(0,-1.7,0); G1=np.array((140,99,24.))
    lu=H.H.prendi({'t':(cb+(-1.9,-.4,.2),(1,0,0)),'i':(cb+(1.9,.3,0),(-1,0,0)),'m':(cb+(1.9,-1.1,.3),(-1,0,0))},palmo18(H.H,(0,.60,-.80),(0,-.80,-.60),cb+(0,-2.8,7.9)),unione18(scatola_sdf18(cb,(1.9,1.7,.75)),pan,tronco18((120,130,-27.9),(0,0,1),4.6,0,.6)),go=G1,dice='il lucchetto',polso=60.)
    ck=co+(0,-Lucch18.H-1.75,0); ch=H.H.prendi({'t':(ck+(-1.07,-.2,0),(1,0,0)),'i':(ck+(1.07,.1,0),(-1,0,0))},palmo18(H.H,(0,.60,-.80),(0,-.80,-.60),ck+(0,-3.4,7.6)),unione18(tronco18(ck,(0,0,1),1.07,-.11,.11),scatola_sdf18(cb,(1.9,1.7,.75)),pan),go=G1+(0,-4,0),g0=lu[0],dice='la chiave',polso=60.)
    chiudi=np.array([0,0,0,0, 0,0,0,0, 0,16,16,8, -4,34,34,20, 0,0,0,0,0],float); lu,ch=[(g+chiudi,T) for g,T in (lu,ch)]; gu=np.array((36.,-10.,16.)); iM0=np.linalg.inv(M0)
    def anim(f):
        i=f/1.25; t=q(i,7.5,14); Mk=gira(t); luci(i<12.6)
        v=1-q(i,18.4,25); su=4.7*(1-q(i,25,28)); ps=-90*(1-q(i,28,31)); ap=1-q(i,31,32.6); tk=q(i,37,39.4); vk=q(i,39.4,45.8); Ms=tra18(*(gu*v+(0,su,0)))@M0@rot18((0,1,0),ps,(-1.25,0,0)); Mb=Ms@rot18((0,1,0),-ps,(1.25,0,0))@tra18(0,-1.1*ap,0);
        dk=np.array((0,-2.9*tk,0))+np.array((30.,-20.,30.))*vk; L.posa(Ms,Mb,tra18(*dk)@Mb); [setattr(o,'hide_render',i<18.2) for o in L.O]; [setattr(o,'hide_render',i<18.2 or i>45.6) for o in L.chiave]
        if i<18.2: T=Mk@H.T; z=DA*46*(1-q(i,.3,6.6))+DB*48*q(i,15,18.2); T[:3,3]+=z; H.H.posa(H.g+APRE18*(1-q(i,5.6,7.4)+q(i,14,15.4)),T,GA+(GB-GA)*t+z*.8)
        elif i<33.2: S=Mb@iM0; H.H.posa(lu[0],S@lu[1],G1+S[:3,3])
        elif i<36.6: H.H.posa(*passa18((i-33.2)/3.4,(lu[0],lu[1],G1),(ch[0],ch[1],G1+(0,-4,0)),arco=(2.6,-1.2,3.4),apre=.9))
        else: H.H.posa(ch[0],tra18(*dk)@ch[1],G1+(0,-4,0)+dk*.9)
    return dict(n=59,anim=anim,camp=10,lastra=64,mobili=mo+L.O+H.O,mar=.02,fuori_no=('mano','lucchetto','chiave18'))
# ---------- 11. Le gocce, a pompa ferma: la barra rallenta e si ferma (12), la torcia fa luce di lato sotto la tenuta (22), la carta passa sotto e si guarda: è asciutta (42)

class Torcia18:
    def __init__(s,dove,verso,go,da,en=900.,apre=44.,palmo=(-.42,-.80,.20),lato='left'):
        s.A,s.ct=attrezzo('torcia'); s.TL=np.array(dove,float); b=np.array(verso,float)-s.TL; s.b=b=b/np.linalg.norm(b); y=-b; x=np.cross(y,(0,1,0)); x/=np.linalg.norm(x); s.M=np.eye(4); s.M[:3,:3]=np.c_[x,y,np.cross(x,y)]; s.M[:3,3]=s.TL-y*6.2; s.en=float(os.environ.get('TORCIA18',en))
        l=bpy.data.lights.new('torcia18','SPOT'); l.spot_size=math.radians(apre); l.spot_blend=.65; l.shadow_soft_size=.08; l.color=(1.,.985,.94); s.l=bpy.data.objects.new('torcia18',l); bpy.context.scene.collection.objects.link(s.l); s.l.rotation_euler=Vector(dB18(b)).to_track_quat('-Z','Y').to_euler()
        s.bo=disco18('luce_t18',(0,0,0),1.45,me18('led_t18',c=(1,.98,.92),r=.4),'torcia'); n=N(s.bo.data.materials[0]); n.su('Emission Color',(1.,.98,.90,1)); n.su('Emission Strength',6.); r=np.cross((0,1,0),b); r/=np.linalg.norm(r); s.R=np.eye(4); s.R[:3,:3]=np.c_[r,np.cross(b,r),b]
        s.H=Presa18(lato,None,presa=(s.TL+y*8.8,b,palmo,1.5),go=go,da=da); s.O=s.A.oggetti('a.torcia')+[s.bo]+s.H.O
    def posa(s,v,cm=52,accesa=True,via=False):
        d=s.H.da*cm*v; s.ct.matrix_basis=W0@Matrix((tra18(*d)@s.M).tolist()); s.l.location=v3(*(s.TL+d+s.b*.6)); s.l.data.energy=s.en*(1. if accesa and not via else 0.); s.bo.matrix_world=nel18(tra18(*(s.TL+d+s.b*.04))@s.R); s.H.posa(tra18(*d),0.,0.,1.); [setattr(o,'hide_render',via) for o in s.O]; s.bo.hide_render=via or not accesa
def anello18(L,ang,B):
    M=nel18(rot18((1,0,0),ang,(0,62,30))); [o.__setattr__('matrix_world',M@B[o]) for o in L]
@ripresa
def n16_gocce():
    Z=pompa7(cam18('CAM16G','((13,69,105),(0.6,54.6,32),50,11,(0,57,33))')); q=lambda i,a,b: sm(fra(i,a,b)); bpy.context.view_layer.update(); bb=lambda o: np.array([tuple(o.matrix_world@v.co) for v in o.data.vertices])/K; T_=[o for o in Z.oggetti('p.tenuta') if o.type=='MESH']; gi=[o for o in T_ if bb(o)[:,0].max()>0]
    pa=[(math.radians(a),x) for a in np.linspace(-26,26,12) for x in (3.52,4.48)]; ps=oggetto('segno_barra18',[tuple(v3(x,62+3.64*math.sin(a),30+3.64*math.cos(a))) for a,x in pa],[(2*k,2*k+1,2*k+3,2*k+2) for k in range(11)],me18('vern_n18',c=(.92,.86,.62),r=.5),False); ps['nome']='barra18'; [o.__setitem__('nome','barra18') for o in gi if bb(o)[:,0].min()>3.4]; gi.append(ps); bpy.context.view_layer.update(); BG={o:o.matrix_world.copy() for o in gi}
    To=Torcia18((-8.0,52.6,45.5),(-.8,57.0,30.5),(-46,22,84),(-.62,-.50,.60)); A1,S=To.A,To.H

    A2,cc=attrezzo('carta'); XC=.5; pc=np.array((XC,56.72,31.6)); Mc0=tra18(*pc)@rot18((1,0,0),4)@tra18(0,-.53,0)
    ost=unione18(tronco18((-20,62,30),(1,0,0),8.,0,16),tronco18((-3.5,62,30),(1,0,0),4.6,0,3.),tronco18((-1.3,62,30),(1,0,0),3.75,0,5.8),tronco18((5,62,30),(1,0,0),9.05,0,26),scatola_sdf18((10,50,38),(2,7,.5)),scatola_sdf18(pc,(2.85,.58,5.7)))
    D=Presa18('right',lambda m: palmo18(m,(-.10,.24,-.96),(.10,.96,.24),(XC+1.2,52.2,41.6)),{'t':((XC+1.7,57.32,36.4),(0,-1,0)),'i':((XC+1.9,56.12,32.4),(0,1,0)),'m':((XC+.4,56.12,31.8),(0,1,0)),'a':((XC-1.3,56.12,32.6),(0,1,0))},ost,go=(26,28,88),da=(.50,-.46,.73),g0=np.array([0,4,8,5, 0,4,8,5, 0,6,10,6, 0,62,76,44, 10,14,0,16,12],float),dice='la carta',polso=60.)

    cc.matrix_basis=W0@Matrix(Mc0.tolist())@Matrix.Diagonal((.62,1,1,1)); bpy.context.view_layer.update(); TC=bvh_mondo([o for o in A2.oggetti('a.carta') if o.type=='MESH']); g_=np.random.default_rng(5); BA=[]
    for nm,r_,co,al in (('bagnatob18',1.55,(.50,.51,.50),.022),('bagnato18',1.18,(.25,.27,.28),.034)):
        m_=me18(nm+'_m',c=co,r=.20,coat=.6); n_=44; ra=1+.16*np.interp(np.linspace(0,9,n_,endpoint=False),range(10),(lambda z: np.r_[z,z[:1]])(g_.normal(size=9))); P_=[]
        for k in range(n_*3+1):
            j,w=(divmod(k,n_) if k<n_*3 else (0,0)); r=0. if k==n_*3 else r_*ra[w]*(3-j)/3.; x,z=pc[0]+.1+r*math.cos(2*math.pi*w/n_),pc[2]-1.7+r*1.15*math.sin(2*math.pi*w/n_); h=TC.ray_cast(v3(x,pc[1]+6,z),Vector((0,0,-1)),12)[0]; P_.append((x,(h.z/K if h else pc[1]+.5)+al,z))
        F_=[(j*n_+w,j*n_+(w+1)%n_,(j+1)*n_+(w+1)%n_,(j+1)*n_+w) for j in range(2) for w in range(n_)]+[(2*n_+w,2*n_+(w+1)%n_,3*n_) for w in range(n_)]; o_=oggetto(nm,[tuple(v3(*p)) for p in P_],F_,m_,True); o_['nome']='bagnato18'; BA.append(o_)
    bpy.context.view_layer.update(); BB={o:o.matrix_world.copy() for o in BA}

    FI=filo(26,16,nome='filo18'); FI[0]['nome']='filo18'; TT=bvh_mondo(T_); V=np.concatenate([bb(o) for o in T_ if len(o.data.vertices)]); xt,zt=float(V[:,0].min()+1.3),float(-(V[:,1].min()+V[:,1].max())/2); h=TT.ray_cast(v3(xt,20,zt),Vector((0,0,1)),60)[0]; y0=(h.z/K if h else 57.); hb=bvh_mondo([o for o in bpy.context.scene.objects if o.type=='MESH' and not o.hide_render and o.get('nome') not in ('mano','carta','torcia','filo18','bagnato18','zona9')]).ray_cast(v3(xt,y0-2.5,zt),Vector((0,0,-1)),60)[0]; yb=hb.z/K if hb else y0-24.
    n_=60; rp=1+.16*np.interp(np.linspace(0,11,n_,endpoint=False),range(12),(lambda z: np.r_[z,z[:1]])(np.random.default_rng(9).normal(size=11))); po=oggetto('pozza18',[tuple(v3(rp[k]*math.cos(2*math.pi*k/n_),0,rp[k]*math.sin(2*math.pi*k/n_))) for k in range(n_)],[tuple(range(n_))],me18('pozza_m18',c=(.045,.10,.20),r=.03,coat=1.,spec=.8),False); po['nome']='filo18'
    if os.environ.get('DIMMI18'): print('filo18',round(xt,2),round(y0,2),round(zt,2),'cade su',round(yb,2),flush=True)
    def anim(f):
        i=f/1.25; u=min(i,11.); anello18(gi,-52.*(u-u*u/22.),BG); via=i>47.; w_=fra(i,48.6,54.); getto_dritto_posa(FI,(xt*K,-zt*K,(y0+.10)*K),(y0+(yb-y0)*max(.02,w_)**1.6)*K,.030 if i>=48.6 else 0.,f*1.1,testa=1,coda=0,strozza=.36,trem=.12); r_=.3+4.6*q(i,53.6,61.5); po.hide_render=i<53.8; po.matrix_world=Matrix.Translation(v3(xt,yb+.03,zt))@Matrix.Diagonal((r_,r_*.8,1.,1.))
        To.posa(1-q(i,12.4,20.5),52,i>=13,i<12.3)

        w=1-q(i,22.4,28.6); su=q(i,28.4,30.); vi=q(i,35.,41.5); x=(1.15*math.sin((i-30.)/4.4*2*math.pi) if 30<=i<=34.4 else 0.); p=np.array((x,-2.2*(1-su)-2.2*q(i,34.3,35.6),0.)); p=p+np.array((9.,-24.,40.))*w
        M=tra18(*p); 
        if vi>0: e=q(i,35.6,41.5); M=tra18(*(np.array((10.8,1.6,23.))*e+(0,0,3*vi)))@M@rot18((1,0,0),62*e,pc+(0,0,4.))
        cc.matrix_basis=W0@Matrix((M@Mc0).tolist())@Matrix.Diagonal((.62,1,1,1)); D.posa(M,0.,0.,.75); [setattr(o,'hide_render',i<22.2 or via) for o in A2.oggetti('a.carta')+D.O]; [(setattr(o,'hide_render',i<43.6 or via),setattr(o,'matrix_world',nel18(M)@BB[o])) for o in BA]
    return dict(n=77,anim=anim,camp=10,lastra=64,mobili=gi+T_+To.O+A2.oggetti('a.carta')+D.O+BA+[FI[0],po],mar=.03,fuori_no=('mano','torcia','carta','bagnato18','filo18'))
# ---------- 12. Il segno, a pompa ferma: la mano con il pennarello fa un cerchio e una croce sulla testa del motore. fermi: 0 (niente segno), 26 (il segno è fatto, la mano se n'è andata)
def segno_pezzi18(nc=40,nl=9):
    m=me18('penna_n18',c=(.012,.012,.014),r=.55); u=Vector((1,0,0)); w=NOR16.cross(u).normalized(); O=[]; r=lambda P,F: O.append(oggetto('segno16',[tuple(v3(*(SEG16+u*a+w*b))) for a,b in P],F,m,False)); a0=math.radians(96)
    for k in range(nc): A=[a0+2*math.pi*(k+j/3.)/nc for j in range(4)]; r([(q*math.cos(a),q*math.sin(a)) for a in A for q in (1.02,1.26)],[(2*j,2*j+1,2*j+3,2*j+2) for j in range(3)])
    for sx,sy in ((-1,1),(1,1)):
        for k in range(nl): s0,s1=-.82+1.64*k/nl,-.82+1.64*(k+1)/nl; d=Vector((-sx,-sy)).normalized(); n=Vector((-d.y,d.x))*.115; r([(-sx*0+d.x*s*1.0*1.16+e*n.x,d.y*s*1.16+e*n.y) for s in (s0,s1) for e in (-1,1)],[(0,1,3,2)])
    [o_.__setitem__('nome','segno16') for o_ in O]; return O,a0
@ripresa
def n16_segno():
    Z=pompa7(cam18('CAM16S','((14,92,102),(38.5,66.5,44),46,12,(39.6,66.5,43))')); zona3d18('testa18',(34.2,73.6,37.5),(41.5,73.6,37.5),(41.5,58.5,43.3),(34.2,58.5,43.3)); q=lambda i,a,b: sm(fra(i,a,b)); P,a0=segno_pezzi18(); A_,pe=attrezzo('pennarello'); H=_M18['Mano']('right',k=K); u=Vector((1,0,0)); w=NOR16.cross(u).normalized(); d=(NOR16*.86+Vector((.50,.16,.02))).normalized(); d0=.95
    def punta(i):
        r2=math.sqrt(.5); l=lambda k,e: Vector((-e*r2,-r2))*(-d0+2*d0*k)
        if i<13.2: k=q(i,5.6,13.2)*.35+.65*fra(i,5.6,13.2); a=a0+2*math.pi*k; return Vector((1.14*math.cos(a),1.14*math.sin(a))),0.,40*k
        if i<14.4: k=q(i,13.2,14.4); a=Vector((1.14*math.cos(a0),1.14*math.sin(a0))); return a.lerp(l(0,-1),k),.7*math.sin(math.pi*k),40
        if i<16.2: k=fra(i,14.4,16.2); return l(k,-1),0.,40+9*k
        if i<17.6: k=q(i,16.2,17.6); return l(1,-1).lerp(l(0,1),k),.8*math.sin(math.pi*k),49
        k=fra(i,17.6,19.4); return l(k,1),0.,49+9*k
    def anim(f):
        i=f/1.25; (a,b),su,n=punta(i); v=(1-q(i,.4,5.4))+q(i,19.8,26); p=SEG16+u*a+w*b+NOR16*(.04+su)+Vector((34,-22,26))*v; R=Vector((0,1,0)).rotation_difference(d).to_matrix().to_4x4(); R.translation=p; pe.matrix_basis=W0@R; scrive18(H,p,d,(.25,-.92,.30),6.3,.62,(.62,-.50,.60)); [setattr(o,'hide_render',k+.5>n) for k,o in enumerate(P)]
    return dict(n=33,anim=anim,camp=10,lastra=64,mobili=P+A_.oggetti('a.pennarello')+H.O,mar=.02,fuori_no=('mano','pennarello'))
# ---------- 13. La seconda valvola, quella blu: sta sdraiata lungo il tubo. La mano la spinge verso il muro (chiusa, 16) e la riporta lungo il tubo (32)
PVA18=np.array((-70.,73.3,30.))
class LevaBlu18:
    ANG=(0.,-30.,-60.,-90.)
    def __init__(s,r=21.,largo=3.15,go=(-110,100,100)):
        s.H=Man18('right'); s.O=s.H.O; s.go=np.array(go,float); s.P=[]; T=None; g=None
        for a in s.ANG:
            R=rot18((0,1,0),a,PVA18); e=R[:3,:3]@np.array((-1.,0,0)); n=R[:3,:3]@np.array((0,0,1.)); c=PVA18+e*r; f=lambda P,R=R: scatola_sdf18(PVA18+(-13.5,0,0),(14.,.75,largo))((np.linalg.inv(R)@np.c_[P,np.ones(len(P))].T).T[:,:3]); sdf=unione18(f,tronco18((-80.3,62,30),(1,0,0),10.05,0,2.2),tronco18((-61.9,62,30),(1,0,0),10.05,0,2.2),tronco18((-78,62,30),(1,0,0),5.6,0,16))
            ct={'t':(c+n*largo+e*1.2,-n),'i':(c-n*largo+e*2.4,n),'m':(c-n*largo+e*.3,n),'a':(c-n*largo-e*1.7,n)}; k=-a/90.
            if T is None: T0=palmo18(s.H,(.10,-.42,-.90),(0,-.90,.42),c+np.array((.6,3.4,3.0)))
            else: T0=tra18(*(c-c0))@rot18((0,1,0),-16.,c0)@T
            g,T=s.H.prendi({x:(np.array(p,float),np.array(d,float)) for x,(p,d) in ct.items()},T0,sdf,go=s.go+(c-PVA18)*.35,g0=g,dice='la leva blu %d'%a,polso=62.,prove=2); s.P.append((g,T,s.go+(c-PVA18)*.35)); c0=c
    def posa(s,a,via=0.,apre=0.,da=(-.55,.40,.73)):
        k=min(2.9999,max(0.,-a/30.)); j=int(k); u=k-j; A,B=s.P[j],s.P[j+1]; g=A[0]*(1-u)+B[0]*u; T=_M18['slerpT'](A[1],B[1],u); go=A[2]*(1-u)+B[2]*u; d=np.array(da,float); d/=np.linalg.norm(d); T=T.copy(); T[:3,3]+=d*via; s.H.posa(g+APRE18*apre,T,go+d*via*.8)
@ripresa
def n16_valvola2():
    Z=pompa7(cam18('CAM16B','((-40,158,92),(-82,72,24),46,12,(-84,76,26))')); q=lambda i,a,b: sm(fra(i,a,b)); H=LevaBlu18()
    def anim(f): i=f/1.25; a=-90*(q(i,8,16)-q(i,17.5,25.5)); gira_p(Z,'p.valv_a.leva',tuple(PVA18),(0,1,0),math.radians(a)); H.posa(a,70*(1-q(i,.4,6.8))+74*q(i,26.8,33.6),1-q(i,5.8,7.6)+q(i,25.7,27.4))
    return dict(n=43,anim=anim,camp=10,lastra=64,mobili=Z.oggetti('p.valv_a.leva')+H.O,mar=.02,fuori_no=('mano','p.valv_a.leva'))
# ---------- 1. Gli attrezzi, uno per uno: 0 fermi, poi 6 termometro, 18 pennarello, 30 torcia, 42 carta, 54 lucchetto, 66 la tavoletta con i fogli, il libretto della pompa e i guanti (72 è la fine)
def grilletto18():
    o=scatola('grill18',tuple(v3(0,0,0)),(.86*K,2.0*K,.72*K),me18('grill_m18',c=(.50,.022,.012),r=.36,coat=.2),.022); o['nome']='grilletto18'; return o,tra18(0,8.55,4.05)@rot18((1,0,0),16)
def termo_fila18(): _,c=attrezzo('termometro'); c.matrix_basis=W0; o,M=grilletto18(); o.parent=c; o.matrix_parent_inverse=Matrix.Identity(4); o.matrix_basis=Matrix(M.tolist())@W0.inverted()
def segno_muro18(q,r=2.4):
    m=me18('penna_n18',c=(.012,.012,.014),r=.55); O=[]; fa=lambda P,F: O.append(oggetto('segnom18',[tuple(v3(q[0]+a,q[1]+b,q[2]+.07)) for a,b in P],F,m,False)); n=56; fa([(k*r*math.cos(2*math.pi*i/n),k*r*math.sin(2*math.pi*i/n)) for i in range(n) for k in (.90,1.06)],[(2*i,2*i+1,(2*i+3)%(2*n),(2*i+2)%(2*n)) for i in range(n)]); w=.085*r; [fa([(a*.60*r-s_*b*w,s_*a*.60*r+b*w) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3)]) for s_ in (1,-1)]; [o.__setitem__('nome','segnom18') for o in O]; return O
def libretto_fila18():
    C=Foglio(14.8,21.,0,0,0,y=.62,ppc=44,seme=5,nome='libretto18',ruga=.12); W=44; I=C.vuoto((236,240,243)); d=ImageDraw.Draw(I); b1,b2,b3=(24,74,104),(120,142,158),(206,152,40); d.rectangle((0,0,14.8*W,6.4*W),fill=b1); stampa18(d,W,1.2,1.4,'POMPA 1',2.0,'stb',(255,255,255)); stampa18(d,W,1.2,4.2,'Libretto di uso e manutenzione',.86,'st',(222,234,242)); R=lambda *q,c=b2: d.rounded_rectangle(tuple(v*W for v in q),10,fill=c); R(1.6,16.2,13.2,17.4,c=b1); R(7.4,10.6,12.6,16.2); [R(7.4+.75*k,10.6,7.4+.75*k+.18,16.2,c=(96,116,130)) for k in range(1,7)]; R(5.2,12.2,7.4,14.8,c=b3); d.ellipse((1.8*W,11.0*W,5.8*W,16.2*W),fill=b1); R(2.9,8.2,4.7,11.8,c=b1); stampa18(d,W,1.2,18.6,'tenere vicino alla pompa',.74,'st',(90,100,110)); C.mostra(I)
    b=scatola('lib_pagine',tuple(v3(0,.30,0)),(14.6*K,20.8*K,.58*K),me18('carta_lib18',c=(.80,.79,.75),r=.8),.01); b['nome']='libretto18'
def lucch_fila18(): L=Lucch18(); I=np.eye(4); L.posa(I,I,I)
def tavoletta18():
    cartellina(0,0,0); C=Foglio(21,29.7,0,.8,0,y=.36,ppc=30,seme=4,nome='tavoletta16',ruga=.3); W=30; B=C.vuoto(); d=ImageDraw.Draw(B); d.rectangle((0,0,21*W,.55*W),fill=(24,74,104)); stampa18(d,W,1.4,1.9,'Rapporto di manutenzione',1.15,'stb',NERO); [filo18(d,W,x,x+w,5.35) for x,w in ((1.4,6.0),(8.2,4.8),(14.0,5.6))]; X=(1.0,5.6,9.0,12.6,18.4,20.1); griglia18(d,W,X,[6.0,7.0]+[7.0+1.5*k for k in range(1,9)],('CHE COSA','NUMERO','LIMITE','CHE COSA FACCIO',''),.60); C.mostra(B); P=Penna(); P.giu(3.2,9.6,62.); P.p.matrix_world=Matrix.Translation(v3(0,.42,0))@P.p.matrix_world
fila_guanti18=lambda: FATTI_FILA['guanti'][0]()
def gruppo18(*L):
    def f():
        for chi,x,z,g,k,*al in L:
            prima=set(bpy.data.objects); chi() if callable(chi) else attrezzo(chi)[1].__setattr__('matrix_basis',W0.copy()); N_=[o for o in bpy.data.objects if o not in prima]; bpy.context.view_layer.update(); V=np.concatenate([np.array([tuple(o.matrix_world@Vector(c)) for c in o.bound_box]) for o in N_ if o.type=='MESH' and not o.hide_render])/K; a,b=V.min(0),V.max(0); c=(a+b)/2; e=bpy.data.objects.new('gruppo18',None); bpy.context.scene.collection.objects.link(e); su=b[2]-a[2]; lu=b[1]-a[1]; R=Matrix.Rotation(math.radians(90),4,'X') if su>max(b[0]-a[0],lu)*1.3 else Matrix.Identity(4)
            M=Matrix.Translation(v3(x,al[0] if al else 0,z))@Matrix.Rotation(math.radians(g),4,'Z')@R@Matrix.Scale(k,4)@Matrix.Translation(Vector((-c[0]*K,-c[1]*K,-(a[2] if R==Matrix.Identity(4) else c[2])*K)))
            for o in N_:
                if o.parent is None or o.parent not in N_: m=o.matrix_world.copy(); o.matrix_world=M@m
            if __import__('os').environ.get('DIMMI18'): bpy.context.view_layer.update(); V=np.concatenate([np.array([tuple(o.matrix_world@v.co) for v in o.data.vertices]) for o in N_ if o.type=='MESH' and not o.hide_render])/K; print('gruppo18',chi if isinstance(chi,str) else 'guanti/bacinella','x %.1f..%.1f  z %.1f..%.1f  y %.1f..%.1f'%(V[:,0].min(),V[:,0].max(),-V[:,1].max(),-V[:,1].min(),V[:,2].min(),V[:,2].max()),flush=True)
    return f
fila_attrezzi('n16_attrezzi',[('termometro',termo_fila18),'pennarello','torcia','carta',('lucchetto',lucch_fila18,dict(lato='z',gira=0,scala=1.25)),('tavoletta16',gruppo18((tavoletta18,0,0,0,1.),(libretto_fila18,21.2,3.2,6,1.),(fila_guanti18,43.0,3.,-5,.92)),dict(gira=0,scala=.52))],dove='tavolo')
# ---------- 7. La misura: la mano porta il termometro a una spanna dal segno, l'indice preme il grilletto, e si legge 45 (24 è la fine). La pompa gira, e la protezione gialla resta montata: la mano arriva dalla parte del motore, lontana da lei. Ripresa di fianco: si vede la spanna fra il termometro e il segno
CMI18=('CAM16M','((86,103,90),(45.5,63.5,54.5),43,16,(45,67,53))')
def termo_dito18():
    T=Termo18(); T.g,T.T0=T.H.pugno(np.array(T.man)+np.array(T.asse)*1.5,-np.array(T.asse),eval(os.environ.get('PALMO18','(.93,.36,0)')),1.52); g_,Mg=grilletto18();
    g_.parent=T.c; g_.matrix_parent_inverse=Matrix.Identity(4); T.mob=T.mob+[g_]; d=Mg[:3,:3]@np.array((0,1.,0)); g0=T.g.copy(); g0[:4]=(2,34,56,26); G=[]
    for u in (0.,.34): p=(Mg@np.array((0,-.36+u,.05,1.)))[:3]; G.append(T.H.prendi({'i':(p,d)},T.T0,None,g0=g0,ferma=True,dita=5.,dice='il grilletto')[0])
    def preme(u): T.g=G[0]*(1-u)+G[1]*u; g_.matrix_basis=Matrix((Mg@tra18(0,.34*u,0)).tolist())@W0.inverted()
    def numero(t):
        I=Image.new('RGB',(300,330),(168,214,120)); d=ImageDraw.Draw(I); d.rounded_rectangle((6,6,294,324),26,outline=(96,132,66),width=5); d.text((150,118),t,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',186),fill=(18,30,12),anchor='mm'); d.text((150,262),'gradi',font=car('uib',46),fill=(38,58,26),anchor='mm'); T.ult=I; T.f.metti(I,'b'+t)
    T.numero=numero; T.ult=None; next(q for q in bpy.data.materials['laser18'].node_tree.nodes if q.type=='BSDF_PRINCIPLED').inputs['Emission Strength'].default_value=2.4
    T.preme=preme; preme(0.); return T
def laser18(T,p,n_): z=Vector(v3(*n_)).normalized(); T.l.matrix_world=Matrix.Translation(v3(*(Vector(p)+Vector(n_)*.09)))@z.to_track_quat('Z','Y').to_matrix().to_4x4()
@ripresa
def n16_misura():
    Z=pompa7(cam18(*CMI18)); segno18(); T=termo_dito18(); A_=T.dove(SEG16,Vector((.26,.05,.964)).normalized(),18.5); GO=A_.translation+Vector((.26,.05,.964))*32+Vector((9,-19,0))
    def anim(f):
        i=f/1.25; v=1-sm(fra(i,.5,13)); M=Matrix.Translation(Vector((44,-22,30))*v)@A_; T.preme(sm(fra(i,15.6,17.6))); T.posa(M,GO+Vector((44,-22,30))*v); T.numero('--' if i<18.4 else '45'); T.l.hide_render=i<16.8; laser18(T,SEG16,NOR16)
    return dict(n=31,anim=anim,camp=10,lastra=64,mobili=T.mob,mar=.02,fuori_no=('mano','termometro','numero16','laser16','grilletto18'),**solo_bozza18(schermo=dict(o=T.O[-1],img=lambda f: T.ult)))
# ---------- 7b. Il muro, visto da sopra la spalla: il termometro si gira verso il muro, il dito preme, il puntino rosso è sul muro, e si legge 18. fermi: 0 (arriva), 14 (diciotto)
CMU18=('CAM16U','((39.9,132.1,28.4),(52.1,102.1,-31.6),46,16,(53.4,106.6,-9.6))')
@ripresa
def n16_muro():
    Z=pompa7(cam18(*CMU18)); segno18(); T=termo_dito18(); q=Vector(eval(os.environ.get('QMU18','(50.5,103,-34.8)'))); PB=Vector(eval(os.environ.get('PMU18','(53.9,107.6,-15.6)'))); bpy.context.view_layer.update(); h=bvh_mondo([o for o in bpy.context.scene.objects if o.get('nome')=='muro_ind' and o.type=='MESH']).ray_cast(v3(*PB),Vector(v3(*(q-PB))).normalized(),400)[0]; q=Vector((h.x/K,h.z/K,-h.y/K)) if h else q; print('muro18',tuple(round(x,1) for x in q),flush=True) if os.environ.get('DIMMI18') else None; segno_muro18(q)
    B_=T.dove(q,(PB-q).normalized(),1.); B_.translation=PB; A_=Matrix.Translation(Vector((-9,-13,16)))@B_@Matrix.Rotation(math.radians(16),4,'X'); GO=PB+(PB-q).normalized()*32+Vector((11,-17,0))
    def anim(f):
        i=f/1.25; k=sm(fra(i,.3,7.)); T.preme(sm(fra(i,8.,9.6))); T.posa(mix18(A_,B_,k),GO); T.numero('--' if i<10.4 else '18'); T.l.hide_render=i<9.; laser18(T,q,(0,0,1)); T.l.scale=(1.6,1.6,1.6)
    return dict(n=19,anim=anim,camp=10,lastra=64,mobili=T.mob,mar=.02,fuori_no=('mano','termometro','numero16','laser16','grilletto18'),**solo_bozza18(schermo=dict(o=T.O[-1],img=lambda f: T.ult)))
# ---------- 8. La valvola: la mano prende la leva rossa, la muove di pochissimo, poi un quarto di giro verso destra, e la riporta com'era

@ripresa
def n16_valvola():
    Z=pompa7(CVA16); Z.libera('p.valv_m.leva') if Z.P['p.valv_m.leva'].parent is not None else None; H=LevaMano18(PV16,21.); q=lambda i,a,b: sm(fra(i,a,b))
    for o_ in Z.oggetti('p.valv_m'):
        if o_.name=='p_valv_m.006': o_['nome']='stelo16'
    zi=me18('zinco_n18',c=(.46,.47,.48),m=.85,r=.42); tb=cil('tubo_no18',[(3.42,0),(3.86,0),(3.86,62),(3.42,62)],zi,64,True); tb.location=v3(PV16.x,PV16.y+11.5,49.3)
    def anim(f):
        i=f/1.25; w=5.*math.sin(2*math.pi*(i-11)/4.)*min(1.,(i-11)/2.) if 11<=i<=23 else 0.; w=-abs(w) if 11<=i<=23 else 0.; g=w-90*(q(i,25,38)-q(i,41,52)); gira_p(Z,'p.valv_m.leva',tuple(PV16),(0,0,1),math.radians(g)); H.posa(g,46*(1-q(i,.5,8.5))+52*q(i,55,63.5),1-q(i,7.5,10)+q(i,52.5,55.5)); tb.hide_render=i<66.4
    return dict(n=87,anim=anim,camp=10,lastra=64,mobili=Z.oggetti('p.valv_m.leva')+H.O+[tb],mar=.02,fuori_no=('mano','p.valv_m.leva'))
# ---------- 14. Il pezzo in magazzino: la stessa scena di vere.py, ma sull'etichetta c'è «1 giorno» e non «2 ore»
@ripresa
def n16_scorta():
    tavolo_vero(((3.4,40,27),(3.2,0,-1.4),50,9,(0,.4,-1)),tazza=False); C=Foglio(21,29.7,-4.6,8.6,-1.6,ppc=48,seme=5,nome='attesa16',ruga=.6); W=C.ppc; B=C.vuoto(); d=ImageDraw.Draw(B); d.text((1.6*W,1.3*W),'Ricambio ordinato oggi',font=car('stb',1.05*W),fill=NERO); X=[1.6+i*2.45 for i in range(8)]; Y=[3.0,4.1]+[4.1+1.5*k for k in range(1,7)]; tabella(d,W,X,Y,('LUN','MAR','MER','GIO','VEN','SAB','DOM'),.62)
    for i in range(42): r,c=divmod(i,7); d.text(((X[c]+.25)*W,(Y[r+1]+.18)*W),str((i+4)%30+1),font=car('st',.60*W),fill=(96,102,108))
    G=[L_(6+i*8,11+i*8,(1.9,Y[i+1]+1.12),(18.4,Y[i+1]+.42),c=ROSSO,g=.17) for i in range(6)]+[W_(54,61,3.2,13.5,'sei settimane ferma',1.35,ROSSO,'manob')]
    ca,n=mat('cartone16',c=(.46,.31,.17),r=.86); g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeVectorMath',{0:n('ShaderNodeNewGeometry').outputs['Position'],1:(9.,9.,9.)},operation='MULTIPLY').outputs[0],'Scale':2.4,'Detail':5.}); q=n('ShaderNodeValToRGB',{0:g.outputs[0]}); e=q.color_ramp.elements; e[0].position=.2; e[0].color=(.41,.285,.165,1); e[1].position=.8; e[1].color=(.46,.325,.19,1); n.su('Base Color',q.outputs[0]); sx,sz=13.6,-1.6; R_=Matrix.Rotation(math.radians(9),4,'Z')
    b=scatola('scatola',(0,0,.36),(1.20,.92,.72),ca,.018); b.matrix_world=Matrix.Translation(v3(sx,0,sz))@R_@b.matrix_world; b['nome']='scatola'; na,_=mat('nastro16',c=(.62,.47,.27),r=.22,coat=.6); t=scatola('nastro16',(0,0,.722),(1.204,.20,.004),na,.001); t.matrix_world=Matrix.Translation(v3(sx,0,sz))@R_@t.matrix_world; t['nome']='scatola'
    for s_ in (-1,1): t=scatola('nastro16',(s_*.603,0,.60),(.004,.20,.26),na,.001); t.matrix_world=Matrix.Translation(v3(sx,0,sz))@R_@t.matrix_world; t['nome']='scatola'
    E_=Foglio(8.6,3.4,sx+.35,sz+2.7,9,7.24,6,'scatola',70,.12); I=E_.vuoto((252,252,248)); e_=ImageDraw.Draw(I); e_.rectangle((0,0,8.6*70,.42*70),fill=(24,74,104)); e_.text((.35*70,.62*70),'RICAMBIO POMPA 1',font=car('stb',.72*70),fill=NERO); testo_mano(e_,.5*70,1.45*70,'1 giorno',1.5*70,1.,VERDE,'manob'); E_.mostra(I,'e')
    G=posa_penna18([(g[0],g[1]+7,g[2]+7)+tuple(g[3:]) for g in G],(0,60),17.0,16.2)
    return scrive(76,C,B,G,zona=(1.0,1.0,19.6,15.0),anche=[(sx+a,7.2*h,sz+b_) for a in (-6.8,7.2) for b_ in (-5.6,5.6) for h in (0,1)],da=(.03,.80,.60),marg=(.03,.04))
