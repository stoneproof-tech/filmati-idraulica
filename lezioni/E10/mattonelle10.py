


if 'fila_attrezzi' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/fila.py').read(),'fila.py','exec'),globals())
fila_attrezzi('e10_attrezzi',['mazzetta',('scalpello',lambda: fila_scalpello(LS10)),'scalpello_piccolo',('raschietto',FATTI_FILA['raschietto_fughe'][0],FATTI_FILA['raschietto_fughe'][1]),'cercatubi','pennarello','matita','metro','spazzola',('secchio',FATTI_FILA['secchio'][0],dict(dritto=True,scala=.66)),'occhiali','guanti','mascherina'])
XA10,XB10,ZA10,ZB10=35.6,56.02,.375,20.625
CM10=((XA10+XB10)/2,-.54,(ZA10+ZB10)/2); XR10,ZC10=68.,8.
C10Q=eval(_ev('CAM10Q','((51,50,60),(50.5,-3,8),50,13,(47,0,12))'))
C10M=eval(_ev('CAM10M','((59,62,76),(58.5,-4,8.5),48,13,(49,0,12))'))
C10D=eval(_ev('CAM10D','((66,58,84),(64,-3,8),46,13,(66,0,10))'))
# ---------- il pavimento accanto al piatto ----------
def fisso_m10(m,v=.99,nome='pavim_a10'):
    q=m.copy(); q.name=nome; h=next(n for n in q.node_tree.nodes if n.type=='HUE_SAT'); [q.node_tree.links.remove(l) for l in list(h.inputs['Value'].links)]; h.inputs['Value'].default_value=v; return q
def zona_m10(x0,x1,z0,z1,m,st,via=(0,0,0,0),lato=20.7,fuga=.35,sp=1.1):
    O=[bl('fughe',x0+via[0],x1-via[1],-sp,-.15,z0+via[2],z1-via[3],st,0.)]; x=x0
    while x<x1-.5:
        q=z0
        while q<z1-.5:
            a,b,c,d=x+fuga/2,min(x1,x+lato)-fuga/2,q+fuga/2,min(z1,q+lato)-fuga/2
            if b-a>.8 and d-c>.8: O.append(bl('piastrelle',a,b,-sp+.02,0,c,d,m,.09))
            q+=lato
        x+=lato
    return O
def vetro_m10(m,sopra=.10):
    q=m.copy(); q.name=m.name+'_v'; n=N(q); g=n('ShaderNodeSeparateXYZ',{0:n('ShaderNodeNewGeometry').outputs['Normal']}); u=n('ShaderNodeMath',{0:g.outputs[2],1:.5},operation='GREATER_THAN'); u=n('ShaderNodeMath',{0:u.outputs[0],1:sopra},operation='MULTIPLY'); u=n('ShaderNodeMath',{0:1.,1:u.outputs[0]},operation='SUBTRACT'); k=n('ShaderNodeValue'); k.outputs[0].default_value=0.; u=n('ShaderNodeMath',{0:u.outputs[0],1:k.outputs[0]},operation='MULTIPLY'); u=n('ShaderNodeMath',{0:1.,1:u.outputs[0]},operation='SUBTRACT'); n.su('Alpha',u.outputs[0]); return q,k.outputs[0]
