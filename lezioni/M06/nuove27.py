

GOM6=(.78,.50,.03)
def _altra6(lez):
    g=globals(); k='_L18_'+lez
    if k not in g: d={a:b for a,b in g.items() if not a.startswith('_L18_')}; p=f'/home/claude/corso/lezioni/{lez}/riprese.py'; exec(compile(open(p).read(),p,'exec'),d); g[k]=d
    return g[k]
def pizzico6(lato='right',nuda=False,nome='mano'): H=_altra6('O04')['Pizzico18'](lato,nuda); [o.__setitem__('nome',nome) for o in H.O]; return H
def punta6(m,g,p,d,w):
    t=m.giunti(g)[m.ix['index-finger-tip']]; F0,N0=-t[:3,2],-t[:3,1]; P0=t[:3,3]*100+F0*.25+N0*.60; d=np.array(d,float); d/=np.linalg.norm(d); w=np.array(w,float); w=w-d*(w@d); w/=np.linalg.norm(w)
    Q=np.c_[d,w,np.cross(d,w)]@np.c_[F0,N0,np.cross(F0,N0)].T; T=np.eye(4); T[:3,:3]=Q; T[:3,3]=np.array(p,float)-Q@P0; return T
INDICE6=np.array([3,14,20,10, 0,72,84,46, 0,76,86,48, 0,79,85,48, 20,32,6,34,34],float)
# ---------- il secchio di acqua pulita vicino al serbatoio, e il coperchio appoggiato su un telo
@ripresa
def m06_secchio():
    S=Serb5(((46,150,352),(-12,30,90),38,14,(-20,20,110)),coperchio=True); S.livello(YC5); S.flusso(0,0,0); S.v.braccio(S.v.su_acqua(YC5)); w=mat('acqua_s6',c=(.24,.44,.52),r=.05,spec=.6)[0]; s1=secchio('#5b8fb8'); s1.location=v3(-88,0,112); s1.rotation_euler=(0,0,.4); AcquaSecchio6(-88,0,112,w).livello(21.5,0,0.); ME=Melma5(1.2).oggetti()
    T_=_telo_fila(-67,67,95,163,_tela_fila((.72,.735,.73)),5); C0=[o.matrix_world.copy() for o in S.CO]
    def anim(f):
        giu=f>.5; vuoto=f>1.9; T_.hide_render=not giu; S.w.hide_render=vuoto; [setattr(o,'hide_render',vuoto) for o in ME]; S.v.braccio(-.80 if vuoto else S.v.su_acqua(YC5)); uscita_sb(giu and not vuoto)
        for o,m in zip(S.CO,C0): o.matrix_world=Matrix.Translation(v3(0,.55-102.5,96))@m if giu else m
    return dict(n=3.75,anim=anim,camp=14,lastra=64,mobili=S.CO+[T_,S.w]+ME+S.v.B+[o for o in bpy.context.scene.objects if o.get('nome')=='uscita5' and o.name.startswith('leva')])
# ---------- quanto è alta l'acqua: il metro va giù dritto nel serbatoio pieno, fino al fondo
def metro6(al=2.5): O,E=_spazio_fila('banco.py')['metro_v'](100,True,'metro_lungo',al); return O,E
def posa_metro6(E,x,y,z): E.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(-math.pi/2,4,'Y')
XM6,ZM6=14.,57.
@ripresa
def m06_metro():
    S=Serb5(((44,140,310),(6,64,44),41,12,(10,60,55)),coperchio=False,chiuso=True); uscita_sb(); Melma5(1.2); S.livello(YC5); S.flusso(0,0,0); S.v.braccio(S.v.su_acqua(YC5)); O,E=metro6(); H=pizzico6('right'); la=O[0].data; n_=len(la.vertices); V0=np.empty(n_*3,np.float32); la.vertices.foreach_get('co',V0); CA=[(o,o.matrix_basis.copy()) for o in O[3:]]
    def esce(e):
        V=V0.copy(); V[::3]=np.minimum(V[::3],e*K); la.vertices.foreach_set('co',V); la.update(); [setattr(o,'matrix_basis',Matrix.Translation(((e-100.)*K,0,0))@m) for o,m in CA]
    def anim(f):
        v=1-sm(fra(f,1,12)); e=2.5+97.5*sm(fra(f,12,33)); d=np.array([52.,24.,8.])*v; esce(e); posa_metro6(E,XM6+d[0],107.62-e+d[1],ZM6+d[2]); H.tieni((XM6+d[0],112.02+d[1],ZM6+3.4+d[2]),(-1,0,0),(-.10,-.55,-.83),1.80,(.85,.42,.30)); no=bool(v>.985); [setattr(o,'hide_render',no) for o in O+H.O]
    return dict(n=42,anim=anim,camp=8,lastra=48,mobili=O+H.O,mar=.03,fuori_no=('mano','metro_lungo'))
