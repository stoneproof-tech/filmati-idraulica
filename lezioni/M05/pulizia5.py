
def fango5(nome='fango5'):
    m=bpy.data.materials.get(nome)
    if m: return m
    m,n=mat(nome,c=(.10,.066,.030),r=.30,coat=.45,spec=.5); g=n('ShaderNodeNewGeometry').outputs['Position']; t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':1.5,'Detail':8.,'Roughness':.58,'Distortion':.5}); c=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=c.color_ramp.elements; e[0].position=.32; e[0].color=(.050,.034,.016,1); e[1].position=.68; e[1].color=(.165,.108,.050,1); n.su('Base Color',c.outputs[0]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.22,'Distance':.05}); n.su('Normal',b.outputs[0]); return m
class Melma5:
    def __init__(s,fondo=1.,parete=1.,TF=None,TP=None):
        xs,zs=np.linspace(-53.3,53.3,150),np.linspace(11.8,ZTA-.3,66); s.X,s.Z=np.meshgrid(xs,zs); n1=rum2(s.X,s.Z,9.,4,5); n2=rum2(s.X,s.Z,4.5,9,3); s.H=fondo*np.clip(.35+2.1*n1+.35*(n2-.5)+.9*np.clip((s.X-20)/40,-.6,.8),.15,3.2); ny,nx=s.X.shape; F=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]
        s.f=oggetto('melma_f',[(0,0,0)]*(nx*ny),[f[::-1] for f in F],fango5()); s.f['nome']='melma5'; s.TF=TF(s.X,s.Z) if TF else np.full_like(s.X,1e9)

        s.nx=nx; s.t=oggetto('melma_t',[(0,0,0)]*(2*nx),[(i,i+1,nx+i+1,nx+i) for i in range(nx-1)],fango5()); s.t['nome']='melma5'
        ys=np.linspace(7.7,60,110); s.Xp,s.Yp=np.meshgrid(xs,ys); m1=rum2(s.Xp,s.Yp,11.,6,5); m2=rum2(s.Xp,s.Yp*.35,2.6,3,4); s.A=parete*np.clip((m1-.30)/.35+.55-(s.Yp-7.6)/34.,0,1)*np.clip(.55+.7*m2,0,1)*np.clip((60-s.Yp)/12,0,1); my,mx=s.Xp.shape
        m,n=mat('velo5',c=(.16,.125,.06),r=.42,coat=.3); a=n('ShaderNodeAttribute',attribute_name='copre'); n.su('Alpha',a.outputs['Fac']); g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeNewGeometry').outputs['Position'],'Scale':9.,'Detail':7.}); q=n('ShaderNodeValToRGB',{0:g.outputs[0]}); e=q.color_ramp.elements; e[0].position=.32; e[0].color=(.045,.040,.018,1); e[1].position=.68; e[1].color=(.21,.16,.075,1); n.su('Base Color',q.outputs[0])
        s.p=oggetto('melma_p',[(x*K,-11.62*K,y*K) for x,y in zip(s.Xp.ravel(),s.Yp.ravel())],[(j*mx+i,j*mx+i+1,(j+1)*mx+i+1,(j+1)*mx+i) for j in range(my-1) for i in range(mx-1)],m); s.p['nome']='melma5'; s.a=s.p.data.attributes.new('copre','FLOAT','POINT'); s.TP=TP(s.Xp,s.Yp) if TP else np.full_like(s.Xp,1e9); s.posa(0)
    def posa(s,f,resto=.06):
        q=np.clip((f-s.TF)/2.5,0,1); H=s.H*(1-q*(1-resto))-.10*q; V=np.stack([s.X*K,-s.Z*K,(7.62+H)*K],-1).reshape(-1,3); s.f.data.vertices.foreach_set('co',V.astype(np.float32).ravel()); s.f.data.update(); b=H[-1]; T=np.r_[np.stack([s.X[-1]*K,-(ZTA-.28)*K+0*b,(7.62+b)*K],-1),np.stack([s.X[-1]*K,-(ZTA-.28)*K+0*b,7.6*K+0*b],-1)]; s.t.data.vertices.foreach_set('co',T.astype(np.float32).ravel()); s.t.data.update()
        q=np.clip((f-s.TP)/2.5,0,1); s.a.data.foreach_set('value',(s.A*(1-q)).astype(np.float32).ravel()); s.p.data.update()
    def oggetti(s): return [s.f,s.t,s.p]
