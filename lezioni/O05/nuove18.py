

exec(compile(open('/home/claude/corso/lezioni/O04/mani18.py').read(),'mani18.py','exec'),globals())
if 'fila_attrezzi' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/fila.py').read(),'fila.py','exec'),globals())
def altra18(lez):
    g=globals(); k='_L18_'+lez
    if k not in g: d={a:b for a,b in g.items() if not a.startswith('_L18_')}; d['ripresa']=lambda f: f; p=f'/home/claude/corso/lezioni/{lez}/riprese.py'; exec(compile(open(p).read(),p,'exec'),d); g[k]=d
    return g[k]
def nm18(O,n): [o.__setitem__('nome',n) for o in O]; return O
# ---------- il calibro, in mano ----------
D18=3.50; W18=.40
class Calibro18:
    def __init__(s,nome='calibro'):
        s.A,s.c=attrezzo('calibro'); s.O=s.A.oggetti('a.calibro'); q=lambda o: o.name.split('calibro')[-1]; s.F=[o for o in s.O if o.name in ('a_calibro','a_calibro.001') or q(o) in ('','.001','.003','.004')]; s.M=[o for o in s.O if o not in s.F]; s.st=None; s.T=None
        for o in s.M:
            P=np.array([v.co[:] for v in o.data.vertices]); M=o.matrix_world
            if o.material_slots[0].material.name.startswith('stampa') and len(P)>6000: o.hide_render=True
        s.L=[(o,o.matrix_basis.copy()) for o in s.O]; s.nome=nome; s.S=[]
        for t,x,z,h in (('ON',6.30,-1.44,.030),('ZERO',6.30,-3.76,.030)): s.S.append((testo12(t,h,mat('bia_cal',c=(.85,.85,.83),r=.5)[0],Matrix.Identity(4),nome),x,z,.745))
    def posa(s,d,x,y,z,storto=0.):
        s.d=d; Mc=Matrix.Translation((x,0,z))@Matrix.Rotation(math.radians(storto),4,'Y')@Matrix.Translation((1.52-d/2,y+3.02,0))@Matrix.Rotation(math.pi/2,4,'X'); s.Mc=Mc; s.c.matrix_basis=W0@Mc; sh=d-3.04
        for o,b in s.L: o.matrix_basis=(Matrix.Translation((sh,0,0))@b) if o in s.M else b
        t=f'{d*10:.1f}'.replace('.',',')
        if t!=s.st:
            if s.T is not None: m=s.T.data; bpy.data.objects.remove(s.T); bpy.data.meshes.remove(m)
            s.st=t; s.T=testo12(t,.092,mat('cifra18',c=(.015,.018,.015),r=.5)[0],Matrix.Identity(4),s.nome)
        loc=lambda X,Y,Z: W0@Mc@Matrix.Translation((X+sh,Y,Z))@W0.inverted(); s.T.matrix_world=loc(3.96,.695,-2.62); [setattr(o,'matrix_world',loc(X,Y,Z)) for o,X,Z,Y in s.S]
    def punto(s,X,Y,Z,scorre=True): return s.Mc@Vector((X+(s.d-3.04 if scorre else 0),Y,Z))
    def tutti(s): return s.O+[s.T]+[o for o,*_ in s.S]
@ripresa
def o05_calibro():
    tavolo_vero(((5.2,16.5,33),(2.5,5.7,.4),49,13,(1.5,4,1)),tazza=False); a=cartuccia9(); zb=1.6; zc=.4; a.metti((-.02,1.765,zb),0,-90); C=Calibro18(); PD=Pugno18('right',1.05); PS=Pizzico18('left')
    def anim(f):
        i=f/1.25; ap=sm(fra(i,2,11)); ch=sm(fra(i,24.5,33)); st=11.2*(sm(fra(i,34.8,40.5))-sm(fra(i,42.5,48.5))); th=math.radians(st); d=4.2*ap if i<12 else 4.2+(D18-4.2)*ch; d=(D18+W18*math.sin(th))/math.cos(th) if i>=33.5 else d; y=.36+4.2*(1-sm(fra(i,12.8,23))); C.posa(d,0.,y,zc,-st); G=Matrix.Rotation(math.radians(-st),3,'Y')
        c=C.punto(12.9,0.,-2.6); as_=G@Vector((-1,0,0)); ve=G@Vector((0,.70,.72)); R=PD.pollice(c,as_,ve,C.punto(6.5,.30,-1.02),G@Vector((-.15,.86,-.48)),'p'); PD.tiene(c,as_,ve,(.30,-.66,.72),R,60.)
        p=C.punto(-3.55,0.,-2.6,False); a_=G@Vector((0,0,-1)); PS.tieni(p,a_,dita18(a_,G@Vector((-.86,-.62,.30)),False),.24,Vector((-.80,-.52,.42)),lungo=45.)
    return dict(n=64,anim=anim,camp=12,lastra=56,mobili=lambda f: C.tutti()+PD.O+PS.O,mar=.02,fuori_no=('mano','calibro'))
