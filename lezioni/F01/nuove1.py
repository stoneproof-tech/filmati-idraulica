
exec(compile(open('/home/claude/corso/lezioni/comuni/spaccato.py').read(),'spaccato.py','exec'),globals())
_ev1=__import__('os').environ.get
CW_FRO=eval(_ev1('CAMF','((124,92,104),(85.2,59.6,7),56,9,(84,60,10))')); CW_SIN=eval(_ev1('CAMS','((104,82,84),(74.2,63.2,7.5),66,9,(72,63,9))')); CW_VAL=eval(_ev1('CAMVA','((110,88,98),(71.6,64.2,7.5),60,9,(71,63,9))'))
def _attacca(Z,i,O,nome):
    bpy.context.view_layer.update(); p=Z.P[i]; I=p.matrix_world.inverted()
    for o in O: M=o.matrix_world.copy(); o.parent=p; o.matrix_parent_inverse=Matrix.Identity(4); o.matrix_basis=I@M; o['nome']=nome; Z.O[i].append(o)
def asta_livello(Z):
    pl=mat('asta_pl',c=(.74,.74,.72),r=.42)[0]; bl_=next((s.material for o in Z.O['wc.galleggiante'] for s in o.material_slots if s.material),None) or mat('gal_bl',c=(.03,.13,.55),r=.4)[0]; gr=mat('fermo_v',c=(.80,.42,.04),r=.4)[0]
    B=[bl('x',68.6,75.0,70.5,71.25,9.75,10.5,pl,.14),bl('x',68.6,70.6,70.5,71.25,8.6,10.0,pl,.1),bl('x',73.5,75.0,70.5,71.25,7.1,10.4,pl,.14)]; _attacca(Z,'wc.carico',B,'carico')
    V=[tubo_s([(74.2,62.2,8),(74.2,56.6,8)],.27,.1,pl,'x',cavo=False,n=20),torn_s('x',[(0,56.1),(.62,56.1),(.70,56.25),(.70,56.6),(0,56.7)],pl,(74.2,0,8),n=28)]; _attacca(Z,'wc.vite_livello',V,'vite_livello')
    F=[torn_s('x',[(.28,65.45),(.95,65.45),(1.0,65.6),(1.0,66.2),(.9,66.35),(.28,66.35)],gr,(74.2,0,8),n=6)]; _attacca(Z,'wc.carico',F,'vite_livello'); Z.fermo=F[0]; Z.fermo0=F[0].matrix_basis.copy()
    G=[scava(bl('x',72.3,75.2,64.5,65.3,7.2,8.8,bl_,.12),[tubo_s([(74.2,60,8),(74.2,70,8)],.42,.1,pl,'t',cavo=False,n=20)])]; _attacca(Z,'wc.galleggiante',G,'galleggiante')
_bagno_wc1=bagno_wc
def bagno_wc(cam=None,coperchio=True,pulsante=True,taglio=None,**k):
    Z,S=_bagno_wc1(cam,coperchio,pulsante,taglio,**k)
    if taglio=='fronte': asta_livello(Z)
    return Z,S
def galleggia(Z,liv): Z.muovi('wc.galleggiante',su=(0,max(-7.4,min(0,liv-LC)),0))

def gomma_vecchia():
    m,n=mat('gomma_vec2',c=(.26,.045,.030),r=.42); P=n('ShaderNodeTexCoord').outputs['Object']; a=n('ShaderNodeTexNoise',{'Vector':P,'Scale':2.6,'Detail':6.,'Roughness':.62}); b=n('ShaderNodeTexNoise',{'Vector':P,'Scale':17.,'Detail':5.,'Roughness':.7}); s=n('ShaderNodeMath',{0:a.outputs[0],1:.72},operation='MULTIPLY'); s2=n('ShaderNodeMath',{0:b.outputs[0],1:.28},operation='MULTIPLY'); t=n('ShaderNodeMath',{0:s.outputs[0],1:s2.outputs[0]},operation='ADD'); k=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=k.color_ramp.elements; e[0].position=.535; e[0].color=(0,0,0,1); e[1].position=.60; e[1].color=(1,1,1,1)
    d=n('ShaderNodeTexNoise',{'Vector':P,'Scale':1.3,'Detail':3.}); g=n('ShaderNodeMix',{'A':(.29,.050,.033,1),'B':(.15,.035,.028,1)},data_type='RGBA'); n.t.links.new(d.outputs[0],g.inputs[0]); x=n('ShaderNodeMix',{'B':(.60,.57,.50,1)},data_type='RGBA'); n.t.links.new(k.outputs[0],x.inputs[0]); n.t.links.new(g.outputs[2],x.inputs[6]); n.su('Base Color',x.outputs[2]); r=n('ShaderNodeMapRange',{'Value':k.outputs[0],'To Min':.40,'To Max':.92}); n.su('Roughness',r.outputs[0]); h=n('ShaderNodeMath',{0:k.outputs[0],1:b.outputs[0]},operation='MULTIPLY'); q=n('ShaderNodeBump',{'Height':h.outputs[0],'Strength':.9,'Distance':.05}); n.su('Normal',q.outputs[0]); return m
