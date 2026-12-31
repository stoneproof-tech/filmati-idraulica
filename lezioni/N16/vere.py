
def moneta(x,z,g=0.,y=0.,nome='euro'):
    def me_(n,c):
        m=bpy.data.materials.get(n)
        if m: return m
        m,q=mat(n,c=c,m=1.,r=.27); t=q('ShaderNodeTexNoise',{'Vector':q('ShaderNodeNewGeometry').outputs['Position'],'Scale':38.,'Detail':5.}); r_=q('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.3,'From Max':.7,'To Min':.20,'To Max':.42}); q.su('Roughness',r_.outputs[0]); return m
    o_,a_,s_=me_('mon_oro',(.74,.53,.25)),me_('mon_arg',(.66,.66,.64)),me_('mon_scu',(.20,.20,.19)); O=[cil(nome,[(.84,.0),(1.12,.0),(1.1625,.03),(1.1625,.205),(1.12,.236),(1.06,.236),(1.03,.212),(.84,.212)],o_,96,True),cil(nome,[(.001,.0),(.84,.0),(.84,.208),(.001,.208)],a_,72)]
    for t,h,px,pz,m in (('1',1.05,-.34,.0,s_),('EURO',.36,.30,.0,s_)):
        k=bpy.data.curves.new('m1','FONT'); k.body=t; k.size=h*1.38*K; k.align_x='CENTER'; k.align_y='CENTER'; k.extrude=.0016; k.bevel_depth=.0006; k.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Bold.otf',check_existing=True); k.materials.append(m); q=bpy.data.objects.new('m1',k); bpy.context.scene.collection.objects.link(q); q.location=v3(px,.212,pz); O.append(q)
    for i in range(12):
        a=i/12*2*math.pi; P=[((.075 if j%2==0 else .030)*math.cos(math.pi/2+j*math.pi/5+0),(.075 if j%2==0 else .030)*math.sin(math.pi/2+j*math.pi/5)) for j in range(10)]; V=[(p*K,q*K,h*K) for h in (.0,.018) for p,q in P]; F=[tuple(range(10,20))]+[(j,(j+1)%10,10+(j+1)%10,10+j) for j in range(10)]; q=oggetto('stella',V,F,o_); q.location=v3(.945*math.cos(a),.208,.945*math.sin(a)); O.append(q)
    p=bpy.data.objects.new('moneta',None); bpy.context.scene.collection.objects.link(p); [(setattr(o,'parent',p),o.__setitem__('nome',nome)) for o in O]; p.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(g),4,'Z'); return p,O
@ripresa
def n16_euro():
    C,B=quaderno(((1.6,20,13.5),(.2,0,-.3),50,9,(0,0,0)),x=.4,z=9.6,gradi=-1.2,tazza=False); W=C.ppc; d=ImageDraw.Draw(B); testo_mano(d,2.2*W,1.6*W,'Prima',1.35*W,1.,BLU,'manob'); testo_mano(d,9.6*W,1.75*W,'Dopo, a pezzo rotto',1.06*W,1.,ROSSO,'manob'); d.line((8.4*W,1.3*W,8.4*W,9.6*W),fill=(60,70,90),width=5); C.mostra(B,'b')
    Q=[(4.0,5.2,14)]+[(11.4,4.8,-20),(14.3,4.6,35),(17.2,4.9,-8),(12.8,7.5,60),(15.8,7.5,-40)]; M=[]
    for a,b,g in Q: q=C.dove(a*W,b*W,.02); p,O=moneta(q.x,q.z,g); M.append((p,p.matrix_world.copy(),O))
    inquadra(angoli(C,(1.2,1.0,19.4,9.4)),(.05,.84,.56),marg=(.04,.05)); T=[3]+[16+i*7 for i in range(5)]
    def anim(f):
        for (p,m,O),t in zip(M,T): u=min(1.,max(0.,(f-t)/6.)); h=6.5*(1-u)**2 if u<1 else 0.; p.matrix_world=Matrix.Translation((0,0,h*K))@m@Matrix.Rotation((1-u)*1.1,4,'X'); [setattr(o,'hide_render',f<t) for o in O]
    return dict(n=58,anim=anim,camp=12,lastra=34,mobili=[o for _,_,O in M for o in O],mar=.02,ombra=(.03,.03,.05,.02))
