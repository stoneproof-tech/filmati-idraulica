
YT,ZT=130.,3.9
def m_muro14(c=(.60,.575,.52)):
    m,n=mat('muro14',c=c,r=.93); g=n('ShaderNodeNewGeometry'); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':.9,'Detail':7.0,'Roughness':.6}); q=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=q.color_ramp.elements; e[0].position=.30; e[0].color=(c[0]*.78,c[1]*.76,c[2]*.72,1); e[1].position=.68; e[1].color=(*c,1); n.su('Base Color',q.outputs[0]); a=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':7.0,'Detail':6.0,'Roughness':.55}); b=n('ShaderNodeBump',{'Height':a.outputs[0],'Strength':.22,'Distance':.05}); n.su('Normal',b.outputs[0]); return m
def cantina(cam,luce=1.,hd='apartment'):
    luce_stanza(hd,200,.42,[('finestra',(-9,-16,22),(0,0,YT*K),(7,7),2300*luce,(1,.98,.95)),('riempi',(12,-14,14),(0,0,YT*K),(7,7),620*luce,(.94,.97,1)),('radente',(-13,-3.5,19),(0,0,YT*K),(3,5),420*luce,(1,.97,.92))]); w=scatola('muro',v3(0,140,-10),(70,2.0,28),m_muro14(),.0); w['nome']='muro'; m,n=mat('cem14',c=(.30,.295,.28),r=.75); g=n('ShaderNodeNewGeometry'); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':3.0,'Detail':8.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.25,'Distance':.03}); n.su('Normal',b.outputs[0]); p=scatola('pavimento',v3(0,-2,150),(70,32,.4),m,.0); p['nome']='pavimento'; cam_cm(*cam); return w
def su_muro(O,y=None,z=None,x=0.):
    T=Matrix.Translation(v3(x,YT if y is None else y,ZT if z is None else z))
    for o in (O if isinstance(O,(list,tuple)) else [O]): o.matrix_world=T@o.matrix_world
    return O
def rame14(x0=-160.,x1=160.,y=None,vecchio=False): O=rame_x(x0,x1,'tubo_rame',vecchio); return su_muro(O,y)
def rame_pancia(xa,xb,s,y=None,x0=-160.,x1=160.):
    y=YT if y is None else y; X=np.linspace(x0,x1,160); L=(xb-xa); f=lambda x: y-(s*(1-((2*x-xa-xb)/L)**2) if xa<x<xb else -(x-(xb if x>=xb else xa))*(4*s/L)*(1 if x>=xb else -1)*.35); o=tubo([v3(x,f(x),ZT) for x in X],.9*K,40,m_rame(True),'tubo_rame'); o['nome']='tubo_rame'; return o
