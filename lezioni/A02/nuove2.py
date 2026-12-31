
if 'mattonelle' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/spaccato.py').read(),'spaccato.py','exec'),globals())
C2P=eval(__import__('os').environ.get('CAM2P','((6,131,76),(8.6,112.2,6),50,12,(4,114,8))'))
def presa2(x,y,z=0.):
    b,_=mat('presa_b2',c=(.80,.80,.77),r=.30,coat=.2); d,_=mat('presa_d2',c=(.70,.70,.67),r=.35); n_,_=mat('presa_n2',c=(.010,.010,.010),r=.8); O=[]
    O.append(scatola('presa',v3(x,y,z+.35),(1.22,.07,.82),b,.030)); O.append(scatola('presa',v3(x,y,z+.62),(.735,.05,.52),d,.012))
    for k in (-1,0,1):
        q=scatola('presa',v3(x+k*2.36,y,z+.80),(.226,.06,.49),b,.012); scava(q,[tubo_s([(x+k*2.36,y+j,z-.5),(x+k*2.36,y+j,z+3)],.25,.1,n_,'t',cavo=False,n=24) for j in (-1.3,0,1.3)]); O.append(q)
        for j in (-1.3,0,1.3): O.append(tubo_s([(x+k*2.36,y+j,z+.45),(x+k*2.36,y+j,z+.70)],.262,.1,n_,'presa',cavo=False,n=24))
    [o.__setitem__('nome','presa') for o in O]; return O
@ripresa
def a02_presa():
    luce_stanza('apartment',330,.70,[('finestra',(-8,-14,20),(0,0,11.4),(6,6),1500,(1,.985,.95)),('riempi',(11,-12,14),(0,0,11.4),(6,6),520,(.95,.975,1))]); mattonelle(-75,75,100.2,175,0,15,smalto_s((.62,.63,.58),'smalto_a2'),.3,1.,'piastrelle',True,0.); bl('muro',-80,80,60,180,-6,-1.0,M_PARETE()); pi=bl('piano_a2',-80,80,96,100,-.5,62,m_spac('piano_a2',(.36,.25,.16),(.46,.33,.21),.38,.5,.12,.01),.35); pi['nome']='piano_a2'
    X,Y=0.,116.; presa2(X,Y); O,posa=tester_su((0,0,0),'0 V',su=False); F=LCD_T; bpy.context.view_layer.update(); I=W0.inverted(); nm_=lambda o: int(o.name.split('.')[-1]) if '.' in o.name and o.name.startswith('a_tester') else -1
    ro=[o for o in O if 38<=nm_(o)<=47]; ne=[o for o in O if 48<=nm_(o)<=57]; ca=[o for o in O if nm_(o) in (59,61)]; col=[(o.material_slots[0].material if o.material_slots else None) for o in ca]; corpo=[o for o in O if o not in ro+ne+ca]; W={o.name:o.matrix_world.copy() for o in O}
    px,pz=31.2,9.; B=Matrix.Translation((px,105.7,pz))@Matrix.Rotation(math.radians(-24),4,'Y')@Matrix.Translation((0,-5.6,0))@Matrix.Rotation(math.radians(-13),4,'X')@Matrix.Translation((0,5.6,0)); [setattr(o,'matrix_world',W0@B@I@W[o.name]) for o in corpo]
    PZ=[]; CV=[]
    for L,tip,dy,d in ((ro,(.85,0,.55),1.3,(-.18,.24,1.)),(ne,(-.80,0,-.15),-1.3,(-.10,-.34,1.))):
        ax=Vector((.9,12.4,.75)).normalized() if L is ro else Vector((-.9,12.4,-.9)).normalized(); dd=Vector(d).normalized(); T=Vector((X,Y+dy,.35)); PZ.append((L,Matrix.Translation(T)@ax.rotation_difference(dd).to_matrix().to_4x4()@Matrix.Translation(-Vector(tip)),dd,T+dd*13.1))
    def filo(i,e,dd):
        (bx,by,bz),giu=((-11.3,-3.0,4.6),5.) if i==0 else ((-13.4,-3.0,4.6),8.); s=B@Vector((bx,by,bz)); P=[e,e+dd*3.5,e+dd*6.+Vector((4,-giu*.8,1.5)),Vector(((e.x+s.x)/2+2,100.6,20+giu*.4)),Vector((s.x-5,100.6,s.z+8)),s+Vector((-.6,-.6,4.6)),s+Vector((0,0,1.0)),s]; return [tuple(p) for p in P]
    for i,((L,M,dd,e),m) in enumerate(zip(PZ,col)): c=CavoV(filo(i,e,dd),.17,m or mat('cavo_t2',c=(.02,.02,.02),r=.5)[0],'tester',n=14,q=90); c.o['nome']='tester'; CV.append(c)
    DI=[o for o in O if o not in ca and o.name.startswith(('tester','vetro_t'))]; [bpy.data.objects.remove(o) for o in ca]; cam_cm(*eval(__import__('os').environ.get('CAM2P','((-33,127,58),(11.8,111.2,2),48,11,(4,113,3))')))
    def anim(f):
        for i,(a,b) in ((1,(3,14)),(0,(17,28))):
            L,M,dd,e=PZ[i]; q=1-sm(fra(f,a,b)); s=dd*(7.5*min(1.,q*1.7))+(Vector((3.,-9.,2.)) if i else Vector((-1.,-8.,8.)))*max(0.,(q-.45)/.55)**1.3; [setattr(o,'matrix_world',W0@Matrix.Translation(s)@M@I@W[o.name]) for o in L]; CV[i].posa(filo(i,e+s,dd))
        k='0 V' if f<29 else '187 V' if f<31 else '229 V' if f<34 else '230 V'; F.metti(lcd_tester(k),k)
    return dict(n=46,anim=anim,camp=12,lastra=80,mobili=ro+ne+[c.o for c in CV]+DI,mar=.03)
