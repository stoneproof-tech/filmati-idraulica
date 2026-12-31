

def sfondo_studio(y0,cam):
    luce_stanza('apartment',330,.85,[('grande',(-7,-8,9+y0*K),(0,0,y0*K+1.2),(7,7),1500,(1,.985,.96)),('riempi',(9,-7,6+y0*K),(0,0,y0*K+1.2),(5,5),420,(.96,.98,1)),('dietro',(3,8,8+y0*K),(0,0,y0*K+1.2),(6,2.5),700,(1,.97,.93))])
    m,_=mat('fondale',c=(.150,.195,.225),r=.60); P=[(-60,y0),(16,y0)]; P=[(26*math.cos(a)+0,0) for a in ()]; L=[]; n=26
    for i in range(n+1): a=math.pi/2*i/n; L.append((-34-30*math.sin(a),y0+30-30*math.cos(a)))
    prof=[(70,y0)]+[(z,y) for z,y in L]+[(-64,y0+120)]; V=[]; F=[]
    for z,y in prof: V+=[tuple(v3(-160,y,z)),tuple(v3(160,y,z))]
    F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(prof)-1)]; o=oggetto('fondale',V,F,m); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o['nome']='fondale'; cam_cm(*cam)
def tronca(o,p,n,anello=False):
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); I=o.matrix_world.inverted(); co=I@v3(*p); no=(I.to_3x3()@(v3(*n)-v3(0,0,0))).normalized(); bm=bmesh.new(); bm.from_mesh(me); r=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=co,plane_no=no,clear_outer=True); E=[e for e in r['geom_cut'] if isinstance(e,bmesh.types.BMEdge)]
    try: bmesh.ops.triangle_fill(bm,edges=E,use_beauty=True,use_dissolve=False) if anello else bmesh.ops.holes_fill(bm,edges=E,sides=0)
    except Exception: pass
    bm.to_mesh(me); bm.free(); o.modifiers.clear(); o.data=me
def anello_gomma(c,r,s,asse='y',nome='guarnizione',col=(.03,.03,.032)):
    m,_=mat('gomma_p',c=col,r=.55); V,F=tornio([((r-s)*K,-s*.45*K),((r+s)*K,-s*.45*K),((r+s)*K,s*.45*K),((r-s)*K,s*.45*K)],64,True); o=oggetto('gomma_p',V,F,m); o.matrix_world=Matrix.Translation(v3(*c))@(Matrix.Rotation(math.pi/2,4,'X') if asse=='z' else Matrix()); o['nome']=nome; return o
