# LA VENTOSA CON LE MANI NUOVE, tutta di seguito, dagli occhi di chi lavora (mani/mh/gesti04.py, corpo04.py, straccio4.py). 24 fotogrammi al secondo.
# CHE=T|C|D SOLI=0,40,90 NOME=… CAMPI=48 RIS=1280x720 VERO=1 CONSEGNATA=1 python3 giri.py E04 esegui /home/claude/corso/lezioni/E04/ventosa04.py      T: i due cestelli tolti con l'acqua ferma; C: stracci, ventosa, colpi, via; D: la prova con l'acqua
exec(compile(open('/home/claude/corso/lezioni/E04/mani_mh.py').read(),'mani_mh.py','exec'),globals()); exec(compile(open('/home/claude/corso/lezioni/E13/mani13.py').read(),'mani13.py','exec'),globals())
CHE_=os.environ.get('CHE','C')
if CHE_=='T':                                              # gli stessi gesti approvati, ma l'acqua non scende: lo scarico è tappato
    _s=open('/home/claude/corso/lezioni/E04/mani_mh.py').read(); _s=_s[_s.index('def e04_tappi():'):]; _s=_s[:_s.index("fuori_no=('mano','cestello','acqua'))")+len("fuori_no=('mano','cestello','acqua'))")]
    for a,b in (("a=15.*(TP.T['tira']+.50+TP.RIT[lato]); scola(B,cx,v,f,a,a+92,j*2)","v.posa(-.95); galleggia(B.S,B.V,-.95)"),("liv=-.95-(0 if t<TP.T['tira']+.5 else (t-TP.T['tira']-.5)/6.1)","liv=-.95"),('def e04_tappi():','def ven04():'),("raise SystemExit('il filmato va avanti, non indietro')","st['k']=-1; [(v.h.fill(0),v.v.fill(0)) for v in B.V.values()]")): assert a in _s,a; _s=_s.replace(a,b)
    _s=_s[:_s.index('    return dict(n=N,anim=anim')]+'    return dict(n=N,anim=anim,camp=8)\n'
    exec(compile(_s,'tappi_fermi','exec'),globals()); R['ven04']=ven04; NFV=254