@ripresa
def m06_metro2():
    S=Serb5(((26,100,108),(12.6,82,58),50,12,(14,82,57)),coperchio=False,chiuso=True); Melma5(1.2); S.livello(YC5); S.flusso(0,0,0); S.v.braccio(S.v.su_acqua(YC5)); O,E=metro6(); posa_metro6(E,XM6,7.62,ZM6); return dict(n=1,anim=lambda f: None,camp=16,lastra=72)
# ---------- il fermo, il lucchetto e il cartello sulla levetta della pompa: lo stesso gesto, e le stesse mani, della A02 (Ferma27 in lezioni/A02/nuove27.py). All'indietro si toglie tutto
@ripresa
def m06_blocco():
    A=_altra6('A02'); muro_q(((17,150,56),(5.2,143.3,7),46,9,(8,146,9)),1.35); Q=A['Quadro'](nomi=('GENERALE','SCALE','CITOFONO','CANCELLO','POMPA')); Q.leva(4,0); B=scrivi_cartello6(A['Blocco_q'](Q,4)); F=A['Ferma27'](Q,4,B,A['TB27'],sinistra=True); a_=np.empty(B.F.w*B.F.h*4,np.float32); B.F.im.pixels.foreach_get(a_); im_=Image.fromarray((np.clip(a_.reshape(B.F.h,B.F.w,4)[::-1,:,:3],0,1)*255).astype(np.uint8))
    return dict(n=76,anim=lambda f: F.anim(f/1.25),camp=10,lastra=72,mobili=F.O,mar=.03,fuori_no=('mano','blocco_q','lucchetto','cartello_q'),scritta_bozza=dict(o=B.G[2][1][0],img=lambda f: im_))
# ---------- l'aspiraliquidi si monta: il tubo nella bocca, e poi il tasto
def ne6(): return mat('asp_n',c=(.03,.03,.033),r=.45)[0]
def costole6(T,n,q,forza=.10):
    k_=T.o.data.vertices; w=np.array([1+forza*(1 if (i%3)==0 else 0) for i in range(q)]); V=np.empty(len(k_)*3,np.float32); k_.foreach_get('co',V); V=V.reshape(q,n,3); m_=V.mean(1,keepdims=True); k_.foreach_set('co',(m_+(V-m_)*w[:,None,None]).ravel().astype(np.float32)); T.o.data.update()