def p_sifone():
    """Sifone a bottiglia del lavabo, da 1 pollice e un quarto."""
    Z=importa('E01',solo=('sifone','piletta')); TI_=('sifone.fondello','sifone.guarnizione','sifone.corpo','sifone.canotto','sifone.ghiera_canotto','sifone.ghiera_alta','sifone.tubo','sifone.ghiera_tubo','sifone.rosone','piletta.codolo'); [setattr(o,'hide_render',True) for i in Z.P if i not in TI_ for o in Z.O[i]]
    ob=lambda *I: [o for i in I for o in Z.O[i] if o.type=='MESH' and not o.hide_render]
    cr=ob('sifone.corpo')[0].material_slots[0].material
    for o in ob('piletta.codolo'):
        for s in o.material_slots: s.link='OBJECT'; s.material=cr
    [tronca(o,(0,66.6,26),(0,1,0)) for o in ob('piletta.codolo')]
    bpy.context.view_layer.update()
    for o in ob('sifone.tubo'): o.matrix_world=Matrix.Translation(v3(0,0,22.4))@Matrix.Diagonal((1,.62,1,1))@Matrix.Translation(-v3(0,0,22.4))@o.matrix_world
    for o in ob('sifone.rosone'): o.matrix_world=Matrix.Translation(v3(0,0,7.6)-v3(0,0,0))@o.matrix_world
    g1=anello_gomma((0,59.55,26),1.75,.26,'y','guarnizione'); g2=anello_gomma((0,53.0,20.7),1.78,.24,'z','guarnizione')
    N={'sifone.canotto':'canotto','sifone.rosone':'rosone','piletta.codolo':'piletta.codolo'}
    for i in Z.P:
        for o in ob(i): o['nome']=N.get(i,i)
    P=[dict(id='sifone.fondello',o=ob('sifone.fondello'),via=(0,-9.0,0),gira=-1.5,asse='y'),dict(id='sifone.guarnizione',o=ob('sifone.guarnizione'),via=(0,-4.6,0)),
       dict(id='sifone.ghiera_alta',o=ob('sifone.ghiera_alta'),via=(0,8.2,0),gira=-1.5,asse='y'),dict(id='piletta.codolo',o=ob('piletta.codolo'),via=(0,13.4,0)),dict(id='guarnizione',o=[g1],via=(0,11.6,0)),
       dict(id='sifone.ghiera_tubo',o=ob('sifone.ghiera_tubo'),via=(0,0,-6.0),gira=1.5,asse='z'),dict(id='sifone.tubo',o=ob('sifone.tubo'),via=(0,0,-12.5)),dict(id='guarnizione',o=[g2],via=(0,0,-3.2)),dict(id='rosone',o=ob('sifone.rosone'),via=(0,0,-16.0)),
       dict(id='sifone.ghiera_canotto',o=ob('sifone.ghiera_canotto'),via=(0,3.6,0),gira=-1.5,asse='y'),dict(id='canotto',o=ob('sifone.canotto'),via=(0,6.4,0))]
    return dict(parti=P,fermi=ob('sifone.corpo'),fermo='sifone.corpo',base=Matrix.Rotation(math.radians(-90),4,'Y'),centro=(0,52,20.0),pavimento=24.5,cam=((0,66,150),(0,53.2,0),80,14,(0,53,0)),cam2=((0,70,150),(0,55.6,0),53.5,14,(0,55,0)),assi={'y':(0,0,26),'z':(0,53.0,0)})
# ---------- pezzi fatti da soli: si dice solo chi sta fermo, che cosa va sopra, sotto, davanti, e in che ordine si smonta ----------
def _bb(O):
    P=np.array([tuple(o.matrix_world@Vector(c)) for o in O for c in o.bound_box])/K; Q=np.c_[P[:,0],P[:,2],-P[:,1]]; return Q.min(0),Q.max(0)
def pila(ID,fissi,lati,ordine,gira={},con={},nomi={},sep=1.3,base=0.,incl=.10,prepara=None,ng=None,mm=80):
    """lati: elenco di (direzione, [pezzi dal più vicino al più lontano], pezzo di partenza o None). con: {pezzo:(altro pezzo,(dx,dy,dz))} segue l'altro e si scosta. gira: {pezzo:(giri,'y')}"""
    ids=list(dict.fromkeys(list(fissi)+[i for _,L,_s in lati for i in L]+list(con))); Z=importa(ID,solo=tuple(sorted({i.split('.')[0] for i in ids}))); [setattr(o,'hide_render',True) for i in Z.P if i not in ids for o in Z.O[i]]; prepara and prepara(Z); bpy.context.view_layer.update()
    ob=lambda i: [o for o in Z.O[i] if o.type=='MESH' and not o.hide_render]; vuoti=[i for i in ids if not ob(i)]; assert not vuoti,('pezzi vuoti',vuoti); B={i:_bb(ob(i)) for i in ids}; via={}; F0=[o for i in fissi for o in ob(i)]
    pr=lambda b,d: (sum(min(d[k]*b[0][k],d[k]*b[1][k]) for k in range(3)),sum(max(d[k]*b[0][k],d[k]*b[1][k]) for k in range(3)))
    for d,L,s in lati:
        cur=pr(B[s] if s else _bb(F0),d)[1]
        for i in L: lo,hi=pr(B[i],d); t=max(sep,cur+sep-lo); via[i]=tuple(t*x for x in d); cur=hi+t
    for i,(a,dx) in con.items(): v=via.get(a,(0,0,0)); via[i]=tuple(p+q for p,q in zip(v,dx))
    for i in ids:
        for o in ob(i): o['nome']=nomi.get(i,i)
    P=[]
    for i in ordine: a,b=B[i]; c=(a+b)/2; g=gira.get(i); P.append(dict(id=nomi.get(i,i),o=ob(i),via=via[i],**(dict(gira=g[0],asse=g[1],c=tuple(float(x) for x in c)) if g else {})))
    I0,I1=_bb([o for i in ids for o in ob(i)]); E=np.array([[B[i][k]+np.array(via.get(i,(0,0,0))) for k in (0,1)] for i in ids]).reshape(-1,3); E0,E1=np.minimum(I0,E.min(0)),np.maximum(I1,E.max(0)); ce=(I0+I1)/2; fx=_bb(F0); ce[0],ce[2]=(fx[0][0]+fx[1][0])/2,(fx[0][2]+fx[1][2])/2
    def vista(a,b): r=max(math.hypot(x-ce[0],z-ce[2]) for x in (a[0],b[0]) for z in (a[2],b[2])); h=(b[1]-a[1])/2; D=max(h/(20.25/2/mm*.84),r/(36/2/mm*.84))+r*.6; y=(a[1]+b[1])/2; return ((0,y+D*incl,D),(0,y,0),mm,14,(0,y,0))
    return dict(parti=P,fermi=F0,fermo=nomi.get(fissi[0],fissi[0]),base=Matrix.Rotation(math.radians(base),4,'Y'),centro=tuple(ce),pavimento=float(E0[1]-3.5),cam=vista(I0,I1),cam2=vista(E0,E1),assi={})
