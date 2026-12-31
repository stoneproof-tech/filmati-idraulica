
for _p in ('/home/claude/corso/lezioni/A09/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
C2Q=((13,155,44),(.8,149.2,6),47,9,(0,150,7))
@ripresa
def a02_stacca():
    muro_q(C2Q,1.35); Q=Quadro()
    def anim(f): Q.leva(4,1-sm(fra(f,8,20)))
    return dict(n=34,anim=anim,camp=10,lastra=72,mobili=[Q.L[4][3]],mar=.03)
@ripresa
def a02_blocca():
    muro_q(((17,150,56),(5.2,143.3,7),46,9,(8,146,9)),1.35); Q=Quadro(); Q.leva(4,0); B=Blocco_q(Q,4)
    def anim(f): B.posa(sm(fra(f,3,24)),sm(fra(f,26,46)),sm(fra(f,48,68)))
    return dict(n=76,anim=anim,camp=10,lastra=72,mobili=B.oggetti,mar=.03)
def calotta2(Z,k=.83):
    for o in Z.oggetti('boil.calotta'):
        if o.get('stretta'): continue
        o['stretta']=1; o.data=o.data.copy(); M=o.matrix_world.copy() if False else (Z.MW['boil.calotta']@o.matrix_basis); inv=M.inverted()
        for v in o.data.vertices: p=M@v.co; v.co=inv@Vector((p.x*k,p.y,25+(p.z-25)*k))
        o.data.update()
def gruppo_davanti2(Z):
    G=Matrix.Translation((12,0,25))@Matrix.Rotation(math.pi/2,4,'Y')@Matrix.Translation((-12,0,-25)); L=[('gruppo',o) for o in Z.O['gruppo'] if o.name.startswith('gruppo.001')]+[('gruppo.sicurezza',o) for o in Z.O['gruppo.sicurezza']]+[('scarico_sic',o) for o in Z.O['scarico_sic'] if o.name=='scarico_sic']
    for i,o in L:
        if o.type!='MESH' or o.get('girata'): continue
        o['girata']=1; o.data=o.data.copy(); M=Z.MW[i]@o.matrix_basis; inv=M.inverted()
        for v in o.data.vertices: v.co=inv@(G@(M@v.co))
        o.data.update()
    t0=[o for o in Z.O['scarico_sic'] if o.name.startswith('scarico_sic.001')][0]; t=tubo(curva([v3(12,91.7,28),v3(12,84,28),v3(11.2,76,24),v3(6,69.5,11),v3(1,66,4.5),v3(1,66,.2)],.10,.6),.085,18,t0.material_slots[0].material,'scarico_sic_n'); t['nome']=t0.get('nome'); t0.hide_render=True; Z.O['scarico_sic']=[t if o is t0 else o for o in Z.O['scarico_sic']]; bpy.context.view_layer.update(); W=t.matrix_world.copy(); t.parent=Z.P['scarico_sic']; t.matrix_parent_inverse=Z.P['scarico_sic'].matrix_world.inverted(); t.matrix_world=W; t.hide_render=Z.P['scarico_sic'].hide_render or any(o.hide_render for o in Z.O['scarico_sic'] if o is not t)
def boiler2(cam,aperto=True,via=(),stretta=.83):
    Z=importa('I01',togli=('telo','secchio'),nomi={'muro':'piastrelle','muro_lato':'piastrelle'}); luce_bagno(forza=.62); [Z.mostra(i,False) for i in (('boil.calotta','boil.vite_calotta') if aperto else ())+via if i in Z.P]; calotta2(Z,stretta); [Z.mostra(i,False) for i in ('boil.morsetti','boil.termostato','boil.riarmo') if stretta<.8 and i in Z.P]; gruppo_davanti2(Z); torcia_luce((cam[0][0]*.8,cam[0][1]-6,cam[0][2]+20),cam[1],34); cam_cm(*cam); return Z
@ripresa
def a02_tester():
    Z=boiler2(((26,82,84),(-2,102,20),44,9,(0,108,24))); p=in_cm(Z.centro('boil.morsetti')); O,posa=tester_su(p,'0 V')
    def anim(f): e=1-sm(fra(f,4,34)); posa((p[0]-3*e,p[1]-1.0-13*e,p[2]+.6+9*e))
    return dict(n=44,anim=anim,camp=10,lastra=72,mobili=O,mar=.03)
def giallo2(S):
    g,_=mat('gas_t',c=(.80,.52,.02),r=.40,coat=.2); 
    for o in bpy.data.objects:
        if o.get('nome')=='tubo_acqua' or o.name.startswith('tubo_acqua'): o.material_slots[0].link='OBJECT'; o.material_slots[0].material=g; o['nome']='tubo_gas'
        if o.get('nome')=='valvola_generale': o['nome']='valvola_gas'
    A3,c3=attrezzo('levag9'); c3.matrix_basis=W0.copy(); bpy.data.objects.remove(S.leva); S.leva=fondi9(A3.oggetti('a.levag9'),'leva_gas'); S.posa(0); return S
@ripresa
def a02_gas():
    S=generale(((17,113,57),(1.2,99.8,5.5),50,8,(0,98,7)),contatore=False); cala5(); giallo2(S)
    def anim(f): S.posa(sm(fra(f,8,34)))
    return dict(n=44,anim=anim,camp=8,lastra=60,mobili=[S.leva],mar=.03)
def finestra2(cam):
    luce_stanza('apartment',200,.42,[('sole',v3(40,260,-160),v3(-20,60,120),(4,4),3000,(1,.96,.88)),('riempi',v3(-120,190,160),v3(0,140,0),(8,8),700,(1,.98,.95))]); mu,n=mat('muro_f',c=(.72,.68,.60),r=.9); t=n('ShaderNodeTexNoise',{'Scale':14.0,'Detail':6.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.12,'Distance':.02}); n.su('Normal',b.outputs[0]); ci,k=mat('cielo2',c=(0,0,0),r=1.); g=k('ShaderNodeNewGeometry'); x=k('ShaderNodeSeparateXYZ',{0:g.outputs['Position']}); q=k('ShaderNodeValToRGB',{0:k('ShaderNodeMapRange',{'Value':x.outputs[2],'From Min':6.,'From Max':24.}).outputs[0]}); e=q.color_ramp.elements; e[0].color=(.62,.78,.95,1); e[1].color=(.22,.46,.86,1); k.su('Emission Color',q.outputs[0]); k.b.inputs['Emission Strength'].default_value=1.5
    for x0,x1,y0,y1 in ((-260,-62,0,270),(62,260,0,270),(-62,62,0,88),(-62,62,222,270)): scat('muro',x0,x1,y0,y1,-24,0,mu,.0)
    scat('cielo',-300,300,-60,400,-92,-90,ci,.0); bi,_=mat('inf2',c=(.82,.81,.78),r=.32,coat=.3); ve,m=mat('vet2',c=(1,1,1),r=.0); m.b.inputs['Transmission Weight'].default_value=1.; m.b.inputs['IOR'].default_value=1.02; ma,_=mat('man2',c=(.60,.60,.62),m=1.,r=.25); lg=legno_c('dav2',(.50,.46,.40),(.62,.58,.50),0,.4,.1)
    for a in ((-62,-57,88,222),(57,62,88,222)): scat('finestra',*a,-14,-6,bi,.4)
    for a in ((-57.6,57.6,88.05,93),(-57.6,57.6,217,221.95)): scat('finestra',*a,-13.9,-6.1,bi,.4)
    scat('davanzale',-68,68,84,88,-16,10,lg,.5); A=[]
    for s_ in (-1,1):
        w=57.; L=[]
        for x0,x1,y0,y1,sp in ((0,6,0,124,.42),(w-6,w,0,124,.42),(5.4,w-5.4,.05,6,.41),(5.4,w-5.4,118,123.95,.41)): o=scatola('finestra',((x0+x1)/2*K*-s_,0,(y0+y1)/2*K),((x1-x0)*K,sp,(y1-y0)*K),bi,.05); L.append(o)
        L.append(scatola('vetro_f',(w/2*K*-s_,0,62*K),((w-10)*K,.05,114*K),ve,.0)); g_=gruppo_t(L,None); [o.__setitem__('nome','finestra') for o in L]
        if s_>0: h=scatola('finestra',(-(w-3)*K,-.42,60*K),(.16,.10,1.3),ma,.04); h.parent=g_; h['nome']='maniglia'; L.append(h)
        A.append((g_,s_,L))
    def apri(k): [setattr(g_,'matrix_world',Matrix.Translation(v3(s_*57,93,-5))@Matrix.Rotation(s_*math.radians(96)*k*1,4,'Z')) for g_,s_,_ in A]
    apri(0.); cam_cm(*cam); return apri,[o for _,_,L in A for o in L]
@ripresa
def a02_finestra():
    apri,O=finestra2(((38,166,250),(0,152,0),40,10,(0,150,-4)))
    def anim(f): apri(sm(fra(f,6,44)))
    return dict(n=54,anim=anim,camp=10,lastra=64,mobili=O,mar=.04)
@ripresa
def a02_luce():
    muro_q(((9,151.4,36),(0,149.6,0),50,9,(0,150,1.4)),1.25); A_,c=attrezzo('placca9'); c.matrix_basis=W0@Matrix.Translation((0,150,0)); [o.__setitem__('nome','interruttore_luce') for o in A_.oggetti('a.placca9')]; return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
class Rilevatore2:
    def __init__(s,x,y,z=0.):
        bi,_=mat('ril2',c=(.86,.86,.84),r=.35,coat=.2); ne,_=mat('nero12',c=(.02,.02,.02),r=.5); s.r,n=mat('spi2',c=(.6,.02,.01),r=.3); n.su('Emission Color',(1.,.04,.02,1)); s.n=n; lc,_=mat('lcd2',c=(.10,.13,.11),r=.2,coat=.5); B=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.pi/2,4,'X'); O=[cil('rilevatore',[(.001,0),(6.2,0),(6.6,.5),(6.6,2.4),(6.0,3.3),(.001,3.6)],bi,72),cil('rilevatore',[(.001,3.55),(.45,3.55),(.45,3.75),(.001,3.85)],s.r,24)]
        O[0].matrix_world=B; O[1].matrix_world=B@Matrix.Translation((2.8*K,2.2*K,-.03)); 
        for i in range(-3,4): q=scatola('rilevatore',(0,0,0),(.03,.36,.02),ne); q.matrix_world=B@Matrix.Translation(((i*.62-1.6)*K,2.2*K,3.5*K)); O.append(q)
        d=scatola('rilevatore',(0,0,0),(.62,.30,.03),lc,.01); d.matrix_world=B@Matrix.Translation((0,-1.0*K,3.56*K)); O.append(d); t,_=mat('num2',c=(.9,.1,.05),r=.4); O.append(testo12('CO  85',.13,t,B@Matrix.Translation((0,-1.0*K,3.76*K)),'rilevatore')); O.append(testo12('ALLARME',.055,ne,B@Matrix.Translation((0,-3.6*K,3.40*K)),'rilevatore')); s.O=O; [o.__setitem__('nome','rilevatore') for o in O]
    def spia(s,k): s.n.b.inputs['Emission Strength'].default_value=30.*k
