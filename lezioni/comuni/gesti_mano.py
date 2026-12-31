














def _gm_mani():
    g=globals()
    if '_gm_aiuti' not in g: d={a:b for a,b in g.items() if not a.startswith(('_gm_','_altra18_'))}; d['ripresa']=lambda f: f; exec(compile(open('/home/claude/corso/lezioni/N16/mani18.py').read(),'mani18.py','exec'),d); g['_gm_aiuti']=d
    return g['_gm_aiuti']
def _gm_lez(l):
    g=globals(); k='_gm_'+l
    if k not in g: d={a:b for a,b in g.items() if not a.startswith(('_gm_','_altra18_'))}; d['ripresa']=lambda f: f; exec(compile(open(f'/home/claude/corso/lezioni/{l}/riprese.py').read(),l,'exec'),d); g[k]=d
    return g[k]
class _gm_Presa:
    def __init__(s,lato,T0,ct=None,sdf=None,go=(0,0,0),da=(0,0,1),presa=None,**k):
        m=_gm_mani(); s.A=m['APRE10']; s.H=m['Man10'](lato); s.go=np.array(go,float); s.da=np.array(da,float)/np.linalg.norm(da); s.O=s.H.O
        if presa: s.g,s.T=s.H.pugno(*presa,**k)
        else: s.g,s.T=s.H.prendi({a:(np.array(b,float),np.array(c,float)) for a,(b,c) in ct.items()},T0(s.H),sdf,go=s.go,**k)
    def posa(s,M=None,via=0.,apre=0.,segue=.5): T=np.array((np.eye(4) if M is None else M)@s.T); d=T[:3,3]-s.T[:3,3]; T[:3,3]+=s.da*via; s.H.posa(s.g+s.A*apre,T,s.go+d*segue+s.da*via*.8)
def _gm_scatola(c,h):
    c,h=np.array(c,float),np.array(h,float)
    def f(P): q=np.abs(P-c)-h; return np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)
    return f
def _gm_piano(p,n): p=np.array(p,float); n=np.array(n,float)/np.linalg.norm(n); return lambda P:(P-p)@n
_gm_q=lambda i,a,b: sm(min(1.,max(0.,(i-a)/(b-a))))
def _gm_cam(k,s): return eval(os.environ.get(k,s))
def _gm_mat(n,**k): return bpy.data.materials.get(n) or mat(n,**k)[0]
def _gm_bagnato(file_o,Mc,c,rx,rz,nome='bagnato_m'):
    T=bvh_mondo(file_o); rg=np.random.default_rng(5); O=[]; n=44
    for k,(q,co,al) in enumerate(((1.30,(.50,.51,.50),.022),(1.,(.25,.27,.28),.034))):
        z_=rg.normal(size=9); ra=1+.13*np.interp(np.linspace(0,9,n,endpoint=False),range(10),np.r_[z_,z_[:1]]); P=[]
        for j in range(n*3+1): a,w=divmod(j,n) if j<n*3 else (3,0); r=q*ra[w]*(3-a)/3.; x,z=c[0]+rx*r*math.cos(2*math.pi*w/n),c[2]+rz*r*math.sin(2*math.pi*w/n); h=T.ray_cast(v3(x,c[1]+6,z),Vector((0,0,-1)),12)[0]; P.append((x,(h.z/K if h else c[1])+al,z))
        F=[(a*n+w,a*n+(w+1)%n,(a+1)*n+(w+1)%n,(a+1)*n+w) for a in range(2) for w in range(n)]+[(2*n+w,2*n+(w+1)%n,3*n) for w in range(n)]; o=oggetto('bagnato_m%d'%k,[tuple(v3(*p)) for p in P],F,_gm_mat('bagnato_m%d'%k,c=co,r=.20,coat=.6),True); o['nome']=nome; O.append(o)
    bpy.context.view_layer.update(); return [(o,o.matrix_world.copy()) for o in O]