def p_miscelatore():
    """Miscelatore da lavabo con la cartuccia."""
    return pila('D02',['mix.corpo','mix.bocca'],[((0,1,0),['mix.sede','mix.cartuccia','mix.ghiera','mix.calotta','mix.leva','mix.placchetta'],'mix.corpo'),((0,-1,0),['mix.staffa','mix.dado_fissaggio','mix.tirante'],'mix.corpo'),((0,-1,0),['mix.aeratore','mix.retina'],'mix.bocca')],['mix.placchetta','mix.grano','mix.leva','mix.calotta','mix.ghiera','mix.cartuccia','mix.sede','mix.aeratore','mix.retina','mix.dado_fissaggio','mix.staffa','mix.tirante'],gira={'mix.calotta':(-1.5,'y'),'mix.ghiera':(-1.5,'y'),'mix.aeratore':(1.5,'y'),'mix.dado_fissaggio':(1.5,'y')},con={'mix.grano':('mix.leva',(0,0,4.5))},base=-60.)
def _meshes(Z,i): return [o for o in Z.O[i] if o.type=='MESH' and not o.hide_render]
def p_cassetta():
    """La cassetta del WC, senza la parete davanti: dentro si vedono le due valvole."""
    NW={'wc.cassetta':'cassetta','wc.base_campana':'sede','wc.coperchio':'coperchio','wc.pulsante':'pulsante','wc.campana':'campana','wc.guarnizione':'guarnizione_c','wc.carico':'carico','wc.galleggiante':'galleggiante','wc.membrana':'membrana','wc.vite_livello':'vite_livello'}
    def prep(Z): bpy.context.view_layer.update(); [tronca(o,(85,60,13.4),(0,0,1),True) for o in _meshes(Z,'wc.cassetta')]
    return pila('F01',['wc.cassetta','wc.base_campana'],[((0,1,0),['wc.coperchio','wc.pulsante'],'wc.cassetta'),((0,0,1),['wc.campana'],'wc.cassetta'),((0,0,1),['wc.carico'],'wc.cassetta')],['wc.pulsante','wc.coperchio','wc.campana','wc.guarnizione','wc.membrana','wc.vite_livello','wc.galleggiante','wc.carico'],gira={'wc.pulsante':(-1.5,'y'),'wc.campana':(-.25,'y'),'wc.membrana':(-1.,'x')},con={'wc.guarnizione':('wc.campana',(0,-4.5,0)),'wc.membrana':('wc.carico',(6.,3.5,0)),'wc.vite_livello':('wc.carico',(9.,-4.,3.)),'wc.galleggiante':('wc.carico',(4.,-9.,6.))},nomi=NW,base=-24.,prepara=prep,incl=.22,sep=2.2)
