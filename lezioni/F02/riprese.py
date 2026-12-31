
exec(compile(open('/home/claude/corso/lezioni/F01/riprese.py').read(),'/home/claude/corso/lezioni/F01/riprese.py','exec'),globals())
CW_FLEX=((44,98,70),(60,76,5),66,7,(60,76,5)); CW_TESTA=((99,140,44),(72,70,8),92,8,(72,71,8))
NF2={'carico_nuovo':'carico'}
def getto_carico(r=.05,m=None): j=tubo([tuple(v3(70.2,49.4-i*.32,8)) for i in range(20)],r,14,m or acqua(sporca=.30,nome='getto_c',tinta=(.86,.89,.90)),'getto'); j['nome']='acqua_cassetta'; return j
@ripresa
def f02_coperchio(): return f01_coperchio()
@ripresa
def f02_lenta():
    Z,_=bagno_wc(CW_FRO,taglio='fronte',coperchio=False,pulsante=False); C=Cassa(Z,'fronte'); g=Rivolo([(70.2,49.5,8.2),(70.3,46.9,8.2)],None,.22,.16); g.o['nome']='acqua_cassetta'
    def anim(f): l=mix(47.0,47.9,f/60); C.livello(l); galleggia(Z,58.5); g.posa(f*2.6)
    return dict(n=60,anim=anim,camp=8,lastra=44,mobili=[C.F.o,g.o],bordo=(.0,.95,.0,.45),mar=.02)

FX0=[(58,76.7,3.6),(58,79.4,3.7),(58.4,81.9,4.6),(59.3,82.8,6.2),(60.0,81.2,7.5),(60.2,78.2,8.0),(60.1,75.2,8.0),(60.7,72.8,8.0),(62.9,72.0,8.0)]
FX1=[(58,76.7,3.6),(58,79.6,3.8),(57.7,82.2,5.0),(57.2,83.6,7.6),(57.0,82.6,10.4),(57.2,80.0,12.2),(57.6,77.2,12.9),(57.9,74.8,13.2),(58.1,72.8,13.4)]
class Fless2:
    def __init__(s,Z):
        O=[o for o in Z.oggetti('flex_wc') if o.type=='MESH']; da=next(o for o in O if 'dado' in o.name); [setattr(o,'hide_render',True) for o in O if o is not da]; [o.__setitem__('nome','x_') for o in O if o is not da]; da['nome']='flessibile_wc'
        m,n=mat('treccia_f',c=(.58,.59,.60),m=1.0,r=.34); uv=n('ShaderNodeTexCoord').outputs['UV']; W_=[]
        for g in (1,-1): mp=n('ShaderNodeMapping',{'Vector':uv}); mp.inputs['Rotation'].default_value=(0,0,math.radians(45*g)); w=n('ShaderNodeTexWave',{'Vector':mp.outputs[0],'Scale':.55,'Distortion':0.}); W_.append(w.outputs[1])
        mx=n('ShaderNodeMath',{0:W_[0],1:W_[1]},operation='MAXIMUM'); r=n('ShaderNodeValToRGB',{0:mx.outputs[0]}); r.color_ramp.elements[0].position=.25; r.color_ramp.elements[0].color=(.20,.205,.21,1); r.color_ramp.elements[1].position=.9; r.color_ramp.elements[1].color=(.72,.73,.74,1); n.su('Base Color',r.outputs[0]); b=n('ShaderNodeBump',{'Height':mx.outputs[0],'Strength':.55,'Distance':.012}); n.su('Normal',b.outputs[0])
        s.t=CavoV(FX0,.56,m,'flessibile_wc',n=20,q=90); me=s.t.o.data; me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); L=me.uv_layers.new(name='UVMap'); q=s.t.q
        for p in me.polygons:
            v=list(p.vertices)
            for li,vi in zip(p.loop_indices,v): a,k=divmod(vi,20); k=20 if (k==0 and any(x%20==19 for x in v) and len(v)==4) else k; L.data[li].uv=(a/(q-1)*58.,k/20*8.)
        bpy.context.view_layer.update(); I=W0.inverted(); s.M0=I@da.matrix_world; s.d=da.copy(); s.d.parent=None; s.d.matrix_parent_inverse=Matrix.Identity(4); s.d.constraints.clear(); s.d['nome']='dado_flex'; bpy.context.scene.collection.objects.link(s.d); s.d.hide_render=False; s.c0=Vector((58,76.3,3.6)); s.posa(0,0,0)
    def posa(s,giri,sv,lib,B=FX1):
        P=[Vector(a).lerp(Vector(b),lib) for a,b in zip(FX0,B)]; du=Vector((-1.05*sv*(1-lib),0,0)); k=len(P); P=[p+du*max(0.,(i-k+4)/3.) for i,p in enumerate(P)]; e=(P[-1]-P[-2]).normalized(); e=(Vector((1,0,0)).lerp(e,min(1,lib*2.5))).normalized(); s.t.posa([tuple(p) for p in P]); c=P[-1]+e*1.05; R=Vector((0,1,0)).rotation_difference(e).to_matrix().to_4x4(); s.d.matrix_basis=W0@Matrix.Translation(c)@R@Matrix.Rotation(-giri*2*math.pi,4,'Y')@Matrix.Translation(-s.c0)@s.M0; s.c=c; return c
    @property
    def o(s): return [s.t.o,s.d]