class ManoFoglio:
    def __init__(s,lato='right',cm=34.):
        m=_gm_mani(); k=1. if lato=='right' else -1.; s.cm=cm; s.P=_gm_Presa(lato,lambda h: m['palmo_a'](h,(-.10*k,-.50,-.86),(-.10*k,-.84,.53),(1.0*k,6.0,6.6)),{'i':((-1.9*k,0,-.2),(0,-1,0)),'m':((0,0,-.8),(0,-1,0)),'a':((1.8*k,0,-.3),(0,-1,0))},_gm_piano((0,0,0),(0,1,0)),go=(9*k,22,40),da=(.40*k,.42,.81),g0=np.array([0,22,28,14, 0,24,30,15, 0,26,32,16, 2,34,40,22, 14,12,0,16,12],float),dice='porta un foglio',polso=60.); s.O=s.P.O
    def posa(s,p,gira=0.,via=0.,apre=0.):
        m=_gm_mani(); P=s.P; R=m['rot']((0,1,0),gira); q=np.array(p,float)+R[:3,:3]@P.da*s.cm*via; P.H.posa(P.g+P.A*(apre+.25*via),m['tra'](*q)@R@P.T,q+R[:3,:3]@P.go); P.H.mo.hide_render=bool(via>.985)
# ---------- il rubinetto del lavabo: la mano arriva da sinistra (2-5), alza la leva (5-11), se ne va (13-19); torna (30-35), l'abbassa (37-45), se ne va (46-53)
@ripresa
def mano_lavabo_leva():
    D=_gm_lez('D02'); Z=D['importa']('D02',togli=('asciugamano','lavabo.acqua','lavabo.mulinello')); D['luce_bagno'](); cam_cm(*_gm_cam('CAMGV','((27,124,66),(1.2,93.2,12),38,6,(0,92,14))')); J=D['getto_vasca'](); H=D['Pizzico18']('left'); I_=W0.inverted(); M0=Z.MW['mix.leva'].copy(); q=_gm_q
    def anim(f):
        i=f/1.25; D['leva_alza'](Z,q(i,5.,11.4)*(1-q(i,36.8,44.8))); fo=sm(fra(f,9,12)) if f<54 else 1; D['getto_vasca_posa'](J,f,fo if f<58 else 0,testa=min(1,max(.03,fra(f,9,12))),coda=0 if f<54 else sm(fra(f,54,57.5)))
        bpy.context.view_layer.update(); T=(I_@Z.P['mix.leva'].matrix_world)@M0.inverted(); R=T.to_3x3(); va=1-q(i,1.9,4.7); vb=q(i,12.6,19.2)*(1-q(i,30.2,35.4)); vc=q(i,46.2,52.8); ap=max(1-q(i,3.9,5.1),q(i,11.6,12.8)*(1-q(i,34.8,36.4)),q(i,45.,46.4))
        H.tieni(T@Vector((-.15,99.40,13.0)),R@Vector((0,-1,-.12)),R@Vector((1,.02,-.22)),.60,(-.72,.34,.60),via=tuple(Vector((-22,12,10))*va+Vector((-24,14,12))*(vb+vc)),apre=ap,lungo=60.); H.H.mo.hide_render=i<1.9 or 19.1<i<30.3 or i>52.7
    return dict(n=72,anim=anim,camp=10,lastra=48,mobili=lambda f:(Z.oggetti('mix.leva') if f<17 or f>44 else [])+(H.O if f<26 or f>36 else [])+[J[0][0]]+J[1],mar=.025,svelti=[(6,10),(42,47)],fuori_no=('mano',))
