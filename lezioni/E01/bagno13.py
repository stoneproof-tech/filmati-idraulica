# IL BAGNO AL POSTO DELLA CUCINA (2/1/2027): le mani, il sifone, l'acqua e la telecamera del filmato E13 restano; attorno c'è il mobile del lavabo, con il lavabo vero sopra. Da eseguire dopo mh13.py, dentro _U4.
SP01=Vector((0.,2.6,-9.18)); XS,XD,YF,ZF=-3.45,3.05,-2.35,-7.26      # dove sta il bagno di E01 rispetto al sifone; fianchi, fronte e fondo del mobile
CUCINA=('sopra','attacco','anta','fianco_d','fianco_s','fondo_m','dietro','piletta_sotto','arresto','manopola','tubo.','ghiera')
def _e01():
    if not hasattr(_e01,'g'): g=dict(globals()); exec(compile(open('/home/claude/corso/lezioni/E01/riprese.py').read(),'riprese01.py','exec'),g); _e01.g=g
    return _e01.g
def box13(nome,a,b,m,r=.02,cosa='mobile'): o=scatola(nome,[(p+q)/2 for p,q in zip(a,b)],[q-p for p,q in zip(a,b)],m,r); o['nome']=cosa; return o
def sposta13(L,x,y,z):                                    # un gruppo d'oggetti: il centro in pianta va in x,y e il sotto in z
    P=np.array([[*(o.matrix_world@Vector(c))] for o in L for c in o.bound_box]); c=(P.min(0)+P.max(0))/2; D=Matrix.Translation((x-c[0],y-c[1],z-P[:,2].min())); [setattr(o,'matrix_world',D@o.matrix_world) for o in L]; bpy.context.view_layer.update()
def bagno13(S,luci=True):
    tieni=('ghiera.008','ghiera.009','tubo.006','tubo.007'); g=_e01(); w0=bpy.context.scene.world
    for o in list(bpy.data.objects):
        if o.type=='MESH' and any(o.name.startswith(k) for k in CUCINA) and o.name not in tieni: bpy.data.objects.remove(o)
    via_=[o for o in bpy.data.objects if o.type=='MESH' and (o.get('nome') in ('vasca','tubo_lavastoviglie','lavello','unione') or o.name.startswith(('vasca','bordo')))]; print('VIA DALLA CUCINA',[o.name for o in via_],'RESTA',sorted({(o.get('nome'),o.name) for o in bpy.data.objects if o.type=='MESH' and o not in via_},key=str)[:60],flush=True); [bpy.data.objects.remove(o) for o in via_]
    prima={o.name for o in bpy.data.objects}; Z=g['bagno_e01'](None,mob=True); bpy.context.view_layer.update(); nuovi=[o for o in bpy.data.objects if o.name not in prima]; butta=[]
    def via(*n):
        for k in list(Z.P):
            if any(k==q or k.startswith(q+'.') for q in n): butta.extend(Z.oggetti(k))
    via('sifone','bacinella','cas.blatta','cas.corrente','cas.pozza','cas.spugna','cas.scarichi','cas.muffa','cas.straccio','mob','bocca_lavabo','rosone','canotto','colonna','scarico_wc')
    teli={m.name:m for m in bpy.data.materials}; gr={k:[o for o in Z.oggetti(k) if o.type=='MESH'] for k in ('cas.candeggina','cas.spray','cas.carta','arresto_f','arresto_c','flex_f','flex_c','presa_f','presa_c')}
    bi={id(o) for o in butta}; butta=[o for o in nuovi if id(o) in bi or o in butta]; nomi_={o.name for o in butta}; [bpy.data.objects.remove(bpy.data.objects[n]) for n in nomi_ if n in bpy.data.objects]
    for o in bpy.data.objects:
        if o.name not in prima and o.parent is None: o.matrix_world=Matrix.Translation(SP01)@o.matrix_world
    bpy.context.view_layer.update()
    for k,dx in (('f',1.35),('c',-.55)):                  # i rubinetti d'arresto: lontani dal tubo che va nel muro; i flessibili li seguono e sopra restano attaccati
        for n in ('arresto_','presa_'):
            for o in {x.name:x for x in gr[n+k]}.values(): o.matrix_world=Matrix.Translation((dx,0,0))@o.matrix_world
        for o in {x.name:x for x in gr['flex_'+k]}.values():
            M=np.array(o.matrix_world); me=o.data; V=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',V); P=V.reshape(-1,3)@M[:3,:3].T+M[:3,3]; t=np.clip((8.05-9.18-P[:,2])/1.9,0,1); t=t*t*(3-2*t); P[:,0]+=dx*t; me=o.data=me.copy(); me.vertices.foreach_set('co',((P-M[:3,3])@np.linalg.inv(M[:3,:3]).T).ravel()); me.update()
    d_=dict(globals()); exec(compile('\n'.join(l for l in open('/home/claude/corso/lezioni/comuni/parete.py').read().split('\ndef ')[:0])+'def '+next(x for x in open('/home/claude/corso/lezioni/comuni/parete.py').read().split('\ndef ') if x.startswith('legno_c(')),'legno_c','exec'),d_); le=d_['legno_c']('ripiano_l',(.20,.115,.055),(.46,.30,.165),0,.40,.18); box13('ripiano13',(XS,YF,ZF-.34),(XD,2.58,ZF),le,.03)      # il ripiano di legno fissato al muro, sotto il lavabo
    for k,(x,y) in {'cas.candeggina':(-2.98,2.12),'cas.spray':(2.35,1.95)}.items(): L=list({o.name:o for o in gr[k]}.values()); sposta13(L,x,y,ZF); [o.__setitem__('nome','flacone') for o in L]
    L=list({o.name:o for o in gr['cas.carta']}.values()); sposta13(L,-1.9,-7.5,-20)
    S.Z01=Z; return S
