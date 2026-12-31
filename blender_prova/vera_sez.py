
import scena_sez as SZ
def coppa_foto(g):
    E,I=profilo_coppa(); zb=MV['zb']; O=[]
    for r,z in E+I:
        t=min(1,max(0,z/zb)); o_=math.sin(min(1,z/(zb*.92))*math.pi) if z<zb*.92 else 0; z1=z*(1-.55*t**.7) if z<zb else z-zb*.55; z2=z*(1+.12*t) if z<zb else z+.12*zb; O.append((1.1*r*(1+.13*o_*max(0,g))*(1-.05*o_*max(0,-g)),1.1*(z+(z1-z)*max(0,g)+(z2-z)*max(0,-g))))
    return O
def manico_foto(m):
    v=MV; L=v['L']; f=lambda z:v['r0']+(v['r1']-v['r0'])*(z-.7)/(L-.7); z0=v['zb']+.02; P=[(.001,z0),(f(.7),z0)]+[(f(z),z) for z in np.linspace(.62,L-.07,14)]+[(v['r1']-.004,L-.042),(v['r1']-.016,L-.020),(v['r1']-.040,L-.006),(.04,L),(.001,L)]; V,F=tornio([(1.1*r,1.1*z) for r,z in P],56); return fuori(oggetto('manico',V,F,m))
def acqua_coppa(S,g,dz):
    E,I=profilo_coppa(); C=coppa_foto(g)[len(E):]; C=[(r,z) for r,z in C if z<.98*1.1*MV['zb']*(1-.55*max(0,g)+.12*max(0,-g))]; v=getattr(S,'acp',None)
    if v: m=v.data; bpy.data.objects.remove(v); bpy.data.meshes.remove(m)
    if not hasattr(S,'mcp'): S.mcp=acqua_tagliata('acqua_i',1.25)
    P=[(-r,z) for r,z in C[::-1]]+C; z0=APP_Z+dz; S.acp=None
    if z0+.2<LIV: S.acp=nm(oggetto('acqua_i',[(r,.006,z0+z) for r,z in P],[tuple(range(len(P)))],S.mcp,False),'acqua')
def sez_coppa_n(S,g,dz=0,x=0):
    o=S.coppa
    if o: m=o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(m)
    o=mezzo_tornio('coppa',[(r,z+APP_Z+dz) for r,z in coppa_foto(g)],S.gom,S.gom_t,56); o.location.y=-.008; S.coppa=nm(o,'ventosa'); zb=MV['zb']*1.1; acqua_coppa(S,g,dz); S.man.location=(x,0,APP_Z+dz-.55*zb*max(0,g)+.12*zb*max(0,-g))
def acqua_tagliata(nome='acqua_v',k=1.0):
    m=bpy.data.materials.new(nome); n=N(m); n.n.remove(n.b); L=n.t.links; tr=n('ShaderNodeBsdfTransparent',{'Color':(.62,.80,.84,1)}); df=n('ShaderNodeBsdfDiffuse',{'Color':(.16,.36,.42,1)}); gs=n('ShaderNodeBsdfGlossy',{'Color':(1,1,1,1),'Roughness':.03}); fr=n('ShaderNodeFresnel',{'IOR':1.333}); a=n('ShaderNodeMixShader',{0:.42*k}); L.new(tr.outputs[0],a.inputs[1]); L.new(df.outputs[0],a.inputs[2]); q=n('ShaderNodeMath',{0:fr.outputs[0],1:1.25},operation='MULTIPLY'); b=n('ShaderNodeMixShader',{0:q.outputs[0]}); L.new(a.outputs[0],b.inputs[1]); L.new(gs.outputs[0],b.inputs[2])
    lp=n('ShaderNodeLightPath'); o=n('ShaderNodeMath',{0:lp.outputs['Is Shadow Ray'],1:lp.outputs['Is Diffuse Ray']},operation='MAXIMUM'); t2=n('ShaderNodeBsdfTransparent',{'Color':(.86,.92,.93,1)}); c=n('ShaderNodeMixShader',{0:o.outputs[0]}); L.new(b.outputs[0],c.inputs[1]); L.new(t2.outputs[0],c.inputs[2]); L.new(c.outputs[0],n.o.inputs[0]); return m
