
# ---------- la transenna: ogni paletto ha la sua mano, e una mano porta il rotolo del nastro tutto intorno ----------
CT27=eval(_v7('CAM7T','((10,340,400),(10,34,97),41,10,(10,0,100))'))
@ripresa
def e07_transenna():
    Z=cortile27(CT27,recinto=False); O=transenna(); pa,na=O[:4],O[4:]; P0=[Vector((o.location.x/K,0,-o.location.y/K)) for o in pa]; A0=[np.array([v.co[:] for v in o.data.vertices],np.float32) for o in na]; L,D=Mano27('left',1),Mano27('right',1); ro=torn9('rotolo27',[(1.6,-3.3),(4.4,-3.3),(4.4,3.3),(1.6,3.3)],na[0].data.materials[0]); ro['nome']='transenna'
    FU=[Vector((-.90,.30,-.12)),Vector((.90,.30,-.12)),Vector((.80,.26,.52)),Vector((-.80,.26,.52))]; TE=((1,9),(6.5,14.5),(20,28),(14.5,22.5)); CHI=(L,D,D,L)
    def anim(f):
        i=f/1.25; vis={id(L):False,id(D):False}
        for k,(o,p,fu,(a,b),H) in enumerate(zip(pa,P0,FU,TE,CHI)):
            q=1-h7(i,a,b); q2=h7(i,b+.6,b+4.6); su=3.5*math.sin(math.pi*va27(i,a,b)); pp=p+fu*78*lon27(p,fu*78,q,.50)+Vector((0,su,0)); o.location=v3(*pp); o.hide_render=q>.985
            if a<i<b+4.6: vis[id(H)]=True; tira27(H,pp+Vector((0,66,0))+fu*70*q2,(0,1,0),None,1.35*2.3/2.3,1-.75*h7(i,b,b+1.2),fu,58.)
        t=va27(i,32,76)*4.; s_=min(3,int(t)); u=t-s_; fine=None
        for k,(o,V) in enumerate(zip(na,A0)):
            w=max(0.,min(1.,t-k)); W=V.copy(); n=len(V)//2; j=w*(n-1); j0=int(j); e=(V[2*j0:2*j0+2]+(V[min(2*j0+2,2*n-2):min(2*j0+2,2*n-2)+2]-V[2*j0:2*j0+2])*(j-j0)); [W.__setitem__(slice(2*m,2*m+2),e) for m in range(j0+1,n)]; o.data.vertices.foreach_set('co',W.ravel()); o.data.update(); o.hide_render=w<.02
            if k==s_: fine=e.mean(0)
        c=Vector((fine[0]/K,fine[2]/K,-fine[1]/K)); an=math.radians(-14+14*sm(va27(t,.8,1.1))+90*sm(va27(t,1.8,2.2))+90*sm(va27(t,2.8,3.2))); fu=Vector((math.cos(an),0,math.sin(an))); arr=1-h7(i,28.5,32.); via=h7(i,76.6,81.); c=c+fu*(4.6+150*arr+150*via)+Vector((0,14*arr+12*via,0)); ro.hide_render=not 28.7<i<80.8; posa9(ro,Matrix.Translation(c)@gx9(-i*24,'Y'))
        if 28.7<i<80.8: vis[id(D)]=True; tira27(D,c,(0,1,0),None,4.4,1.,(fu+Vector((0,.42,0))).normalized(),58.)
        vede27(L,vis[id(L)]); vede27(D,vis[id(D)])
    return dict(n=105,anim=anim,camp=8,lastra=44,mobili=O+[ro]+L.O+D.O,mar=.02,fuori_no=('mano',))