def p_vaso():
    """Il vaso a terra con tutto quello che lo tiene e lo collega."""
    NW={'t.vaso':'vaso','t.sedile':'sedile','t.vite_sx':'vite_wc','t.vite_dx':'vite_wc','t.guarn':'manicotto','t.canotto':'canotto_wc','t.scarico':'scarico_wc'}
    return pila('F04',['t.vaso'],[((0,1,0),['t.sedile'],'t.vaso'),((-1,0,0),['t.vite_sx'],'t.vaso'),((1,0,0),['t.vite_dx'],'t.vaso'),((0,0,-1),['t.guarn','t.scarico'],'t.vaso'),((0,0,-1),['t.canotto'],'t.vaso')],['t.sedile','t.vite_sx','t.vite_dx','t.canotto','t.guarn','t.scarico'],gira={'t.vite_sx':(-1.5,'x'),'t.vite_dx':(-1.5,'x')},nomi=NW,base=-128.,incl=.30,sep=3.)
def p_piletta_doccia():
    """La piletta della doccia: si apre da sopra, con le mani."""
    def prep(Z):
        m,_=mat('acciaio_g',c=(.56,.57,.58),m=1.,r=.30)
        for o in _meshes(Z,'pil.griglia'):
            for k in o.material_slots:
                if k.material and k.material.node_tree and any(n.type=='BSDF_PRINCIPLED' and n.inputs['Metallic'].default_value>.5 for n in k.material.node_tree.nodes): k.link='OBJECT'; k.material=m
    return pila('E06',['pil.corpo'],[((0,1,0),['pil.bicchiere','pil.griglia'],'pil.corpo')],['pil.griglia','pil.bicchiere'],gira={},nomi={'pil.corpo':'piletta_corpo','pil.bicchiere':'piletta_bicchiere','pil.griglia':'piletta_griglia'},base=-20.,incl=.45,sep=2.,prepara=prep)
def p_scarico_solaio():
    """Lo scarico della doccia nel solaio: la guarnizione che perde sta qui."""
    def prep(Z):
        bpy.context.view_layer.update(); a=Matrix.Translation(v3(-3.9,0,0))@Matrix.Diagonal((.30,1,1,1))@Matrix.Translation(-v3(-3.9,0,0))
        for o in _meshes(Z,'so.tubo'): o.matrix_world=a@o.matrix_world
        for o in _meshes(Z,'so.oring'): o.matrix_world=Matrix.Translation(v3(-31.4,.4,0)-v3(0,0,0))@o.matrix_world
        for o in _meshes(Z,'so.piletta'): tronca(o,(0,284.8,0),(0,1,0)) if False else None
    return pila('E10',['so.piletta'],[((1,0,0),['so.oring','so.ghiera','so.tubo'],'so.piletta')],['so.ghiera','so.tubo','so.oring'],gira={'so.ghiera':(-1.5,'x')},nomi={'so.piletta':'piletta_doccia10','so.ghiera':'ghiera10','so.tubo':'tubo10','so.oring':'oring10'},base=-28.,incl=.22,sep=1.6,prepara=prep)
