

XC=2.0; ZT_=.42; QM=.055; ZF=9.6; XK,XB,XW,XD,XS=-6.5,-8.5,-2.2,6.3,14.0
def m_c(nome,c,r=.7,**k): return mat('casa_'+nome,c=c,r=r,**k)[0]
def m_muro_c(nome,c):
    m,n=mat('casa_'+nome,c=c,r=.85); g=n('ShaderNodeNewGeometry'); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':14.0,'Detail':6.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.12,'Distance':.01}); n.su('Normal',b.outputs[0]); return m
def m_piastre_c(nome,c,f,lato=1.0):
    m,n=mat('casa_'+nome,c=c,r=.25,coat=.3); g=n('ShaderNodeNewGeometry'); x=n('ShaderNodeSeparateXYZ',{0:g.outputs['Position']}); s1=n('ShaderNodeMath',{0:x.outputs[1],1:x.outputs[2]},operation='ADD'); c_=n('ShaderNodeCombineXYZ',{0:x.outputs[0],1:s1.outputs[0]}); b=n('ShaderNodeTexBrick',{'Vector':c_.outputs[0],'Color1':(*c,1),'Color2':(c[0]*.93,c[1]*.95,c[2]*.95,1),'Mortar':(*f,1),'Scale':1.0,'Mortar Size':.006,'Mortar Smooth':.2,'Brick Width':lato*K,'Row Height':lato*K},offset=0.); n.su('Base Color',b.outputs[0]); h=n('ShaderNodeBump',{'Height':b.outputs[1],'Strength':-.4,'Distance':.008}); n.su('Normal',h.outputs[0]); return m
def m_tegole():
    m,n=mat('casa_tegole',c=(.42,.12,.055),r=.8); g=n('ShaderNodeNewGeometry'); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':5.0,'Detail':5.0}); q=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=q.color_ramp.elements; e[0].position=.35; e[0].color=(.26,.075,.035,1); e[1].position=.68; e[1].color=(.55,.19,.085,1); n.su('Base Color',q.outputs[0]); return m
def m_terra():
    m,n=mat('casa_terra',c=(.16,.09,.05),r=.95); g=n('ShaderNodeNewGeometry'); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':6.0,'Detail':8.0}); q=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=q.color_ramp.elements; e[0].position=.35; e[0].color=(.085,.045,.025,1); e[1].position=.68; e[1].color=(.24,.15,.09,1); n.su('Base Color',q.outputs[0]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.7,'Distance':.06}); n.su('Normal',b.outputs[0]); return m
def mini(nome,x,y,z,solo,q=QM,k=(1,1,1),x0=0.,z0=0.,nomi=None):
    Z=importa(nome,solo=solo,nomi=nomi); S=Matrix.Translation(v3(x,y,z))@Matrix.Diagonal((q*k[0],q*k[2],q*k[1],1))@Matrix.Translation(v3(-x0,0,-z0))
    for i,o in Z.P.items():
        if o.parent is None: o.matrix_basis=S@o.matrix_basis
    return Z
