
_ev=__import__('os').environ.get; _bagno8_prima=bagno8
C8_TUTTO=eval(_ev('CAM8','((-70,66,122),(1.5,31.8,-8),56,13,(0,28,0))')); C8_ALTO=eval(_ev('CAM8B','((-84,98,158),(1.0,44.6,-8),55.5,13,(0,30,0))')); C8_V=eval(_ev('CAM8V','((-33,85,57),(4.6,68.6,-2),64,11,(4,66,0))')); C8_M=eval(_ev('CAM8M','((-62,80,112),(1.5,47.5,-6),58,13,(0,46,0))'))
YN0,YN1=60.6,75.4; YV=64.6
def colonna8(cam,valvola=False,taglio_valv=False,muro=True):
    from types import SimpleNamespace; S=SimpleNamespace(); luce_tagliato(); cam_cm(*cam); P=S.P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); a,b=pvc_grigio(); bi=mat('pp_bi',c=(.80,.80,.78),r=.32,coat=.2)[0]; bt=tinta_taglio('pp_bi_t',(.80,.80,.77)); cr,_=mat('cromo_2',c=(.66,.66,.65),m=.55,r=.42)
    pv,_=mat('pvc_ar',c=(.72,.26,.07),r=.38); pt=tinta_taglio('pvc_ar_t',(.92,.40,.12))
    S.c=Canale(P,LU,220,ang=[(0,0,0),(.92,0,0),(1,0,1)]); S.col=Canale(P,[(XC,92,5.0,5.0),(XC,-40,5.0,5.0)],60); xm=S.c.dove(3.2,30.7)
    S.c.pezzo(bi,bt,.22,0,xm,'sifone.corpo',fuori_m=bi); xb_=S.c.dove(17.0,30.2); S.c.pezzo(a,b,.22,S.c.dove(5.6,30.6),xb_,'scarico_lavabo',fuori_m=a); S.c.pezzo(pv,pt,.30,xb_-.004,1.,'colonna',fuori_m=pv); S.col.pezzo(pv,pt,.32,nome='colonna',lati=(0,0),fuori_m=pv); [polig(P,Q,pt,-.01,'colonna') for Q in ([(XC+5,-40),(XC+5.32,-40),(XC+5.32,92),(XC+5,92)],[(XC-5.32,-40),(XC-5,-40),(XC-5,21.9),(XC-5.32,21.9)],[(XC-5.32,28.9),(XC-5,28.9),(XC-5,92),(XC-5.32,92)])]
    if muro: muro_vero(-36,88,-62,(30.72,3.5),(YN0,YN1,11.3,-7.8) if valvola else None,(7.0,33.2,YN0+.4,2.9) if valvola else None); cavedio(12.1,42.,-40,92,-26.); piastrelle_fondo(-96,0,-36,88,-62.)
    bicchiere_muro(P,30.75); rosone_t(P,-.05,30.86); ghiera_t(P,-26,31.6,0,'sifone.ghiera_alta'); ghiera_t(P,-18.0,26.4,0); ghiera_t(P,-10.8,31.02,-90)
    anello_x(P,16.6,30.25,[(2.04,-2.6),(2.95,-2.6),(3.1,-2.3),(3.1,-1.5),(2.9,-1.2),(2.9,1.0),(2.3,1.9),(2.04,1.9)],pv,'colonna',pt); anello_x(P,16.6,30.25,[(2.03,-2.2),(2.5,-2.2),(2.5,-1.5),(2.03,-1.5)],mat('gom_b',c=(.022,.022,.024),r=.5)[0],'colonna'); colonna_vera(P,XC,None,giunti=((40.,46.),(-6.,0.)))
    S.val=None
    if valvola: S.sal=Canale(P,[(7.0,30.9,1.8,1.8),(7.0,YV,1.8,1.8)],30); S.sal.pezzo(a,b,.22,.055,1,'scarico_lavabo',fuori_m=a); S.sale=[o for o in bpy.data.objects if o.get('nome')=='scarico_lavabo'][-1]; giro(P,[(2.04,2.0),(2.75,2.0),(2.9,2.3),(2.9,5.2),(2.6,5.5),(2.04,5.5)],7.0,30.7,0,a,b,'scarico_lavabo',56)
    lavabo_tagliato(); rubinetto_intero(); giro(P,[(1.8,.3),(3.0,.32),(3.05,.12),(2.1,.0),(2.1,-9.6),(1.8,-9.6)],-26,40.6,0,mat('cro_pil',c=(.80,.81,.82),m=1.,r=.12)[0],tinta_taglio('tg_ott',(.80,.58,.20)),'piletta',64); giro(P,[(2.1,-2.0),(3.3,-2.0),(3.3,-3.2),(2.1,-3.2)],-26,40.6,0,mat('ott_p',c=(.70,.50,.18),m=1.,r=.3)[0],tinta_taglio('tg_ott',(.80,.58,.20)),'piletta.sotto',6); giro(P,[(2.12,-1.55),(3.4,-1.55),(3.4,-1.98),(2.12,-1.98)],-26,40.6,0,mat('gom_b',c=(.022,.022,.024),r=.5)[0],tinta_taglio('tg_gom8',(.05,.05,.052)),'piletta.sotto',48)
    S.F=Faccia(P,-30,-9,17,36,.04,acqua_tagliata_l('acqua_vista8',1.5,(.10,.34,.46),(.52,.74,.82))); S.z=S.F.zona(S.c.quadri(0,S.c.dove(-12,31.0))); S.pe=[None,None]; S.mp=acqua_tagliata_l('acqua_pelo8',1.0,(.10,.34,.46),(.52,.74,.82)); S.xb=S.c.dove(-22,20.0); livelli8(S,28.9,28.9)
    print('DOVE8',dict(sif_a=dove_s(-26,34,0),sif_b=dove_s(-26,24,0),bordo=dove_s(-5.6,51,0),colonna=dove_s(XC,34,0),colonna_su=dove_s(XC,58,0),valvola=dove_s(7,66,0),grig=dove_s(-.6,68,-3),bagno=dove_s(-46,64,-40),muro=dove_s(6,50,0),cavedio=dove_s(18,60,-10),deriv=dove_s(7,33.5,0),tubo=dove_s(3,30.7,0),sif=dove_s(-22,20.5,0))); return S
