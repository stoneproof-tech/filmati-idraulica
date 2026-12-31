# ---------- sotto il lavello, guardando DENTRO la bacinella ----------
def cam_bac(): return camera((.10,-8.95,-1.05),(-.12,-.45,-5.36),41.5,7,(0,-.2,-5.4))
def anta(S):
    m,_=mat('anta',c=(.60,.57,.52),r=.45); return nm(scatola('anta',(2.84,-5.02,-3.6),(.20,5.06,7.4),m,.02),'mobile')
def rett_acqua(m):
    P=rr(1.0,1.0,.24,10,10); K=np.linspace(1,0.02,16); R_=[np.c_[P*k,np.zeros(len(P))] for k in K]; V,F=anelli(R_,True); o=nm(oggetto('acqua_b',V,F,m),'acqua_bacinella'); return o,np.array(V)
def rett_posa(o,V,h,f,onda,x0=0,y0=0,cen=(0,0,0)):
    P=V.copy(); P[:,0]*=1.672+.085*h; P[:,1]*=1.172+.085*h; r=np.hypot(P[:,0]-x0,P[:,1]-y0); P[:,2]=h+onda*(.045*np.cos(r*11-f*1.15)*np.exp(-r*1.5)+.010*np.sin(P[:,0]*8+f*.8)*np.cos(P[:,1]*7-f*.6)); o.location=cen; o.data.vertices.foreach_set('co',P.ravel().astype(np.float32)); o.data.update()
def getto_dritto(m,nome='getto',n=26,k=16):
    o=tubo([(0,0,-j*.1) for j in range(n)],.05,k,m,nome); nm(o,'acqua'); return o,n,k
def getto_dritto_posa(G,p,z1,r0,f,testa=1,coda=0,dx=0,dy=0,strozza=.42,trem=.10):
    o,n,k=G; o.hide_render=testa-coda<.03 or r0<.006
    if o.hide_render: return
    V=np.empty((n*k,3)); th=np.linspace(0,2*math.pi,k,endpoint=False)
    for j in range(n): t=coda+(testa-coda)*j/(n-1); r=r0*(1-strozza*t**.6)*(1+trem*t*math.sin(f*1.7+t*11)); q=1+.12*t*np.sin(3*th+f*1.9+t*8); V[j*k:(j+1)*k]=np.c_[p[0]+dx*t**.55+.02*t*math.sin(f*1.3+t*6)+r*q*np.cos(th),p[1]+dy*t**.55+r*q*np.sin(th),np.full(k,p[2]+(z1-p[2])*(.35*t+.65*t*t))]
    o.data.vertices.foreach_set('co',V.ravel().astype(np.float32)); o.data.update()
def sotto_con_acqua(bac=None,n=1):
    S=sotto(bac=bac or BAC); acqua_giu(S,n); bpy.data.objects.remove(S.ab); am=acqua(sporca=.86,nome='acqua_b',tinta=(.40,.36,.24)); S.ab,S.abV=rett_acqua(am); anta(S); return S
PIENA=.44
@ripresa
def sotto_bacinella():
    S=sotto(bac=(3.0,-6,-7.26)); anta(S); cam_bac()
    def anim(f): t=sm(fra(f,3,46)); S.bac.location=(mix(.9,BAC[0],t),mix(-5.6,BAC[1],t),BAC[2])
    return dict(n=56,anim=anim,bordo=(.0,1.0,.0,1.0),camp=6)
@ripresa
def via_bacinella():
    S=sotto_con_acqua(); [setattr(q,'hide_render',True) for q in [S.fili[0][0]]+S.gcc]; cam_bac()
    def anim(f): t=sm(fra(f,5,50)); c=(mix(BAC[0],.9,t),mix(BAC[1],-5.6,t),BAC[2]); S.bac.location=c; rett_posa(S.ab,S.abV,PIENA,f,.55*sm(fra(f,4,12)),.6,-.9,(c[0],c[1],c[2]+.05))
    return dict(n=60,anim=anim,bordo=(.0,1.0,.0,1.0),camp=6)