def acqua_sporca5(S,r=.55):
    m,n=mat('sporca5',c=(.115,.085,.045),r=.06,spec=.6); n.su('Alpha',r); o=scatola('acquas5',(0,0,0),(107.*K,(ZTA-11.5-.25)*K,1.),m,0); o['nome']='acqua_sp5'
    def liv(y): o.hide_render=y<7.75; o.matrix_world=Matrix.Translation(v3(0,(7.6+y)/2,(11.5+ZTA-.25)/2))@Matrix.Diagonal((1,1,max(.02,(y-7.6)*K),1))
    liv(7.6); return o,liv
def esce5(D,sporca=False):
    n,k_=18,30; m=mat('esce5s' if sporca else 'esce5',c=(.20,.155,.09) if sporca else (.62,.80,.85),r=.05,spec=.8)[0]; m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.80 if sporca else .62; o=oggetto('esce5',[(0,0,0)]*(k_*n),[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(k_-1) for k in range(n)],m); o['nome']='acqua_sp5' if sporca else 'acqua'
    def posa(f,q):
        o.hide_render=q<=.03
        if q<=.03: return
        V=[]
        for i in range(k_):
            u=i/(k_-1); x=69.4+(4.6+2.2*q)*u; y=9.6-(9.6-.7)*u*u; R=(1.0-.25*u)*(.35+.65*q)*(1+.10*math.sin(u*9-f*1.7)+.06*math.sin(u*21-f*2.9)); d=Vector((4.6+2.2*q,-2*(9.6-.7)*u,0)).normalized(); a=Vector((0,0,1)); b=d.cross(a); V+=[tuple(v3(*(Vector((x,y,40))+a*(R*math.cos(2*math.pi*j/n))+b*(R*math.sin(2*math.pi*j/n))))) for j in range(n)]
        o.data.vertices.foreach_set('co',np.asarray(V,np.float32).ravel()); o.data.update()
    return o,posa
C5X=eval(_evm('CAM5X','((112,112,300),(20,46,36),47,11,(20,40,45))'))
@ripresa
def m05_svuota():
    S=Serb5(C5X,coperchio=False,chiuso=True); M=Melma5(); e,pe=esce5(S.D); S.livello(62.); S.flusso(0,0,0)
    def anim(f): a=sm(fra(f,6,18)); S.rs[1](a); k=fra1(f,16,80); y=mix(62.,8.6,1-(1-k)**1.45); S.livello(y); S.v.braccio(S.v.su_acqua(y)); pe(f,a*(1-.75*sm(fra(f,60,84)))); S.w.hide_render=y<8.0
    return dict(n=90,anim=anim,camp=8,lastra=48,mobili=[S.w,e,S.rs[0]]+S.v.B+M.oggetti(),mar=.03)
def spazzola5():
    te=mat('spz_t',c=(.03,.16,.42),r=.35,coat=.2)[0]; se=mat('spz_s',c=(.70,.70,.66),r=.7)[0]; ma=mat('spz_m',c=(.58,.60,.62),m=.9,r=.35)[0]; O=[scatola('spz',v3(0,0,4.6),(2.6,.24,.56),te,.03)]; rg=np.random.default_rng(3); V=[];F=[]
    for i in range(30):
        for j in range(6):
            x,y=-12+24*i/29,-2+4*j/5; c=len(V); q=.34; dx,dy=rg.normal(0,.35),rg.normal(0,.35)
            for z,r in ((3.5,q),(0.,q*1.25)): V+=[tuple(v3(x+(dx if z==0 else 0)+r*math.cos(a),y+(dy if z==0 else 0)+r*math.sin(a),z)) for a in np.linspace(0,2*math.pi,6,endpoint=False)]
            F+=[(c+k,c+(k+1)%6,c+6+(k+1)%6,c+6+k) for k in range(6)]+[tuple(c+6+k for k in range(6))]
    o=oggetto('spz_s',V,F,se); O.append(o); O.append(tubo([v3(0,0,5.6),v3(3,16,9),v3(16,120,26)],.115,20,ma,'spz_m')); e=bpy.data.objects.new('spz_c',None); bpy.context.scene.collection.objects.link(e); [setattr(q,'parent',e) or q.__setitem__('nome','spazzola5') for q in O]
    return O,e
