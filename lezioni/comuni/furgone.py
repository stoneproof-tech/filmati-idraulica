
if 'Figura' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/tavolo.py').read(),'tavolo.py','exec'),globals())
_LIB={}
def _vivo_f(o):
    try: return o.name in bpy.data.objects
    except ReferenceError: return False
def pezzo_f(tipo,nome,colore=None):
    if tipo not in _LIB or not all(_vivo_f(o) for o in _LIB[tipo]): A_,c=attrezzo(tipo); L=A_.oggetti('a.'+tipo); _LIB[tipo]=L; [setattr(o,'hide_render',True) for o in L]
    g=bpy.data.objects.new('g_'+tipo,None); bpy.context.scene.collection.objects.link(g); O=[]
    for o in _LIB[tipo]:
        q=bpy.data.objects.new(nome,o.data); bpy.context.scene.collection.objects.link(q); q.parent=g; q['nome']=nome; q.hide_render=False; O.append(q)
        for i,s in enumerate(o.material_slots): q.material_slots[i].link='OBJECT'; q.material_slots[i].material=s.material
    if colore: m=__import__('importa').materiale(dict(n='plastica9',c=colore)); O[0].material_slots[0].material=m
    return g,O
def m_compensato(nome='comp_f'): return legno_c(nome,(.47,.35,.215),(.60,.47,.32),0,.55,.05)
def m_fenolico():
    m=bpy.data.materials.get('feno_f')
    if m: return m
    m,n=mat('feno_f',c=(.085,.054,.036),r=.42); o=n('ShaderNodeNewGeometry').outputs['Position']; v=n('ShaderNodeTexVoronoi',{'Vector':o,'Scale':7.,'Randomness':0.}); h=n('ShaderNodeMapRange',{'Value':v.outputs[0],'From Min':.25,'From Max':.42}); t=n('ShaderNodeTexNoise',{'Vector':o,'Scale':.7,'Detail':7.,'Roughness':.65}).outputs[0]; c=n('ShaderNodeValToRGB',{0:t}); e=c.color_ramp.elements; e[0].position=.40; e[0].color=(.060,.038,.026,1); e[1].position=.68; e[1].color=(.150,.105,.075,1); n.su('Base Color',c.outputs[0]); b=n('ShaderNodeBump',{'Height':h.outputs[0],'Strength':.35,'Distance':.02}); n.su('Normal',b.outputs[0]); r=n('ShaderNodeMapRange',{'Value':t,'From Min':.35,'From Max':.65,'To Min':.34,'To Max':.60}); n.su('Roughness',r.outputs[0]); return m