_sv4=sotto_v4; anta=lambda S:None
def sotto_v4(bac=None,sporco=False): S=_sv4(bac=bac,sporco=sporco); sotto_v4.S=S; return bagno13(S)

# LA MELMA DEL BAGNO: grigia e nera, con i capelli. Quelli attorno al tubo vengono via con la carta; quelli nel bicchiere con lo scovolino
def _tinta(m,chiaro,scuro):
    for x in m.node_tree.nodes:
        if x.type=='MIX' and x.data_type=='RGBA': x.inputs[6].default_value=(*chiaro,1); x.inputs[7].default_value=(*scuro,1)
def ciuffo_tubo(seme=7):                                  # attorno al tubo di mezzo, e giù sotto la bocca del tubo (unità della scena: 1 = 10 cm)
    rg=np.random.default_rng(seme); L=[]
    for k in range(150):                                   # giri larghi e stretti attorno al tubo
        z0=rg.uniform(-4.86,-4.45); gi=rg.uniform(.5,2.2)*(1 if rg.random()<.7 else -1); a0=rg.uniform(0,6.28); n=40; t=np.linspace(0,1,n); r=.232+.030*rg.random()+.012*np.sin(t*rg.uniform(6,16)+a0); z=z0+rg.uniform(-.16,.16)*t+.02*np.sin(t*9+a0); L.append([(r[i]*math.cos(a0+gi*6.283*t[i]),r[i]*math.sin(a0+gi*6.283*t[i]),z[i]) for i in range(n)])
    for k in range(130):                                   # quelli che pendono
        a0=rg.uniform(0,6.28); lu=rg.uniform(.10,.46)*(1 if k%5 else 1.25); n=34; t=np.linspace(0,1,n); r=.215*(1-t)**.6+.030+.035*rg.random(); f1,f2=rg.uniform(0,6.28,2); w=rg.uniform(2,5); L.append([(r[i]*math.cos(a0+.9*t[i])+.022*math.sin(w*t[i]*3+f1)*t[i],r[i]*math.sin(a0+.9*t[i])+.022*math.cos(w*t[i]*3+f2)*t[i],-4.80-lu*t[i]) for i in range(n)])
    o=capelli(L,'ciuffo_tubo',.0024); o['nome']='capelli'; return o