def scat(nome,x0,x1,y0,y1,z0,z1,m,sm_=.06): o=scatola(nome,v3((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),((x1-x0)*K,(z1-z0)*K,(y1-y0)*K),m,sm_*K); o['nome']=nome; return o
C_CASA=((8,16.0,90),(0,10.6,3),39.5,14,(0,10,5))
def casa(cam=C_CASA,arredo=True,luce=1.):
    luce_stanza('apartment',205,.50,[('chiave',(-6,-12,11),(0,-.5,1.),(5,5),900*luce,(1,.96,.90)),('riempi',(8,-10,6),(0,-.5,1.),(6,6),330*luce,(.92,.96,1)),('dietro',(3,6,9),(0,0,2),(5,3),260*luce,(1,.98,.95))]+[('lume',v3(x,y,5.6),v3(x,0,3.2),(w,.5),e*luce,(1,.90,.76)) for x,y,w,e in ((-7,10.4,1.6,13),(15.6,10.4,.9,9),(-2,22.4,1.4,13),(15.6,22.4,.9,8.5),(-18,22.4,.7,6),(0,-1.5,3.2,20))])
    ta,_=mat('casa_tavolo',c=(.30,.29,.28),r=.55); p=scatola('tavolo',v3(0,-14.6,0),(60,60,.4),ta,.0); p['nome']='tavolo'
    mu=m_muro_c('muro',(.80,.77,.70)); ta_=m_muro_c('taglio',(.33,.12,.075)); so=m_muro_c('solaio',(.42,.40,.37)); pc=m_piastre_c('pcuc',(.62,.52,.40),(.40,.36,.31),1.4); pb=m_piastre_c('pbag',(.70,.74,.74),(.45,.47,.47),1.0); rb=m_piastre_c('rbag',(.20,.42,.45),(.70,.72,.70),.8); lg=legno_c('legno_c',(.20,.105,.050),(.40,.235,.120),0,.40,.15); cem=m_muro_c('cem',(.40,.39,.37)); te=m_terra(); er=m_muro_c('erba',(.055,.13,.028))

    for x0,x1 in ((-36,-23.6),(23.6,36)): scat('terra',x0,x1,-14.4,-.5,-9,ZF,te,.0); scat('prato',x0,x1,-.5,-.05,-9,ZF,er,.1)
    scat('terra',-23.6,23.6,-14.4,-11.2,-9,ZF,te,.0); scat('prato',-23.6,23.6,-.5,-.05,-9,-1.1,er,.1)

    scat('muro',-23,23,-11.2,-.9,-1.1,0,cem); scat('muro',-23,23,0,11.0,-1.1,0,mu); scat('muro',-23,23,12,23.0,-1.1,0,mu)
    for s_ in (-1,1): a,b=(-23.6,-22.4) if s_<0 else (22.4,23.6); scat('muro',a,b,-11.2,24.2,-1.1,ZF-.4,mu,.03); scat('taglio',a,b,-11.2,24.2,ZF-.4,ZF,ta_,.0)
    for y0,y1,mm in ((-11.2,-10.6,cem),(-.9,0,so),(11.0,12,so),(23.0,24.0,so)): scat('solaio',-22.4,22.4,y0,y1,-1.1,ZF-.4,mm,.0); scat('taglio',-22.4,22.4,y0,y1,ZF-.4,ZF,ta_,.0)
    scat('pavimento',-22.4,22.4,0,.10,0,ZF-.4,pc,.0); scat('pavimento',-13.2,9.0,12,12.10,0,ZF-.4,pb,.0); scat('pavimento',-22.4,-13.2,12,12.12,0,ZF-.4,lg,.0); scat('pavimento',9.0,22.4,12,12.12,0,ZF-.4,lg,.0); scat('muro',-13.0,8.8,12.1,20.4,0,.14,rb,.0)
    for x,y0,y1,z1 in ((8.9,0,11.0,8.4),(-13.2,12.1,23.0,8.4),(9.0,12.1,23.0,8.4)): scat('muro',x-.25,x+.25,y0,y1,0,z1,mu,.03); scat('taglio',x-.25,x+.25,y0,y1,z1,z1+.3,ta_,.0)

    tg=m_tegole(); 
    for lato in (-1,1):
        n1,n2=150,40; V=[]
        for i in range(n1):
            x=-25.4+50.8*i/(n1-1)
            for j in range(n2): t=j/(n2-1); s_=abs((t*13)%1.0); V.append(v3(x,32.6-8.8*t+.34*abs(math.sin(x*2.1))+.22*(1-s_),4.2+lato*(6.8*t)))
        o=oggetto('tetto',V,[(i*n2+j,(i+1)*n2+j,(i+1)*n2+j+1,i*n2+j+1) if lato>0 else (i*n2+j+1,(i+1)*n2+j+1,(i+1)*n2+j,i*n2+j) for i in range(n1-1) for j in range(n2-1)],tg); o['nome']='tetto'
    TE=[o for o in bpy.data.objects if o.get('nome')=='tetto']; TE[1].hide_render=True

    Ay,Az,By,Bz=32.05,4.05,23.75,-2.45; L_=math.hypot(By-Ay,Bz-Az); dy,dz=(By-Ay)/L_,(Bz-Az)/L_; ny,nz=(-.62,.785) if dy<0 else (.62,-.785); tv=legno_c('tavolato4',(.24,.125,.055),(.42,.245,.115),0,.62,.10); tr=legno_c('trave4',(.17,.085,.036),(.30,.165,.075),1,3.,.02)
    def asse_t(x0,x1,s0,s1,h0,h1,m): V=[v3(x,Ay+dy*s+ny*h,Az+dz*s+nz*h) for x in (x0,x1) for s,h in ((s0,h0),(s1,h0),(s1,h1),(s0,h1))]; o=oggetto('tetto',V,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],m,False); o['nome']='tetto'; return o
    asse_t(-23.5,23.5,.0,L_,.20,.36,tv); [asse_t(x-.17,x+.17,.0,L_-.3,.36,.92,tr) for x in np.arange(-21.,21.1,3.5)]; asse_t(-23.4,23.4,.15,.75,.36,1.15,tr); asse_t(-23.4,23.4,5.0,5.45,.92,1.35,tr)
    for s_ in (-1,1): a,b=(-23.6,-22.4) if s_<0 else (22.4,23.6); V=[v3(x,y,z) for x in (a,b) for y,z in ((24.2,-1.1),(32.0,4.2),(24.2,ZF-.4))]; o=oggetto('muro',V,[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)],mu,False); o['nome']='muro'

    ve,n=mat('casa_vetro',c=(.55,.70,.80),r=.08); n.su('Emission Color',(.62,.78,.92,1)); n.su('Emission Strength',.55); bi=m_c('infisso',(.82,.80,.76),.4)
    for x,y,w,h in ((XK,6.6,3.6,3.4),(16.4,16.4,4.0,4.2)): scat('finestra',x-w/2,x+w/2,y,y+h,-.05,.08,ve,.0); [scat('finestra',x+a-.12,x+a+.12,y-.1,y+h+.1,0,.22,bi,.02) for a in (-w/2,0,w/2)]; [scat('finestra',x-w/2,x+w/2,y+b-.12,y+b+.12,0,.22,bi,.02) for b in (0,h)]
    if arredo: arreda()
    cam_cm(*cam)