# ---------- lo stesso rubinetto, con l'acqua di casa chiusa: la mano alza la leva (5-11) e se ne va (13-19); l'acqua rimasta esce, si assottiglia (18-37), finisce (40), e cade l'ultima goccia (42-45)
@ripresa
def mano_lavabo_finisce(vecchio=False):
    D=_gm_lez('D02'); Z=D['importa']('D02',togli=('asciugamano','lavabo.acqua','lavabo.mulinello')); D['luce_bagno'](); cam_cm(*_gm_cam('CAMGV','((27,124,66),(1.2,93.2,12),38,6,(0,92,14))')); J=D['getto_vasca'](); H=D['Pizzico18']('left'); I_=W0.inverted(); M0=Z.MW['mix.leva'].copy(); q=_gm_q; go=goccia_mesh('goccia_gm'); go['nome']='goccia'; b,fo_=J[2],J[3]
    if vecchio: X=[x for i in ('mix','mix.corpo','mix.sede','mix.bocca','mix.aeratore','mix.ghiera','mix.calotta','mix.leva') if i in Z.P for x in Z.oggetti(i) if x.type=='MESH' and x.get('nome') not in ('mix.placchetta','mix.retina')]; _gm_riposo(X); [(setattr(sl,'link','OBJECT'),setattr(sl,'material',_gm_vecchio())) for x in X for sl in x.material_slots if sl.material]
    def anim(f):
        i=f/1.25; D['leva_alza'](Z,q(i,5.,11.4)); fo=sm(fra(f,9,12))*(1-.93*sm(fra(f,22,46))); D['getto_vasca_posa'](J,f,fo if f<50 else 0,testa=min(1,max(.03,fra(f,9,12))),coda=0 if f<47 else sm(fra(f,47,50)))
        u=fra(f,50.2,52.6); t=max(0.,(f-52.6)/24.); r=.010+.020*u; go.location=(b.x,b.y,b.z-.03-r*.9-49.*t*t); go.scale=(r,r,r*(1.+.35*(t>0))); go.hide_render=not(f>50.1 and go.location.z>fo_.z+.01)
        bpy.context.view_layer.update(); T=(I_@Z.P['mix.leva'].matrix_world)@M0.inverted(); R=T.to_3x3(); va=1-q(i,1.9,4.7); vb=q(i,12.6,19.2); H.tieni(T@Vector((-.15,99.40,13.0)),R@Vector((0,-1,-.12)),R@Vector((1,.02,-.22)),.60,(-.72,.34,.60),via=tuple(Vector((-22,12,10))*va+Vector((-24,14,12))*vb),apre=max(1-q(i,3.9,5.1),q(i,11.6,12.8)),lungo=60.); H.H.mo.hide_render=i<1.9 or i>19.1
    return dict(n=60,anim=anim,camp=10,lastra=48,mobili=lambda f:(Z.oggetti('mix.leva') if f<17 else [])+(H.O if f<26 else [])+[J[0][0]]+J[1]+[go],mar=.025,svelti=[(6,10)],fuori_no=('mano',))