@ripresa
def a02_co():
    muro_q(((10,153,40),(0,149.5,0),50,9,(0,150,3))); R_=Rilevatore2(0,150); l=luce_p((2.8,152.2,8),0.,(1,.10,.05),.05)
    def anim(f): k=1. if (f%16)<8 else 0.; R_.spia(k); l.data.energy=3.*k
    return dict(n=48,anim=anim,camp=10,lastra=64,mobili=[R_.O[1],R_.O[0]],mar=.04)
def pagina2(p,titolo,righe,timbro=None,W=1000,H=1414):
    s,c=tela(W,H); c.set_source_rgb(.10,.22,.45); c.rectangle(0,0,W,26); c.fill(); y=150
    for t in titolo: scrivi_c(c,t,W/2,y,52,b=True,centro=True); y+=66
    c.set_source_rgb(.55,.55,.55); c.set_line_width(3); c.move_to(120,y-10); c.line_to(W-120,y-10); c.stroke(); y+=60
    for r in righe:
        if isinstance(r,tuple): scrivi_c(c,r[0],110,y,32,b=True); scrivi_c(c,r[1],430,y,36,(.02,.05,.38),True,'Comic Relief'); c.set_source_rgb(.7,.7,.7); c.set_line_width(2); c.move_to(420,y+14); c.line_to(W-110,y+14); c.stroke(); y+=84
        else: scrivi_c(c,r,110,y,30); y+=52
    if timbro:
        c.save(); c.translate(W-290,H-230); c.rotate(-.18); c.set_source_rgba(.08,.18,.55,.82); c.set_line_width(7); c.new_path(); c.arc(0,0,120,0,2*math.pi); c.stroke(); c.set_line_width(3); c.arc(0,0,96,0,2*math.pi); c.stroke(); c.select_font_face('DejaVu Sans',ca.FONT_SLANT_NORMAL,ca.FONT_WEIGHT_BOLD); c.set_font_size(30); e=c.text_extents(timbro); c.move_to(-e[2]/2,10); c.show_text(timbro); c.restore()
    s.write_to_png(p); return p
