
for _p in ('/home/claude/corso/lezioni/C08/riprese.py','/home/claude/corso/lezioni/comuni/tavolo.py'): exec(compile(open(_p).read(),_p,'exec'),globals())
FO9='/usr/share/fonts/opentype/inter/Inter-'
def fnt9(s,q='Bold'): return ImageFont.truetype(FO9+q+'.otf',int(s))
def stampa9(nome,img,r=.6,coat=.0,rug=0.):
    f=Figura(nome,img.width,img.height); f.metti(img); m,n=mat('st9_'+nome,r=r,coat=coat); t=f.nodo(n('ShaderNodeTexImage',extension='EXTEND')); n.su('Base Color',t.outputs[0])
    if rug: g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':16.,'Detail':6.}); b=n('ShaderNodeBump',{'Height':g.outputs[0],'Strength':rug,'Distance':.02}); n.su('Normal',b.outputs[0])
    return m
def con_uv9(o,U): u=o.data.uv_layers.new(name='UV'); L=np.empty(len(o.data.loops),int); o.data.loops.foreach_get('vertex_index',L); u.data.foreach_set('uv',np.asarray(U,np.float32)[L].ravel()); return o
def etichetta9(w,h,fondo,banda,titolo,sotto,peso,righe=(),ink=(26,30,34),px=30,ts=1.):
    I=Image.new('RGB',(int(w*px),int(h*px)),fondo); d=ImageDraw.Draw(I); W,H=I.size; a,b=int(H*.20),int(H*.47); d.rectangle((0,a,W,b),fill=banda); L=titolo.split('|'); s=(b-a)*.30*ts if len(L)>1 else (b-a)*.40*ts
    for i,t in enumerate(L): d.text((W*.5,a+(b-a)*(.5+(i-(len(L)-1)/2)*.40)),t,font=fnt9(s,'ExtraBold') if os.path.exists(FO9+'ExtraBold.otf') else fnt9(s),fill=(250,250,248),anchor='mm')
    d.text((W*.5,H*.535),sotto,font=fnt9(H*.036,'Medium'),fill=ink,anchor='mm'); d.text((W*.5,H*.66),peso,font=fnt9(H*.085),fill=ink,anchor='mm')
    for i,t in enumerate(righe): d.text((W*.09,H*(.765+.040*i)),t,font=fnt9(H*.026,'Medium'),fill=ink,anchor='lm')
    return I
import os
def sacco9(nome,w,h,s,img,x=0.,y=0.,z=0.,gradi=0.,piega=0.,seme=3,colore=(.60,.55,.47)):
    m=stampa9(nome,img,.72,0.,.25); nu,nv=96,70; rg=np.random.default_rng(seme); A=np.linspace(0,2*np.pi,nu,endpoint=False); T=np.linspace(0,1,nv); V=[];U=[]
    a,t=np.meshgrid(A,T); q=np.minimum(1,(t/.10+.02)**.45)*np.minimum(1,((1-t)/.20+.035)**.62); sp=s/2*q*(1+.05*np.sin(t*5+seme)); la=w/2*(1-.035*np.sin(np.pi*t))*(1-.05*(1-np.minimum(1,(t/.06)))); X=la*np.sign(np.cos(a))*np.abs(np.cos(a))**.42; Z=sp*np.sign(np.sin(a))*np.abs(np.sin(a))**.80
    bo=np.clip((np.abs(X)/(w/2)-.55)/.45,0,1); g1=rum2(X*1.0+40*(Z<0),t*h,4.2,seme,4)-.5; g2=rum2(X*.35+40*(Z<0),t*h*1.7,2.2,seme+7,3)-.5; am=(.25+.9*bo+.9*np.clip((t-.72)/.28,0,1)+.7*np.clip((.12-t)/.12,0,1))*min(1,s/9.); Z=Z+np.sign(np.sin(a))*(g1*1.0+g2*.7)*am*q; Y=t*h+.5*g1*am*(t>.02)*(t<.98)
    for j in range(nv):
        for i in range(nu): V.append(tuple(v3(X[j,i],Y[j,i],Z[j,i]))); U.append((X[j,i]/w+.5 if math.sin(A[i])>=-1e-6 else .02,T[j]))
    F=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv-1) for i in range(nu)]+[tuple(range(nu))[::-1],tuple((nv-1)*nu+i for i in range(nu))]; F=[f[::-1] for f in F]; o=con_uv9(oggetto(nome,V,F,m,True),U); o['nome']=nome; o.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(gradi),4,'Z')@Matrix.Rotation(math.radians(-piega),4,'X'); return o
