
exec(compile(open('/home/claude/corso/lezioni/E02/riprese.py').read(),'/home/claude/corso/lezioni/E02/riprese.py','exec'),globals())
FL=('flex_f','flex_f.dado','flex_f.codolo'); C4=((27,76,62),(6,63,5),46,7,(7.5,60,4)); C4_V=((22,69,38),(7.4,58.6,4.4),52,7,(7.5,59.3,4)); C4_SU=((8.5,60,17),(1.6,80.6,5.2),50,8,(1,82,5)); ND=(7.5,59.3,3.6)
def nomi4():
    for o in bpy.data.objects:
        if o.get('nome')=='flessibile' and o.name.startswith('flex_'): o['nome']='.'.join(o.name.split('.')[0].replace('flex_','flex-').replace('_','.').replace('flex-','flex_').split('.'))
def sotto4(cam,via=(),tub=None): Z=bagno_e01(cam,tub=tub); nomi4(); torcia_luce((cam[0][0]*.7,cam[0][1]+4,cam[0][2]+14),cam[4],20); [Z.mostra(i,False) for i in via]; return Z
def chiusi4(Z): [Z.muovi(k+'.comando',giri=-.25) for k in ('arresto_f','arresto_c') if k+'.comando' in Z.P]; return Z
def vano_lavabo(Z,x1=17.,z1=10.4,top=82.35,R=2.2):
    O=Z.oggetti('lavabo'); T=bvh_di(O); ce=next(sl.material for o in O for sl in o.material_slots if sl.material and 'ceram' in sl.material.name); M=lambda k,op,a,b=None: k('ShaderNodeMath',{0:a} if b is None else {0:a,1:b},operation=op).outputs[0]
    giu=lambda x,z: (lambda h: h.z/K if h else 70.)(T.ray_cast(v3(x,45,z),Vector((0,0,1)),20)[0]); dentro=lambda k,s: M(k,'MULTIPLY',M(k,'MULTIPLY',M(k,'LESS_THAN',M(k,'ABSOLUTE',s.outputs[0]),x1*K),M(k,'GREATER_THAN',s.outputs[1],-z1*K)),M(k,'LESS_THAN',s.outputs[2],(top+.5)*K))
    X=np.linspace(-x1,x1,70); Y=np.linspace(0,z1,30); h=lambda x,z: (lambda d: top if d>R else top-R+math.sqrt(max(0,R*R-(R-d)**2)))(min(x1-abs(x),z1-z)); V=[v3(x,h(x,z),z) for z in Y for x in X]; n=len(X); F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(Y)-1) for i in range(n-1)]; o=oggetto('vano',V,F,ce); o['nome']='lavabo'
    B=[(-x1,z) for z in Y]+[(x,z1) for x in X[1:]]+[(x1,z) for z in Y[::-1][1:]]; V=[v3(x,top-R,z) for x,z in B]+[v3(x,min(giu(x,z),top-R)-.02,z) for x,z in B]; m=len(B); w=oggetto('vano_p',V,[(i,i+1,m+i+1,m+i) for i in range(m-1)],ce); w['nome']='lavabo'
    _ritaglio(O,dentro); _ritaglio([o],lambda k,s: M(k,'LESS_THAN',M(k,'ADD',M(k,'POWER',s.outputs[0],2.),M(k,'POWER',M(k,'ADD',s.outputs[1],5*K),2.)),(1.75*K)**2))
    V,F=tornio([(1.75*K,0),(1.75*K,(85.-top)*K)],64); q=oggetto('foro_l',V,F,ce); q.location=v3(0,top,5); q['nome']='lavabo'; bu,_=mat('buio_l',c=(.03,.03,.032),r=.8); V,F=tornio([(.001,0),(1.75*K,0)],48); q=oggetto('foro_b',V,F,bu); q.location=v3(0,84.95,5); q['nome']='mix'; torcia_luce((7,50,22),(0,82,5),110)
def gocc4(G,f,p,T,fondo): 
    for k,o in enumerate(G):
        u=(f+k*T*.0)%T; a=T*.6
        if u<a: r=.08+.20*u/a; o.location=v3(p[0],p[1]-r*.8,p[2]); o.scale=(r*K,)*3; o.hide_render=False
        else: w=(u-a)/24; y=p[1]-.4-490*w*w; o.location=v3(p[0],y,p[2]); o.scale=(.028,.028,.036); o.hide_render=bool(y<fondo)