# ---------- 26/12, sue parole: «i fili del tester non toccano bene, vedi bene» — i fili veri dello scaldabagno, e le punte che toccano le due viti ----------
def fili_boiler2(Z,p):
    Z.mostra('boil.morsetti',False); ot,_=mat('ott_v2',c=(.68,.49,.19),m=1.,r=.26); ce,_=mat('cer_v2',c=(.80,.78,.71),r=.42,coat=.15); bu,_=mat('buio_v2',c=(.03,.025,.02),r=.9); gr,_=mat('pvc_v2',c=(.52,.53,.54),r=.45)
    fi=lambda n,c: mat('filo_v2'+n,c=c,r=.36,coat=.15)[0]; mar,blu,gia=fi('m',(.16,.065,.030)),fi('b',(.012,.085,.42)),fi('g',(.62,.55,.03)); S1,S2=Vector((p[0]-.95,p[1],p[2]+.55)),Vector((p[0]+.80,p[1],p[2]-.15)); u=(S2-S1).normalized(); w=Vector((-u.z,0,u.x)); w=w if w.z>0 else -w; C=(S1+S2)/2
    R_=Matrix.Rotation(math.atan2(-u.z,u.x),4,'Y'); N=[]
    def met(o,c,nome): o.matrix_world=W0@Matrix.Translation(c)@R_@W0.inverted(); o['nome']=nome; N.append(o); return o
    for k,S in enumerate((S1,S2)):
        met(scatola('cella2',(0,0,0),(1.78*K,1.55*K,1.50*K),ce,.022),S+Vector((0,1.10,0)),'boil.morsetti')
        for y0,y1,r in ((.0,.30,.44),(.30,.42,.54)): q=cil('vite2',[(.001,y0),(r-.04,y0),(r,y0+.05),(r,y1),(.001,y1)],ot,40); q.matrix_world=Matrix.Translation(v3(S.x,S.y,S.z)); q['nome']='boil.morsetti'; N.append(q)
        t=met(scatola('taglio2',(0,0,0),(.80*K,.11*K,.07*K),bu,.0),S+Vector((0,.018,0)),'boil.morsetti'); t.matrix_world=t.matrix_world@Matrix.Rotation(.7+k,4,'Z')
        b=cil('ingresso2',[(.001,0),(.26,0),(.26,.10),(.001,.10)],bu,28); b.matrix_world=W0@Matrix.Translation(S+Vector((0,1.10,0))+w*.785)@R_@Matrix.Rotation(-math.pi/2,4,'X')@W0.inverted(); b['nome']='boil.morsetti'; N.append(b)
    met(scatola('piede2',(0,0,0),(4.3*K,.7*K,.25*K),ce,.01),C+Vector((0,1.95,0)),'boil.morsetti')
    F1,F2=S1+Vector((0,1.10,0))+w*.62,S2+Vector((0,1.10,0))+w*.62; G=Vector((-2.4,p[1]-1.1,33.0))
    L=[(mar,[G+Vector((-.8,.10,0)),G+Vector((.5,.12,.10)),Vector((F1.x-1.2,p[1]+.35,F1.z+1.7)),F1+w*1.0,F1],'filo_fase'),(blu,[G+Vector((-.8,-.12,.05)),G+Vector((.8,-.25,.35)),Vector((F2.x-1.6,p[1]-.05,F2.z+3.3)),F2+w*1.3+Vector((.15,0,0)),F2],'filo_neutro'),(gia,[G+Vector((-.8,0,.16)),G+Vector((.2,.20,.7)),G+Vector((-1.0,.85,1.5)),Vector((-4.7,109.35,32.7)),Vector((-5.3,109.62,31.75))],'filo_terra')]
    for m,P,n in L: q=CavoV([tuple(v) for v in P],.155,m,n,n=14,q=70).o; q['nome']=n; N.append(q)
    q=CavoV([(-25,109.6,4),(-17,109.3,16),(-12.0,108.9,27.1),(-7.6,108.4,27.6),(-5.5,108.0,30.9),tuple(G)],.40,gr,'cavo_boil',n=20,q=110).o; q['nome']='cavo_boil'; N.append(q)
    a=cil('occhiello2',[(.36,0),(.72,0),(.72,.09),(.36,.09)],ot,40,True); a.matrix_world=Matrix.Translation(v3(-5.3,109.72,30.8)); a['nome']='filo_terra'; b=cil('dado2',[(.001,-.42),(.52,-.42),(.60,-.34),(.60,0),(.001,0)],mat('zinc_v2',c=(.55,.56,.57),m=1.,r=.38)[0],6,False,False); b.matrix_world=Matrix.Translation(v3(-5.3,109.72,30.8)); b['nome']='filo_terra'; N+=[a,b]
    [setattr(o,'hide_render',True) for o in Z.oggetti('boil.flangia') if o.name.startswith('boil_flangia.001')]
    for A_,B_,m,n in ((S1+Vector((0,1.1,0))-w*.7,Vector((.30,107.9,28.9)),mar,'filo_fase'),(S2+Vector((0,1.1,0))-w*.7,Vector((.25,107.2,27.6)),blu,'filo_neutro')): q=CavoV([tuple(A_),tuple(A_-w*.9+Vector((-.2,-.2,0))),tuple(B_+Vector((1.3,.25,-.5))),tuple(B_)],.13,m,n,n=12,q=40).o; q['nome']=n; N.append(q)
    return S1,S2,N