def ciuffo_tazza(seme=11,R_=.285,z0=-.93):                 # sul fondo e sulle pareti del bicchiere, nel suo sistema
    rg=np.random.default_rng(seme); L=[]
    for k in range(120):
        a=rg.uniform(0,6.28); r=R_*math.sqrt(rg.uniform(.1,1)); P=ricciolo((r*math.cos(a),r*math.sin(a),z0+.02),(rg.normal(),rg.normal(),.25),rg.uniform(.18,.55),seme*100+k,n=28,giro=2.4); Q=[]
        for u,v,w in P: d=math.hypot(u,v); q=min(1,R_/max(d,1e-6)); Q.append((u*q,v*q,min(max(w,z0+.006+.10*(d/R_)**3),z0+.42)))
        L.append(Q)
    o=capelli(L,'ciuffo_tazza',.0022); o['nome']='capelli'; return o
def e01_mh():
    d=e13_mh(); an=d['anim']; S=sotto_v4.S
    for m in bpy.data.materials:
        if m.name.startswith('melma_u'): _tinta(m,(.16,.155,.14),(.018,.017,.016))
        if m.name.startswith('grasso_d'): _tinta(m,(.20,.19,.17),(.020,.019,.018))
    CT=ciuffo_tubo(); pf=[p.center.z for p in S.bic.data.polygons if p.normal.z>.6 and math.hypot(p.center.x,p.center.y)<.16]; z0_=min(pf)+.0; print('FONDO',z0_,'scovolino',[o.name for o in bpy.data.objects if o.get('nome')=='scovolino'],'tampone',[o.name for o in bpy.data.objects if o.name.startswith('tampone')],flush=True); CB=ciuffo_tazza(z0=z0_); CB.parent=S.bic; CB.matrix_parent_inverse=Matrix.Identity(4); ca=next(o for o in bpy.data.objects if o.name.startswith('tampone')); sp=next(o for o in bpy.data.objects if o.get('nome')=='scovolino' and o.type=='MESH'); rif={}
    def dove(quale,t):                                     # la matrice della carta o dello scovolino in un altro istante
        if quale not in rif: an(int(round(t*2))); rif[quale]=(ca if quale=='carta' else sp).matrix_world.copy(),S.bic.matrix_world.copy(); [setattr(o.data,'use_fake_user',True) for o in bpy.data.objects if o.get('nome')=='acqua_bacinella' and o.type=='MESH']
        return rif[quale]
    jP=next(t/2. for t in range(NF13) if (lambda q:q[1] is not None and q[1]>=G13.C4+3)(_tempo13(t/2.))); tS=next(t/2. for t in range(NF13) if _tempo13(t/2.)[0]>=G13.PUL+34)
    dove('carta',jP); dove('scovolino',tS)
    def anim(k):
        an(k); k=int(round(k)); t=k/2.; i,j=_tempo13(t)
        CT.hide_render=bool(t>jP and (j is None or ca.hide_render)); CT.matrix_world=ca.matrix_world@rif['carta'][0].inverted() if t>jP and not ca.hide_render else Matrix.Identity(4)
        if t>tS: CB.parent=None; CB.matrix_world=sp.matrix_world@rif['scovolino'][0].inverted()@rif['scovolino'][1]
        else: CB.parent=S.bic; CB.matrix_parent_inverse=Matrix.Identity(4); CB.matrix_basis=Matrix.Identity(4)
        CB.hide_render=bool(i>G13.FPU-2 if hasattr(G13,'FPU') else False); bpy.context.view_layer.update()
    anim.G=an.G; return dict(n=d['n'],anim=anim,camp=8)
R['e01_mh']=e01_mh