PS5=[(-40,55),(-40,13),(-23,55),(-23,13),(-6,55),(-6,13),(11,55),(11,13),(28,55),(28,13),(42,55),(42,13)]
def strada5(P,f,a,b):
    L=[0.]; [L.append(L[-1]+math.dist(p,q)) for p,q in zip(P,P[1:])]; s=fra1(f,a,b)*L[-1]; i=max(0,min(len(P)-2,int(np.searchsorted(L,s,side='right'))-1)); u=(s-L[i])/max(1e-6,L[i+1]-L[i]); u=min(1,max(0,u)); return P[i][0]+(P[i+1][0]-P[i][0])*u,P[i][1]+(P[i+1][1]-P[i][1])*u
@ripresa
def m05_spazzola():
    a,b=10,84; S=Serb5(C5M,coperchio=False,chiuso=True); S.rs[1](1.); S.livello(7.7); S.w.hide_render=True; S.flusso(0,0,0); S.v.braccio(-.80)
    def TP(X,Y):
        T=np.full_like(X,1e9)
        for f in np.arange(a,b+.1,.5): x,y=strada5(PS5,f,a,b); T=np.where((np.abs(X-x)<12.6)&(np.abs(Y-y)<4.5+.8*np.sin(X*1.7)),np.minimum(T,f),T)
        return T
    M=Melma5(TP=TP); O,e=spazzola5(); q,liv=acqua_sporca5(S,.62)
    def anim(f):
        v=1-sm(fra(f,2,10))+sm(fra(f,86,98)); x,y=strada5(PS5,f,a,b); e.matrix_world=Matrix.Translation(v3(x+6*v,y+30*v,11.7+12*v))@Matrix.Rotation(math.radians(2.5*math.sin(f*.9)*(1-v)),4,'Y'); M.posa(f); liv(9.0+1.3*fra1(f,a,b))
    return dict(n=100,anim=anim,camp=8,lastra=48,mobili=O+M.oggetti()+[q],mar=.03)
@ripresa
def m05_aspira():
    a,b=12,70; S=Serb5(C5M,coperchio=False,chiuso=True); S.rs[1](1.); S.livello(7.7); S.w.hide_render=True; S.flusso(0,0,0); S.v.braccio(-.80); px=lambda f: -40+84*fra1(f,a,b); TF=lambda X,Z: a+(X+40+3*np.sin(Z*.4))/84*(b-a); M=Melma5(1.15,0.,TF=TF); q,liv=acqua_sporca5(S,.70); ne=mat('asp_n',c=(.03,.03,.033),r=.45)[0]; gr=mat('asp_g',c=(.23,.24,.25),r=.5)[0]
    B=[scatola('bocca5',(0,0,0),(1.0,3.1,.42),ne,.05),scatola('gomma5a',(.40*1,0,-.23),(.10,3.1,.10),mat('asp_r',c=(.35,.05,.03),r=.6)[0],.01)]; e=bpy.data.objects.new('asp_c',None); bpy.context.scene.collection.objects.link(e); [setattr(o,'parent',e) or o.__setitem__('nome','tubo_asp5') for o in B]; T=CavoV([(0,0,0),(1,10,0),(4,60,0),(20,130,10)],1.75,gr,'tubo_asp5',n=24,q=150); T.o['nome']='tubo_asp5'; k_=T.o.data.vertices
    w=np.array([1+.10*(1 if (i%3)==0 else 0) for i in range(150)])
    def anim(f):
        v=1-sm(fra(f,2,11))+sm(fra(f,72,84)); x=px(f); y=9.9+44*v; e.matrix_world=Matrix.Translation(v3(x,y,35)); P=[(x,y+1,35),(x-1.5,y+9,35.5),(x-4+2*math.sin(f*.2),y+46,37),(x*.5+4,118+20*v,41),(x*.3+18,150+20*v,46)]; T.posa(P); V=np.empty(len(k_)*3,np.float32); k_.foreach_get('co',V); V=V.reshape(150,24,3); c=V.mean(1,keepdims=True); V=c+(V-c)*w[:,None,None]; k_.foreach_set('co',V.ravel().astype(np.float32)); T.o.data.update(); M.posa(f,.02); liv(9.3-1.8*fra1(f,a,b))
    return dict(n=88,anim=anim,camp=8,lastra=48,mobili=B+[T.o]+M.oggetti()+[q],mar=.03)