def griglia8(S,dy=0.):
    gr=mat('griglia8v',c=(.84,.84,.82),r=.32,coat=.2)[0]; y0,y1=YN0-1.0,YN1+1.0; L=[]
    for q in ((-.75,-.02,y0,y0+1.5,-8.5,.0),(-.75,-.02,y1-1.5,y1,-8.5,.0),(-.78,-.04,y0+1.4,y1-1.4,-8.5,-7.2)): L.append(bl('griglia8',*q,gr,.08))
    n=int((y1-y0-3.2)/1.15)
    for k in range(n): o=scatola('griglia8',v3(-.38,y0+2.1+k*1.15,-3.6),(.80*K,7.2*K,.16*K),gr,.003,rot=(0,math.radians(-36),0)); o['nome']='griglia8'; L.append(o)
    return L
ARIA8=[(-16,81,2.5),(-6,78,2.0),(-1.5,74,1.2),(1.2,69,.8),(3.1,63.9,.45),(4.4,64.7,.28),(4.5,66.7,.24),(5.0,67.62,.18),(5.9,67.6,.22),(6.8,66.2,.45),(7,62,.9),(7,54,1.1),(7,38,1.1),(8.5,31.4,1.1),(12,30.5,1.1),(18,30.2,1.1),(26,25,1.8),(30,14,3.0),(30,0,3.5),(30,-12,3.5)]
# ---------- 26/12 ore 7:40: LA VALVOLA VERA ----------


FETTA8=(math.radians(-42),math.radians(188))
def spicchio8(nome,P,m,mt,c,da=0.,a=2*math.pi,n=96):
    o=torn_s(nome,P,m,c,da,a,n if a-da>6 else int(n*(a-da)/6.28)+2)
    if a-da<6:
        o.data.materials.append(mt)
        for p in o.data.polygons:
            if len(p.vertices)>4: p.material_index=1; p.use_smooth=False
    return o
