
def gruppo_dpi(O,nome):
    e=bpy.data.objects.new('g_'+nome,None); bpy.context.scene.collection.objects.link(e)
    for o in O: o['nome']=nome; o.parent=e
    return e
def posa_dpi(e,x,y,z,giro=0.,rx=0.,rz=0.,k=1.): e.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(giro),4,'Z')@Matrix.Rotation(math.radians(rx),4,'X')@Matrix.Rotation(math.radians(rz),4,'Y')@Matrix.Scale(k,4); return e
def occhiali_dpi():
    l=chiaro('lente_d',(.55,.70,.85),.34); f,_=mat('mont_d',c=(.02,.05,.12),r=.35,coat=.3); O=[]; nx,ny=40,14; V=[]
    for s in (0,1):
        for j in range(ny):
            for i in range(nx): u=(i/(nx-1)-.5)*2; v=(j/(ny-1)-.5)*2; w=.72*u; hh=.26*(1-.28*abs(u)**3)*(1 if v>0 else 1-.42*math.exp(-(u/.16)**2)); V.append((w,-.30*(1-abs(u)**2.2)-.05*(1-v*v)-(0 if s else .018),.30+hh*v))
    F=[(s*nx*ny+j*nx+i,s*nx*ny+j*nx+i+1,s*nx*ny+(j+1)*nx+i+1,s*nx*ny+(j+1)*nx+i) for s in (0,1) for j in range(ny-1) for i in range(nx-1)]; F=[q if k<(ny-1)*(nx-1) else tuple(reversed(q)) for k,q in enumerate(F)]; o=oggetto('lenti',V,F,l); o.visible_shadow=False; O.append(o); O.append(tubo([Vector(V[(ny-1)*nx+i]) for i in range(nx)],.034,10,f,'mont')); O.append(tubo([Vector(V[i]) for i in range(nx)],.014,8,f,'mont'))
    for s in (1,-1): O.append(tubo(curva([Vector((s*.72,.0,.42)),Vector((s*.74,.15,.44)),Vector((s*.70,1.05,.42)),Vector((s*.66,1.35,.20))],.05,.10),.030,10,f,'stang'))
    O.append(tubo([Vector((-.10,-.30,.14)),Vector((0,-.33,.22)),Vector((.10,-.30,.14))],.026,10,f,'naso')); return gruppo_dpi(O,'occhiali')
def maschera_dpi():
    b,n=mat('masch_d',c=(.86,.87,.87),r=.85,sss=.1); tc=n('ShaderNodeTexCoord'); v=n('ShaderNodeTexVoronoi',{'Vector':tc.outputs['Object'],'Scale':30.0}); bu=n('ShaderNodeBump',{'Height':v.outputs[0],'Strength':.25,'Distance':.01}); n.su('Normal',bu.outputs[0]); vl,_=mat('valv_d',c=(.80,.82,.84),r=.35,coat=.2); sc,_=mat('valv_s',c=(.12,.14,.16),r=.6); g,_=mat('elast_d',c=(.82,.62,.08),r=.7); O=[]; nu,nv=56,20; V=[]
    for j in range(nv):
        t=j/(nv-1)*math.pi/2
        for i in range(nu): a=2*math.pi*i/nu; r=1.0+.10*math.cos(3*a+.5)*math.cos(t)*0; naso=.16*max(0,math.cos(a-math.pi/2))**6; x=.62*math.cos(t)*math.cos(a)*r; y=.68*math.cos(t)*math.sin(a)*(1+naso*.3); z=.52*math.sin(t)**.9*(1+naso)+.02; V.append((x,y,z))
    F=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv-1) for i in range(nu)]; O.append(oggetto('conchiglia',V,F,b)); O.append(tubo([Vector((.625*math.cos(a),.69*math.sin(a),.02)) for a in np.linspace(0,2*math.pi,60)],.018,8,b,'orlo'))
    V,F=tornio([(.001,.075),(.13,.07),(.165,.05),(.175,.0),(.175,-.03)],40); q=oggetto('valvola',V,F,vl); q.location=(0,-.12,.515); q.rotation_euler=(.22,0,0); O.append(q)
    for k in range(4): s=scatola('fessura',(0,0,0),(.20-.03*abs(k-1.5),.016,.012),sc); s.location=(0,-.12+(k-1.5)*.055,.592-(k-1.5)*.0-.0); s.rotation_euler=(.22,0,0); s.location.z+=(k-1.5)*.012; O.append(s)
    for s in (1,-1): O.append(tubo(curva([Vector((-.60,s*.22,.05)),Vector((-.78,s*.45,.02)),Vector((-.20,s*.98,.02)),Vector((.45,s*.92,.02)),Vector((.80,s*.40,.02)),Vector((.60,s*.22,.05))],.05,.25),.022,8,g,'elastico'))
    t=testo12('FFP3',.13,mat('stampa_d',c=(.02,.05,.25),r=.6)[0],Matrix.Translation((0,.25,.612))@Matrix.Rotation(-.42,4,'X'),'maschera'); O.append(t); return gruppo_dpi(O,'maschera')