def tester_appeso2(Z,Pb,scritta='0 V'):
    O,posa=tester_su(Pb,scritta); bpy.context.view_layer.update(); I=W0.inverted(); nm_=lambda o: int(o.name.split('.')[-1]) if '.' in o.name and o.name.startswith('a_tester_sotto') else -1
    ro=[o for o in O if 38<=nm_(o)<=47]; ne=[o for o in O if 48<=nm_(o)<=57]; ca=[o for o in O if nm_(o) in(59,61)]; mc=[(o.material_slots[0].material if o.material_slots else None) for o in sorted(ca,key=nm_)]; [setattr(o,'hide_render',True) for o in ca]; Mi=(W0@Matrix.Translation(Pb)@I).inverted(); W={o.name:Mi@o.matrix_world.copy() for o in ro+ne}
    for o in ro+ne:
        o.parent=None; o.matrix_world=W0@Matrix.Translation(Pb)@I@W[o.name]
    T=bvh_mondo([o for o in Z.oggetti('boiler') if not o.hide_render]); x,z=Pb[0]-13.8,Pb[2]+1.75; h=T.ray_cast(v3(x,Pb[1]-2,z),Vector((0,0,1)),40)[0]; y=h.z/K if h else 112.; ne_,_=mat('magn_v2',c=(.02,.02,.022),r=.45); mg=cil('calamita2',[(.001,0),(1.5,0),(1.62,.12),(1.62,.62),(1.5,.72),(.001,.72)],ne_,48); mg.matrix_world=Matrix.Translation(v3(x,y-.70,z)); mg['nome']='calamita2'
    na,_=mat('nastro_v2',c=(.035,.035,.04),r=.8); nb=scatola('nastro2',v3(x,(y-.3+Pb[1]+.6)/2,z+.05),(1.5*K,.16*K,(y-.3-Pb[1]-.6)*K),na,.004); nb['nome']='calamita2'
    b1,b2=Vector(Pb)+Vector((-11.1,-12.1,4.6)),Vector(Pb)+Vector((-13.4,-12.1,4.6)); tip=(Vector((-.95,0,.55)),Vector((.80,0,-.15))); ax=(Vector((-.9,-12.4,.75)).normalized(),Vector((.9,-12.4,-.9)).normalized()); C=[]
    def punti(e,dd,s,giu): return [tuple(e),tuple(e+dd*2.6),tuple(e+dd*5.+Vector((-1.6,-giu*.5,.4))),tuple(Vector(((e.x+s.x)/2,min(e.y,s.y)-giu,(e.z+s.z)/2+3.))),tuple(s+Vector((.8,-giu*.55,3.4))),tuple(s+Vector((0,-.3,1.3))),tuple(s)]
    for m,s,g in ((mc[0],b1,6.),(mc[1],b2,8.6)): c=CavoV(punti(Vector((0,95,34)),Vector((0,-1,0)),s,g),.17,m,'tester',n=14,q=80); c.o['nome']='tester'; C.append((c,s,g))
    def punta(k,T_,dd):
        dd=Vector(dd).normalized(); M=Matrix.Translation(T_)@ax[k].rotation_difference(dd).to_matrix().to_4x4()@Matrix.Translation(-tip[k])
        for o in (ro,ne)[k]: o.matrix_world=W0@M@I@W[o.name]
        c,s,g=C[k]; c.posa(punti(Vector(T_)+dd*13.05,dd,s,g))
    return O,punta,ro+ne+[c.o for c,*_ in C]