def solidi_sez(p):
    x,y,z=p[:,0],p[:,1],p[:,2]; r=np.hypot(x,y); A0=[-2.50,-2.476,-2.436,-2.336,-2.016,-1.946,-1.9]; B0=[.17,.20,.36,.41,.42,.435,.45]; R0=np.where(z<-2.5,np.where(z<-3.38,.164,.17),np.interp(z,A0,B0)); d0=np.where(z<-4.85,-9,R0-r); d1=np.where((x<.02)&(x>-1.06),.17-np.hypot(y,z+3.05),-9); RC=np.where(z>-4.18,.34,np.interp(z,[-5.125,-5.115,-5.055,-4.915,-4.31,-4.19],[.05,.19,.30,.352,.372,.385])); c=RC-r; c=np.where(z>-4.85,np.minimum(c,r-.19),c); c=np.minimum(c,np.minimum(-3.56-z,z+5.125)); zu=np.where(x<2.7,-3.69-.04*(x-.36)/2.34,-3.73-.08*(x-2.7)/3.9); d3=np.where(x>.28,np.where(x<2.64,.17,.198)-np.hypot(y,z-zu),-9); return np.max([d0,d1,c,d3],0)
MX0,MX1,MZ0,MZ1,MR=-1.06,4.44,-5.16,-1.90,.005
def maschera_taglio(S,q):
    w,h=int((MX1-MX0)/MR),int((MZ1-MZ0)/MR)
    if not hasattr(S,'dom'):
        X_,Z_=np.meshgrid(MX0+(np.arange(w)+.5)*MR,MZ0+(np.arange(h)+.5)*MR); S.sd=solidi_sez(np.c_[X_.ravel(),np.zeros(w*h),Z_.ravel()]).reshape(h,w).astype(np.float32); S.dom=(S.sd>0).astype(np.float32); S.dom[:, :3]=0; S.pes=cv2.GaussianBlur(S.dom,(0,0),3.4)+1e-3
    c=np.zeros((h,w),np.float32); i=((q[:,0]-MX0)/MR).astype(int); j=((q[:,2]-MZ0)/MR).astype(int); ok=(i>=0)&(j>=0)&(i<w)&(j<h); np.add.at(c,(j[ok],i[ok]),1.0); pieno=2.0*(MR/.01625)**2*1.23; d=cv2.GaussianBlur(c,(0,0),3.4)/S.pes/pieno; m=np.clip((d-.42)/.10,0,1)*np.clip(S.sd/MR+.8,0,1)
    m=cv2.GaussianBlur(m,(0,0),.7); A=np.ones((h,w,4),np.float32); A[...,:3]=m[...,None]; im=bpy.data.images.new('taglio',w,h); im.colorspace_settings.name='Non-Color'; im.pixels.foreach_set(A.ravel()); im.update(); v=S.nim.image; S.nim.image=im
    if v: bpy.data.images.remove(v)
def piano_taglio(S):
    m=acqua_tagliata('acqua_f',1.0); n=N(m); L=n.t.links; vec=n.o.inputs[0].links[0].from_socket; S.nim=n('ShaderNodeTexImage'); S.nim.extension='CLIP'; tr=n('ShaderNodeBsdfTransparent'); x=n('ShaderNodeMixShader',{0:S.nim.outputs[0]}); L.new(tr.outputs[0],x.inputs[1]); L.new(vec,x.inputs[2]); L.new(x.outputs[0],n.o.inputs[0]); o=nm(oggetto('acqua_t',[(MX0,-.001,MZ0),(MX1,-.001,MZ0),(MX1,-.001,MZ1),(MX0,-.001,MZ1)],[(0,1,2,3)],m,False),'acqua'); uv=o.data.uv_layers.new(name='UV'); [setattr(uv.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]; return o
def posa_sez(S,k):
    d=np.load(f'{PELLE}sez/{int(k):04d}.npz'); V,F,G=d['V'].astype(float),d['F'],d['S']; a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]; n=np.cross(b-a,c-a); n/=np.linalg.norm(n,axis=1)[:,None]+1e-12; ce=(a+b+c)/3; q=ce+.024*n; q[:,1]=np.abs(q[:,1]); lib=(solidi_sez(q)>.004)&((ce[:,0]>.30)|((np.hypot(ce[:,0],ce[:,1])>.185)&(ce[:,2]<-3.50)&(ce[:,0]>-.4))); F=F[lib]
    dd=solidi_sez(np.c_[V[:,0],np.abs(V[:,1]),V[:,2]]); o=S.av; me=bpy.data.meshes.new('acqua_v'); me.from_pydata(V.tolist(),[],F.tolist()); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.materials.append(S.am); v=o.data; o.data=me; bpy.data.meshes.remove(v)
    P=np.fromfile(f'/home/claude/corso/acqua/part/sez/{2*int(k):04d}.bin',np.float32).reshape(-1,3); maschera_taglio(S,P[P[:,1]<.040])
    Z=np.fromfile(f'/home/claude/corso/acqua/part/sez/{2*int(k):04d}.pez',np.float32); return Z[:570].reshape(-1,3),Z[570:570+186].reshape(-1,3),Z[756:756+62]