def stanza_m10(cam,intera=True,stucco=True,vetro=False,fondo=-1.12):
    luce_stanza('apartment',330,.55,[('finestra',(-8,-13,17),(1,0,0),(6,6),2300,(1,.985,.95)),('riempi',(13,-12,9),(1,0,0),(8,8),760,(.95,.975,1))]); D=mats10(); GR=smalto_s((.52,.50,.47),'pavim10'); st=mat('fuga_s',c=(.62,.60,.56),r=.9)[0]; O={'_D':D,'GR':GR,'st':st}
    mattonelle(-100,120,0,60,0,20,smalto_s((.40,.56,.60),'smalto10'),.3,1.,'piastrelle',True,-41.); zona_m10(76.9,118,-41,62,GR,st); (gv,k1),(sv,k2)=(vetro_m10(GR),vetro_m10(st,.05)) if vetro else ((GR,None),(st,None)); O['vetro']=zona_m10(56.2,76.9,-41,62,gv,sv,(.25,0,0,0)); O['k']=(k1,k2); zona_m10(35.4,56.1,20.8,62,GR,st,(0,0,.25,0)); zona_m10(35.4,56.1,-20.8,.2,GR,st,(0,0,0,.25),21.0); zona_m10(35.4,56.1,-41,-20.8,GR,st); zona_m10(-45.2,35.2,41.2,62,GR,st,lato=20.1)
    for a,b in ((21.05,62),(-41,-.05)): bl('fughe',56.1,56.45,-1.1,-.15,a,b,st,0.)
    pi=piatto_intero10(D['pi']); bl('massetto',34.,56.7,-6.,-3.45,-41,41,M_MAS(),0); bl('massetto',35.45,56.7,-3.6,fondo,-41,41,M_MAS(),0); O['piatto']=pi; O['ma']=fisso_m10(GR)
    if vetro:
        mm=M_MAS(); bl('massetto',56.3,77.2,-8,-4.35,-41,62,mm,0); bl('massetto',55.9,56.7,-8,-1.12,-41,62,mm,0); bl('massetto',76.4,77.2,-8,-1.12,-41,62,mm,0); rv,n=mat('rame_vivo10',c=(.80,.27,.085),m=.55,r=.36); n.su('Emission Color',(1.,.27,.06,1)); n.su('Emission Strength',.42); O['rame']=tubo_s([(XR10,-3.0,-41),(XR10,-3.0,62)],1.1,.1,rv,'tubo_rame',cavo=False)
    if intera: O['mattonella']=bl('mattonella',XA10,XB10,-1.08,0,ZA10,ZB10,O['ma'],.09)
    if stucco: O['stucco']=[bl('fuga',a,b,-1.1,-.15,c,d,st,0.) for a,b,c,d in ((35.3,56.45,20.6,21.05),(55.99,56.45,.40,20.6),(35.3,56.45,-.05,.40))]
    return O
def croce_m10(k=1.,r=.0085):
    m=mat('pennar_m10',c=(.012,.012,.016),r=.35)[0]; L=[Linea([(XR10-1.7,.02,ZC10-1.7),(XR10+1.7,.02,ZC10+1.7)],r,m,'segno',.25),Linea([(XR10+1.7,.02,ZC10-1.7),(XR10-1.7,.02,ZC10+1.7)],r,m,'segno',.25)]
    def metti(k): [l.metti(min(1.,max(0.,k*2-j))) for j,l in enumerate(L)]
    metti(k); return [l.o for l in L],metti,L
def cam_m10(c): cam_cm(*c)
# ---------- il cercatubi ----------
def esce_m10(v,p=(14,8,52)): return Vector(p)*v
@ripresa
def e10_cerca():
    O=stanza_m10(C10D,vetro=True); cam_m10(C10D); A_,c=attrezzo('cercatubi'); OC=A_.oggetti('a.cercatubi'); luce=next(o for o in OC if any('led' in (w.material.name if w.material else '') for w in o.material_slots)); ve,n=mat('led_v10',c=(.03,.55,.10),r=.3); n.su('Emission Color',(.03,1.,.10,1)); n.su('Emission Strength',.9); ro,n=mat('led_r10',c=(.55,.008,.004),r=.3); n.su('Emission Color',(1.,.010,.004,1)); n.su('Emission Strength',2.4); luce.material_slots[0].link='OBJECT'
    [setattr(q,'visible_shadow',True) for q in OC]; L=Mano('left',k=K); R_=Mano('right',k=K); B_,pe=attrezzo('pennarello'); OP=B_.oggetti('a.pennarello'); cr,segna,LI=croce_m10(0.); G=Matrix.Rotation(math.radians(-90),4,'Y'); x1=XR10-3.6; zc=ZC10
    def anim(f):
        i=f/1.25; v=1-sm(fra(i,.5,5)); a=fra1(i,6,23); a=a*a*(3-2*a)*.5+a*.5; b=sm(fra(i,38,43)); x=42.+(x1-42.)*a-15.*b; p=Vector((x,.0,zc))+Vector((-16*v,7*v,46*v)); c.matrix_basis=W0@Matrix.Translation(p)@G; su=abs(x+3.6-XR10)<1.5; luce.material_slots[0].material=ro if su else ve
        q=p+Vector((-2.7,6.15,0)); L.piega_braccio=tuple(dB((Vector((q.x-13,25,74))-q).normalized())); L.presa(v3(*q),dB((1,0,0)),dB((0,1,.28)),1.0,u0=.7); allunga10(L)
        k=sm(fra(i,25,28.5))*(1-sm(fra(i,34.5,38))); [setattr(w,'default_value',k) for w in O['k']]; [w.__setitem__('traspare',k) for w in O['vetro']]
        d=Vector((.62,.76,.20)).normalized(); w=1-sm(fra(i,41,47))+sm(fra(i,54.5,60)); u=fra1(i,47,50)*.5+fra1(i,51.4,54.2)*.5; segna(u); s1,s2=[Vector(q.dove(z)) for q,z in zip(LI,(min(1,2*u),max(0,2*u-1)))]; t=sm(fra(i,50,51.4)); p=s1.lerp(s2,t)+Vector((0,1.6*math.sin(math.pi*t)+.02,0))+Vector((16*w,9*w,50*w)); pe.matrix_basis=W0@asse10(tuple(p),d,1.); R_.piega_braccio=tuple(dB((Vector((p.x*.5+50,25,76))-p).normalized())); scrive10(R_,p,d,(.15,-1,.25),5.6,.62)
    return dict(n=64*1.25,anim=anim,camp=8,lastra=60,mobili=OC+L.O+R_.O+OP+cr+O['vetro'],mar=.02,fuori_no=('mano','cercatubi','pennarello','segno','piastrelle','fughe'))