# ---------- la carta sul raccordo: arriva da sotto (1-16), preme (19-38, avanti e indietro), scende e si gira verso chi guarda (41-55): è bagnata
@ripresa
def mano_carta_raccordo():
    m=_gm_mani(); tra,rot=m['tra'],m['rot']; D=_gm_lez('B15'); _,A,P=D['scena15'](_gm_cam('CAMGR','((25,51,57),(9.2,34.8,4),46,9,(8,37,5))'),9.); q=_gm_q; pc=np.array((8.4,36.16,6.15)); A2,cc=attrezzo('carta'); S=Matrix.Diagonal((.62,1,1,1)); CA=[o for o in A2.oggetti('a.carta') if o.type=='MESH']
    for _ in range(2):
        Mc0=tra(*pc)@rot((1,0,0),2)@tra(0,-.53,0); cc.matrix_basis=W0@Matrix(Mc0.tolist())@S; bpy.context.view_layer.update(); h=bvh_mondo(CA).ray_cast(v3(pc[0],pc[1]+6,2.3),Vector((0,0,-1)),12)[0]; su_=36.80-(h.z/K if h else 36.80); pc[1]+=su_ if _==0 else 0.
    ost=m['unione_'](m['tronco_']((-20,38,2),(1,0,0),1.26,0,60),m['tronco_']((6,38,2),(0,1,0),1.26,0,20),_gm_piano((0,0,.15),(0,0,1)),_gm_scatola(pc,(2.85,.58,5.7)))
    H=_gm_Presa('right',lambda h: m['palmo_a'](h,(-.12,.26,-.96),(.08,.96,.26),pc+(1.3,-4.4,7.2)),{'t':(pc+(1.9,.62,2.6),(0,-1,0)),'i':(pc+(1.7,-.6,-2.2),(0,1,0)),'m':(pc+(.2,-.6,-2.7),(0,1,0)),'a':(pc+(-1.4,-.6,-2.2),(0,1,0))},ost,go=pc+(27,-27,54),da=(.50,-.46,.73),g0=np.array([0,4,8,5, 0,4,8,5, 0,6,10,6, 0,62,76,44, 10,14,0,16,12],float),dice='la carta sul raccordo',polso=60.)
    cb=(pc[0],pc[1]+.5,2.3); BA=_gm_bagnato(CA,Mc0,cb,1.75,1.0)
    def anim(f):
        i=f/1.25; w=1-q(i,.6,14.5); su=q(i,14.5,18.8); pr=0<=i-21<=16; x=1.5*math.sin((i-21)/16.*2*math.pi) if pr else 0.; gi=q(i,38.,41.5); e=q(i,40.,54.); M=tra(x+15*w+4.2*e,-2.6*(1-su)-22*w-2.6*gi-3.8*e,30*w+7.5*e)
        if e>0: M=M@rot((1,0,0),50*e,pc+(0,0,3.))@rot((0,1,0),10*e,pc+(0,0,3.))
        cc.matrix_basis=W0@Matrix((M@Mc0).tolist())@S; H.posa(M,0.,0.,.75); via=i<.5; [setattr(o,'hide_render',via) for o in A2.oggetti('a.carta')+H.O]; g=.25+.75*q(i,22.,38.)
        for o,B in BA: o.hide_render=i<22.; o.matrix_world=m['nel'](M@tra(*cb)@np.diag([g,1.,g,1.])@tra(*[-v for v in cb]))@B
    return dict(n=80,anim=anim,camp=10,lastra=56,mobili=A2.oggetti('a.carta')+H.O+[o for o,_ in BA],mar=.03,fuori_no=('mano','carta','bagnato_m'))
# ---------- la manopola della lavatrice: quattro prese di 75 gradi verso destra. All'indietro è la mano che riapre, verso sinistra
@ripresa
def mano_lavatrice_manopola():
    m=_gm_mani(); tra,rot,un,tr=m['tra'],m['rot'],m['unione_'],m['tronco_']; D=_gm_lez('D14'); Z=D['lavanderia'](_gm_cam('CAMGL','((27,87,54),(59.2,74.6,5),50,9,(58,76,5))')); [Z.mostra(i,False) for i in ('tubo_scarico_lav','scarico_lav') if i in Z.P]; q=_gm_q; X,ZR=58.,4.4; Z.libera('rub_lav.comando') if Z.P['rub_lav.comando'].parent is not None else None
    cor=un(tr((X,78,0),(0,0,1),1.42,0,6.2),tr((X,73.2,ZR),(0,1,0),1.36,0,5.),tr((X,78,6.),(0,0,1),2.12,0,2.),tr((X,78,0),(0,0,1),2.9,0,.8),tr((X,66,ZR),(0,1,0),1.95,0,8.),_gm_piano((0,0,0),(0,0,1))); ma=np.array([X,78.,7.0]); k_=lambda g: np.array([math.cos(math.radians(g)),math.sin(math.radians(g)),0.])
    H=_gm_Presa('right',lambda h: m['palmo_a'](h,(-.82,.34,-.46),(-.42,-.02,-.91),ma+np.array([5.2,-2.6,6.2])),{a:(ma+k_(g)*2.12,-k_(g)) for a,g in (('t',215),('i',130),('m',85),('a',40))},cor,go=(X+54,72,50),da=(.80,-.05,.60),dice='gira la manopola',polso=60.); PR=((6.,12.),(14.6,20.),(22.6,28.),(30.6,36.4)); AM=37.5
    def anim(f):
        i=f/1.25; gi=0.; an=AM; ap=0.
        for k,(a,b) in enumerate(PR):
            e=q(i,a,b); gi-=2*AM*e
            if i>=a: an=AM-2*AM*e
            if k<len(PR)-1 and b<i<PR[k+1][0]: r=q(i,b+.3,PR[k+1][0]-.3); an=-AM+2*AM*r; ap=math.sin(math.pi*(i-b)/(PR[k+1][0]-b))
        Z.metti('rub_lav.comando',Matrix(tra(*ma).tolist())@Matrix.Rotation(math.radians(gi),4,'Z')@Matrix(tra(*-ma).tolist())@Z.MW['rub_lav.comando']); H.posa(rot((0,0,1),an,ma),46*(1-q(i,.4,5.2))+1.2*ap+50*q(i,37.4,43.6),1-q(i,4.,5.6)+.85*ap+q(i,36.6,38.4),0.)
    return dict(n=56,anim=anim,camp=10,lastra=56,mobili=Z.oggetti('rub_lav.comando')+H.O,mar=.02,fuori_no=('mano','rub_lav.comando'))