CD=Vector((63.95,72.0,8.0))
def gocce2(G,f,f0,p):
    for k,o in enumerate(G): w=(f-f0-k*7)/24.; y=p[1]-.6-490*w*w; o.hide_render=not(w>=0 and y>44); o.location=v3(p[0]+.05*k,y,p[2]); o.scale=(.030,.030,.040)
@ripresa
def f02_dado():
    Z,_=bagno_wc(CW_FLEX); Fl=Fless2(Z); A_,u=attrezzo('chiave_rullino'); K_=A_.oggetti('a.chiave_rullino'); G=[goccia_mesh() for _ in range(4)]; [g.__setitem__('nome','goccia') for g in G]
    def anim(f):
        g,h,al=corse(f,13,2,60.,C=9.); e1=1-sm(fra(f,1,11)); e2=sm(fra(f,31.5,43.6)); r=g/360.+3.4*fra(min(72,max(48,f)),48,72); t=min(1,r/3.7); lib=sm(fra(f,73,88)); c=Fl.posa(r,t,lib)
        posa_chiave(u,CD+Vector((-1.05*g/360/3.7,0,0)),(-1,0,0),(0,-.42,.91),h-14,via=13*e1+2.4*al+24*e2,entra=(-2*e1-8*e2,-3*e1-26*e2,0)); [setattr(o,'hide_render',bool(f>=43.7)) for o in K_]; gocce2(G,f,74,(63.6,71.4,8.0))
    return dict(n=92,anim=anim,camp=8,lastra=40,mobili=K_+Fl.o+G,mar=.03)
CW_RI=((45,120,56),(65.0,74.2,7.6),66,8,(64,72,8))
@ripresa
def f02_riattacca():
    Z,_=bagno_wc(CW_RI,coperchio=False,pulsante=False); Fl=Fless2(Z); A_,u=attrezzo('chiave_rullino'); K_=A_.oggetti('a.chiave_rullino')
    def anim(f):
        a=1-sm(fra(f,3,22)); v=1-fra(min(50,max(23,f)),23,50); q=sm(fra(f,72,84)); e1=1-sm(fra(f,58,70)); r=.25*(1-q)+3.45*v; Fl.posa(r,min(1,r/3.7),a)
        posa_chiave(u,CD,(-1,0,0),(0,-.42,.91),34-90*q,via=15*e1,entra=(-3*e1,-6*e1,0)); [setattr(o,'hide_render',bool(f<57)) for o in K_]
    return dict(n=94,anim=anim,camp=8,lastra=40,mobili=K_+Fl.o,mar=.03)