# ---------- le fughe ----------
class Fughe_m10:

    LATI=[('x',35.3,56.40,20.80,(6,25)),('z',.44,20.56,56.20,(29,43)),('x',35.3,56.40,.20,(47,61))]
    def __init__(s,m,giri=3,am=2.9):
        s.L=[]; s.tt=np.arange(0,70,.25)
        for k,(asse,a,b,q,(t0,t1)) in enumerate(s.LATI):
            u=np.linspace(a,b,150); lo,hi=(38.2,53.6) if asse=='x' else (3.0,18.2); g=giri if k==0 else giri-.5; tt=s.tt; w=np.clip((tt-t0)/(t1-t0),0,1); om=np.sin(2*math.pi*g*w)*np.minimum(1,np.minimum(w,1-w)*5); c=np.clip(lo+(hi-lo)*(w*w*(3-2*w)*.35+w*.65)+am*om,lo-.25,hi+.25); v=np.abs(np.gradient(c,tt)); la=np.stack([np.where(np.abs(u-x)<2.5,vv*.25,0) for x,vv in zip(c,v)]); la=np.cumsum(la,0); la=np.minimum(1,la/np.maximum(1e-6,np.minimum(la[-1],6.5))); la[tt>=t1]=1
            rg=np.random.default_rng(k+3); r=rumf(u,u*0+k*3.,.5,31)*.05; o=oggetto('stucco_m',[(0,0,0)]*(150*5),[(i*5+j,i*5+j+1,(i+1)*5+j+1,(i+1)*5+j) for i in range(149) for j in range(4)],m); o['nome']='fuga'; s.L.append(dict(o=o,asse=asse,u=u,q=q,c=c,la=la,r=r,t0=t0,t1=t1)); s.metti(0,k)
    def metti(s,i,solo=None):
        for k,d in enumerate(s.L):
            if solo not in (None,k): continue
            j=min(len(s.tt)-1,max(0,int(i*4))); la=d['la'][j]; V=[]; pr=np.array([.0,.8,1.,.8,.0])
            y=-.15-.93*la[:,None]*(.25+.75*pr)+d['r'][:,None]*(la[:,None]>.02); e=np.linspace(-.235,.235,5)[None]+0*y; u=np.repeat(d['u'][:,None],5,1); X=u if d['asse']=='x' else d['q']+e; Z=d['q']-e if d['asse']=='x' else u; o=d['o']; o.data.vertices.foreach_set('co',(np.stack([X,-Z,y],-1)*K).astype(np.float32).ravel()); o.data.update()
    def lama(s,k,i): d=s.L[k]; c=float(np.interp(i,s.tt,d['c'])); la=d['la'][min(len(s.tt)-1,max(0,int(i*4)))]; m=np.abs(d['u']-c)<2.4; return c,-.15-.93*float(np.percentile(la[m],30))
