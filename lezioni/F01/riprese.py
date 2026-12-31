
NW={'wc':'vaso','wc.acqua':'acqua','wc.sedile':'sedile','wc.cassetta':'cassetta','wc.coperchio':'coperchio','wc.pulsante':'pulsante','wc.acqua_cassetta':'acqua_cassetta','wc.base_campana':'sede','wc.calcare':'calcare','wc.campana':'campana','wc.guarnizione':'guarnizione_c','wc.carico':'carico','wc.dado_carico':'dado_carico','wc.galleggiante':'galleggiante','wc.vite_livello':'vite_livello','wc.membrana':'membrana','arresto_wc':'arresto_wc','arresto_wc.comando':'comando_wc','flex_wc':'flessibile_wc','flex_wc.dado':'dado_flex','scarico_wc':'scarico_wc','t.scarico':'scarico_wc','t.vaso':'vaso','t.guarn':'manicotto','wc.manicotto':'manicotto','muro':'piastrelle','muro_sx':'piastrelle','portarotolo':'portarotolo','tubo_fredda_wc':'tubo_fredda'}
XW=85.; LC=65.4; LT=69.5
def cil_w(nome,P,m,n=64,chiuso=False): V,F=tornio([(max(r,.001)*K,y*K) for r,y in P],n,chiuso); o=oggetto(nome,V,F,m,True); o['nome']=nome; return o
def foro_pulsante(Z):
    bpy.context.view_layer.update(); O=[o for o in Z.oggetti('wc.coperchio') if o.type=='MESH' and len(o.data.vertices)]; m=O[0].data.materials[0]
    T=cil_w('taglia_foro',[(.001,0),(1.92,0),(1.92,3.4),(2.12,3.62),(2.12,6.),(.001,6.)],m,64,True); T.matrix_world=Matrix.Translation(v3(85,76.78,8)); bpy.context.view_layer.update()
    for o in O:
        b=o.modifiers.new('foro','BOOLEAN'); b.object=T; b.operation='DIFFERENCE'; b.solver='EXACT'; bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.remove(b); o.data=me; w=o.modifiers.new('normali','WEIGHTED_NORMAL'); w.mode='FACE_AREA'; w.weight=100
    bpy.data.objects.remove(T); bi,_=mat('gambo_puls',c=(.80,.80,.78),r=.38); P=[(.001,-2.35),(1.45,-2.35),(1.6,-2.2)]
    for i in range(9): y=-2.1+i*.22; P+=[(1.62,y),(1.78,y+.11)]
    g=cil_w('pulsante',P+[(1.62,-.10),(1.62,.1),(.001,.1)],bi,64); e=Z.P['wc.pulsante']; M=Matrix.Translation(v3(85,80.35,8)); g.matrix_world=M; g['nome']='pulsante'; g.parent=e; g.matrix_parent_inverse=e.matrix_world.inverted(); g.matrix_basis=M; Z.O['wc.pulsante'].append(g)
def rin(d): [o.__setitem__('nome',d[o['nome']]) for o in bpy.data.objects if o.get('nome') in d]
COL_FRONTE=(.66,.62,.55)
def bagno_wc(cam=None,coperchio=True,pulsante=True,taglio=None,forza=1.0,sedile_su=False,togli=()):
    Z=importa('F01',togli=('cas','asciugamano','specchio','mensola')+tuple(togli)); luce_bagno(forza=forza); a=v3(XW,0,0)-v3(0,0,0)
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.location+=a
    S=None
    if taglio=='lato': S=wc_taglio(Z); [Z.mostra(i,False) for i in Z.P if i.split('.')[0] in('portarotolo','lavabo','mix','sifone','piletta','arresto_c','arresto_f','flex_c','flex_f','presa_c','presa_f','scarico_lavabo','bocca_lavabo','tubo_calda','tubo_fredda','colonna')]
    if taglio=='fronte': taglia_a_meta(Z.oggetti('wc.cassetta','wc.coperchio'),v3(0,0,12.4),(0,-1,0),COL_FRONTE); Z.mostra('wc.acqua_cassetta',False)
    if coperchio and not taglio: foro_pulsante(Z)
    if not coperchio: Z.mostra('wc.coperchio',False)
    if not pulsante: Z.mostra('wc.pulsante',False)
    if sedile_su: Z.muovi('wc.sedile',asse=(1,0,0),perno=(XW,41.0,19.5),ang=math.radians(-97))
    Z.libera('wc.guarnizione'); rin(NW)
    if cam: cam_cm(*cam)
    return Z,S