def firma_c(c,x,y): pass
@ripresa
def a02_dico():
    banco_b(((.8,27,21),(.8,-8.9,2.6),43,11,(0,-8.8,2.5)),False); p=pagina2('/tmp/dico2.png',('DICHIARAZIONE','DI CONFORMITÀ'),['dell’impianto alla regola dell’arte','(decreto 37 del 2008)','',('Impresa','Rossi Impianti'),('Impianto','acqua del bagno'),('Casa di','Bianchi Anna'),('Materiali','elenco allegato'),('Schema','allegato'),('Data','24 dicembre'),('Firma','responsabile tecnico')],'IMPRESA'); a_terra(piano_img(p,17.,24.,'dico2'),0,-8.93,2.2,-3); A_,c=attrezzo('pennarello'); c.matrix_basis=W0@Matrix.Translation((11.2,-8.3,9.0))@Matrix.Rotation(math.radians(-24),4,'Y')@Matrix.Rotation(math.radians(-90),4,'X'); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def a02_112():
    s,c=tela(620,1290,(.07,.09,.13)); scrivi_c(c,'Emergenza',310,300,60,(.85,.87,.9),False,centro=True); scrivi_c(c,'112',310,560,250,(1,1,1),True,centro=True); scrivi_c(c,'dove siamo · che cosa è successo',310,690,30,(.75,.78,.82),centro=True); scrivi_c(c,'quante persone',310,740,30,(.75,.78,.82),centro=True); c.set_source_rgb(.10,.68,.25); c.new_path(); c.arc(310,1030,86,0,2*math.pi); c.fill(); scrivi_c(c,'CHIAMA',310,1190,36,(.85,.87,.9),centro=True); s.write_to_png('/tmp/tel2.png'); banco_b(((1,22,17),(0,-8.9,1.0),46,11,(0,-8.6,1)),False); n_,_=mat('tel_n',c=(.02,.02,.022),r=.25,coat=.4); a=scatola('telefono',v3(0,-8.6,1),(.78,1.62,.08),n_,.05); a['nome']='telefono'; o=a_terra(piano_img('/tmp/tel2.png',7.2,15.0,'telefono',.25,0.,.9),0,-8.17,1); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def a02_caldaia(): Z=importa('I09',togli=('telo',),nomi={'muro':'piastrelle','muro_lato':'piastrelle'}); luce_bagno(forza=.62); Z.mostra('cald.mantello',True); cam_cm((46,146,176),(1.5,131,14),34,9,(0,135,25)); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
exec(compile(open('/home/claude/corso/lezioni/A02/vere.py').read(),'vere.py','exec'),globals())

exec(compile(open('/home/claude/corso/lezioni/A02/nuove2.py').read(),'/home/claude/corso/lezioni/A02/nuove2.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/A02/nuove9.py').read(),'/home/claude/corso/lezioni/A02/nuove9.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/A02/nuove18.py').read(),'/home/claude/corso/lezioni/A02/nuove18.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/A02/nuove27.py').read(),'/home/claude/corso/lezioni/A02/nuove27.py','exec'),globals())