P2T=(3.7,108.85,29.4)
@ripresa
def a02_tester():
    Z=boiler2(((21,85.8,76),(-4.6,104.5,27),59,11,(2,107.5,29.4))); S1,S2,N=fili_boiler2(Z,P2T); O,punta,mob=tester_appeso2(Z,(1.6,108.3,28.6)); D1,D2=(-.26,-1,.30),(.30,-1,.26); n1,n2=Vector(D1).normalized(),Vector(D2).normalized()
    def anim(f): a,b=1-sm(fra(f,3,20)),1-sm(fra(f,19,36)); punta(0,S1+n1*15*a+Vector((0,.015,0)),D1); punta(1,S2+n2*15*b+Vector((0,.015,0)),D2)
    return dict(n=44,anim=anim,camp=10,lastra=76,mobili=mob,mar=.03)

# ---------- 26/12, sue parole: «voglio il gesto di come si rompe, non un filmato che me lo fa vedere aperto» ----------
if 'parete2' not in globals(): exec(compile(open('/home/claude/corso/lezioni/C02/riprese.py').read(),'C02','exec'),globals())

@ripresa
def a02_calotta():
    Z=boiler2(((21,85.8,76),(-4.6,104.5,27),59,11,(2,107.5,29.4)),aperto=False); NF=[o for o in fili_boiler2(Z,P2T)[2] if o.get('nome')=='filo_terra']; Z.libera('boil.vite_calotta'); c=Vector(in_cm(Z.centro('boil.vite_calotta'))); A_,u=attrezzo('cacciavite_croce')
    def anim(f):
        e=1-sm(fra(f,2,12)); t=fra1(min(34,max(12,f)),12,34); v=sm(fra(f,34,42)); s=sm(fra(f,46,76)); u.matrix_basis=W0@Matrix.Translation(c+Vector((2*e+30*v,-.6-1.0*t-8*e-12*v,2*e+26*v)))@Matrix.Rotation(math.pi,4,'X')@Matrix.Rotation(t*2*math.pi*2,4,'Y'); M=Matrix.Translation(c+Vector((3*v,-1.0*t-6*v,3*v)))@Matrix.Rotation(-t*2*math.pi*2,4,'Y')@Matrix.Translation(-c)@Z.MW['boil.vite_calotta']; Z.metti('boil.vite_calotta',M); [setattr(o,'hide_render',v>.98) for o in Z.oggetti('boil.vite_calotta')]; Z.metti('boil.calotta',Matrix.Translation((2*s,-30*s,6*s))@Z.MW['boil.calotta']); [setattr(o,'hide_render',s<.12) for o in NF]
    return dict(n=86,anim=anim,camp=8,lastra=64,mobili=NF+Z.oggetti('boil.calotta','boil.vite_calotta')+A_.oggetti('a.cacciavite_croce'),mar=.03)