def salda(o):
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.update()
def foro_parete(Z):
    bpy.context.view_layer.update()
    for o in Z.O['wc.cassetta']:
        X=[(o.matrix_world@v.co).x/K for v in o.data.vertices]
        if max(X)-min(X)<2 and min(X)<70: salda(o); scava(o,[tubo_s([(60,72,8),(70,72,8)],1.12,.1,mat('cer_b',c=(.55,.55,.53),r=.25)[0],'t',cavo=False,n=48)]); o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons))
def buco_scarico(Z):
    L=mat('cer_b',c=(.55,.55,.53),r=.25)[0]; bpy.context.view_layer.update()
    for o in Z.O['wc.cassetta']:
        P=[(o.matrix_world@v.co) for v in o.data.vertices]
        if max(q.z for q in P)/K<43: salda(o); scava(o,[tubo_s([(85,38,8),(85,50,8)],3.3,.1,L,'t',cavo=False,n=72)]); o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons))
    for o in Z.O['wc.base_campana']: salda(o); scava(o,[tubo_s([(85,38,8),(85,44.2,8)],3.28,.1,L,'t',cavo=False,n=72)])
    a=torn_s('canale_c',[(3.32,42.3),(3.27,42.3),(3.1,40.36),(3.32,40.36)],L,(85,0,8),n=72); a['nome']='sede'; b=torn_s('canale_c',[(0,40.45),(3.3,40.45),(3.3,40.35),(0,40.35)],mat('buio_c',c=(.012,.012,.012),r=.95)[0],(85,0,8),n=48); b['nome']='sede'
