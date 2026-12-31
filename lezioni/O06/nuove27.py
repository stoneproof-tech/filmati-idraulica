
if 'chat_mano' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/mano_telefono.py').read(),'mano_telefono.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/O04/indica27.py').read(),'indica27.py','exec'),globals())
def tr27(x,y=0.,z=0.): return Matrix.Translation(Vector((x,y,z)) if not hasattr(x,'__len__') else Vector(x))
def va27(i,a,b): return sm(min(1.,max(0.,(i-a)/(b-a))))
# ---------- gli attrezzi della giornata: gli stessi gruppi di prima, ma li indica un dito. La bacinella è rossa, come quella che va sotto il sifone; i panni sono due, dello stesso colore che hanno poi (blu sullo scarico, celeste per pulire); in più il pennarello per i segni e il sacchetto per la melma ----------
def panno27(c,nome):
    a,q=attrezzo('straccio'); q.matrix_basis=W0; m=altra18('D02')['micro18'](c,nome)
    for o in a.oggetti('a.straccio'):
        for k in o.material_slots: k.link='OBJECT'; k.material=m
indica_fila('o06_attrezzi',[_GR18('ferri66','cacciavite_taglio','brugola','pennarello'),_GR18('chiavi66','chiave_rullino','calibro'),_GR18('sifone66',('bacinella',lambda: altra18('E01')['bacinella18'](),dict(dritto=True)),'scovolino','pinza_becchi'),_GR18('prove66',('colorante',lambda: boccetta() and None,dict(lato='-y',dritto=True)),'carta',('sacchetto',lambda: altra18('O05')['sacchetto27'](),dict(dritto=True))),_GR18('puliti66',('aceto',lambda: altra18('F01')['aceto18'](),dict(dritto=True,gira=0)),'spugna',('panno_blu',lambda: panno27((.045,.17,.38),'panno_blu27')),('panno_celeste',lambda: panno27((.42,.56,.62),'panno_cel27'))),_GR18('guanti66',('guanti',lambda: altra18('F01')['guanti_gom18'](),dict(dritto=True,gira=0)),'occhiali')],tocca={0:(.6,8.6,.45),3:(-1.5,2.,.5),4:(4.5,2.5,1.),5:(-6.5,3.,2.6)})
# ---------- il foglio dell'esame: tre guasti, e due caselle per ognuno: PROVATO, RIPARATO. La penna, in mano ----------
GUASTI27=(('Il rubinetto','gocciola'),('Il lavabo','scarica piano'),('Il water','scende sempre un filo d’acqua')); YG27=[5.3+3.35*k for k in range(3)]
def carta_ordine27(B,W):
    d=ImageDraw.Draw(B); s_=lambda x,y,t,s,k='st',c=(22,26,32),a='lm': d.text((x*W,y*W),t,font=car(k,s*W),fill=c,anchor=a); s_(1.6,2.1,'TRE GUASTI',1.45,'stb'); s_(28.0,2.15,'Signor Bruno',1.15,'mano',(18,40,120),'rm'); d.line((1.6*W,3.3*W,28.1*W,3.3*W),fill=(120,126,132),width=3); s_(19.9,4.15,'PROVATO',.80,'stb',(84,90,98),'mm'); s_(25.6,4.15,'RIPARATO',.80,'stb',(84,90,98),'mm')
    for k,((a,b),y) in enumerate(zip(GUASTI27,YG27)):
        s_(1.6,y+.85,f'{k+1}. {a}',1.35,'stb'); s_(2.7,y+2.15,b,.98,'st',(84,90,98)); [d.rounded_rectangle(((x-1.)*W,(y+.45)*W,(x+1.)*W,(y+2.45)*W),8,outline=(60,66,72),width=5) for x in (19.9,25.6)]; k<2 and d.line((1.6*W,(y+3.05)*W,28.1*W,(y+3.05)*W),fill=(206,210,214),width=2)
    return B