class Piano_m10:
    def __init__(s,m,alto=None): s.mb=m; s.tubo=0.; s.a=alto
    def alto(s,x,z,H=None): return s.a(np.asarray(x,float),np.asarray(z,float)) if s.a else np.zeros(np.shape(x))
def stucco_m10(): m,n=mat('stucco_m10',c=(.62,.60,.56),r=.95); g=n('ShaderNodeNewGeometry').outputs['Position']; t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':30.,'Detail':4.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.6,'Distance':.02}); n.su('Normal',b.outputs[0]); return m
def polvere_m10(F,m,seme=5,quanti=230):
    rg=np.random.default_rng(seme); L=[]
    for k,d in enumerate(F.L):
        for _ in range(quanti):
            i=d['t0']+(d['t1']-d['t0'])*rg.uniform(.05,1); c=float(np.interp(i,F.tt,d['c']))+rg.uniform(-2.6,2.6); lato=rg.choice([-1,1]); w=(rg.normal(0,9),rg.uniform(16,46),lato*rg.uniform(3,26)); p=(c,.05,d['q']); L.append((i*1.25,p if d['asse']=='x' else (d['q'],.05,c),1,(.018,.075) if rg.uniform()<.86 else (.06,.15),w if d['asse']=='x' else (w[2],w[1],w[0]),1.5,0.))
    a=lambda x,z: np.where((np.abs(z-20.8)<.17)&(x<56.3)|(np.abs(z-.2)<.17)&(x<56.3)|(np.abs(x-56.2)<.17)&(z>0)&(z<21),-1.0,0.); B=Briciole10(Piano_m10(m,a),L,seme,'fuga'); return B
@ripresa
def e10_fuga():
    O=stanza_m10(C10Q,stucco=False); cam_m10(C10Q); croce_m10(1.); m=stucco_m10(); F=Fughe_m10(m); B=polvere_m10(F,m); D=mats_fila(); e=vuoto_cm('raschietto'); OR=raschietto_fughe_cm(D,e); H=Mano('right',k=K); G=[(0.,quat10((-.857,-.515,0),(0,.94,.34))),(90.,quat10((0,-.515,.857),(.34,.86,.38))),(0.,quat10((-.857,-.515,0),(0,.94,.34)))]; hc=Vector((11.0,7.42,0)); GO=[(16,25,66),(44,22,46),(24,29,64)]
    def anim(f):
        i=f/1.25; k=0 if i<27 else 1 if i<45 else 2; TT=[(l['t0'],l['t1']) for l in F.L]
        def posto(k,i): c,y=F.lama(k,i); l=F.L[k]; return Vector((c,y,l['q']) if l['asse']=='x' else (l['q'],y,c))
        if i<=TT[0][0]: a=b=0; u=0.
        elif i>=TT[2][1]: a=b=2; u=0.
        else:
            a=max(j for j in range(3) if i>=TT[j][0]); b=min(2,a+1); u=sm(fra(i,TT[a][1],TT[b][0])) if i>TT[a][1] and b>a else 0.
        v=1-sm(fra(i,.5,4.6))+sm(fra(i,61.5,66)); p=posto(a,min(i,TT[a][1]) if u else i).lerp(posto(b,TT[b][0]),u)+Vector((0,4.5*math.sin(math.pi*u),2.5*math.sin(math.pi*u)))+Vector((12*v,9*v,50*v)); g=G[a][0]+(G[b][0]-G[a][0])*u; qh=G[a][1].slerp(G[b][1],u); M=Matrix.Translation(p)@Matrix.Rotation(math.radians(g),4,'Y')@Matrix.Rotation(math.radians(-5*math.sin(math.pi*u)),4,'Z'); e.matrix_basis=W0@M; q=M@hc; go=Vector(GO[a]).lerp(Vector(GO[b]),u); H.piega_braccio=tuple(dB(go.normalized())); H.presa(v3(*q),dB(qh@Vector((1,0,0))),dB(qh@Vector((0,1,0))),1.42); allunga10(H); F.metti(i); B.metti(f,0.)
    return dict(n=70*1.25,anim=anim,camp=8,lastra=60,mobili=OR+H.O+[B.o]+[l['o'] for l in F.L],mar=.02,fuori_no=('mano','raschietto','fuga'))
# ---------- la mattonella che si rompe ----------

