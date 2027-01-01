# LE MANI NUOVE (31/12/2026, ordine delle 21:46): mano MakeHuman, guanto di gomma giallo con spessore, manica blu. La scena è quella di e04_alza: lavello, piano, luci e telecamera non si toccano.
import sys as _sy; _sy.path.insert(0,'/home/claude/corso/mani/mh')
import guanto as GU, tappi as TP, gomma_vera as GVE
from mh import nz as _nz, rot as _rot
_b=lambda P: (lambda P: np.c_[P[:,0],-P[:,2],P[:,1]]*.1)(np.asarray(P,float))
def _ogg(nome,P,F,mt,att=(),nm=None,sub=0):
    me=bpy.data.meshes.new(nome); F=np.asarray(F); me.from_pydata(_b(P).tolist(),[],[[int(i) for i in f if i>=0] for f in F]); me.update(); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.materials.append(mt); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o['nome']=nm or 'mano'
    for a,ti,v in att: q=me.attributes.new(a,ti,'POINT'); q.data.foreach_set('vector' if ti=='FLOAT_VECTOR' else 'value',np.asarray(v,np.float32).ravel())
    if sub: s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=sub
    return o
def gomma_mh():                                            # lattice giallo da cucina, bagnato a chiazze: il colore e la zigrinatura del palmo sono quelli di gomma_vera, la superficie è più viva
    m=bpy.data.materials.get('gomma_mh')
    if m: return m
    m,t,n=GVE._nodi('gomma_mh'); at=lambda q: n('Attribute',attribute_name=q); g=at('rip_gv').outputs['Vector']; pa=at('palmo_gv').outputs['Fac']; so=at('solco_gv').outputs['Fac']; ma=lambda op,a,b=0.,c=0.: n('Math',{0:a,1:b,2:c},operation=op).outputs[0]; no=lambda sc,de=4.,r=.55,w=0.: n('TexNoise',{'Vector':g,'Scale':sc,'Detail':de,'Roughness':r,'W':w},noise_dimensions='4D').outputs[0]; ra=lambda v,a,b,A=0.,B=1.: n('MapRange',{'Value':v,'From Min':a,'From Max':b,'To Min':A,'To Max':B}).outputs[0]
    mx=lambda f,a,b: n('Mix',{0:f,6:a if hasattr(a,'is_output') else (*a,1),7:b if hasattr(b,'is_output') else (*b,1)},data_type='RGBA').outputs[2]; C=eval(os.environ.get('GOMMA_COL','(.80,.43,.020)')); k=.1
    c=mx(ra(no(.6,5.),.30,.70),tuple(q*.90 for q in C),(C[0]*1.03,C[1]*1.10,C[2]*1.6)); c=mx(ma('MULTIPLY',ra(no(2.6,6.,.65,3.),.55,.76),.22),c,(.52,.25,.02)); c=mx(ma('MULTIPLY',so,.45),c,(C[0]*.60,C[1]*.45,C[2]*.5)); c=mx(ma('MULTIPLY',ra(no(7.,3.,.5,8.),.68,.72),.22),c,(.25,.15,.06))
    s_=n('SeparateXYZ',{0:g}); y,z=s_.outputs[1],s_.outputs[2]; f1=ma('ABSOLUTE',ma('SINE',ma('MULTIPLY',ma('ADD',y,z),7.4))); f2=ma('ABSOLUTE',ma('SINE',ma('MULTIPLY',ma('SUBTRACT',y,z),7.4))); ro=ma('MULTIPLY',ra(ma('MINIMUM',f1,f2),.10,.42),pa)
    b0=n('Bump',{'Height':no(.75,4.,.55,5.),'Strength':.60,'Distance':.085*k}); b3=n('Bump',{'Height':no(3.2,4.,.6,9.),'Strength':.35,'Distance':.018*k,'Normal':b0.outputs[0]}); b1=n('Bump',{'Height':ro,'Strength':.75,'Distance':.020*k,'Normal':b3.outputs[0]}); b2=n('Bump',{'Height':no(22.,3.,.6,2.),'Strength':.25,'Distance':.007*k,'Normal':b1.outputs[0]})
    ba=ra(no(.9,5.,.6,12.),.42,.60); ru=ma('ADD',ra(no(1.6,5.,.6,7.),.30,.72,.30,.50),ma('MULTIPLY',ba,-.05)); p=n('BsdfPrincipled',{'Base Color':c,'Roughness':ru,'Normal':b2.outputs[0],'IOR':1.50,'Specular IOR Level':.5,'Subsurface Weight':.34,'Subsurface Scale':.35*k,'Coat Weight':ma('ADD',.06,ma('MULTIPLY',ba,.55)),'Coat Roughness':.10,'Coat Normal':b3.outputs[0]}); p.inputs['Subsurface Radius'].default_value=(1.,.42,.06); t.links.new(p.outputs[0],n('OutputMaterial').inputs[0]); return m