@ripresa
def o06_ordine():
    tavolo_vero(((3,47,30),(.4,0,-5.6),50,9,(0,.4,-5)),tazza=False); cartellina(0,1.2,1.5,33.,23.5); C=Foglio(29.7,21.,0,1.8,1.5,y=.42,ppc=44,seme=4,nome='riga_p9',ruga=.4); B=carta_ordine27(C.vuoto(),C.ppc); BL=(18,40,120)
    G=[spunta18((6+5.4*k)*1.25,(8.8+5.4*k)*1.25,19.05,y+.68,1.5,BL) for k,y in enumerate(YG27)]+[spunta18((38+5.4*k)*1.25,(40.8+5.4*k)*1.25,24.75,y+.68,1.5,BL) for k,y in enumerate(YG27)]; zona9(C,'provato27',18.4,3.6,21.4,15.2); zona9(C,'riparato27',24.0,3.6,27.2,15.2); H=_M18['Mano']('right',k=K); r=scrive_mano18(79,C,B,G,dict(zona=(1.0,.9,30.4,15.9),da=(.03,.88,.47),marg=(.03,.03)),H,(.4,5.6),(54.,61.)); base=r['anim']; P=next(o for o in r['mobili'] if str(o.get('nome'))=='penna9').parent
    def anim(f):
        base(f); i=f/1.25; v=va27(i,21.6,28.)*(1-va27(i,32.,37.6)); H.mo.matrix_world=Matrix.Identity(4)
        if v>0: D=Matrix.Translation(v3(24*v,9*v,30*v)); P.matrix_world=D@P.matrix_world; H.mo.matrix_world=D@H.mo.matrix_world
        H.mo.hide_render=i<.5 or i>60.9 or 27.9<i<32.1
    r.update(anim=anim,vero='superfici'); return r
# ---------- il prezzo dei tre lavori: la foto del foglio, e il messaggio, con il telefono in mano ----------
def prezzi27():
    p='/home/claude/corso/lezioni/O06/prezzi27.png'
    if not os.path.exists(p):
        W=30; I=Image.new('RGB',(21*W,20*W),(250,249,245)); d=ImageDraw.Draw(I); s_=lambda x,y,t,s,k='st',c=(28,32,38),a='lm': d.text((x*W,y*W),t,font=car(k,s*W),fill=c,anchor=a); d.rectangle((0,0,21*W,.7*W),fill=(24,74,104)); s_(1.3,2.0,'Preventivo',1.7,'stb'); s_(1.3,3.7,'Signor Bruno',1.25,'mano',(18,40,120))
        for k,(a,b,c) in enumerate((('Rubinetto','cartuccia nuova','90 €'),('Lavabo','sifone pulito','60 €'),('Water','guarnizione nuova','70 €'))): y=6.2+k*3.3; s_(1.3,y,a,1.35,'stb'); s_(1.3,y+1.3,b,1.05,'st',(84,90,98)); s_(19.7,y+.3,c,1.7,'manob',(18,40,120),'rm'); d.line((1.3*W,(y+2.2)*W,19.7*W,(y+2.2)*W),fill=(200,204,208),width=2)
        s_(1.3,16.6,'Totale',1.35,'stb'); s_(19.7,16.6,'220 € + IVA',1.7,'manob',(176,28,22),'rm'); s_(1.3,18.4,'prezzi di esempio',.85,'st',(150,120,60)); I.save(p+'.n.png'); os.replace(p+'.n.png',p)
    return p