@ripresa
def d04_goccia():
    Z=sotto4(((17,63,31),(7.3,56.0,4.6),50,7,(7.5,57,4.5))); G=[goccia_mesh() for _ in range(2)]; T=30; a=.55; su=lambda r,y: (7.5+r*math.sin(a),y,3.6+r*math.cos(a))
    VIA=[su(1.10,58.35),su(1.12,57.4),su(1.12,56.5),(8.55,55.9,4.35),(8.74,55.0,4.35),(8.35,54.05,4.35),(7.95,53.62,4.35)]; VT=[12,14.5,17,19,21,23.5,25]
    def anim(f):
        for k,o in enumerate(G):
            u=f-k*T
            if u<0: o.hide_render=True; continue
            if u<12: r=.08+.20*u/12; p=su(1.06,58.6); o.location=v3(p[0],p[1]-r*.8,p[2]); o.scale=(r*K,)*3; o.hide_render=False
            elif u<25: p=[float(np.interp(u,VT,[q[i] for q in VIA])) for i in range(3)]; o.location=v3(*p); o.scale=(.026,.026,.038); o.hide_render=False
            else: w=(u-25)/24.; y=53.4-490*w*w; o.location=v3(7.95,y,4.35); o.scale=(.028,.028,.044); o.hide_render=bool(y<30)
    return dict(n=60,anim=anim,camp=8,lastra=44,mobili=G,mar=.02)
@ripresa
def d04_secchio():
    Z=bagno_e01(((34,86,92),(6,22,12),40,8,(7,24,10))); torcia_luce((24,90,70),(7,20,10),34); q=secchio('#3f7fae'); q.location=v3(7.6,.2,16.0); q.rotation_euler=(0,0,.5); am=acqua(sporca=.34,nome='acqua_v',tinta=(.62,.70,.72)); V,F=tornio([(1.215,0),(.001,0)],64); w=oggetto('pelo_s',V,F,am); w['nome']='acqua_secchio'; w.location=v3(7.6,24.0,16.0); Pz=Pozza((17,.06,31),4); Pz.posa(25)
    return dict(n=1,anim=lambda f:None,camp=12,lastra=60)
@ripresa
def d04_corrente():
    Z=bagno_e01(((-2,74,150),(-22,8,38),44,9,(-26,4,42)),mob=True); torcia_luce((-6,84,120),(-26,4,42),40); return dict(n=1,anim=lambda f:None,camp=12,lastra=60)
def rovina(Z,i='flex_f'):
    ru,n=mat('ruggine4',c=(.24,.09,.03),r=.9); tc=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':9.0,'Detail':7.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.8,'Distance':.03}); n.su('Normal',b.outputs[0]); r=n('ShaderNodeValToRGB',{0:t.outputs[0]}); r.color_ramp.elements[0].color=(.10,.04,.02,1); r.color_ramp.elements[1].color=(.42,.17,.05,1); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.68; n.su('Base Color',r.outputs[0]); return ru