def furgone(cam=((22,122,292),(0,83,-60),33,10,(0,70,-60)),luce=1.):
    luce_stanza('apartment',150,.80,[('fuori',v3(-150,330,320),v3(0,60,0),(16,16),8600*luce,(1,.98,.95)),('dentro',v3(0,171,-110),v3(0,0,-110),(1.0,16),760*luce,(.97,.985,1)),('riempi',v3(200,200,300),v3(0,60,-60),(12,12),2600*luce,(.95,.97,1))])
    bi,n=mat('car_b',c=(.80,.81,.82),r=.20,coat=.8); la,_=mat('lam_i',c=(.66,.67,.67),r=.42); ne,_=mat('par_f',c=(.03,.03,.033),r=.5); gu,_=mat('guar_f',c=(.018,.018,.02),r=.62); co=m_compensato(); fe=m_fenolico(); al,_=mat('alu_f',c=(.70,.71,.72),m=1.,r=.34); vi,_=mat('vit_f',c=(.60,.60,.60),m=1.,r=.35); O=[]
    def S(nome,x0,x1,y0,y1,z0,z1,m,sm_=.4): o=scat(nome,x0,x1,y0,y1,z0,z1,m,sm_); O.append(o); return o
    S('furgone',-86,86,-3,0,-262,-1,fe,.0); S('furgone',-86,86,-1.2,.5,-3.2,-.4,al,.3)
    for s_ in (-1,1):
        S('furgone',min(s_*85,s_*88),max(s_*85,s_*88),0,178,-262,0,la,.3)
        for z in (-3,-64,-127,-190,-258): a,b=sorted((s_*85,s_*82.6)); S('furgone',a,b,0,178,z-3.2,z+3.2,la,.8)
        for z in (-33.5,-95.5,-158.5,-224):
            for y0,y1 in ((3,84),(90,168)):
                a,b=sorted((s_*85,s_*83.6)); S('furgone',a,b,y0,y1,z-26.5,z+26.5,co,.25)
                for zz in (-23,23):
                    for yy in (y0+5,y1-5): o=cil('vite_f',[(.001,0),(.62,0),(.55,.12),(.001,.16)],vi,14); o.matrix_world=Matrix.Translation(v3(s_*83.55,yy,z+zz))@Matrix.Rotation(-s_*math.pi/2,4,'Y'); o['nome']='furgone'; O.append(o)
    S('furgone',-88,88,178,181,-262,0,la,.3); S('furgone',-88,88,0,181,-265,-262,la,.3); [S('furgone',-84,84,174.6,178,z-3,z+3,la,.8) for z in (-3,-64,-127,-190)]; S('furgone',-78,78,8,168,-262,-260.6,co,.3)
    led,n=mat('led_f',c=(1,1,1)); n.su('Emission Color',(.96,.98,1,1)); n.b.inputs['Emission Strength'].default_value=5.; S('furgone',-46,46,176.4,177.6,-98,-95,led,.3); S('furgone',-48,48,177.2,178,-99,-94,al,.3)
    S('furgone',-101,-88,-22,192,-20,4,bi,2.5); S('furgone',88,101,-22,192,-20,4,bi,2.5); S('furgone',-101,101,181,194,-20,4,bi,2.5); S('furgone',-103,103,-26,-3.4,-10,9,ne,2.5)
    g=tubo(curva([v3(-86.5,-1,4.4),v3(-86.5,179.5,4.4),v3(86.5,179.5,4.4),v3(86.5,-1,4.4)],.35,.05) if 'curva' in globals() else [v3(-86.5,-1,4.4),v3(-86.5,179.5,4.4),v3(86.5,179.5,4.4),v3(86.5,-1,4.4)],.12,14,gu,'guarn_f'); g['nome']='furgone'; O.append(g)
    for x in (-94.6,94.6): c,L=pezzo_f('fanale9','furgone'); c.matrix_world=W0@Matrix.Translation((x,46,4.2)); O+=L
    for s_ in (-1,1):
        c,L=pezzo_f('portai9','porta_f'); c.matrix_world=W0@Matrix.Translation((s_*100.5,86,5.5))@Matrix.Rotation(math.radians(-s_*68),4,'Y')@(Matrix.Identity(4) if s_>0 else Matrix.Diagonal((-1,1,1,1))); O+=L
    scat('strada',-900,900,-62,-60,-300,1200,mat('asf_f',c=(.10,.10,.105),r=.9)[0],.0); cam_cm(*cam); return O
def scaffale_f(lato,ripiani=(6,58,108),z0=-246,z1=-34,prof=36):
    zi,n=mat('zin_f',c=(.56,.57,.58),m=1.,r=.38); t=n('ShaderNodeTexVoronoi',{'Vector':n('ShaderNodeNewGeometry').outputs['Position'],'Scale':1.6}); r=n('ShaderNodeMapRange',{'Value':t.outputs['Color'],'To Min':.28,'To Max':.50}); n.su('Roughness',r.outputs[0]); O=[]; x0,x1=(-82.4,-82.4+prof) if lato<0 else (82.4-prof,82.4); xf=x1 if lato<0 else x0
    for y in ripiani: O.append(scat('scaffale',x0,x1,y+1.2,y+1.6,z0,z1,zi,.05)); a,b=sorted((xf,xf-(.4 if lato<0 else -.4))); O.append(scat('scaffale',a,b,y-2.2,y+1.6,z0,z1,zi,.08)); O.append(scat('scaffale',x0,x1,y-2.2,y+1.6,z1-.4,z1,zi,.08)); a,b=sorted((xf,xf-(.3 if lato<0 else -.3))); O.append(scat('scaffale',a,b,y+1.6,y+5.2,z0,z1,zi,.08))
    for z in (z0+4,(z0+z1)/2,z1): c,L=pezzo_f('monta9','scaffale'); c.matrix_world=W0@Matrix.Translation((xf+(.3 if lato<0 else -.3),0,z+.3))@(Matrix.Diagonal((-1,1,1,1)) if lato<0 else Matrix.Identity(4)); O+=L
    return O
