
import sys,time,json; sys.path.insert(0,'/home/claude/corso/blender_prova'); from scena import *; from acque import *; from parti import *; import cv2
FPS=12; PASSO=1.25; W,H=1280,720; OUT=QUI+'fot/'; R={}
def ripresa(f): R[f.__name__]=f; return f
sm=lambda t:(lambda u:u*u*(3-2*u))(min(1,max(0,t))); fra=lambda f,a,b:(f-a)/(b-a); mix=lambda a,b,t:a+(b-a)*t
LIV=-.95; NEB=.80; APP_Z=-1.857
class Banco: pass
def cucina_piena(cesti=(True,True),liv=LIV,bolle=True,luci=True,acqua_si=(True,True),neb=NEB,extra=()):
    B=Banco(); B.ino,B.zf,B.scuro,B.tp=lavello(); B.cr=cromo(); B.becco=rubinetto((-.75,.35),B.cr)
    for o in bpy.data.objects:
        if o.name.split('.')[0] in('base','bocca','aeratore','testa','leva'): o['nome']='rubinetto'
    cucina(); oggetti(); luce()
    for o in bpy.data.objects:
        b=o.name.split('.')[0]
        if b in('piano','muro','piastrella','flacone','spugna'): o['nome']={'muro':'piastrelle','piastrella':'piastrelle','flacone':'detersivo'}.get(b,b)
        if b=='tappo': o['nome']='detersivo'
    B.cesti=[None,None]
    for i,cx in enumerate((0,-3.9)):
        if cesti[i]: c=cestello(B.ino,B.scuro); c.location=(cx,0,B.zf); B.cesti[i]=c
    am=acqua(sporca=.04); B.V={}
    if acqua_si[0]: B.V[0]=Vasca(0,am)
    if acqua_si[1]: B.V[-3.9]=Vasca(-3.9,am)
    B.liv=liv; B.S=schiuma(list(B.V),n=130) if bolle and B.V else []; B.am=am
    for f in extra: f(B)
    annebbia(neb); 
    for v in B.V.values(): v.posa(liv)
    galleggia(B.S,B.V,liv); return B
CAM={'A':((-1.3,-8.4,8.0),(-1.9,.05,-.62),40,(-1.9,0,-.9)),'B':((1.25,-5.5,6.1),(0,.02,-.80),50,(0,0,-1.1)),'C':((-2.95,-5.5,6.1),(-3.9,.02,-.85),50,(-3.9,0,-1.1)),'D':((.75,-3.1,2.1),(0,1.9,-.50),50,(0,1.9,-.42))}
def cam(k): p,v,mm,f=CAM[k]; return camera(p,v,mm,4.5,f)
def nomina(o,n):
    for q in [o]+list(o.children_recursive): q['nome']=n
    return o
def getto(B):
    m=acqua(sporca=.42,nome='getto',tinta=(.86,.88,.88)); e=B.becco; o=tubo([(e.x,e.y,e.z-.1-i*.2) for i in range(30)],.055,18,m,'getto'); B.g=o; B.gV=np.array([v.co[:] for v in o.data.vertices]); o['nome']='acqua'
    b,_=mat('schiuma_getto',c=(.95,.95,.95),r=.3,sss=.2); me=bpy.data.meshes.new('b'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=10,v_segments=6,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(b); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); B.sp=[]
    for i in range(46): q=bpy.data.objects.new('schiuma_getto',me); bpy.context.scene.collection.objects.link(q); B.sp.append(q)
def getto_posa(B,su,liv,f):
    o=B.g; e=B.becco; vis=su>.02; o.hide_render=not vis
    for i,q in enumerate(B.sp): q.hide_render=not vis
    if not vis: return
    V=B.gV.copy(); z0=e.z-.12; n=len(V); k=n//30; rg=np.random.default_rng(int(f*4)+9)
    fondo=max(liv-.03,z0-.5*(max(0,f-getto_posa.da)*.9)**2*.8) if getto_posa.da is not None else liv-.03
    for i in range(30):
        t=i/29; z=mix(z0,fondo,t); r=.076*(1-.30*t)*(.75+.25*su); w=.006*t; a=V[i*k:(i+1)*k]; th=np.linspace(0,2*math.pi,k,endpoint=False); rr_=r*(1+.10*np.sin(3*th+f*2.1+z*9)*t+.05*rg.normal(size=k)*t); V[i*k:(i+1)*k]=np.c_[e.x+w*math.sin(f*1.7+z*5)+rr_*np.cos(th),e.y+rr_*np.sin(th),np.full(k,z)]
    o.data.vertices.foreach_set('co',V.ravel().astype(np.float32)); o.data.update()
    for i,q in enumerate(B.sp): a=rg.uniform(0,6.28); d=abs(rg.normal())*.13+.03; s=rg.uniform(.006,.020); q.location=(e.x+d*math.cos(a),e.y+d*math.sin(a),liv+.004+max(0,rg.normal()*.02)); q.scale=(s,s,s*.8)