def scatola_st9(nome,w,h,s,img,x=0.,y=0.,z=0.,gradi=0.,fondo=(.62,.63,.62)):
    b,_=mat('fia9_'+nome,c=fondo,r=.55); o=scatola(nome,(0,0,h/2*K),(w*K,s*K,h*K),b,.008); m=stampa9(nome,img,.45,.12); q=con_uv9(oggetto(nome,[(-w/2*K,-(s/2+.012)*K,.06*K),(w/2*K,-(s/2+.012)*K,.06*K),(w/2*K,-(s/2+.012)*K,(h-.06)*K),(-w/2*K,-(s/2+.012)*K,(h-.06)*K)],[(0,1,2,3)],m,False),[(0,0),(1,0),(1,1),(0,1)]); M=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(gradi),4,'Z')
    for p in (o,q): p.matrix_world=M@p.matrix_basis if False else M@Matrix.Translation(p.location); p['nome']=nome
    return o,q
E_MALTA=lambda: etichetta9(38,58,(196,186,168),(178,62,34),'MALTA|PRONTA','per murare e per intonacare','25 kg',('Aggiungi solo acqua','Spessore: fino a 2 cm per mano','Lotto 4512     Da usare entro: 06/2027'))
E_FINO=lambda: etichetta9(24,36,(238,238,232),(36,120,92),'INTONACO|FINO','per la seconda mano, liscia','5 kg',('Aggiungi solo acqua','Da usare entro: 03/2027'))
E_COLLA=lambda: etichetta9(24,36,(240,240,236),(34,86,150),'COLLA PER|PIASTRELLE','per muri e pavimenti','5 kg',('Classe C2 TE','Da usare entro: 04/2027'),ts=.86)
E_STUCCO=lambda: etichetta9(13,19,(236,236,232),(96,104,110),'STUCCO|PER FUGHE','colore: grigio chiaro','2 kg',('Da usare entro: 05/2027',),px=44,ts=.86)
def secchio9(x=0.,z=0.,y=.6,dentro=None):
    return secchio9_(x,z,y)
def secchio9_(x=0.,z=0.,y=.6):
    go,_=mat('secchio9',c=(.34,.36,.38),r=.48,coat=.1); V,F=tornio([(.001,.0),(1.05,.0),(1.12,.04),(1.42,2.55),(1.50,2.60),(1.50,2.68),(1.38,2.70),(1.02,.10),(.001,.10)],96); o=oggetto('secchio7',V,F,go); o.location=v3(x,y,z); o['nome']='secchio7'; ac,_=mat('acciaio5',c=(.55,.56,.57),m=1.,r=.3); t=tubo([Vector((1.52*math.cos(a),1.52*math.sin(a)*.62,2.6-1.0*math.sin(a)*.4)) for a in np.linspace(0,math.pi,40)],.030,10,ac,'manico'); t.location=v3(x,y,z); t['nome']='secchio7'; return o
def terra9(cam,luce=1.): luce_stanza('apartment',330,.75,[('f',(-9,-9,12),(0,0,.3),(6,6),1300*luce,(1,.985,.96)),('r',(10,-7,8),(0,0,.3),(6,6),420*luce,(.97,.98,1))]); cartone2(-95,95,-80,70); cam_cm(*cam)
def crocette9(x,z,n=16,seme=2,y=.62):
    b,_=mat('croc8',c=(.86,.87,.88),r=.35,sss=.2); rg=np.random.default_rng(seme)
    for i in range(n):
        a=rg.uniform(0,6.28); r=3.6*math.sqrt(rg.uniform(0,1)); M=Matrix.Translation(v3(x+r*math.cos(a),y+.12+.25*(i%3),z+r*.8*math.sin(a)))@Matrix.Rotation(rg.uniform(0,6.28),4,'Z')@Matrix.Rotation(rg.uniform(-.25,.25),4,'X')
        for d in ((2.0,.26),(.26,2.0)): o=scatola('croc8',(0,0,0),(d[0]*K,d[1]*K,.35*K),b,.002); o.matrix_world=M; o['nome']='crocette'