def peli_mh(M,PE,d0,quanti=520,seme=2):                    # i peli dell'avambraccio: tubicini sottili, distesi verso il polso. d0: dal polso al gomito. Scelti sulla pelle a riposo: sono sempre gli stessi
    rg=np.random.default_rng(seme); q=M.R@M.fa; f=np.array([a for a in M.F if q[a].min()>5. and q[a].max()<15.6]); z=M.R[f].mean(1); pe=np.clip((z[:,2]+.9)/2.4,.04,1.)*np.linalg.norm(np.cross(M.R[f[:,1]]-M.R[f[:,0]],M.R[f[:,3]]-M.R[f[:,0]]),axis=1); N=GU.normali(PE,M.F); V=[];FF=[]
    for k in rg.choice(len(f),quanti,p=pe/pe.sum()):
        a=f[k]; u,v=rg.uniform(size=2); w=np.array([(1-u)*(1-v),u*(1-v),u*v,(1-u)*v]); p=w@PE[a]; n_=_nz(w@N[a]); d=-_nz(d0); d=_nz(d-n_*(d@n_)); s_=np.cross(n_,d); d=_nz(d+s_*rg.normal(-.35,.35)); L=rg.uniform(.55,1.25); r=rg.uniform(.0035,.0055); i0=len(V)
        for m_,x in enumerate((0,.3,.65,1.)):
            c=p+d*L*x+n_*(.02+.16*L*math.sin(x*2.2)*rg.uniform(.7,1.2))+s_*.10*L*x*x*rg.normal(0,1); rr=r*(1-.75*x)
            for g_ in (0,2.1,4.2): V.append(c+rr*(math.cos(g_)*s_+math.sin(g_)*n_))
        FF+=[[i0+m_*3+o_,i0+m_*3+(o_+1)%3,i0+m_*3+3+(o_+1)%3,i0+m_*3+3+o_] for m_ in range(3) for o_ in range(3)]
    return np.array(V),np.array(FF)
def mat_pelo():
    m=bpy.data.materials.get('pelo_mh')
    if m: return m
    m,t,n=GVE._nodi('pelo_mh'); p=n('BsdfPrincipled',{'Base Color':(.035,.020,.012,1),'Roughness':.45}); t.links.new(p.outputs[0],n('OutputMaterial').inputs[0]); return m
class ManicaFilm:                                          # le maniche calcolate una volta per tutto il filmato (mani/mh/stoffa_film.py)
    def __init__(s,file): Z=np.load(file); s.I=np.cumsum(Z['I'].astype(np.int64),axis=0)%65536; s.mi,s.ma,s.F,s.rip,s.n,s.nt,s.W=Z['mi'],Z['ma'],Z['F'],Z['rip'],int(Z['n']),int(Z['nt']),Z['W']
    def punti(s,k,W): k=min(max(0,k),len(s.I)-1); return s.I[k]/65535.*(s.ma-s.mi)+s.mi+(np.asarray(W)-s.W[k])      # se il polso è un poco spostato rispetto al calcolo, la manica va con lui
