


U=.00525; X=lambda x: (x-480)*U; Y=lambda y: (300-y)*U; TV={}
def tav(f): TV[f.__name__[1:]]=f; return f
def tornito(nome,xa,P,m,mt,n=72): o=mezzo_tornio(nome,[(max(r,0.)*U,Y(y)) for r,y in P],m,mt,n); o.location.x=X(xa); return nm(o,nome)
def coricato(nome,ya,P,m,mt,n=72): o=mezzo_tornio(nome,[(max(r,0.)*U,X(x)) for r,x in P],m,mt,n); o.matrix_world=Matrix(((0,0,1,0),(0,1,0,0),(1,0,0,Y(ya)),(0,0,0,1))); return nm(o,nome)
def blocco(nome,x0,y0,x1,y1,m,fondo=1.5,da=0.,sm=.004): return nm(scatola(nome,((X(x0)+X(x1))/2,da+fondo/2,(Y(y0)+Y(y1))/2),((X(x1)-X(x0)),fondo,abs(Y(y0)-Y(y1))),m,sm),nome)
def buca(o,asse,c,r,a,b):
    bm=bmesh.new(); L=abs(b-a)*U; bmesh.ops.create_cone(bm,cap_ends=True,segments=64,radius1=r*U,radius2=r*U,depth=L); me=bpy.data.meshes.new('buca'); bm.to_mesh(me); bm.free(); q=bpy.data.objects.new('buca',me); bpy.context.scene.collection.objects.link(q); q.hide_render=True
    q.matrix_world=(Matrix.Translation(((X(a)+X(b))/2,0,Y(c)))@Matrix.Rotation(math.pi/2,4,'Y')) if asse=='x' else Matrix.Translation((X(c),0,(Y(a)+Y(b))/2)); d=o.modifiers.new('buca','BOOLEAN'); d.object=q; d.operation='DIFFERENCE'; d.solver='EXACT'; return o
def materiali():
    from types import SimpleNamespace; S=SimpleNamespace(); S.cromo,_=mat('tv_cromo',c=(.66,.67,.685),m=.80,r=.27); S.cromot,n=mat('tv_cromot',c=(.33,.345,.36),m=.45,r=.46); _w=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeVectorMath',{0:n('ShaderNodeNewGeometry').outputs['Position'],1:(90.,1.,6.)},operation='MULTIPLY').outputs[0],'Scale':1.2,'Detail':3.}); b=n('ShaderNodeBump',{'Height':_w.outputs[0],'Strength':.12,'Distance':.006}); n.su('Normal',b.outputs[0]); S.ottone,_=mat('tv_ott',c=(.72,.50,.19),m=1.,r=.24); S.ottonet,_=mat('tv_ottt',c=(.62,.42,.13),m=.75,r=.36); S.gomma,_=mat('tv_gomma',c=(.022,.022,.024),r=.55); S.ceram,_=mat('tv_cer',c=(.84,.84,.82),r=.10,coat=.6); S.ceramt,_=mat('tv_cert',c=(.70,.68,.63),r=.7); S.pp,_=mat('tv_pp',c=(.50,.52,.54),r=.40); S.ppt,_=mat('tv_ppt',c=(.70,.72,.74),r=.55)
    S.malta,n=mat('tv_malta',c=(.50,.48,.44),r=.95); _r=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeNewGeometry').outputs['Position'],'Scale':22.,'Detail':6.}); b=n('ShaderNodeBump',{'Height':_r.outputs[0],'Strength':.6,'Distance':.02}); n.su('Normal',b.outputs[0]); S.mattone,n=mat('tv_matt',c=(.50,.185,.085),r=.92); _r=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeNewGeometry').outputs['Position'],'Scale':16.,'Detail':7.}); b=n('ShaderNodeBump',{'Height':_r.outputs[0],'Strength':.55,'Distance':.02}); n.su('Normal',b.outputs[0]); c=n('ShaderNodeValToRGB',{0:_r.outputs[0]}); e=c.color_ramp.elements; e[0].position=.3; e[0].color=(.38,.125,.055,1); e[1].position=.72; e[1].color=(.60,.25,.125,1); n.su('Base Color',c.outputs[0]); S.pia,n=mat('tv_pia',r=.14,coat=.7); sp=n('ShaderNodeSeparateXYZ',{0:n('ShaderNodeNewGeometry').outputs['Position']}); cb=n('ShaderNodeCombineXYZ',{0:sp.outputs[1],1:sp.outputs[2]}); br=n('ShaderNodeTexBrick',{'Vector':cb.outputs[0],'Color1':(.045,.175,.20,1),'Color2':(.065,.22,.24,1),'Mortar':(.55,.54,.50,1),'Scale':1.,'Mortar Size':.012,'Brick Width':.9,'Row Height':.40}); n.su('Base Color',br.outputs[0]); S.buio,_=mat('tv_buio',c=(.02,.015,.012),r=.9); return S