CW_SEC=((24,137,74),(54,67,12),50,9,(54,68,12)); CB=Vector((50.,42.,21.))
FX2=[(58,76.7,3.6),(58,79.2,4.0),(57.5,80.9,5.8),(56.5,81.2,8.4),(55.2,80.0,11.0),(53.8,77.4,13.4),(52.6,73.8,15.4),(51.8,70.2,16.6),(51.4,66.8,17.2)]
def sgabello(c,h=3.0):
    a_=legno('legno_sg','#a87a4c'); g_=a_; V,F=tornio([(.001,0),(1.58,0),(1.66,.05),(1.68,.12),(1.68,.20),(1.63,.28),(1.55,.30),(.001,.30)],72); p=oggetto('sgabello',V,F,a_); p.location=v3(c[0],c[1]-h,c[2]); p['nome']='sgabello'
    for k in range(4):
        a=math.radians(45+90*k); P=[tuple(v3(c[0]+(10.5+3.5*t)*math.cos(a),(c[1]-h)*(1-t),c[2]+(10.5+3.5*t)*math.sin(a))) for t in (0,1)]; g=tubo(P,.16,14,g_,'gamba'); g['nome']='sgabello'
    return p
@ripresa
def f02_secchio():
    Z,_=bagno_wc(CW_SEC,togli=('portarotolo',)); s=secchio('#3d79a8'); s.location=v3(*CB); s.rotation_euler=(0,0,.9); sgabello(CB); Fl=Fless2(Z); c0=Fl.posa(3.7,1,1,FX2); e=(Vector(FX2[-1])-Vector(FX2[-2])).normalized(); b0=c0+e*.7
    g=[getto_dritto(acqua(sporca=.30,nome='getto_s',tinta=(.93,.95,.96)),'getto',22,16) for _ in range(1)]; g[0][0]['nome']='acqua'; am=acqua(sporca=.10,nome='acqua_v'); V,F=tornio([(.97,0),(.001,0)],48); w_=oggetto('pelo_s',V,F,am); w_['nome']='acqua'; A_,c=attrezzo('cacciavite_taglio'); rg=np.random.default_rng(3); Gm=[goccia_mesh() for _ in range(26)]; K_=[(rg.uniform(0,6.28),rg.uniform(.6,1.5),rg.uniform(0,9),rg.uniform(.010,.024)) for _ in Gm]
    def anim(f):
        r=sm(fra(f,8,12))*(1-sm(fra(f,42,46))); y=CB.y+2.2+4.2*fra(min(46,max(10,f)),10,46)
        getto_dritto_posa(g[0],tuple(v3(*b0)),v3(0,y,0).z,.085*r,f*2,testa=min(1,max(.05,fra(f,8,11))),strozza=.05,trem=.22); w_.location=v3(CB.x,y,CB.z); k=.92+.034*((y-CB.y)/2.6); w_.scale=(k,k,1); w_.hide_render=f<10
        for o,(a,v,p0,q) in zip(Gm,K_): t=((f*.9+p0)%9)/24; o.hide_render=not(12<f<45); o.location=v3(b0.x+v*9*t*4*math.cos(a),y+v*95*t-490*t*t,b0.z+v*9*t*4*math.sin(a)); o.scale=(q,q,q)
        c.matrix_basis=W0@Matrix.Translation((58+10*sm(fra(f,48,64)),72,5.7+44*sm(fra(f,46,64))))@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Rotation(math.radians(90-90*sm(fra(f,3,9))+90*sm(fra(f,40,45))),4,'Y')
    return dict(n=66,anim=anim,camp=8,lastra=40,mobili=[g[0][0],w_]+Gm+A_.oggetti('a.cacciavite_taglio'),mar=.02)