# ---------- carta e telefono ----------
@ripresa
def o05_foto(): return chat(66,'Negozio di idraulica',((4,'dx','img:'+foto_di('d02_confronto',0)+'|.16,.06,.50,.84'),(27,'dx','Cerco questa. È larga 35 millimetri.'),(41,'sx','Quanti buchi ha sotto?'),(51,'dx','Tre.'),(56,'sx','Ce l’ho. Gliela tengo da parte.')),((8,26,'Cerco questa. È larga 35 millimetri.',0),(44,50,'Tre.',0)))
@ripresa
def o05_messaggio(): return chat(56,'Signor Bruno',((34,'dx','Vado a prendere il pezzo, torno alle 11. L’acqua in casa c’è. Non aprite i due rubinetti sotto il lavabo.'),(47,'sx','Va bene, grazie.')),((3,33,'Vado a prendere il pezzo, torno alle 11. L’acqua in casa c’è. Non aprite i due rubinetti sotto il lavabo.',0),))
@ripresa
def o05_foglio():
    tavolo_vero(C_DOC,tazza=False); C=Foglio(29.7,21.,0,0,0,.05,7,'foglio55',62,.4); W=C.ppc; I=C.vuoto((252,251,246)); d=ImageDraw.Draw(I); ne,gr,bl_,li=(20,24,30),(84,90,98),(18,66,130),(150,156,162); T=lambda x,y,t,f,h,c=ne,a='lt': d.text((x*W,y*W),t,font=car(f,h*W),fill=c,anchor=a)
    T(1.5,1.2,'LA SCORTA: SEMPRE IN BORSA','stb',1.12); d.line((1.5*W,2.75*W,16.3*W,2.75*W),fill=li,width=3); T(18.0,1.2,'I POLLICI','stb',1.12); d.line((18.0*W,2.75*W,28.2*W,2.75*W),fill=li,width=3)
    for i,(a,b) in enumerate((('Guarnizioni piatte','3/8 · 1/2 · 3/4, dieci per misura'),('O-ring assortiti','le gomme tonde'),('2 cartucce','una da 35 mm, una da 40 mm'),('2 flessibili','M10 da una parte, 3/8 dall’altra'),('1 rubinetto sotto lavabo','1/2 per 3/8'),('2 raccordi a stringere','uniscono due tubi'),('2 tappi da 1/2','chiudono un tubo aperto'),('Teflon','due rotoli'))):
        y=3.15+i*1.72; d.rounded_rectangle((1.6*W,(y+.10)*W,2.5*W,(y+1.0)*W),6,outline=(60,66,72),width=4); T(3.1,y-.08,a,'stb',.98); T(3.1,y+.86,b,'st',.70,gr)
    T(18.0,3.1,'misuri fuori','st',.78,gr); T(24.0,3.1,'e chiedi','st',.78,gr)
    for i,(a,b) in enumerate((('17 mm','3/8'),('21 mm','1/2'),('26 mm','3/4'),('33 mm','1 pollice'))): y=4.25+i*1.95; d.rounded_rectangle((17.8*W,y*W,28.3*W,(y+1.7)*W),14,fill=(238,242,246) if i%2==0 else (252,251,246)); T(18.4,y+.85,a,'stb',1.18,ne,'lm'); T(24.0,y+.85,b,'stb',1.18,bl_,'lm'); d.line((21.9*W,(y+.85)*W,23.3*W,(y+.85)*W),fill=li,width=4); d.polygon([(23.5*W,(y+.85)*W),(23.1*W,(y+.62)*W),(23.1*W,(y+1.08)*W)],fill=li)
    T(18.0,12.6,'AL BANCO DICI','stb',1.0); d.line((18.0*W,13.95*W,28.2*W,13.95*W),fill=li,width=3)
    for i,t in enumerate(('1. che pezzo è','2. che misura ha','3. dove va')): T(18.0,14.25+i*1.22,t,'st',.98)
    T(1.5,18.9,'Hai usato un pezzo? Segnalo qui. La sera lo ricompri.','mano',.98,bl_); C.mostra(I); inquadra([C.dove(a*W,b*W) for a in (.2,29.5) for b in (.3,20.7)],(.02,.90,.42),marg=(.02,.03)); return dict(n=1,anim=lambda f: None,camp=20,lastra=80)