class ManoVera:                                            # una mano che segue il filmato dei tappi. metti(t): costruisce guanto, braccio, manica nel momento t
    M=None
    def __init__(s,lato):
        if ManoVera.M is None: ManoVera.M=GU.Mano(2); ManoVera.G=GU.Guanto(ManoVera.M); ManoVera.G.fl=None
        s.lato=lato; s.sx=lato=='left'; s.seme=3 if lato=='right' else 7; s.O=[]; s.x0=(0,0); q='/home/claude/corso/lezioni/E04/manica_'+lato+'.npz'; s.st=ManicaFilm(q) if os.path.exists(q) else None
    def materiali(s):
        if bpy.data.materials.get('pelle4') is None or bpy.data.materials.get('guanto_manica4') is None: d=man27('right'); d.H.materiali4(); [bpy.data.objects.remove(o) for o in d.O]
        return gomma_mh(),GVE.fodera(),bpy.data.materials['pelle4'],bpy.data.materials['guanto_manica4']
    def togli(s):
        for o in s.O: me=o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me)
        s.O=[]
    def metti(s,t,misure=False):
        s.togli(); M,G=s.M,s.G; d=TP.braccio(M,s.lato,t,s.x0); s.x0=d['polso']
        if d['fuori']: return s.O
        K,pom,R,p=d['K'],d['pom'],d['R'],d['p']; kt,pt=TP.tappo(s.lato,t)      # il pomello vero, visto dalla mano (quando la mano lo tiene è sempre lo stesso posto)
        Rp=kt.T@R; tp=kt.T@(K@TP.TG+pom-pt); G.pom=GU.pom_mano(Rp,tp); G.giu=R.T@np.array([0,-1.,0]); G.fl=s.verso(); P,F,rip,qq=G.fai(p,s.seme,contatto=d['aperta']<.6)
        W_=d['W']; sp=np.array([-1.,1,1]) if s.sx else np.ones(3); w=lambda X: (np.asarray(X)@R.T+W_)*sp
        def giro_f(F): F=np.asarray(F); return np.array([[i for i in f if i>=0][::-1]+[-1]*int((f<0).sum()) for f in F]) if s.sx else F
        gi,fo,pe,st=s.materiali(); n=len(G.R); pal=np.clip(-GU.normali(G.R,G.F)[:,2]*1.6-.15,0,1); pal=np.r_[pal,np.zeros(len(P)-n)]; g=np.c_[rip[:,2],rip[:,0],rip[:,1]]; S1,F2=s.sudd(F,len(P)); P2=S1@P
        if d['aperta']<.98:
            for _ in range(3): D_,G_=G.pom(P2); P2=P2+np.maximum(0,.002-D_)[:,None]*G_
            P2=GU.fuori(P2,F2,G.pom)
        s.O=[_ogg('mh_guanto',w(P2),giro_f(F2),gi,[('rip_gv','FLOAT_VECTOR',S1@g),('solco_gv','FLOAT',np.zeros(len(P2))),('palmo_gv','FLOAT',S1@pal)])]
        bo,bf=G.bordo_g; br=np.c_[np.tile(rip[G.idx[-1],2],12),np.tile(rip[G.idx[-1],0],12),np.tile(rip[G.idx[-1],1],12)]; s.O.append(_ogg('mh_orlo',w(bo),giro_f(bf),gi,[('rip_gv','FLOAT_VECTOR',br),('solco_gv','FLOAT',np.zeros(len(bo))),('palmo_gv','FLOAT',np.zeros(len(bo)))],sub=1)); de,df=G.dentro; s.O.append(_ogg('mh_fodera',w(de),giro_f(df),fo,sub=1))
        q=M.R@M.fa; f_=[f for f in M.F if q[f].min()>3.0 and q[f].max()<16.0]; us=np.unique(f_); nu=np.full(len(M.R),-1); nu[us]=np.arange(len(us)); rp=np.c_[M.R[us,1],q[us],M.R[us,2]]*.1; an=np.abs(np.arctan2(M.R[us,1],-M.R[us,2]))/math.pi; x_=np.clip((q[us]-13.2)/1.9,0,1); x_=x_*x_*(3-2*x_); fx=G.fr[-1]@G.u0; c_=np.outer(G.PE[us]@fx,fx); ce=(G.PE[us]-c_).mean(0); PB=c_+ce+(G.PE[us]-c_-ce)*(1-.17*x_)[:,None]      # dentro la manica il braccio si stringe un poco: la stoffa resta fuori
        s.O.append(_ogg('mh_braccio',w(PB),giro_f(nu[np.array(f_)]),pe,[('riposo4','FLOAT_VECTOR',rp),('giro4','FLOAT',an)],sub=1))
        pv,pf=peli_mh(M,G.PE,G.fr[-1]@G.u0,seme=s.seme); s.O.append(_ogg('mh_peli',w(pv),giro_f(pf),mat_pelo()))
        if misure: s.misura(G,P2,S1,F2,d)
        if os.environ.get('SENZA_MANICA') or s.st is None: return s.O
        V=s.st.punti(int(round(t*TP.FPS_)),W_); Fm,rm=s.st.F,s.st.rip; NV=GU.normali(V,Fm); rg=np.random.default_rng(s.seme); a_=np.arctan2(rm[:,2],rm[:,0]); x_=rm[:,1]; H=np.zeros(len(V))
        for _ in range(13):                                # le pieghe che restano nella stoffa usata: di traverso, storte, fra l'orlo e la spalla
            q_=rg.uniform(11,46); a0=rg.uniform(0,6.28); dl=(a_-a0+math.pi)%(2*math.pi)-math.pi; W_2=math.radians(rg.uniform(45,115)); en=np.where(np.abs(dl)<W_2,np.maximum(0,np.cos(dl/W_2*math.pi/2))**1.2,0); y_=x_-q_-math.tan(math.radians(rg.uniform(-50,50)))*5.*np.sin(dl)*.8; lw=rg.uniform(.45,1.1); H+=rg.uniform(.10,.24)*en*(np.exp(-((y_-lw)/lw)**2)+.7*np.exp(-((y_+lw)/lw)**2)-1.05*np.exp(-(np.abs(y_)/(lw*.36))**1.4))
        V=V+NV*(H*np.clip((x_-10.5)/2.5,0,1))[:,None]*(1 if (NV*(V-V.reshape(s.st.n,s.st.nt,3).mean(1).repeat(s.st.nt,0))).sum()>0 else -1); o=_ogg('mh_manica',V*sp,giro_f(Fm),st,[('riposo4','FLOAT_VECTOR',rm*.1)],sub=1); so_=o.modifiers.new('sp','SOLIDIFY'); so_.thickness=.011; so_.offset=0.; s.O.append(o); return s.O
    def verso(s):                                          # il dorso del polso: da quella parte le grinze sono più forti quando la mano si alza all'indietro
        u0=_nz(s.M.fa); wy=_nz(np.array([0,1.,0])-u0*u0[1]); wz=np.cross(u0,wy); wz=wz if wz[2]>0 else -wz; z=np.array([0,0,1.]); return math.atan2(z@wz,z@wy)
    SU_=None
    def sudd(s,F,n):
        if ManoVera.SU_ is None or ManoVera.SU_[0]!=(n,len(F)): ManoVera.SU_=((n,len(F)),GU.catmull(F,n))
        return ManoVera.SU_[1]
    def misura(s,G,P2,S1,F2,d):
        n=len(G.R); M=s.M; Wd=M.S@M.W; D2,_=G.pom(P2); DS,_=G.pom(G.PE); no=dict(p='pollice',i='indice',m='medio',a='anulare',g='mignolo'); out=[]
        for k in 'pimag': w_=S1@np.r_[G.dita[k],np.zeros(len(G.idx.ravel())-G.idx.shape[1])]; out.append(f"{no[k]}: pelle {DS[Wd[:,M.i[k]].sum(1)>.6].min()*10:.2f} gomma {D2[w_>.6].min()*10:.2f}")
        print('MANO',s.lato,'aperta',round(d['aperta'],2),'polso',np.round(d['polso'],1).tolist(),'mm dal pomello |',' | '.join(out),flush=True)