@ripresa
def f02_testa():
    Z,_=bagno_wc(CW_TESTA,coperchio=False,pulsante=False); Z.mostra('wc.acqua_cassetta',False); galleggia(Z,58.5); torcia_luce((96,130,40),(72,68,8),30)
    def anim(f): t=min(1,max(0,fra(f,3,36))); s=sm(fra(f,36,60)); Z.muovi('wc.membrana',giri=1.5*t,lungo=1.0*t,su=(13*s,36*s,10*s))
    return dict(n=64,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('wc.membrana'),mar=.03)
def pezzi_valvola(sporchi=True):
    from types import SimpleNamespace; S=SimpleNamespace(); luce_stanza('apartment',330,.75,[('finestra',(-9,-5,11),(0,0,.6),(6,6),1300,(1,.985,.96)),('riempi',(9,-9,8),(0,0,.6),(6,6),380,(.97,.98,1)),('dietro',(0,9,7),(0,0,.6),(8,2),420,(1,.97,.93))]); banco_scuro(); g,_=mat('membr',c=(.05,.05,.055),r=.5,spec=.4); b,_=mat('plast_f',c=(.80,.80,.78),r=.35); z=.03
    P=[(.022,.0),(.60,.0),(.66,.03),(.68,.09),(.66,.12),(.60,.09),(.44,.07),(.30,.10),(.12,.13),(.022,.13)]; V,F=tornio(P,96,True); S.m=oggetto('membrana_g',[(1.05*x,1.05*y,1.05*z_) for x,y,z_ in V],F,g); S.m['nome']='membrana_g'
    L=[]; V,F=tornio([(.20,0),(.26,0),(.26,.06),(.20,.06)],40,True); a=oggetto('filtro_b',V,F,b); V,F=tornio([(.001,.62),(.24,.62),(.26,.66),(.24,.70),(.001,.70)],40); c=oggetto('filtro_t',V,F,b); L=[a,c]; tr,_=mat('maglia',c=(.62,.60,.52),r=.5)
    for i in range(28): th=2*math.pi*i/28; q=tubo([(.232*math.cos(th),.232*math.sin(th),.05),(.232*math.cos(th),.232*math.sin(th),.63)],.0065,6,b,'rete'); L.append(q)
    for j in range(13): z_=.08+j*.044; q=tubo([(.232*math.cos(k),.232*math.sin(k),z_) for k in np.linspace(0,2*math.pi,40)],.0055,5,b,'rete'); L.append(q)
    for q in L[1:]: q.parent=a
    for q in L: q['nome']='filtro'
    S.f=a; S.L=L; S.m.location=(-1.0,0,.02); S.m.rotation_euler=(.0,0,.3); S.f.location=(1.05,.1,.02); S.gr=[]
    if sporchi:
        rg=np.random.default_rng(4); sa,_=mat('sabbia',c=(.55,.38,.20),r=.8); sb,_=mat('sabbia2',c=(.75,.70,.60),r=.8); me=[]
        for mm in (sa,sb): bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1); [setattr(v,'co',v.co*(1+.3*math.sin(v.co.x*5)*math.cos(v.co.y*6))) for v in bm.verts]; k=bpy.data.meshes.new('gr'); bm.to_mesh(k); bm.free(); k.materials.append(mm); me.append(k)
        for i in range(230):
            o=bpy.data.objects.new('granello',me[i%2]); q=rg.uniform(.008,.026); o.scale=(q,q*.8,q*.7); a_=rg.uniform(0,6.28)
            if i<110: r=rg.uniform(.03,.62)*1.05; o.location=(-1.0+r*math.cos(a_),r*math.sin(a_),.02+.13*1.05)
            else: o.location=(1.05+.245*math.cos(a_),.1+.245*math.sin(a_),.06+rg.uniform(.02,.58))
            if i<6: o.location=(-1.0+.012*math.cos(a_),.012*math.sin(a_),.02+.135*1.05); o.scale=(.020,.018,.012)
            bpy.context.scene.collection.objects.link(o); o['nome']='sabbia'; S.gr.append((o,rg.uniform(.05,.95)))
    return S