# ---------- gli attrezzi, e i pezzi con la frase da dire ----------
def sacchetto_fila18():
    L=chiaro('busta18',(.93,.96,.97),.10,.05); W_,H_,nx,ny=11.,14.5,26,30; V=[]
    al=lambda u,v: 3.62*(1-sm((abs(u)-.36)/.56))*sm((v+.50)/.28)*(1-sm((v-.80)/.19))
    for l in (0,1):
        for j in range(ny):
            for i in range(nx): u,v=i/(nx-1)*2-1,j/(ny-1)*2-1; V.append(v3(u*W_/2,.06 if l==0 else .16+al(u,v)*(1+.03*math.sin(u*5+1)*math.cos(v*4))+.07*(rum(u*2.2,v*2.6,3.,3)+.6),v*H_/2))
    F=[(l*nx*ny+j*nx+i,l*nx*ny+j*nx+i+1,l*nx*ny+(j+1)*nx+i+1,l*nx*ny+(j+1)*nx+i)[::(-1 if l==0 else 1)] for l in (0,1) for j in range(ny-1) for i in range(nx-1)]; o=oggetto('busta18',V,F,L); o.visible_shadow=False; ro,_=mat('zip18',c=(.55,.03,.02),r=.4); scatola('zip18',v3(0,.30,-H_/2+.45),(W_*K,.17*K,.12*K),ro,.004); bi,_=mat('eti18',c=(.90,.90,.87),r=.6); a=cartuccia9(); a.metti((0,1.84,5.55),0,-90)
    scatola('eti18',v3(0,.36,-5.2),(8.6*K,2.4*K,.02*K),bi,.0); testo12('35 mm',.205,mat('nero18',c=(.02,.02,.03),r=.5)[0],Matrix.Translation(v3(0,.40,-5.2)),'sacchetto9')
fila_attrezzi('o05_attrezzi',['calibro','metro','telefono','pennarello',('sacchetto9',sacchetto_fila18,dict(dritto=True,tilt=14))],dove='tavolo')
def con_cartello18(fa,testo,z=5.6,w=9.6,h=3.0,s=1.35):
    def f(): fa(); cartellino(testo,0,z,0,w,h,'cartellino9',s)
    return f
def guarn18(): 
    for r,d,x,z in ((.72,.40,-2.9,.3),(.72,.40,-.9,-1.2),(.72,.40,1.1,.5)): V,F=tornio([(d*K,0),((r-.03)*K,0),(r*K,.003),(r*K,.017),((r-.03)*K,.020),(d*K,.020)],48,True); o=oggetto('gua18',V,F,mat('gomma18g',c=(.030,.030,.032),r=.55)[0]); o.matrix_world=Matrix.Translation(v3(x*1.25,.0,z*1.25))@Matrix.Scale(1.55,4)