# ---------- il coperchio si alza in due ----------
class Gancio27:
    def __init__(s,alto=62.,L=14.):
        fe=mat('ferro_g27',c=(.30,.29,.28),m=.85,r=.45)[0]; go=mat('gomma_g18',c=(.030,.030,.032),r=.62)[0]; s.alto=alto; s.e=bpy.data.objects.new('gancio27',None); bpy.context.scene.collection.objects.link(s.e); s.O=[tubo([v3(0,.3,0),v3(0,alto,0)],.060,18,fe,'gancio'),tubo([v3(-L,alto,0),v3(L,alto,0)],.125,24,go,'gancio'),scatola('gancio',(0,0,0),(.10,.32,.10),fe,.012)]; s.O[2].location=v3(0,.5,0); sporca27('ferro_g27',(.22,.10,.04),2.,.5,.66,.7,suo=True)
        for o in s.O: o['nome']='ganci'; o.parent=s.e
    def posa(s,p,g): s.e.matrix_world=Matrix.Translation(v3(*p))@Matrix.Rotation(math.radians(g),4,'Z')
CA27=eval(_v7('CAM7A','((-166,196,186),(20,4,86),33,9,(10,0,82))'))
@ripresa
def e07_alza():
    Z=cortile27(CA27); [o.__setitem__('nome','fessura7') for o in Z.oggetti('f.chiusino') if o.name.endswith(('.004','.005'))]; G=[Gancio27(),Gancio27()]; D=[Mano27('right',1),Mano27('right',1)]; S=[Mano27('left',1),Mano27('left',1)]; P=[Persona27(),Persona27()]; SZ=(100.6,56.3)
    def passi(i,avanti): g=(34,45) if avanti else (39.5,50.5); return sum(36*h7(i,a,a+5.5) for a in g),4.5*sum(math.sin(math.pi*va27(i,a,a+5.5)) for a in g)
    def anim(f):
        i=f/1.25; prova=i>78.5; y=GIU27+7*h7(i,24,33)-(7+GIU27)*h7(i,56,64) if not prova else GIU27; x=72*h7(i,34,56) if not prova else 0.; copri27(Z,x,y); su=1-h7(i,1,9)+h7(i,70.5,76); gi=90*(1-h7(i,12,20))+90*h7(i,66,70); [setattr(o,'hide_render',prova) for g in G for o in g.O]
        for g,H,H2,p_,z,s in zip(G,D,S,P,SZ,(1,-1)):
            si=not prova or s>0; p_.vede(si); vede27(H,si); vede27(H2,si)
            if not prova:
                m2=h7(i,19.5,24.)*(1-h7(i,64.4,68.4)); p=Vector((x,2.1+y+15*su,z+4*s*su)); g.posa(p,gi); r=gx9(gi,'Y').to_3x3(); c=p+Vector((0,g.alto,0)); a,la=passi(i,s>0); b,lb=passi(i,s<0); bx=72*h7(i,33.5,56.5); hy=(63.5 if s>0 else 62.)+7*h7(i,24,33)-3.*h7(i,56,64)+2.*(su if i<30 else su*1.6); zf=130.5 if s>0 else 26.5; za=146. if s>0 else 14.5
                p_.posa([(14.5*s+a,zf,la),(-14.5*s+b,zf,lb)],(bx,hy,za),(0,-s),27. if s>0 else 31.)
                p_.braccio(H,c+r@Vector((7.2*s*h7(i,18.5,22.5)*(1-h7(i,64.4,67)),0,0)),r@Vector((-s,0,0)),r@Vector((0,.43,-.90*s)),1.30,1.,0)
                if m2<.999: p_.braccio(H2,p_.G[1].gin+Vector((0,.6,1.0*s)),(s,.10,0),(0,.86,-.50*s),8.6,.62,1); A_=dati27(H2)
                if m2>.001: p_.braccio(H2,c+Vector((-7.2*s,0,0)),(s,0,0),(0,.43,-.90*s),1.30,1.,1)
                if .001<m2<.999: fra27(H2,A_,dati27(H2),m2,(0,3.,0))
            elif s>0:
                e=h7(i,80.5,85.)*(1-h7(i,91.,95.)); pr=.8*(math.sin(math.pi*va27(i,85.5,88.))+math.sin(math.pi*va27(i,88.2,90.7))); ft=(15.-7*e,138.-25*e,(1.0*e+13*math.sin(math.pi*va27(i,80.5,85.))+13*math.sin(math.pi*va27(i,91.,95.)))); p_.posa([ft,(-14.5,139.)],(1.,88.-1.2*e-pr,146.-9*e),(0,-1),6.+4*e)
                for H_,q,l in ((H,1,0),(H2,-1,1)): p_.braccio(H_,(26.*q+1,80.-pr,140.-9*e),(0,-.25,-1),(q*.96,.0,0),2.2,.25,l)
    return dict(n=120,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('f.chiusino')+[o for g in G for o in g.O]+[o for H in D+S for o in H.O]+[o for p in P for o in p.O],mar=.03,fuori_no=('mano','persona7'))