@ripresa
def m05_sciacqua():
    S=Serb5(C5M,coperchio=False,chiuso=True); S.rs[1](1.); S.livello(7.7); S.w.hide_render=True; S.flusso(0,0,0); S.v.braccio(-.80); M=Melma5(.16,.26,TP=lambda X,Y: 12+(X+53)/106*62+(46-Y)*.12,TF=lambda X,Z: 15+(X+53)/106*62+np.abs(Z-30)*.10); q,liv=acqua_sporca5(S,.45); e,pe=esce5(S.D,True); m=acqua(sporca=.30,nome='getto_l5',tinta=(.86,.93,.96)); J=Zampillo((0,100,50),(0,-60,-260),.80,.22,gocce=60,m=m,apre=2.4,nome='acqua'); sp=Spruzzi(46,5,(.10,.26)); ve=mat('gomma_v5',c=(.03,.22,.08),r=.42)[0]; gi=mat('ugello5',c=(.62,.40,.03),r=.4)[0]
    U=[cil('ugello5',[(.001,0),(.8,0),(1.1,1.2),(1.35,5.),(1.35,8.),(.001,8.)],gi,32)]; T=CavoV([(0,0,0),(0,10,5),(5,40,20),(10,60,30)],1.05,ve,'tubo_g5',n=18,q=70); [o.__setitem__('nome','tubo_g5') for o in U+[T.o]]
    def anim(f):
        k=fra1(f,8,76); v=1-sm(fra(f,2,9))+sm(fra(f,78,88)); x=-46+92*k; y0,z0=96+22*v,54; b=30-9*math.sin(k*math.pi*8); d=(Vector((x+1.5,b,11.8))-Vector((x-5,y0,z0))); vel=d.normalized()*430; J.p=np.array((x-5,y0,z0),float); t=d.length/430; vel=d/t+Vector((0,490*t,0)); J.v=np.array(tuple(vel)); J.T=t; on=1. if 9<f<77 else 0.; J.posa(f,on,1.); sp.posa(f,(x+1.5,b,13.),on,6.); dd=Vector(tuple(vel)).normalized(); U[0].matrix_world=Matrix.Translation(v3(x-5,y0,z0))@Vector((0,0,1)).rotation_difference(Vector(v3(*(-dd)))).to_matrix().to_4x4(); e_=Vector((x-5,y0,z0))-dd*8
        T.posa([tuple(e_),tuple(e_-dd*7),(x*.7+4,e_.y+26,e_.z+14),(x*.4+22,170,e_.z+6)]); M.posa(f,.0); liv(7.6+.75*sm(fra(f,9,18))*(1-sm(fra(f,77,90)))); pe(f,.55*sm(fra(f,12,20))*(1-sm(fra(f,80,91))))
    return dict(n=92,anim=anim,camp=8,lastra=48,mobili=J.oggetti+sp.o+U+[T.o,e,q]+M.oggetti(),mar=.03)
@ripresa
def m05_candeggina():
    S=Serb5(C5M,coperchio=False,chiuso=True); y=66.; S.livello(y); S.flusso(0,0,0); S.v.braccio(S.v.su_acqua(y)); Z=importa('A09',solo=('cas.candeggina',)); O=[o for o in Z.oggetti('cas.candeggina') if o.type=='MESH']; bpy.context.view_layer.update(); B=np.array([in_cm(o.matrix_world@Vector(c)) for o in O for c in o.bound_box]); lo,hi=B.min(0),B.max(0); c=Vector(((lo[0]+hi[0])/2,lo[1],(lo[2]+hi[2])/2)); h=hi[1]-lo[1]; W={o.name:o.matrix_world.copy() for o in O}; I=W0.inverted(); g,pg=getto5(S.D,0,40,.42,'candeggina5'); [o.__setitem__('nome','candeggina5') for o in O]
    tappo=[o for o in O if o.material_slots and 'blu' in (o.material_slots[0].material.name if o.material_slots[0].material else '')]
    def anim(f):
        v=1-sm(fra(f,2,14))+sm(fra(f,60,74)); a=108*sm(fra(f,14,26))*(1-sm(fra(f,50,60))); b=Vector((-6-26*v,98+30*v,40)); R_=Matrix.Translation(b)@Matrix.Rotation(math.radians(-a),4,'Z')@Matrix.Translation(-(c+Vector((0,h,0))))
        for o in O: o.matrix_world=W0@R_@I@W[o.name]
        on=26<f<51; g.location=v3(b.x,0,0)-v3(0,0,0); pg(f*.8,b.y-.6,y,1. if on else 0.)
    return dict(n=78,anim=anim,camp=8,lastra=48,mobili=O+[g],mar=.03)
@ripresa
def m05_chiude():
    S=Serb5(C5M,chiuso=False); C0=[o.matrix_world.copy() for o in S.CO]; S.livello(YC5); S.v.braccio(S.v.su_acqua(YC5)); S.flusso(0,0,0)
    def anim(f): c=1-sm(fra(f,4,40)); M=Matrix.Translation(v3(-30*c*c,64*c,0)); [setattr(o,'matrix_world',M@m) for o,m in zip(S.CO,C0)]
    return dict(n=50,anim=anim,camp=8,lastra=48,mobili=S.CO,mar=.03)