XA,ZA=2.,-5.2
def m_fibro2():
    m=bpy.data.materials.get('fibro2')
    if m: return m
    m,n=mat('fibro2',c=(.40,.41,.40),r=.95); mp=n('ShaderNodeMapping',{'Vector':n('ShaderNodeTexCoord').outputs['Object']}); mp.inputs['Scale'].default_value=(1,1,.16); t=n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':9.0,'Detail':7.0,'Roughness':.7}); q=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=q.color_ramp.elements; e[0].position=.36; e[0].color=(.26,.27,.265,1); e[1].position=.66; e[1].color=(.53,.54,.52,1); n.su('Base Color',q.outputs[0]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.5,'Distance':.05}); n.su('Normal',b.outputs[0]); return m
def orlo2(a,y0,s): return y0+1.7*math.sin(a*2+s)+1.1*math.sin(a*5+2*s)+.6*math.sin(a*11+s*3)
def tubo_fibro2(giu,su,nome='amianto2',N_=96):
    f=lambda q,a: orlo2(a,*q) if isinstance(q,tuple) else q; A=[2*math.pi*i/N_ for i in range(N_)]; V=[(r*math.cos(a)*K,r*math.sin(a)*K,(f(q,a)+(rgf.uniform(-.12,.12) if isinstance(q,tuple) else 0))*K) for r in (3.6,2.7) for q in (giu,su) for a in A]
    F=[(i,(i+1)%N_,N_+(i+1)%N_,N_+i) for i in range(N_)]+[(2*N_+(i+1)%N_,2*N_+i,3*N_+i,3*N_+(i+1)%N_) for i in range(N_)]+[(N_+i,N_+(i+1)%N_,3*N_+(i+1)%N_,3*N_+i) for i in range(N_)]+[(2*N_+i,2*N_+(i+1)%N_,(i+1)%N_,i) for i in range(N_)]; o=oggetto('fibro',V,F,m_fibro2()); o.location=v3(XA,0,ZA); o['nome']=nome; o.data.set_sharp_from_angle(angle=math.radians(40)); return o
rgf=np.random.default_rng(8)
def fibre2(y,seme,verso=1,n=120):
    fi,_=mat('fibra2',c=(.66,.67,.64),r=1.); rg=np.random.default_rng(seme+40); L=[]
    for i in range(n): a=rg.uniform(0,6.28); r=rg.uniform(2.75,3.6); d=Vector((math.cos(a)*rg.uniform(-.2,.6),math.sin(a)*rg.uniform(-.2,.6),verso*rg.uniform(.4,1.3))); p=Vector((r*math.cos(a),r*math.sin(a),orlo2(a,y,seme)-.25*verso)); w=tubo([p*K,(p+d*.6)*K,(p+d*1.2+Vector((rg.normal(0,.2),rg.normal(0,.2),0)))*K],.0022,4,fi,'f'); w.location=v3(XA,0,ZA); w['nome']='amianto2'; L.append(w)
    return L