def p_sifone_cucina():
    """Il sifone bianco sotto il lavello, quello della lezione della ventosa (lato della vasca di destra)."""
    ne,_=mat('gomma_cu',c=(.022,.022,.024),r=.5); m=pp_foto('pp_giro'); O=sifone_n(m,ne,ne); q=globals()['Q']; bi=bicchiere_n(m); bi.location=(0,0,q['testa1']+.10); g=guarnizione(ne); g.location=(0,0,q['testa1']+.12); bpy.context.view_layer.update(); T,E,A0,A1=q['tee'],q['esce'],q['testa0'],q['testa1']
    def ce(o): B=[o.matrix_world@Vector(c) for c in o.bound_box]; return [(min(b[k] for b in B)+max(b[k] for b in B))/2 for k in range(3)]
    tutti=[o for L in O.values() for o in L]; via=[o for o in tutti if ce(o)[0]<-2.0]; [setattr(o,'hide_render',True) for o in via]; tutti=[o for o in tutti if o not in via]; [setattr(o,'parent',None) for o in tutti]
    for o in O['unione']:
        if o in tutti: B=[(o.matrix_world@Vector(c)).x for c in o.bound_box]; min(B)<-1.75 and tronca(o,(-17.5,0,0),(-1,0,0))
    for o in O['tubo']+O['piletta']:
        if o in tutti: B=[(o.matrix_world@Vector(c)).z for c in o.bound_box]; max(B)>-2.45 and tronca(o,(0,-24.5,0),(0,1,0))
    for o in O['scarico']:
        if o in tutti: B=[(o.matrix_world@Vector(c)).y for c in o.bound_box]; max(B)>1.35 and (setattr(o,'hide_render',True) if min(B)>1.35 else tronca(o,(0,0,-13.5),(0,0,-1)))
    tutti=[o for o in tutti if not o.hide_render]; vuoti=[o for o in tutti if o.type=='MESH' and not len(o.data.vertices)]; [setattr(o,'hide_render',True) for o in vuoti]; tutti=[o for o in tutti if o not in vuoti]; bpy.context.view_layer.update(); gh=[o for o in O['ghiera'] if o in tutti]; vic=lambda x,z,L: [o for o in L if abs(ce(o)[0]-x)<.16 and abs(ce(o)[2]-z)<.16]
    alta=vic(0,A0+.085,gh); lato=vic(.58,E,gh); tee=vic(0,T+.33,gh); sin=vic(-.54,T-.03,gh); altre=[o for o in gh if o not in alta+lato+tee+sin]; [setattr(o,'hide_render',True) for o in altre]
    tee.sort(key=lambda o: abs(ce(o)[2]-(T+.33))); [setattr(o,'hide_render',True) for o in tee[1:]]; tee=tee[:1]
    corpo=[o for o in O['sifone'] if o in tutti]; unione=[o for o in O['unione'] if o in tutti]; att=[o for o in O['attacco'] if o in tutti]; tubi=[o for o in O['tubo'] if o in tutti]; scar=[o for o in O['scarico'] if o in tutti and ce(o)[0]>.45]; manico=[o for o in O['scarico'] if o in tutti and o not in scar]
    for L,n in ((corpo+manico,'sif.corpo'),(alta,'sif.ghiera_alta'),(lato,'sif.ghiera_lato'),(tee,'sif.ghiera_vasca'),(sin,'sif.unione'),(unione,'sif.unione'),(att,'sif.attacco'),(tubi,'sif.tubo_vasca'),(scar,'sif.scarico'),([bi],'sif.tazza'),([g],'sif.guarnizione')): [o.__setitem__('nome',n) for o in L]
    P=[dict(id='sif.tazza',o=[bi],via=(0,-13.5,0),gira=-1.5,asse='y'),dict(id='sif.guarnizione',o=[g],via=(0,-6.0,0)),dict(id='sif.ghiera_lato',o=lato,via=(5.5,0,0),gira=1.5,asse='x',c=(0,E*10,0)),dict(id='sif.scarico',o=scar,via=(12.5,0,0)),dict(id='sif.ghiera_vasca',o=tee,via=(0,14.5,0),gira=-1.5,asse='y'),dict(id='sif.tubo_vasca',o=tubi,via=(0,19.5,0)),dict(id='sif.attacco',o=att,via=(-6.0,16.5,0)),dict(id='sif.ghiera_alta',o=alta,via=(0,5.0,0),gira=-1.5,asse='y'),dict(id='sif.unione',o=unione+sin,via=(0,9.5,0))]
    return dict(parti=P,fermi=corpo+manico,fermo='sif.corpo',base=Matrix.Rotation(math.radians(-26),4,'Y'),centro=(0,-38.5,0),pavimento=-68.,cam=((0,-24,150),(0,-38.0,0),72,14,(0,-38,0)),cam2=((0,-20,150),(0,-36.0,0),46,14,(0,-36,0)),assi={'y':(0,0,0)})
PEZZI={'sifone_cucina':p_sifone_cucina,'sifone':p_sifone,'miscelatore':p_miscelatore,'cassetta':p_cassetta,'vaso':p_vaso,'piletta_doccia':p_piletta_doccia,'scarico_solaio':p_scarico_solaio}