def rete_tubo5(R,h,m,p=.24,r=.020):
    V=[];F=[]
    def filo(P):
        c0=len(V)
        for i,q in enumerate(P):
            a=Vector(P[max(0,i-1)]); b=Vector(P[min(len(P)-1,i+1)]); t=(b-a).normalized(); u=t.cross(Vector((0,0,1)) if abs(t.z)<.9 else Vector((1,0,0))).normalized(); w=t.cross(u); V.extend([tuple((Vector(q)+u*(r*math.cos(k*math.pi/2))+w*(r*math.sin(k*math.pi/2)))*K) for k in range(4)])
        for i in range(len(P)-1): F.extend([(c0+i*4+k,c0+i*4+(k+1)%4,c0+i*4+4+(k+1)%4,c0+i*4+4+k) for k in range(4)])
    n=int(2*math.pi*R/p)
    for i in range(n): a=2*math.pi*i/n; filo([(R*math.cos(a),R*math.sin(a),0),(R*math.cos(a),R*math.sin(a),h)])
    for j in range(int(h/p)+1): z=j*p; filo([(R*math.cos(a),R*math.sin(a),z) for a in np.linspace(0,2*math.pi,73)])
    x=-R+p/2
    while x<R: y=math.sqrt(R*R-x*x); filo([(x,-y,0),(x,y,0)]); filo([(-y,x,0),(y,x,0)]); x+=p
    return oggetto('rete5',V,F,m)
@ripresa
def m05_retina():
    S=Serb5(eval(_evm('CAM5R','((121,33,89),(72.2,14.2,41),66,11,(74,16,42))'))); S.livello(YC5); S.flusso(0,0,0); luce_p((112,62,104),24.,(1,.96,.90),.5); re5=mat('rete5',c=(.66,.67,.68),m=1.,r=.30)[0]; fa=mat('fasc5',c=(.60,.61,.62),m=1.,r=.28)[0]; O=[rete_tubo5(2.62,3.2,re5),cil('fasc5',[(2.64,1.3),(2.74,1.3),(2.74,2.3),(2.64,2.3)],fa,72,True)]; b=scatola('vite5',(0,0,0),(.16,.13,.10),fa,.01); b.location=(.20,-.23,.18); O.append(b); e=bpy.data.objects.new('rete_c',None); bpy.context.scene.collection.objects.link(e); [setattr(o,'parent',e) or o.__setitem__('nome','retina5') for o in O]; A_,u=attrezzo('cacciavite_taglio'); p=Vector((74+2.0,15-1.6+1.8,40+2.95))
    def anim(f):
        c=1-sm(fra(f,3,24)); e.matrix_world=Matrix.Translation(v3(74,15-1.6-11.5*c,40+3*c)); v=1-sm(fra(f,26,36))+sm(fra(f,60,72)); t=fra1(f,36,58); u.matrix_basis=W0@Matrix.Translation(p+Vector((9*v,1.5*v,16*v)))@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Rotation(t*2*math.pi*1.5,4,'Y')
    return dict(n=76,anim=anim,camp=10,lastra=60,mobili=O+A_.oggetti('a.cacciavite_taglio'),mar=.03)
# ---------- «Smonta la palla, e scuotila»: adesso si vede. E «si regola»: il braccio si piega, piano
def mat_pozza5():
    m,n=mat('pozza_t5',c=(.10,.055,.028),r=.03,spec=.9,coat=1.); n.su('Alpha',.42); return m
