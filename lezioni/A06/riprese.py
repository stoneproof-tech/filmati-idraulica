
for _p in ('/home/claude/corso/lezioni/A03/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
MIS6={'3/8':(.83,'16,6'),'1/2':(1.05,'21'),'3/4':(1.32,'26,4'),'1':(1.66,'33')}
def ott6(): return mat('ottone6',c=(.69,.53,.28),m=1.,r=.25)[0],mat('ottone6f',c=(.62,.475,.25),m=1.,r=.30)[0]
def nipplo6(mis,x,z,giro=0.,piedi=True,y=-9.,nome=None):
    r=MIS6[mis][0]; ot,fl=ott6(); nome=nome or 'nipplo_'+mis.replace('/',''); h=1.15*r+.35; e=.62
    O=[cil(nome,[(r-.02,-e/2),(r*1.17,-e/2),(r*1.25,-e/2+.08),(r*1.25,e/2-.08),(r*1.17,e/2),(r-.02,e/2)],ot,6,True,False),filetto_b(nome,h+e/2,e/2-.02,r,fl,passo=.18,prof=.10,cono=1/16.),filetto_b(nome,-h-e/2,-e/2+.02,r,fl,passo=.18,prof=.10,cono=1/16.),cil(nome,[(r*.74,-h-e/2),(r-.09,-h-e/2),(r-.09,h+e/2),(r*.74,h+e/2)],ot,56,True)]; g=gruppo_t(O,None); [o.__setitem__('nome',nome) for o in O]
    g.matrix_world=Matrix.Translation(v3(x,y+(h+e/2 if piedi else r*1.25*.866),z))@Matrix.Rotation(math.radians(giro),4,'Z')@(Matrix.Identity(4) if piedi else Matrix.Rotation(math.pi/2,4,'Y')); return g,O,h+e/2
def esagono_v(nome,r,L,m,R=1.36,n=96):
    H=lambda a: math.cos(math.pi/6)/math.cos((a%(math.pi/3))-math.pi/6); P=[(0,r+.02,L-.16),(0,r+.13,L-.02),(1,r*(R-.10),L),(1,r*R,L-.10),(1,r*R,-L+.10),(1,r*(R-.10),-L),(0,r+.13,-L+.02),(0,r+.02,-L+.16)]; V=[]; F=[]
    for e,q,y in P: V+=[((q*(H(2*math.pi*i/n)/math.cos(math.pi/6)*.866 if e else 1))*math.cos(2*math.pi*i/n)*K,(q*(H(2*math.pi*i/n)/math.cos(math.pi/6)*.866 if e else 1))*math.sin(2*math.pi*i/n)*K,y*K) for i in range(n)]
    for k in range(len(P)-1): F+=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for i in range(n)]
    o=oggetto(nome,V,F,m); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.set_sharp_from_angle(angle=math.radians(24)); o['nome']=nome; return o
def manicotto6(mis,x,z,giro=0.,y=-9.,nome='femmina6',luce=0.):
    r=MIS6[mis][0]; ot,fl=ott6(); L=1.5; O=[esagono_v(nome,r,L,ot),filetto_b(nome,L-.10,-L+.10,r+.02,fl,passo=.18,prof=.13,cono=0.,dentro=True,smusso=False)]
    g=gruppo_t(O,None); [o.__setitem__('nome',nome) for o in O]; g.matrix_world=Matrix.Translation(v3(x,y+r*1.36*.866,z))@Matrix.Rotation(math.radians(giro),4,'Z')@Matrix.Rotation(math.pi/2,4,'X')
    if luce: q=g.matrix_world@Vector((0,0,(L+1.2)*K)); l=luce_p((0,0,0),luce,(1,.96,.88),.03); l.location=q
    return g,O