def rotolo_guaina9(x,z,y=.6): m,_=mat('gua9',c=(.045,.16,.42),r=.55,sss=.05); L=[((6.2+.05*t)*math.cos(t),1.7+2.9*(int(t/6.2832)%2)*1.0*min(1,(t%6.2832)/.8) if t>6.2832 else 1.7,(6.2+.05*t)*math.sin(t)) for t in np.linspace(0,11.6,120)]; V=curva([v3(x+a,y+b,z+c) for a,b,c in L],.08,.4); o=tubo(V,.17,20,m,'guaina'); o['nome']='guaina9'; return o
@ripresa
def c09_spesa():
    terra9(((8,92,158),(2,17.5,2),44,13,(0,14,6))); sacco9('sacco_malta',38,56,15,E_MALTA(),-34,.6,-14,9,12,3); sacco9('sacco_fino',23,34,9,E_FINO(),0,.6,-14,2,12,5); sacco9('sacco_colla',23,34,9,E_COLLA(),27,.6,-14,-6,12,8); scatola_st9('stucco9',12.5,18.5,7,E_STUCCO(),50,.6,-13,-14)
    rotolo_guaina9(-20,22); crocette9(3,24); A_,c=attrezzo('spugna'); c.matrix_basis=W0@Matrix.Translation((22,.7,24))@Matrix.Rotation(math.radians(20),4,'Y'); B_,d=attrezzo('pistola_silicone'); d.matrix_basis=W0@Matrix.Translation((36,3.2,27))@Matrix.Rotation(math.radians(-14),4,'Y')@Matrix.Rotation(math.radians(-90),4,'Z'); return dict(n=1,anim=lambda f:None,camp=18,lastra=80)
@ripresa
def c09_sacco():
    terra9(((3,34,64),(0,27,0),46,10,(0,27,8))); sacco9('sacco_malta',38,56,15,E_MALTA(),0,.6,0,3,10,3); return dict(n=1,anim=lambda f:None,camp=18,lastra=80)

# ---------- la piastrella ----------
def mattonella9(c=AZZ,nome='piastrella9',vecchia=False,seme=3,retro=True):
    ter,n=mat('terra9',c=(.52,.235,.12),r=.92); g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':18.,'Detail':7.}); b=n('ShaderNodeBump',{'Height':g.outputs[0],'Strength':.3,'Distance':.015}); n.su('Normal',b.outputs[0]); L=[]
    s=scatola(nome,(0,0,.030),(1.97,1.97,.028),smalto(None,c,'smalto_'+nome),.008); q=scatola(nome,(0,0,-.012),(1.955,1.955,.056),ter,.006); L+=[s,q]
    if retro:
        for i in range(-6,7): L.append(scatola(nome,(i*.142,-.30 if abs(i)<5 else 0,-.045),(.055,1.22 if abs(i)<5 else 1.86,.014),ter,.004))
        L.append(testo12('20 x 20',.30,ter,Matrix.Translation((0,.60,-.0405))@Matrix.Rotation(math.pi,4,'Y')@Matrix.Scale(26,4,(0,0,1)),nome))
    if vecchia:
        rg=np.random.default_rng(seme); st,_=mat('resti9',c=(.43,.40,.35),r=.95)
        for i in range(58): l=rg.integers(0,4); u=rg.uniform(-.98,.98); g=grumo(rg.uniform(.012,.034)*(2.0 if i%9==0 else 1.),i*1.7+seme,nome); g.data.materials.clear(); g.data.materials.append(st); g.location=((u,.985,.02),(u,-.985,.02),(.985,u,.02),(-.985,u,.02))[l]; g.hide_render=False; L.append(g)
    e=bpy.data.objects.new(nome+'_c',None); bpy.context.scene.collection.objects.link(e)
    for o in L: o.parent=e; o['nome']=nome
    return e,L
def in_piano9(x,y,z,gradi=0.): return Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(gradi),4,'Z')
def righello9(x,z,gradi=0.,y=.12,L=30,nome='righello9'):
    I=Image.new('RGB',(L*60+60,190),(206,208,208)); d=ImageDraw.Draw(I)
    for i in range(L*10+1): X=30+i*6; h=(92 if i%10==0 else 66 if i%5==0 else 42); d.line((X,0,X,h),fill=(20,22,24),width=2 if i%5 else 3)
    for i in range(L+1): d.text((30+i*60,128),str(i),font=fnt9(46),fill=(20,22,24) if i%10 else (178,30,24),anchor='mm')
    m=stampa9(nome,I,.30,.1); w,h=(L+1),3.0; b,_=mat('riga_b9',c=(.55,.56,.56),m=1.,r=.35); o=scatola(nome,(0,0,0),(w*K,h*K,.012),b,.003); q=con_uv9(oggetto(nome,[(-w/2*K,-h/2*K,.0068),(w/2*K,-h/2*K,.0068),(w/2*K,h/2*K,.0068),(-w/2*K,h/2*K,.0068)],[(0,1,2,3)],m,False),[(0,0),(1,0),(1,1),(0,1)])
    for p in (o,q): p.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(gradi),4,'Z'); p['nome']=nome