@ripresa
def f02_pulisci():
    S=pezzi_valvola(True); cam_cm((3.5,40,46),(1.6,2.0,0),51,9,(0,1.5,3)); E_,OS=spazzolino(); rg=np.random.default_rng(8); M_=S.gr[:110]; F_=S.gr[110:]; Tm=[15+(o.location.x+1.70)/1.35*27+rg.uniform(0,3) for o,_ in M_]; Tf=[54+24*t for _,t in F_]; [setattr(o,'parent',S.f) or setattr(o,'matrix_parent_inverse',Matrix.Translation(-S.f.location)) for o,_ in F_]
    def orienta(h,b): h=Vector(h).normalized(); b=Vector(b); z=-(b-b.dot(h)*h).normalized(); y=z.cross(h); return Matrix((h,y,z)).transposed().to_quaternion()
    qA=orienta((.40,-.90,.13),(0,0,-1)); qB=orienta((.36,-.88,.32),(-1,-.30,-.05)); S2=Matrix.Scale(2.1,4); Tf=[66+24*t for _,t in F_]
    WP=[Vector(q) for q in ((-.42,.0,.165),(.10,-.35,.95),(1.05,-.42,1.25),(1.55,-.12,.92),(1.47,.05,.45),(1.315,.06,.38))]; WT=(42,48,54,59,63,67)
    def via(f): return Vector([float(np.interp(sm(0)+f,WT,[q[k] for q in WP])) for k in range(3)])
    def via_l(f): return (via(f-1.6)+via(f-.8)+via(f)+via(f+.8)+via(f+1.6))/5
    def anim(f):
        e=sm(fra(f,1,14)); v=sm(fra(f,44,62)); u=sm(fra(f,92,108)); y=.33*math.sin((min(42,max(14,f))-14)*.95); xa=mix(-1.58,-.42,fra(min(42,max(14,f)),14,42)); zb=.38+.20*math.sin((min(91,max(67,f))-67)*.80)
        p=Vector((xa,y-.02,.165)) if f<=42 else via_l(f)+Vector((0,(.33*math.sin(28*.95)-.02)*max(0,1-fra(f,42,48)),0)) if f<67 else Vector((1.315,.06,zb))
        p=p+Vector((.9,-2.4,1.3))*(1-e)+Vector((1.5,-2.2,1.0))*u
        E_.matrix_world=Matrix.Translation(p)@qA.slerp(qB,v).to_matrix().to_4x4()@S2; S.f.rotation_euler=(0,0,2*math.pi*1.1*sm(fra(f,67,91)))
        for (o,_),t in zip(M_,Tm): o.hide_render=bool(f>t)
        for (o,_),t in zip(F_,Tf): o.hide_render=bool(f>t)
    return dict(n=112,anim=anim,camp=8,lastra=44,mobili=OS+S.L+[o for o,_ in S.gr],mar=.03)
@ripresa
def f02_luce():
    S=pezzi_valvola(False); [setattr(q,'hide_render',True) for q in S.L]; S.m.location=(0,0,1.2); S.m.rotation_euler=(math.radians(90),0,0); m=bpy.data.materials.new('lampada'); n=N(m); n.n.remove(n.b); e=n('ShaderNodeEmission',{'Color':(1,.93,.80,1),'Strength':5.0}); n.t.links.new(e.outputs[0],n.o.inputs[0]); V,F=tornio([(.001,0),(1.5,0)],64); q=oggetto('lampada',V,F,m); q.rotation_euler=(math.radians(90),0,0); q.location=(0,2.6,1.2); bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=.35; S.m.scale=(1.15,1.15,1.15); camera((0,-7.2,1.2),(0,0,1.2),85,7,(0,0,1.2)); return dict(n=1,anim=lambda f:None,camp=12,lastra=56,mobili=[])