def cartello6(x,z,righe,w=5.4,h=3.4,y=-9.,nome='cartello4'):
    ca_=scatola(nome,(0,0,0),(w*K,.02,h*K),mat('carta4',c=(.88,.87,.82),r=.8)[0],.004); g=gruppo_t([ca_]+[testo12(t,s*K,mat('nero12',c=(.02,.02,.02),r=.5)[0],Matrix.Translation((0,-.012,yy*K))@Matrix.Rotation(math.pi/2,4,'X'),nome) for t,s,yy in righe],None); [setattr(o,'name',o.name) for o in ()]; g.matrix_world=Matrix.Translation(v3(x,y+h*.17,z))@Matrix.Rotation(math.radians(-66),4,'X'); ca_['nome']=nome; return g
@ripresa
def a06_maschio():
    banco_b(((.5,2.6,18.6),(.35,-7.25,1.8),50,9,(.4,-7.6,2)),False); nipplo6('1/2',-3.0,.4,0); manicotto6('1/2',3.3,.9,-27,luce=.55); cartello6(-3.0,4.7,[('M',1.5,.0)],2.6,2.2); cartello6(3.6,4.7,[('F',1.5,.0)],2.6,2.2); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def a06_quattro():
    banco_b(((.4,11.5,36),(.4,-7.0,2.6),49,11,(.5,-7.5,3)),False)
    for (m,(r,mm)),x in zip(MIS6.items(),(-9.0,-3.4,3.0,10.0)): nipplo6(m,x,-.6); cartello6(x,6.4,[(m+('' if m!='1' else ''),1.25,.62),(mm+' mm',.82,-.80)],5.0,3.4)
    return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
def grosso6(k,cam):
    banco_b(cam,False); morsa_b(-9.,1.065*k); O=tubo_ferro_b(); S=Matrix.Diagonal((k,k,k,1)); [setattr(o,'matrix_world',S@o.matrix_world) for o in O]; return O
def misura6(k,fine,cam):
    grosso6(k,cam); C=Calibro_b(); st={}; r=1.03*k; D=float(fine.replace(',','.'))/10
    def anim(f):
        t=sm(fra(f,8,36)); d=D+1.5*(1-t); C.apri(d); s=f'{d*10:.1f}'.replace('.',',') if t<1 else fine
        if st.get('s')!=s: st['s']=s; C.testo(s)
        C.posa(5*(1-sm(fra(f,0,8))),D/2,.32)
    return dict(n=46,anim=anim,camp=10,lastra=60,mobili=lambda f:C.oggetti+([C.C] if C.C else []),mar=.03)
C6_M=((3.6,5.5,26),(2.6,-1.6,0),50,9,(2.5,-1,.5))
@ripresa
def a06_trequarti():
    d=misura6(1.28,'26,4',((3.6,5.5,28),(3.0,-1.6,0),49,9,(2.5,-1,.5))); return dict(n=46,anim=d['anim'],camp=10,lastra=60,mobili=d['mobili'],mar=.03)
@ripresa
def a06_treottavi():
    d=misura6(.806,'16,6',C6_M); return dict(n=46,anim=d['anim'],camp=10,lastra=60,mobili=d['mobili'],mar=.03)
def dente6(x0,x1,r0,r1,p=.30,h=.11,su=1):
    n=int(round((x1-x0)/p)); L=[]
    for i in range(n): a=x0+i*p; ra=r0+(r1-r0)*(i/n); L+=[(a,ra),(a+p*.5,ra+su*h)]
    return L+[(x1,r1)]