def raccordo6(): o=cil('tubo_asp5',[(1.86,0),(2.34,0),(2.40,.25),(2.42,4.),(2.96,4.1),(3.06,4.4),(3.06,11.6),(2.7,12.1),(2.05,12.3),(1.86,12.3)],ne6(),56,True); lungo_(o,(0,0,0),(0,0,1)); return o,o.matrix_world.copy()
@ripresa
def m06_monta():
    cantina(((-72,84,206),(-9,27,98),46,13,(-14,26,102))); xa,za=-17.,84.; A_=AspiraSB(xa,za); [bpy.data.objects.remove(o) for o in A_.S]; A_.S=[]; r_,R0=raccordo6(); gr=mat('asp_g',c=(.23,.24,.25),r=.5)[0]; Y=A_.YB; ZF=za+19.4-4.05; ta=next(o for o in A_.T if o.name.startswith('tasto')); ta0=ta.matrix_basis.copy()
    def via_t(z): e=z+11.4; return [(xa,Y,e),(xa,Y,e+5),(xa+2.2,Y-2.4,e+13),(xa+10,Y-9.5,e+20),(xa+24,3.2,e+21),(xa+44,2.2,za+42),(xa+76,2.2,za+34),(xa+112,2.2,za+38),(xa+150,2.2,za+52)]
    T=CavoV(via_t(ZF),1.95,gr,'tubo_asp5',n=24,q=140); H=grana5n(_spazio_chiave()['Man10']('right',60.)); apri=_spazio_chiave()['APRE10']; g1,T1=H.pugno(np.array([xa,Y,0.]),(0,0,-1),(.96,-.28,0),3.08); p2=np.array([xa+.2,43.35,za+13.0]); pr=np.array([0,-.58,-.81]); T2=punta6(H,INDICE6,p2,(-.50,-.60,-.62),pr)
    def anim(f):
        k=sm(fra(f,3,22)); z=ZF+19.*(1-k); r_.matrix_world=Matrix.Translation(v3(xa,Y,z))@R0; T.posa(via_t(z)); costole6(T,24,140); s_=.16*(sm(fra(f,49,51.5))-sm(fra(f,53,55))); ta.matrix_basis=Matrix.Translation(v3(0,-.58*s_,-.81*s_))@ta0
        if f<37: v=sm(fra(f,26,36)); M=T1.copy(); d=np.array([.55,.72,.42])*78*v; M[:3,3]+=np.array([0,0,z+8.6])+d; H.posa(g1+apri*.9*sm(fra(f,23,26)),M,np.array([xa+14.,Y+42.,z+18.])+d)
        else: v=1-sm(fra(f,37.5,48))+sm(fra(f,56,67)); M=T2.copy(); d=np.array([.66,.46,.60])*66*v+pr*s_-pr*.9*(1-sm(fra(f,47,50.5))+sm(fra(f,53.5,56))); M[:3,3]+=d; H.posa(INDICE6,M,p2+np.array([35.9,22.4,8.5])+d)
        H.mo.hide_render=bool(v>.985)
    return dict(n=70,anim=anim,camp=10,lastra=56,mobili=[r_,T.o,ta]+H.O,mar=.03,fuori_no=('mano','tubo_asp5'))
# ---------- la spina in una presa in alto, lontana dall'acqua, con le mani asciutte. All'indietro si stacca
def presa6(x,y,z=0.):
    b=mat('presa_b',c=(.84,.84,.82),r=.30,coat=.2)[0]; d=mat('presa_d',c=(.72,.72,.70),r=.35)[0]; n_=mat('presa_n',c=(.012,.012,.012),r=.7)[0]; O=[scatola('presa6',v3(x,y,z+.45),(1.22,.09,.82),b,.035),scatola('presa6',v3(x,y,z+.95),(.72,.03,.50),d,.02)]
    for k in (-1,0,1):
        O.append(scatola('presa6',v3(x+k*2.25,y,z+1.08),(.215,.02,.46),b,.012))
        for j in (-1.3,0,1.3): V,F=tornio([(.001,.0),(.026,.0),(.030,.004)],20); q=oggetto('presa6',[(a,-c,e) for a,e,c in V],F,n_); q.location=v3(x+k*2.25,y+j,z+1.21); O.append(q)
    [o.__setitem__('nome','presa6') for o in O]; return O