getto_posa.da=None
@ripresa
def sale():
    B=cucina_piena(liv=-1.72,extra=(getto,)); cam('A'); getto_posa.da=4; e=B.becco; rg=np.random.default_rng(2)
    def anim(f):
        su=sm(fra(f,3,7))*(1-sm(fra(f,64,68))); liv=mix(-1.72,LIV,min(1,max(0,fra(f,8,66)))); 
        for cx,v in B.V.items(): v.passo(1/FPS,[(e.x,e.y,.13,su*(rg.normal()*34-6))] if cx==0 and f>5 else [(rg.uniform(-.3,.3),rg.uniform(-.3,.3),.3,su*rg.normal()*3)]); v.posa(liv)
        galleggia(B.S,B.V,liv); getto_posa(B,su,liv,f)
    return dict(n=92,anim=anim,bordo=(.10,.88,.25,1.0),camp=6)
@ripresa
def cesto():
    B=cucina_piena(); camera((1.55,-5.7,6.2),(.55,.0,-.75),46,4.5,(0,0,-1.0)); c=nomina(B.cesti[0],'cestello'); v=B.V[0]
    def anim(f):
        t=sm(fra(f,6,30)); z=mix(B.zf,.85,t); s=sm(fra(f,26,52)); x=mix(0,2.86,s); y=mix(0,-.35,s); z=z+.30*math.sin(math.pi*s) if s<=.5 else mix(1.15,.31,sm((s-.5)*2)); c.location=(x,y,z); c.rotation_euler=(0,.10*math.sin(math.pi*t)*(1-s),.4*s)
        F=[]
        if 6<f<34 and B.zf<z<LIV+.35: F=[(0,0,.42,9*math.cos(f*.9))]
        v.passo(1/FPS,F); v.posa(LIV); galleggia(B.S,B.V,LIV)
    return dict(n=62,anim=anim,bordo=(.10,.985,.10,1.0),camp=6)