PU10=dict(RF=(XB10,ZB10),LF=(XA10,ZB10),LB=(XA10,ZA10),RB=(XB10,ZA10),P1=(XB10,13.3),P2=(47.4,ZB10),Q=(51.4,15.7),J=(44.0,9.6),S=(XA10,11.2),T=(46.6,ZA10))
PEZ10=dict(c1=('P1','RF','P2','Q'),F=('Q','P2','LF','S','J'),B2=('J','S','LB','T'),B1=('Q','J','T','RB','P1'))
def pezzi_m10(D,O):
    te,n=mat('biscotto_m10',c=(.56,.29,.16),r=.92); g=n('ShaderNodeTexCoord').outputs['Object']; t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':9.,'Detail':6.,'Roughness':.65}); c=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=c.color_ramp.elements; e[0].position=.32; e[0].color=(.43,.20,.11,1); e[1].position=.68; e[1].color=(.66,.38,.23,1); n.su('Base Color',c.outputs[0]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.7,'Distance':.05}); n.su('Normal',b.outputs[0]); R_={}; C0=Vector(CM10)
    dist=lambda p: min(p[0]-XA10,XB10-p[0],p[1]-ZA10,ZB10-p[1])
    def storto(p,g,seme,am): w=min(1.,max(0.,dist(p)/1.1)); return (p[0]+am*w*float(rumf([p[0]],[p[1]],g,seme)[0]),p[1]+am*w*float(rumf([p[0]],[p[1]],g,seme+1)[0]))
    for k,L in PEZ10.items():
        P=[]
        for a,b_ in zip(L,L[1:]+L[:1]): A,B_=np.array(PU10[a]),np.array(PU10[b_]); m=max(2,int(np.linalg.norm(B_-A)/.3)); P+=[tuple(A+(B_-A)*j/m) for j in range(m)]
        orlo=[dist(p)<1e-6 for p in P]; Q0=[storto(storto(p,2.6,51,.42),.7,55,.10) for p in P]; qi=[(min(XB10-.09,max(XA10+.09,x)),min(ZB10-.09,max(ZA10+.09,z))) if o_ else (x,z) for (x,z),o_ in zip(Q0,orlo)]; q2=[p if o_ else storto(p,.55,61,.13) for p,o_ in zip(Q0,orlo)]; q3=[p if o_ else storto(p,.8,65,.17) for p,o_ in zip(Q0,orlo)]; n_=len(P); V=[]
        for S_,y in ((qi,0.),(Q0,-.09),(q2,-.55),(q3,-1.06)): V+=[(x-C0.x,y-C0.y,z-C0.z) for x,z in S_]
        F=[tuple(range(n_))]+[(j*n_+i,j*n_+(i+1)%n_,(j+1)*n_+(i+1)%n_,(j+1)*n_+i) for j in range(3) for i in range(n_)]+[tuple(3*n_+i for i in range(n_))[::-1]]; o=oggetto('matt_'+k,[(x*K,-z*K,y*K) for x,y,z in V],F,O['ma'],False); o.data.materials.append(te); fi=[0 if orlo[i] and orlo[(i+1)%n_] else 1 for i in range(n_)]; o.data.polygons.foreach_set('material_index',[0]+[0]*n_+fi+fi+[1]); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); o['nome']='mattonella'; R_[k]=dict(o=o,c=Vector((float(np.mean([x for x,_ in Q0])),-.53,float(np.mean([z for _,z in Q0])))))
    return R_,te