def arresto18():
    prima=set(bpy.data.objects); Z=importa('E01',solo=('arresto_f',)); Z.libera('arresto_f'); bpy.context.view_layer.update(); O=[o for i in Z.P if i.startswith('arresto_f') for o in Z.oggetti(i) if o.type=='MESH' and not o.hide_render]; O=list(dict.fromkeys(O)); [setattr(o,'hide_render',True) for o in bpy.data.objects if o not in prima and o not in O and o.type=='MESH']; B=np.array([tuple(o.matrix_world@Vector(c)) for o in O for c in o.bound_box]); a,b=B.min(0),B.max(0); T=Matrix.Translation((-(a[0]+b[0])/2,-(a[1]+b[1])/2,-a[2]))
    r=[]
    for o in O:
        q=o
        while q.parent is not None: q=q.parent
        q not in r and r.append(q)
    for q in r: q.matrix_world=T@q.matrix_world
def fless18():
    P=[(-5.2,1.0,3.4),(-5.2,1.0,1.4),(-5.3,1.0,-.8),(-4.2,1.0,-3.6),(0,1.0,-5.3),(4.2,1.0,-3.6),(5.3,1.0,-.8),(5.2,1.0,1.4),(5.2,1.0,3.4)]; flessibile_t(P,.56,'treccia5'); ot=mat('dado18m',c=(.70,.60,.42),m=1.,r=.24)[0]; ac=mat('bussola18',c=(.62,.63,.64),m=1.,r=.28)[0]
    def tond(x,L,n,m,liscio=True): V,F=tornio([(max(r,.001)*K,y*K) for r,y in L],n); o=oggetto('treccia5',V,F,m,liscio); o.matrix_world=Matrix.Translation(v3(x,1.0,3.2))@Matrix.Rotation(math.pi/2,4,'X'); return o
    for x in (-5.2,5.2): tond(x,[(.57,-.5),(.74,-.42),(.76,.9),(.66,1.0),(.40,1.02)],40,ac)
    tond(-5.2,[(.40,.95),(.52,1.0)]+[(.50-.065*(j%2),1.05+.09*j) for j in range(18)]+[(.42,2.72),(.30,2.76),(.001,2.76)],48,ot); tond(5.2,[(.60,.95),(1.06,1.0),(1.12,1.08),(1.12,2.42),(1.06,2.5),(.83,2.5),(.83,1.2),(.001,1.2)],6,ot,False)
def nipplo18(): altra18('A06')['nipplo6']('1/2',0,0,0,False,0.,'raccordo55')
def teflon18():
    exec(compile(open('/home/claude/corso/lezioni/comuni/banco.py').read(),'banco.py','exec'),globals()) if 'rotolo_b' not in globals() else None; R_,g=rotolo_b('teflon55'); g.matrix_world=Matrix.Translation(v3(0,.76,0))
def tappo18():
    ot=mat('ottone_t18',c=(.74,.54,.20),m=1.,r=.26)[0]; V,F=tornio([(.001,0),(1.18*K,0),(1.30*K,.008),(1.30*K,.088),(1.18*K,.098),(.001,.098)],6); a=oggetto('tappo55',V,F,ot,False); P=[(1.02,.95)]+[(1.045-.085*(j%2),1.0+.09*j) for j in range(14)]+[(.95,2.28),(.80,2.34),(.001,2.34)]; V,F=tornio([(r*K,y*K) for r,y in P],72); b=oggetto('tappo55',V,F,ot)
    for o in (a,b): o.matrix_world=Matrix.Translation(v3(-1.2,1.13,0))@Matrix.Rotation(math.pi/2,4,'Y')@Matrix.Rotation(math.radians(30),4,'Z')
_CC18=lambda n,fa,t,z=5.6,w=9.6,**k: (n,con_cartello18(fa,t,z,w),dict(dritto=True,tilt=15,**k))
def cart18(): a=cartuccia9(); a.metti((0,.0,.0),14)
fila_attrezzi('o05_banco',[_CC18('guarnizioni9',guarn18,'3 guarnizioni 3/8',4.4,9.6),_CC18('cartuccia5',cart18,'cartuccia da 35',4.4,8.6),_CC18('arresto9',arresto18,'1/2 per 3/8',6.4,8.),_CC18('treccia5',fless18,'30 cm · M10 e 3/8',8.4,11.4),_CC18('raccordo55',nipplo18,'1/2 maschio maschio',4.0,11.4),_CC18('teflon55',teflon18,'teflon',4.6,6.),_CC18('tappo55',tappo18,'tappo da 1/2',4.0,8.4)],dove='tavolo',aria=2.6)