@ripresa
def f01_sede():
    Z,_=bagno_wc(CW_GIU,coperchio=False,pulsante=False); senza_acqua(Z); Z.mostra('wc.campana',False); Z.mostra('wc.guarnizione',False); buco_scarico(Z); torcia_luce((90,150,20),(85,43,8.5),40); K_=Croste(giro_punti((85,45.62,8),3.3,4.15,150,3)+giro_punti((85,43.0,8),4.3,5.6,60,5),(.10,.34)); A_,c=attrezzo('spugna')
    def anim(f): e=sm(fra(f,0,16)); u=sm(fra(f,60,86)); a=min(60,max(0,f-16))*.34 if f<76 else 60*.34; r_=2.7*(1-u); c.matrix_basis=W0@Matrix.Translation((85+r_*math.cos(a)*e+(1-e)*24+u*26,45.6+(1-e)*20+u*22,8+r_*math.sin(a)*e))@Matrix.Rotation(-a*.5,4,'Y')@Matrix.Diagonal((.62,.8,.62,1)); K_.metti(1-sm(fra(f,20,58)))
    return dict(n=90,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.spugna')+K_.oggetti,mar=.03)
# ---------- 26/12: il water tagliato di fianco, ma vero: ceramica rotta bianca, muro di mattoni forati con le piastrelle e la malta intorno al tubo, vista di tre quarti ----------
exec(compile(open('/home/claude/corso/lezioni/comuni/bagno_tagliato.py').read(),'bagno_tagliato.py','exec'),globals())
CW_LV=eval(_ev1('CAML','((228,90.5,84),(85,47,18.5),50,11,(85,46,14))'))
def luce_area(nome,p,verso,dim,w,c):
    l=bpy.data.lights.new(nome,'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=dim; l.energy=w; l.color=c; o=bpy.data.objects.new(nome,l); o.location=p; o.rotation_euler=(Vector(verso)-Vector(p)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); o.visible_camera=False; o.visible_glossy=False; return o
def ceramica_rotta(): return m_spac('cer_rotta',(.60,.525,.43),(.66,.59,.50),.9,5.,.25,.01)
def _opaco(nome,m2):
    v=bpy.data.materials.get(nome)
    if v: [setattr(s,'material',m2) for o in bpy.data.objects for s in o.material_slots if s.material==v]
def gira_nel_muro(O,x=XW,z=0.):
    bpy.context.view_layer.update(); M=Matrix.Translation((x*K,-z*K,0))@Matrix.Rotation(math.radians(90),4,'Z')
    for o in O: o.matrix_world=M@o.matrix_world
def muro_dietro_wc(yt=18.,r=7.0,y0=-18.1,y1=96.,z0=-176.):
    O=muro_vero(y0,y1,z0); L_=M_LAT(); fora(O,lambda: tubo_s([(-1,yt,0),(14,yt-.1,0)],r,.1,L_,'t',cavo=False),-1,14,yt-r,yt+r,-r,1); O.append(tubo_arco([(.95,yt,0),(12.08,yt-.1,0)],r-.02,r-.02-5.60,M_MALTA(),'muro',180,360)); gira_nel_muro(O); return O
XCW=-20.9
def colonna_wc(S,disegna=True):
    P=S.P; S.col=Canale(P,[(XCW,94,5.0,5.0),(XCW,-40,5.0,5.0)],60)
    if not disegna: return
    pv=mat('pvc_ar',c=(.72,.26,.07),r=.38)[0]; pt=tinta_taglio('pvc_ar_t',(.92,.40,.12)); S.col.pezzo(pv,pt,.32,nome='colonna',lati=(0,0),fuori_m=pv)
    [polig(P,Q,pt,-.01,'colonna') for Q in ([(XCW-5.32,-40),(XCW-5,-40),(XCW-5,94),(XCW-5.32,94)],[(XCW+5,-40),(XCW+5.32,-40),(XCW+5.32,12.7),(XCW+5,12.7)],[(XCW+5,22.95),(XCW+5.32,22.95),(XCW+5.32,94),(XCW+5,94)])]
    anello_x(P,-13.9,17.8,[(5.20,-1.9),(5.85,-1.9),(6.1,-1.6),(6.1,-.4),(5.9,-.1),(5.9,1.5),(5.20,1.5)],pv,'colonna',pt)
    N0=set(bpy.data.objects); cavedio(12.1,42.,-42.1,96,-26.); [torn_s('colonna',[(5.33,a),(5.87,a),(6.07,a+.3),(6.07,b-.6),(6.27,b-.45),(6.27,b),(5.33,b)],pv,(-XCW,0,0),0.,math.pi,64) for a,b in ((25.,31.),(70.,76.))]; gira_nel_muro([o for o in bpy.data.objects if o not in N0])
def cassetta_rotta(Z):
    m=ceramica_rotta(); bpy.context.view_layer.update()
    for o in Z.O['wc.cassetta']+Z.O['wc.coperchio']:
        X=[(o.matrix_world@v.co).x/K for v in o.data.vertices]
        if min(X)>XW: o.hide_render=True; continue
        if max(X)<XW: continue
        salda(o); scava(o,[bl('t',XW,XW+60,20,100,-12,40,m,0)]); o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons))
def wc_vero(cam,coperchio=True,**k):
    if _ev1('INTEROLATO'): return _bagno_wc1(cam,coperchio,True,None)[0],None
    global taglia_a_meta; t0=taglia_a_meta; taglia_a_meta=lambda *a,**q: None
    try: Z,S=_bagno_wc1(cam,coperchio,True,'lato',**k)
    finally: taglia_a_meta=t0
    Z.mostra('muro',False); Z.mostra('pavimento',False) if False else None; muro_dietro_wc(); colonna_wc(S); cassetta_rotta(Z); m=ceramica_rotta(); _opaco('ceramica_taglio',m); _opaco('pvc_ar_t',mat('pvc_rotto',c=(.78,.33,.10),r=.55)[0]); _opaco('gomma_man_t',mat('gomma_rotta',c=(.05,.05,.052),r=.7)[0])
    luce_area('taglio',v3(205,120,70),v3(85,45,18),(9,9),float(_ev1('LT','650')),(1,.985,.96)); return Z,S