_SPINA6=([-16.0,60.7,21.3,5.2, -16.0,85.8,0,0, -13.8,49.9,38.2,22.9, -12.7,56.0,44.2,26.5, 37.8,14.3,9.6,18.5,8.6],[[.3004,-.3404,.891,1.2241],[.7424,-.503,-.4425,131.8604],[.5988,.7944,.1016,8.9888],[0,0,0,1]],[22.,112.,48.])
@ripresa
def m06_spina():
    cantina(((-44,143,66),(4,122.5,8),42,11,(0,129,6))); presa6(0,130); ne=mat('gomma_sp',c=(.028,.028,.031),r=.55)[0]; ot=mat('ott_sp',c=(.74,.61,.34),m=1.,r=.28)[0]; e=bpy.data.objects.new('perno_sp',None); bpy.context.scene.collection.objects.link(e); P=[]
    for z0,z1,w0,w1,h0,h1 in ((0,.9,2.5,2.5,5.0,5.0),(.9,3.3,2.5,2.1,5.0,4.0),(3.3,4.6,2.1,1.5,4.0,2.0)):
        V=[v3(sx*w/2,sy*h/2,z) for z,w,h in ((z0,w0,h0),(z1,w1,h1)) for sx,sy in ((-1,-1),(1,-1),(1,1),(-1,1))]; o=oggetto('spina6',[tuple(v) for v in V],[(0,1,2,3),(7,6,5,4)]+[(i,(i+1)%4,4+(i+1)%4,4+i)[::-1] for i in range(4)],ne,False); b=o.modifiers.new('b','BEVEL'); b.width=.028; b.segments=3; P.append(o)
    for j in (-1.3,0,1.3): q=cil('spina6',[(.001,0),(.24,0),(.24,1.75),(.16,1.9),(.001,1.9)],ot,20); lungo_(q,(0,j,.02),(0,j,-1)); P.append(q)
    q=cil('spina6',[(.001,0),(.62,0),(.55,2.2),(.44,2.4),(.001,2.4)],ne,24); lungo_(q,(0,0,4.5),(0,-.25,6)); P.append(q); [(setattr(o,'parent',e),o.__setitem__('nome','spina6')) for o in P]
    def filo(d): z=1.24+d; return [(0,130-.04*d,z+4.8),(0,129.6-.1*d,z+7.0),(-.4,127.2-.2*d,z+9.2),(-1.2,122-.3*d,z*.9+9.8),(-2.4,112,8.2+.5*d),(-3.4,96,5.0+.2*d),(-3.0,70,3.4),(-2.0,30,3.)]
    T=CavoV(filo(0),.40,ne,'spina6',n=14,q=90); H=grana5n(_spazio_chiave()['Man10']('right',60.)); apri=_spazio_chiave()['APRE10']; g_,T_,go_=[np.array(x,float) for x in _SPINA6]
    def anim(f): k=sm(fra(f,3,16)); d=11.*(1-k); v=sm(fra(f,19,31)); e.matrix_world=Matrix.Translation(v3(0,130-.12*d,1.24+d)); T.posa(filo(d)); u=np.array([0,-.12*d,d])+np.array([20.,-38.,44.])*v; M=T_.copy(); M[:3,3]+=u; H.posa(g_+apri*.9*sm(fra(f,16.5,19.5)),M,go_+u); H.mo.hide_render=bool(v>.985)
    return dict(n=33.5,anim=anim,camp=12,lastra=64,mobili=P+[T.o]+H.O,mar=.03,fuori_no=('mano','spina6'))
# ---------- la candeggina: la bottiglia con la sua etichetta, il bicchiere, le mani con i guanti di gomma
def etichetta6(cx=1.0,cy=24.6,z=47.76,w=8.2,h=11.4):
    I=Image.new('RGB',(820,1140),(250,250,247)); d=ImageDraw.Draw(I)
    def T(y,t,h_,c,f='uib',largo=740):
        while d.textlength(t,font=car(f,h_))>largo: h_-=2
        d.text((410,y),t,font=car(f,h_),fill=c,anchor='mm')
    d.rectangle((0,0,820,300),fill=(18,62,140)); T(110,'CANDEGGINA',150,(252,252,250)); T(228,'classica',92,(252,252,250)); T(400,'senza profumo',104,(18,62,140)); d.rectangle((60,500,760,506),fill=(18,62,140)); T(600,'ipoclorito di sodio',90,(24,24,26)); T(810,'5%',290,(186,24,18)); T(1040,'non mescolare con altri prodotti',50,(60,62,66),'ui')
    F=Figura('etich6',820,1140); F.metti(I,'e'); m,n=mat('etich6',r=.42); t=F.nodo(n('ShaderNodeTexImage',extension='EXTEND')); n.su('Base Color',t.outputs[0]); o=piano_foto('candeggina5',w,h,.25,0.,m); o.matrix_world=Matrix.Translation(v3(cx,cy,z))@Matrix.Rotation(math.pi/2,4,'X'); o['nome']='candeggina5'; o['_f']=1; ETIC6.append(F); return o