def metti_m10(o,M): o.matrix_world=W0@M@Matrix.Translation(CM10)@W0.inverted()
def perno_m10(p,asse,g,sp=(0,0,0)): return Matrix.Translation(Vector(p)+Vector(sp))@Matrix.Rotation(math.radians(g),4,asse)@Matrix.Translation(-Vector(p))
def colla_m10(D):
    xs=np.arange(35.3,56.5,.14); zs=np.arange(-.05,21.1,.14); X,Z=np.meshgrid(xs,zs); a=math.radians(17); u=Z*math.cos(a)-X*math.sin(a)+.16*rumf(X,Z,3.2,71)+.05*rumf(X,Z,.8,72); w=np.abs((u%1.02)-.51); r=np.clip((.33-w)/.13,0,1); r=r*r*(3-2*r); via=np.clip((rumf(X,Z,2.6,73)-.75)/.25,0,1); r=r*(1-.72*via); H=-1.50+.05*rumf(X,Z,.8,74)+.02*rumf(X,Z,.4,75)+(.36+.03*rumf(X,Z,.9,76))*r; ny,nx=X.shape; I=np.arange(ny*nx).reshape(ny,nx)
    m,n=mat('colla_m10',c=(.6,.6,.6),r=.95); at=n('ShaderNodeAttribute',attribute_name='riga'); g=n('ShaderNodeNewGeometry').outputs['Position']; t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':14.,'Detail':6.}); q=n('ShaderNodeMath',{0:at.outputs['Fac'],1:n('ShaderNodeMath',{0:n('ShaderNodeMath',{0:t.outputs[0],1:.5},operation='SUBTRACT').outputs[0],1:.5},operation='MULTIPLY').outputs[0]},operation='ADD'); x=n('ShaderNodeMix',{0:n('ShaderNodeMapRange',{'Value':q.outputs[0],'From Min':.15,'From Max':.55}).outputs[0]},data_type='RGBA'); x.inputs[6].default_value=(.40,.375,.335,1); x.inputs[7].default_value=(.66,.665,.665,1); n.su('Base Color',x.outputs[2]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.7,'Distance':.03}); n.su('Normal',b.outputs[0])
    o=oggetto('colla',np.stack([X*K,-Z*K,H*K],-1).reshape(-1,3).tolist(),np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4).tolist(),m); o['nome']='colla'; w=o.data.attributes.new('riga','FLOAT','POINT'); w.data.foreach_set('value',r.astype(np.float32).ravel()); mc=m.copy(); 
    for a_,b_,c_,d_ in ((56.37,59,-3,24),(33,56.4,20.97,24),(33,56.4,-3,.03)): q=bl('colla',a_,b_,-1.52,-1.085,c_,d_,mat('colla_b10',c=(.60,.605,.605),r=.95)[0],0.)
    return o,(X,Z,H)
class Attrezzi_m10(Attrezzi10):
    def __init__(s,D):
        s.A,s.c=attrezzo('mazzetta'); O=s.A.oggetti('a.mazzetta'); s.ma=[o for o in O if o.material_slots[0].material.name.split('.')[0] in ('acciaio_scuro','legno')]; [bpy.data.objects.remove(o) for o in O if o not in s.ma]; s.E=vuoto_cm('martello')
        for h in s.ma: b=h.matrix_basis.copy(); h.parent=s.E; h.matrix_parent_inverse=Matrix.Identity(4); h.matrix_basis=b; h['nome']='mazzetta'
        s.sc=scalpello_piccolo_cm(D,s.c); s.L=Mano('left',k=K); s.R=Mano('right',k=K); s.O=s.ma+s.sc+s.L.O+s.R.O
    def posa(s,p,d,**k):
        e=Vector(k.pop('via',(0,0,0))); gR=k.get('gomR',(36,24,72)); super().posa(p,d,lm=11.2,via=e+Vector(d).normalized()*(LSP_FILA-19.7-LS10),**k); E=W0.inverted()@s.E.matrix_basis; q=E@Vector((-15.5,24.4,0)); R3=E.to_3x3(); w=R3@Vector((0,0,1)); t=R3@Vector((1,0,0)); s.R.piega_braccio=tuple(dB((Vector(gR)-q).normalized())); s.R.presa(v3(*q),dB(Matrix.Rotation(math.radians(42),3,w)@t),dB(w),1.62); allunga10(s.R)

SP10=[((56.02,-.24,17.0),(.62,.74,.26),(0,0,1),(13,17,21),(.10,.22,.60),(-.62,.58,.53),(10,18,72),(.16,.02,1)),
      ((50.2,-1.0,17.2),(.86,.47,.20),(-.23,0,.97),(35,39),(1.0,1.1),(-.50,.856,.136),(4,20,70),(-.10,0,1)),
      ((53.6,-1.0,15.3),(.82,.47,.33),(-.373,0,.928),(46,50),(1.1,1.2),(-.506,.863,.03),(-1,20,70),(-.25,0,.97)),
      ((45.3,-1.0,6.2),(.87,.47,.15),(-.17,0,.98),(87,91),(1.0,1.2),(-.50,.856,.136),(4,20,66),(-.10,0,1))]
