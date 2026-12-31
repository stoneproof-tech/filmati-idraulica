
exec(compile(open('/home/claude/corso/lezioni/comuni/spaccato.py').read(),'spaccato.py','exec'),globals())
if 'Figura' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/tavolo.py').read(),'tavolo.py','exec'),globals())
def cartello_non_entrare():
    I=Image.new('RGB',(1050,1485),(252,252,248)); d=ImageDraw.Draw(I); d.rectangle((40,40,1010,1445),outline=(200,24,20),width=22); d.text((525,150),'NON ENTRARE',font=car('uib',116),fill=(200,24,20),anchor='mt'); d.text((525,350),'possibile amianto',font=car('uib',84),fill=(24,26,30),anchor='mt')
    d.polygon([(525,520),(810,1010),(240,1010)],fill=(250,196,20)); d.polygon([(525,585),(752,975),(298,975)],outline=(20,20,20),width=16); d.rounded_rectangle((505,690,545,850),18,fill=(20,20,20)); d.ellipse((503,880,547,924),fill=(20,20,20)); d.text((525,1090),'Non toccare, non spazzare.',font=car('ui',62),fill=(40,44,50),anchor='mt'); d.text((525,1185),'La ditta autorizzata è stata chiamata.',font=car('ui',50),fill=(40,44,50),anchor='mt'); return I
def porta_c(cam,foglio=False,dentro=True):
    luce_stanza('apartment',330,.62,[('finestra',(-12,-20,22),(0,0,11),(8,8),2300,(1,.985,.95)),('riempi',(14,-18,14),(0,0,10),(8,8),900,(.95,.975,1)),('bagno',(0,9,23),(0,13,8),(6,6),1500,(1,.98,.94))]); mu=mat('muro_p9',c=(.66,.60,.50),r=.9)[0]; bi=mat('laccato9',c=(.83,.83,.80),r=.30,coat=.25)[0]; me=mat('maniglia9',c=(.62,.63,.64),m=1.,r=.22)[0]; L=[bl('muro',-190,-46,0,272,-12,0,mu,0),bl('muro',46,190,0,272,-12,0,mu,0),bl('muro',-46,46,214,272,-12,0,mu,0)]
    pa=m_spac('parquet9',(.42,.25,.13),(.52,.33,.18),.42,.5,.12,.01); f=bl('pavimento',-190,190,-3,0,0,260,pa,0); mattonelle(-120,120,-190,-.2,0,30,smalto_s((.60,.58,.54),'pavp9'),.3,1.1,'pavimento'); mattonelle(-120,120,0,272,0,20,smalto_s((.44,.60,.64),'smaltop9'),.3,1.,'piastrelle',True,-190.); [bl('muro',x0,x1,0,272,-190,-12,mu,0) for x0,x1 in ((-124,-120),(120,124))]
    for x0,x1,y0,y1 in ((-49,-40.4,0,218),(40.4,49,0,218),(-49,49,210.6,218)): q=bl('telaio9',x0,x1,y0,y1,-12.6,1.4,bi,.25); q['nome']='telaio9'
    A=[bl('porta9',.2,80.2,.8,210.2,-4.4,0,bi,.2)]
    for y0,y1 in ((16,92),(106,196)):
        for x0,x1,a,b in ((12,68.4,y0,y0+1.6),(12,68.4,y1-1.6,y1),(12,13.6,y0,y1),(66.8,68.4,y0,y1)): A.append(bl('porta9',x0,x1,a,b,-.1,.75,bi,.3))
    for z,s in ((0,1),(-4.4,-1)):
        o=cil('maniglia9',[(.001,0),(2.5,0),(2.5,.7),(2.2,.95),(.001,.95)],me,48); o.matrix_world=Matrix.Translation(v3(74,104,z))@Matrix.Rotation(math.pi/2*(1 if s>0 else -1),4,'X'); A.append(o); o=tubo(curva([v3(74,104,z),v3(74,104,z+5.2*s),v3(61,104,z+5.4*s)],.12,.30),.105,20,me,'maniglia9'); A.append(o)
    bpy.context.view_layer.update(); e=bpy.data.objects.new('cardine9',None); bpy.context.scene.collection.objects.link(e); e.location=v3(-40.2,0,-1.)
    for o in A: M=o.matrix_world.copy(); o.parent=e; o.matrix_parent_inverse=Matrix.Identity(4); o.matrix_basis=M; o['nome']='porta9'
    F=None
    if foglio:
        g=Figura('cartello9',1050,1485); g.metti(cartello_non_entrare()); m,n=mat('cartello9',r=.7); t=g.nodo(n('ShaderNodeTexImage',extension='EXTEND')); n.su('Base Color',t.outputs[0]); F=[piano_foto('cartello9',21,29.7,.0,0.,m,'cartello9')]; na=mat('scotch9',c=(.80,.78,.66),r=.35)[0]; na.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.62
        for x,z in ((-10.2,-14.4),(10.2,-14.4),(-10.2,14.4),(10.2,14.4)): q=scatola('scotch9',(0,0,0),(.24,.12,.004),na,0); q.matrix_world=Matrix.Translation(v3(x,.06,z))@Matrix.Rotation(math.radians(45 if x*z>0 else -45),4,'Z'); q['nome']='cartello9'; F.append(q)
        bpy.context.view_layer.update(); h=bpy.data.objects.new('foglio9c',None); bpy.context.scene.collection.objects.link(h)
        for o in F: M=o.matrix_world.copy(); o.parent=h; o.matrix_parent_inverse=Matrix.Identity(4); o.matrix_basis=M
        F.append(h)
    cam_cm(*cam); gira=lambda k: setattr(e,'rotation_euler',(0,0,math.radians(78*k)))
    return A,F,gira