def cocci_fibro2(giu,su,nv=2,na=5):
    O=[]; m=m_fibro2()
    for j in range(nv):
        off=.55*j
        for i in range(na):
            a0,a1=2*math.pi*i/na+off,2*math.pi*(i+1)/na+off; n=14; h=4; V=[]; hh=lambda a,k: orlo2(a,*giu)+(orlo2(a,*su)-orlo2(a,*giu))*min(1,max(0,(j+k/(h-1))/nv+(.10*math.sin(a*3+j*2) if 0<j+k/(h-1)<nv else 0)))
            for r in (3.6,2.7):
                for k in range(h):
                    for q in range(n): a=a0+(a1-a0)*(q/(n-1))+.10*math.sin(k*2.1+i)*(1 if q in(0,n-1) else 0)*0; V.append((r*math.cos(a),r*math.sin(a),hh(a,k)))
            c=np.mean(V,0); V=[((x-c[0])*.985*K,(y-c[1])*.985*K,(z-c[2])*.985*K) for x,y,z in V]; g=lambda s,k,q: s*h*n+k*n+q; F=[]
            for k in range(h-1):
                for q in range(n-1): F+=[(g(0,k,q),g(0,k,q+1),g(0,k+1,q+1),g(0,k+1,q)),(g(1,k,q+1),g(1,k,q),g(1,k+1,q),g(1,k+1,q+1))]
                F+=[(g(0,k,0),g(0,k+1,0),g(1,k+1,0),g(1,k,0)),(g(0,k+1,n-1),g(0,k,n-1),g(1,k,n-1),g(1,k+1,n-1))]
            for q in range(n-1): F+=[(g(0,0,q+1),g(0,0,q),g(1,0,q),g(1,0,q+1)),(g(0,h-1,q),g(0,h-1,q+1),g(1,h-1,q+1),g(1,h-1,q))]
            o=oggetto('coccio_f',V,F,m); o['nome']='amianto2'; p=(XA+c[0],c[2],ZA-c[1]); o.location=v3(*p); O.append((o,p,(a0+a1)/2))
    return O