AX14=Matrix((Vector((0,-1,0)),Vector((0,0,-1)),Vector((1,0,0)))).transposed().to_4x4()
class Collare14:
    def __init__(s,r=.9,gomma=True,ruggine=False,nome='collare14'):
        z,_=(mat('ruggine14',c=(.23,.085,.035),r=.9) if ruggine else mat('zinco14',c=(.60,.61,.63),m=1.,r=.30)); go,_=mat('gomma14',c=(.028,.028,.030),r=.62); cr,_=mat('vite14',c=(.66,.67,.69),m=1.,r=.22); ny,_=mat('tass14',c=(.36,.37,.38),r=.55); R=r+(.24 if gomma else .02); e=.15; s.R=R; A=[];B=[]; s.V=[]
        half=lambda R0,R1,a0,a1,m,w,nm_: estrudi(nm_,arco(R1,a0,a1,30)+arco(R0,a1,a0,30),-w,w,m,.02)
        A.append(half(R,R+e,93,267,z,1.0,nome)); B.append(half(R,R+e,-87,87,z,1.0,nome))
        if gomma: A.append(half(r+.015,R,92,268,go,1.22,'gomma14')); B.append(half(r+.015,R,-88,88,go,1.22,'gomma14'))
        for sg in (1,-1):
            for L,u in ((A,-.12),(B,.12)): b=estrudi(nome,[(u-.075,sg*R),(u+.075,sg*R),(u+.075,sg*(R+1.25)),(u-.075,sg*(R+1.25))],-1.0,1.0,z,.03); L.append(b)
            v=cil('vite14',[(.001,-.9),(.20,-.9),(.20,.25),(.40,.25),(.42,.32),(.42,.50),(.36,.58),(.001,.58)],cr,28); c=scatola('vite14',(0,0,.575*K),(.050,.011,.012),mat('intaglio14',c=(.03,.03,.03),r=.6)[0],.001); w=gruppo_t([v,c],None); s.V.append((w,sg,[v,c]))
        d=cil(nome,[(.40,0),(.72,0),(.75,.05),(.75,.62),(.72,.68),(.40,.68)],z,6,True,False); d.matrix_world=Matrix.Translation(v3(0,0,-(R+e+.62)))@Matrix.Rotation(math.pi/2,4,'X'); A.append(d); q=cil('barretta14',[(.001,0),(.38,0),(.38,ZT+3.4),(.001,ZT+3.4)],z,24); q.matrix_world=Matrix.Translation(v3(0,0,-(ZT+3.0)))@Matrix.Rotation(math.pi/2,4,'X'); A.append(q); t=cil('tassello14',[(.42,.02),(.50,.02),(.66,.03),(.66,.14),(.42,.14)],ny,32,True); t.matrix_world=Matrix.Translation(v3(0,0,-ZT))@Matrix.Rotation(math.pi/2,4,'X'); s.t=t
        fil=[o for o in A if o.name.startswith(('collare14','gomma14')) and o is not d]
        for o in fil+B: o.matrix_world=AX14@o.matrix_world
        s.A=gruppo_t(A,None); s.B=gruppo_t(B,None); s.oggetti=A+B+[o for _,_,L in s.V for o in L]; s.davanti=B+[o for _,_,L in s.V for o in L]
        for L,nm_ in ((A+B,None),): 
            for o in L: o['nome']='gomma14' if o.name.startswith('gomma14') else 'barretta14' if o.name.startswith('barretta') else nome
        t['nome']='tassello14'; [o.__setitem__('nome','vite14') for _,_,L in s.V for o in L]; s.oggetti.append(t)
    def posa(s,x,y=None,z=None,d=(0,0,0),apre=0.,viti=1.,giro=0.):
        y=YT if y is None else y; z=ZT if z is None else z; T=Matrix.Translation(v3(x+d[0],y+d[1],z+d[2])); s.A.matrix_world=T@Matrix.Rotation(math.radians(giro),4,'Y'); s.B.matrix_world=Matrix.Translation(v3(0,0,apre))@s.A.matrix_world; s.t.matrix_world=Matrix.Translation(v3(x,y,0))@Matrix.Rotation(math.pi/2,4,'X')
        for w,sg,_ in s.V: w.matrix_world=Matrix.Translation(v3(0,0,apre))@s.A.matrix_world@Matrix.Translation(v3(0,sg*(s.R+.72),.02+(1-viti)*.75))@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(-(1-viti)*4*math.pi,4,'Z')
    def testa(s,k,viti=1.): M=s.V[k][0].matrix_world; p=M@Vector((0,0,.6*K)); return (p.x/K,p.z/K,-p.y/K)
