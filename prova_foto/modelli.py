
import sys; sys.path.insert(0,'/home/claude/corso/blender_prova'); from scena import *
from mathutils import Euler
# ---------- VENTOSA: numeri trovati da adatta.py sulla foto «Saugglocke (fcm)» (bordo medio: 0,96 pixel di errore) ----------
MV=dict(D=1.2,L=3.235,r0=.125,r1=.112,rb=.180,zb=.409,rt=.143,zt=.759,ks=.922,k=.974)
def gomma_foto(c1='#c93f20',c2='#e4592e'):
    m,n=mat('gomma_f',r=.50,sss=.05,spec=.36); n.su('Subsurface Radius',(1,.30,.12)); n.su('Subsurface Scale',.035); tc=n('ShaderNodeTexCoord'); o=tc.outputs['Object']; a=n('ShaderNodeTexNoise',{'Vector':o,'Scale':3.0,'Detail':6.0,'Roughness':.62}); b=n('ShaderNodeTexNoise',{'Vector':o,'Scale':60.0,'Detail':3.0}); q=n('ShaderNodeMapRange',{'Value':a.outputs[0],'From Min':.35,'From Max':.70,'To Min':.40,'To Max':.62}); n.su('Roughness',q.outputs[0]); bu=n('ShaderNodeBump',{'Height':b.outputs[0],'Strength':.08,'Distance':.008}); n.su('Normal',bu.outputs[0])
    x=n('ShaderNodeMix',{0:a.outputs[0]},data_type='RGBA'); x.inputs[6].default_value=(*lin(c1),1); x.inputs[7].default_value=(*lin(c2),1); g=n('ShaderNodeNewGeometry'); p=n('ShaderNodeMapRange',{'Value':g.outputs['Pointiness'],'From Min':.515,'From Max':.60,'To Min':0.0,'To Max':.35}); f=n('ShaderNodeTexNoise',{'Vector':o,'Scale':24.0,'Detail':5.0}); k=n('ShaderNodeMath',{0:p.outputs[0],1:f.outputs[0]},operation='MULTIPLY'); y=n('ShaderNodeMix',{0:k.outputs[0]},data_type='RGBA'); n.t.links.new(x.outputs[2],y.inputs[6]); y.inputs[7].default_value=(.80,.50,.38,1); n.su('Base Color',y.outputs[2]); return m
def faggio(scuro='#d3a26a',chiaro='#ebc592'):
    m,n=mat('faggio',r=.52,spec=.35); tc=n('ShaderNodeTexCoord'); o=tc.outputs['Object']; g=n('ShaderNodeMapping',{'Vector':o,'Scale':(6,6,.32)}); r=n('ShaderNodeTexNoise',{'Vector':g.outputs[0],'Scale':3.0,'Detail':9.0,'Roughness':.58,'Distortion':.3}); c=n('ShaderNodeValToRGB',{0:r.outputs[0]}); e=c.color_ramp.elements; e[0].position=.25; e[0].color=(*lin(scuro),1); e[1].position=.62; e[1].color=(*lin(chiaro),1); k=e.new(.44); k.color=(*lin('#e0b57e'),1)
    g2=n('ShaderNodeMapping',{'Vector':o,'Scale':(40,40,1.6)}); p=n('ShaderNodeTexNoise',{'Vector':g2.outputs[0],'Scale':3.0,'Detail':2.0}); q=n('ShaderNodeMapRange',{'Value':p.outputs[0],'From Min':.62,'From Max':.74,'To Min':0.0,'To Max':.35}); y=n('ShaderNodeMix',{0:q.outputs[0]},data_type='RGBA'); n.t.links.new(c.outputs[0],y.inputs[6]); y.inputs[7].default_value=(*lin('#b98a58'),1); n.su('Base Color',y.outputs[2]); b=n('ShaderNodeBump',{'Height':p.outputs[0],'Strength':.04,'Distance':.006}); n.su('Normal',b.outputs[0]); return m