class Polvere2:
    def __init__(s,n,p,t0,t1,r=(1.2,10.),seme=4,c=(.82,.81,.77),forte=.42,v=(12,8,20),largo=(2.2,3.,1.2)):
        rg=np.random.default_rng(seme); bpy.context.scene.cycles.transparent_max_bounces=64; m,k=mat('polv2',c=c,r=1.); oi=k('ShaderNodeObjectInfo'); tc=k('ShaderNodeTexCoord'); L=k('ShaderNodeVectorMath',{0:tc.outputs['Object']},operation='LENGTH'); ra=k('ShaderNodeMapRange',{'Value':L.outputs['Value'],'From Min':1.,'From Max':.05}); ra.interpolation_type='SMOOTHERSTEP'; no=k('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':1.7,'Detail':5.,'Roughness':.62},noise_dimensions='4D'); w=k('ShaderNodeMath',{0:oi.outputs['Random'],1:37.},operation='MULTIPLY'); k.t.links.new(w.outputs[0],no.inputs['W']); nr=k('ShaderNodeMapRange',{'Value':no.outputs[0],'From Min':.36,'From Max':.66}); sc=k('ShaderNodeSeparateColor',{0:oi.outputs['Color']}); a=k('ShaderNodeMath',{0:ra.outputs[0],1:nr.outputs[0]},operation='MULTIPLY'); b=k('ShaderNodeMath',{0:a.outputs[0],1:sc.outputs[0]},operation='MULTIPLY'); k.su('Alpha',b.outputs[0]); k.su('Emission Color',(*c,1)); k.b.inputs['Emission Strength'].default_value=.22; s.O=[]; s.forte=forte; s.r=r; s.dura=1.5
        for i in range(n): o=oggetto('polv2',[(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[(0,1,2,3)],m,False); o['nome']='polvere2'; o.visible_shadow=False; s.O.append((o,rg.uniform(t0,t1),np.array(p)+rg.normal(0,1,3)*np.array(largo),np.array((rg.normal(0,v[0]),rg.uniform(-3,v[1]),rg.uniform(3,v[2]))),rg.uniform(.6,1.25),rg.uniform(0,6.28)))
        s.oggetti=[o for o,*_ in s.O]
    def metti(s,f,fps=24.):
        bpy.context.scene.cycles.transparent_max_bounces=128; R_=bpy.context.scene.camera.rotation_euler.to_matrix().to_4x4()
        for o,t0,p,v,q,g in s.O:
            t=(f-t0)/fps; o.hide_render=bool(t<=0)
            if t<=0: continue
            d=.9*(1-math.exp(-t/.9)); x=p+v*d+np.array([0,1.2*t,0]); r=(s.r[0]+(s.r[1]-s.r[0])*(1-math.exp(-t/1.2)))*q; o.matrix_world=Matrix.Translation(v3(*x))@R_@Matrix.Rotation(g+.25*t,4,'Z')@Matrix.Scale(r*K,4); al=s.forte*min(1,t/.10)*math.exp(-t/s.dura); o.color=(al,al,al,1)
CAP2=((15,76,90),(1,61,-3),40,8,(2,61,-2))
@ripresa
def a02_apri():
    P=parete2(CAP2,(1,2,3,4),um=None); X,Y=P.C.X,P.C.Y; tubo_fibro2(18,102); rg=np.random.default_rng(5); T1=[18,33,47]; T2=[64,77,90,103]; C=[]; L=[]
    for (x0,y0),p0,t,s in (((-19.85,60.15),(-3.,66.),33,3),((.15,60.15),(4.,67.),35,4),((-19.85,40.15),(-3.,55.),47,6),((.15,40.15),(4.,54.),49,7)):
        for o,ce in cocci(x0,x0+19.7,y0,y0+19.7,-.8,0,P.sm,p0,13,s): d=math.hypot(ce[0]-p0[0],ce[1]-p0[1]); C.append((o,ce,p0)); L.append((o,(ce[0],ce[1],0.),t+(0 if d<7 else 2)+rg.uniform(0,3),(rg.normal(0,14)+ce[0]*.6,rg.uniform(-10,20),rg.uniform(35,90)),rg.uniform(-5,5,3)))
    TI=[(P.T[-1,3],T1[0]),(P.T[0,3],T1[0]),(P.T[-1,2],T1[1]),(P.T[0,2],T1[1])]; CR=[T1[0]]*26+[T1[1]]*26; ST=[scatola('stucco_c',v3(0,60,-.62),(40.1*K,.08,40*K),P.st)]; ST[0]['nome']='fughe'
    K_=Cade(L,1.); A_,c,alza,O=mazza_sc(); PT=[(-2.5,67.),(-2.5,66.),(2.5,55.5),(-7,73),(8.5,68),(-7.5,56),(8.,48)]; TT=T1+T2; Hf,H1=P.Hf,P.H1; Cf,C1=P.colori(Hf),P.colori(H1); T_=np.full_like(X,9.)
    for k,(a,b) in enumerate(PT[3:]): T_=np.minimum(T_,k+np.hypot((X-a)*.95,Y-b)/13.5+.45*(rum2(X,Y,4,17,3)-.5))
    T_=np.clip(T_,0,4.4); T_=T_/T_.max()*3.98
    S=Schegge(40,lambda t:(*PT[min(2,sum(1 for q in T1 if t>=q)-1 if t>=T1[0] else 0)],.2),33,52,(.05,.24),4,1.,((.62,.40,.27),(.70,.68,.62)),'polvere2',(30,120)); S2=Schegge(150,lambda t:(*PT[3+min(3,max(0,sum(1 for q in T2 if t>=q)-1))],-2.5),64,108,(.10,.95),7,1.,((.50,.19,.09),(.55,.52,.47),(.42,.40,.37)),'macerie',(25,100)); D=Polvere2(26,(1,60,-1),64,110,(1.2,6.),3,(.80,.74,.68),.16,(10,6,16),(5.,8.,.8))
    def anim(f):
        k=sum(1 for t in TT if f>=t); j=min(len(PT)-1,k); i0=max(0,j-1); u=sm(fra(f,TT[i0]+2,TT[i0]+9)) if 0<k<len(TT) else 1.; x=PT[i0][0]+(PT[j][0]-PT[i0][0])*u; y=PT[i0][1]+(PT[j][1]-PT[i0][1])*u; v=1-sm(fra(f,2,14))+sm(fra(f,110,124)); z=(-.10 if j<3 else -2.4)-.4*min(1,max(0,f-TT[j])/2.) if j<len(TT) else -2.6
        [setattr(o,'hide_render',f>=q) for o,q in TI]; [setattr(o,'hide_render',f>=T1[0]) for o in ST]; [setattr(q[0],'hide_render',f<r_) for q,r_ in zip(C,CR)]
        for (o,ce,p0),(_,p,t,*_r) in zip(C,L):
            if f<t: d=.05*min(k,2); o.location=v3(ce[0]+d*(ce[0]-p0[0])*.08,ce[1]+d*(ce[1]-p0[1])*.08,.12*min(k,2)*(1 if math.hypot(ce[0]-p0[0],ce[1]-p0[1])<8 else .3)); o.rotation_euler=(0,0,0)
        r=math.sin(math.pi*min(1,max(0,u)))*(1 if 0<k<len(TT) else 0); sg=1 if x>XA else -1; c.matrix_basis=W0@asse_y((x+sg*8*v,y+5*v,z+18*v+4.*r),(.30*sg,.40,.86),160 if sg>0 else 20); alza(max(colpi(f,TT,24,7),30*v)); K_L=[q for q in zip(C,L) if f>=q[1][2]]
        for (o,ce,p0),(_,p,t,w,g) in K_L: a=(f-t)/24.; b=min(a,(w[1]+math.sqrt(w[1]**2+1960*(p[1]-.8)))/980); o.location=v3(p[0]+w[0]*b,p[1]+w[1]*b-490*b*b,p[2]+w[2]*b); o.rotation_euler=tuple(np.array(g)*b)
        n_=sum(1 for t in T2 if f>=t)+(min(1,max(0,(f-max([t for t in T2 if f>=t] or [f]))/4.))-1 if any(f>=t for t in T2) else 0); a=T_<n_; P.C.metti(np.where(a,Hf,H1),np.where(a[...,None],Cf,C1)); S.metti(f); S2.metti(f); D.metti(f)
    return dict(n=128,anim=anim,camp=8,lastra=48,mobili=O+[o for o,*_ in C]+[o for o,_ in TI]+S.oggetti+S2.oggetti+D.oggetti+[P.C.o],mar=.02)
@ripresa
def a02_rompe():
    P=parete2(CAP2,(1,2,3,4),um=None); P.C.metti(P.Hf,P.colori(P.Hf)); B1,B2=(60.,2),(73.,5); I=tubo_fibro2(18,102); G=[tubo_fibro2(18,B1),tubo_fibro2(B2,102)]+fibre2(*B1,1)+fibre2(*B2,-1); C=cocci_fibro2(B1,B2); rg=np.random.default_rng(9); T=[20,36]; tr=T[1]; L=[]
    for o,p,a in C: d=Vector((math.cos(a),0,-math.sin(a))); L.append((o,p,tr+rg.uniform(0,3),(d.x*rg.uniform(10,40)+rg.normal(0,8),rg.uniform(-10,30),max(12,d.z*50+rg.uniform(20,60))),rg.uniform(-6,6,3)))
    K_=Cade(L,1.); A_,c,alza,O=mazza_sc(); S=Schegge(60,lambda t:(XA,67,-1.8),tr,tr+5,(.05,.40),4,1.,((.48,.49,.47),(.66,.67,.64)),'amianto2',(20,90)); D=Polvere2(44,(XA,66.5,-2.),tr,tr+8,(1.8,10.5),6,(.84,.84,.81),.46,(16,13,24),(2.2,3.6,1.4))
    def anim(f):
        rot=f>=tr; I.hide_render=rot; [setattr(o,'hide_render',not rot) for o in G+[o for o,*_ in C]]; K_.metti(f); k=sum(1 for t in T if f>=t); v=1-sm(fra(f,2,14))+sm(fra(f,41,54)); w=.8*(1-min(1,max(0,f-T[0])/2.)) if k<2 else -1.2*min(1,(f-tr)/2.)
        c.matrix_basis=W0@asse_y((XA-1.6-9*v,67.5+5*v,-1.75+w*.4+20*v),(-.34,.36,.87),20); alza(max(colpi(f,T,24,8),30*v)); S.metti(f); D.metti(f)
    return dict(n=88,anim=anim,camp=10,lastra=48,mobili=O+[I]+G+[o for o,*_ in C]+S.oggetti+D.oggetti,mar=.02)
@ripresa
def a02_porta():
    exec(compile(open('/home/claude/corso/lezioni/comuni/porta.py').read(),'porta.py','exec'),globals()); A,F,gira=porta_c(((26,150,214),(1,124,0),38,9,(0,128,0)),True)
    def anim(f): gira(1-sm(fra(f,5,40))); q=1-sm(fra(f,46,66)); F[-1].matrix_world=Matrix.Translation(v3(0+34*q,150-26*q,.16+70*q))@Matrix.Rotation(math.pi/2-.5*q,4,'X'); [setattr(o,'hide_render',f<45) for o in F[:-1]]
    return dict(n=78,anim=anim,camp=8,lastra=56,mobili=A+F[:-1],mar=.02)