@ripresa
def c09_gira():
    tavolo_vero(((2,46,34),(1.5,.5,-1.2),46,10,(0,.5,-1)),tazza=False); e,L=mattonella9(vecchia=True); righello9(10.6,-1.0,83.5)
    def anim(f): s=sm(fra(f,6,36)); e.matrix_world=Matrix.Translation(v3(-3.5,.62+13*math.sin(math.pi*s)*(1-.15*s),-1))@Matrix.Rotation(math.radians(-7+3*s),4,'Z')@Matrix.Rotation(math.pi*s,4,'Y')
    return dict(n=46,anim=anim,camp=8,lastra=52,mobili=L,mar=.03)
E_TONO=lambda: etichetta9(33,12,(196,166,126),(120,84,52),'PIASTRELLE 20 x 20','','TONO  B14     CALIBRO  5',(),px=40,ts=1.2)
@ripresa
def c09_toni():
    tavolo_vero(((3,62,42),(1,1,-3.5),43,11,(0,.5,-1)),tazza=False); c=np.array(AZZ); Q=[]
    for k,(x,z,g,co,v,nm_) in enumerate(((-24.5,3,-5,tuple(c*1.30),0,'tono_a9'),(24.0,4,6,tuple(c*np.array((.66,.98,.80))),0,'tono_b9'),(-.6,11.0,1,tuple(c),0,'tono_c9'),(0,-10.5,-2,tuple(c),1,'vecchia9'))): e,L=mattonella9(co,nm_,bool(v),3+k,False); e.matrix_world=in_piano9(x,.40,z,g)
    sc,_=mat('carto9',c=(.46,.31,.18),r=.9); o=scatola('scatola_p9',(0,0,.66),(3.4,2.2,1.32),sc,.012); m=stampa9('tono',E_TONO(),.8); q=con_uv9(oggetto('scatola_p9',[(-1.66,-1.106,.05),(1.66,-1.106,.05),(1.66,-1.106,1.27),(-1.66,-1.106,1.27)],[(0,1,2,3)],m,False),[(0,0),(1,0),(1,1),(0,1)]); M=in_piano9(27,0,-27,-12)
    for p in (o,q): p.matrix_world=M@Matrix.Translation(p.location); p['nome']='scatola_p9'
    return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
def maiolica9(px=700):
    I=Image.new('RGB',(px,px),(238,234,222)); d=ImageDraw.Draw(I); B,G,V=(28,66,132),(206,150,40),(70,128,120); c=px/2
    for a in range(4):
        for r,co in ((.50,B),(.43,(238,234,222)),(.37,G),(.33,(238,234,222))): cx,cy=((0,0),(px,0),(px,px),(0,px))[a]; d.ellipse((cx-r*px,cy-r*px,cx+r*px,cy+r*px),fill=co)
    for k in range(8):
        t=math.pi/4*k; R=.36*px if k%2==0 else .27*px; P=[]
        for u in np.linspace(0,1,30): P.append((u*R,.085*px*math.sin(math.pi*u)**.8*(1 if k%2==0 else .75)))
        P=P+[(x,-y) for x,y in P[::-1]]; d.polygon([(c+x*math.cos(t)-y*math.sin(t),c+x*math.sin(t)+y*math.cos(t)) for x,y in P],fill=B if k%2==0 else V)
    d.ellipse((c-.075*px,c-.075*px,c+.075*px,c+.075*px),fill=G); d.ellipse((c-.035*px,c-.035*px,c+.035*px,c+.035*px),fill=B); return I