def flessibile4(P,L,brutto=False,nome='flex_nuovo'):
    ac,n=mat('treccia4',c=(.60,.61,.62),m=1.,r=.34); 
    V=curva([P(u,v,0) for u,v in L],.05,.35); o=tubo(V,.052,28,ac,'treccia'); uv=None; N_=len(V); 
    tc=n('ShaderNodeTexCoord'); w1=n('ShaderNodeTexWave',{'Vector':tc.outputs['Object'],'Scale':22.0},wave_type='BANDS',bands_direction='DIAGONAL'); mp=n('ShaderNodeMapping',{'Vector':tc.outputs['Object'],'Rotation':(0,0,math.pi/2)}); w2=n('ShaderNodeTexWave',{'Vector':mp.outputs[0],'Scale':22.0},wave_type='BANDS',bands_direction='DIAGONAL'); mx=n('ShaderNodeMath',{0:w1.outputs[0],1:w2.outputs[0]},operation='MULTIPLY'); b=n('ShaderNodeBump',{'Height':mx.outputs[0],'Strength':.75,'Distance':.012}); n.su('Normal',b.outputs[0]); O=[o]; ni,_=mat('nichel4',c=(.66,.64,.60),m=1.,r=.22); ot,_=mat('ottone_2',c=(.72,.50,.19),m=1.,r=.26); go,_=mat('gomma_2',c=(.03,.03,.032),r=.55)
    def pezzo(p,d,prof,m,k=40): X,F=tornio(prof,k); q=oggetto('boc',X,F,m); q.location=p; q.rotation_euler=d.to_track_quat('Z','Y').to_euler(); O.append(q); return q
    a,b_=Vector(V[0]),Vector(V[min(6,N_-1)]); d=(b_-a).normalized(); e,g=Vector(V[-1]),Vector(V[-7]); h=(g-e).normalized()
    pezzo(a,d,[(.050,.0),(.066,.0),(.066,.20),(.050,.20)],ni); pezzo(e,h,[(.050,.0),(.066,.0),(.066,.20),(.050,.20)],ni); pezzo(a,d,[(.030,-.10),(.110,-.10),(.110,.02),(.055,.04),(.055,.0),(.030,.0)],ni,6); pezzo(a,d,[(.045,-.095),(.078,-.095),(.078,-.075),(.045,-.075)],go); pezzo(e,h,[(.001,-.24),(.044,-.24),(.050,-.22),(.050,-.06),(.062,-.05),(.062,.0),(.001,.0)],ot); pezzo(e,h,[(.046,-.09),(.058,-.09),(.058,-.07),(.046,-.07)],go)
    if brutto:
        ru=rovina(None); rg=np.random.default_rng(4); i0,i1=int(N_*.04)+3,int(N_*.24); c=Vector(V[(i0+i1)//2]); q=tubo(V[i0:i1],.0535,28,ru,'ruggine'); O.append(q); bo,_=mat('gomma_g',c=(.03,.03,.033),r=.35,coat=.3); me=bpy.data.meshes.new('gonf'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=32,v_segments=20,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(bo); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); s=bpy.data.objects.new('gonfiore',me); bpy.context.scene.collection.objects.link(s); t=(Vector(V[(i0+i1)//2+2])-Vector(V[(i0+i1)//2-2])).normalized(); s.location=c+P.asse(P.v)*.016-P.asse(P.d)*.028; s.scale=(.062,.062,.105); s.rotation_euler=t.to_track_quat('Z','Y').to_euler(); O.append(s)
        for k in range(26): p=Vector(V[int(rg.integers(i0+2,i1-1))]); a_=rg.uniform(0,6.28); u=(P.asse(P.v)*math.cos(a_)-P.asse(P.d)*abs(math.sin(a_))).normalized(); z=p+u*.052; y=z+(u*rg.uniform(.04,.12)+t*rg.uniform(-.12,.12)); w=y+(u*rg.uniform(-.01,.06)+t*rg.uniform(-.08,.08)); f=tubo(curva([z,y,w],.02,.3),.0035,5,ac if k%3 else ru,'filo_rotto'); O.append(f)
    [x.__setitem__('nome',nome) for x in O]; return O
@ripresa
def d04_due():
    banco2(((0,40,30),(0,0,-1),50,9,(0,.6,0))); P=Piano((0,.62,0),(1,0,0),(0,0,-1),(0,-1,0)); flessibile4(P,[(-12.5,-5.2),(-7,-4.0),(0,-4.8),(7,-3.6),(12.5,-4.8)],True,'flex_vecchio'); flessibile4(P,[(-12.5,5.0),(-7,6.2),(0,5.4),(7,6.6),(12.5,5.4)]); return dict(n=1,anim=lambda f:None,camp=14,lastra=64)
@ripresa
def d04_treccia():
    banco2(((-8,14,15),(-8,.6,4.4),62,9,(-8,.8,4.6))); P=Piano((0,.62,0),(1,0,0),(0,0,-1),(0,-1,0)); flessibile4(P,[(-12.5,-5.2),(-7,-4.0),(0,-4.8),(7,-3.6),(12.5,-4.8)],True,'flex_vecchio'); return dict(n=1,anim=lambda f:None,camp=14,lastra=64)
@ripresa
def d04_dado():
    Z=chiusi4(sotto4(C4_V)); A_,c=attrezzo('chiave_fissa'); T=[(10,20),(28,38)]
    def anim(f): g=sum(sm(fra(f,a,b)) for a,b in T); r=sm(fra(f,20,28)); q=1-sm(fra(f,1,9))+sm(fra(f,40,48)); t=.12*g/2+.88*min(1,max(0,fra(f,50,74))); c.matrix_basis=W0@Matrix.Translation((ND[0]+6*q,ND[1]-3*q,ND[2]+14*q))@Matrix.Rotation(math.radians(118-52*g+52*r),4,'Y'); Z.muovi('flex_f.dado',giri=-3*t,lungo=0,su=(0,1.7*max(0,(t-.12)/.88),0))
    return dict(n=80,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.chiave_fissa')+Z.oggetti('flex_f.dado'),mar=.03)
@ripresa
def d04_codolo():
    Z=chiusi4(sotto4(C4_SU)); vano_lavabo(Z); Z.libera('flex_f.dado','flex_f.codolo')
    def anim(f):
        t=min(1,max(0,fra(f,3,42))); s=sm(fra(f,44,70)); M=Matrix.Translation((8.4*s,-(1.3*t+3.0*s),1.0*s))@Matrix.Translation((1.1,83,5))@Matrix.Rotation(-t*2*math.pi*2.4,4,'Y')@Matrix.Translation((-1.1,-83,-5)); M2=Matrix.Translation((8.4*s,-(1.3*t+3.0*s),1.0*s))
        Z.metti('flex_f.codolo',M@Z.MW['flex_f.codolo']); Z.metti('flex_f',M2@Z.MW['flex_f']); Z.metti('flex_f.dado',M2@Matrix.Translation((0,1.7,0))@Z.MW['flex_f.dado'])
    return dict(n=76,anim=anim,camp=8,lastra=44,mobili=Z.oggetti(*FL),mar=.03)
def sez4(cam=((0,1.9,14.2),(0,.9,0),66,10,(0,1,0))):
    from types import SimpleNamespace; S=SimpleNamespace(); sala_sez(cam); P=S.P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); ot,_=mat('ottone_2',c=(.72,.50,.19),m=1.,r=.30); ni,_=mat('nichel4',c=(.66,.64,.60),m=1.,r=.30); go,_=mat('gomma_2',c=(.03,.03,.032),r=.55); tr,_=mat('treccia_s',c=(.60,.61,.62),m=.8,r=.40); T=tinta_taglio
    giro(P,[(.45,0),(.80,0),(.80,-3.4),(.45,-3.4)],0,0,0,ot,T('tg_ott',(.80,.58,.20)),'arresto_f',64); [giro(P,[(.80,-z),(.86,-z-.06),(.80,-z-.12)],0,0,0,ot,T('tg_ott',(.80,.58,.20)),'arresto_f',64) for z in np.arange(.10,1.9,.14)]
    S.gua=giro(P,[(.45,0),(.78,0),(.78,.20),(.45,.20)],0,0,0,go,T('tg_gom',TG['gom']),'guarn_38',64); S.coda=[giro(P,[(.30,0),(.80,0),(.80,.24),(.46,.30),(.46,1.9),(.30,1.9)],0,.20,0,ot,T('tg_ott2',(.70,.50,.17)),'flex_nuovo',64),giro(P,[(.46,.9),(.72,.9),(.72,7),(.46,7)],0,.20,0,go,T('tg_tubo',(.13,.13,.14)),'flex_nuovo',64),giro(P,[(.72,.9),(.80,.9),(.80,7),(.72,7)],0,.20,0,tr,T('tg_tre',(.60,.61,.62)),'flex_nuovo',64),giro(P,[(.80,.8),(.92,.8),(.92,2.5),(.80,2.5)],0,.20,0,ni,T('tg_nic',(.62,.60,.55)),'flex_nuovo',64)]; S.dad=giro(P,[(.48,.24),(1.30,.24),(1.30,-1.45),(.87,-1.45),(.87,-.02),(.82,.02),(.48,.02)],0,.42,0,ni,T('tg_dad',(.50,.49,.46)),'flex_f.dado',6); S.F=Faccia(P,-1.4,1.4,-3.4,7.4,.012); return S
def tubo_acq(S,sopra): return S.F.zona([np.array([(-.44,-3.4),(.44,-3.4),(.44,.0),(-.44,.0)])]+([np.array([(-.44,-.02),(.44,-.02),(.44,.20),(-.44,.20)]),np.array([(-.29,.18),(.29,.18),(.29,7.3),(-.29,7.3)])] if sopra else []))
@ripresa
def d04_sezione():
    S=sez4(); z=tubo_acq(S,True); O=[S.gua]+S.coda+[S.dad]; M=[o.matrix_world.copy() for o in O]; up=S.P.asse(S.P.v)
    def anim(f):
        a=1-sm(fra(f,3,24)); b=1-sm(fra(f,20,44)); c=1-sm(fra(f,44,66)); s=1-sm(fra(f,66,76)); S.gua.matrix_world=Matrix.Translation(up*.62*a)@M[0]@Matrix.Diagonal((1,1,.72+.28*s,1)); d=.62*b-.0056*(1-s); [setattr(o,'matrix_world',Matrix.Translation(up*d)@m) for o,m in zip(S.coda,M[1:-1])]; S.dad.matrix_world=Matrix.Translation(up*(.62*b+.12*c-.0056*(1-s)))@M[-1]@Matrix.Rotation(c*4.2*0,4,'Z'); S.F.mostra(S.F.livello(z*(1 if f>80 else 0),-3.4+11*sm(fra(f,80,94))))
    return dict(n=100,anim=anim,camp=8,lastra=40,mobili=O+[S.F.o],mar=.03)
@ripresa
def d04_storta():
    S=sez4(); S.gua.matrix_world=S.gua.matrix_world@Matrix.Diagonal((1,1,.45,1)); S.F.mostra(S.F.livello(tubo_acq(S,True),20)); an,O=perde4(S); return dict(n=60,anim=an,camp=8,lastra=40,mobili=O,mar=.02)
def perde4(S):
    L=[(.40,.14),(.62,.15),(.84,.12),(.85,-.5),(.86,-1.45),(1.02,-1.55),(1.04,-1.75)]; R=[Rivolo([(s*u,v,.04) for u,v in L],None,.075,.06,m=filo_acqua(),onde=.2,nome='perdita',norm=(0,0,1),seme=3+i) for i,s in enumerate((1,-1))]; m=filo_acqua(); G=[]
    for i in range(4): g=goccia_mesh(); g.data=g.data.copy(); g.data.materials.clear(); g.data.materials.append(m); g['nome']='perdita'; G.append(g)
    def anim(f):
        t=sm(fra(f,2,24)); [r.posa(f*.6,.02+.98*t) for r in R]
        for i,g in enumerate(G): s=1 if i%2 else -1; u=(f+(i//2)*13+(5 if i%2 else 0))%26; k=u/26; g.hide_render=bool(f<22 or k<.02); g.location=v3(s*1.04,-1.8-2.6*k*k,.05); g.scale=(.0095,.0095,.012)
    return anim,[r.o for r in R]+G
@ripresa
def d04_curve():
    banco2(((0,52,40),(0,0,0),50,10,(0,.6,0))); P=Piano((0,.62,0),(1,0,0),(0,0,-1),(0,-1,0)); flessibile4(P,[(-15,-8),(-15,-3),(-15,3),(-15,9)],False,'flex_tirato'); flessibile4(P,[(-4.5,-8),(-4.6,-2),(-3.9,2.6),(-2.6,3.3),(-1.6,2.2),(-1.2,-2),(-1.0,-7)],False,'flex_piegato'); flessibile4(P,[(9,-8),(8.2,-2),(9.5,4.5),(13.0,7.0),(16.5,4.5),(17.6,-1),(17.2,-6)],False,'flex_giusto'); return dict(n=1,anim=lambda f:None,camp=14,lastra=64)
@ripresa
def d04_carta():
    Z=sotto4(C4_V); A_,c=attrezzo('carta_avvolta'); p_=(ND[0],ND[1]-.9,ND[2]); E_=Esce(p_,(.8,-1),6,(1,0,6))
    def anim(f): s=1-sm(fra(f,2,28)); c.matrix_basis=W0@Matrix.Translation(Vector(p_)+E_(s))
    return dict(n=40,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.carta_avvolta'),mar=.03)
@ripresa
def d04_vero():
    d=d04_dado(); a=d['anim']; bpy.context.scene.camera.data.lens*=2.4; return dict(n=1,anim=lambda f: a(79),camp=14,lastra=80)
@ripresa
def d04_vero2():
    d=d04_dado(); a=d['anim']; bpy.context.scene.camera.data.lens*=2.4; return dict(n=1,anim=lambda f: a(0),camp=14,lastra=80)
