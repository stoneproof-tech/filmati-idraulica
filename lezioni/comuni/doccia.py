
class GettiD:
    def __init__(s,P,V,r=.11,m=None,fondo=6.5,n=34,k=7,seme=1,nome='acqua',rompi=.5):
        s.P=np.array(P,float); s.V=np.array(V,float); s.r=r if hasattr(r,'__len__') else [r]*len(P); s.n,s.k=n,k; s.fo=fondo; s.ro=rompi; rg=np.random.default_rng(seme); N_=len(s.P); s.ph=rg.uniform(0,6.28,(N_,3)); m=m or acqua(sporca=.42,nome='getto_d',tinta=(.70,.82,.90)); F=[(i*n*k+j*k+a,i*n*k+j*k+(a+1)%k,i*n*k+(j+1)*k+(a+1)%k,i*n*k+(j+1)*k+a) for i in range(N_) for j in range(n-1) for a in range(k)]; me=bpy.data.meshes.new(nome); me.from_pydata([(0,0,-9)]*(N_*n*k),[],F); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(F)); s.o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(s.o); s.o['nome']=nome; s.o.visible_shadow=False
    def posa(s,f,forza=1.,da=-1e9,fino=1e9):
        n,k=s.n,s.k; s.o.hide_render=f<=da or forza<=.02
        if s.o.hide_render: return
        V=s.V*(.35+.65*forza); t1=(f-da)/24.; t0=max(0,(f-fino)/24.); th=np.linspace(0,2*np.pi,k,endpoint=False); A=np.zeros((len(s.P),n,k,3))
        for i in range(len(s.P)):
            vy=V[i,1]; h=max(.5,s.P[i,1]-s.fo); te=(vy+math.sqrt(vy*vy+4*490*h))/980. if vy>-1e8 else .1; a=min(t0,te); b=min(t1,te)
            if b-a<.004: A[i]=(0,-90,0); continue
            u=np.linspace(0,1,n)**.85; t=a+(b-a)*u; C=np.stack([s.P[i,0]+V[i,0]*t,s.P[i,1]+vy*t-490*t*t,s.P[i,2]+V[i,2]*t],-1); sp=(t*24-f)*.62; w=np.sin(sp*1.9+s.ph[i,0]); C[:,0]+=.10*t/te*np.sin(sp*.8+s.ph[i,1]); C[:,2]+=.10*t/te*np.cos(sp*.7+s.ph[i,2]); q=t/te; R=s.r[i]*(1-.30*q)*(1+.16*w)*(.45+.55*forza); br=np.clip((q-s.ro)/.22,0,1); R=R*(1-br+br*np.where(np.sin(sp*2.6+s.ph[i,1])>-.15,1.15,.02)); R[0]*=.9; R[-1]=0; T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; X=np.cross(T,(0,0,1.)); X/=np.linalg.norm(X,axis=1)[:,None]+1e-9; Y=np.cross(T,X); A[i]=C[:,None]+R[:,None,None]*(np.cos(th)[None,:,None]*X[:,None]+np.sin(th)[None,:,None]*Y[:,None])
        A=A.reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[A[:,0],-A[:,2],A[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
def faccia_ugelli(Z,ident='doccetta.piatto'):
    bpy.context.view_layer.update(); V=[]
    for o in Z.oggetti(ident): M=np.array(o.matrix_world); q=np.array([v.co[:] for v in o.data.vertices])@M[:3,:3].T+M[:3,3]; V.append(q)
    V=np.concatenate(V); V=np.c_[V[:,0],V[:,2],-V[:,1]]/K; c=V.mean(0); u,sv,w=np.linalg.svd(V-c,full_matrices=False); n=w[2]; n=n if n[2]-n[1]>0 else -n; return c,n,w[0],w[1],float(np.abs((V-c)@w[0]).max())
def rosa(c,n,a,b,R,anelli=((0,1),(.33,6),(.63,12),(.90,16))):
    P=[]
    for q,k in anelli:
        for i in range(k): t=2*math.pi*(i+.5*(k%4==0))/k; P.append(np.array(c)+np.array(a)*q*R*math.cos(t)+np.array(b)*q*R*math.sin(t)+np.array(n)*.15)
    return np.array(P)
# ---------- lo spigolo fra il muro e il piatto doccia ----------
def m_piastra2(nome='pia2',c=(.62,.58,.50),f=(.42,.40,.36),lx=30.,ly=30.,y0=0.):
    m,n=mat(nome,c=c,r=.22,coat=.35); g=n('ShaderNodeNewGeometry'); x=n('ShaderNodeSeparateXYZ',{0:g.outputs['Position']}); z=n('ShaderNodeMath',{0:x.outputs[2],1:-y0*K},operation='ADD'); c_=n('ShaderNodeCombineXYZ',{0:n('ShaderNodeMath',{0:x.outputs[0],1:.37*lx*K},operation='ADD').outputs[0],1:z.outputs[0]}); b=n('ShaderNodeTexBrick',{'Vector':c_.outputs[0],'Color1':(*c,1),'Color2':(c[0]*.96,c[1]*.96,c[2]*.97,1),'Mortar':(*f,1),'Scale':1.0,'Mortar Size':.012,'Mortar Smooth':.2,'Brick Width':lx*K,'Row Height':ly*K},offset=0.); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':3.5,'Detail':7.0}); mx=n('ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); mx.inputs[0].default_value=.35; n.t.links.new(b.outputs[0],mx.inputs[6]); q=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=q.color_ramp.elements; e[0].position=.3; e[0].color=(.80,.80,.80,1); e[1].position=.7; e[1].color=(1.08,1.08,1.08,1); n.t.links.new(q.outputs[0],mx.inputs[7]); n.su('Base Color',mx.outputs[2]); h=n('ShaderNodeBump',{'Height':b.outputs[1],'Strength':-.5,'Distance':.02}); n.su('Normal',h.outputs[0]); return m
def spigolo(cam,luce=1.,bagnato=False):
    luce_stanza('apartment',210,.55,[('finestra',(-7,-9,9),(0,-.3,.2),(5,5),900*luce,(1,.985,.95)),('riempi',(8,-8,7),(0,-.3,.2),(5,5),300*luce,(.95,.97,1))]); w=scatola('piastrelle',v3(0,45,-1.0),(16,.2,9.2),m_piastra2(),.0); w['nome']='piastrelle'; bi,n=mat('piatto2',c=(.84,.84,.82),r=.16 if not bagnato else .06,coat=.5); t=n('ShaderNodeTexVoronoi',{'Scale':3.0}); p=scatola('piatto',v3(0,-3.0,38),(16,7.6,.6),bi,.04); p['nome']='piatto'; cam_cm(*cam)
class Sil2:
    def __init__(s,x0=-40.,x1=40.,r=.75,vecchio=False,nome='silicone',seme=3):
        s.x0,s.x1,s.r,s.v=x0,x1,r,vecchio; s.nx,s.k=220,13
        if vecchio:
            m,n=mat('sil_v',c=(.62,.55,.38),r=.55,sss=.15); g=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Object'],'Scale':5.5,'Detail':8.0,'Roughness':.7}); q=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=q.color_ramp.elements; e[0].position=.40; e[0].color=(.030,.030,.022,1); e[1].position=.56; e[1].color=(.66,.58,.40,1); n.su('Base Color',q.outputs[0]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.35,'Distance':.03}); n.su('Normal',b.outputs[0])
        else: m=silicone_b()
        s.X=np.linspace(x0,x1,s.nx); rg=np.random.default_rng(seme); s.o2=rg.uniform(0,6.28,6); F=[(i*s.k+j,(i+1)*s.k+j,(i+1)*s.k+(j+1)%s.k,i*s.k+(j+1)%s.k) for i in range(s.nx-1) for j in range(s.k)]; s.o=oggetto(nome,[(0,0,0)]*(s.nx*s.k),F,m); s.o['nome']=nome; s.posa()
    def sez(s,x,liscio=1.):
        o=s.o2; g=s.r*(1+(.10*math.sin(x*.7+o[0])+.07*math.sin(x*1.9+o[1]) if (s.v or liscio<.5) else 0)); P=[(-.05,-.05),(g,-.05)]; n=s.k-3
        for i in range(n): t=(i+1)/(n+1); a=(1-t)*g; b=t*g; c=(a+b); y0,z0=a,b; d=math.hypot(y0,z0); con=-.16*math.sin(math.pi*t)*liscio+.30*math.sin(math.pi*t)*(1-liscio); P.append((a+con*g*.7,b+con*g*.7))
        P.append((-.05,g)); return P[:s.k]
    def posa(s,k0=0.,k1=1.,liscio=lambda x:1.,strappo=None):
        V=[]; a,b=s.x0+(s.x1-s.x0)*k0,s.x0+(s.x1-s.x0)*k1
        for x in s.X:
            q=min(b,max(a,x)); P=s.sez(x,liscio(x) if callable(liscio) else liscio); f_=1. if a<=x<=b else 0.
            if strappo and x>strappo[0]:
                L=x-strappo[0]; R=strappo[1]; th=min(1.9,L/R); cx=strappo[0]+R*math.sin(th)+max(0,L-R*1.9)*math.cos(1.9); cy=R*(1-math.cos(th))+max(0,L-R*1.9)*math.sin(1.9); tz=.55*cy; tx,ty=math.cos(th),math.sin(th); V+=[v3(cx-ty*p*.8,cy+tx*p*.8+.0,z*.8+tz) for p,z in P]; continue
            V+=[v3(q,p*f_-.02*(1-f_),z*f_) for p,z in P]
        s.o.data.vertices.foreach_set('co',np.array([tuple(v) for v in V],np.float32).ravel()); s.o.data.update(); s.o.hide_render=k1-k0<.002
def nastro2(lato,x0=-40.,x1=40.,nome='nastro_carta'):
    bl,_=mat('nas_c',c=(.05,.30,.62),r=.75); o=scatola(nome,(0,0,0),((x1-x0)*K,.012,.26) if lato=='muro' else ((x1-x0)*K,.26,.012),bl,.0); o['nome']=nome; ya=2.25
    def metti(k,alza=0.): o.hide_render=k<.005; o.scale=(max(.001,k),1,1); c=(x0+(x1-x0)*k/2,ya+alza*2,.08+alza*6) if lato=='muro' else (x0+(x1-x0)*k/2,.08+alza*5,ya+alza*4); o.location=v3(*c)
    metti(1.); o['f']=0; return o,metti
def spatolina2():
    m,_=mat('spat2',c=(.72,.16,.10),r=.5,sss=.1); o=estrudi('spatolina',[(-1.9,.6),(-1.1,.0),(-.5,-.15),(0,-.2),(.5,-.15),(1.1,0),(1.9,.6),(1.7,4.2),(1.2,5.0),(1.3,11.),(.9,11.6),(-.9,11.6),(-1.3,11.),(-1.2,5.0),(-1.7,4.2)],-.22,.22,m,.05); o['nome']='spatolina'; return o
# ---------- la vasca ----------
class Vasca:
    XT=72.
    def __init__(s,x=0.,z=36.,nome='vasca'):
        s.x,s.z=x,z; bi,n=mat('acr3',c=(.86,.86,.85),r=.12,coat=.6); nu,nv=132,40; V=[]; L=[]
        def sup(a,b,t,e=4.2): c,s_=math.cos(t),math.sin(t); r=(abs(c)**e+abs(s_)**e)**(-1/e); return a*c*r,b*s_*r
        prof=[(85,36,54.6,9.),(85,36,56.0,9.),(80.5,31.5,56.4,7.),(77.5,29.8,55.8,5.5)]
        for i in range(22): t=i/21; y=55.0-39.5*t; q=t**2.4; prof.append((76.5-6.5*t-9.*q,29.2-2.2*t-4.2*q,y,5.0-1.4*t))
        for i in range(12): t=(i+1)/12; prof.append(((61.0)*(1-t)**.75 if t<1 else .01,(22.8)*(1-t)**.75 if t<1 else .01,15.5-1.6*math.sin(min(1,t*1.4)*math.pi/2),3.6))
        for a,b,y,e in prof: V+=[v3(x+p,y,z+q) for p,q in (sup(a,b,2*math.pi*j/nu,e) for j in range(nu))]
        m_=len(prof); F=[(i*nu+j,i*nu+(j+1)%nu,(i+1)*nu+(j+1)%nu,(i+1)*nu+j) for i in range(m_-1) for j in range(nu)]; s.o=oggetto(nome,V,F,bi); s.o['nome']=nome; cr,_=mat('cromo_3',c=(.80,.81,.82),m=1.,r=.07); go,_=mat('buio_p',c=(.006,.006,.006),r=1.); bo=scat('muretto',x-85,x+85,0,54.6,z+30,z+35.6,m_piastra2('pia3',(.60,.62,.62),(.40,.41,.41),20.,20.),.0)
        s.tr=[cil('troppopieno',[(.9,0),(3.4,0),(3.55,.15),(3.5,.5),(3.0,.8),(.9,.8)],cr,56,True),cil('troppopieno',[(.001,.25),(.95,.25)][::-1],go,32)]; s.T=gruppo_t(s.tr,None); [o.__setitem__('nome','troppopieno') for o in s.tr]; s.ghiera(0.)
        d=cil('piletta',[(.001,.3),(2.9,.3),(3.3,.15),(3.4,0),(2.4,0)],cr,56); d.matrix_world=Matrix.Translation(v3(x+52,14.6,z)); d['nome']='piletta'; s.pil=d
    def ghiera(s,k,d=(0,0,0)): x=s.x+70.3; s.T.matrix_world=Matrix.Translation(v3(x-3.0*k+d[0],45.0+d[1],s.z+d[2]))@Matrix.Rotation(-math.pi/2-.12,4,'Y')@Matrix.Rotation(-k*2*math.pi*2.4,4,'Z')
    def acqua(s,m=None,y0=14.4,y1=47.): return Specchio([s.o],s.x-4,s.z,y0,y1,m or m_acqua_ch('acqua_v3',.62,(.26,.60,.78)),passo=1.2)
def bagno3(cam,luce=1.):
    luce_stanza('apartment',330,.62,[('finestra',v3(-150,230,190),v3(0,50,20),(9,9),3400*luce,(1,.985,.95)),('riempi',v3(170,190,220),v3(0,50,20),(9,9),1000*luce,(.95,.97,1)),('sopra',v3(0,240,60),v3(0,40,30),(12,4),420*luce,(1,.97,.92))]); w=scatola('piastrelle',v3(0,130,-1),(40,.2,26.4),m_piastra2('pia4',(.24,.46,.50),(.70,.71,.69),20.,20.),.0); w['nome']='piastrelle'; p=scatola('pavimento',v3(0,-1,150),(40,36,.2),m_piastre_c('pv3',(.52,.50,.46),(.36,.35,.33),3.0) if 'm_piastre_c' in globals() else mat('pv3',c=(.5,.48,.44),r=.4)[0],.0); p['nome']='pavimento'; cam_cm(*cam)
def rubinetto3(x=52.,y=78.):
    cr,_=mat('cromo_3',c=(.80,.81,.82),m=1.,r=.07); O=[cil('rubinetto3',[(.001,0),(3.2,0),(3.2,.5),(2.6,.9),(.001,.9)],cr,48),cil('rubinetto3',[(.001,0),(2.3,0),(2.4,.3),(2.4,5.2),(2.1,5.7),(.001,5.8)],cr,48)]; O[0].matrix_world=Matrix.Translation(v3(x,y,0))@Matrix.Rotation(math.pi/2,4,'X'); O[1].matrix_world=Matrix.Translation(v3(x,y,.8))@Matrix.Rotation(math.pi/2,4,'X'); b=tubo(curva([v3(x,y-.6,4),v3(x,y-.6,15),v3(x,y-3.6,16.5)],.05,.16),.13,28,cr,'rubinetto3'); l=scatola('rubinetto3',v3(x,y+3.6,4.6),(.30,.95,.12),cr,.05); O+=[b,l]; [o.__setitem__('nome','rubinetto3') for o in O]; return (x,y-3.8,16.6)