@ripresa
def c09_quadretto():
    P=muro8(((14,70,150),(4,60,0),44,10,(0,60,0)),quali=(1,2,3,4),finita=False); f=Figura('maio9',700,700); f.metti(maiolica9()); m,n=mat('maiolica9',r=.10,coat=.35); g=n('ShaderNodeNewGeometry'); s=n('ShaderNodeSeparateXYZ',{0:g.outputs['Position']}); u=n('ShaderNodeMath',{0:s.outputs[0],1:.5},operation='MULTIPLY'); v=n('ShaderNodeMath',{0:s.outputs[2],1:.5},operation='MULTIPLY'); k=n('ShaderNodeCombineXYZ',{0:u.outputs[0],1:v.outputs[0]}); t=f.nodo(n('ShaderNodeTexImage',{'Vector':k.outputs[0]},extension='REPEAT')); n.su('Base Color',t.outputs[0])
    for ij in CENTRO: o=P.T[ij]; o.data=o.data.copy(); o.data.materials.clear(); o.data.materials.append(m); o['nome']='maiolica9'
    q=scatola('stucco',v3(0,60,-.62),(4.02,.08,4.02),P.st); q['nome']='fughe'; return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
@ripresa
def c09_dietro():
    P=Parete(((-6,72,190),(-34,54,8),40,10,(-20,58,4)),umido=None); L=[P.T[ij] for ij in ((-3,2),(-3,1),(-2,1),(-2,2)) if ij in P.T]
    for o in L: o.hide_render=True
    C=Campo(-60,-20,20,60,.22,mat_strati('colla_v9',.95,46.,.5),'colla_v9'); k=np.clip((rum2(C.X,C.Y,7.,9,3)-.36)/.10,0,1); u=np.abs(((C.X*.70+.10*C.Y+.30*rum2(C.X,C.Y,9.,2,2))%1)-.5)*2; ri=np.clip((u-.35)/.30,0,1)*k; n1=rum2(C.X,C.Y,2.6,5,4)-.5; H=-.21+.15*ri+.10*n1; C.metti(H,np.array((.44,.42,.375))*(1-.42*(1-ri)*k+.5*n1)[...,None]); C.o['nome']='colla_v9'
    for o in bpy.data.objects:
        if o.get('nome')=='fughe': o.hide_render=False
    return dict(n=1,anim=lambda f:None,camp=18,lastra=84)

# ---------- il conto ----------
@ripresa
def c09_conto():
    tavolo_vero(((3,44,28),(.3,0,-3.4),50,9,(0,.4,-3)),tazza=True); C=Foglio(21,24,0,0,2,y=.06,ppc=56,seme=5,nome='quaderno9',ruga=.6); B=C.vuoto((252,251,247)); quadretti(B,C.ppc); G=[W_(0,1,1.6,3.0,'Buco: 40 x 40 cm',1.35,BLU,'manob'),W_(0,1,1.6,5.6,'profondo 4 cm',1.35,BLU,'manob'),W_(0,1,1.6,8.9,'4 x 4 x 0,4 = 6,4 litri',1.35,BLU,'manob'),W_(0,1,1.6,11.5,'circa 11 chili di malta',1.35,BLU,'manob'),W_(0,1,1.6,15.0,'1 sacco da 25 kg',1.7,ROSSO,'manob'),L_(0,1,(1.4,17.4),(15.4,17.2),c=ROSSO,g=.10)]
    return scrive(2,C,B,G,zona=(1.0,1.6,17.5,18.2),da=(.05,.84,.54),marg=(.06,.06))
# ---------- l'impasto ----------
def malta_nel_secchio9(seme=2,liv=1.62,m=None,gorgo=0.,fase=0.,nome='malta9'):
    n,k=150,46; A=np.linspace(0,2*np.pi,n,endpoint=False); R=np.linspace(0,1,k); a,r=np.meshgrid(A,R); Rm=1.05+.36*(liv/2.6)
    return a,r,Rm