def arreda():
    le=legno_c('legno_l',(.22,.12,.06),(.45,.28,.15),0,.42,.12); mini('D07',XK,0,0,('piano_c','lavello','mixc','sif_c','scar','arresto_c','arresto_f','flex_c','flex_f'),nomi={}); mk=m_c('mobile',(.70,.68,.62),.4); X=(XK-7.4,XK+7.4); [scat('mobile_c',x-.12,x+.12,.1,4.62,.2,3.2,mk,.03) for x in (X[0]+.12,XK-2.9,XK+2.9,X[1]-.12)]; scat('mobile_c',X[0]+.24,XK-3.0,.1,.8,.2,3.0,mk,.03); scat('mobile_c',XK+3.0,X[1]-.24,.1,.8,.2,3.0,mk,.03)
    mini('F02',XB,12.1,.14,('lavabo','piletta','sifone','mix','specchio','arresto_c','arresto_f','flex_c','flex_f')); mini('F02',XW,12.1,.14,('wc','arresto_wc','flex_wc'),x0=ZWC)
    bi=m_c('bianco',(.86,.86,.84),.22,coat=.4); gr=m_c('grigio',(.30,.31,.32),.3,m=.8); ve,_=mat('casa_oblo',c=(.05,.07,.09),r=.06,coat=.6)
    scat('piatto_doccia',4.0,8.6,12.1,12.45,.14,4.6,bi,.05); mini('E06',XD,12.1,.14,('misc','asta','doccetta','tubo_doccia','ecc_c','ecc_f','rosone_c','rosone_f','ghiera_c','ghiera_f'))
    mini('I01',XS,.1,0,('boiler','gruppo','flex_bf','flex_bc','staffa_b','arresto_c','arresto_f'))
    scat('lavatrice',17.4,20.7,.1,4.75,.5,3.6,bi,.10); o=cil('lavatrice',[(.001,0),(1.12,0),(1.30,.05),(1.30,.18),(1.04,.22),(1.0,.10),(.001,.08)],gr,40); o.matrix_world=Matrix.Translation(v3(19.05,2.2,3.6))@Matrix.Rotation(math.pi/2,4,'X'); o['nome']='lavatrice'; o=cil('lavatrice',[(.001,.0),(1.0,.02),(.8,.22),(.001,.32)],ve,40); o.matrix_world=Matrix.Translation(v3(19.05,2.2,3.66))@Matrix.Rotation(math.pi/2,4,'X'); o['nome']='lavatrice'; scat('lavatrice',17.7,20.4,4.0,4.5,3.55,3.68,gr,.03)
    te,_=mat('casa_coperta',c=(.10,.19,.32),r=.9); scat('letto',12.4,20.6,12.1,13.5,1.2,6.4,le,.1); scat('letto',12.6,18.4,13.4,14.5,1.3,6.3,te,.35); [scat('letto',18.5,20.4,14.2,15.0,a,a+2.1,bi,.30) for a in (1.5,3.9)]
    fr=m_c('frigo',(.60,.62,.64),.28,m=.6); scat('frigorifero',-22.2,-19.7,.1,9.0,.3,3.4,fr,.12); scat('frigorifero',-22.2,-19.7,5.62,5.70,.3,3.45,m_c('nero',(.03,.03,.03),.5),.0); [scat('frigorifero',-20.05,-19.9,y,y+1.5,3.4,3.62,gr,.03) for y in (3.8,6.0)]