def muro_tagliato(S,x0,x1,y0,y1,tubi=(),lato=1,corso=42):
    a,b=(x0+9,x1-3) if lato>0 else (x0+3,x1-9); s=.3; O=[blocco('piastrella',x0,y0,x0+3.2,y1,S.pia) if lato>0 else blocco('piastrella',x1-3.2,y0,x1,y1,S.pia),blocco('muro',*( (x0+3.2,y0,x0+9,y1) if lato>0 else (x1-9,y0,x1-3.2,y1)),S.malta),blocco('muro',*((x1-3,y0,x1,y1) if lato>0 else (x0,y0,x0+3,y1)),S.malta)]; y=y0
    while y<y1-6:
        z=min(y1,y+corso); pieno=any(y-6<t+r and z+6>t-r for t,r in tubi)
        if pieno: o=blocco('muro',a,y,b,z,S.malta); O.append(o)
        else:
            O.append(blocco('muro',a,y,b,y+3,S.malta)); w=4.2; h=z-y-3
            for k in (0,.5,1): x=a+(b-a-w)*k; O.append(blocco('muro',x,y+3,x+w,z,S.mattone))
            for k in (0,.5,1): v=y+3+(h-w)*k; O.append(blocco('muro',a+.05,v+.05,b-.05,v+w-.05,S.mattone,da=-.0012))
            O.append(blocco('muro',a+1,y+4,b-1,z-1,S.buio,fondo=.05,da=1.3))
        y=z
    return O
def scena_tavola(dx=-1.5,dz=1.5,D=14.,fondo=(.125,.165,.19),luce=.72):
    luce_stanza('apartment',330,.75,[('grande',(-5.5,-9,7.5),(0,0,0),(6,6),1500*luce,(1,.985,.96)),('riempi',(7,-8,2),(0,0,0),(5,5),420*luce,(.95,.97,1)),('alto',(0,-1,9),(0,.5,0),(7,3),420*luce,(1,.98,.95))]); f,_=mat('tv_fondo',c=fondo,r=.9); o=scatola('fondale',(0,6.,0),(40,.1,26),f); o['nome']='fondale'
    c=bpy.data.cameras.new('tv'); k=bpy.data.objects.new('tv',c); bpy.context.scene.collection.objects.link(k); c.lens=36.*D/(960*U); c.sensor_width=36.; c.sensor_fit='HORIZONTAL'; k.location=(dx,-D,dz); k.rotation_euler=(math.pi/2,0,0); c.shift_x=-dx/(960*U); c.shift_y=-dz/(960*U); c.clip_end=200; bpy.context.scene.camera=k