def profilo_coppa():
    v=MV; R=v['D']/2; E=[(R*.965,0),(R*.992,.004),(R,.014),(R*.998,.026),(R*.982,.036),(R*.950,.043),(R*v['ks']+.004,.052)]
    for i in range(1,15): u=math.radians(88*i/14); E.append((v['rb']+(R*v['ks']-v['rb'])*math.cos(u)**v['k'],.055+(v['zb']-.055)*math.sin(u)))
    zb,zt,rb,rt=v['zb'],v['zt'],v['rb'],v['rt']; E+=[(rb-.004,zb+.006),(rb-.009,zb+.022)]+[(rb-.009+(rt-rb+.009)*t,zb+.022+(zt-.012-zb-.022)*t) for t in (.35,.7,1)]+[(rt-.004,zt-.002),(rt-.012,zt)]; I=[(v['r0']+.001,zt-.002),(v['r0'],zt-.05),(v['r0'],zb+.05),(v['r0']-.004,zb-.03)]
    for i in range(13,0,-1): u=math.radians(88*i/14); I.append((v['r0']-.01+(R*v['ks']-.045-v['r0'])*math.cos(u)**v['k'],.052+(v['zb']-.10)*math.sin(u)))
    I+=[(R*.870,.052),(R*.872,.044),(R*.888,.040),(R*.892,.032),(R*.905,.028),(R*.93,.012),(R*.945,.002)]; return E,I
def ventosa_foto(piega=(0,0)):
    E,I=profilo_coppa(); V,F=tornio(E+I,160,True); c=oggetto('coppa',V,F,gomma_foto()); c['nome']='ventosa'; v=MV; L=v['L']; f=lambda z:v['r0']+(v['r1']-v['r0'])*(z-.7)/(L-.7); z0=v['zb']+.02; V,F=tornio([(.001,z0),(f(.7),z0)]+[(f(z),z) for z in np.linspace(.62,L-.07,14)]+[(v['r1']-.004,L-.042),(v['r1']-.016,L-.020),(v['r1']-.040,L-.006),(.04,L),(.001,L)],64); h=oggetto('manico',V,F,faggio()); h['nome']='ventosa'
    if any(piega):
        zb,zt=v['zb'],v['zt']; R=Euler((piega[0],piega[1],0)).to_matrix(); q=R.to_quaternion(); g=lambda t:t*t*(3-2*t)
        for p in c.data.vertices: k=1-g(max(0,min(1,(p.co.z-zb)/(zt-zb)))); m_=Matrix.Identity(3).to_quaternion().slerp(q,k).to_matrix(); o=Vector((0,0,zb)); p.co=m_@(p.co-o)+o
    return c,h
# ---------- SIFONE: misure lette sulla foto «Zápachová uzávěrka» (il tubo da 40 mm è largo 88 pixel) ----------
P_=.40/88
def zpx(y,y0=170,z0=0.0): return z0-(y-y0)*P_
def ghiera_fine(nome,x,z0,z1,R,r,m,coste=46,y=0,bordo=.022,prof=.013):
    n=coste*6; V=[];F=[]; Z=[(z0,R-.018,0),(z0+.006,R-.006,0),(z0+.014,R,0),(z0+bordo,R,0),(z0+bordo+.012,R,1),(z1-bordo-.012,R,1),(z1-bordo,R,0),(z1-.014,R,0),(z1-.006,R-.006,0),(z1,R-.018,0)]; o_=[0,0,.5,1,1,.5]
    for z,q,c in Z:
        for i in range(n): a=2*math.pi*i/n; k=q-(prof*o_[i%6] if c else 0); V.append((k*math.cos(a),k*math.sin(a),z))
    for z in (z1,z0):
        for i in range(n): a=2*math.pi*i/n; V.append((r*math.cos(a),r*math.sin(a),z))
    k=len(Z)+2
    for q in range(k):
        for i in range(n): j=(i+1)%n; w=(q+1)%k; F.append((q*n+i,q*n+j,w*n+j,w*n+i))
    o=oggetto(nome,V,F,m,True); e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=math.radians(42); o.location=(x,y,0); o['nome']='ghiera'; return o