@ripresa
def sotto_svita():
    S=sotto_con_acqua(n=6); cam_bac(); b=S.bic; z0=Q['testa1']+.10; g1=getto_dritto(S.fm); m2=acqua(sporca=.55,nome='getto2',tinta=(.40,.36,.24)); g0=getto_dritto(m2); g2=getto_dritto(m2,'getto_b'); 
    def anim(f):
        t=sm(fra(f,6,60)); g=sm(fra(f,63,75)); s=sm(fra(f,72,86)); ro=sm(fra(f,86,100)); zc=z0-.30*t-.98*g; b.rotation_mode='YXZ'; b.rotation_euler=(0,math.radians(112)*ro,-GIRO*2*math.pi*t); b.location=(-1.22*s,-.42*s,zc-.10*s+.18*ro)
        su=sm(fra(f,40,50))*(1-sm(fra(f,70,78))); liv=.02+PIENA*(.10*sm(fra(f,44,74))+.80*fra(min(126,max(80,f)),80,126)**.85+.10*sm(fra(f,94,110))); casca=sm(fra(f,78,82))*(1-.86*sm(fra(f,104,124))); zl=BAC[2]+.05+liv
        fili_posa(S,su,z0-.30*t-.98*g,zl,f) if s<.02 else [setattr(q,'hide_render',True) for q in [x[0] for x in S.fili]+S.gcc]
        getto_dritto_posa(g0,(0,0,Q['pesca']+.03),zl,.155*casca if f<126 else 0,f,testa=min(1,max(.04,fra(f,78,81.5))),coda=0 if f<125 else sm(fra(f,125,128)))
        vb=sm(fra(f,91,95)); getto_dritto_posa(g2,(b.location.x+.10,b.location.y,b.location.z-.42),zl,.085*vb*(1-.4*sm(fra(f,100,108))),f*1.1,testa=min(1,max(.04,fra(f,91,94.5))),coda=sm(fra(f,105,109)),dx=.22)
        rett_posa(S.ab,S.abV,liv,f,.30+1.5*casca*(1-.5*sm(fra(f,112,136))),0,.15,(BAC[0],BAC[1],BAC[2]+.05)); S.ab.hide_render=f<44
        if casca>.1 and f<126:
            rg=np.random.default_rng(int(f*4)+3)
            for i,o in enumerate(S.gcc): a=rg.uniform(0,6.28); d=rg.uniform(.12,.55); r=rg.uniform(.010,.028)*casca; o.hide_render=False; o.location=(d*math.cos(a),d*math.sin(a),zl+rg.uniform(.0,.34)*(1-d)); o.scale=(r,r,r)
    return dict(n=142,anim=anim,camp=7,lastra=36,mobili=lambda f:[b]+([S.ab] if f>=43 else [])+[x[0] for x in S.fili]+S.gcc+[g0[0],g2[0]],mar=.03,svelti=[(61,69),(72,82)])
@ripresa
def sotto_avvita():
    S=sotto_con_acqua(); [setattr(q,'hide_render',True) for q in [S.fili[0][0]]+S.gcc]; rett_posa(S.ab,S.abV,PIENA,0,.12,0,0,(BAC[0],BAC[1],BAC[2]+.05)); cam_bac(); b=S.bic; z0=Q['testa1']+.10; gu=guarnizione(mat('gomma_n',c=(.02,.02,.02),r=.5)[0]); gu.parent=b; gu.location=(0,0,.02)
    def anim(f): s=1-sm(fra(f,4,26)); g=sm(fra(f,22,40)); t=sm(fra(f,44,94)); b.rotation_euler=(0,0,-GIRO*2*math.pi*(1-t)); b.location=(-1.0*s,-.5*s,z0-.30*(1-t)-.98*(1-g))
    return dict(n=102,anim=anim,camp=8,lastra=36,mobili=[b,gu],mar=.035,svelti=[(3,30)])
def acqua_e(n):
    [o.__setitem__('nome',n) for o in bpy.data.objects if o.get('nome')=='acqua']