class Malta9:
    def __init__(s,x=0.,z=0.,liv=1.55,m=None,nome='malta9',y=.6,seme=2):
        s.n,s.k=170,54; A=np.linspace(0,2*np.pi,s.n,endpoint=False); s.R=np.linspace(0,1,s.k); s.a,s.r=np.meshgrid(A,s.R); s.Rm=1.045+.355*(liv-.10)/2.5; s.liv=liv; s.seme=seme; X=s.r*s.Rm*np.cos(s.a); Y=s.r*s.Rm*np.sin(s.a); s.X,s.Y=X,Y
        F=[(j*s.n+i,j*s.n+(i+1)%s.n,(j+1)*s.n+(i+1)%s.n,(j+1)*s.n+i) for j in range(s.k-1) for i in range(s.n)]; F=[f[::-1] for f in F]; m=m or mat('malta_f9',c=(.27,.255,.23),r=.38,coat=.15)[0]; s.o=oggetto(nome,[(x_,y_,liv) for x_,y_ in zip(X.ravel(),Y.ravel())],F,m,True); s.o.location=v3(x,y,z); s.o['nome']=nome; s.posa(0.,0.)
    def posa(s,giro,gorgo,cx=0.,cy=0.):
        d=np.hypot(s.X-cx,s.Y-cy); th=np.arctan2(s.Y-cy,s.X-cx)+giro*np.exp(-d/.8)*1.0; u=np.cos(th)*d; w=np.sin(th)*d; h=.10*(rum2(u*10,w*10,3.4,s.seme,4)-.5)+.035*np.sin(3*th+d*14-giro*2)*np.exp(-((d-.45)/.35)**2)*gorgo-.34*gorgo*np.exp(-(d/.26)**2)+.07*gorgo*np.exp(-((d-.55)/.22)**2); h=h*np.clip((1-s.r)/.06,0,1)**.5+.02*(1-np.clip((1-s.r)/.06,0,1)); V=np.stack([s.X,s.Y,s.liv+h],-1).reshape(-1,3); s.o.data.vertices.foreach_set('co',V.astype(np.float32).ravel()); s.o.data.update()
def frusta9(x,y,z,giri=0.,nome='frusta9'):
    ac,_=mat('acc_f9',c=(.50,.51,.52),m=1.,r=.32); L=[tubo([Vector((0,0,.05)),Vector((0,0,4.3))],.042,16,ac,nome)]
    for a0 in (0,math.pi): L.append(tubo([Vector((.46*math.cos(a0+t*2.4),.46*math.sin(a0+t*2.4),.05+.72*t)) for t in np.linspace(0,1,26)],.034,10,ac,nome)); L.append(tubo([Vector((.46*q*math.cos(a0),.46*q*math.sin(a0),.05)) for q in (0,1)],.030,10,ac,nome)); L.append(tubo([Vector((.46*q*math.cos(a0+2.4),.46*q*math.sin(a0+2.4),.77)) for q in (0,1)],.030,10,ac,nome))
    L.append(tubo([Vector((.46*math.cos(t),.46*math.sin(t),.05)) for t in np.linspace(0,2*math.pi,50)],.034,10,ac,nome)); L.append(tubo([Vector((.46*math.cos(t),.46*math.sin(t),.77)) for t in np.linspace(0,2*math.pi,50)],.034,10,ac,nome)); e=bpy.data.objects.new(nome+'_c',None); bpy.context.scene.collection.objects.link(e)
    for o in L: o.parent=e; o['nome']=nome
    e.matrix_world=Matrix.Translation(v3(x,y,z)); return e,L
C_SEC=((13,66,48),(0,17,1),46,10,(0,17,0)); C_SEC2=((18,88,50),(8,14,-3),41,11,(0,14,0))
@ripresa
def c09_acqua():
    terra9(C_SEC2); secchio9(); w=acqua(sporca=.05,nome='acqua9',tinta=(.70,.88,.93)); q=oggetto('acqua9',*tornio([(1.21,1.05),(.001,1.05)],96),w,True); q.location=v3(0,.6,0); q['nome']='acqua'; sacco9('sacco_malta',38,56,15,E_MALTA(),34,.6,-22,-16,12,3); return dict(n=1,anim=lambda f:None,camp=18,lastra=80)
@ripresa
def c09_polvere():
    terra9(C_SEC2); secchio9(); w=acqua(sporca=.35,nome='acqua9b',tinta=(.62,.60,.55)); q=oggetto('acqua9',*tornio([(1.235,1.32),(.001,1.32)],96),w,True); q.location=v3(0,.6,0); q['nome']='acqua'; m,n=mat('polvere9',c=(.44,.42,.385),r=.98); g=n('ShaderNodeNewGeometry'); se=n('ShaderNodeSeparateXYZ',{0:g.outputs['Position']}); k=n('ShaderNodeMapRange',{'Value':se.outputs[2],'From Min':1.40,'From Max':1.66}); mx=n('ShaderNodeValToRGB',{0:k.outputs[0]}); e=mx.color_ramp.elements; e[0].color=(.17,.16,.14,1); e[1].color=(.47,.45,.415,1); n.su('Base Color',mx.outputs[0]); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':34.,'Detail':8.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.5,'Distance':.02}); n.su('Normal',b.outputs[0]); M=Malta9(liv=1.25,m=m,nome='polvere9'); d=np.hypot(M.X-.10,M.Y+.05); h=.86*np.exp(-(d/.62)**2)+.10*(rum2(M.X*10,M.Y*10,2.6,8,5)-.5)*np.clip(1.3-d,0,1)-.10; V=np.stack([M.X,M.Y,1.25+h],-1).reshape(-1,3); M.o.data.vertices.foreach_set('co',V.astype(np.float32).ravel()); M.o.data.update(); sacco9('sacco_malta',38,56,15,E_MALTA(),34,.6,-22,-16,12,3); return dict(n=1,anim=lambda f:None,camp=18,lastra=80)