@ripresa
def m05_smonta():
    tavolo_vero(eval(_evm('CAM5T','((15,46,53),(14.0,3.4,-1.0),45,14,(18,4,1))')),tazza=False); D=mats5(); y=1.96; x=-8.; v=Valvola5(D,x,y,0.,dado=False); [bpy.data.objects.remove(q) for q in [q for q in bpy.context.scene.objects if q.get('nome')=='guarnizione_parete']]
    a0=math.asin((RP-y-.55)/LB); v.C=[]; v.MC=[]; v.braccio(a0); bpy.context.view_layer.update(); pv=Vector(v3(x,0,0)); G=Matrix.Translation(pv)@Matrix.Rotation(math.radians(-6),4,'Z')@Matrix.Translation(-pv); CO=[q for q in bpy.context.scene.objects if q.get('nome')=='valvola_gall9' and q not in v.B]; [setattr(o,'matrix_world',G@o.matrix_world) for o in CO]
    br,ma,pa=v.B; [setattr(o,'matrix_world',G@o.matrix_world) for o in v.B]; bpy.context.view_layer.update(); R3=(G@Matrix.Rotation(-a0,4,'Y')).to_3x3(); ax=(R3@Vector((1,0,0))).normalized(); c=pa.matrix_world.translation.copy(); p0=c-ax*(LB*K); M0={o.name:o.matrix_world.copy() for o in (ma,pa)}
    fi=cil('filetto5',[(.001,0)]+dentini(.335,0,2.0)+[(.20,2.1),(.001,2.1)],D['ac'],32); solco_scuro(fi,.335,.10,0,2.0); e_=p0+ax*((LB-RP-.3)*K); fi.matrix_world=Matrix.Translation(e_-ax*(.05*K))@ax.to_track_quat('Z','Y').to_matrix().to_4x4(); fi['nome']='braccio9'
    ot=[goccia_mesh('goccia5') for _ in range(7)]; [o.__setitem__('nome','acqua') for o in ot]; pz=cil('pozza5',[(.001,0),(.86,0),(1.0,.03),(.93,.10),(.6,.14),(.001,.15)],mat_pozza5(),48); pz['nome']='acqua'; bu=cil('buco5',[(.001,0),(.22,0),(.22,.02),(.001,.02)],mat('buio5',c=(.012,.008,.006),r=.9)[0],20); bu['nome']='palla_gall9'; bl_=Vector((.22,-.90,-.38)).normalized(); Mb=Matrix.Translation(c+bl_*((RP-.01)*K))@bl_.to_track_quat('Z','Y').to_matrix().to_4x4()
    FC=[72,78,84,90,96,102,108]
    def anim(f):
        u=fra1(f,6,46); g=u*u*(3-2*u)*4.5*2*math.pi; d=1.7*u*u*(3-2*u); w=sm(fra(f,46,62)); sc=math.sin((f-66)*.95)*sm(fra(f,66,70))*(1-sm(fra(f,104,110)))
        M=Matrix.Translation(ax*(d*K)+Vector(v3(1.2*w,7.2*w,-1.5*w))+Vector(v3(0,1.05*sc,.25*sc)))@Matrix.Translation(c)@Matrix.Rotation(-g,4,ax)@Matrix.Rotation(.16*sc,4,'Y')@Matrix.Translation(-c)
        for o in (ma,pa): o.matrix_world=M@M0[o.name]
        bu.matrix_world=M@Matrix.Translation(c)@Matrix.Rotation(g,4,ax)@Matrix.Translation(-c)@Mb; h=bu.matrix_world.translation; n=0
        for o,t0 in zip(ot,FC):
            t=(f-t0)/24.; yy=h.z/K-490*t*t; o.hide_render=not(0<=t and yy>.15); o.location=(h.x,h.y,yy*K); o.scale=(.17*K,.17*K,.24*K); n+=1 if t>0 and yy<=.15 else 0
        q=n/len(FC); pz.hide_render=n==0; pz.matrix_world=Matrix.Translation((h.x,h.y,.012*K))@Matrix.Diagonal((.45+1.5*q**.5,.38+1.25*q**.5,1,1))
    return dict(n=116,anim=anim,camp=10,lastra=60,mobili=[ma,pa,bu,pz]+ot,mar=.03)
@ripresa
def m05_regola():
    S=Serb5(eval(_evm('CAM5G','((6,120,140),(-26,86,40),50,11,(-28,88,40))')),coperchio=False,chiuso=True); S.livello(64.); S.flusso(0,0,0); a=-.20; S.v.braccio(a); S.v.B[0].hide_render=True; ma,pa=S.v.B[1:]; bpy.context.view_layer.update(); W={o.name:o.matrix_world.copy() for o in (ma,pa)}; p=Vector(S.v.p); s0=12.; T=CavoV([(0,0,0),(1,0,0),(2,0,0),(3,0,0)],.34,S.D['ac'],'braccio9',n=24,q=90)
    dir_=lambda q: Vector((math.cos(q),math.sin(q),0)); c0=p+dir_(a)*LB; ce=p+dir_(a)*s0
    def anim(f):
        b=.30*sm(fra(f,8,44)); P=[]
        for i in range(13):
            s=-.7+(LB-RP+.4+.7)*i/12; k=min(1.,max(0.,(s-s0+2.5)/5.)); k_=lambda x_: 0. if x_<s0-2.5 else ((x_-s0+2.5)**2/10. if x_<s0+2.5 else x_-s0); P.append(tuple(p+dir_(a)*(s-k_(s))+dir_(a-b)*k_(s)))
        T.posa(P); M=Matrix.Translation(v3(*(ce+dir_(a-b)*(LB-s0))))@Matrix.Rotation(b,4,'Y')@Matrix.Translation(-Vector(v3(*c0)))
        for o in (ma,pa): o.matrix_world=M@W[o.name]
    return dict(n=54,anim=anim,camp=10,lastra=60,mobili=[T.o,ma,pa],mar=.03)