CASS=(('RACCORDI 16','#2a5a9c'),('RACCORDI 20','#2a5a9c'),('RAME','#c1601f'),('SCARICHI 40','#7b7f83'),('SCARICHI 50','#7b7f83'),('FLESSIBILI','#b02a1c'),('VALVOLE','#b02a1c'),('GUARNIZIONI','#2f7a3c'),('SIFONI','#7b7f83'),('SILICONE','#d8a11c'),('COLLARI','#2f7a3c'),('STRACCI',None))
def etichetta_f(testo,w,h,nome):
    F=Figura('et_'+testo,640,int(640*h/w)); I=Image.new('RGB',(640,int(640*h/w)),(244,242,234)); d=ImageDraw.Draw(I); H=I.size[1]; d.rounded_rectangle((8,8,632,H-8),16,outline=(40,44,48),width=5); s=min(int(H*.46),int(800/max(6,len(testo)))); d.text((320,H/2),testo,font=car('uib',s),fill=(22,24,26),anchor='mm'); F.metti(I,'c'); m,n=mat('et_'+testo,r=.55); t=F.nodo(n('ShaderNodeTexImage',extension='EXTEND')); n.su('Base Color',t.outputs[0]); p=piano_foto(nome,w,h,.4,0.,m); p['nome']=nome; return p
def cassetta_f(testo,c,nome='cassetta_f',w=40.,h=26.,d=30.,lato=0,tipo=None):
    G=bpy.data.objects.new('cas_f',None); bpy.context.scene.collection.objects.link(G); tipo=tipo or ('carto9' if c is None else 'cass9'); g,L=pezzo_f(tipo,nome,c); g.parent=G; g.matrix_basis=W0@Matrix.Diagonal((w/40.,h/26.,d/30.,1)); L=list(L)
    dz=dict(cass9=13.98,carto9=15.12,valig9=6.95)[tipo]*d/30.; y=dict(cass9=-2.2,carto9=-1.,valig9=-1.2)[tipo]*h/26.
    e=etichetta_f(testo,20.,7.4,nome); e.parent=G; e.matrix_basis=Matrix.Translation(v3(0,y,dz))@Matrix.Rotation(math.pi/2,4,'X'); L.append(e)
    if lato: e=etichetta_f(testo,18.,6.4,nome); e.parent=G; e.matrix_basis=Matrix.Translation(v3(lato*19.35*w/40.,y-2.,0))@Matrix.Rotation(math.pi/2*lato,4,'Z')@Matrix.Rotation(math.pi/2,4,'X'); L.append(e)
    return L,G
def tubi_f(L,nome='tubi_f'):
    O=[]
    for i,(p,q,r,k) in enumerate(L):
        m={'b':mats_tubo()['bianco'],'r':m_rame(False),'g':mat('pp4',c=(.40,.41,.42),r=.42)[0],'a':mat('pvc_ar',c=(.60,.21,.045),r=.36)[0]}[k]; a,b=Vector(v3(*p)),Vector(v3(*q)); H=(b-a).length/K; s={'b':.20,'r':.10,'g':.18,'a':.32}[k]*max(1.,r/2.); ri=r-s
        P=[(ri,0),(r,0),(r,H),(ri,H)] if k in 'br' else [(ri,0),(r,0),(r,H-7.6),(r*1.10+.12,H-6.8),(r*1.10+.12,H-3.2),(r*1.10+.42,H-2.9),(r*1.10+.42,H-1.1),(r*1.10+.12,H-.8),(r*1.10+.12,H),(r+.06,H),(r+.06,H-6.4),(ri,H-7.0)]
        o=cil(nome,P,m,40,True); o.matrix_world=Matrix.Translation(a)@Vector((0,0,1)).rotation_difference((b-a).normalized()).to_matrix().to_4x4(); o['nome']=nome; O.append(o)
    return O