# ---------- lo scarico nel muro: il gancio del metro va per terra, la mano tira su la cassa, e il nastro esce. Diciotto al centro dello scarico
@ripresa
def mano_metro_scarico():
    m=_gm_mani(); tra,rot=m['tra'],m['rot']; D=_gm_lez('F06'); Z=D['bagno_f06'](_gm_cam('CAMGM','((43,42,96),(5.2,19.6,4),43,10,(3,15,5))'),man=False); q=_gm_q; L=21.6; XM,ZM=8.4,7.0
    O,E=metro_v(L,cassa=True,nome='metro',al=2.2); na=next(o for o in O if o.name.startswith('metro_v')); M0=tra(XM,.12,ZM)@rot((0,0,1),90); n=len(na.data.vertices); V0=np.empty(n*3,np.float32); na.data.vertices.foreach_get('co',V0); V0=V0.reshape(-1,3); ca=[(o,o.matrix_basis.copy()) for o in O if o is not na and not o.name.startswith('gancio')]
    yc=L+3.7; S=1.65; H=_gm_Presa('right',lambda h: m['palmo_a'](h,(.10,-.80,-.58),(-.75,-.45,.48),(XM+3.4,yc+5.6,ZM+6.0)),{'t':((XM-S,yc+1.6,ZM+4.2),(1,0,0)),'i':((XM+S,yc+.6,ZM+1.8),(-1,0,0)),'m':((XM+S,yc-.6,ZM+3.6),(-1,0,0)),'a':((XM+S,yc,ZM+5.4),(-1,0,0))},m['unione_'](_gm_scatola((XM,yc,ZM+3.1),(S,3.45,3.2)),_gm_piano((0,0,.3),(0,0,1)),_gm_piano((0,.2,0),(0,1,0))),go=(XM+20,yc+38,ZM+26),da=(.55,.40,.73),dice='la cassa del metro',polso=60.)
    def tira(s_):
        V=V0.copy(); V[:,0]=np.minimum(V[:,0],(s_+.9)*K); na.data.vertices.foreach_set('co',V.ravel()); na.data.update(); [setattr(o,'matrix_basis',Matrix.Translation(v3(s_-L,0,0))@b) for o,b in ca]
    def anim(f):
        i=f/1.25; a=1-q(i,.6,10.); e=q(i,12.,26.); s_=5.2+(L-5.2)*e; tira(s_); T=tra(40*a,20*a,26*a); E.matrix_world=m['nel'](T@M0); H.posa(T@tra(0,s_-L,0),0.,0.,1.); [setattr(o,'hide_render',i<.5) for o in O+H.O]
    return dict(n=41,anim=anim,camp=10,lastra=56,mobili=O+H.O,mar=.02,fuori_no=('mano','metro'))
# ---------- il rubinetto del lavabo: la mano tira su il vecchio (incrostato, con la ruggine), si vede il buco, poi porta giù il nuovo
def _gm_riposo(ob):
    bpy.context.view_layer.update()
    for o in ob:
        me=o.data; n=len(me.vertices); V=np.empty(n*3,np.float32); me.vertices.foreach_get('co',V); M=np.array(o.matrix_world); V=V.reshape(-1,3)@M[:3,:3].T+M[:3,3]; a=me.attributes.get('riposo_gm') or me.attributes.new('riposo_gm','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',V.astype(np.float32).ravel())