def scatto(i,t,a,b,d=1.2): return a+(b-a)*min(1.,max(0.,(i-t+.01)/d))
def pos_m10(k,i):
    if k=='F':
        g=scatto(i,35,0,3.2)+scatto(i,39,0,3.8)-4.4*sm(fra(i,40.2,42.5)); return perno_m10((XA10,-1.06,16),'Z',g,(-.05*(g>0),.05*min(1,g),0))
    if k=='B1':
        g=scatto(i,46,0,4.0)+scatto(i,50,0,4.6)-4.8*sm(fra(i,51.2,53.5)); return perno_m10((50,-1.06,ZA10),'X',-g,(0,.05*min(1,g),-.03))
    if k=='B2': g=scatto(i,87,0,4.6)+scatto(i,91,0,4.6)-4.8*sm(fra(i,92.2,94.5)); return perno_m10((XA10,-1.06,5),'Z',g,(-.05*(g>0),.05*min(1,g),0))
    c=Vector((53.2,-.53,17.9)); a=scatto(i,17,0,1.); u=min(1.,max(0.,(i-21)/4.6)); e=1-(1-u)**1.6; q=c.lerp(Vector((44.6,.60,15.3)),e)+Vector((0,.05*a+3.0*4*u*(1-u),0)); M=Matrix.Translation(q)@Matrix.Rotation(math.radians(34*e),4,'Y')@Matrix.Rotation(math.radians(-.5*a*(1-u)-160*0*e+16*math.sin(math.pi*u)),4,'Z')@Matrix.Translation(-c)
    return pos_m10('F',i)@M if i>25.6 else M
class Presa_m10:
    def __init__(s,KE): s.K=[(k[0],Vector(k[1]),quat10(*k[2]),k[3],k[4],k[5]) for k in KE]
    def __call__(s,i):
        K_=s.K
        if i<=K_[0][0]: return K_[0][1],K_[0][2],K_[0][3],K_[0][4]
        for a,b in zip(K_,K_[1:]):
            if i<=b[0]: e=sm((i-a[0])/(b[0]-a[0])); return a[1].lerp(b[1],e)+Vector((0,b[5]*math.sin(math.pi*e),0)),a[2].slerp(b[2],e),a[3]+(b[3]-a[3])*e,a[4]+(b[4]-a[4])*e
        return K_[-1][1],K_[-1][2],K_[-1][3],K_[-1][4]
    def T(s,i): p,q,_,_=s(i); return Matrix.Translation(p)@q.to_matrix().to_4x4()