ETIC6=[]
def bottiglia_c6(tappo=True):
    Z=importa('A09',solo=('cas.candeggina',)); O=[o for o in Z.oggetti('cas.candeggina') if o.type=='MESH']; bpy.context.view_layer.update(); W={o:o.matrix_world.copy() for o in O}; via=[o for o in O if o.material_slots and (o.material_slots[0].material.name.startswith('bianco') or (not tappo and 'blu' in o.material_slots[0].material.name))]
    for o in O: o.parent=None; o.matrix_world=W[o]
    [(O.remove(o),bpy.data.objects.remove(o)) for o in via]; O.append(etichetta6())
    if not tappo:
        bi=mat('collo_cg',c=(.86,.86,.84),r=.34,coat=.15)[0]; bu=mat('buio_cg',c=(.02,.02,.018),r=.9)[0]; co=cil('collo_cg',[(1.22,38.7),(1.52,38.7),(1.52,39.0),(1.66,39.15),(1.66,39.32),(1.52,39.45),(1.52,39.75),(1.66,39.9),(1.66,40.05),(1.52,40.2),(1.52,40.5),(1.46,40.6),(1.26,40.6),(1.22,40.5)],bi,48,True); fo=cil('foro_cg',[(.001,39.0),(1.24,39.0)],bu,40); [setattr(o,'matrix_world',Matrix.Translation(v3(1.,0,44.))) for o in (co,fo)]; O+=[co,fo]
    [o.__setitem__('nome','candeggina5') for o in O]; bpy.context.view_layer.update(); return O
SB6=.905
def bicchiere_c6():
    p=chiaro('plast6',(.90,.93,.95),.16,.06); P=[(.001,.10),(2.55,.10),(2.62,.0),(2.72,.05),(3.02,3.1),(3.10,3.2),(3.02,3.3),(3.12,4.4),(3.20,4.5),(3.12,4.6),(3.55,9.2),(3.72,9.35),(3.66,9.52),(3.50,9.42),(3.02,4.5),(2.92,3.2),(2.58,.22),(.001,.22)]; return cil('bicchiere6',[(r*SB6,y*SB6) for r,y in P],p,72,True)
GIRI6=tuple((r*SB6-.03,y*SB6) for r,y in ((2.58,.26),(2.92,3.2),(3.02,4.5),(3.49,9.3)))
def giallo6(): return mat('cand6',c=(.80,.84,.40),r=.05,spec=.6)[0]
def mano_g6(lato,r,u0=1.): H=mano_sb(lato,GOM6); q=H.pieghe(r,1.,u0); cy,cv,_=H.cil; return H,q,H.P*cv+np.array([0,cy,0])+H.A*H.zc
@ripresa
def m06_bicchiere():
    cantina(((-13,50,158),(5.0,12.6,98),45.5,11,(2,8,98))); T_=_telo_fila(-34,42,76,124,_tela_fila((.60,.585,.53)),6); g=bicchiere_c6(); xg,zg=-6.,98.; yg=.35; g.matrix_world=Matrix.Translation(v3(xg,yg,zg)); li=giallo6(); O=bottiglia_c6(False); I=W0.inverted(); W={o.name:o.matrix_world.copy() for o in O}; c=Vector((1.,40.6,44.)); L=FiloSB(li,'candeggina5',.50,n=40,apre=.70,mosso=.07)
    q_=oggetto('candeggina5',[(0,0,0)]*(48*2),[tuple(range(48))[::-1],tuple(range(48,96))]+[(i,(i+1)%48,48+(i+1)%48,48+i) for i in range(48)],li); q_['nome']='candeggina5'; HL,ql,cl=mano_g6('left',2.95,.7); HR,qr,cr=mano_g6('right',4.6,.9)
    def pieno(y):
        R=lambda t: float(np.interp(t,[b for _,b in GIRI6],[a for a,_ in GIRI6])); V=[(xg+R(t)*math.cos(2*math.pi*i/48),yg+t,zg+R(t)*math.sin(2*math.pi*i/48)) for t in (.26,max(.30,y)) for i in range(48)]; q_.data.vertices.foreach_set('co',np.array([tuple(v3(*v)) for v in V],np.float32).ravel()); q_.data.update(); q_.hide_render=bool(y<.32)
    def anim(f):
        a=math.radians(98)*sm(fra(f,4,15))*(1-sm(fra(f,35,45))); y=.26+7.75*sm(fra1(f,14.5,37))**.9; pieno(y); Q=Matrix.Rotation(a,3,'Z'); k=min(1.,a/1.6); lab=Vector((xg+3.6+7.6*(1-k),yg+13.6+12*(1-k),zg)); b=lab-Q@Vector((-1.45,0,0)); R_=Matrix.Translation(b)@Q.to_4x4()@Matrix.Translation(-c)
        for o in O: o.matrix_world=W0@R_@I@W[o.name]
        h=R_@Vector((c.x+.4,25.5,c.z)); posa_presa_sb(HR,qr,cr,tuple(h),Q@Vector((0,1,0)),Q@Vector((.90,0,-.44)),Vector((.50,-.08,.86)).lerp(Vector((.46,.26,.85)),k),70.)
        posa_presa_sb(HL,ql,cl,(xg,yg+3.9,zg),(0,1,0),(-.90,0,-.44),(-.50,.14,.86),70.); d=Q@Vector((0,1,0)); on=sm(fra(f,12.5,15))*(1-sm(fra(f,35,38))); L.posa(f,tuple(lab+d*.05+Vector((-.1,-.25,0))),(16*d.x-2,-8,0),yg+y,.90*on,min(1.,max(0.,(f-12.5)/3.)),min(1.,max(0.,(f-36)/3.)))
    return dict(n=50,anim=anim,camp=10,lastra=56,mobili=O+[L.o,q_]+HR.O+HL.O,mar=.03,fuori_no=('mano','candeggina5','bicchiere6'))