class ValvolaV:
    def __init__(s,x,y,z=0.,fetta=None,gomma_giu=True):
        da,a=fetta or (0.,2*math.pi); c=(x,y,z); bi=mat('valv8b',c=(.80,.80,.785),r=.33,coat=.2)[0]; bt=mat('valv8t',c=(.36,.42,.47),r=.6)[0]; go=mat('valv8g',c=(.020,.020,.022),r=.46)[0]; gt=mat('valv8gt',c=(.055,.055,.058),r=.7)[0]; gd=mat('valv8d',c=(.50,.53,.55),r=.4)[0]; q=lambda n,P,m,mt_: spicchio8(n,P,m,mt_,c,da,a); dentro=lambda g: fetta is None or da<=g<=a or da<=g-2*math.pi<=a
        s.corpo=[q('valvola',[(2.06,-3.6),(2.50,-3.6),(2.50,.28),(1.92,.62),(1.92,2.42),(1.85,2.58),(1.70,2.58),(1.62,2.44),(1.62,.05),(2.06,.05),(2.06,-2.15),(2.33,-2.15),(2.33,-3.05),(2.06,-3.05)],bi,bt),q('valvola',[(3.12,.50),(3.42,.50),(3.42,2.42),(3.35,2.58),(3.20,2.58),(3.12,2.44)],bi,bt)]
        def barra(r0,r1,y0,y1,sp,g,m): o=scatola('valvola',v3(0,0,0),((r1-r0)*K,sp*K,(y1-y0)*K),m,.02*K); o.matrix_world=Matrix.Translation(v3(x,y+(y0+y1)/2,z))@Matrix.Rotation(g,4,'Z')@Matrix.Translation(((r0+r1)/2*K,0,0)); o['nome']='valvola'; return o
        for k in range(8):
            g=math.radians(22.5+45*k)
            if dentro(g): s.corpo.append(barra(1.88,3.16,.70,1.95,.17,g,bi))
        re=mat('valv8r',c=(.60,.61,.61),r=.45)[0]
        for r in (2.18,2.44,2.70,2.94): s.corpo.append(q('valvola',[(r-.022,.60),(r+.022,.60),(r+.022,.65),(r-.022,.65),(r-.022,.62)],re,re))
        for k in range(60):
            g=math.radians(6*k)
            if dentro(g): s.corpo.append(barra(1.9,3.14,.60,.65,.045,g,re))
        s.tenuta=[q('gomma_valvola',[(1.99,-2.70),(2.06,-3.02),(2.31,-3.02),(2.31,-2.18),(2.15,-2.18),(2.12,-2.56)],go,gt)] if gomma_giu else []
        s.m=[q('membrana',[(1.47,2.585),(3.57,2.585),(3.63,2.64),(3.63,2.80),(3.57,2.86),(1.47,2.86),(1.41,2.80),(1.41,2.64)],go,gt),q('membrana',[(1.62,2.862),(3.42,2.862),(3.42,2.98),(3.36,3.02),(1.68,3.02),(1.62,2.98)],gd,mat('valv8dt',c=(.62,.65,.67),r=.6)[0])]
        s.cop=[q('coperchio_valvola',[(3.44,1.35),(4.02,1.35),(4.02,3.95),(3.93,4.42),(3.62,4.82),(3.10,5.04),(0,5.20),(0,4.98),(3.04,4.83),(3.45,4.66),(3.71,4.34),(3.80,3.93),(3.80,2.0),(3.44,1.95)],bi,bt)]
        for k in range(4):
            g=math.radians(20+90*k)
            if dentro(g): o=barra(.35,1.30,2.0,4.98,.13,g,bi); o['nome']='coperchio_valvola'; s.cop.append(o)
        bpy.context.view_layer.update(); s.M0={o.name:o.matrix_world.copy() for o in s.tutti}
    @property
    def tutti(s): return s.corpo+s.tenuta+s.m+s.cop
    def apri(s,a,du=0.,dv=0.,esploso=None):
        e=esploso or {}
        for L,n_ in ((s.corpo,'corpo'),(s.tenuta,'tenuta'),(s.m,'gomma'),(s.cop,'coperchio')):
            d=Matrix.Translation(v3(du,dv+e.get(n_,0.)+(.88*a if n_=='gomma' else 0.),0)); [setattr(o,'matrix_world',d@s.M0[o.name]) for o in L]