@ripresa
def o06_prezzo(): return chat_mano(88,'Signor Bruno',((4,'dx','img:'+prezzi27()),(46,'dx','Le prove sono finite. Ogni lavoro ha il suo prezzo. Comincio?'),(62,'sx','Sì, va bene. Cominci pure.')),((12,45,'Le prove sono finite. Ogni lavoro ha il suo prezzo. Comincio?',0),))
# ---------- un elenco solo per il negozio: la penna in mano ----------
@ripresa
def o06_elenco():
    tavolo_vero(C_DOC,tazza=False); C=Foglio(29.7,21.,0,1.6,.8,.05,9,'elenco27',48,.5); W=C.ppc; B=C.vuoto(); d=ImageDraw.Draw(B); d.text((1.5*W,1.2*W),'Per il negozio',font=car('stb',1.5*W),fill=(22,26,32)); d.line((1.5*W,3.3*W,28.2*W,3.3*W),fill=(120,126,132),width=3); [d.line((1.5*W,y*W,28.2*W,y*W),fill=(206,210,214),width=2) for y in (6.5,9.7,12.9)]; BL,RO=(18,40,120),(176,28,22); g=lambda a,b,*q,**k: riga18(a*1.25,b*1.25,*q,**k)
    G=[g(6,15,2.0,4.3,'1 cartuccia da 35, con i due piedini',25.,1.7,BL,'mano'),g(18,29,2.0,7.5,'1 guarnizione, valvola della cassetta',25.,1.7,BL,'mano'),g(32,39,2.0,10.7,'uguali alle vecchie',25.,1.7,RO,'manob')]; return dict(scrive_mano18(62,C,B,G,dict(zona=(.8,.8,29.0,14.0),da=(.03,.88,.47),marg=(.03,.03)),_M18['Mano']('right',k=K),(.4,5.6),(40.6,47.6)),vero='superfici')
# ---------- la bacinella rossa sotto il sifone: la portano due mani, e la posano ----------
C_BAC27=((3,80,146),(0,23.5,20),42,8,(0,40,27))
@ripresa
def o06_bacinella():
    E=altra18('E01'); Z=E['bagno_e01'](C_BAC27); X0,Z0=E['TUB'][0],E['TUB'][2]; S,D=Pizzico18('left'),Pizzico18('right')
    def anim(f):
        i=f/1.25; t=va27(i,-6.,24.); v=va27(i,29.,40.); a=va27(i,25.,29.); dx,dy,dz=0.,6.*(1-t)+5.*math.sin(math.pi*t),mix(62.,0,t); Z.metti('bacinella',posa_cm(X0+dx,dy,Z0+dz,0))
        for H,s in ((S,-1),(D,1)): H.tieni((X0+dx+s*15.0,dy+7.0,Z0+dz+.5),(s*.9,-.24,-.3),(-s*.06,-.9,-.3),.6,(s*.75,.40,.52),via=(s*(3.5*a+62*v),2.*a+14*v,1.5*a+46*v),apre=a,lungo=70.)
    B=[o for o in Z.oggetti('bacinella') if not o.hide_render]; return dict(n=54,anim=anim,camp=8,lastra=40,mobili=B+[S.H.mo,D.H.mo],mar=.03,ombra=(.02,.03,.02,.0),fuori_no=('mano','bacinella'))
# ---------- i capelli dalla piletta: la mano destra stringe la pinza, con il pollice verso i becchi. La scena è quella di E01, vista da un poco più lontano: così la mano non copre il buco ----------
C_CAP27=((-15,126,85),(2.5,79.3,25.5),58,6,(0,74,26))
@ripresa
def o06_capelli():
    E=altra18('E01'); old=E['bagno_e01']; E['bagno_e01']=lambda C,**k: old(C_CAP27,**k)
    try: g_=E['e01_capelli']; r=(getattr(g_,'__wrapped__',None) or g_)()
    finally: E['bagno_e01']=old
    base=r['anim']; c=dict(zip(base.__code__.co_freevars,(x.cell_contents for x in base.__closure__)))['c']
    CI=[o for o in r['mobili'] if str(o.get('nome'))=='piletta.capelli']; H=Pugno18('right',2.0); Q1=(Matrix.Rotation(math.radians(-24),4,'Z')@Matrix.Rotation(math.radians(14),4,'X')@Matrix.Rotation(math.radians(78),4,'Y')); C3=Matrix(((1,0,0),(0,0,-1),(0,1,0))); k=lambda *p: Q1.to_3x3()@Vector(p)
    def anim(f):
        base(f); g=sm(fra(f,2,20)); s=min(1,max(0,fra(f,25,74))); s=s*s*(3-2*s)*.55+s*.45; e=14*va27(f/1.25,42.,61.); T=Matrix.Translation(v3(0,e,0))
        for o in CI: o.matrix_world=T@o.matrix_world
        po=Vector((.1+(1-g)*14.,73.6+(1-g)*20+s*37+e,26.2+(1-g)*4+s*7)); c.matrix_basis=W0@Matrix.Translation(po)@Q1
        H.tiene(po+k(0,12.8,0),k(0,1,0),(0,-.1,-1),(1,.42,.30),lungo=70.)
    r=dict(r); r.update(anim=anim,mobili=r['mobili']+[H.H.mo],fuori_no=('mano','pinza')); return r