CW_ALTO=((99,152,84),(85,64,9.5),58,8,(85,68,9)); CW_VASO=((95,120,108),(85,29,39),48,8,(85,28,38)); CW_FRO=((85,63,112),(84,60.5,8),60,9,(84,60,10)); CW_LATO=((235,54,32),(85,44.5,25),44,10,(85,42,20)); CW_GIU=((87,172,17),(85.0,43,8.6),104,9,(85,44,8)); CW_SOPRA=((95,166,37),(85,58,8.6),66,9,(85,62,8))
def acqua_dentro(Z,liv,m=None,vecchio=None):
    w=pelo_dentro(Z,[o for o in Z.O['wc'] if o.type=='MESH'],(XW,liv,39),m or acqua(sporca=.06,nome='acqua_v'),vecchio=vecchio); return w
def linea_vaso(T,x0,seme=0,giu=22.9,su=37.6):
    L=[]
    for y in np.linspace(su,giu,16):
        x=x0+.7*math.sin(y*.42+seme)+(XW-x0)*.35*(su-y)/(su-giu); h=T.ray_cast(v3(x,y,38),Vector((0,1,0)),10)[0]
        if h: L.append((x,y,-h.y/K))
    return L
@ripresa
def f01_filo():
    Z,_=bagno_wc(CW_VASO); Z.mostra('wc.acqua',False); acqua_dentro(Z,23.2); T=bvh_di(Z.O['wc']); G=[Rivolo(linea_vaso(T,x,s),T,l,.15,seme=s,verso=(85,30,42)) for x,s,l in ((82.6,1,.42),(86.2,3,.55),(89.6,5,.34))]; N_=60
    def anim(f):
        for g in G: g.posa(f/N_*2*math.pi/.05*1.0)
    return dict(n=N_,anim=anim,camp=10,lastra=44,mobili=[g.o for g in G],mar=.02)
class Cassa:
    def __init__(s,Z,lato,P=None):
        s.lato=lato; s.m=acqua_tagliata_l('acqua_cassa',.8)
        if lato=='lato': s.P=P; s.F=Faccia(P,0,17,41,80,.04); s.z=s.F.zona([np.array([(1.45,43.3),(14.55,43.3),(14.55,77),(1.45,77)])]); s.q=[(1.45,14.55),(0,17.9)]
        else: s.P=Piano((0,0,12.4),(1,0,0),(0,1,0),(0,0,-1)); s.F=Faccia(s.P,64,106,41,80,.05); s.z=s.F.zona([np.array([(67.2,43.3),(102.8,43.3),(102.8,77),(67.2,77)])]); s.q=[(67.2,102.8),(0,11.0)]
        s.F.o['nome']='acqua_cassetta'; V=[s.P(a,60,b) for a,b in ((s.q[0][0],s.q[1][0]),(s.q[0][1],s.q[1][0]),(s.q[0][1],s.q[1][1]),(s.q[0][0],s.q[1][1]))]; s.o=oggetto('pelo_c',[tuple(v) for v in V],[(0,1,2,3)],s.m,False); s.o['nome']='acqua_cassetta'
    def livello(s,y,onda=None,meno=None): M=s.F.livello(s.z,y,onda); s.F.mostra(M if meno is None else M*meno); s.o.location=(0,0,(y-60)*K); s.o.hide_render=y<43.5
def galleggia(Z,liv): Z.muovi('wc.galleggiante',su=(0,min(0,liv-LC),0))
SCW=dict(n=132,su=(8,13),giu=(76,82))
def alza_campana(f): return 2.4*(sm(fra(f,*SCW['su']))-sm(fra(f,*SCW['giu'])))
def campo_wc(S,u,v,d):
    d=np.abs(d); q=np.maximum(S.c.campo(u,v,d),v-39.6); q=np.where((u<20.5)&(v>39.0),-.8,q); [q.__setitem__(slice(None),np.maximum(q,k.campo(u,v,d))) for k in (S.man,S.tub,S.pas)]; b=np.minimum(np.minimum(u-1.45,14.55-u),np.minimum(v-43.3,17.9-d)); f=np.minimum(2.85-np.hypot(u-8,d),np.minimum(v-41.2,45.0-v)); return np.maximum(np.maximum(q,b),f)