ZWC=85.
class Percorso:
    def __init__(s,rami,c,r=.17,nome='fredda',n=14,smussa=.55,perle=None):
        m,_=mat('tubo_'+nome,c=c,r=.32,coat=.35); s.L=[]; s.nome=nome; s.r=r; s.t=[]
        for t0,t1,P in rami: C=[tuple(p) for p in curva([Vector(p) for p in P],.12,smussa)] if len(P)>2 else P; l=Linea(C,r=r*K,m=m,nome=nome,passo=.22,n=n); s.L.append(l); s.t.append((t0,t1))
        s.oggetti=[l.o for l in s.L]; s.p=[]; q,_=mat('perla_'+nome,c=perle or tuple(min(1,x*1.5+.45) for x in c),r=.25,coat=.3); s.mp=q
    def metti(s,k): [l.metti(fra(min(t1,max(t0,k)),t0,t1) if k>t0 else 0) for l,(t0,t1) in zip(s.L,s.t)]
    def perline(s,passo=2.6,r=None,verso=1):
        s.verso=verso; s.passo=passo; bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=14,v_segments=10,radius=1.); me=bpy.data.meshes.new('perla'); bm.to_mesh(me); bm.free(); me.materials.append(s.mp); [setattr(p,'use_smooth',True) for p in me.polygons]
        for l in s.L:
            le_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(l.C,axis=0),axis=1))]; Q=[]
            for i in range(int(le_[-1]/passo)+1): o=bpy.data.objects.new('perla',me); bpy.context.scene.collection.objects.link(o); o['nome']=s.nome; z=(r or s.r*1.45)*K; o.scale=(z,z,z); Q.append(o)
            s.p.append((l,le_,Q))
        s.oggetti+= [o for _,_,Q in s.p for o in Q]; return s
    def corri(s,d,k=1.):
        for (l,le_,Q),(t0,t1) in zip(s.p,s.t):
            for i,o in enumerate(Q):
                x=(i*s.passo+s.verso*d)%le_[-1]; j=min(len(le_)-2,int(np.searchsorted(le_,x))-1 if x>0 else 0); j=max(0,j); u=(x-le_[j])/max(1e-6,le_[j+1]-le_[j]); p=l.C[j]+(l.C[j+1]-l.C[j])*u; o.location=v3(*p); o.hide_render=not(k>=t1)