def pp_foto(nome='pp_f',c=(.70,.70,.735),sporco=.0):
    m,n=mat(nome,c=c,r=.28,sss=.16,spec=.50); n.su('Subsurface Radius',(1,.94,.86)); n.su('Subsurface Scale',.05); tc=n('ShaderNodeTexCoord'); o=tc.outputs['Object']; a=n('ShaderNodeTexNoise',{'Vector':o,'Scale':2.6,'Detail':5.0}); q=n('ShaderNodeMapRange',{'Value':a.outputs[0],'From Min':.3,'From Max':.7,'To Min':.20,'To Max':.38}); n.su('Roughness',q.outputs[0]); b=n('ShaderNodeTexNoise',{'Vector':o,'Scale':30.0,'Detail':2.0}); u=n('ShaderNodeBump',{'Height':b.outputs[0],'Strength':.035,'Distance':.012}); n.su('Normal',u.outputs[0])
    if sporco:
        ao=n('ShaderNodeAmbientOcclusion',{'Distance':.06}); ao.samples=4; w=n('ShaderNodeMapRange',{'Value':ao.outputs['AO'],'From Min':.25,'From Max':.80,'To Min':1.0,'To Max':0.0}); s=n('ShaderNodeTexNoise',{'Vector':o,'Scale':7.0,'Detail':7.0,'Roughness':.7}); t=n('ShaderNodeMapRange',{'Value':s.outputs[0],'From Min':.60,'From Max':.80,'To Min':0.0,'To Max':.30}); z=n('ShaderNodeMath',{0:w.outputs[0],1:.75},operation='MULTIPLY'); y=n('ShaderNodeMath',{0:z.outputs[0],1:t.outputs[0]},operation='ADD'); k=n('ShaderNodeMath',{0:y.outputs[0],1:sporco},operation='MULTIPLY'); x=n('ShaderNodeMix',{0:k.outputs[0]},data_type='RGBA',clamp_factor=True); x.inputs[6].default_value=(*c,1); x.inputs[7].default_value=(.50,.38,.20,1); n.su('Base Color',x.outputs[2])
    return m
def corpo_foto(m,a,b):
    P=[(.205,a+.012),(.255,a+.012),(.264,a+.006),(.268,a-.004),(.268,a-.040)]
    for i in range(0,9): u=math.radians(90*i/8); P.append((.300+.045*math.sin(u),a-.052-.045*(1-math.cos(u))))
    P+=[(.349,a-.20),(.357,b+.05),(.357,b-.05),(.325,b-.05),(.318,a-.12),(.205,a-.08)]; V,F=tornio(P,96,True); o=oggetto('corpo',V,F,m); o['nome']='sifone'; e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=math.radians(50); return o
def tazza_foto(m,H=.965):
    g=ghiera_fine('tazza_g',0,-.285,0,.442,.372,m,58); R=.352; rb=.26; P=[(.374,-.015),(.430,-.018),(.430,-.272),(.362,-.285),(R,-.31),(R-.002,-.40)]
    for i in range(0,15): a=math.radians(90*i/14); P.append((R-.010-rb+rb*math.cos(a),-H+rb*.96-rb*.96*math.sin(a)))
    P+=[(.001,-H),(.001,-H+.034)]
    for i in range(14,-1,-1): a=math.radians(90*i/14); P.append((R-.046-rb+rb*math.cos(a),-H+.034+rb*.96-rb*.96*math.sin(a)))
    P+=[(R-.034,-.40),(R-.030,-.02)]; V,F=tornio(P,96,True); o=oggetto('tazza',V,F,m); o['nome']='bicchiere'; g['nome']='bicchiere'; g.parent=o; return o
def sifone_foto(m):
    O=[]; z=zpx; O.append(ghiera_fine('g0',0,z(178),z(151),.446,.21,m,64,bordo=.012,prof=.010)); O.append(ghiera_fine('g1',0,z(231),z(170),.332,.205,m,52)); O.append(tubo([(0,0,z(232)),(0,0,z(330))],.20,64,m)); O.append(ghiera_fine('g2',0,z(386),z(328),.332,.205,m,52)); O.append(corpo_foto(m,z(386),z(556))); t=tazza_foto(m); t.location=(0,0,z(553)); O+=[t,*t.children]
    d=Vector((-math.cos(math.radians(8)),-.05,math.sin(math.radians(8)))).normalized(); p=Vector((0,0,z(294))); O.append(tubo([p+d*.17,p+d*.50],.138,40,m)); g=ghiera_fine('g3',0,-.135,.135,.245,.13,m,42); g.rotation_euler=d.to_track_quat('Z','Y').to_euler(); g.location=p+d*.53; O.append(g)
    p=Vector((0,0,z(446))); d2=Vector((-1,.44,0)).normalized(); O.append(tubo([p+d2*.25,p+d2*.42,p+d2*.44,p+d2*.52],[.285,.285,.262,.262],64,m)); g=ghiera_fine('g4',0,-.15,.15,.340,.205,m,52); g.rotation_euler=d2.to_track_quat('Z','Y').to_euler(); g.location=p+d2*.56; O.append(g); return O,p,d2
