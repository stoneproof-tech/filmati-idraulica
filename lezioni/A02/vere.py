
if 'documento' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/tavolo.py').read(),'tavolo.py','exec'),globals())
from PIL import ImageFilter
def cornetta9(d,x,y,r,c):
    P=[(x+r*.62*math.cos(math.radians(a)),y+r*.62*math.sin(math.radians(a))) for a in range(128,323,5)]; P=[(x+(px-x)*math.cos(0)-0,py) for px,py in P]; d.line(P,fill=c,width=int(r*.26),joint='curve')
    for a in (130,320): px,py=x+r*.60*math.cos(math.radians(a)),y+r*.60*math.sin(math.radians(a)); d.ellipse((px-r*.27,py-r*.27,px+r*.27,py+r*.27),fill=c)
def schermo_112(num='112',giu=None,secondi=None):
    I=Image.new('RGB',(686,1470),(10,13,18)); d=ImageDraw.Draw(I); [d.line((0,y,686,y),fill=(int(14+10*y/1470),int(20+12*y/1470),int(30+20*y/1470))) for y in range(1470)]; d.text((44,34),'9:41',font=car('uib',34),fill=(236,240,244)); d.rounded_rectangle((584,38,640,62),6,outline=(220,224,230),width=3); d.rectangle((589,43,626,57),fill=(220,224,230)); d.text((343,150),'Emergenza',font=car('ui',40),fill=(176,186,196),anchor='mt')
    if secondi is not None:
        d.text((343,300),'112',font=car('uib',190),fill=(255,255,255),anchor='mt'); d.text((343,540),'in chiamata  0:%02d'%secondi,font=car('ui',42),fill=(120,220,150),anchor='mt'); [d.text((343,y),t_,font=car('ui',40),fill=(236,240,244),anchor='mt') for y,t_ in ((730,'Di’ tre cose:'),(810,'1. dove siete'),(875,'2. che cosa è successo'),(940,'3. quante persone'))]
        d.ellipse((343-78,1298-78,343+78,1298+78),fill=(205,42,38)); q=Image.new('L',(312,312),0); e=ImageDraw.Draw(q); cornetta9(e,156,166,118,255); q=q.rotate(314,resample=Image.BICUBIC,center=(156,156)).resize((156,156),Image.LANCZOS); I.paste((255,255,255),(343-78,1298-78),q); return I
    d.text((343,215),num,font=car('uib',190),fill=(255,255,255),anchor='mt'); d.text((343,428),'dove siamo, che cosa è successo, quante persone',font=car('ui',25),fill=(176,186,196),anchor='mt')
    T=(('1',''),('2','A B C'),('3','D E F'),('4','G H I'),('5','J K L'),('6','M N O'),('7','P Q R S'),('8','T U V'),('9','W X Y Z'),('*',''),('0','+'),('#',''))
    for i,(n,s_) in enumerate(T): x=143+200*(i%3); y=582+176*(i//3); d.ellipse((x-72,y-72,x+72,y+72),fill=(150,172,196) if n==giu else (44,54,66)); d.text((x,y-(12 if s_ else 0)),n,font=car('ui',66),fill=(245,247,250),anchor='mm'); s_ and d.text((x,y+38),s_,font=car('ui',19),fill=(170,180,190),anchor='mm')
    d.ellipse((343-78,1298-78,343+78,1298+78),fill=(150,240,180) if giu=='ok' else (38,178,76)); q=Image.new('L',(312,312),0); e=ImageDraw.Draw(q); cornetta9(e,156,166,118,255); q=q.rotate(89,resample=Image.BICUBIC,center=(156,156)).resize((156,156),Image.LANCZOS); I.paste((255,255,255),(343-78,1298-78),q); return I
PASSI_112=((0,'',None,None),(6,'1','1',None),(10,'1',None,None),(16,'11','1',None),(20,'11',None,None),(28,'112','2',None),(32,'112',None,None),(42,'112','ok',None),(47,'112',None,0),(60,'112',None,1),(72,'112',None,2))
@ripresa
def a02_112():
    tavolo_vero(C_T112,tazza=True); T_=Telefono(0,0,4.); g=math.radians(4.); inquadra([(a*math.cos(g)+b*math.sin(g),.9,-a*math.sin(g)+b*math.cos(g)) for a in (-3.7,3.7) for b in (-7.7,7.7)],(.05,.84,.54),marg=(.05,.03))
    def anim(f): k=[q for q in PASSI_112 if f>=q[0]][-1]; T_.mostra(schermo_112(*k[1:]),str(k))
    return dict(n=80,anim=anim,camp=12,lastra=80,mobili=[o for o in T_.O if o.name.startswith('tel_schermo')],mar=.02)
C_T112=((3.2,37,25.5),(.4,0,-.4),50,9,(0,.8,0))
SETTE={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg'}
def cifra7(d,x,y,w,h,n,c,s=.17):
    t=h*s*.62; m=t*.28; sl=lambda px,py: (px+(y+h-py)*.09,py)
    def oriz(yy): return [sl(x+m+t/2,yy),sl(x+m+t,yy-t/2),sl(x+w-m-t,yy-t/2),sl(x+w-m-t/2,yy),sl(x+w-m-t,yy+t/2),sl(x+m+t,yy+t/2)]
    def vert(xx,y0,y1): return [sl(xx,y0+m),sl(xx+t/2,y0+m+t/2),sl(xx+t/2,y1-m-t/2),sl(xx,y1-m),sl(xx-t/2,y1-m-t/2),sl(xx-t/2,y0+m+t/2)]
    G=dict(a=oriz(y+t/2),g=oriz(y+h/2),d=oriz(y+h-t/2),f=vert(x+t/2,y+t/2,y+h/2),b=vert(x+w-t/2,y+t/2,y+h/2),e=vert(x+t/2,y+h/2,y+h-t/2),c=vert(x+w-t/2,y+h/2,y+h-t/2))
    [d.polygon(G[q],fill=c) for q in SETTE[n]]
class Rilevatore9:
    def __init__(s,x=0.,y=150.):
        bi,_=mat('ril9',c=(.80,.80,.78),r=.34,coat=.25); A=239-6; f=Figura('fronte9',1240,800); I=Image.new('RGB',(1240,800),(232,232,229)); d=ImageDraw.Draw(I); d.text((86,64),'MONOSSIDO DI CARBONIO',font=car('uib',38),fill=(70,76,82)); d.text((86,116),'rilevatore per casa',font=car('ui',26),fill=(126,132,138)); [d.text((1098,y_),t,font=car('ui',27),fill=(80,86,92),anchor='rm') for y_,t in ((228,'ALLARME'),(312,'GUASTO'),(396,'ACCESO'))]
        for j in range(4):
            for i in range(9): cx,cy=150+i*46+(23 if j%2 else 0),560+j*42; d.ellipse((cx-12,cy-12,cx+12,cy+12),fill=(20,22,24)); d.arc((cx-12,cy-12,cx+12,cy+12),20,160,fill=(150,152,152),width=2)
        f.metti(I); m,n=mat('fro9',r=.34,coat=.25); t=f.nodo(n('ShaderNodeTexImage',extension='EXTEND')); n.su('Base Color',t.outputs[0]); L=[lastra_tonda('ril_corpo',12.9,8.5,2.6,1.5,bi,.55,0.,'rilevatore'),piano_foto('ril_fronte',11.8,7.4,1.0,2.606,m,'rilevatore')]
        ne,_=mat('ril_n',c=(.012,.013,.014),r=.22,coat=.5); g=Figura('lcd9',900,460); J=Image.new('RGB',(900,460),(150,166,140)); e=ImageDraw.Draw(J); [e.line((0,y_,900,y_),fill=(int(158-14*y_/460),int(174-14*y_/460),int(146-12*y_/460))) for y_ in range(460)]; [cifra7(e,150+i*230,70,180,320,c_,(26,32,30)) for i,c_ in enumerate('85')]; e.text((640,300),'ppm',font=car('uib',96),fill=(26,32,30)); e.polygon([(690,90),(770,230),(610,230)],outline=(26,32,30),width=12); e.text((690,170),'!',font=car('uib',84),fill=(26,32,30),anchor='mm'); g.metti(J); ml,k=mat('lcd9',r=.12,coat=.6); tt=g.nodo(k('ShaderNodeTexImage',extension='EXTEND')); k.su('Base Color',tt.outputs[0]); k.su('Emission Color',tt.outputs[0]); k.su('Emission Strength',.22)
        q=lastra_tonda('ril_bordo',6.0,3.5,.16,.35,ne,.06,2.56,'rilevatore'); q.location=v3(-2.35,0,-.55); r_=piano_foto('ril_lcd',5.2,2.66,.12,2.73,ml,'rilevatore'); r_.location=v3(-2.35,0,-.55); L+=[q,r_]; ta,_=mat('ril_t',c=(.62,.64,.65),r=.42); b=lastra_tonda('ril_tasto',3.0,1.55,.34,.7,ta,.12,2.55,'rilevatore'); b.location=v3(3.65,0,2.35); L.append(b); w=testo12('PROVA',.052,mat('nero12',c=(.02,.02,.02),r=.5)[0],Matrix.Translation(v3(3.65,2.905,2.35)),'rilevatore'); L.append(w)
        s.r,s.n=mat('spi9',c=(.45,.015,.01),r=.18,coat=.4); s.n.su('Emission Color',(1.,.035,.015,1)); gi,_=mat('spg9',c=(.42,.34,.03),r=.18,coat=.4); ve,h=mat('spv9',c=(.02,.35,.06),r=.18,coat=.4); h.su('Emission Color',(.05,1.,.15,1)); h.su('Emission Strength',2.2); s.sp=[]
        for z,mm in ((-1.80,s.r),(-.96,gi),(-.12,ve)): V,F=tornio([(.001*K,.30*K),(.10*K,.28*K),(.19*K,.20*K),(.225*K,.08*K),(.23*K,0)],28); o=oggetto('ril_spia',V,F,mm); o['nome']='rilevatore'; o.location=v3(5.25,2.58,z); L.append(o); s.sp.append(o)
        s.p=bpy.data.objects.new('ril',None); bpy.context.scene.collection.objects.link(s.p); [setattr(o,'parent',s.p) for o in L]; s.p.matrix_world=Matrix.Translation(v3(x,y,0))@Matrix.Rotation(math.pi/2,4,'X'); s.O=L
    def spia(s,k): s.n.b.inputs['Emission Strength'].default_value=26.*k
@ripresa
def a02_co():
    muro_q(((5.5,152.4,31),(.1,149.9,0),50,9,(0,150,2.6))); R_=Rilevatore9(0,150); l=luce_p((5.25,151.9,6.5),0.,(1,.10,.05),.05)
    def anim(f): k=1. if (f%16)<8 else 0.; R_.spia(k); l.data.energy=1.2*k
    return dict(n=48,anim=anim,camp=10,lastra=64,mobili=[R_.sp[0]],mar=.10)
def fuori9(W=1200,H=1200):
    I=Image.new('RGB',(W,H)); d=ImageDraw.Draw(I); [d.line((0,y,W,y),fill=tuple(int(a+(b-a)*min(1,y/(H*.62))) for a,b in zip((112,164,222),(214,228,240)))) for y in range(H)]; rg=np.random.default_rng(6); a=np.asarray(I,np.float32); n=np.zeros((H,W),np.float32)
    for k in (4,8,16,32): n+=cv2.resize(rg.random((k,k*2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)/k**.6
    n=np.clip((n-np.percentile(n,58))/(np.percentile(n,97)-np.percentile(n,58)),0,1)[...,None]*.75; I=Image.fromarray(np.uint8(np.clip(a*(1-n)+250*n,0,255))); F=Image.open('/home/claude/corso/lezioni/A02/casa_di_fronte.jpg').convert('RGB'); w,h=F.size; s_=1560/w; F=F.resize((1560,int(h*s_)),Image.LANCZOS); m=Image.open('/home/claude/corso/lezioni/A02/casa_di_fronte_m.png').convert('L').resize(F.size,Image.LANCZOS); I.paste(F,(-190,int(H*.30)),m); return I.filter(ImageFilter.GaussianBlur(5.5))
@ripresa
def a02_finestra():
    apri,O=finestra2(((38,166,250),(0,152,0),40,10,(0,150,-4))); ci=bpy.data.materials['cielo2']; [setattr(o,'hide_render',True) for o in bpy.data.objects if o.get('nome')=='cielo' or o.name.startswith('cielo')]; f_=Figura('fuori9',1200,1200); f_.metti(fuori9()); m=bpy.data.materials.new('fuori_m'); n=N(m); n.su('Base Color',(0,0,0,1)); n.su('Roughness',1.); t=f_.nodo(n('ShaderNodeTexImage',extension='EXTEND')); n.su('Emission Color',t.outputs[0]); n.su('Emission Strength',1.25); V=[tuple(v3(x,y,-91)) for x,y in ((-137,27),(113,27),(113,277),(-137,277))]; o=oggetto('cielo_foto',V,[(0,1,2,3)],m,False); o['nome']='cielo'; u=o.data.uv_layers.new(name='UV'); [setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]
    def anim(f): apri(sm(fra(f,6,44)))
    return dict(n=54,anim=anim,camp=10,lastra=64,mobili=O,mar=.04)
def _amianto9():
    t=open('/home/claude/corso/lezioni/C02/riprese.py').read(); i=t.index('def c02_amianto()'); t=t[i:t.index('\n# ----------',i)]; a='(20 if y else 66+1.6*math.sin(i*.35)+rg.uniform(-.7,.7))'; b='for i in range(170):'; assert a in t and b in t; return t.replace(a,'(20 if y else 100)').replace(b,'for i in range(0):').replace('def c02_amianto()','def a02_amianto()')
if 'Parete' not in globals() or 'C2_Q' not in globals(): pass
exec(compile('@ripresa\n'+_amianto9(),'a02_amianto','exec'),globals())
@ripresa
def a02_dico():
    tavolo_vero(((2.6,38,24),(.3,0,-1.2),50,9,(0,0,-1)),tazza=True); C=Foglio(21,29.7,0,8.2,1.2,ppc=48,seme=4,nome='dico2',ruga=.6); I,Y=documento('Dichiarazione di conformità',(('Impresa','Rossi Impianti'),('Impianto','acqua del bagno'),('Casa di','Bianchi Anna'),('Materiali e schema','allegati'),('Responsabile tecnico','Rossi Mario')),testata='Decreto 37 del 2008',ts=.98,passo=1.62,y0=5.7); d=ImageDraw.Draw(I); W=48; d.rectangle((13.*W,1.15*W,20.5*W,2.3*W),fill=(250,249,245)); q=Image.new('RGBA',(int(5.2*W),int(5.2*W)),(0,0,0,0)); e=ImageDraw.Draw(q); c=(28,52,150,205); m=2.6*W; [e.ellipse((m-r,m-r,m+r,m+r),outline=c,width=w) for r,w in ((2.3*W,7),(1.85*W,3))]; e.text((m,m-.42*W),'ROSSI',font=car('stb',.86*W),fill=c,anchor='mm'); e.text((m,m+.48*W),'IMPIANTI',font=car('stb',.74*W),fill=c,anchor='mm'); q=q.rotate(13,resample=Image.BICUBIC); I.paste(q,(int(2.2*W),int(13.6*W)),q); d.line((11.2*W,17.1*W,19.2*W,17.1*W),fill=(120,126,132),width=3); d.text((15.2*W,17.25*W),'firma',font=car('st',.66*W),fill=(110,116,122),anchor='mt'); d.text((15.2*W,16.95*W),'Mario Rossi',font=car('firma',1.75*W),fill=(20,40,130),anchor='mb'); C.mostra(I,'d'); P_=Penna(); inquadra(angoli(C,(.9,.6,20.1,18.6)),(.05,.84,.56),marg=(.045,.04)); P_.posa(C.dove(19.6*W,17.6*W),62,-30,.0); return dict(n=1,anim=lambda f:None,camp=14,lastra=72)