class PienoG6(PienoSB):
    def posa(s,f): q=PienoSB.posa(s,f); s.o.hide_render=bool(float(np.interp(f,s.t,s.v))<3. or len(s.o.data.polygons)<4); return q
CVE_SB=((60,142,236),(-1,88,40),57,11,(0,92,44))
@ripresa
def m06_versa():
    S=Serb5(CVE_SB,coperchio=False); becco_sb(S); S.livello(60.); S.flusso(0,1.,0); S.v.braccio(S.v.su_acqua(60.)); g=bicchiere_c6(); H,qh,ch=mano_g6('right',2.95,.7); li=giallo6(); L=FiloSB(li,'candeggina5',.62,n=44,apre=.60,mosso=.12); W_=OndeSB(S); W2=OndeSB(S); C_=30.; B0=Vector((8.,97.,46.)); lab_=Vector((0,8.5,3.25))
    def giro(f): k=min(2,int(f//C_)); return k,f-k*C_
    def posto(f,k):
        t=f-k*C_; v=1-sm(fra(t,0,10))+sm(fra(t,23.5,30)); a=math.radians(112)*sm(fra(t,10,16.5))*(1-sm(fra(t,19.5,24))); P=B0+Vector((80,26,8))*v; return Matrix.Translation(P+Vector((0,4,0)))@Matrix.Rotation(a,4,'X')@Matrix.Translation(Vector((0,-4,0))),v,a
    P_=[PienoG6((lambda f,k=k: posto(min(max(f,k*C_),(k+1)*C_-.01),k)[0]),int(3*C_)+3,V0,li,GIRI6) for k,V0 in enumerate((176.,176.,88.))]; [p.o.__setitem__('nome','candeggina5') for p in P_]; [setattr(p.o,'name','cand_b%d'%k) for k,p in enumerate(P_)]
    def anim(f):
        k,t=giro(f); y=60.+2.*f/96.; S.livello(y); S.v.braccio(S.v.su_acqua(y)); S.flusso(f,1.,0); W2.posa(f,1.); M,v,a=posto(f,k); fin=bool(f>=3*C_-.2 or v>.985); g.matrix_world=W0@M@W0.inverted(); g.hide_render=fin
        for j,p in enumerate(P_):
            if j==k: p.posa(f); p.o.hide_render=bool(p.o.hide_render or fin)
            else: p.o.hide_render=True
        R_=M.to_3x3(); posa_presa_sb(H,qh,ch,tuple(M@Vector((0,3.9,0))),R_@Vector((0,1,0)),R_@Vector((0,0,-1)),Vector((.90,.30,.30)),80.); H.mo.hide_render=fin; s0=12. if k<2 else 13.6
        l=M@lab_; on=sm(fra(t,s0,s0+2))*(1-sm(fra(t,18.5,21))); L.posa(f,tuple(l+Vector((0,-.2,-.05))),(0,-6,24),y,.95*on,min(1.,max(0.,(t-s0)/3.)),min(1.,max(0.,(t-19)/3.))); W_.posa(f,sm(fra(t,s0+2.5,s0+4.5))*(1-sm(fra(t,21,24))),x=l.x,z=l.z+6.6)
    return dict(n=96,anim=anim,camp=8,lastra=48,mobili=[g,L.o,S.g1,S.w]+[p.o for p in P_]+S.v.B+W_.O+W2.O+H.O,mar=.03,fuori_no=('mano','candeggina5','bicchiere6'))