def area_(n,p,v,dim,en,c=(1,1,1)): l=bpy.data.lights.new(n,'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=dim; l.energy=en; l.color=c; o=bpy.data.objects.new(n,l); o.location=p; o.rotation_euler=(Vector(v)-Vector(p)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def mondo(f,c=(1,1,1),studio=False):
    S=bpy.context.scene; w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; t=w.node_tree; bg=next(n for n in t.nodes if n.type=='BACKGROUND'); bg.inputs[0].default_value=(*c,1); bg.inputs[1].default_value=f
    if studio: e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=hdr('studio'); t.links.new(e.outputs[0],bg.inputs[0])
def muro_foto():
    m,n=mat('pia',r=.10,coat=.35); tc=n('ShaderNodeTexCoord'); b=n('ShaderNodeTexBrick',{'Vector':tc.outputs['UV'],'Scale':1.0,'Mortar Size':.013,'Mortar Smooth':.35,'Brick Width':2.0,'Row Height':1.5}); b.offset=0; b.inputs['Color1'].default_value=(.485,.475,.485,1); b.inputs['Color2'].default_value=(.505,.495,.50,1); b.inputs['Mortar'].default_value=(.27,.19,.10,1); s=n('ShaderNodeTexNoise',{'Vector':tc.outputs['UV'],'Scale':1.6,'Detail':8.0,'Roughness':.72}); 
    b2=n('ShaderNodeTexBrick',{'Vector':tc.outputs['UV'],'Scale':1.0,'Mortar Size':.10,'Mortar Smooth':1.0,'Brick Width':2.0,'Row Height':1.5}); b2.offset=0; q=n('ShaderNodeMapRange',{'Value':s.outputs[0],'From Min':.46,'From Max':.60,'To Min':0.0,'To Max':.9}); k=n('ShaderNodeMath',{0:q.outputs[0],1:b2.outputs['Factor' if 'Factor' in b2.outputs else 'Fac']},operation='MULTIPLY'); x=n('ShaderNodeMix',{0:k.outputs[0]},data_type='RGBA'); n.t.links.new(b.outputs[0],x.inputs[6]); x.inputs[7].default_value=(.40,.25,.10,1); n.su('Base Color',x.outputs[2]); f=b.outputs['Factor' if 'Factor' in b.outputs else 'Fac']; bu=n('ShaderNodeBump',{'Height':f,'Strength':.6,'Distance':.03},invert=True); w=n('ShaderNodeTexNoise',{'Vector':tc.outputs['UV'],'Scale':1.1,'Detail':2.0}); b3=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.10,'Distance':.05,'Normal':bu.outputs[0]}); n.su('Normal',b3.outputs[0]); r=n('ShaderNodeMapRange',{'Value':f,'To Min':.09,'To Max':.8}); n.su('Roughness',r.outputs[0])
    A=Vector((-1.62,.80,0)); u=Vector((1,.884,0)).normalized(); z0=zpx(565)*1.02
    def piano(p,u,a,b,ou):
        V=[p+u*a+Vector((0,0,-6)),p+u*b+Vector((0,0,-6)),p+u*b+Vector((0,0,5)),p+u*a+Vector((0,0,5))]; o=oggetto('muro',V,[(0,1,2,3)],m,False); l=o.data.uv_layers.new(name='UV')
        for i,(s_,zz) in enumerate(((a,-6),(b,-6),(b,5),(a,5))): l.data[i].uv=(s_+ou,zz-z0+30)
    piano(A,u,-7,5.0,1.62); q=A+u*5.0; piano(q,Vector((.66,-.75,0)).normalized(),0,6,.0)
    c,_=mat('ceramica',c=(.60,.59,.63),r=.07,coat=.3); V,F=tornio([(4.4,1.75),(3.2,1.16),(2.3,.98),(1.62,.84),(1.20,.62),(.98,.42),(.86,.33),(.76,.33),(.66,.40),(.60,.47),(.565,.42),(.535,.32),(.50,.24),(.470,.195),(.462,.175),(.3,.175)],128); oggetto('lavabo',V,F,c); g,_=mat('beige',c=(.62,.42,.27),r=.55); V,F=tornio([(.3,zpx(131)),(.468,zpx(131)),(.478,zpx(135)),(.44,zpx(151)),(.42,zpx(156)),(.3,zpx(156))],80); oggetto('guarnizione',V,F,g); return A,u