else:
    import gesti04 as G4; from lavello4 import acc_d
    from gesti13 import ang_ as _ang13
    class Tratti4:                                         # le maniche calcolate a tratti; dove il braccio sta fermo a lungo si passa piano dall'ultima forma di un tratto alla prima del tratto dopo
        def __init__(s,lato): import glob; s.f=sorted(glob.glob(f'/home/claude/corso/lezioni/E04/manica04{"D" if CHE_=="D" else ""}_{lato}_*.npz')); s.k=[int(x[-8:-4]) for x in s.f]; s.c={}; s.N=[int(np.load(f)['nf']) for f in s.f]
        def _v(s,j,k):
            if j not in s.c: Z=np.load(s.f[j]); [s.c.pop(q) for q in list(s.c)[:-1]]; s.c[j]=(np.cumsum(Z['I'].astype(np.int64),axis=0)%65536).astype(np.uint16),{q:Z[q] for q in ('mi','ma','F','rip','n','nt')}
            I,Z=s.c[j]; return I[min(len(I)-1,max(0,k-s.k[j]))]/65535.*(Z['ma']-Z['mi'])+Z['mi'],Z
        def dai(s,k,W):
            if not s.f: return None
            L=[j for j,a in enumerate(s.k) if a<=k]; j=L[-1] if L else 0; V,Z=s._v(j,k); a=s.k[j]; b=s.k[j-1]+s.N[j-1] if j else a
            if b>a: e=min(1.,max(0.,(k-a-10)/max(1.,b-a-11))); e=e*e*(3-2*e); V=V*e+s._v(j-1,k)[0]*(1-e)
            elif j+1<len(s.k) and os.environ.get('LENTO','1')=='1' and s.k[j]+s.N[j]<=k and s.k[j+1]-k<60 and s.k[j+1]-k>0 and s.k[j+1]-s.k[j]-s.N[j]<560: e=1-(s.k[j+1]-k)/60.; e=e*e*(3-2*e); V=V*(1-e)+s._v(j+1,s.k[j+1])[0]*e
            return V+np.asarray(W),Z['F'],Z['rip'],int(Z['n']),int(Z['nt'])
    POSE4=np.load(f'/home/claude/corso/mani/mh/pose04_{CHE_}.npz'); NFV=876 if CHE_=='C' else 284; kD=lambda k: k if k<120 else max(120,k-48)      # nella prova l'acqua corre due secondi in più: le mani aspettano; Kb4=np.array([[1.,0,0],[0,0,-1],[0,1,0]])
    def straccio_ogg(nome,f1,f2,col,UV=16):
        A_=[np.load(f'/home/claude/corso/mani/mh/straccio4_{f}.npz') for f in (f1,f2)]; n=int(A_[0]['n']); F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]; m=tela(col,34); N(m).su('Roughness',.50); o=oggetto(nome,np.zeros((n*n,3)),F,m); o['nome']=nome; [setattr(p,'use_smooth',True) for p in o.data.polygons]; uv=o.data.uv_layers.new(name='UV'); g=np.linspace(0,1,n)
        for l in o.data.loops: i=l.vertex_index; uv.data[l.index].uv=(g[i%n],g[i//n])
        q=o.modifiers.new('l','SMOOTH'); q.factor=.5; q.iterations=4; s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.026; s.offset=0; u=o.modifiers.new('u','SUBSURF'); u.levels=u.render_levels=2; K=[a['k'] for a in A_]; FF=[a['F'] for a in A_]; sx=-1. if nome=='straccio' else 1.
        def posa(k):                                       # k: il fotogramma. Fra i due tratti lo straccio sta fermo dov'è
            if k<K[0][0] or k>K[1][-1]: o.hide_render=True; return
            o.hide_render=False; P=FF[0][min(k-K[0][0],len(FF[0])-1)] if k<K[1][0] else FF[1][k-K[1][0]]; P=P*np.array([sx,1,1]); o.data.vertices.foreach_set('co',(np.c_[P[:,0],-P[:,2],P[:,1]]*.1).astype(np.float32).ravel()); o.data.update()
        return o,posa
    def ven04():
        B=cucina_piena(extra=(bolle_aria,getto)); cam('A'); [nomina(c,'cestello') for c in B.cesti]; T=G4.TC
        for j,c in enumerate(B.cesti):                     # i cestelli, appoggiati davanti sul piano, dove le mani li hanno lasciati
            lato=('right','left')[j]; sp=np.diag([-1.,1,1]) if j else np.eye(3); K_,p=TP.tappo(lato,TP.T['fine']); R_=Kb4@(sp@K_@sp)@Kb4.T; p0=np.array([(sp@p)[0],-p[2],p[1]])*.1; M4=np.eye(4); M4[:3,:3]=R_; M4[:3,3]=p0-R_@np.array([0,0,.20]); c.matrix_world=Matrix(M4.tolist())
        # la ventosa: la coppa di gomma dalla foto vera; il manico da 50 centimetri
        L0=MV['L']; MV['L']=4.56; con_ventosa_n(B); MV['L']=L0; zb=MV['zb']*11.
        for o in (B.c,B.h): o.parent=None; o.matrix_world=Matrix.Identity(4); em=bpy.data.objects.new('guida_'+o.name,None); bpy.context.scene.collection.objects.link(em); o.parent=em; o['em']=em.name
        def metti_ventosa(t):
            K,b,dz,Kc,g=G4.asta(t); via=t<T['v_ent']-.05 or t>T['v_fuori']+.05; B.c.hide_render=B.h.hide_render=via; schiaccia_n(B,g); B.h.location=(0,0,0); S_=Kb4@Kc@Kb4.T; D_=Kb4@K@Kb4.T; pb=Kb4@b*.1; z_=np.array([0,0,1.]); zc=zb*(1-.55*max(0,g)+.12*max(0,-g)); SH=S_+np.outer((D_-S_)@z_,z_); M4=np.eye(4); M4[:3,:3]=SH*1.1; M4[:3,3]=pb; B.c.matrix_parent_inverse=Matrix(M4.tolist()); M5=np.eye(4); M5[:3,:3]=D_*1.1; M5[:3,3]=pb+D_@np.array([0,0,dz*.1]); B.h.matrix_parent_inverse=Matrix(M5.tolist()); return b,g
        st1,posa1=straccio_ogg('straccio','g1','g2','#3a7fae'); st2,posa2=straccio_ogg('straccio2','p1','p2','#c0503c')
        PO=POSE4; NT=len(PO['t']); H=[ManoPezzo('right'),ManoPezzo('left')]; ST=[Tratti4('right'),Tratti4('left')]; st=dict(k=-1); rg=np.random.default_rng(3); AN=[]
        LE=[o for o in bpy.data.objects if o.name.split('.')[0]=='leva']; LL=[o.matrix_world.copy() for o in LE]; CL=Matrix.Translation((-1.57,2.28,1.33)); getto_posa.da=(G4.TD['apre']+.22)*15.
        for o in [B.g]+list(B.sp): o.hide_render=True
        def rubinetto_(k):                                 # la leva, il getto, e l'acqua che corre nello scarico senza fermarsi
            t=kD(k)/24.; A_=CL@Matrix.Rotation(math.radians(G4.levaD(t)),4,'Y')@CL.inverted(); [setattr(o,'matrix_world',A_@m) for o,m in zip(LE,LL)]; on=G4.s5(G4.levaD(t)/G4.APE*1.1); ve=G4.s5((t-G4.TD['apre']-.45)/.7)*(1-G4.s5((t-G4.TD['chiu']-.35)/1.6)); return on,ve
        def mano(h,k):
            if k>=NT or PO['fuori'][h][k]: H[h].togli(); return
            t=k/24.; q=dict(R=PO['R'][h][k],W=PO['W'][h][k],p=_ang13(PO['v'][h][k],PO['po'][h][k]),E=PO['E'][h][k],Sp=PO['Sp'][h][k]); f=None
            if CHE_=='D':
                a_=(G4.RUS_[1]-G4.RUS_[0]) if h else (G4.RUB_[1]-G4.RUB_[0]); a_=G4.RZ(G4.levaD(t)*(1 if h else -1))@a_; f=PG.cilindro(.55,0.,10.1,tuple(a_),tuple(G4.RUS_[0] if h else G4.RUB_[0]))
            elif h==0 and T['v_ent']-.1<t<T['v_fuori']+.1: K,b,dz,_,_=G4.asta(t); ax=K@np.array([0,1.,0]); f=PG.cilindro(1.27,5.,50.,tuple(ax),tuple(b+ax*dz))
            m=False if os.environ.get('SENZA_MANICA') else ST[h].dai(k,q['W']); H[h].metti(q,f,m)
            if os.environ.get('MISURE'): print('MANO',k,('destra','sinistra')[h],H[h].mis if f else '',flush=True)
        def acqua_(k):
            t=k/24.; f=15.*t; v0,v1=B.V[0],B.V[-3.9]; F0=[]; F1=[]; t1=t-1/24
            if CHE_=='D':
                on,ve=rubinetto_(k); x0=B.becco.x; v0.passo(1/24,[(x0,B.becco.y,.16,-5.*ve*on*math.cos(f*1.7)),(x0+.08,B.becco.y-.05,.10,3.*ve*on*math.sin(f*2.9))]); v0.posa(-1.862+.030*ve,v0.mulinello(.05*ve,.24,f*.75,.012*ve)); return
            for h,FO in ((1,F1),(0,F0)):                   # una mano che passa attraverso l'acqua
                if k<NT and k>0 and not PO['fuori'][h][k] and not PO['fuori'][h][k-1]:
                    y=PO['W'][h][k][1]-7.; vy=(PO['W'][h][k][1]-PO['W'][h][k-1][1])*24
                    if h==1 and -16<y<-3: FO.append((0.,-.1,.55,.42*vy*math.cos(f*.9)))
            b,i,l,ic,lc,g,dz=G4.ventosa(t); b1,*_r=G4.ventosa(t1); g1=_r[4]; dg=(g-g1)*24; vy=(b[1]-b1[1])*24
            if T['v_ent']<t<T['v_fuori'] and b[1]<-4.: F0.append((b[0]*.1,-b[2]*.1,.50,.30*vy*math.cos(f*.8))) if abs(vy)>2 else None; F0.append((b[0]*.1,-b[2]*.1,.58,2.6*dg)) if abs(dg)>.2 else None
            for o,kn,x,y,r in AN:                          # le bolle che scoppiano in superficie
                if kn==k: F0.append((x,y,.07,-7.))
            v0.passo(1/24,F0); v1.passo(1/24,F1); a=15.*T['sca0']
            if f>=a: scola(B,0,v0,f,a,a+84,0)
            else: v0.posa(LIV)
            a=15.*(T['l_su0']+.55)
            if f>=a: scola(B,-3.9,v1,f,a,a+84,2)
            else: v1.posa(LIV)
            fer=[q for q in B.S if (q[1]==0 and f<15.*T['sca0']) or (q[1]!=0 and f<a)]; galleggia(fer,B.V,LIV); z_=min(1,max(0,(t-T['v_acq'])/.8)) if t<T['via1'] else 0
            for o,c2,x,y in B.S:                            # la schiuma non passa dentro il manico e dentro la mano
                if c2==0 and z_>0 and f<15.*T['sca0']: d=math.hypot(x-b[0]*.1,y+b[2]*.1); o.hide_render=bool(d<.20)
        # le bolle d'aria quando la ventosa entra inclinata
        for j,(o,a_,dx,dy,s) in enumerate(B.ba): t0=T['v_toc']-.55+a_*1.25; an=rg.uniform(-1.2,1.2); AN.append((o,int(round((t0+.30)*24)),-.55*math.cos(an)-.05,.55*math.sin(an),s*rg.uniform(.5,1.)))
        T0=[q[1]/24.-.30 for q in AN]
        def bolle(t):
            for (o,kn,x,y,s),t0 in zip(AN,T0):
                u=(t-t0)/.30; o.hide_render=not(0<=u<1.35); z=-1.45+(LIV+1.45)*min(1,u); o.location=(x+.05*math.sin(u*9+x*20),y+.04*math.cos(u*8),z+(.3*s if u>1 else 0)); o.scale=(s,s,s*(.8 if u<1 else .55))
        cam_=bpy.context.scene.camera; bpy.context.view_layer.update(); MC=cam_.matrix_world.copy(); P0c=MC.to_translation(); Q0c=MC.to_quaternion(); dv=Q0c@Vector((0,0,-1)); mira=P0c+dv*((P0c.z+.6)/-dv.z); stc=dict(n=0); cam_.parent=None
        def occhi4(u):                                     # gli occhi si spostano in mezzo alle due vasche, dove sta il corpo: così le due braccia entrano dal basso
            P=P0c+Vector((-1.35,-.15,.15))*u; M_=mira+Vector((-.28,.0,0))*u; z=(P-M_).normalized(); x=Vector((0,1,0)).cross(z).normalized(); y=z.cross(x); q=Matrix((x,y,z)).transposed().to_quaternion(); d_=(M_-P).to_track_quat('-Z','Y'); cam_.rotation_mode='QUATERNION'; cam_.location=P; cam_.rotation_quaternion=Q0c.slerp(q,u) if u>0 else Q0c; bpy.context.view_layer.update()
        LENTE=cam_.data.lens
        def occhiD(u): M_=mira+Vector((-.10,.98,.55))*u; z=(P0c-M_).normalized(); x=Vector((0,1,0)).cross(z).normalized(); y=z.cross(x); q=Matrix((x,y,z)).transposed().to_quaternion(); cam_.rotation_mode='QUATERNION'; cam_.location=P0c; cam_.rotation_quaternion=Q0c.slerp(q,u); cam_.data.lens=LENTE*(1-.10*u); bpy.context.view_layer.update()      # per il rubinetto si alza un poco lo sguardo
        def anim(k):
            k=int(round(k)); stc['n']+=1; occhi4(0. if stc['n']==1 or CHE_=='D' else G4.s5(k/46.)*(1-G4.s5((k-834)/40.)))
            if CHE_=='D' and stc['n']>1: occhiD(G4.s5(k/34.)*(1-G4.s5((k-246)/36.)))
            if k<st['k']: st['k']=-1; [(v.h.fill(0),v.v.fill(0)) for v in B.V.values()]
            while st['k']<k: st['k']+=1; acqua_(st['k'])
            t=k/24.
            if CHE_=='D':
                on,ve=rubinetto_(k); B.V[-3.9].o.hide_render=True; B.V[0].o.hide_render=ve<.03; [setattr(q[0],'hide_render',True) for q in B.S]; [setattr(q,'hide_render',True) for q in (B.c,B.h,st1,st2,*[x[0] for x in AN])]
                for o in [B.g]+list(B.sp): o.hide_render=on<.02
                t=kD(k)/24.
                if on>=.02: getto_posa(B,on,-1.862+.030*ve,15.*k/24.)
            else: metti_ventosa(t); posa1(k); posa2(k); bolle(t)
            bpy.context.view_layer.update(); q_=kD(k) if CHE_=='D' else k; mano(0,q_); mano(1,q_)
        return dict(n=NFV,anim=anim,camp=8)
    R['ven04']=ven04
avvolgi_vero(R,'E04'); _s=open('/home/claude/corso/lezioni/E04/tappi_gira.py').read(); _s=_s[_s.index('import time'):].replace("prendi('e04_tappi')","prendi('ven04')").replace("'TAPPI fotogramma'","'VENTOSA fotogramma'"); exec(compile(_s,'gira_v','exec'))