@ripresa
def e08_valvola():
    S=colonna8(C8_ALTO,True); w=AcquaT('e08_col',Faccia(S.P,23,37,-14,96,.06)); n=math.ceil(G8/PASSO); Vv=ValvolaV(7,YV,0,FETTA8); griglia8(S); O=Odore(S.P,ARIA8,90,r=(.35,.80),seme=6,**AZZ)
    def anim(f): w.posa(min(round(f/PASSO),n-1)); a=sm(fra(f,20,28))*(1-sm(fra(f,76,88))); Vv.apri(a*(1+.03*math.sin(f*.30))); O.posa(f,70,1.,a); q=.12*math.sin(f*.9)*a; livelli8(S,28.9-q,28.9+q)
    return dict(n=G8,anim=anim,camp=8,lastra=36,mobili=lambda f:[w.F.o,w.w.o,S.F.o]+S.pe+O.oggetti+Vv.tutti,bordo=(.0,.98,.0,1),mar=.02)
C8_D=eval(_ev('CAM8D','((-19,80,47),(5.6,66.6,0),62,11,(6,67,2))'))
@ripresa
def e08_dentro():
    S=colonna8(C8_D,True); griglia8(S); Vv=ValvolaV(7,YV,0,FETTA8); print('DOVE8D',dove_s(-.75,YN1+1.,0),dove_s(-.75,YN0-1.,0)); D=Odore(S.P,[(7,44,1.1),(7,56,1.1),(7,YV+1.2,.9),(7,YV+3.7,.8),(6.0,YV+4.3,.5),(4.4,YV+3.9,.3)],40,r=(.18,.36),seme=2); O=Odore(S.P,ARIA8[:12],130,r=(.13,.28),seme=6,**AZZ)
    def anim(f): a=sm(fra(f,34,42)); Vv.apri(a*(1+.03*math.sin(f*.30))); D.posa(f,110,1.,1-sm(fra(f,30,40))); O.posa(f,60,1.,a)
    return dict(n=84,anim=anim,camp=8,lastra=40,mobili=lambda f: D.oggetti+O.oggetti+Vv.m,mar=.02)
@ripresa
def e08_esploso():
    luce_stanza('apartment',330,.62,[('finestra',(-5,-9,8),(0,0,0),(5,5),760,(1,.985,.95)),('riempi',(7,-8,3),(0,0,0),(5,5),400,(.95,.975,1)),('dietro',(1,7,6),(0,0,0),(5,3),420,(1,1,1))]); bl('fondo8',-190,190,-10.2,-9.2,-190,80,m_spac('tavolo8',(.30,.32,.335),(.34,.36,.375),.75,.5,.1,.01),0)
    Vv=ValvolaV(0,0); gr=mat('pp_gr8',c=(.42,.44,.46),r=.36)[0]; T=torn_s('scarico_lavabo',[(1.8,-9.2),(2.0,-9.2),(2.0,-.03),(1.96,0),(1.84,0),(1.8,-.03)],gr); cam_cm(*eval(_ev('CAM8E','((27,47,77),(0,3.7,0),61,16,(0,3,3))')))
    def anim(f): k=sm(fra(f,4,58)); Vv.apri(0,0,4.6*k,dict(coperchio=7.6*k,gomma=3.9*k,tenuta=-3.3*k))
    return dict(n=68,anim=anim,camp=10,lastra=60,mobili=Vv.tutti,fuori_no=('valvola','membrana','coperchio_valvola','gomma_valvola'),mar=.03)
@ripresa
def e08_monta():
    S=colonna8(C8_M,True); Vv=ValvolaV(7,YV); L=griglia8(S); sal=S.sale; bpy.context.view_layer.update(); M0=sal.matrix_world.copy(); G0=[o.matrix_world.copy() for o in L]; up=S.P.asse(S.P.v); du=S.P.asse(S.P.u)
    def anim(f):
        a=1-sm(fra(f,3,26)); b=1-sm(fra(f,30,54)); c=1-sm(fra(f,60,82)); sal.matrix_world=Matrix.Translation(up*3.2*a)@M0; Vv.apri(0,0,14*b); [setattr(o,'matrix_world',Matrix.Translation(-du*3.6*c)@M) for o,M in zip(L,G0)]; [setattr(o,'hide_render',bool(f<58)) for o in L]; [setattr(o,'hide_render',bool(f<28)) for o in Vv.tutti]
    return dict(n=88,anim=anim,camp=8,lastra=40,mobili=lambda f:[sal]+L+Vv.tutti,mar=.03)
