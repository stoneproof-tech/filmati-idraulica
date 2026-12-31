

PF6,HF6=.036,.019
def solco6(m,r0,r1,k=.50,dentro=False):
    m=m.copy(); T=m.node_tree; N_=T.nodes; L=T.links; b=next(x for x in N_ if x.type=='BSDF_PRINCIPLED'); s=b.inputs['Base Color']; da=s.links[0].from_socket if s.links else None; c0=tuple(s.default_value)
    g=N_.new('ShaderNodeTexCoord'); q=N_.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Object'],q.inputs[0]); a=N_.new('ShaderNodeCombineXYZ'); L.new(q.outputs[0],a.inputs[0]); L.new(q.outputs[1],a.inputs[1]); l=N_.new('ShaderNodeVectorMath'); l.operation='LENGTH'; L.new(a.outputs[0],l.inputs[0])
    e=N_.new('ShaderNodeMapRange'); e.inputs['From Min'].default_value=r0; e.inputs['From Max'].default_value=r1; e.inputs['To Min'].default_value=1. if dentro else k; e.inputs['To Max'].default_value=k if dentro else 1.; L.new(l.outputs['Value'],e.inputs['Value'])
    x=N_.new('ShaderNodeVectorMath'); x.operation='SCALE'; L.new(e.outputs[0],x.inputs['Scale'])
    if da: L.new(da,x.inputs[0])
    else: x.inputs[0].default_value=c0[:3]
    L.new(x.outputs[0],s); return m
def elica6(nome,z0,z1,r,h,m,dentro=False,fase=0.,n=132,passo=PF6):
    nz=max(24,int((z0-z1)/passo*13)); Z=np.linspace(z1,z0,nz); th=np.linspace(0,2*math.pi,n,endpoint=False); T_,ZZ=np.meshgrid(th,Z); u=((ZZ-z1)/passo-T_/(2*math.pi)+fase)%1.; t=1-np.abs(2*u-1); d=h*np.clip((t-.20)/.42,0,1); d=d*np.clip(np.minimum(ZZ-z1,z0-ZZ)/(passo*.7),0,1)
    R_=(r-h+d) if not dentro else (r-d); V=np.stack([R_*np.cos(T_),R_*np.sin(T_),ZZ],-1).reshape(-1,3); I=np.arange(nz*n).reshape(nz,n); F=np.stack([I[:-1],np.roll(I[:-1],-1,1),np.roll(I[1:],-1,1),I[1:]],-1).reshape(-1,4)
    if dentro: F=F[:,::-1]
    o=oggetto(nome,V.tolist(),[tuple(f) for f in F.tolist()],m); [setattr(p,'use_smooth',True) for p in o.data.polygons]; o['nome']='filetto6'; return o
def corpo_foto(m,a,b):
    P=[(.205,a+.012),(.255,a+.012),(.264,a+.006),(.268,a-.004),(.268,a-.040)]
    for i in range(0,9): u=math.radians(90*i/8); P.append((.300+.045*math.sin(u),a-.052-.045*(1-math.cos(u))))
    P+=[(.349,a-.20),(.357,b+.05),(.357,b+.014),(.354,b+.005),(.3465,b+.001),(.3465,b-.234),(.343,b-.240),(.324,b-.240),(.319,b-.234),(.318,a-.12),(.205,a-.08)]; V,F=tornio(P,96,True); o=oggetto('corpo',V,F,m); o['nome']='sifone'; e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=math.radians(50)
    elica6('corpo_f',b-.006,b-.226,.366,HF6,solco6(m,.366-HF6,.366-.25*HF6)); return o
def tazza_foto(m,H=.965):
    g=ghiera_fine('tazza_g',0,-.285,0,.442,.3728,m,58); R_=.352; rb=.26; P=[(.3735,-.012),(.430,-.018),(.430,-.272),(.362,-.285),(R_,-.31),(R_-.002,-.40)]
    for i in range(0,15): a=math.radians(90*i/14); P.append((R_-.010-rb+rb*math.cos(a),-H+rb*.96-rb*.96*math.sin(a)))
    P+=[(.001,-H),(.001,-H+.034)]
    for i in range(14,-1,-1): a=math.radians(90*i/14); P.append((R_-.046-rb+rb*math.cos(a),-H+.034+rb*.96-rb*.96*math.sin(a)))
    P+=[(R_-.034,-.40),(R_-.031,-.300),(R_-.028,-.2845),(.3735,-.2835)]; V,F=tornio(P,96,True); o=oggetto('tazza',V,F,m); o['nome']='bicchiere'; g['nome']='bicchiere'; g.parent=o
    f=elica6('tazza_f',-.012,-.232,.3727,HF6,solco6(m,.3727-.75*HF6,.3727,dentro=True),dentro=True,fase=.5); f.parent=o; return o
def guarn_sede(m=None):
    m=m or mat('gomma_n6',c=(.018,.018,.019),r=.48)[0]; V,F=tornio([(.325,-.2825),(.364,-.2825),(.3665,-.279),(.3665,-.247),(.362,-.2415),(.331,-.2415),(.325,-.247)],96,True); o=oggetto('guarnizione',V,F,m); o['nome']='guarnizione'; e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=math.radians(40); return o