def carta_mat(S,p):
    c,n=mat('carta',c=(.92,.92,.90),r=.9); tc=n('ShaderNodeTexCoord'); v=n('ShaderNodeTexVoronoi',{'Vector':tc.outputs['Object'],'Scale':7.0}); bu=n('ShaderNodeBump',{'Height':v.outputs[0],'Strength':.35,'Distance':.04}); n.su('Normal',bu.outputs[0])
    d=n('ShaderNodeVectorMath',{0:tc.outputs['Object'],1:p},operation='DISTANCE'); no=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':5.0,'Detail':3.0}); k=n('ShaderNodeMath',{0:no.outputs[0],1:.16},operation='MULTIPLY'); a=n('ShaderNodeMath',{0:d.outputs['Value'],1:k.outputs[0]},operation='ADD'); S.R=n('ShaderNodeValue'); S.R.outputs[0].default_value=-1; s=n('ShaderNodeMath',{0:S.R.outputs[0],1:a.outputs[0]},operation='SUBTRACT'); q=n('ShaderNodeMapRange',{'Value':s.outputs[0],'From Min':-.02,'From Max':.035,'To Min':0.0,'To Max':1.0})
    mx=n('ShaderNodeMix',{0:q.outputs[0]},data_type='RGBA'); mx.inputs[6].default_value=(.92,.92,.90,1); mx.inputs[7].default_value=(.42,.40,.32,1); n.su('Base Color',mx.outputs[2]); ro=n('ShaderNodeMapRange',{'Value':q.outputs[0],'To Min':.9,'To Max':.22}); n.su('Roughness',ro.outputs[0]); return c
def foglio(m):
    X=np.linspace(-1.35,1.35,40); Y=np.linspace(-1.1,1.1,30); V=[(x,y,.075+.035*math.sin(x*2.2+.5)*math.cos(y*1.7)+.02*math.sin(y*5+x)) for y in Y for x in X]; F=[(j*40+i,j*40+i+1,(j+1)*40+i+1,(j+1)*40+i) for j in range(29) for i in range(39)]; o=nm(oggetto('carta',V,F,m),'carta'); o.rotation_euler=(0,0,.12); o.location=(0,.15,-7.255); return o
