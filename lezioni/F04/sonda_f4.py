# LA SONDA NEL WATER con le mani nuove e un corpo solo (mani/mh/gesti_s4.py), dagli occhi di chi lavora, tutta di seguito. 24 fotogrammi al secondo.
# CHE=S SOLI=0,40,90 NOME=… CAMPI=30 RIS=1280x720 VERO=1 CONSEGNATA=1 python3 giri.py E13 esegui /home/claude/corso/lezioni/F04/sonda_f4.py
os.environ['CHE']='S'
exec(compile(open('/home/claude/corso/lezioni/E13/mh13.py').read(),'mh13.py','exec'),_U4)
_t=open('/home/claude/corso/lezioni/F04/ventosa_f4.py').read(); _i=_t.index("_VF='''")+7; _j=_t.index("'''\nexec",_i); _VF=eval("'''"+_t[_i:_j]+"'''"); _VF=_VF[:_VF.index('def ventosa_f4():')]
_VS='''
import gesti_s4 as GS4; CAM_S=[(0.,((-25.,146.,106.),(3.,62.,43.),27.,(0,80,48))),(10.8,((-25.,146.,106.),(3.,62.,43.),27.,(0,80,48))),(13.2,((-30.,176.,128.),(-3.,66.,44.),27.,(0,80,48))),(14.2,((-30.,176.,128.),(-3.,66.,44.),27.,(0,70,48))),(16.2,((-36.,178.,136.),(-27.,52.,54.),27.,(-34,50,62)))]; CAM_S=eval(os.environ.get('CAMS')) if os.environ.get('CAMS') else CAM_S
_Kb=np.array([[1.,0,0],[0,0,-1],[0,1,0]])
def m4(R_,p): M=np.eye(4); M[:3,:3]=_Kb@R_@_Kb.T; M[:3,3]=_Kb@np.asarray(p,float)*.1; return Matrix(M.tolist())      # da centimetri (x destra, y alto, z avanti) a Blender
def sonda_f4():
    D=_lezF04(); Z,S=D['bagno_f04']('intero',CAMF); T=GS4.TS; w=PeloWC(S,Z,D['grigia']('acqua_f4',.46),GS4.LIVS); TL=TeloF(); SE=SecchioF(); WS=AcquaQ('f04_broq',D['grigia']('acqua_sf4',.40)); NB=int(GA.TA['fine']*24)+2-int((GA.TA['b0']+3.25)*24)
    ac,_=mat('guaina_gf4',c=(.62,.63,.64),m=1.,r=.20); ro,_=mat('guaina_rf4',c=(.70,.085,.045),r=.38); ne,_=mat('impu_f4',c=(.030,.030,.033),r=.52); gi,_=mat('pomolo_f4',c=(.80,.40,.03),r=.40,coat=.2); v_=lambda P: [v3(*q) for q in P]
    TB=GS4.TUBO; o1=tubo(v_(TB),.085,28,ac,'sonda'); o2=tubo(v_(TB[9:]),.125,28,ro,'guaina2'); d=GS4.DS; o3=tubo(v_([GS4.CIMA-d*11.2,GS4.CIMA-d*10.8,GS4.CIMA+d*2.1,GS4.CIMA+d*2.5]),.168,40,ne,'impugnatura4'); AT=[o1,o2,o3]
    for j in range(7): c_=GS4.CIMA-d*(9.4-j*1.62); AT.append(tubo(v_([c_-d*.22,c_+d*.22]),.176,40,ne,f'riga4_{j}'))
    for o in AT: o['nome']={'guaina2':'guaina2','sonda':'sonda'}.get(o.name.split('.')[0],'impugnatura4')
    R_=GS4.RAG*.1; MA=[tubo([Vector((0,0,-2.6)),Vector((0,0,.02))],.052,18,ac,'asta4'),tubo(curva([Vector((0,0,-.05)),Vector((0,0,.55)),Vector((R_,0,.55)),Vector((R_,0,1.3))],.03,.22),.058,18,ac,'manovella4'),tubo([Vector((R_,0,.70)),Vector((R_,0,.74)),Vector((R_,0,1.46)),Vector((R_,0,1.50))],.148,36,gi,'manovella4')]; [o.__setitem__('nome','asta4' if j==0 else 'manovella4') for j,o in enumerate(MA)]
    C,L=D['macchinina'](); GIO=[C]+L; M=Molla4(24.) if 'Molla4' in globals() else None
    PO=np.load(POSEF); NT=len(PO['t']); H=[ManoPezzo('right'),ManoPezzo('left')]; ST=[TrattiF('right'),TrattiF('left')]; st=dict(k=-1); LI={}; rg=np.random.default_rng(9)
    ml,_=mat('molla_f4',c=(.55,.55,.56),m=1.,r=.30); cu=bpy.data.curves.new('molla_f4','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.013; cu.bevel_resolution=2; mo=bpy.data.objects.new('molla_f4',cu); bpy.context.scene.collection.objects.link(mo); cu.materials.append(ml); mo['nome']='molla_sonda'
    def molla(P):                                          # una molla vera: un filo che gira stretto attorno alla strada P (punti in cm)
        P=np.asarray(P,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; n=int(s[-1]/.27*12)+12; q=np.linspace(0,s[-1],n); X=np.stack([np.interp(q,s,P[:,j]) for j in range(3)],1); t_=np.gradient(X,axis=0); t_/=np.linalg.norm(t_,axis=1)[:,None]+1e-9; a=np.cross(t_,np.array([1.,.01,.02])); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(t_,a); th=q/.27*2*math.pi; X=X+.30*(a*np.cos(th)[:,None]+b*np.sin(th)[:,None]); cu.splines.clear(); sp=cu.splines.new('POLY'); sp.points.add(n-1); sp.points.foreach_set('co',np.c_[X[:,0],-X[:,2],X[:,1],np.ones(n)*10.].ravel()*.1)
    def livello(t): x=min(1.,max(0.,(t-T['tira']-.35)/3.0)); return GS4.LIVS-(GS4.LIVS-GF.LIVG)*(x*x*(3-2*x)*.45+.55*(1-(1-x)**1.6))
    def gorgo(t): u=t-T['tira']-.35; return s5_(u/.7)*(1-s5_((u-2.2)/.75))
    def punta(t): R,p=GS4.M_s(t); return R@TB[-1]+p,nz_(R@(TB[-1]-TB[-2])),R,p
    nz_=lambda v: v/np.linalg.norm(v)
    def appesa(t):                                         # la molla che pende dalla punta, con il giocattolo in fondo: quanto è lunga fuori, e se è ancora dentro il buco
        E,v,_,_=punta(t); lung=GS4.CORSA-1.; su=E[1]-TB[-1][1]; n=40; s=np.linspace(0,1,n); a0=math.atan2(v[2],-v[1]); osc=6.*math.sin((t-T['fuori_acqua'])*5.2)*math.exp(-max(0,t-T['fuori_acqua'])*.7)*(t>T['fuori_acqua'])+9.*math.sin((t-T['sposta'])*4.6)*math.exp(-max(0,t-T['sposta'])*.9)*(t>T['sposta']); an=a0*np.exp(-s*5.)+math.radians(osc)*s; P=[E]; h=lung/(n-1)
        for q in an[:-1]: P.append(P[-1]+h*np.array([0,-math.cos(q),math.sin(q)]))
        return np.array(P),su
    def conto(k):
        t=k/24.; t1=t-1/24; l=livello(t); FO=[]; E,v,_,_=punta(t); E1_=punta(t1)[0]; vy=(E[1]-E1_[1])*24; f=15.*t
        if E[1]<l+4 and abs(vy)>1: FO.append((E[0],E[2]+3.,2.6,-.25*vy)); FO.append((E[0]+1.5*math.cos(f*1.7),E[2]+4+1.5*math.sin(f),1.2,.12*vy*math.cos(f*1.9)))
        kk,an=GS4.manov(t)
        if T['gi0']<t<T['gi1']: FO.append((.6*math.cos(math.radians(an)),37.+.6*math.sin(math.radians(an)),1.6,1.6*math.cos(math.radians(an*1.0))))
        if t>T['tira']+.5:
            P,su=appesa(t); yb=P[-1][1]-4.; y1=appesa(t1)[0][-1][1]-4.
            if yb<l<yb+9 or y1<l<y1+9: FO.append((P[-1][0],P[-1][2],3.4,-.30*(yb-y1)*24))
            if yb>=l and abs(P[-1][0])<12 and k%6==0: FO.append((P[-1][0]+rg.uniform(-2,2),P[-1][2]+rg.uniform(-2,2),.7,-8.))
        w.passo(1/24,FO,l); LI[k]=(l,gorgo(t),w.h.copy())
    def mano(h,k):
        if k>=NT or PO['fuori'][h][k]: H[h].togli(); return
        t=k/24.; q=dict(R=PO['R'][h][k],W=PO['W'][h][k],p=_ang13(PO['v'][h][k],PO['po'][h][k]),E=PO['E'][h][k],Sp=PO['Sp'][h][k]); R_,p=GS4.M_s(t); s_=np.array([1. if h==0 else -1.,1,1]); ax=(R_@GS4.DS)*s_
        if h==0: c=(R_@GS4.pomolo(t)[0]+p); f=PG.unione(PG.cilindro(1.48,-4.,4.,tuple(ax),tuple(c)),PG.cilindro(.58,-9.,-4.,tuple(ax),tuple(c)))
        else: c=(R_@(GS4.CIMA-GS4.DS*4.4)+p)*s_; f=PG.cilindro(1.70,-7.,7.,tuple(ax),tuple(c))
        m_=False if os.environ.get('SENZA_MANICA') else ST[h].dai(k,q['W']); H[h].metti(q,f,m_)
        if os.environ.get('MISURE'): print('MANO',k,('destra','sinistra')[h],H[h].mis,flush=True)
    def anim(k):
        k=int(round(k)); t=k/24.
        if k<st['k']: st['k']=-1; w.h[:]=0; w.v[:]=0
        while st['k']<k: st['k']+=1; conto(st['k'])
        l,go,h_=LI[k]; w.h=h_.copy(); w.liv=l; w.posa(go,t*13.); occhi_f4(t,CAM_S); TL.posa(9999); SE.posa(GA.SEC,100.); WS.posa(NB-1)
        R_,p=GS4.M_s(t); [setattr(o,'matrix_world',m4(R_,p)) for o in AT]; kk,an=GS4.manov(t); base=GS4.CIMA+GS4.DS*(20.5-kk); a=math.radians(an); X=GS4.E1*math.cos(a)+GS4.E2*math.sin(a); Zd=GS4.DS; B3=_Kb@R_@np.c_[X,np.cross(Zd,X),Zd]; M=np.eye(4); M[:3,:3]=B3; M[:3,3]=_Kb@(R_@base+p)*.1; [setattr(o,'matrix_world',Matrix(M.tolist())) for o in MA]
        P,su=appesa(t); fuori=t>T['tira']+.45; mo.hide_render=not fuori; [setattr(o,'hide_render',not fuori) for o in GIO]
        if fuori:
            # finché il giocattolo è dentro il buco, la molla e il giocattolo passano per il buco (non si vedono): poi pendono
            u=min(1.,max(0.,(su-5.)/14.)); ho=np.array([0,21.,33.]); Q=P.copy(); m_=min(1.,max(0.,(su-20.)/8.)); q_=ho-P[-1]; q_[1]=0.; s=np.linspace(0,1,len(P))[:,None]; Q=P+q_*(1-m_)*s**1.5; molla(Q); d_=nz_(Q[-1]-Q[-3]); x_=-d_; y_=nz_(np.cross(np.array([.25,0,1.]),x_)); z_=np.cross(x_,y_); B3=_Kb@np.c_[x_,y_,z_]; M=np.eye(4); M[:3,:3]=B3*1.45; M[:3,3]=_Kb@(Q[-1]+d_*4.6)*.1; C.matrix_world=Matrix(M.tolist())
        bpy.context.view_layer.update(); mano(0,k); mano(1,k)
    return dict(n=int(T['fine']*24),anim=anim,camp=8)
R['sonda_f4']=sonda_f4
'''
exec(compile(_VF+_VS,'sonda_f4_dentro','exec'),_U4); R['sonda_f4']=_U4['R']['sonda_f4']; avvolgi_vero(R,'F04')
_s=open('/home/claude/corso/lezioni/E13/gira13.py').read(); _s=_s[_s.index('import time'):].replace("prendi('e13_mh')","prendi('sonda_f4')").replace("'SIFONE fotogramma'","'SONDA fotogramma'"); exec(compile(_s,'gira_w','exec'))