# ---------- il coperchio non si alza: si toglie la terra dal solco, e si batte sul bordo con un legno in mezzo ----------
CB27=eval(_v7('CAM7B2','((44,62,176),(3,-1,99),46,9,(0,0,104))'))
class Terra27:
    def __init__(s):
        m=mat('terra27',c=(.085,.056,.032),r=.97)[0]; k=N(m); t=k('ShaderNodeTexNoise',{'Vector':k('ShaderNodeNewGeometry').outputs['Position'],'Scale':5.,'Detail':8.}); b=k('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.8,'Distance':.08}); k.su('Normal',b.outputs[0]); s.O=[]; rg=np.random.default_rng(5)
        def striscia(P,q,n_): V=[]; r=np.random.default_rng(n_); [V.extend([(x-q[0]*.62,-.5,z-q[1]*.62),(x-q[0]*.30+r.normal(0,.05),.28+.35*r.random(),z-q[1]*.30),(x+q[0]*.12,.42+.45*r.random(),z+q[1]*.12),(x+q[0]*(.75+.5*r.random()),.36,z+q[1]*(.75+.5*r.random()))]) for x,z in P]; o=oggetto('terra27',[(0,0,0)]*len(V),[(4*i+j,4*i+j+1,4*i+j+5,4*i+j+4) for i in range(len(P)-1) for j in range(3)],m,True); o['nome']='terra7'; scrivi27(o,V); s.O.append(o); return np.array(V)
        X=np.arange(25.,-25.2,-.45); s.X=X; s.V=striscia([(x,104.75) for x in X],(0,1),1); striscia([(x,52.2) for x in X],(0,-1),2); striscia([(-25.05,z) for z in np.arange(52,105,.45)],(-1,0),3); striscia([(25.05,z) for z in np.arange(52,105,.45)],(1,0),4)
        s.G=[]
        for i in range(26): g=grumo(.030+.045*rg.random()**2,40+i*1.7,'terra7'); g.data.materials.clear(); g.data.materials.append(m); g['nome']='terra7'; s.G.append((g,rg.uniform(-22,24),rg.uniform(107.6,112.5),rg.uniform(0,6)))
    def via(s,x):
        V=s.V.copy(); q=np.repeat(s.X>x,4); V[q,1]=-2.6; V[q,2]=np.minimum(V[q,2],104.6); scrivi27(s.O[0],V)
        for g,gx,gz,a in s.G: t=va27(gx-x,-.5,3.5); g.hide_render=t<=0; g.location=v3(gx+1.2*(1-t),.28+2.4*math.sin(math.pi*t)*(1-t*.3),104.9+(gz-104.9)*t); g.rotation_euler=(a+3*t,a*2+2*t,0)
def mazzetta27():
    A_,c=attrezzo('mazzetta'); O=A_.oggetti('a.mazzetta'); T=[o for o in O if o.material_slots and o.material_slots[0].material.name.split('.')[0] in ('acciaio_scuro','legno')]; [bpy.data.objects.remove(o) for o in O if o.type=='MESH' and o not in T]; [o.__setitem__('nome','mazzetta') for o in T]; return T,c
@ripresa
def e07_blocca():
    Z=cortile27(CB27); T=Terra27(); A_,cc=attrezzo('cacciavite_taglio'); OC=A_.oggetti('a.cacciavite_taglio'); OM,cm=mazzetta27(); le=scatola('legno27',(0,0,0),(3.0,.92,.32),(globals().get('legno_c') or _spazio_fila('parete.py')['legno_c'])('legno27m',(.42,.27,.13),(.62,.44,.24),0,.55,.1),.02); le['nome']='legno7'; D,L=Mano27('right'),Dita27('left'); dt=Vector((.80,.54,-.26)).normalized(); X0=np.zeros(3)
    box=lambda P: (lambda q: np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0))(np.abs(P-X0)-np.array([15.,1.6,4.6])); L.cerca({'t':((-11.2,.2,4.6),(0,0,-1)),'i':((-9.0,.1,-4.6),(0,0,1)),'m':((-11.2,.1,-4.6),(0,0,1)),'a':((-13.3,.1,-4.6),(0,0,1))},(.30,-.25,-.92),(.08,-.98,.12),(-11.6,4.4,1.2),(-34.,24.,26.),box,dice='legno')
    CO=((52.5,0),(56.5,0),(60.5,0),(73.,1),(77.,1),(81.,1))
    def anim(f):
        i=f/1.25; fase=i<39

        u=va27(i,6,16)*22+va27(i,19,32)*26; xt=24.5-u if i>6 else 25.5; T.via(24.6-u if i>6 else 99.); v=1-h7(i,.5,5.5)+h7(i,33,38); p=Vector((xt,-1.3+2.2*h7(i,16,17.2)-2.2*h7(i,17.8,19),104.65))+Vector((46,20,-14))*v; dd=(dt+Vector((.10*math.sin(i*2.2),0,0))*(0 if v>.02 else 1)).normalized(); on=.6<i<37.9; [setattr(o,'hide_render',not on) for o in OC]
        if on: xx=Vector((0,0,1)); xx=(xx-dd*xx.dot(dd)).normalized(); zz=xx.cross(dd); cc.matrix_basis=W0@Matrix.Translation(p)@Matrix((zz,dd,-xx)).transposed().to_4x4(); tira27(D,p+dd*14.4,-dd,None,1.10,1.,(.80,.55,-.22),52.)

        a_=1-h7(i,40,47.5); sp=13.5*h7(i,64.5,69.5); q=Vector((-7.,.75+1.6,98.6))+Vector((-34,20,30))*a_+Vector((sp,2.2*math.sin(math.pi*va27(i,64.5,69.5)),0)); le.hide_render=i<40.2; le.location=v3(*q); L.posa(Matrix.Translation(q),0.); vede27(L,i>=40.2)
        g=0.; bat=0.
        for t0,_ in CO: g=max(g,21*(h7(i,t0-3.2,t0-1.4) if i<t0-1.4 else 1-va27(i,t0-1.4,t0)**2)*(1 if i<t0 else 0)); bat=max(bat,math.exp(-((i-t0-.35)/.45)**2) if i>=t0 else 0.)
        r_=1-h7(i,42.5,48.5)+h7(i,85.,90.); hc=Vector((-.5+sp,3.95,98.9)); Mh=Matrix.Translation(hc+Vector((62,22,-20))*r_)@gx9(-122,'Y'); P_=Matrix.Translation((-37,24.4,0)); E=Mh@Matrix.Translation((0,-19.7,0))@P_@gx9(g,'Z')@P_.inverted(); cm.matrix_basis=W0@E; mv=42.7<i<89.8; [setattr(o,'hide_render',not mv) for o in OM]
        if mv: h_=E@Vector((-23.5,24.4,0)); ax=(E.to_3x3()@Vector((1,0,0))).normalized(); tira27(D,h_,ax,None,1.62,1.,(.40,.44,.80))
        vede27(D,on or mv); copri27(Z,0.,GIU27-.0+.14*bat*(1 if i>70 else .35)+.20*h7(i,81.,82.))
    return dict(n=113.75,anim=anim,camp=8,lastra=48,mobili=Z.oggetti('f.chiusino')+T.O[:1]+[g[0] for g in T.G]+OC+OM+[le]+D.O+L.O,mar=.03,fuori_no=('mano','mazzetta','cacciavite_taglio','terra7'))