@ripresa
def f01_come():
    Z,S=wc_vero(CW_LV)
    if S is None: return dict(n=1,anim=lambda f:None,camp=10,lastra=48,mobili=[])
    A_=_ev1('SENZAACQUA'); w=None if A_ else AcquaT('f01_come',faccia_tutta(S)); n=math.ceil(SCW['n']/PASSO)
    def anim(f): a=alza_campana(f); Z.muovi('wc.campana',su=(0,a,0)); Z.metti('wc.guarnizione',Matrix.Translation((0,a,0))@Z.MW['wc.guarnizione']); Z.muovi('wc.pulsante',su=(0,-.8*(sm(fra(f,4,9))-sm(fra(f,16,24))),0)); w and w.posa(min(round(f/PASSO),n-1))
    return dict(n=SCW['n'],anim=anim,camp=8,lastra=44,mobili=([w.F.o,w.w.o] if w else [])+Z.oggetti('wc.campana','wc.guarnizione'),mar=.01)
@ripresa
def f01_perde():
    Z,S=wc_vero(CW_LV); A_=_ev1('SENZAACQUA'); w=None if A_ else AcquaT('f01_per',faccia_tutta(S)); C=Cassa(Z,'lato',S.P); C.livello(LC); C.F.o.location=S.P.asse(S.P.d)*.001; n=math.ceil(PER/PASSO)
    def anim(f): w and w.posa(min(round(f/PASSO),n-1))
    return dict(n=PER,anim=anim,camp=8,lastra=44,mobili=[w.F.o,w.w.o] if w else [],mar=.01)

def faccia_tutta(S): S.FT=Faccia(S.P,-27,64,2,74,.06); return S.FT
_zt1=zona_tutta
def zona_tutta(S,F): z=_zt1(S,F); return np.maximum(z,F.zona(S.col.quadri())) if hasattr(S,'col') else z
def _campo_c(S): return lambda u,v,d: np.maximum(campo_wc(S,u,v,d),S.col.campo(u,v,np.abs(d)))
_lo=lambda A,B: (tuple(min(A[i],B[i]) for i in range(3)),tuple(max(A[i],B[i]) for i in range(3)))
def acqua_come():
    Z,S=_bagno_wc1(taglio='lato'); acqua_vaso(S); colonna_wc(S,False); C=Cassa(Z,'lato',S.P); P=S.P; n=math.ceil(SCW['n']/PASSO); A,B=_lo(P(-26.6,2.,18.2),P(64,72,-1.7)); fl=FX.Flusso('f01_come',A,B,dx=.043,passi=2*n-1,assesta=6,ss=4,flip=.90,nmax=1400000); fl.forma(solido_taglio(P,_campo_c(S)))
    V,F=tornio([(.001,0),(.36,0),(.36,2.66),(.001,2.66)],40); fl.corpo((np.array(V),[tuple(f) for f in F]),lambda k: Matrix.Translation(v3(XW,42.75+alza_campana(k/2*PASSO),8)),spess=.004)
    def dove(B_): u,v,d=P.dentro(B_); return ((v>43.3)&(v<LC)&(u<15)&(u>0))|((v<23.2)&(u>18.6))
    fl.riempi(A,B,dove); a,b=_lo(P(-26.6,0,16),P(-15.7,5.5,-1)); fl.buco(a,b); a,b=_lo(P(33,11,16),P(22,24,-1)); fl.freno(a,b,2.0); fl.lancia(); os.environ.get('SOLO') or pelli_taglio('f01_come',faccia_tutta(S),zona_tutta(S,S.FT))
def acqua_perde():
    Z,S=_bagno_wc1(taglio='lato'); acqua_vaso(S); colonna_wc(S,False); P=S.P; n=math.ceil(PER/PASSO); A,B=_lo(P(-26.6,2.,9.0),P(52,43.2,-1.6)); fl=FX.Flusso('f01_per',A,B,dx=.037,passi=2*n-1,assesta=6,ss=4,flip=.86,ade=95.,nmax=700000); fl.forma(solido_taglio(P,_campo_c(S)))
    def dove(B_): u,v,d=P.dentro(B_); return (v<23.25)&(u>18.6)
    fl.riempi(A,B,dove); fl.fonte(tuple(P(10.2,42.3,.6)),.062,(0,0,-3.0),da=8,a=1e6,apre=10,agita=.03); a,b=_lo(P(-26.6,0,9),P(-15.7,5.5,-1)); fl.buco(a,b); fl.lancia(); os.environ.get('SOLO') or pelli_taglio('f01_per',faccia_tutta(S),zona_tutta(S,S.FT))
R_ACQUA.update(f01_come=acqua_come,f01_per=acqua_perde)