@ripresa
def a06_cono():
    P,T=sez16(((0,0,17.5),(0,0,0),56,11,(0,0,0))); ma,fe,gu,vu=T('mas6',(.36,.39,.43)),T('ott1',(.80,.58,.20)),T('gua6',(.72,.07,.05)),T('vuo6',(.86,.85,.82)); A_=[]; B_=[]; y=1.62
    for s_ in (1,-1):
        polig(P,[(.0,y+s_*1.62),(5.6,y+s_*1.62),(5.6,y+s_*.62),(3.2,y+s_*.62)]+[(a,y+s_*(b)) for a,b in dente6(0,3.0,.80,.80)[::-1]],fe,0.,'femmina6'); A_.append(polig(P,[(-7,y+s_*.40),(-7,y+s_*.98),(-.1,y+s_*.98)]+[(a,y+s_*b) for a,b in dente6(0,2.7,.80,.56)]+[(2.7,y+s_*.40)],ma,-.006,'maschio6'))
        polig(P,[(.0,-y+s_*1.62),(5.6,-y+s_*1.62),(5.6,-y+s_*.40),(3.3,-y+s_*.40),(3.3,-y+s_*.80)]+[(a,-y+s_*(b)) for a,b in dente6(0,3.0,.80,.80)[::-1]],fe,0.,'femmina6'); B_.append(polig(P,[(-7,-y+s_*.40),(-7,-y+s_*.70),(-.1,-y+s_*.70)]+[(a,-y+s_*b) for a,b in dente6(0,2.7,.68,.68)]+[(2.7,-y+s_*.40)],ma,-.006,'maschio6'))
    G=[[polig(P,[(3.3-w,-y+s_*.42),(3.3,-y+s_*.42),(3.3,-y+s_*(.74+.10*(.40-w))),(3.3-w,-y+s_*(.74+.10*(.40-w)))],gu,-.01,'guarnizione6') for s_ in (1,-1)] for w in np.linspace(.62,.40,8)]; M=[(o,o.matrix_world.copy()) for o in A_+B_]; ro=T('str6',(.86,.16,.08)); ST=[polig(P,[(.02,y+s_*.80),(.75,y+s_*.76),(.75,y+s_*.90),(.02,y+s_*.92)],ro,-.012,'stretto6') for s_ in (1,-1)]
    def anim(f):
        t=fra(min(58,max(6,f)),6,58); a=-4.0*(1-min(1,t*1.12))+(0 if t<.893 else 0); b=-4.12*(1-t)+.22; 
        for i,(o,m0) in enumerate(M): o.matrix_world=Matrix.Translation(v3((a if i<2 else b-.02),0,0))@m0
        c=max(0,min(1,b/.20)); j=int(round(7*c)); [setattr(o,'hide_render',i!=j) for i,q in enumerate(G) for o in q]; [setattr(o,'hide_render',t<.85) for o in ST]
    return dict(n=70,anim=anim,camp=8,lastra=48,mobili=A_+B_+[o for q in G for o in q]+ST,mar=.03)
@ripresa
def a06_ff():
    banco_b(((4.6,9,38),(4.4,-.6,0),44,10,(4,.5,1)),True,-13.); tubo_ferro_b(); V=Valvola_b(); O=tubo_ferro_b(); R=Matrix.Rotation(math.pi,4,'Z'); B=[(o,R@o.matrix_world) for o in O]
    def anim(f):
        a=1-sm(fra(f,3,24)); g=fra(min(50,max(24,f)),24,50); x=1.76+9*a-1.2*g; V.posa(x,-720*(1-g),3.0*a,4*a) ; b=1-sm(fra(f,46,64)); h=fra(min(88,max(64,f)),64,88); xr=x+5.2+9*b+(-1.75+ (1-h)*1.2)+1.76; [setattr(o,'matrix_world',Matrix.Translation(v3(xr,2.0*b,3*b))@Matrix.Rotation(720*(1-h)*math.pi/180,4,'X')@m0) for o,m0 in B]
    return dict(n=94,anim=anim,camp=8,lastra=52,mobili=V.oggetti+O,mar=.03)