class Guaina14:
    def __init__(s,x0,x1,ri=.95,re=2.25,nome='guaina14',seme=1):
        m,n=mat('ela14',c=(.022,.023,.025),r=.80); g=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Object'],'Scale':60.0,'Detail':3.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.25,'Distance':.01}); n.su('Normal',b.outputs[0]); s.x0,s.x1,s.ri,s.re=x0,x1,ri,re; s.nx=max(2,int((x1-x0)/4)+2); s.nt=40; P=[]
        for x in np.linspace(x0,x1,s.nx): P+=[(x,u,r) for r in (ri,re) for u in np.linspace(-.5,.5,s.nt)]
        s.P=np.array(P); k=s.nt; F=[]
        for i in range(s.nx-1):
            for l in (0,1):
                for j in range(k-1): a=i*2*k+l*k+j; q=(a,a+1,a+1+2*k,a+2*k); F.append(q if l else q[::-1])
            for j in (0,k-1): a=i*2*k+j; F.append((a,a+k,a+3*k,a+2*k) if j else (a+2*k,a+3*k,a+k,a))
        for i in (0,s.nx-1):
            for j in range(k-1): a=i*2*k+j; F.append((a,a+1,a+1+k,a+k) if i==0 else (a+k,a+1+k,a+1,a))
        s.o=oggetto(nome,[(0,0,0)]*len(P),F,m); s.o['nome']=nome; [setattr(p,'use_smooth',True) for p in s.o.data.polygons]; s.o.data.set_sharp_from_angle(angle=.8); s.oggetti=[s.o]; s.metti(1.)
    def metti(s,k,d=(0,0,0),y=None,z=None):
        y=YT if y is None else y; z=ZT if z is None else z; span=math.radians(200+156*k); x,u,r=s.P.T; ro=r*(2*math.pi*.99)/span if k<1 else r; rm=(s.ri+s.re)/2; Rm=rm*(2*math.pi*.99)/span; a=u*span; rr=Rm+(r-rm); Z=z+d[2]+(rr*np.cos(a)-(Rm-rm)); Y=y+d[1]+rr*np.sin(a); s.o.data.vertices.foreach_set('co',(np.c_[x+d[0],-Z,Y]*K).astype(np.float32).ravel()); s.o.data.update()
def nastro14(x,re=2.25,w=2.4,nome='nastro14',k=1.):
    m,_=mat('nas14',c=(.060,.062,.066),r=.30,coat=.35); o=giro_ap(nome,[(re+.005,-w/2),(re+.035,-w/2+.04),(re+.035,w/2-.04),(re+.005,w/2)],m,-170*k,170*k if k<1 else 189.9,70); o['nome']=nome; o.matrix_world=Matrix.Translation(v3(x,YT,ZT))@Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Rotation(math.pi/2,4,'Y'); return o
def gocce14(x0,x1,n=260,seme=2,r=.9,pend=True):
    m,q=mat('cond14',c=(.90,.96,.98),r=.02); q.b.inputs['Transmission Weight'].default_value=.92; q.b.inputs['IOR'].default_value=1.333; rg=np.random.default_rng(seme); C=[];R=[]
    for i in range(n):
        x=rg.uniform(x0,x1); a=rg.uniform(-math.pi,math.pi); giu=max(0,-math.sin(a)); d=rg.uniform(.035,.085)*(1+1.5*giu*rg.uniform(.2,1)); y,z=(r+d*.25)*math.sin(a),(r+d*.25)*math.cos(a)
        if giu>.9 and rg.uniform()<.4: d*=1.5
        C.append(tuple(v3(x,YT+y-(d*.25 if giu>.7 else 0),ZT+z))); R.append(d*K)
    return palline(C,R,m,'condensa14')
def palline(C,R,m,nome,u=10,w=7):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=u,v_segments=w,radius=1.); bm.verts.ensure_lookup_table(); U=np.array([v.co[:] for v in bm.verts]); F=[tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); C=np.array(C); R=np.array(R); V=(C[:,None]+R[:,None,None]*U[None]).reshape(-1,3); k=len(U); me=bpy.data.meshes.new(nome); me.from_pydata(V.tolist(),[],[tuple(j+i*k for j in f) for i in range(len(C)) for f in F]); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; return o
def foro14(x,y=None,r=.55): m,_=mat('buio_p',c=(.006,.006,.006),r=1.); o=cil('foro14',[(.001,.0),(r,.0)],m,32); o.matrix_world=Matrix.Translation(v3(x,YT if y is None else y,.02))@Matrix.Rotation(math.pi/2,4,'X'); o['nome']='foro14'; return o