def pezzi_veri(S,rz,seme=5):
    rg=np.random.default_rng(seme); S.pz=[]; S.br=[]
    for i,r in enumerate(rz):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1)
        for v in bm.verts: v.co*=1+.30*math.sin(v.co.x*3+i)*math.cos(v.co.y*4+i*2)*math.sin(v.co.z*3.3+i*.7)+.10*math.sin(v.co.x*9+i)*math.sin(v.co.z*8)
        me=bpy.data.meshes.new('pz'); bm.to_mesh(me); bm.free(); me.materials.append(S.gra); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=nm(oggetto('pezzo',[(0,0,0),(1,0,0),(0,1,0)],[(0,1,2)],S.gra),'grasso'); o.data=me; o.scale=(r*1.15,r*rg.uniform(.75,1),r*rg.uniform(.75,1.1)); o.hide_render=True; S.pz.append((o,rg.uniform(0,6),rg.uniform(-.12,.12)))
    m,_=mat('briciola_s',c=(.30,.17,.05),r=.5,sss=.1); m2,_=mat('bollicina',c=(.90,.95,.96),r=.2); me=bpy.data.meshes.new('br'); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(m); mb=me.copy(); mb.materials.clear(); mb.materials.append(m2)
    for i in range(190): o=bpy.data.objects.new('briciola_s',me if i%2 else mb); q=rg.uniform(.010,.021) if i%2 else rg.uniform(.008,.014); o.scale=(q,q*rg.uniform(.6,1),q*rg.uniform(.6,1)); bpy.context.scene.collection.objects.link(o); S.br.append(o)
def solo_taglio(o):
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); via=[q for q in bm.faces if not(q.normal.y<-.9 or q.normal.z>.75)]; bmesh.ops.delete(bm,geom=via,context='FACES'); bm.to_mesh(o.data); bm.free(); o.data.materials.clear(); o.data.materials.append(o_at[0]); return o
o_at=[None]
def acqua_nuova(S,fino=-1.044):
    S.am=acqua_tagliata(); S.at_=acqua_tagliata('acqua_t',1.0); o_at[0]=S.at_; S.acq=S.at_; T=Q['tee']; bpy.data.objects.remove(S.tubi[1]); w=nm(mezzo_tubo('acqua',[(-3.9,ZF-.552),(-3.9,T+.01),(fino,T-.021 if fino<-1 else T-.03)],.166,0,S.at_,None,16,.05,.34),'acqua'); w.location.y=.003; S.tubi[1]=w; solo_taglio(w); solo_taglio(S.tubi[4])
def chiudi_t(S):
    T=Q['tee']; tp_=bpy.data.materials.get('taglio_pp'); m=bpy.data.materials.get('pp'); nm(mezzo_tornio('tee',[(.205,T-.22),(.255,T-.22),(.255,T+.16),(.205,T+.16)],m,tp_,16,0,math.pi/2,math.pi/2+.66),'unione'); nm(mezzo_tubo('unione',[(-.26,T-.03),(-.10,T-.03)],.20,.17,m,tp_),'unione')
def livello_n(S,cx,liv,onda=None): sez_livello(S,cx,liv,onda); o=S.vas.get(cx); o and solo_taglio(o)
@ripresa
def vera_sez():
    S=sezione(coppa=True,sinistra='straccio'); gom_taglio(S); S.gom=gomma_foto(); bpy.data.objects.remove(S.man); S.man=nm(manico_foto(faggio()),'ventosa'); cam_stretta(); T_,K_=SZ.T,SZ.K
    chiudi_t(S)
    [setattr(o,'hide_render',True) for o in (S.tubi[0],S.tubi[2],S.tubi[3])]; acqua_nuova(S); tri=[(0,0,-9),(.01,0,-9),(0,.01,-9)]; S.av=nm(oggetto('acqua_v',tri,[(0,1,2)],S.am),'acqua'); S.ata=piano_taglio(S)
    Z=np.fromfile('/home/claude/corso/acqua/part/sez/0000.pez',np.float32); pezzi_veri(S,Z[756:756+62]); fr=[freccia('giu',[(-.68,-3.36),(-.68,-4.62)],.13,S.mfr),freccia('su',[(-.68,-4.62),(-.68,-3.36)],.13,S.mfr)]
    def anim(f):
        k=min(100,round(f/PASSO)); f=k*PASSO; B_,G_,rz=posa_sez(S,k); g=SZ.g(f); t=(f%T_)/T_; sez_coppa_n(S,g); o=S.tappo[0]; o.location.z=-.055+SZ.tappo(f); o.hide_render=f>=K_+.1; liv=LIV if f<K_ else LIV-.0072*(f-K_)
        fr[0].hide_render=not(f<K_ and .03<t<.40); fr[1].hide_render=not(f<K_ and .50<t<.86)
        for (q,a,w),p in zip(S.pz,G_): q.hide_render=bool(f<K_ or p[0]>4.28); dietro=abs(p[0])<.23 and p[2]>-4.86 and p[1]>.15; q.location=(p[0],p[1] if dietro else min(p[1],.45*q.scale[0]),p[2]); q.rotation_euler=(a+w*(f-K_),a*2+w*1.7*(f-K_),0)
        for q,p in zip(S.br,B_): q.location=(p[0],max(.0,p[1])-.012,p[2]); q.hide_render=bool(p[0]>4.28)
        livello_n(S,0,liv); livello_n(S,-3.9,LIV)
    return dict(n=100*PASSO+.5,anim=anim,bordo=(.26,1.0,.01,.99),camp=8)