@ripresa
def a06_20x2(numeri=True):
    sala_sez(((0,-.45,16.5),(0,-.45,0),56,12,(0,-.45,0)),(.30,.36,.41)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; bi,al,ne=T('pe6',(.97,.97,.95)),T('al6',(.42,.44,.47)),T('ner6',(.02,.02,.03)); q=2.0; C=lambda r,n=96: [(r*q*math.cos(t),r*q*math.sin(t)) for t in np.linspace(0,2*math.pi,n,endpoint=False)]
    pe_,_=mat('pe_v6',c=(.90,.90,.88),r=.34,coat=.25,sss=.25); al_,_=mat('al_v6',c=(.74,.76,.79),m=1.,r=.26); gira_=Matrix.Rotation(math.pi/2,4,'X')
    for r0,r1,m_ in ((1.0,.905,pe_),(.905,.88,al_),(.88,.80,pe_)):
        t_=cil('tubo15',[(r0*q,-5.5),(r0*q,-.03 if r0==1.0 else 0.),(r0*q-(.03 if r0==1.0 else 0.),0.),(r1*q+(.03 if r1==.80 else 0.),0.),(r1*q,-.03 if r1==.80 else 0.),(r1*q,-5.5)],m_,128,False); t_.matrix_world=gira_; t_['nome']='tubo15'
    if not numeri: return dict(n=1,anim=lambda f:None,camp=18,lastra=88)
    def quota6(x0,x1,y,t,h=.42,su=.34,o_='numeri6'):
        polig(P,[(x0,y-.018),(x1,y-.018),(x1,y+.018),(x0,y+.018)],ne,-.02,o_); [polig(P,[(x,y),(x+s_*.20,y+.075),(x+s_*.20,y-.075)],ne,-.02,o_) for x,s_ in ((x0,1),(x1,-1))]; testo12(t,h*K,ne,Matrix.Translation(v3((x0+x1)/2,y+su,.06))@Matrix.Rotation(math.pi/2,4,'X'),o_)
    quota6(-2.0,2.0,-2.62,'20',su=-.36); [polig(P,[(x-.012,-2.72),(x+.012,-2.72),(x+.012,-.4),(x-.012,-.4)],ne,-.015,'numeri6') for x in (-2.0,2.0)]; quota6(-1.6,1.6,0,'16'); quota6(1.6,2.0,.95,'',su=0); testo12('2',.42*K,ne,Matrix.Translation(v3(2.5,.95,.06))@Matrix.Rotation(math.pi/2,4,'X'),'numeri6'); return dict(n=1,anim=lambda f:None,camp=18,lastra=88)
@ripresa
def a06_monete():
    banco_b(((.2,9.5,29),(.2,-6.6,2.4),48,11,(.2,-7.0,3)),False); ra,_=mat('mon_r',c=(.52,.24,.12),m=1.,r=.32); ar,_=mat('mon_a',c=(.60,.60,.58),m=1.,r=.28); orr,_=mat('mon_o',c=(.66,.52,.24),m=1.,r=.28); ne,_=mat('mon_n',c=(.20,.09,.045),m=.8,r=.5)
    for m,x,d,t,a,b in (('3/8',-6.8,1.625,'1',ra,ra),('1/2',0.,2.125,'5',ra,ra),('3/4',7.4,2.575,'2',orr,ar)):
        _,_,h=nipplo6(m,x,-.4); y=-9+2*h+.02; r=d/2; G=[cil('moneta6',[(.001,0),(r-.03,0),(r,.03),(r,.16),(r-.03,.19),(r-.10,.19),(r-.13,.165),(r*.74,.165)],b,72),cil('moneta6',[(r*.74,.165),(.001,.165)][::1],a,72),testo12(t,1.25*r*K,ne,Matrix.Translation((0,0,.0168)),'moneta6')]; g=gruppo_t(G,None); [o.__setitem__('nome','moneta6') for o in G]; g.matrix_world=Matrix.Translation(v3(x,y,-.4)); cartello6(x,6.0,[({'1':'1 cent','5':'5 cent','2':'2 euro'}[t],.95,.55),(m,.95,-.75)],4.8,3.2)
    return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def a06_tubo(): return R['a06_20x2'].__wrapped__(False) if hasattr(R['a06_20x2'],'__wrapped__') else a06_20x2(False)