def acqua_come():
    Z,S=bagno_wc(taglio='lato'); acqua_vaso(S); C=Cassa(Z,'lato',S.P); P=S.P; n=math.ceil(SCW['n']/PASSO); lo=lambda A,B: (tuple(min(A[i],B[i]) for i in range(3)),tuple(max(A[i],B[i]) for i in range(3))); A,B=lo(P(-15.9,12,18.2),P(64,72,-1.7)); fl=FX.Flusso('f01_come',A,B,dx=.042,passi=2*n-1,assesta=6,ss=4,flip=.90,nmax=1300000); fl.forma(solido_taglio(P,lambda u,v,d: campo_wc(S,u,v,d)))
    V,F=tornio([(.001,0),(.36,0),(.36,2.66),(.001,2.66)],40); fl.corpo((np.array(V),[tuple(f) for f in F]),lambda k: Matrix.Translation(v3(XW,42.75+alza_campana(k/2*PASSO),8)),spess=.004)
    def dove(B_): u,v,d=P.dentro(B_); return ((v>43.3)&(v<LC)&(u<15))|((v<23.2)&(u>18.6))
    fl.riempi(A,B,dove); a,b=lo(P(-15.9,10,16),P(-13.2,26,-1)); fl.buco(a,b); a,b=lo(P(33,11,16),P(22,24,-1)); fl.freno(a,b,2.0); fl.lancia(); os.environ.get('SOLO') or pelli_taglio('f01_come',faccia_tutta(S),zona_tutta(S,S.FT))
def faccia_tutta(S): S.FT=Faccia(S.P,-16,64,10,74,.05); return S.FT
def zona_tutta(S,F): return np.maximum.reduce([F.zona(S.c.quadri(0,1)),F.zona(S.man.quadri()+S.tub.quadri()+S.pas.quadri()),F.zona([np.array([(1.45,43.0),(14.55,43.0),(14.55,73),(1.45,73)])])])
R_ACQUA['f01_come']=acqua_come
@ripresa
def f01_come():
    Z,S=bagno_wc(CW_LATO,taglio='lato',coperchio=True); w=AcquaT('f01_come',faccia_tutta(S)); n=math.ceil(SCW['n']/PASSO)
    def anim(f): a=alza_campana(f); Z.muovi('wc.campana',su=(0,a,0)); Z.metti('wc.guarnizione',Matrix.Translation((0,a,0))@Z.MW['wc.guarnizione']); Z.muovi('wc.pulsante',su=(0,-.8*(sm(fra(f,4,9))-sm(fra(f,16,24))),0)); w.posa(min(round(f/PASSO),n-1))
    return dict(n=SCW['n'],anim=anim,camp=8,lastra=36,mobili=[w.F.o,w.w.o]+Z.oggetti('wc.campana'),bordo=(.0,1,.0,1),mar=.01)
PER=84
def acqua_perde():
    Z,S=bagno_wc(taglio='lato'); acqua_vaso(S); P=S.P; n=math.ceil(PER/PASSO); lo=lambda A,B: (tuple(min(A[i],B[i]) for i in range(3)),tuple(max(A[i],B[i]) for i in range(3))); A,B=lo(P(-9.9,12,9.0),P(52,43.2,-1.6)); fl=FX.Flusso('f01_per',A,B,dx=.036,passi=2*n-1,assesta=6,ss=4,flip=.86,ade=95.,nmax=700000); fl.forma(solido_taglio(P,lambda u,v,d: campo_wc(S,u,v,d)))
    def dove(B_): u,v,d=P.dentro(B_); return (v<23.25)&(u>18.6)
    fl.riempi(A,B,dove); fl.fonte(tuple(P(10.2,42.3,.6)),.062,(0,0,-3.0),da=8,a=1e6,apre=10,agita=.03); a,b=lo(P(-9.9,10,16),P(-8.2,26,-1)); fl.buco(a,b); fl.lancia(); os.environ.get('SOLO') or pelli_taglio('f01_per',faccia_tutta(S),zona_tutta(S,S.FT))