@ripresa
def c09_frusta():
    terra9(C_SEC); secchio9(); M=Malta9(); e,L=frusta9(0,6,0); A_,c=attrezzo('tassellatore'); O=A_.oggetti('a.tassellatore')
    def anim(f):
        s=sm(fra(f,4,20)); v=1-s; w=max(0,f-20); a=w*.62; cx,cy=2.6*math.cos(w*.075)*min(1,w/14.),2.6*math.sin(w*.075)*min(1,w/14.); y=4.2+30*v; e.matrix_world=Matrix.Translation(v3(cx,y,cy))@Matrix.Rotation(-a,4,'Z'); c.matrix_basis=W0@Matrix.Translation((cx,y+43.0,cy))@Matrix.Rotation(math.radians(24),4,'Y'); M.posa(a*.55,min(1,w/12.)*1.,cx*K,-cy*K)
    return dict(n=78,anim=anim,camp=8,lastra=52,mobili=O+L+[M.o],mar=.02)

@ripresa
def c09_prova():
    terra9(((8,60,54),(1,29,0),47,10,(0,30,0)),1.0); secchio9(0,2,-14.2+.6); Malta9(0,2,1.75,y=-13.6); A_,c=attrezzo('cazzuola'); m,n=mat('malta_f9',c=(.27,.255,.23),r=.42,coat=.12); g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':20.,'Detail':8.}); b=n('ShaderNodeBump',{'Height':g.outputs[0],'Strength':.55,'Distance':.02}); n.su('Normal',b.outputs[0]); na,nr=120,40; a,r=np.meshgrid(np.linspace(0,2*np.pi,na,endpoint=False),np.linspace(0,1,nr)); bo=1+.10*np.sin(3*a+.6)+.05*np.sin(7*a+2.)+.03*np.sin(13*a); X,Y=r*bo*np.cos(a),r*bo*np.sin(a); h=np.clip(1-r**2.2,0,1)**.60*(.27+.17*(rum2(X*9+3,Y*9,3.6,3,4)-.5)*2)*(1-.22*X)-.05*r**6; V=[(x*.60,y*.42,z) for x,y,z in zip(X.ravel(),Y.ravel(),h.ravel())]; F=[(q*na+k,q*na+(k+1)%na,(q+1)*na+(k+1)%na,(q+1)*na+k) for q in range(nr-1) for k in range(na)]; o=oggetto('malta_c9',V,[f[::-1] for f in F],m,True); o['nome']='malta_c9'
    def anim(f): s=sm(fra(f,8,36)); R_=Matrix.Translation((0,31,0))@Matrix.Rotation(math.radians(76*s),4,'X')@Matrix.Rotation(math.radians(-32),4,'Y'); c.matrix_basis=W0@R_@Matrix.Translation((-7.9,0,6.1))@Matrix.Rotation(math.radians(-58),4,'Y')@Matrix.Rotation(math.radians(-90),4,'X'); o.matrix_world=v9(R_)@Matrix.Rotation(math.radians(38),4,'Z')@Matrix.Translation(v3(.4,-.05,1.1*max(0,s-.55)))
    return dict(n=48,anim=anim,camp=8,lastra=56,mobili=A_.oggetti('a.cazzuola')+[o],fuori_no=('cazzuola','malta_c9'),mar=.03)
DX9=0.
def in_c9(p): return (p.x/K,p.z/K,-p.y/K)
def v9(M): return W0@M@W0.inverted()
@ripresa
def c09_dura():
    terra9(C_SEC2); secchio9(); m=mat('malta_d9',c=(.47,.455,.42),r=.96)[0]; M=Malta9(liv=1.55,m=m,nome='malta_dura9'); u=np.abs(rum2(M.X*10,M.Y*10,6.0,21,3)-.5); w=np.abs(rum2(M.X*10+30,M.Y*10,4.4,5,3)-.5); cr=np.maximum(np.clip(1-u/.016,0,1),np.clip(1-w/.013,0,1)); h=.13*(rum2(M.X*10,M.Y*10,3.0,8,5)-.5)-.10*cr**.6+.05*np.exp(-(np.hypot(M.X-.25,M.Y+.1)/.3)**2); V=np.stack([M.X,M.Y,1.55+h],-1).reshape(-1,3); M.o.data.vertices.foreach_set('co',V.astype(np.float32).ravel()); M.o.data.update()
    A_,c=attrezzo('cazzuola'); c.matrix_basis=W0@Matrix.Translation((-1.5,9.8,0))@Matrix.Rotation(math.radians(-13),4,'Z')@Matrix.Rotation(math.radians(25),4,'Y'); return dict(n=1,anim=lambda f:None,camp=18,lastra=80)