@ripresa
def e04_tappi():                                           # il filmato intero, 24 fotogrammi al secondo. anim(k): k = numero del fotogramma
    B=cucina_piena(); cam('A'); [nomina(c,'cestello') for c in B.cesti]; H=[ManoVera('right'),ManoVera('left')]; st=dict(k=-1); N=int(round(TP.T['fine']*TP.FPS_)); gm=B.am; GO=[]; rg=np.random.default_rng(5)
    me=bpy.data.meshes.new('goccia'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=12,v_segments=8,radius=1); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(gm)
    for k in (0,1):                                        # le gocce che cadono dal tappo bagnato: tante appena esce dall'acqua, poi sempre meno
        t_=TP.T['tira']+1.05+TP.RIT[('right','left')[k]]
        while t_<TP.T['posa']-.5: o=bpy.data.objects.new('goccia',me); bpy.context.scene.collection.objects.link(o); o['nome']='acqua'; o.hide_render=True; GO.append((o,k,t_,rg.uniform(0,6.28),rg.uniform(.05,.28),rg.uniform(.010,.019))); t_+=rg.exponential(.028+.10*max(0,t_-TP.T['tira']-1.3)**1.3)
    Kb=np.array([[1,0,0],[0,0,-1],[0,1,0]],float)
    def posto(k,t): lato=('right','left')[k]; sp=np.diag([-1.,1,1]) if k else np.eye(3); K,p=TP.tappo(lato,t); R=Kb@(sp@K@sp)@Kb.T; p0=np.array([(sp@p)[0],-p[2],p[1]])*.1; return R,p0
    def acqua_(k):
        t=k/TP.FPS_; f=15.*t
        for j,(cx,v) in enumerate(B.V.items()):
            lato=('right','left')[j]; d=TP.dove(lato,t); d1=TP.dove(lato,t-1/24); y=d['pom'][1]; vy=(y-d1['pom'][1])*24; fo=[]
            if -15.5<y<-1. and abs(vy)>2: fo.append((cx*0,0.,.55,.35*vy*math.cos(f*.9+j)))      # la mano (e il tappo) passa attraverso l'acqua
            liv=-.95-(0 if t<TP.T['tira']+.5 else (t-TP.T['tira']-.5)/6.1)
            for o,kk,t0,an,r,ra in GO:
                if kk==j and 0<t-t0: z0=posto(j,t0)[1][2]-.52; tc=t0+math.sqrt(max(0,2*(z0-liv)/98.)); 
                else: continue
                if 0<=t-tc<1/24: fo.append((.0,-.1,.07,-6.))
            v.passo(1/TP.FPS_,fo); a=15.*(TP.T['tira']+.50+TP.RIT[lato]); scola(B,cx,v,f,a,a+92,j*2)
    def anim(k,mani=True,misure=bool(os.environ.get('MISURE'))):
        k=int(round(k)); t=k/TP.FPS_
        if k<st['k']: raise SystemExit('il filmato va avanti, non indietro')
        while st['k']<k: st['k']+=1; acqua_(st['k'])
        for j,c in enumerate(B.cesti): R,p0=posto(j,t); M4=np.eye(4); M4[:3,:3]=R; M4[:3,3]=p0-R@np.array([0,0,.20]); c.matrix_world=Matrix(M4.tolist())
        for o,j,t0,an,r,ra in GO:
            if not 0<=t-t0<.5: o.hide_render=True; continue
            R,p0=posto(j,t0); q=p0+R@np.array([r*math.cos(an),r*math.sin(an),-.50]); R1,p1=posto(j,t0-1/24); vz=(p0-p1)*24; dt=t-t0; x=q+vz*dt*np.array([1,1,1.])-np.array([0,0,49.*dt*dt]); liv=-.95-(0 if t<TP.T['tira']+.5 else (t-TP.T['tira']-.5)/6.1); fuori=x[2]<(liv if abs(x[1])<2.0 else .03); o.hide_render=bool(fuori); o.location=x; al=min(2.6,1+7.*dt); o.scale=(ra/al**.35,ra/al**.35,ra*al)
        bpy.context.view_layer.update(); [h.metti(t,misure) if mani else h.togli() for h in H]
    return dict(n=N,anim=anim,camp=8,lastra=36,mobili=lambda f:[q for c in B.cesti for q in [c]+list(c.children)]+[v.o for v in B.V.values()]+[q[0] for q in B.S]+[o for h in H for o in h.O],mar=.03,fuori_no=('mano','cestello','acqua'))