R_ACQUA['f01_per']=acqua_perde
@ripresa
def f01_perde():
    Z,S=bagno_wc(CW_LATO,taglio='lato'); FB=Faccia(S.P,-16,64,10,74,.05,acqua_tagliata_l('acqua_vista',1.7,(.05,.24,.50),(.48,.70,.86))); w=AcquaT('f01_per',FB,acqua_tagliata_l('acqua_vista_d',1.5,(.05,.24,.50),(.48,.70,.86))); C=Cassa(Z,'lato',S.P); C.livello(LC); C.F.o.location=S.P.asse(S.P.d)*.001; n=math.ceil(PER/PASSO)
    def anim(f): w.posa(min(round(f/PASSO),n-1))
    return dict(n=PER,anim=anim,camp=8,lastra=36,mobili=[w.F.o,w.w.o],bordo=(.0,.9,.0,.80),mar=.01)
@ripresa
def f01_pulsante():
    Z,_=bagno_wc(((103,126,72),(86,79,9),56,7,(85,81,8)))
    def anim(f): t=min(1,max(0,fra(f,3,34))); s=sm(fra(f,33,62)); Z.muovi('wc.pulsante',giri=2.2*t,lungo=1.8*t,su=(9*s,9*math.sin(math.pi*.5*s),46*s))
    return dict(n=66,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('wc.pulsante'),mar=.04,ombra=(.10,.10,.14,.02))
@ripresa
def f01_coperchio():
    Z,_=bagno_wc(CW_ALTO,pulsante=False)
    def anim(f): s=sm(fra(f,3,24)); v=sm(fra(f,20,46)); Z.muovi('wc.coperchio',su=(46*v,15*s+2*v,6*v))
    return dict(n=50,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('wc.coperchio'),mar=.03)
@ripresa
def f01_dentro():
    Z,_=bagno_wc(CW_SOPRA,coperchio=False,pulsante=False); torcia_luce((92,130,40),(82,58,8),26); bpy.context.view_layer.update()
    for o in [o for o in bpy.data.objects if o.type=='MESH' and o.get('nome')=='acqua_cassetta' and not o.hide_render]:
        B=np.array([tuple(o.matrix_world@Vector(c)) for c in o.bound_box]); a,b=B.min(0),B.max(0); c=(a+b)/2; d=b-a; print('acqua',(d/K).round(1)); k=[(d[i]+1.0*K)/d[i] if i<2 else 1. for i in range(3)]; o.matrix_world=Matrix.Translation(Vector(c))@Matrix.Diagonal((k[0],k[1],1,1))@Matrix.Translation(-Vector(c))@o.matrix_world
    return dict(n=1,anim=lambda f:None,camp=10,lastra=52,mobili=[])
@ripresa
def f01_troppo():
    Z,_=bagno_wc(CW_FRO,taglio='fronte',coperchio=False,pulsante=False); C=Cassa(Z,'fronte'); G=[Rivolo([(85+dx,LT+.1,8+dz*.3),(85+dx*1.02,LT-3,8+dz)],None,.5,.15,seme=k) for k,(dx,dz) in enumerate(((-1.2,1.0),(1.0,1.2)))]; [setattr(g.o,'hide_render',True) for g in G]
    def anim(f): l=mix(LC,LT+.35,sm(fra(f,3,40))); C.livello(l); galleggia(Z,LC)
    return dict(n=48,anim=anim,camp=8,lastra=40,mobili=[C.F.o,C.o],mar=.02)
@ripresa
def f01_colore():
    Z,_=bagno_wc(CW_SOPRA,coperchio=False,pulsante=False); torcia_luce((92,130,40),(82,58,8),26); B_,O_=boccetta(); p=(93,LC,9.5); a=AcquaColore('acqua_col',p); [setattr(o.material_slots[0],'material',a.m) for o in Z.oggetti('wc.acqua_cassetta')]; D=[goccia_mesh() for _ in range(5)]; m,_=mat('goccia_blu',c=(.01,.06,.35),r=.05); [q.data.materials.__setitem__(0,m) for q in D]
    def anim(f):
        e=sm(fra(f,2,16)); u=sm(fra(f,48,60)); y=mix(104,88,e)+18*u; B_.location=v3(93+14*(1-e)+16*u,y,9.5+10*(1-e)); B_.rotation_euler=(.25,.18+.3*(1-e),0); a.metti(max(0,(f-22)*.9) if f<70 else 60)
        for i,q in enumerate(D): t=(f-18-i*6)/24; q.hide_render=not(0<=t<.30); q.location=v3(93,87.4-490*t*t,9.5+7.0*0); q.scale=(.022,.022,.022)
    return dict(n=76,anim=anim,camp=8,lastra=40,mobili=O_+Z.oggetti('wc.acqua_cassetta')+D,mar=.02)