def carico_ordinato():
    O=scaffale_f(-1)+scaffale_f(1); k=0
    for lato in (-1,1):
        for y in (60,110):
            for j in range(3): t,c=CASS[k%11]; k+=1; L,g=cassetta_f(t,c,w=44,h=28 if y==60 else 26,d=32,lato=lato if j==0 else 0); g.matrix_world=Matrix.Translation(v3(lato*64.5,(59.6 if y==60 else 109.6)+12.*(28 if y==60 else 26)/26.,-58-j*50))@Matrix.Rotation(math.radians(-lato*90)*-1*-1,4,'Z'); O+=L
    for x,z,t,tp,w,h,d,gi in ((-64,-46,'PRESSATRICE','valig9',38,28,34,0),(-64,-84,'TRAPANO','valig9',38,28,34,0),(-64,-128,'STRACCI','carto9',38,26,34,0),(64,-48,'POMPA PROVA','valig9',38,28,34,0),(64,-92,'CEMENTO','carto9',38,24,36,0),(64,-138,'COLLA E PASTA','carto9',38,24,36,0)): L,g=cassetta_f(t,None,w=w,h=h,d=d if tp!='valig9' else 38,tipo=tp); g.matrix_world=Matrix.Translation(v3(x,7.7+(15.6 if tp=='valig9' else 14.)*h/26.,z)); O+=L
    O+=tubi_f([((-30+i*7,162-(i%2)*4,-250),(-30+i*7,162-(i%2)*4,-14),r,c) for i,(r,c) in enumerate(((2,'g'),(2.5,'g'),(1.0,'b'),(1.0,'b'),(.9,'r'),(1.1,'r'),(2,'g'),(5.5,'a')))]); al,_=mat('alu_f',c=(.70,.71,.72),m=1.,r=.34); ci,n=mat('cin_f',c=(.80,.40,.02),r=.75); w=n('ShaderNodeTexWave',{'Vector':n('ShaderNodeNewGeometry').outputs['Position'],'Scale':9.},wave_type='BANDS',bands_direction='Y'); bu=n('ShaderNodeBump',{'Height':w.outputs[1],'Strength':.5,'Distance':.01}); n.su('Normal',bu.outputs[0])
    O+=[scat('scaffale',-42,36,150.4,153,z-1.6,z+1.6,al,.3) for z in (-236,-130,-24)]
    for z in (-128,-26): X=[(-37,153.2),(-37.4,160),(-34,164.8),(-20,166.4),(6,166.6),(17,170.6),(26,170.4),(30.5,162),(30.6,153.2)]; V=[]; F=[]; X=np.array([(np.interp(t,np.arange(9),[a for a,_ in X]),np.interp(t,np.arange(9),[b for _,b in X])) for t in np.linspace(0,8,60)]); [V.extend([v3(a,b,z-1.9),v3(a,b,z+1.9),v3(a,b+.18,z+1.9),v3(a,b+.18,z-1.9)]) for a,b in X]; [F.extend([(i*4+j,i*4+(j+1)%4,i*4+4+(j+1)%4,i*4+4+j) for j in range(4)]) for i in range(59)]; o=oggetto('cinghie',V,F,ci,False); o['nome']='cinghie'; O.append(o)
    return O
def carico_disordinato(seme=3):
    O=scaffale_f(-1)+scaffale_f(1)
    for k,(x,y,z,a,b,c) in enumerate(((-50,15,-58,24,6,12),(9,14,-50,-34,0,0),(47,17,-80,66,14,-20),(-12,41,-100,12,18,14),(28,43,-126,-46,-12,22),(-46,46,-136,96,10,-14),(4,66,-156,30,24,8),(52,52,-156,-14,8,10),(-64,74,-200,80,0,0),(64,123.5,-180,-84,0,4),(-20,15,-150,-70,90,0),(63,14.4,-36,-14,0,0))): t,co=CASS[k]; L,g=cassetta_f(t,co,w=42,h=26,d=31); g.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(a),4,'Z')@Matrix.Rotation(math.radians(b),4,'X')@Matrix.Rotation(math.radians(c),4,'Y'); O+=L
    L,g=cassetta_f('TRAPANO',None,w=40,h=27,d=34,tipo='valig9'); g.matrix_world=Matrix.Translation(v3(-22,7.2,-22))@Matrix.Rotation(math.radians(-24),4,'Z')@Matrix.Rotation(math.radians(-88),4,'X'); O+=L
    O+=tubi_f([((-70,62,-230),(38,10,12),2,'g'),((-20,98,-250),(-58,8,22),1,'b'),((60,112,-240),(-6,31,16),2.5,'g'),((10,122,-250),(72,29,-14),.9,'r'),((-40,132,-250),(24,30,30),1,'b'),((40,92,-250),(-72,62,-20),5.5,'a')])
    O+=tubetto_flex([(-6,20,-8),(8,31,-20),(24,29,-30),(36,20,-24),(38,10,-10),(34,3,2)]); return O