def _gm_vecchio():
    k=bpy.data.materials.get('vecchio_gm')
    if k: return k
    k,n=mat('vecchio_gm',c=(.5,.5,.5),m=1.,r=.42); po=n('ShaderNodeAttribute',attribute_name='riposo_gm').outputs['Vector']; t=n('ShaderNodeTexNoise',{'Vector':po,'Scale':3.1,'Detail':9.,'Roughness':.62}); z=n('ShaderNodeSeparateXYZ',{0:po}).outputs[2]; giu=n('ShaderNodeMapRange',{'Value':z,'From Min':8.55,'From Max':10.2,'To Min':.20,'To Max':-.06}).outputs[0]; s=n('ShaderNodeMath',{0:t.outputs[0],1:giu},operation='ADD').outputs[0]
    ru=n('ShaderNodeValToRGB',{0:s}); e=ru.color_ramp.elements; e[0].position=.50; e[0].color=(.42,.42,.40,1); e[1].position=.70; e[1].color=(.115,.040,.012,1); a=e.new(.57); a.color=(.60,.57,.50,1); b=e.new(.62); b.color=(.30,.125,.040,1); n.su('Base Color',ru.outputs[0]); n.su('Metallic',n('ShaderNodeMapRange',{'Value':s,'From Min':.50,'From Max':.57,'To Min':1.,'To Max':0.}).outputs[0]); n.su('Roughness',n('ShaderNodeMapRange',{'Value':s,'From Min':.48,'From Max':.58,'To Min':.34,'To Max':.92}).outputs[0]); n.su('Normal',n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.45,'Distance':.02}).outputs[0]); return k
@ripresa
def mano_rubinetto_sfila():
    m=_gm_mani(); tra=m['tra']; D=_gm_lez('D05'); MI,FL=D['MIX'],D['FLEX']; Z=D['bagno_e01'](_gm_cam('CAMGS','((30,136,96),(0,96,8),40,8,(0,92,7))')); [Z.mostra(i,False) for i in D['SOTTO'] if i in Z.P]; Z.libera(*[i for i in FL if i in Z.P]); q=_gm_q
    b=_gm_mat('buio_l',c=(.015,.015,.016),r=1.); y5=D['quota'](4.5,5,95.0) or 85.2; V,F=tornio([(.001,-.02),(.175,-.02)],48); o=oggetto('buio_f',V,F,b); o.location=v3(0,y5+.26,5); o['nome']='foro'; TT=Z.oggetti(*MI,*FL,'mix.tirante'); ve=_gm_vecchio(); SP=[]
    _gm_riposo(Z.oggetti(*[i for i in MI if i in Z.P]))
    for x in Z.oggetti(*[i for i in MI if i in Z.P]):
        for k,sl in enumerate(x.material_slots):
            if sl.material and x.get('nome') not in ('mix.incrostazione','mix.calcare','mix.placchetta','mix.retina'): mt_=sl.material; sl.link='OBJECT'; SP.append((sl,mt_))
    spo=[i for i in ('mix.incrostazione','mix.calcare') if i in Z.P]; muovi=lambda M: D['muovi5'](Z,MI+FL+('mix.tirante',)+tuple(spo),M); H=_gm_Presa('right',None,go=(46,112,58),da=(.80,.22,.56),presa=((0,92.4,5.),(0,1,0),(-.96,0,.28),2.35))
    def anim(f):
        i=f/1.25; nuovo=i>41.5; s=q(i,6.5,36.) if not nuovo else 1-q(i,48.,78.); M=tra(0,27*s,7*s)
        if getattr(anim,'n',None)!=nuovo: [setattr(sl,'material',(mt if nuovo else ve)) for sl,mt in SP]; [Z.mostra(k,not nuovo) for k in spo]; anim.n=nuovo
        fu=q(i,32.,41.)*(1-q(i,42.,51.)); X=tra(66*fu,24*fu,26*fu)@M; muovi(Matrix(X.tolist())); H.posa(X,62*(1-q(i,.4,5.4))+62*q(i,79.4,85.6),1-q(i,4.6,6.3)+q(i,78.4,80.2),.8)
    return dict(n=108,anim=anim,camp=10,lastra=48,mobili=TT+Z.oggetti(*spo)+H.O,mar=.03,fuori_no=('mano','mix.corpo'))