def _freddo5(OC):
    fatti={}
    for o in OC:
        for s in o.material_slots:
            m=s.material
            if not m or not m.use_nodes: continue
            b=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
            if b is None or b.inputs['Metallic'].default_value<.5: continue
            if m.name not in fatti:
                n=m.copy(); q=next(x for x in n.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); [n.node_tree.links.remove(l) for l in list(q.inputs['Base Color'].links)+list(q.inputs['Roughness'].links)]; q.inputs['Base Color'].default_value=(.40,.50,.66,1); q.inputs['Roughness'].default_value=.34; fatti[m.name]=n
            s.material=fatti[m.name]
@ripresa
def m05_disco():
    tavolo_vero(eval(_evm('CAM5C','((-5.6,8.6,13.2),(-.9,.9,.1),56,16,(-.6,1,.4))')),tazza=False); D=mats5(); dx=Vector((.50,0,-.866)); P=steso5(.4,1.19,-.3,tuple(dx)); c=Vector((.4,1.19,-.3)); pi_=cil('pistone9',[(.001,.62),(1.02,.62),(1.02,.05),(1.05,.0),(1.15,.0),(1.18,.05),(1.18,3.05),(1.10,3.2),(.001,3.2)],D['ac'],96); pi_.matrix_world=P; pi_['nome']='pistone9'
    gv,n=mat('gom5v2',c=(.115,.082,.058),r=.82); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':14.,'Detail':8.,'Roughness':.65}); q=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=q.color_ramp.elements; e[0].position=.35; e[0].color=(.055,.040,.030,1); e[1].position=.68; e[1].color=(.20,.15,.105,1); n.su('Base Color',q.outputs[0]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.35,'Distance':.02}); n.su('Normal',b.outputs[0])
    ve=cil('guarn9',[(.001,.01),(.36,.01),(.41,.24),(.52,.31),(.64,.26),(.71,.06),(.90,.03),(1.0,.14),(1.0,.60),(.001,.60)],gv,72); ve['nome']='guarn9'; nu=cil('guarn9n',[(.001,.0),(.95,.0),(1.0,.05),(1.0,.57),(.95,.60),(.001,.60)],D['go'],72); nu['nome']='guarn9n'; A_,u=attrezzo('cacciavite_taglio'); OC=A_.oggetti('a.cacciavite_taglio'); _freddo5(OC); su=Vector((0,1,0)); r_=(su*.86+su.cross(dx)*(-.51)).normalized(); d0=(-dx*.80+r_*.60).normalized(); d1=(-dx*.18+r_*.98).normalized(); G=steso5(-3.1,.02,1.9,(0,-1,0),20); N0=Matrix.Translation(v3(6.5,7.5,9.))@steso5(0,0,0,tuple(dx)); N1=Matrix.Translation(v3(*(-dx*2.0)))@P
    def anim(f):
        v=1-sm(fra(f,3,13))+sm(fra(f,27,38)); l=sm(fra(f,15,27)); dd=d0.lerp(d1,l).normalized(); p=c+r_*.99+dx*(.10-.42*l); u.matrix_basis=W0@Matrix.Translation(p+dd*(9*v)+Vector((-1.5*v,2*v,3*v)))@su.rotation_difference(dd).to_matrix().to_4x4(); [setattr(o,'hide_render',f>39) for o in OC]
        o_=sm(fra(f,16,28)); g=sm(fra(f,28,42)); M=Matrix.Translation(v3(*(-dx*1.25*o_)))@P@Matrix.Rotation(math.radians(16*math.sin(math.pi*o_)),4,'X'); ve.matrix_world=verso5(M,G,g,1.2) if g>0 else M
        a=sm(fra(f,50,64)); b=sm(fra(f,66,78)); nu.matrix_world=verso5(N0,N1,a,1.0) if b<=0 else Matrix.Translation(v3(*(-dx*2.0*(1-b))))@P; nu.hide_render=f<49
    return dict(n=88,anim=anim,camp=10,lastra=60,mobili=[ve,nu]+OC,mar=.03)