def panno_ogg(colore='#2f79b8'):
    D=np.load(QUI+'panno.npz'); P=D['P']; n=int(D['n']); Q_=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]; m=tela(colore,34); N(m).su('Roughness',.55); t=oggetto('panno',P[0],Q_,m); s=t.modifiers.new('s','SOLIDIFY'); s.thickness=.024; u=t.modifiers.new('u','SUBSURF'); u.levels=1; u.render_levels=1; uv=t.data.uv_layers.new(name='UV'); g=np.linspace(0,1,n)
    for l in t.data.loops: i=l.vertex_index; uv.data[l.index].uv=(g[i%n],g[i//n])
    t['nome']='straccio'; return t,P,float(D['zf'])
def forma(t,P,k):
    k=min(len(P)-1,max(0,k)); a=int(k); b=min(a+1,len(P)-1); t.data.vertices.foreach_set('co',(P[a]*(1-(k-a))+P[b]*(k-a)).ravel().astype(np.float32)); t.data.update()
@ripresa
def straccio():
    def ex(B): B.t,B.P,B.z0=panno_ogg()
    B=cucina_piena(extra=(ex,)); cam('C'); v=B.V[-3.9]; B.cesti[1].location=(-3.9,0,-50); t=B.t
    def anim(f):
        k=fra(f,14,72)*59; su=(1-sm(fra(f,0,20)))*2.6; forma(t,B.P,k); t.location=(-3.9,0,su+(B.zf-B.z0)); F=[]
        if 12<f<60: F=[(math.sin(f)*.3,math.cos(f*.7)*.3,.45,7*math.sin(f*.8))]
        v.passo(1/FPS,F); v.posa(LIV); galleggia(B.S,B.V,LIV)
    return dict(n=84,anim=anim,bordo=(.12,.87,.05,1.0),camp=7,fine=1)
@ripresa
def troppo():
    def ex(B): r,P,z0=panno_ogg('#c8452f'); r['nome']='straccio2'; B.rosso=r; posa_rosso(B,0,0)
    B=cucina_piena(extra=(ex,),cesti=(False,True)); cam('D'); v=B.V[0]
    def anim(f): posa_rosso(B,sm(fra(f,14,56)),sm(fra(f,2,40))); v.passo(1/FPS,[]); v.posa(LIV); galleggia(B.S,B.V,LIV)
    return dict(n=68,anim=anim,bordo=(.06,.90,.0,1.0),camp=7,fine=1)
def stracci_messi(B):
    t,P,z0=panno_ogg(); forma(t,P,59); t.location=(-3.9,0,B.zf-z0); B.cesti[1] and [setattr(q,'hide_render',True) for q in [B.cesti[1]]+list(B.cesti[1].children)]; B.blu=t; t.name='blu'; r,P,z0=panno_ogg('#c8452f'); r['nome']='straccio2'; r.name='rosso'; B.rosso=r; posa_rosso(B,1,1)
def posa_rosso(B,k,a):
    D=np.load(QUI+'panno.npz'); P=D['P']; f=mix(10,33,k); i=int(f); q=P[i]*(1-(f-i))+P[min(59,i+1)]*(f-i); q=q-np.array([0,0,float(D['zf'])]); q[:,2]=q[:,2]*mix(1,.72,k); B.rosso.data.vertices.foreach_set('co',q.ravel().astype(np.float32)); B.rosso.data.update(); s=.50; x,y,z=B.tp[1]; d=(1-a)*2.3; B.rosso.scale=(s,s,s); B.rosso.rotation_euler=(math.pi/2+.04,.30,0); B.rosso.location=(x+.02,y-d-.030,z+.01+d*.42)
def con_ventosa(B):
    c,h=ventosa(); B.p=bpy.data.objects.new('perno',None); bpy.context.scene.collection.objects.link(B.p); c.parent=B.p; h.parent=B.p; c['nome']='ventosa'; h['nome']='ventosa'; B.c=c; B.h=h
def schiaccia(B,g):
    k=B.c.data.shape_keys.key_blocks; k['giu'].value=max(0,g); k['su'].value=max(0,-g)*1.0; B.h.location=(0,0,-.343*max(0,g)+.066*max(0,-g))
def bolle_aria(B,n=30,seme=5):
    m,_=mat('bolla_aria',c=(.97,.98,1.0),r=.04,tr=.55,ior=1.25,spec=.8); me=bpy.data.meshes.new('ba'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=16,v_segments=10,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); rg=np.random.default_rng(seme); B.ba=[]
    for i in range(n): o=bpy.data.objects.new('bolla_aria',me); bpy.context.scene.collection.objects.link(o); o.hide_render=True; B.ba.append((o,rg.uniform(0,1),rg.uniform(-.38,.38),rg.uniform(-.38,.38),rg.uniform(.030,.085)))
@ripresa
def entra():
    B=cucina_piena(cesti=(False,True),extra=(con_ventosa,bolle_aria,stracci_messi)); cam('B'); v=B.V[0]; p=B.p
    def anim(f):
        a=sm(fra(f,2,40)); r=sm(fra(f,58,82)); inc=math.radians(27)*(1-r); x=mix(1.5,.34,a)*(1-r); y=mix(-.6,-.10,a)*(1-r); z=mix(2.6,B.zf+.14,a); z=mix(z,APP_Z,r); p.location=(x,y,z); p.rotation_euler=(0,inc,0); schiaccia(B,0); F=[]
        if 24<f<46: F=[(x,y,.42,16*math.sin(f*1.1))]
        if 44<=f<66: F=[(x-.35+.1*math.sin(f*2),y+.1*math.cos(f*3),.10,30*math.sin(f*2.3))]
        v.passo(1/FPS,F); v.posa(LIV); galleggia(B.S,B.V,LIV)
        for o,t0,dx,dy,s in B.ba:
            g=f-(40+t0*24); o.hide_render=not(0<=g<13)
            if 0<=g<13: z=min(LIV+s*.3,B.zf+.45+g*.16); o.location=(-.30+dx*.7,dy,z); o.scale=(s,s,s*(.75 if z<LIV else .6))
    return dict(n=92,anim=anim,bordo=(.14,.93,.10,1.0),camp=7)
def ciclo(f,T,giu=.42):
    t=(f%T)/T; return sm(t/giu) if t<giu else 1-sm((t-giu-.06)/(.34)) if t>giu+.06 else 1
@ripresa
def colpo():
    B=cucina_piena(cesti=(False,True),extra=(con_ventosa,stracci_messi)); cam('B'); v=B.V[0]; B.p.location=(0,0,APP_Z); st=[0]
    def anim(f):
        g=sm(fra(f,6,30))-sm(fra(f,44,56)); g-=.9*math.exp(-((f-60)/5)**2); dg=g-st[0]; st[0]=g; schiaccia(B,g); v.passo(1/FPS,[(0,0,.30,-dg*150),(0,0,.75,dg*40)]); v.posa(LIV); galleggia(B.S,B.V,LIV)
    return dict(n=76,anim=anim,bordo=(.20,.86,.10,1.0),camp=7)
@ripresa
def colpi():
    B=cucina_piena(cesti=(False,True),extra=(con_ventosa,stracci_messi)); cam('B'); v=B.V[0]; B.p.location=(0,0,APP_Z); T=15; g0=[ciclo(-PASSO,T)]
    def passo(f): g=ciclo(f,T)*1.3-.3; dg=g-g0[0]; g0[0]=g; schiaccia(B,g); v.passo(1/FPS,[(0,0,.30,-dg*120),(0,0,.75,dg*30)]); v.posa(LIV); galleggia(B.S,B.V,LIV)
    for i in range(12*7): passo(i*PASSO)
    return dict(n=T*2,anim=passo,bordo=(.20,.86,.10,1.0),camp=7)
@ripresa
def via():
    B=cucina_piena(cesti=(False,True),extra=(con_ventosa,stracci_messi)); cam('B'); v=B.V[0]; p=B.p
    def anim(f):
        u=max(0,f-6); z=APP_Z+min(5.2,.012*u**2.1); p.location=(.02*u,0,z); schiaccia(B,-.9*sm(fra(f,2,7))*(1-sm(fra(f,8,12)))); F=[]
        if 6<f<20: F=[(0,0,.5,26*math.cos(f*1.3))]
        t=min(1,max(0,fra(f,14,104))); liv=mix(LIV,-1.95,t**.9); v.passo(1/FPS,F); pr=.62*sm(fra(f,20,46)); v.posa(liv,v.mulinello(pr,.25,f*.75,.060*sm(fra(f,20,40)))); v.h*=.985
        for i,(o,cx,x,y) in enumerate(B.S):
            if cx!=0: continue
            r=math.hypot(x,y); a=math.atan2(y,x)+.018*max(0,f-20)/(r+.25)**1.3; q=max(.0,r*(1-.75*sm(fra(f,20,104)))); X,Y=q*math.cos(a),q*math.sin(a); fondo=max(liv,-1.80-.06*(1-min(1,q/1.5))); w=float(v.mulinello(pr,.25,f*.6,0)[min(v.ny-1,max(0,int((Y+2.02)/(4.04)*v.ny))),min(v.nx-1,max(0,int((X+1.7)/3.4*v.nx)))]) if liv>-1.8 else 0; o.location=(X,Y,fondo+w+o.scale[2]*.25); o.hide_render=q<.26 or f>90
    return dict(n=112,anim=anim,bordo=(.13,.86,.05,1.0),camp=7)
@ripresa
def svuota():
    B=cucina_piena(cesti=(False,False)); cam('A')
    def anim(f):
        for k,(cx,v) in enumerate(B.V.items()):
            t=min(1,max(0,fra(f,4,92+k*4))); liv=mix(LIV,-1.95,t**.9); v.passo(1/FPS,[]); v.posa(liv,v.mulinello(.6*sm(fra(f,6,30)),.25,f*.75+k*2,.060*sm(fra(f,6,26))))
            for o,c2,x,y in B.S:
                if c2!=cx: continue
                r=math.hypot(x,y); a=math.atan2(y,x)+.018*max(0,f-6)/(r+.25)**1.3; q=r*(1-.75*sm(fra(f,6,94))); o.location=(cx+q*math.cos(a),q*math.sin(a),max(liv,-1.80-.06*(1-min(1,q/1.5)))-(.3 if q<.3 else 0)+o.scale[2]*.25); o.hide_render=q<.28 or f>86
    return dict(n=100,anim=anim,bordo=(.10,.88,.25,.84),camp=6)
exec(open(QUI+'altre.py').read()); exec(open(QUI+'nuove.py').read()); exec(open(QUI+'nuove2.py').read())
def motore_clip(w,h,c): motore(w,h,c,.05); C=bpy.context.scene.cycles; C.adaptive_min_samples=4; C.max_bounces=6; C.diffuse_bounces=1; C.glossy_bounces=3; C.transmission_bounces=5; C.denoising_quality='BALANCED'; C.denoising_prefilter='ACCURATE'; bpy.context.scene.render.image_settings.compression=5
def rifondi(D,lastra,z,n,k=14):
    x0,x1,y0,y1=z; L=cv2.imread(lastra); m=np.zeros((H,W),np.float32); m[y0:y1,x0:x1]=1; p=k+12; e=np.zeros((H+2*p,W+2*p),np.float32); e[p:-p,p:-p]=m
    if x0<=0: e[p+y0:p+y1,:p]=1
    if x1>=W: e[p+y0:p+y1,-p:]=1
    if y0<=0: e[:p,p+x0:p+x1]=1
    if y1>=H: e[-p:,p+x0:p+x1]=1
    e=cv2.erode(e,np.ones((2*p-3,2*p-3),np.uint8)); e=cv2.blur(e,(k,k))[p:-p,p:-p,None]
    for f in range(n): q=D+f'{f:04d}.jpg'; I=cv2.imread(q); cv2.imwrite(q,np.clip(I*e+L*(1-e)+.5,0,255).astype(np.uint8),[1,95])
    open(D+'rifatti','w').write('1')
if __name__=='__main__':
    nome=sys.argv[1]; prova=len(sys.argv)>2 and sys.argv[2]=='prova'; S=None; pulisci(); S=bpy.context.scene; d=R[nome](); n=math.ceil(d['n']/PASSO); S=bpy.context.scene
    if prova:
        motore_clip(640,360,6); fs=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else [0,n//3,2*n//3,n-1]; I=[]; t=time.time()
        for f in range(max(fs)+1):
            d['anim'](f*PASSO)
            if f in fs: S.render.filepath=TMP+'pr.png'; bpy.ops.render.render(write_still=True); q=cv2.imread(TMP+'pr.png'); b=d['bordo']; cv2.rectangle(q,(int(b[0]*640),int((1-b[3])*360)),(int(b[1]*640)-1,int((1-b[2])*360)-1),(0,0,255),1); cv2.putText(q,f'{nome} {f}',(6,16),0,.5,(0,255,255),1); I.append(q)
        while len(I)%2: I.append(I[-1]*0)
        cv2.imwrite(TMP+f'prova_{nome}.jpg',np.vstack([np.hstack(I[i:i+2]) for i in range(0,len(I),2)]),[1,90]); print(nome,'prova',round(time.time()-t,1),'s'); sys.exit()
    D=OUT+nome+'/'; os.makedirs(D,exist_ok=True); b=d['bordo']; x0,x1,y0,y1=round(b[0]*W),round(b[1]*W),round((1-b[3])*H),round((1-b[2])*H); motore_clip(W,H,d['camp']); C=S.cycles; ids=sorted({o['nome'] for o in bpy.data.objects if 'nome' in o}); json.dump({'nomi':ids,'n':n},open(D+'nomi.json','w')); t0=time.time()
    no=lambda o:o.name.split('.')[0] in('acqua','schiuma','schiuma_getto','bolla_aria','goccia') 
    mid=bpy.data.materials.new('id'); q=N(mid); q.n.remove(q.b); oi=q('ShaderNodeObjectInfo'); em=q('ShaderNodeEmission',{'Color':oi.outputs['Color']}); q.t.links.new(em.outputs[0],q.o.inputs[0])
    for o in bpy.data.objects: v=(ids.index(o['nome'])+1)*8/255 if 'nome' in o else 0; o.color=(v,v,v,1)
    def maschera(f):
        r=S.render; vl=bpy.context.view_layer; vecchi=[(o,o.hide_render) for o in bpy.data.objects if no(o)]; [setattr(o,'hide_render',True) for o,_ in vecchi]; st=(r.resolution_x,r.resolution_y,r.use_border,C.samples,C.use_denoising,S.view_settings.view_transform,S.view_settings.look,C.pixel_filter_type,C.filter_width,S.camera.data.dof.use_dof)
        r.resolution_x,r.resolution_y=320,180; r.use_border=False; C.samples=1; C.use_denoising=False; S.view_settings.look='None'; S.view_settings.view_transform='Raw'; C.pixel_filter_type='BOX'; C.filter_width=.01; S.camera.data.dof.use_dof=False; vl.material_override=mid; r.filepath=D+f'm{f:04d}.png'; bpy.ops.render.render(write_still=True); vl.material_override=None
        r.resolution_x,r.resolution_y,r.use_border,C.samples,C.use_denoising,S.view_settings.view_transform,S.view_settings.look,C.pixel_filter_type,C.filter_width,S.camera.data.dof.use_dof=st; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; [setattr(o,'hide_render',h) for o,h in vecchi]
    pia=None; ftr=np.ones((y1-y0,x1-x0),np.float32); k=14
    for i in range(k):
        a=(i+1)/(k+1)
        if x0>0: ftr[:,i]=np.minimum(ftr[:,i],a)
        if x1<W: ftr[:,-1-i]=np.minimum(ftr[:,-1-i],a)
        if y0>0: ftr[i]=np.minimum(ftr[i],a)
        if y1<H: ftr[-1-i]=np.minimum(ftr[-1-i],a)
    for f in range(n):
        d['anim'](f*PASSO); q=D+f'{f:04d}.jpg'
        if f==0:
            S.render.resolution_x,S.render.resolution_y=W,H; C.samples=d.get('lastra',14); C.adaptive_threshold=.02; S.render.use_border=False; S.render.filepath=D+'lastra.png'
            if not os.path.exists(D+'lastra.png') and not d.get('fine'): bpy.ops.render.render(write_still=True)
            pia=cv2.imread(D+'lastra.png') if not d.get('fine') else np.zeros((H,W,3),np.uint8); C.samples=d['camp']; C.adaptive_threshold=.05; print(nome,'lastra',round(time.time()-t0,1),'s',flush=True); t0=time.time()
        if f%6==0 and not os.path.exists(D+f'm{f:04d}.png'): maschera(f)
        if os.path.exists(q): continue
        S.render.resolution_x,S.render.resolution_y=960,540; S.render.use_border=True; S.render.use_crop_to_border=True; S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y=x0/W,x1/W,1-y1/H,1-y0/H; S.render.filepath=D+'pezzo.png'; bpy.ops.render.render(write_still=True); z=cv2.imread(D+'pezzo.png'); z=cv2.resize(z,(x1-x0,y1-y0),interpolation=cv2.INTER_LANCZOS4); z=cv2.addWeighted(z,1.45,cv2.GaussianBlur(z,(0,0),1.2),-.45,0); o=pia.copy(); g=ftr[:,:,None]; o[y0:y1,x0:x1]=np.clip(z*g+o[y0:y1,x0:x1]*(1-g)+.5,0,255).astype(np.uint8); cv2.imwrite(D+'tmp.jpg',o,[1,95]); os.replace(D+'tmp.jpg',q)
        if f%10==9: print(nome,f+1,'/',n,round((time.time()-t0)/(f+1),1),'s a fotogramma',flush=True)
    if d.get('fine') and not os.path.exists(D+'rifatti'):
        if not os.path.exists(D+'lastra2.png'): S.render.resolution_x,S.render.resolution_y=W,H; C.samples=d.get('lastra',14); C.adaptive_threshold=.02; S.render.use_border=False; S.render.filepath=D+'lastra2.png'; bpy.ops.render.render(write_still=True)
        rifondi(D,D+'lastra2.png',(x0,x1,y0,y1),n)
    open(D+'fatto','w').write(str(round(time.time()-t0)))