@ripresa
def e10_mattonella():
    O=stanza_m10(C10M,intera=False,stucco=False,fondo=-1.55); cam_m10(C10M); croce_m10(1.); D=mats_fila(); PZ,te=pezzi_m10(D,O); INT=bl('mattonella',XA10,XB10,-1.08,0,ZA10,ZB10,O['ma'],.09); co,_=colla_m10(D); U=Attrezzi_m10(D); TT=[t*1.25 for q in SP10 for t in q[3]]; st=stucco_m10(); L1=[];L2=[]
    a=lambda x,z: np.where((x>XA10-.1)&(x<56.36)&(z>.03)&(z<20.96),-1.12,0.)
    for (p,d,b,T_,*_) in SP10:
        for j,t in enumerate(T_): v=(-d[0]*22,70,-d[2]*22) if T_[0]==13 else (-d[0]*8,46,14); q=(p[0]-.4*d[0],.05,p[2]-.4*d[2]); L1.append((t*1.25,q,9 if j==len(T_)-1 else 5,(.05,.30),v,24.,0.)); L2.append((t*1.25,q,6,(.03,.13),v,24.,0.))
    B1=Briciole10(Piano_m10(te,a),L1,31,'mattonella'); B2=Briciole10(Piano_m10(st,a),L2,32,'colla'); su=lambda a_,v_: (a_,v_)

    gi=lambda Q,ax,g: tuple(tuple(Matrix.Rotation(math.radians(g),3,ax)@Vector(q)) for q in Q); GF=((-.10,.60,-.79),(.98,.14,-.02)); GB=((.82,.10,-.54),(.55,-.20,.81)); via_=Vector((100,19,48))
    P1=Presa_m10([(55,(96,22,56),GF,1.7,.25,0),(59.2,(53.2,3.2,15.0),GF,1.5,.25,3),(61,(50.7,.75,15.0),GF,1.35,.78,0),(67.5,via_,gi(gi(GF,'Z',9),'Y',-16),1.35,.78,4),(68.2,via_,GB,1.6,.25,0),(72.2,(51.6,3.4,17.6),GB,1.5,.25,3),(74,(51.0,.75,14.9),GB,1.35,.78,0),(80.5,via_,gi(gi(GB,'X',-9),'Y',-14),1.35,.78,4)])
    P2=Presa_m10([(96,(96,22,56),GF,1.7,.25,0),(100.2,(48.0,3.4,5.8),GF,1.5,.25,3),(102,(45.2,.75,5.8),GF,1.35,.78,0),(108.5,via_,gi(gi(GF,'Z',9),'Y',-16),1.35,.78,4)])
    PR=dict(F=(P1,61.),c1=(P1,61.),B1=(P1,74.),B2=(P2,102.)); FERMO={k:(P.T(t).inverted(),pos_m10(k,t)) for k,(P,t) in PR.items()}
    PO1=[((q[3][0]-(6 if n==0 else 3.2))*1.25,(q[3][-1]+1.5)*1.25,q[0]) for n,q in enumerate(SP10[:3])]; PO2=[((SP10[3][3][0]-3.2)*1.25,(SP10[3][3][-1]+1.5)*1.25,SP10[3][0])]
    def anim(f):
        i=f/1.25
        INT.hide_render=i>=13
        for k,z in PZ.items():
            P,t=PR[k]; z['o'].hide_render=i>t+6.4 or i<13; metti_m10(z['o'],P.T(i)@FERMO[k][0]@FERMO[k][1] if i>t else pos_m10(k,i))
        if i<70: PO=PO1; p,v,w=giro10(f,PO,1.25,55*1.25,3.2)
        else: PO=PO2; p,v,w=giro10(f,PO,79.5*1.25,96*1.25,3.2)
        S_=SP10[:3] if i<70 else SP10[3:]; j=0; u=0.
        for n,(a_,b_,_) in enumerate(PO):
            if f>=a_: j=n
            if n+1<len(PO) and b_<f<PO[n+1][0]: j=n; u=sm(fra(f,b_,PO[n+1][0]))
        j2=min(len(S_)-1,j+1) if u else j; d=Vector(S_[j][1]).normalized().lerp(Vector(S_[j2][1]).normalized(),u).normalized(); b=Vector(S_[j][2]).lerp(Vector(S_[j2][2]),u); vl=Vector(S_[j][5]).lerp(Vector(S_[j2][5]),u); gl=Vector(S_[j][6]).lerp(Vector(S_[j2][6]),u); pen=0.
        if PO[j][0]<=f<=PO[j][1]: pen=sum(e_*min(1.,max(0.,(i-t+.01)/1.1)) for t,e_ in zip(S_[j][3],S_[j][4]))
        elif f>PO[j][1]: pen=sum(S_[j][4])*(1-min(1.,(f-PO[j][1])/2.5))
        e=Vector((6*v,7*v,56*v)); h=Vector(S_[j][7]).lerp(Vector(S_[j2][7]),u); U.posa(p-d*(.05+pen)+e,d,b=b,h=h,g=max(colpi(f,TT,21 if i<30 else 17,5.6),8*w+12*v),vl=vl,gomL=Vector((p.x,0,0))+gl+e,gomR=Vector((p.x+36,25,78))+e,via=(0,0,0))
        for P,a_,b_ in ((P1,55,81.5),(P2,96,109.5)):
            if a_<=i<=b_: q,o_,r,s_=P(i); U.R.piega_braccio=tuple(dB((Vector((98,29,50))-q).normalized())); U.R.presa(v3(*q),dB(o_@Vector((1,0,0))),dB(o_@Vector((0,1,0))),r,stretta=s_); allunga10(U.R)
        B1.metti(f,0.); B2.metti(f,0.)
    return dict(n=114*1.25,anim=anim,camp=8,lastra=60,mobili=U.O+[INT]+[z['o'] for z in PZ.values()]+[B1.o,B2.o],mar=.02,fuori_no=('mano','mazzetta','scalpello_piccolo','mattonella','colla'))