BLU_T,ROS_T,SCA_T=(.02,.13,.62),(.70,.035,.02),(.30,.17,.075)
YCT=-7.7; RF,RC=-17.2,-18.5
def fredda_c(): Y=-3.4; z=ZT_; w=ZT_+.16; return Percorso([(0,.34,[(-36,YCT,z),(-20.6,YCT,z),(RF+3.2,YCT,z),(RF+3.2,Y,z)]),(.34,.62,[(RF+3.2,Y,z),(RF,Y,z),(RF,18.9,z)]),(.34,.72,[(RF+3.2,Y,z),(XS+.88,Y,z),(XS+.88,3.7,z)]),(.44,.60,[(RF,2.86,z),(XK+.41,2.86,z)]),(.60,.72,[(RF,14.1,z),(XB+.41,14.1,w),(XB+.41,15.0,w)]),(.70,.86,[(XB+.41,14.1,w),(XW-1.49,14.1,w),(XW-1.49,16.0,w)]),(.66,.96,[(RF,18.9,z),(XD+.41,18.9,w),(XD+.41,18.3,w)]),(.72,.90,[(XS+.88,1.6,z),(17.0,1.6,z),(17.0,3.0,z)])],BLU_T,nome='fredda')
def calda_c(): Y=-4.9; z=ZT_; w=ZT_+.16; return Percorso([(0,.42,[(XS-.88,3.7,z),(XS-.88,Y,z),(RC,Y,z)]),(.42,.72,[(RC,Y,z),(RC,Y+.6,z),(RC,20.0,z)]),(.52,.68,[(RC,3.7,z),(XK-.41,3.7,z),(XK-.41,3.0,z)]),(.66,.84,[(RC,15.1,z),(XB-.41,15.1,w)]),(.74,1.0,[(RC,20.0,z),(XD-.41,20.0,w),(XD-.41,18.3,w)])],ROS_T,nome='calda')
ZS=.95
def scarichi_c(): return Percorso([(0,.26,[(XB,15.0,ZS-.3),(XB,13.3,ZS-.3),(XC-.2,12.85,ZS)]),(.10,.26,[(XW,12.9,ZS+.8),(XW+1.0,12.66,ZS+.2),(XC-.1,12.52,ZS)]),(.12,.26,[(XD,12.3,ZS+1.2),(XD,11.6,ZS+.6),(XC+.2,11.4,ZS)]),(.26,.62,[(XC,12.6,ZS),(XC,-9.3,ZS)]),(.38,.56,[(XK,2.5,ZS-.3),(XK,1.7,ZS-.3),(XC-.2,1.1,ZS)]),(.40,.56,[(17.1,2.4,ZS),(17.1,1.0,ZS),(XC+.2,.55,ZS)]),(.62,.92,[(XC,-9.2,ZS),(XC+1.4,-9.8,ZS),(36,-11.4,ZS)]),(.26,.40,[(XC,12.6,ZS),(XC,34.0,ZS)])],SCA_T,r=.27,nome='scarico',smussa=.8)
def cantina_c(q=.155):
    Z=mini('L01',-19.6,YCT-96*q,ZT_+.5,('contatore','rotellina','valvola_generale','comando_generale'),q=q,x0=-9.0,z0=-11.0); return Z