# ---------- i due segni con il pennarello, prima di aprire il sifone: uno sul corpo, uno sulla tazza, in fila. Quando si richiude si incontrano di nuovo. I segni sono quelli del sifone vero della E01: qui si scoprono sotto la punta ----------
class Pen27(object):
    def __init__(s): P=altra18('O05')['Penna27'](); s.O=P.O; s.p=P.p
    def posa(s,t,ax): d=Vector((ax[0],-ax[2],ax[1])).normalized(); s.p.matrix_world=Matrix.Translation(v3(*t))@Vector((0,0,1)).rotation_difference(d).to_matrix().to_4x4()
@ripresa
def o06_segni():
    E=altra18('E01'); Z=E['bagno_e01'](((-16,50,88),(2.6,45.2,27),80,8,(1.6,45,29))); bpy.context.view_layer.update(); H=_M18['Mano']('right',k=K); P=Pen27(); S=[]
    for i_ in ('sifone.corpo','sifone.fondello'):
        o=next(c for c in Z.oggetti(i_) if str(c.get('nome'))=='segno'); me=o.data; co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); M=np.array(o.matrix_world); W=co.reshape(-1,3)@M[:3,:3].T+M[:3,3]; S.append((o,W,np.linalg.inv(M),W[:,2].max(),W[:,2].min()))
    nq=np.concatenate([w[1] for w in S]); c=nq.mean(0)/K; n=np.array((c[0],0,-c[1]-26.)); n/=np.linalg.norm(n); ax=n*.62+np.array((.52,.58,.0)); ax/=np.linalg.norm(ax); y0,y1,y2,y3=S[0][3]/K,S[0][4]/K,S[1][3]/K,S[1][4]/K
    def anim(f):
        i=f/1.25; a,b=min(1.,max(0.,(i-9.)/6.)),min(1.,max(0.,(i-16.8)/5.2)); m=va27(i,15.,16.8); y=(y0+(y1-y0)*a) if i<15. else y1+(y2-y1)*m if i<16.8 else y2+(y3-y2)*b; r=3.62+(.0 if y<y1+.35 else -.20*min(1.,(y-y1-.35)/.3)); v=(1-va27(i,.4,8.8))+va27(i,22.4,31.); q=np.array((18.,-10.,15.))*v+n*(.35*math.sin(math.pi*m)+(.8*min(1.,v*14)))
        t=np.array((0,y,26.))+n*(r+.02)+q; P.posa(t,ax); scrive18(H,t,ax,(.50,-.84,.10),4.4,.55,(.62,-.30,.73)); fu=i<.5 or i>30.9; [setattr(o,'hide_render',fu) for o in P.O+[H.mo]]
        for (o,W,I,za,zb),u in zip(S,(a,b)): w=W.copy(); w[:,2]=np.maximum(w[:,2],za+(zb-za)*u); o.data.vertices.foreach_set('co',(w@I[:3,:3].T+I[:3,3]).astype(np.float32).ravel()); o.data.update(); o.hide_render=u<=.02
    return dict(n=42,anim=anim,camp=10,lastra=48,mobili=[s[0] for s in S]+P.O+[H.mo],mar=.03,fuori_no=('mano','pennarello','segno'))