def px3(x,y,dy=0):
    o=Vector((-.795,-9.39,zpx(291))); f=(Vector((-.795,0,zpx(450)))-o).normalized(); u=Vector((0,-f.z,f.y)); r=f+Vector((1,0,0))*((x-600)/2067)+u*((450-y)/2067); return o+r*((dy-o.y)/r.y)
def tubo_grigio(p):
    m,_=mat('grigio',c=(.080,.086,.104),r=.38,spec=.45); X=px3; tubo([X(628,267),X(600,262),X(535,250),X(522,248)],[.205,.21,.20,.19],48,m); C=curva([X(526,249),X(430,232,-.15),X(300,250,-.45),X(150,300,-.95),X(-70,412,-1.6)],.02,.8); L=[0]; [L.append(L[-1]+(b-a).length) for a,b in zip(C,C[1:])]; T=np.arange(0,L[-1],.0085); C=np.array(C); Q=[tuple(np.interp(t,L,C[:,i]) for i in range(3)) for t in T]; tubo(Q,[.166+.020*(.5+.5*math.cos(2*math.pi*t/.052)) for t in T],40,m)
if __name__=='__main__':
    pulisci(); S=bpy.context.scene; q=sys.argv[1]; camp=int(sys.argv[2]) if len(sys.argv)>2 else 40
    c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); S.collection.objects.link(co); S.camera=co; c.sensor_width=36
    if q=='ventosa':
        X=dict(zip('rx ry d ingr cx cy piega_x piega_y'.split(),np.load('/home/claude/corso/prova_foto/ventosa_adatta.npy')[:8])); k_,h=ventosa_foto((X['piega_x'],X['piega_y'])); p=bpy.data.objects.new('p',None); S.collection.objects.link(p); bpy.context.view_layer.update(); mw=k_.matrix_world.copy(); k_.parent=p; k_.matrix_world=mw; h.parent=p; p.rotation_euler=(X['rx'],X['ry'],0); p.location=(0,X['d'],0); W,H=470,900
        co.rotation_euler=(math.pi/2,0,0); c.lens=X['ingr']*X['d']*36/900; c.shift_x=(W/2-X['cx'])/900; c.shift_y=(X['cy']-H/2)/900; mondo(.26); o=Vector((0,X['d'],.9)); area_('flash',(-1.3,X['d']-10,2.6),o,(.8,.8),1420,(1,.985,.955)); area_('lato',(4,X['d']-6,-2.2),o,(2,2),150)
    else:
        W,H=1200,900; muro_foto(); m=pp_foto(sporco=.55); _,p,d=sifone_foto(m); g,_=mat('tubo_g',c=(.40,.38,.36),r=.42); tubo([p+d*.55,p+d*1.50],.245,64,g); g2,_=mat('tubo_s',c=(.17,.15,.13),r=.6); tubo([p+d*1.36,p+d*1.95],.252,64,g2); V,F=tornio([(.26,.17),(.31,.155),(.40,.10),(.445,.02),(.445,-.04),(.26,-.04)],80); r,_=mat('ros',c=(.50,.50,.50),r=.30); r=oggetto('rosone',V,F,r); r.location=(-1.66,.72,p.z-.03); r.rotation_euler=Vector((.62,-.78,0)).to_track_quat('Z','Y').to_euler(); tubo_grigio(p)
        co.location=(-.795,-9.39,zpx(291)); co.rotation_euler=(Vector((-.795,0,zpx(450)))-co.location).to_track_quat('-Z','Y').to_euler(); c.lens=62; mondo(.30,(.92,.94,1)); area_('flash',(.10,-9.2,.55),(-.4,0,-1),(.30,.20),470,(1,1,1.03))
    motore(W,H,camp,.02); S.view_settings.view_transform='Standard'; S.view_settings.look='None'; S.render.film_transparent=q=='ventosa'; S.render.image_settings.color_mode='RGBA'; S.render.filepath=f'/home/claude/corso/prova_foto/{q}_modello.png'; bpy.ops.render.render(write_still=True); print('fatto',q)