@ripresa
def f01_blu():
    Z,_=bagno_wc(CW_VASO); Z.mostra('wc.acqua',False); T=bvh_di(Z.O['wc']); a=AcquaColore('acqua_col',(86,23.2,27),sporca1=.50); w=acqua_dentro(Z,23.2,a.m); m=acqua(sporca=.30,nome='acqua_blu',tinta=(.03,.16,.48)); G=[Rivolo(linea_vaso(T,x,s),T,l,.15,m=m,seme=s,verso=(85,30,42)) for x,s,l in ((82.6,1,.42),(86.2,3,.55),(89.6,5,.34))]
    def anim(f): a.metti(f*.62); [g.posa(f*2.2,forza=1) for g in G]
    return dict(n=60,anim=anim,camp=8,lastra=40,mobili=[g.o for g in G]+[w],mar=.02)
@ripresa
def f01_arresto():
    Z,_=bagno_wc(((74,88,62),(58.5,73,3),62,7,(58,72,5))); A_,c=attrezzo('cacciavite_taglio')
    def anim(f): e=sm(fra(f,2,14)); g=sm(fra(f,16,34)); u=sm(fra(f,38,48)); d=5.7+(1-e)*24+u*24; c.matrix_basis=W0@Matrix.Translation((58+(1-e)*7+u*9,72-(1-e)*9-u*9,d))@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Rotation(math.radians(90*g),4,'Y'); Z.muovi('arresto_wc.comando',asse=(0,0,1),perno=(0,0,0),ang=0) if False else Z.muovi('arresto_wc.comando',giri=-.25*g)
    return dict(n=52,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.cacciavite_taglio')+Z.oggetti('arresto_wc.comando'),mar=.03)
@ripresa
def f01_vuota():
    Z,_=bagno_wc(CW_FRO,taglio='fronte',coperchio=False,pulsante=False); C=Cassa(Z,'fronte')
    def anim(f): a=2.4*sm(fra(f,3,9)); t=max(0,fra(f,7,60)); l=mix(LC,45.0,min(1,t)**.8); on=[.18*math.sin(i*.9+f*.7)*math.sin(math.pi*min(1,t)) for i in range(24)]; C.livello(l,on); galleggia(Z,max(l,58.5)); Z.muovi('wc.campana',su=(0,a,0)); Z.metti('wc.guarnizione',Matrix.Translation((0,a,0))@Z.MW['wc.guarnizione'])
    return dict(n=66,anim=anim,camp=8,lastra=40,mobili=[C.F.o,C.o]+Z.oggetti('wc.campana','wc.galleggiante','wc.guarnizione'),mar=.02)
def senza_acqua(Z): Z.mostra('wc.acqua_cassetta',False); galleggia(Z,58.5)
@ripresa
def f01_campana():
    Z,_=bagno_wc(((103,168,96),(85,72,10),58,8,(85,72,9)),coperchio=False,pulsante=False); senza_acqua(Z); torcia_luce((92,150,46),(82,52,8),30)
    def anim(f): g=sm(fra(f,3,18)); s=sm(fra(f,20,54)); Z.muovi('wc.campana',giri=.25*g,su=(0,38*s,1.6*s)); Z.metti('wc.guarnizione',Matrix.Translation((0,38*s,1.6*s))@Z.MW['wc.guarnizione'])
    return dict(n=58,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('wc.campana','wc.guarnizione'),mar=.03)
def campana_banco(Z,x=0,su=0.):
    M=lambda y: Matrix.Translation((x,y,0))@Matrix.Rotation(math.radians(-91.5),4,'X')@Matrix.Translation((-85,-56,-8))@Z.MW['wc.campana']; Z.metti('wc.campana',M(14.)); bpy.context.view_layer.update(); b=min((o.matrix_world@Vector(q)).z/K for o in Z.oggetti('wc.campana') if o.type=='MESH' and not o.hide_render for q in o.bound_box); Z.metti('wc.campana',M(14.-b))
def banco_scuro():
    m,_=mat('panno_b',c=(.16,.20,.24),r=.95); tc=_('ShaderNodeTexCoord'); t=_('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':60.0,'Detail':3.0}); b=_('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.35,'Distance':.02}); _.su('Normal',b.outputs[0]); o=scatola('panno_banco',v3(0,-.5,0),(12,10,.1),m,.02); o['nome']='panno'; return o
def banco_wc(cam):
    Z=importa('F01',solo=('wc.campana','wc.guarnizione')); luce_stanza('apartment',330,.75,[('finestra',(-9,-5,11),(0,0,.6),(6,6),1300,(1,.985,.96)),('riempi',(9,-9,8),(0,0,.6),(6,6),380,(.97,.98,1)),('dietro',(0,9,7),(0,0,.6),(8,2),420,(1,.97,.93))]); banco_scuro(); Z.libera('wc.guarnizione'); rin(NW); cam_cm(*cam); return Z
def gomma_vecchia():
    m,n=mat('gomma_vec',c=(.30,.07,.05),r=.6); tc=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':6.0,'Detail':8.0,'Roughness':.7}); c=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=c.color_ramp.elements; e[0].position=.47; e[0].color=(.20,.045,.035,1); e[1].position=.60; e[1].color=(.72,.68,.60,1); n.su('Base Color',c.outputs[0]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.8,'Distance':.06}); n.su('Normal',b.outputs[0]); return m
def _guarn(nuova):
    Z=banco_wc(((17,27,70),(0,3.6,7),58,8,(0,5,12))); campana_banco(Z); bpy.context.view_layer.update(); R0=Z.P['wc.campana'].matrix_basis.copy(); B0=(W0.inverted()@R0)@Z.MW['wc.campana'].inverted()@Z.MW['wc.guarnizione']; ax=(B0.to_3x3()@Vector((0,-1,0))).normalized()
    if not nuova: g=gomma_vecchia(); [setattr(s,'material',g) for o in Z.oggetti('wc.guarnizione') for s in o.material_slots]
    Z.metti('wc.guarnizione',B0); bpy.context.view_layer.update(); P=np.array([tuple(o.matrix_world@v.co) for o in Z.oggetti('wc.guarnizione') for v in o.data.vertices])/K; C0=(P.min(0)+P.max(0))/2; C0=Vector((C0[0],C0[2],-C0[1])); sp=float((P@np.array((ax.x,-ax.z,ax.y))).max()-(P@np.array((ax.x,-ax.z,ax.y))).min()); C1=C0+ax*3.4; C2=Vector((C0.x-10.5,sp/2+.02,C0.z+3.0)); ri=math.degrees(math.atan2(ax.y,ax.z))
    def anim(f):
        t=fra(f,4,50); t=1-t if nuova else t; a=sm(min(1,t/.34)); u=sm(max(0,(t-.30)/.70)); q=(C0+(C1-C0)*a)*(1-u)+C2*u+Vector((0,2.2*math.sin(math.pi*u)*(1-u),0)); Z.metti('wc.guarnizione',Matrix.Translation(q)@Matrix.Rotation(math.radians(-(90-ri)*u),4,'X')@Matrix.Translation(-C0)@B0)
    return dict(n=58,anim=anim,camp=10,lastra=48,mobili=Z.oggetti('wc.guarnizione'),mar=.03)
@ripresa
def f01_guarn(): return _guarn(False)
@ripresa
def f01_metti(): return _guarn(True)
@ripresa
def f01_confronto():
    Z=banco_wc(((4,30,44),(0,1,1),62,9,(0,1,2))); Z.mostra('wc.campana',False); Z.mostra('wc.guarnizione'); Z2=importa('F01',solo=('wc.guarnizione',)); Z2.libera('wc.guarnizione'); [o.__setitem__('nome','guarnizione_nuova') for o in Z2.oggetti('wc.guarnizione')]; g=gomma_vecchia(); [setattr(s,'material',g) for o in Z.oggetti('wc.guarnizione') for s in o.material_slots]; [o.__setitem__('nome','guarnizione_vecchia') for o in Z.oggetti('wc.guarnizione')]
    for q,x,a in ((Z,-5.6,-6),(Z2,5.6,-4)): q.metti('wc.guarnizione',Matrix.Translation((x,.6,1))@Matrix.Rotation(math.radians(a),4,'X')@Matrix.Translation((-85,-43.05,-8))@q.MW['wc.guarnizione'])
    return dict(n=1,anim=lambda f:None,camp=10,lastra=52,mobili=[])
@ripresa
def f01_sede():
    Z,_=bagno_wc(CW_GIU,coperchio=False,pulsante=False); senza_acqua(Z); Z.mostra('wc.campana',False); Z.mostra('wc.guarnizione',False); torcia_luce((90,150,20),(85,43,8.5),40); K_=Croste(giro_punti((85,45.62,8),3.3,4.15,150,3)+giro_punti((85,43.0,8),4.3,5.6,60,5)+giro_punti((85,42.9,8),.4,2.9,50,8),(.10,.34)); A_,c=attrezzo('spugna')
    def anim(f): e=sm(fra(f,0,16)); u=sm(fra(f,60,86)); a=min(60,max(0,f-16))*.34 if f<76 else 60*.34; r_=2.7*(1-u); c.matrix_basis=W0@Matrix.Translation((85+r_*math.cos(a)*e+(1-e)*24+u*26,45.6+(1-e)*20+u*22,8+r_*math.sin(a)*e))@Matrix.Rotation(-a*.5,4,'Y')@Matrix.Diagonal((.62,.8,.62,1)); K_.metti(1-sm(fra(f,20,58)))
    return dict(n=90,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.spugna')+K_.oggetti,mar=.03)
@ripresa
def f01_riempie():
    Z,_=bagno_wc(CW_FRO,taglio='fronte',coperchio=False,pulsante=False); C=Cassa(Z,'fronte'); j=tubo([tuple(v3(70.2,49.4-i*.32,8)) for i in range(20)],.065,14,acqua(sporca=.30,nome='getto_c',tinta=(.86,.89,.90)),'getto'); j['nome']='acqua_cassetta'
    def anim(f): t=min(1,fra(f,4,74)); l=mix(44.2,LC,max(0,t)**.92); on=[.12*math.sin(i*1.1+f*.8)*(1-max(0,t)) for i in range(24)]; C.livello(l,on); galleggia(Z,max(l,58.5)); j.hide_render=not(3<f<20)
    return dict(n=80,anim=anim,camp=8,lastra=40,mobili=[C.F.o,C.o,j]+Z.oggetti('wc.galleggiante'),mar=.02)
@ripresa
def f01_asciutto():
    Z,_=bagno_wc(CW_VASO); Z.mostra('wc.acqua',False); acqua_dentro(Z,23.2); T=bvh_di(Z.O['wc']); m,n=mat('carta_f',c=(.42,.62,.80),r=.9); tc=n('ShaderNodeTexCoord'); v=n('ShaderNodeTexVoronoi',{'Vector':tc.outputs['Object'],'Scale':9.0}); b=n('ShaderNodeBump',{'Height':v.outputs[0],'Strength':.3,'Distance':.03}); n.su('Normal',b.outputs[0]); X=np.linspace(-5,5,22); Y=np.linspace(36.6,26.4,22); W_=[]
    for y in Y:
        for x in X: h,nn,_,_=T.ray_cast(v3(86+x,y,38),Vector((0,1,0)),10); W_.append(tuple(h+Vector((0,-1,0))*.012) if h else tuple(v3(86+x,y,24)))
    A0=np.array(W_); o=oggetto('foglio',W_,[(j*22+i,j*22+i+1,(j+1)*22+i+1,(j+1)*22+i) for j in range(21) for i in range(21)],m); o['nome']='carta'; B0=np.array([tuple(v3(86+x*.95,52+(y-31),50+2*math.sin(x*.5))) for y in Y for x in X])
    B0=B0+np.array(v3(-52,22,14))-np.array(v3(0,0,0))
    def anim(f): t=sm(fra(f,1,36)); V=B0*(1-t)+A0*t; V[:,2]+=1.1*math.sin(math.pi*t); o.data.vertices.foreach_set('co',V.astype(np.float32).ravel()); o.data.update()
    return dict(n=44,anim=anim,camp=8,lastra=44,mobili=[o],mar=.03)
@ripresa
def f01_bagno():
    Z,_=bagno_wc(((90,78,300),(85,50,8),50,9,(85,60,17))); return dict(n=1,anim=lambda f:None,camp=20,lastra=60,mobili=[])
exec(compile(open('/home/claude/corso/lezioni/F01/nuove1.py').read(),'/home/claude/corso/lezioni/F01/nuove1.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/F01/nuove9.py').read(),'/home/claude/corso/lezioni/F01/nuove9.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/F01/nuove18.py').read(),'/home/claude/corso/lezioni/F01/nuove18.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/F01/nuove27.py').read(),'/home/claude/corso/lezioni/F01/nuove27.py','exec'),globals())