@tav
def _sifone():
    S=materiali(); A=430; am=acqua_tagliata_l('acqua_tv',1.15,(.10,.34,.44),(.55,.80,.87))
    P=[]
    for t in np.linspace(0,1,26): x=(1-t)**2*190+2*t*(1-t)*200+t*t*404; y=(1-t)**2*40+2*t*(1-t)*88+t*t*88; P.append((A-x,y))
    N_=[(-a,b) for a,b in zip(np.gradient([p[1] for p in P]),np.gradient([p[0] for p in P]))]; su=[(p[0]+5*n[0]/math.hypot(*n),p[1]+5*n[1]/math.hypot(*n)) for p,n in zip(P,N_)]; giu=[(p[0]-5*n[0]/math.hypot(*n),p[1]-5*n[1]/math.hypot(*n)) for p,n in zip(P,N_)]; tornito('lavabo',A,su+giu[::-1],S.ceram,S.ceramt,120)
    tornito('piletta',A,[(10,82),(33,82),(34,84),(34,94),(32,96),(16,96),(16,160),(10,160)],S.cromo,S.ottonet); tornito('canotto',A,[(12,150),(18,150),(18,356),(12,356)],S.cromo,S.cromot); tornito('sifone.ghiera_alta',A,[(18.3,168),(44,168),(46,170),(46,194),(44,196),(18.3,196)],S.cromo,S.cromot); tornito('guarnizione',A,[(18.2,196.3),(38,196.3),(30,208),(18.2,208)],S.gomma,S.gomma)
    c=tornito('sifone.corpo',A,[(18.6,210),(66,210),(68,212),(68,440),(56,440),(56,222),(18.6,222)],S.cromo,S.cromot); buca(c,'x',268,18,470,520); g=tornito('sifone.guarnizione',A,[(56,440.3),(67.6,440.3),(67.6,444),(56,444)],S.gomma,S.gomma); tornito('sifone.fondello',A,[(68.4,424),(76,424),(76,460),(68,470),(0,470),(0,444.5),(68.4,444.5)],S.cromo,S.cromot)
    coricato('sifone.tubo',268,[(18,486),(28,497),(28,800),(18,800)],S.cromo,S.cromot); coricato('rosone',268,[(28.3,727),(40,724),(42,726),(42,739.5),(28.3,739.5)],S.cromo,S.cromot); coricato('guarnizione',268,[(28.2,741),(34,741),(34,750),(28.2,750)],S.gomma,S.gomma)
    for o in muro_tagliato(S,740,800,60,520,tubi=((268,28),)): buca(o,'x',268,28.2,730,810)
    a=tornito('acqua',A,[(0,356),(0,443),(55.8,443),(55.8,286),(18.2,286),(18.2,356.3)],am,am,60); b=tornito('acqua',A,[(0,286),(11.8,286),(11.8,356),(0,356)],am,am,40)
    for q in (a,b): bm=bmesh.new(); bm.from_mesh(q.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmesh.ops.delete(bm,geom=[f for f in bm.faces if not(f.normal.y<-.9 or f.normal.z>.75)],context='FACES'); bm.to_mesh(q.data); bm.free(); q.location.y=.004
    h=10*U; r=18*U; L=[]; zc=Y(268); zl=Y(278.5); w=math.sqrt(max(0,r*r-(zc-zl)**2)); arco=[(X(x),0.004,zz) for x in (486,800) for zz in ()]; T=[(math.cos(t)*r,zc-math.sin(t)*r) for t in np.linspace(math.asin((zc-zl)/r),math.pi/2,14)]; V=[(X(486),.004,zl),(X(800),.004,zl),(X(800),w,zl),(X(486),w,zl)]; oggetto('acqua_t',V,[(0,1,2,3)],am,False)['nome']='acqua'; V=[(X(486),.004,zl),(X(486),.004,zc-r),(X(800),.004,zc-r),(X(800),.004,zl)]; oggetto('acqua_t2',V,[(0,1,2,3)],am,False)['nome']='acqua'
    C_=Cumulo(R=55.8*U,z0=Y(444.2),h=13*U,seme=3,cx=X(A),cy=-.0015,crat=3*U,rc=.12,spigolo=.02)
    return dict(dx=-1.6,dz=1.5)
nome_=os.environ['TAV']; import json as _j; tipo_=_j.load(open('/home/claude/corso/fabbrica/scuola.json'))[nome_]['tav']; pulisci(); q_=TV[tipo_]() or {}; scena_tavola(**q_); S_=bpy.context.scene; pv_=os.environ.get('PROVA'); w_,h_=(840,525) if pv_ else (1680,1050); motore_clip(w_,h_,12 if pv_ else 28); S_.cycles.denoising_quality='HIGH'; S_.cycles.denoising_prefilter='ACCURATE'; S_.cycles.adaptive_threshold=.02; f_='/tmp/tv.png'; S_.render.filepath=f_; t_=time.time(); r_=[float(x) for x in os.environ['RIT'].split(',')] if os.environ.get('RIT') and not pv_ else None
if r_: S_.render.use_border=True; S_.render.use_crop_to_border=False; S_.render.border_min_x,S_.render.border_max_x,S_.render.border_min_y,S_.render.border_max_y=r_[0]/960,r_[2]/960,1-r_[3]/600,1-r_[1]/600
bpy.ops.render.render(write_still=True); z_=cv2.imread(f_)
if r_: v_=cv2.imread(f'/home/claude/corso/slide/tavole/{nome_}_vero.jpg'); x0,y0,x1,y1=[int(a*1.75) for a in r_]; v_[y0+2:y1-2,x0+2:x1-2]=z_[y0+2:y1-2,x0+2:x1-2]; z_=v_
cv2.imwrite('/tmp/tv.jpg' if pv_ else f'/home/claude/corso/slide/tavole/{nome_}_vero.jpg',z_,[1,93]); print('TAVOLA',nome_,'fatta in',round(time.time()-t_),'s',flush=True)
if pv_:
    d_=cv2.resize(cv2.imread(f'/home/claude/corso/slide/tavole/{nome_}.png'),(w_,h_),interpolation=cv2.INTER_AREA); cv2.imwrite('/tmp/tv2.jpg',np.hstack([z_,cv2.addWeighted(z_,.5,d_,.5,0)]),[1,92])