@ripresa
def n16_curva():
    tavolo_vero(((3.0,36,24),(.4,0,-1.0),50,9,(0,0,-1)),tazza=False); C=Foglio(21,29.7,0,8.4,-1.2,ppc=48,seme=3,nome='misura16',ruga=.7); W=C.ppc; B=quadretti(C.vuoto(),W); d=ImageDraw.Draw(B); yy=lambda t: 12.0-(t-40)*.30; X=(5.4,9.2,13.0,16.8)
    p=B.crop((int(3.0*W),int(yy(70)*W),int(19.0*W),int(yy(60)*W))); a=np.asarray(p,np.float32)*np.array((255,196,184),np.float32)/255.; B.paste(Image.fromarray(a.astype(np.uint8)),(int(3.0*W),int(yy(70)*W))); d=ImageDraw.Draw(B); d.text((3.3*W,(yy(70)+.22)*W),'TROPPO CALDO',font=car('stb',.72*W),fill=(150,40,28)); d.line((3.0*W,yy(70)*W,3.0*W,yy(40)*W),fill=NERO,width=5); d.line((3.0*W,yy(40)*W,19.0*W,yy(40)*W),fill=NERO,width=5)
    [d.text((2.7*W,yy(t)*W),f'{t}°',font=car('st',.78*W),fill=(70,76,82),anchor='rm') for t in (40,50,60,70)]; [d.text((x*W,(yy(40)+.35)*W),m,font=car('st',.80*W),fill=(50,56,62),anchor='mt') for x,m in zip(X,('gennaio','febbraio','marzo','aprile'))]; d.text((3.0*W,1.15*W),'Pompa 1, cuscinetto',font=car('stb',.95*W),fill=NERO); G=[]
    for i,(x,t) in enumerate(zip(X,(45,47,53,62))):
        k=4+i*15; c=ROSSO if t>60 else BLU; i and G.append(L_(k-3,k+1,(X[i-1],yy((45,47,53,62)[i-1])),(x,yy(t)),c=BLU,g=.10)); G+=[O_(k+2,k+4,x,yy(t),.17,.17,c,.22),W_(k+5,k+10,x-1.0,yy(t)-1.75,f'{t}°',1.25,c,'manob')]
    return scrive(66,C,B,G,zona=(1.2,1.0,19.4,13.2),da=(.05,.84,.56),marg=(.045,.05))
@ripresa
def n16_piano(): return lista_spunte(60,'PIANO DI MANUTENZIONE','Pompa 1',(('Ogni giorno','gocce, rumori, odori'),('Ogni mese','temperature e filtri'),('Ogni sei mesi','le valvole: aperte e chiuse tutte'),('Ogni anno','le prove, e la firma')),f0=8.,passo=12.,nome='documento')
@ripresa
def n16_scorta():
    tavolo_vero(((3.4,40,27),(3.2,0,-1.4),50,9,(0,.4,-1)),tazza=False); C=Foglio(21,29.7,-4.6,8.6,-1.6,ppc=48,seme=5,nome='attesa16',ruga=.6); W=C.ppc; B=C.vuoto(); d=ImageDraw.Draw(B); d.text((1.6*W,1.3*W),'Ricambio ordinato oggi',font=car('stb',1.05*W),fill=NERO); X=[1.6+i*2.45 for i in range(8)]; Y=[3.0,4.1]+[4.1+1.5*k for k in range(1,7)]; tabella(d,W,X,Y,('LUN','MAR','MER','GIO','VEN','SAB','DOM'),.62)
    for i in range(42): r,c=divmod(i,7); d.text(((X[c]+.25)*W,(Y[r+1]+.18)*W),str((i+4)%30+1),font=car('st',.60*W),fill=(96,102,108))
    G=[L_(6+i*8,11+i*8,(1.9,Y[i+1]+1.12),(18.4,Y[i+1]+.42),c=ROSSO,g=.17) for i in range(6)]+[W_(54,61,3.2,13.5,'sei settimane ferma',1.35,ROSSO,'manob')]
    ca,n=mat('cartone16',c=(.46,.31,.17),r=.86); g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeVectorMath',{0:n('ShaderNodeNewGeometry').outputs['Position'],1:(9.,9.,9.)},operation='MULTIPLY').outputs[0],'Scale':2.4,'Detail':5.}); q=n('ShaderNodeValToRGB',{0:g.outputs[0]}); e=q.color_ramp.elements; e[0].position=.2; e[0].color=(.41,.285,.165,1); e[1].position=.8; e[1].color=(.46,.325,.19,1); n.su('Base Color',q.outputs[0]); sx,sz=13.6,-1.6; R_=Matrix.Rotation(math.radians(9),4,'Z')
    b=scatola('scatola',(0,0,.36),(1.20,.92,.72),ca,.018); b.matrix_world=Matrix.Translation(v3(sx,0,sz))@R_@b.matrix_world; b['nome']='scatola'; na,_=mat('nastro16',c=(.62,.47,.27),r=.22,coat=.6); t=scatola('nastro16',(0,0,.722),(1.204,.20,.004),na,.001); t.matrix_world=Matrix.Translation(v3(sx,0,sz))@R_@t.matrix_world; t['nome']='scatola'
    for s_ in (-1,1): t=scatola('nastro16',(s_*.603,0,.60),(.004,.20,.26),na,.001); t.matrix_world=Matrix.Translation(v3(sx,0,sz))@R_@t.matrix_world; t['nome']='scatola'
    E_=Foglio(8.6,3.4,sx+.35,sz+2.7,9,7.24,6,'scatola',70,.12); I=E_.vuoto((252,252,248)); e_=ImageDraw.Draw(I); e_.rectangle((0,0,8.6*70,.42*70),fill=(24,74,104)); e_.text((.35*70,.62*70),'RICAMBIO POMPA 1',font=car('stb',.72*70),fill=NERO); testo_mano(e_,.5*70,1.45*70,'2 ore',1.5*70,1.,VERDE,'manob'); E_.mostra(I,'e')
    return scrive(62,C,B,G,zona=(1.0,1.0,19.6,15.0),anche=[(sx+a,7.2*h,sz+b_) for a in (-6.8,7.2) for b_ in (-5.6,5.6) for h in (0,1)],da=(.03,.80,.60),marg=(.03,.04))