exec(compile(open('/home/claude/corso/lezioni/comuni/quadro.py').read(),'quadro.py','exec'),globals()) if 'Quadro' not in globals() else None
@ripresa
def m05_pompa():
    muro_q(((13,155,44),(.8,149.2,6),47,9,(0,150,7)),1.35); Q=Quadro(nomi=('GENERALE','SCALE','CITOFONO','CANCELLO','POMPA'))
    def anim(f): Q.leva(4,1-sm(fra(f,8,20)))
    return dict(n=34,anim=anim,camp=10,lastra=72,mobili=[Q.L[4][3]],mar=.03)
@ripresa
def m05_carta():
    S=Serb5(eval(_evm('CAM5P','((-84,103,108),(-60.5,87,40),64,9,(-58,88,40))')),coperchio=False,chiuso=False); S.livello(64.); S.flusso(0,0,0); S.v.braccio(-.34); A_,c=attrezzo('carta'); OC=A_.oggetti('a.carta'); [o.__setitem__('nome','carta') for o in OC]
    def anim(f):
        e=sm(fra(f,2,16)); g=sm(fra(f,20,40)); v=sm(fra(f,44,58)); x=mix(-55.0,-59.4,g); y=mix(mix(72,YV5-1.95,e),YV5-9.5,v); z=mix(mix(54,40.5,e),50,v); r=mix(mix(24,3,e),66,v); q=1.2*math.sin(math.pi*min(1,g*2)%1.) if 0<g<1 else 0
        c.matrix_basis=W0@Matrix.Translation((x-2.*v,y-q*.25,z))@Matrix.Rotation(math.radians(r),4,'X')@Matrix.Rotation(math.radians(86),4,'Y')@Matrix.Diagonal((.92,.8,.86,1))
    return dict(n=66,anim=anim,camp=12,lastra=56,mobili=OC,mar=.03)

exec(compile(open('/home/claude/corso/lezioni/comuni/mani.py').read(),'mani.py','exec'),globals()) if 'Mano' not in globals() else None
def _dado_mano():
    v=R['m05_dado']
    def r():
        d=v(); H=Mano('left',k=.1); a0=d['anim']; H.piega_braccio=(.25,-.35,1.)
        def anim(f):
            a0(f); k=sm(fra(f,80,97)); H.presa(v3(XV+5.1+6.6*k,YV5,40),(-1,0,0),(0,-1,0),1.45,u0=.6)
        d['anim']=anim; d['mobili']=list(d['mobili'])+H.O; return d
    r.__name__='m05_dado'; R['m05_dado']=r
_dado_mano()
@ripresa
def m05_ripesca():
    S=Serb5(((44,122,212),(-6,69,38),52,11,(-6,66,34)),coperchio=False,chiuso=True,staccato=True); y=58.; S.livello(y); S.flusso(0,0,0); S.v.braccio(0.); bpy.context.view_layer.update(); OO=S.v.C+S.v.B; p=S.v.p; b=Vector(v3(p[0]+LB,p[1],p[2])); W_=[o.matrix_world.copy() for o in OO]; [setattr(o,'hide_render',False) for o in OO]
    A=math.radians(63); fe=mat('ferro_g5',c=(.30,.29,.27),m=1.,r=.42)[0]; gk=tubo_s([(0,95,0),(0,1.2,0),(.5,-1.6,0),(2.4,-2.3,0),(4.2,-1.3,0),(4.7,1.6,0)],.24,.1,fe,'gancio5',1.6,16,cavo=False); xb,zb=-6.,34.; a_=6.6
    def anim(f):
        d=sm(fra(f,4,22)); su=sm(fra(f,30,62)); on=.35*math.sin(f*.21)*(1-su); q=Matrix.Translation(v3(xb,y+1.0+on+52*su,zb))@Matrix.Rotation(-A*(1-.10*su),4,'Y')@Matrix.Translation(-b)
        for o,m in zip(OO,W_): o.matrix_world=q@m
        e=q@(b+Vector(v3(-a_,0,0))-Vector(v3(0,0,0))); hx,hy=e.x/K-2.2,e.z/K+2.1; gk.matrix_world=Matrix.Translation(v3(hx-9*(1-d),hy+46*(1-d),zb))
    return dict(n=76,anim=anim,camp=8,lastra=48,mobili=OO+[gk],mar=.03)