@ripresa
def f02_livello():
    Z,_=bagno_wc(CW_FRO,taglio='fronte',coperchio=False,pulsante=False); C=Cassa(Z,'fronte'); A_,c=attrezzo('cacciavite_taglio')
    def anim(f): e=sm(fra(f,2,12)); u=sm(fra(f,48,58)); g=fra(min(46,max(12,f)),12,46); d=3.2*sm(g); c.matrix_basis=W0@Matrix.Translation((74.2,72.0-d+(1-e)*12+u*12,8))@Matrix.Rotation(-g*4*2*math.pi,4,'Y'); C.livello(LT-.1-d*1.25); Z.muovi('wc.vite_livello',su=(0,-d,0),giri=-2*g); Z.muovi('wc.galleggiante',su=(0,-d,0))
    return dict(n=62,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.cacciavite_taglio')+[C.F.o,C.o]+Z.oggetti('wc.vite_livello','wc.galleggiante'),mar=.02)
@ripresa
def f02_tocca():
    Z,_=bagno_wc(CW_SIN,taglio='fronte',coperchio=False,pulsante=False); C=Cassa(Z,'fronte'); C.livello(52.0); Z.libera('wc.carico'); Z.metti('wc.carico',Matrix.Translation((67.5,72,8))@Matrix.Rotation(math.radians(-3.6),4,'Z')@Matrix.Translation((-67.5,-72,-8))@Z.MW['wc.carico']); Z.muovi('wc.galleggiante',su=(0,-3.2,0)); return dict(n=1,anim=lambda f:None,camp=10,lastra=48,mobili=[])
@ripresa
def f02_valvola():
    Z,_=bagno_wc(((60,72,112),(71,63,8),66,9,(71,63,9)),taglio='fronte',coperchio=False,pulsante=False); Z.libera('wc.dado_carico'); Z.libera('flex_wc'); Z.metti('flex_wc',Matrix.Translation((-3,5,4))@Z.MW['flex_wc']); O=Z.oggetti('wc.carico')
    def anim(f):
        t=min(1,max(0,fra(f,3,26)))*(1-min(1,max(0,fra(f,76,98)))); Z.metti('wc.dado_carico',Matrix.Translation((-1.5*t-3.5*sm(fra(f,24,32))*(1-sm(fra(f,68,76))),0,0))@Z.MW['wc.dado_carico']@Matrix.Rotation(-4*2*math.pi*t,4,'X') if False else Matrix.Translation((-1.5*t-3.5*sm(fra(f,24,32))*(1-sm(fra(f,68,76))),0,0))@Matrix.Translation((0,72,8))@Matrix.Rotation(4*2*math.pi*t,4,'X')@Matrix.Translation((0,-72,-8))@Z.MW['wc.dado_carico'])
        a=sm(fra(f,30,48)); b=1-sm(fra(f,50,68)); k=a if f<49 else b; Z.muovi('wc.carico',su=(5.5*min(1,k*2.2),34*max(0,k-.25)/.75,0))
    return dict(n=102,anim=anim,camp=8,lastra=40,mobili=O+Z.oggetti('wc.dado_carico'),mar=.03)
@ripresa
def f02_carta():
    Z,_=bagno_wc(CW_FLEX); Fl=Fless2(Z); A_,c=attrezzo('carta')
    def anim(f): e=1-sm(fra(f,2,14)); th=math.radians(12-104*sm(fra(f,16,38))); r=1.75+13*e+9*sm(fra(f,42,52)); c.matrix_basis=W0@Matrix.Translation((62.9-6*e,72+r*math.sin(th)-4*e,8+r*math.cos(th)))@Matrix.Rotation(math.pi/2-th,4,'X')@Matrix.Diagonal((.52,.6,.56,1))
    return dict(n=56,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.carta'),mar=.03)
exec(compile(open('/home/claude/corso/lezioni/F02/nuove2.py').read(),'/home/claude/corso/lezioni/F02/nuove2.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/F02/nuove9.py').read(),'/home/claude/corso/lezioni/F02/nuove9.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/F02/nuove18.py').read(),'/home/claude/corso/lezioni/F02/nuove18.py','exec'),globals())