# ---------- le altre sezioni con la stessa acqua e la ventosa della foto ----------
def sezione_n(coppa=True,sinistra='aperto',**k):
    S=sezione(coppa=coppa,sinistra=sinistra,**k); acqua_nuova(S,-.168); [solo_taglio(S.tubi[i]) for i in (0,2,3)]; chiudi_t(S)
    if coppa: gom_taglio(S); S.gom=gomma_foto(); bpy.data.objects.remove(S.man); S.man=nm(manico_foto(faggio()),'ventosa')
    return S
@ripresa
def vera_unione():
    S=sezione_n(coppa=False); cam_larga()
    def anim(f): liv=mix(-1.35,LIV,sm(fra(f,0,60))); [livello_n(S,cx,liv) for cx in CX]
    return dict(n=62,anim=anim,bordo=(.10,.90,.25,.90),camp=8)
@ripresa
def vera_aperta():
    S=sezione_n(); particelle(S); spruzzo(S); cam_larga(); T=22.5; f1=freccia('freccia',[(-.62,-3.30),(-3.45,-3.30),(-3.45,-2.55)],.13,S.mfr)
    def anim(f):
        g=ciclo(f,T,.30)*1.15-.15; t=(f%T)/T; sp=sm(t/.30)*(1-sm((t-.42)/.4)); sez_coppa_n(S,g); livello_n(S,0,LIV-.02*sp); livello_n(S,-3.9,LIV+.02*sp,lambda x:.42*sp*math.exp(-(x/.17)**2)+.05*sp*math.cos(x*9)*math.exp(-abs(x))); part_posa(S,{'d':-.05*g,'s':-.75*g}); f1.hide_render=not(.04<t<.46)
        for o,k,t0,vx,vz,r,y in S.gc:
            a=(f%T)-T*.16-t0; z=LIV+.25+vz*a-.0125*a*a; vis=0<=a and z>LIV-.05; o.hide_render=bool(not vis)
            if vis: o.location=(-3.9+vx*a,y*.4,z); o.scale=(r,r,r*1.15)
    return dict(n=T,anim=anim,bordo=(.10,.84,.22,1.0),camp=8)
@ripresa
def vera_chiusa():
    S=sezione_n(sinistra='straccio'); particelle(S); cam_larga(); T=22.5; f1=freccia('freccia',[(-.68,-3.36),(-.68,-4.62)],.13,S.mfr)
    def anim(f):
        g=ciclo(f,T,.30)*1.15-.15; t=(f%T)/T; sez_coppa_n(S,g); [livello_n(S,cx,LIV) for cx in CX]; part_posa(S,{'d':.10*g,'s':.03*g}); f1.hide_render=not(.04<t<.46); [setattr(q[0],'hide_render',True) for q in S.pt if q[1]=='s' and q[2]<.95]; S.tappo[0].location.z=-.055-.045*max(0,g)
    return dict(n=T,anim=anim,bordo=(.10,.84,.02,1.0),camp=8)
@ripresa
def vera_copre():
    S=sezione_n(sinistra='straccio'); camera((.1,-7.6,-.55),(.1,0,-1.42),50,22,(0,0,-1.5))
    def anim(f): sez_coppa_n(S,0,(1-sm(fra(f,0,26)))*1.6); livello_n(S,0,LIV,lambda x:.01*math.sin(9*abs(x)-f*.6)*math.exp(-abs(x))*(1-sm(fra(f,26,40))))
    return dict(n=42,anim=anim,bordo=(.22,.78,.16,1.0),camp=8)