# ---------- la pompa per la prova di pressione: la mano sta sulla leva e dà sei colpi lenti
@ripresa
def mano_pompa_leva():
    m=_gm_mani(); rot,tra=m['rot'],m['tra']; D=_gm_lez('B15'); _,A,P=D['scena15'](_gm_cam('CAMGP','((-23,56,132),(-51.5,30.5,46),42,9,(-60,31,54))')); q=_gm_q; T=(8,26,44,62,80,98); p=np.array((P.X-6.5,29.5,P.Z)); a0=28.; di=np.array((math.cos(math.radians(a0)),math.sin(math.radians(a0)),0.)); c=p+di*39.6
    H=_gm_Presa('right',None,go=c+(34,30,44),da=(.46,.60,.66),presa=(c,tuple(-di),(.10,-.86,-.50),1.42))
    def anim(f): i=f/1.25; P.q.metti(D['colpi15'](P,f,T,2.0,11.0)); g=sum(sm(fra(f,t,t+9))-sm(fra(f,t+9,t+16)) for t in T); H.posa(rot((0,0,1),-46*g,p),44*(1-q(i,.2,5.4)),1-q(i,4.6,6.2),.7)
    return dict(n=118,anim=anim,camp=10,lastra=52,mobili=P.leva_o+[P.stelo,P.q.l]+H.O,mar=.03,fuori_no=('mano',))
# ---------- l'interruttore generale: l'indice arriva da sotto, spinge giù la leva grande, e se ne va
@ripresa
def mano_generale():
    m=_gm_mani(); tra=m['tra']; D=_gm_lez('A08'); D['muro_q'](_gm_cam('CAMGG','((7,156,44),(-2.4,149.2,6),47,9,(-6,150,8))'),1.35); Q=D['Quadro'](); q=_gm_q; e,p,_,ob=Q.L[0]; bpy.context.view_layer.update(); V=np.array([tuple(ob.matrix_world@v.co) for v in ob.data.vertices])/K; V=np.c_[V[:,0],V[:,2],-V[:,1]]; pc=np.array((p.x/K,p.z/K,-p.y/K)); d=V-pc; r=np.hypot(d[:,1],d[:,2]); lu=float(r.max()); xl=float(V[r>lu*.8][:,0].mean()); w0=math.degrees(math.atan2(*(d[r>lu*.8][:,1:].mean(0))))
    punta=lambda g: pc*(0,1,1)+(xl+.55,0,0)+np.array((0,math.sin(math.radians(w0+g)),math.cos(math.radians(w0+g))))*(lu-.25)+np.array((0,.34,0)); c=punta(0.)
    H=_gm_Presa('right',lambda h: m['palmo_a'](h,(-.42,.10,-.90),(-.10,-.98,-.06),c+(3.8,1.6,8.4)),{'i':(c,(0,-.96,-.20))},_gm_piano((0,0,9.0),(0,0,1)),go=c+(26,-24,48),da=(.52,-.40,.75),g0=np.array([0,14,16,8, 0,58,70,42, 0,64,76,46, 0,68,78,48, 16,24,0,30,24],float),dice='il dito sul generale',polso=62.,dita=5.)
    def anim(f): i=f/1.25; k=1-sm(fra(f,8,20)); Q.leva(0,k); H.posa(tra(*(punta(-76*(1-k))-c)),40*(1-q(i,.3,6.0))+44*q(i,17.4,25.5),0.,.5)
    return dict(n=34,anim=anim,camp=10,lastra=72,mobili=[ob]+H.O,mar=.03,fuori_no=('mano',))