def cam_goccia(): return camera((.55,-8.0,-2.9),(.02,.0,-5.72),50,6,(0,0,-6.3))
@ripresa
def goccia():
    S=sotto(); anta(S); acqua_giu(S,1); bpy.data.objects.remove(S.ab); [bpy.data.objects.remove(o) for o in S.gcc]; S.gcc=[]; ci=Matrix.Rotation(-.12,3,'Z')@Vector((0,-.15,0)); c=carta_mat(S,(ci.x,ci.y,.09)); foglio(c); cam_goccia(); m,_=mat('goccia_v',c=(.62,.72,.74),r=.05,tr=.7,ior=1.33,spec=.8); me=bpy.data.meshes.new('gv'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=20,v_segments=14,radius=1); 
    for v in bm.verts:
        if v.co.z>0: v.co.x*=1-.55*v.co.z**1.5; v.co.y*=1-.55*v.co.z**1.5; v.co.z*=1.55
    bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); g=bpy.data.objects.new('goccia',me); bpy.context.scene.collection.objects.link(g); nm(g,'goccia'); zb=Q['testa1']+.10-(Q['testa1']-Q['fondo'])-.02; zc=-7.255+.10; T=26; R_=[-1,.24,.36,.46]; ZC=Q['testa1']+.10
    zs=[bpy.data.objects.new('goccia',me) for _ in range(8)]; [(bpy.context.scene.collection.objects.link(q),nm(q,'goccia')) for q in zs]
    def anim(f):
        fili_posa(S,.40*sm(fra(f,0,6)),ZC,zb-.01,f*.25); o=S.fili[0][0]; k=min(2,int(f//T)); u=f-k*T; cade=17; tocca=21.0
        if u<cade: r=.020+.052*sm(fra(u,2,cade)); g.location=(0,-.05,zb-r*.75); g.scale=(r,r,r); g.hide_render=False
        elif u<tocca: q=(u-cade)/(tocca-cade); g.location=(0,-.05*(1-q),mix(zb-.05,zc,q*q)); g.scale=(.062,.062,.075); g.hide_render=False
        else: g.hide_render=True
        e=sm(fra(u,tocca,T+3)) if u>=tocca else 0; ra=mix(R_[k],R_[k+1],e) if u>=tocca else R_[k]
        if u>=tocca and R_[k]<0: ra=mix(.03,R_[1],e)
        S.R.outputs[0].default_value=ra+.08 if ra>0 else -1
        for i,q in enumerate(zs): a=i*.785+k; t=(u-tocca)/3.2; q.hide_render=not(0<=t<1); q.location=(.34*t*math.cos(a),.34*t*math.sin(a),zc+.02+.30*t*(1-t)*4*.25); q.scale=(.016,.016,.016)
    mac=bpy.data.objects.new('macchia',bpy.data.meshes.new('macchia')); mac.data.from_pydata([(-.62,-.45,0),(.62,-.45,0),(.62,.62,0),(-.62,.62,0)],[],[(0,1,2,3)]); bpy.context.scene.collection.objects.link(mac); mac.location=(0,0,zc); mac.hide_render=True; mac.visible_camera=False
    class M:
        hide_render=False; type='MESH'; matrix_world=Matrix.Translation((0,0,zc)); bound_box=[(-.62,-.5,0),(.62,-.5,0),(.62,.62,0),(-.62,.62,0)]
    return dict(n=T*3+4,anim=anim,camp=10,lastra=40,mobili=lambda f:[S.fili[0][0]]+[g]+zs+([M] if (f%T)>=20 or f<3 else []),mar=.02,svelti=[(int((k*T+16)/PASSO),int((k*T+23)/PASSO)+1) for k in range(3)])
# ---------- in sezione: poca acqua, tanta acqua ----------
def acqua_ferma(S):
    for o in S.tubi: o.hide_render=True
    T,E,t0,t1=Q['tee'],Q['esce'],Q['testa0'],Q['testa1']; A=lambda o:(nm(o,'acqua'),setattr(o.location,'y',.012),o)[2]
    S.ferma=[A(mezzo_tubo('acqua',[(0,E-.10),(0,Q['pesca']+.02)],.166,0,S.acq)),S.tubi[2]]; S.tubi[2].hide_render=False
def cestello_sez(S,cx):
    m,_=mat('taglio_c',c=(.30,.31,.32),r=.4,m=.6); o=mezzo_tornio('cestello',[(.001,-.30),(.20,-.30),(.30,-.27),(.345,-.20),(.365,-.04),(.40,.004),(.445,.012),(.445,.034),(.398,.030),(.345,-.02),(.325,-.18),(.28,-.245),(.20,-.268),(.001,-.268)],S.ino,m,40,cx); p=nm(oggetto('pomello',*tornio([(.001,.20),(.055,.20),(.085,.175),(.085,.13),(.045,.10),(.04,-.02),(.10,-.24),(.10,-.29),(.001,-.29)],28),S.scuro),'cestello'); p.location=(cx,0,0); p.parent=o; nm(o,'cestello'); return o
def cam_prova(): return camera((-1.30,-15.4,-.2),(-1.30,0,-2.72),50,22,(0,0,-3))
def cam_vicina(): return camera((.42,-9.9,-2.1),(.42,0,-3.40),50,22,(0,0,-3))
@ripresa
def sez_filo():
    S=sezione(coppa=False,grasso=False); cam_vicina(); acqua_ferma(S); T=16; m=bpy.data.materials.new('acqua_viva'); n=N(m); n.su('Base Color',(.10,.42,.55,1)); n.su('Roughness',.15); P=[(.30,ZF+.02),(.34,ZF-.42),(.17,ZF-.56),(.138,ZF-.8),(.132,Q['esce']-.12)]; fi=mezzo_tubo('acqua_filo',P,.034,0,m,None,12,.05,.10); nm(fi,'acqua'); fi.location.y=.0; ou=mezzo_tubo('acqua_filo',[(.36,Q['esce']-.135),(2.70,Q['esce']-.175),(6.5,Q['esce']-.245)],.034,0,m,None,12); nm(ou,'acqua'); ou.location.y=.0
    mp,_=mat('part',c=(.95,.97,.97),r=.3); me=bpy.data.meshes.new('pf'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=10,v_segments=6,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(mp); C=curva([Vector((p[0],0,p[1])) for p in P],.05,.10); L=np.concatenate([[0],np.cumsum([(C[i]-C[i-1]).length for i in range(1,len(C))])]); X=[p.x for p in C]; Z=[p.z for p in C]; pp_=[]
    for i in range(20): o=bpy.data.objects.new('goccia',me); bpy.context.scene.collection.objects.link(o); pp_.append(o)
    X2=[.36,2.7,6.5]; Z2=[Q['esce']-.135,Q['esce']-.175,Q['esce']-.245]
    acqua_e('acqua_prova')
    def anim(f):
        t=(f%T)/T
        for i,o in enumerate(pp_):
            o.scale=(.015,.015,.026)
            if i<10: d=(i+t)/10*L[-1]; o.location=(np.interp(d,L,X)+.008*math.sin(i*3),-.036,np.interp(d,L,Z))
            else: d=.36+(i-10+t)/10*6; o.location=(d,-.036,np.interp(d,X2,Z2)); o.scale=(.026,.015,.015)
    return dict(n=T,anim=anim,bordo=(.30,1.0,.18,.98),camp=8)
@ripresa
def sez_piena():
    S=sezione(coppa=False,grasso=False); cam_vicina(); particelle(S,170); T=16; A=lambda o:(nm(o,'acqua'),setattr(o.location,'y',.013),o)[2]; A(mezzo_tubo('acqua',[(.36,Q['esce']-.0),(2.70,Q['esce']-.04),(6.5,Q['esce']-.11)],.166,0,S.acq)); [sez_livello(S,cx,LIV-.30) for cx in CX]

    fr=[freccia('freccia',p,.055,S.mfr,.13,-.16) for p in ([(.02,Q['testa0']+.10),(.40,Q['testa0']+.10)],[(-.02,Q['testa0']+.10),(-.40,Q['testa0']+.10)],[(.30,Q['testa1']+.02),(.62,Q['testa1']+.02)],[(-.30,Q['testa1']+.02),(-.62,Q['testa1']+.02)])]
    acqua_e('acqua_prova')
    def anim(f):
        t=(f%T)/T; k=.05*math.sin(2*math.pi*t); fr[0].location.x=k; fr[1].location.x=-k; fr[2].location.x=k; fr[3].location.x=-k
        for o,kk,s,l in S.pt:
            P,L=S.vl[kk]; giro=L[-1]*.98; passo=giro/ (2 if kk=='d' else 3); q=(s*3.1+t*passo)%giro; q=(int((s*7.7)%(2 if kk=='d' else 3))*passo+(s*1.7%1)*passo+t*passo)%giro; x=np.interp(q,L,P[:,0]); z=np.interp(q,L,P[:,1]); x2=np.interp(min(L[-1],q+.03),L,P[:,0]); z2=np.interp(min(L[-1],q+.03),L,P[:,1]); d=max(1e-6,math.hypot(x2-x,z2-z)); o.hide_render=False; o.location=(x-(z2-z)/d*l,-.02,z+(x2-x)/d*l)
    return dict(n=T,anim=anim,bordo=(.0,1.0,.0,1.0),camp=8)
@ripresa
def sez_prova():
    S=sezione(coppa=False,grasso=False); cam_prova(); acqua_ferma(S); particelle(S,150); T=Q['tee']; A=lambda o:(nm(o,'acqua'),setattr(o.location,'y',.013),o)[2]; C=[cestello_sez(S,cx) for cx in CX]
    v0=A(mezzo_tubo('acqua',[(0,ZF-.552),(0,Q['esce']-.12)],.166,0,S.acq)); v1=A(mezzo_tubo('acqua',[(-3.9,ZF-.552),(-3.9,T+.36)],.166,0,S.acq)); v2=A(mezzo_tubo('acqua',[(-3.9,T+.36),(-3.9,T+.01),(-3.0,T+.005)],.166,0,S.acq,None,16,.05,.34)); u1=A(mezzo_tubo('acqua',[(-3.0,T+.005),(-.168,T-.03)],.166,0,S.acq)); ou=A(mezzo_tubo('acqua',[(.36,Q['esce']-.0),(2.70,Q['esce']-.04),(6.5,Q['esce']-.11)],.166,0,S.acq)); st=ZF-.552
    fr=freccia('freccia',[(-.62,-2.05),(-.62,-3.15)],.13,S.mfr); fr2=freccia('freccia',[(-4.55,-2.0),(-4.55,-2.95)],.13,S.mfr)
    def cala(o,s): o.hide_render=s<.02; o.scale.z=max(.02,s); o.location.z=st*(1-max(.02,s))
    acqua_e('acqua_prova')
    def anim(f):
        up=sm(fra(f,4,20)); [setattr(c,'location',(0,0,mix(ZF+.012,ZF+1.75,up))) for c in C]; a=fra(f,9,12); cala(v0,min(1,max(0,a))); cala(v1,min(1,max(0,a))); b=min(1,max(0,fra(f,12,15))); v2.hide_render=f<12; u1.hide_render=b<.03; u1.scale.x=max(.03,b); u1.location.x=-3.0*(1-max(.03,b)); c_=min(1,max(0,fra(f,12,19))); ou.hide_render=c_<.03; ou.scale.x=max(.03,c_); ou.location.x=.36*(1-max(.03,c_)); [setattr(S.tubi[3+i],'hide_render',a<0) for i in range(2)]
        liv=LIV-.60*max(0,fra(f,10,62)); [sez_livello(S,cx,liv,lambda x:(.02*math.sin(x*7-f*.8)-.05*math.exp(-(x/.3)**2))*sm(fra(f,8,16))) for cx in CX]
        part_posa(S,{'d':max(0,f-10)*.55,'s':max(0,f-10)*.45},True); [setattr(q[0],'hide_render',f<16) for q in S.pt]; vis=16<f; fr.hide_render=not vis; fr2.hide_render=not vis; k=.05*math.sin(f*.5); fr.location.z=k; fr2.location.z=k
    return dict(n=64,anim=anim,bordo=(.0,1.0,.05,.98),camp=8)
# ---------- riempire le due vasche ----------
@ripresa
def riempi():
    B=cucina_piena(liv=-1.95,bolle=False,extra=(getto,)); cam('A'); [nomina(c,'cestello') for c in B.cesti]; e0=B.becco.copy(); ce=Vector((-1.95,2.32,0)); pe=bpy.data.objects.new('perno_b',None); bpy.context.scene.collection.objects.link(pe); pe.location=ce
    for o in bpy.data.objects:
        if o.name.split('.')[0] in('bocca','aeratore'): o.parent=pe; o.matrix_parent_inverse=Matrix.Translation(-ce)
    rg=np.random.default_rng(2); G=2*math.atan2(-.35+2.32,-.75+1.95); G=-(math.pi-G); PR=[4,40]; SE=[56,92]
    def anim(f):
        g=sm(fra(f,43,54)); pe.rotation_euler=(0,0,G*g); q=Matrix.Rotation(G*g,3,'Z')@(e0-ce)+ce; B.becco=q; k=0 if f<48 else 1; a,b=(PR,SE)[k]; su=sm(fra(f,a-2,a+1))*(1-sm(fra(f,b,b+2))); getto_posa.da=a-1
        for i,(cx,v) in enumerate(B.V.items()):
            a2,b2=(PR,SE)[i]; t=min(1,max(0,fra(f,a2+1,b2))); liv=mix(-1.95,LIV,t**.75); qui=(k==i and su>.05); fo=max(.15,min(1,(liv+1.9)/.5)); v.passo(1/FPS,[(q.x-cx,q.y,.13,su*fo*(rg.normal()*34-6))] if qui and f>a2+2 else [(rg.uniform(-.3,.3),rg.uniform(-.3,.3),.3,rg.normal()*.6*fo)]); v.h*=.96 if liv<-1.6 else 1; v.posa(liv)
        getto_posa(B,su,mix(-1.95,LIV,min(1,max(0,fra(f,a+1,b)))**.75) if f>a+2 else -1.86,f)
    bo=[o for o in bpy.data.objects if o.name.split('.')[0] in('bocca','aeratore')]
    def mob(f): k=0 if f<48 else 1; return ([B.g]+B.sp+[B.V[(0,-3.9)[k]].o] if PR[0]-3<f<PR[1]+5 or f>SE[0]-3 else [])+(bo if 42<f<56 else [])
    return dict(n=100,anim=anim,camp=7,lastra=36,mobili=mob,mar=.02)