def cuffie_dpi():
    g,_=mat('cuff_g',c=(.80,.50,.02),r=.35,coat=.3); n_,_=mat('cuff_n',c=(.02,.02,.022),r=.6); O=[]
    for s in (1,-1):
        V,F=tornio([(.001,.30),(.22,.29),(.32,.22),(.35,.10),(.35,.0)],48); q=oggetto('coppa',[(x,y*1.22,z) for x,y,z in V],F,g); q.rotation_euler=(0,s*math.pi/2,0); q.location=(s*.62,0,.42); O.append(q); V,F=tornio([(.35,.0),(.38,-.04),(.38,-.12),(.30,-.16),(.18,-.15),(.16,-.06)],48); q=oggetto('cusc',[(x,y*1.22,z) for x,y,z in V],F,n_); q.rotation_euler=(0,s*math.pi/2,0); q.location=(s*.62,0,.42); O.append(q)
    P=[Vector((.86*math.cos(a),.05+1.25*math.sin(a),.42)) for a in np.linspace(0,math.pi,40)]; O.append(tubo(P,.050,12,n_,'archetto')); return gruppo_dpi(O,'cuffie')
def guanto_dpi(c=(.78,.56,.12),polso=(.10,.16,.34),specchio=1,nome='guanti'):
    D=[((0,0),(0,.62),.44),((-.30,.55),(-.46,1.42),.125),((-.10,.62),(-.15,1.62),.13),((.11,.62),(.15,1.56),.125),((.30,.52),(.42,1.32),.115),((.30,.10),(.80,.62),.15),((0,-.05),(0,-.75),.36)]; n=130; x=np.linspace(-.8,1.15,n); y=np.linspace(-1.25,1.9,int(n*1.6)); X,Y=np.meshgrid(x,y); H=np.zeros_like(X)
    for (a,b,r) in D: a,b=np.array(a,float),np.array(b,float); d=b-a; t=np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1])/(d@d),0,1); q=np.hypot(X-a[0]-t*d[0],Y-a[1]-t*d[1]); h=np.sqrt(np.clip(r*r-q*q,0,None))*min(1,.16/r+.35); H=np.maximum(H,h)
    H*=1+.35*(rum2(X*10,Y*10,3.,5,4)-.5); I=-np.ones(X.shape,int); ok=H>.012; I[ok]=np.arange(ok.sum()); V=[(specchio*a,b,c_) for a,b,c_ in zip(X[ok],Y[ok],H[ok])]; F=[]
    for j in range(X.shape[0]-1):
        for i in range(X.shape[1]-1):
            q=(I[j,i],I[j,i+1],I[j+1,i+1],I[j+1,i])
            if min(q)>=0: F.append(q if specchio>0 else tuple(reversed(q)))
    m,nn=mat('guanto_d',c=c,r=.8); tc=nn('ShaderNodeTexCoord'); se=nn('ShaderNodeSeparateXYZ',{0:tc.outputs['Object']}); k=nn('ShaderNodeMapRange',{'Value':se.outputs[1],'From Min':-.50,'From Max':-.46}); mx=nn('ShaderNodeMix',{0:k.outputs[0]},data_type='RGBA'); mx.inputs[6].default_value=(*polso,1); mx.inputs[7].default_value=(*c,1); nn.su('Base Color',mx.outputs[2]); t=nn('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':40.0,'Detail':3.0}); b=nn('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.35,'Distance':.015}); nn.su('Normal',b.outputs[0]); return gruppo_dpi([oggetto('guanto',V,F,m)],nome)