# ---------- la tavola di scuola: gli strati del muro ----------
@ripresa
def c09_strati():
    luce_stanza('apartment',330,.70,[('finestra',v3(-110,170,120),v3(0,58,0),(8,8),2300,(1,.985,.96)),('riempi',v3(120,110,150),v3(0,58,0),(7,7),620,(.97,.98,1))]); C=Campo(-28,33,40,77,.20,mat_strati('strati9',.93,46.,.45),'strati9'); X,Y=C.X,C.Y; n1=rum2(X,Y,5.,3,5)-.5; n2=rum2(X,Y,1.3,7,4)-.5; bo=lambda x,s: x+2.4*(rum2(X*0+s*9,Y,3.2,s,4)-.5)*2+.7*(rum2(X*0+s*5,Y,.9,s+3,3)-.5)*2
    r=((Y-40)/12.3); ry=(r%1)*12.3; off=np.where((r.astype(int)%2)==0,0,12.5); rx=((X+40+off)%25.); fu=np.minimum(np.minimum(ry,12.3-ry),np.minimum(rx,25-rx)); gi=np.clip((.62-fu)/.12,0,1); righe=np.abs(((ry*.72)%1)-.5)*2; Hm=-3.55-.62*gi+.18*np.clip((righe-.3)/.3,0,1)*(1-gi)+.10*n2; col_m=np.array((.50,.195,.085))*(1+.55*n1+.30*n2)[...,None]; col_g=np.array((.47,.455,.42))*(1+.3*n2)[...,None]; H=Hm; K_=col_m*(1-gi[...,None])+col_g*gi[...,None]
    e1,e2,e3=bo(-15.5,1),bo(-6.2,2),bo(2.6,3); u1=np.abs(np.sin((X*.62+Y*.78+1.2*n1)*.62)); u2=np.abs(np.sin((X*.62-Y*.78+1.2*n1)*.62)); gr=(np.minimum(u1,u2)<.09); S1=X>e1; H=np.where(S1,-1.95+.20*n1+.10*n2-.32*gr,H); K_=np.where(S1[...,None],np.array(COL_S)*(1+.24*n2-.30*gr)[...,None]*.86,K_)
    S2=X>e2; H=np.where(S2,-1.02+.05*n1,H); K_=np.where(S2[...,None],np.array((.70,.625,.50))*(1+.10*n1+.05*n2)[...,None],K_); S3=X>e3; q=np.clip((np.abs(((X*.95)%1)-.5)*2-.32)/.30,0,1); H=np.where(S3,-.98+.36*q+.04*n2,H); K_=np.where(S3[...,None],np.array((.80,.80,.775))*(1-.10*(1-q))[...,None],K_); C.metti(H,np.clip(K_,0,1)); C.o['nome']='strati9'
    P_=smalto(None,AZZ,'smalto9'); st=m_stucco()
    for y0,y1 in ((40,57.35),(57.65,77)): o=scatola('piastrella9',v3((11.4+33)/2,(y0+y1)/2,-.40),((33-11.4)*K,.80*K,(y1-y0)*K),P_,.012); o['nome']='piastrella9'
    s=scatola('stucco9b',v3((11.6+33)/2,57.5,-.46),((33-11.6)*K,.72*K,.32*K),st); s['nome']='stucco9b'; b=scatola('dietro9',v3(2.5,58.5,-9.5),(6.1,1.1,3.7),mat('die9',c=(.40,.16,.08),r=.95)[0]); b['nome']='strati9'; cam_cm((-14,78,112),(3.5,57.6,-2),47,11,(0,57,0)); return dict(n=1,anim=lambda f:None,camp=20,lastra=88)

exec(compile(open('/home/claude/corso/lezioni/C09/nuove9c.py').read(),'nuove9c.py','exec'),globals())