def bagno8(cam):
    Z=_bagno8_prima(cam); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.get('nome')=='griglia8']; gr=mat('griglia_v8',c=(.84,.84,.82),r=.32,coat=.2)[0]; X,Y=0.,32.2+(YN0+YN1)/2; L=[scatola('grv',v3(X+dx,Y+dy,.45),(w*K,.9*K,h*K),gr,.008) for dx,dy,w,h in ((0,7.65,17.,1.5),(0,-7.65,17.,1.5),(7.75,0,1.5,13.8),(-7.75,0,1.5,13.8))]+[scatola('grv',v3(X,Y-6.3+1.15*k,.42),(14.2*K,.80*K,.16*K),gr,.003,rot=(math.radians(-38),0,0)) for k in range(12)]; L.append(scatola('grb',v3(X,Y,.06),(14.4*K,.05*K,14.4*K),mat('buio8',c=(.012,.012,.012),r=.9)[0]))
    for o in L: o['nome']='griglia8'
    return Z
@ripresa
def e08_bagno(): bagno8(((104,98,112),(0,77,10),41,10,(0,70,18))); return dict(n=1,anim=lambda f:None,camp=10,lastra=44)
@ripresa
def e08_griglia(): bagno8(((38,112,54),(-1,97.5,2),50,9,(0,99,0))); return dict(n=1,anim=lambda f:None,camp=10,lastra=44)
@ripresa
def e08_tetto():
    luce_stanza('apartment',330,1.0,[('sole',(-10,-14,20),(0,0,2),(3,3),5200,(1,.95,.86)),('cielo',(8,-8,18),(0,0,2),(12,12),1500,(.86,.93,1))]); ci,_=mat('cielo8',c=(.42,.62,.86),r=1.); nm(scatola('cielo',(0,26,6),(120,.3,80),ci),'cielo'); co,n=mat('coppo8',c=(.44,.17,.09),r=.8); tc=n('ShaderNodeTexCoord'); no=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':3.0,'Detail':6.0}); oi=n('ShaderNodeObjectInfo'); cr=n('ShaderNodeValToRGB',{0:no.outputs[0]}); cr.color_ramp.elements[0].color=(.30,.12,.065,1); cr.color_ramp.elements[1].color=(.54,.26,.145,1); cr.color_ramp.elements[0].position=.32; cr.color_ramp.elements[1].position=.72; q=n('ShaderNodeMapRange',{'Value':oi.outputs['Random'],'To Min':.72,'To Max':1.16}); h=n('ShaderNodeHueSaturation',{'Color':cr.outputs[0],'Value':1.}); n.t.links.new(q.outputs[0],h.inputs['Value']); n.su('Base Color',h.outputs[0]); b=n('ShaderNodeBump',{'Height':no.outputs[0],'Strength':.35,'Distance':.03}); n.su('Normal',b.outputs[0])
    A=math.radians(20); k=16; Lc=4.2; th=np.linspace(-1.25,1.25,k); rg=np.random.default_rng(11)
    def coppo(x,j,su):
        V=[]
        for a,r0 in ((0,.92),(Lc,.78)): V+=[(r0*math.sin(t),a,r0*math.cos(t)*(1 if su else -1)) for t in th]
        F=[(i,i+1,k+i+1,k+i) for i in range(k-1)]; o=oggetto('coppo',V,F,co); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.10; o['nome']='tetto'; y=-8+j*3.3+rg.uniform(-.05,.05); o.location=(x+rg.uniform(-.03,.03),y*math.cos(A),y*math.sin(A)+(.42 if su else .95)); o.rotation_euler=(A,rg.uniform(-.02,.02),rg.uniform(-.012,.012)); return o
    for j in range(8):
        for i in range(-9,10): coppo(i*1.7,j,True); coppo(i*1.7+.85,j,False)
    bpy.context.view_layer.update(); D=bpy.context.evaluated_depsgraph_get(); S_=bpy.context.scene; hit=lambda x,y: (lambda r: r[1].z if r[0] else 0.)(S_.ray_cast(D,(x,y,30.),(0,0,-1)))
    N1=57; H=np.array([[hit(x,y) for x in np.linspace(-2.3,2.3,N1)] for y in np.linspace(-2.5,2.1,N1)],np.float32); H2=cv2.dilate(H,np.ones((3,3),np.uint8)); H2=np.maximum(H,cv2.GaussianBlur(H2,(0,0),2.0))+.05; X_=np.linspace(-2.3,2.3,N1); Y_=np.linspace(-2.5,2.1,N1); R_=np.hypot(*np.meshgrid(X_,Y_)); sale=np.clip((1.15-R_)/.5,0,1); H2=H2+sale**2*.42; no_=rg.normal(0,1,(9,9)).astype(np.float32); H2+=cv2.resize(no_,(N1,N1),interpolation=cv2.INTER_CUBIC)*.018
    pi,np_=mat('piombo8',c=(.23,.24,.26),r=.60,m=.6); g=np_('ShaderNodeTexNoise',{'Vector':np_('ShaderNodeTexCoord').outputs['Object'],'Scale':5.,'Detail':5.}); q=np_('ShaderNodeBump',{'Height':g.outputs[0],'Strength':.25,'Distance':.03}); np_.su('Normal',q.outputs[0])
    V=[(float(x),float(y),float(H2[j,i])) for j,y in enumerate(Y_) for i,x in enumerate(X_)]; F=[(j*N1+i,j*N1+i+1,(j+1)*N1+i+1,(j+1)*N1+i) for j in range(N1-1) for i in range(N1-1) if R_[j,i]>.50]; o=oggetto('conversa8',V,F,pi); o['nome']='conversa8'; s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.05; zc=float(np.median(H2[(R_<.72)&(R_>.5)]))
    pv,_=mat('pvc_g8',c=(.30,.31,.32),r=.42); V,F=tornio([(.52,-3),(.52,3.6),(.49,3.63),(.46,3.6),(.46,-3)],64); t=oggetto('sfiato',V,F,pv); t.location=(0,0,.4); t['nome']='sfiato'; V,F=tornio([(.53,zc-.35),(.66,zc-.30),(.585,zc+.10),(.575,zc+.62),(.53,zc+.62)],56); c=oggetto('conversa8',V,F,pi); c['nome']='conversa8'
    ac=mat('fascetta8',c=(.62,.63,.65),m=1.,r=.25)[0]; V,F=tornio([(.575,zc+.38),(.60,zc+.38),(.60,zc+.52),(.575,zc+.52)],56); c=oggetto('fascetta8',V,F,ac); c['nome']='conversa8'; q=scatola('fascetta8',(.05,-.64,zc+.45),(.22,.10,.13),ac,.02); q['nome']='conversa8'
    ra,_=mat('rami8',c=(.20,.13,.07),r=.9); fo,_=mat('foglie8',c=(.28,.20,.07),r=.8); P=Piano((0,40.5,0),(1,0,0),(0,1,0),(0,0,-1)); rg=np.random.default_rng(5); capelli_(P,(0,1.2,0),(5.4,1.9,5.4),70,3,'nido',.028,ra); capelli_(P,(0,.2,0),(4.2,1.4,4.2),40,8,'nido',.02,fo)
    for i in range(16): a=rg.uniform(0,6.28); r=rg.uniform(1,5); o=oggetto('foglia',[(-.12,0,0),(0,.05,.02),(.13,0,0),(0,-.05,.02)],[(0,1,2,3)],fo); o.location=P(r*math.cos(a),2.6+rg.uniform(-.8,.6),r*math.sin(a)); o.rotation_euler=(rg.uniform(-.6,.6),rg.uniform(-.6,.6),a); o.scale=(2.6,2.6,2.6); o['nome']='nido'
    cam_cm((42,96,124),(0,30,0),46,9,(0,34,0)); return dict(n=1,anim=lambda f:None,camp=14,lastra=60)
