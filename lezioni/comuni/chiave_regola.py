





SCHEDE_CHIAVE=dict(
 chiave_r5=("Chiave a rullino","Si chiama anche chiave regolabile. Una ganascia è ferma, l’altra si muove con la rotellina. Mettila sul dado, chiudi finché non balla più, e poi gira.",'regolabile',"chiave regolabile a rullino"),
 rotellina5=("Rotellina","È il rullino della chiave: si gira con il pollice, e la bocca si apre o si chiude.",'regolabile',None),
 dado5=("Dado","Ha sei facce. La chiave lo prende su due facce opposte: se la bocca è larga, tocca solo gli angoli, e li rovina.",'regolabile',None),
 rosetta5=("Rosetta","È il cerchio lucido che copre il buco del muro, intorno al tubo.",None,None),
 tubo_v5=("Tubo con il filetto","Il filetto è la vite intorno al tubo: il dado ci sale sopra girando.",None,None))
TC_R=(0,57)
APC,PASSO_ROT,RR,XR=2.70,.27,.715,-3.26
_DITA_R=[-15,28,79,68,-3,44,90,49,-1,57,80,47,-5,62,68,41]
_POL_R=dict(riposo=(25,-6,45,58,56),c0=(13.4,.4,45,35,52.6),c1=(11.4,0,45,32.9,47.2),c2=(8.5,1.6,45,26.1,47.3),c3=(6.3,2.4,45,21.4,44.5),c4=(4.4,3.2,45,17.4,40.9),s0=(5.8,3.2,45,19,31.9),s1=(8.1,6,45,16.7,35.7),s2=(11.3,6,45,19,47.6),s3=(13.5,3.8,45,26.6,56))
_POSTO_R=[[.1214,-.6392,-.7594,-8.9097],[-.9875,0.,-.1578,-.4205],[.1009,.769,-.6312,1.5835],[0,0,0,1]]; _GOM_R=(-34.,8.,20.)
def _spazio_chiave():
    g=globals(); k='_sp_chiave_r'
    if k not in g:
        d={a:b for a,b in g.items() if not a.startswith('_sp_')}; [exec(compile(open('/home/claude/corso/lezioni/'+q).read(),q,'exec'),d) for q in ('comuni/viti.py','M05/mani5.py')]; g[k]=d
    return g[k]
def balla_r(w,a=APC): return 30-math.degrees(math.acos(min(1.,w/a*math.cos(math.radians(30)))))
def _piano_chiave(TC=-88.):
    S=_spazio_chiave(); luce_stanza('apartment',325,.62,[('finestra',v3(-46,44,62),v3(0,-2,0),(3.4,3.4),330,(1,.985,.95)),('riempi',v3(52,6,58),v3(2,-3,0),(4,4),95,(.95,.97,1)),('sopra',v3(6,54,20),v3(0,-1,0),(4,1.6),90,(1,.97,.92))])
    m,n=mat('muro_ch',c=(.60,.57,.51),r=.92); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':9.,'Detail':6.}); c=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.3,'From Max':.7,'To Min':.90,'To Max':1.06}); h=n('ShaderNodeHueSaturation',{'Color':(.60,.57,.51,1)}); n.t.links.new(c.outputs[0],h.inputs['Value']); n.su('Base Color',h.outputs[0]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.22,'Distance':.03}); n.su('Normal',b.outputs[0]); q=scatola('muro',v3(0,0,-9.4),(24.,.2,18.),m,.0); q['nome']='muro'
    ot,n=mat('ottone_ch',c=(.72,.53,.24),m=1.,r=.27); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':7.,'Detail':5.}); r=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.3,'From Max':.7,'To Min':.20,'To Max':.38}); n.su('Roughness',r.outputs[0]); ac=mat('acciaio_ch',c=(.60,.61,.62),m=1.,r=.26)[0]; bu=mat('buio_ch',c=(.012,.010,.008),r=1.)[0]
    P_=.1814; R1=1.048; F1=R1-.116+.03; G=dict(passo=P_,alto=.116); fuori=Matrix.Rotation(math.pi/2,4,'X')
    tu=S['vite_s']('tubo_v5',[(.76,-1.2),(R1-.12,-1.2)]+S['fila'](-1.1,2.35,R1,P_)+[(R1-.13,2.42),(.80,2.42),(.76,2.38)],ot,G); tu.matrix_world=fuori
    V,F=tornio([(.001,1.2*K),(.755*K,1.2*K)],48); o=oggetto('tubo_v5',V,F,bu); o['nome']='tubo_v5'; o.matrix_world=fuori
    V,F=tornio([(a*K,b*K) for a,b in ((1.09,-.95),(1.80,-.95),(1.86,-.91),(1.86,-.79),(1.80,-.752),(1.09,-.752))],72,True); o=oggetto('rondella5',V,F,ac); o['nome']='rondella5'; o.matrix_world=fuori; o.data.set_sharp_from_angle(angle=math.radians(40))
    cr=mat('cromo_ch',c=(.62,.63,.65),m=1.,r=.13)[0]
    for nome,L_ in (('tubo_v5',((.76,-8.4),(1.62,-8.4),(1.62,-1.12),(1.50,-.95),(.76,-.95))),('rosetta5',((1.66,-8.4),(3.6,-8.4),(3.62,-8.30),(3.45,-8.05),(2.5,-7.62),(1.95,-7.52),(1.66,-7.52)))): V,F=tornio([(a*K,b*K) for a,b in L_],96,True); o=oggetto(nome,V,F,cr); o['nome']=nome; o.matrix_world=fuori; o.data.set_sharp_from_angle(angle=math.radians(32))
    d=S['vite_s']('dado5',[(1.10,-.75),(1.40,-.75),(1.559,-.66),(1.559,.66),(1.40,.75),(1.10,.75)]+S['fila'](.70,-.70,F1,P_),ot,dict(G,dentro=True,fase=.5))
    for v in d.data.vertices:
        r=math.hypot(v.co.x,v.co.y)/K
        if r>1.33: t=math.atan2(v.co.y,v.co.x); k=min(r,APC/2/math.cos(((t+math.pi/6)%(math.pi/3))-math.pi/6))/r; v.co.x*=k; v.co.y*=k
    d.data.set_sharp_from_angle(angle=math.radians(24)); d.data.update()
    def posa(g): d.matrix_world=Matrix.Translation(v3(0,0,g/360*P_))@fuori@Matrix.Rotation(math.radians(TC+90+g),4,'Z')
    posa(0.); return d,posa
def _monta_chiave_r():
    S=_spazio_chiave(); TC=-88.; dado,gira=_piano_chiave(TC); A_,u=attrezzo('chiave_rullino'); L=A_.oggetti('a.chiave_rullino'); ro=next(o for o in L if o.name.endswith('002')); mo=next(o for o in L if o.name.endswith('001')); [o.__setitem__('nome','rotellina5' if o is ro else 'chiave_r5') for o in L]; Bm,Br=mo.matrix_basis.copy(),ro.matrix_basis.copy()
    NC=5; COR=1.06; QS=5.; W0_=APC+NC*COR/RR/(2*math.pi)*PASSO_ROT; AM=balla_r(W0_); M_=_grana_ch(S['Man10']('right')); T=np.array(_POSTO_R,float); D={k:np.array(_DITA_R+list(v),float) for k,v in _POL_R.items()}
    def chiave(w,th,zn,xn=-.35):
        t=math.radians(th); v=np.array([math.cos(t),math.sin(t),0.]); R=np.c_[-v,[0,0,1.],[-v[1],v[0],0.]]; Q=np.eye(4); Q[:3,:3]=R; Q[:3,3]=np.array([0,0,.04])-R@np.array([xn,0,zn]); return Q
    C5=('c0','c1','c2','c3','c4')
    def mix(L_,p): x=max(0.,min(1.,p))*(len(L_)-1); j=min(len(L_)-2,int(x)); return D[L_[j]]*(1-x+j)+D[L_[j+1]]*(x-j)
    def pollice(i):
        if i<13.: return D['riposo'],0.
        if i<16.: k=sm((i-13.)/3.); return D['riposo']*(1-k)+D['s3']*k,0.
        q=(i-16.)/QS; j=int(q); p=q-j
        if j>=NC: k=sm((i-16.-QS*NC)/2.); return mix(C5,1.)*(1-k)+D['c2']*k,NC*COR
        if p<.08: return D['s3']*(1-p/.08)+D['c0']*p/.08,j*COR
        if p<.66: e=(p-.08)/.58; e=e*.7+.3*sm(e); return mix(C5,e),(j+e)*COR
        if j==NC-1: return mix(C5,1.),NC*COR
        return mix(('c4','s0','s1','s2','s3'),sm((p-.66)/.34)),(j+1)*COR
    def anim(f):
        i=f/1.25; g,s=pollice(i); w=W0_-s/RR/(2*math.pi)*PASSO_ROT+.012
        b=0.
        for a0,a1,x0,x1 in ((1.,4.,0,1),(5.,9.,1,-1),(10.,13.,-1,0)): b=x0+(x1-x0)*sm((i-a0)/(a1-a0)) if i>a0 else b
        zn=-2.05+w/2; zf=-2.05+APC/2+.006; k=sm((i-12.)/3.); zn=zn*(1-k)+zf*k if i>12 else zn
        sv=30.*sm((i-43.)/12.); th=TC+AM*b+sv; Q=chiave(w,th,zn); u.matrix_basis=W0@Matrix(Q); mo.matrix_basis=Matrix.Translation((0,0,w-4.10))@Bm; ro.matrix_basis=Matrix.Translation((XR,0,0))@Matrix.Rotation(-s/RR,4,'Z')@Matrix.Translation((-XR,0,0))@Br
        gira(sv); G=chiave(w,TC+(th-TC)*.40,zn)@np.array([*_GOM_R,1.]); M_.posa(g,Q@T,G[:3])
    return dict(n=71,anim=anim,camp=10,lastra=60,mobili=list(L)+M_.O+[dado],fuori_no=('mano','chiave_r5'),mar=.03)
def _grana_ch(m):
    H=m.H; H.piega_braccio=None; H.scrivi({},np.diag([H.k,H.k,H.k,1.])); me=H.mo.data; V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); at=me.attributes.get('riposo5') or me.attributes.new('riposo5','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',V)
    for q in me.materials:
        t=q.node_tree; n=t.nodes.new('ShaderNodeAttribute'); n.attribute_name='riposo5'
        for l in [l for l in t.links if l.from_node.type=='NEW_GEOMETRY' and l.from_socket.name=='Position']: x=l.to_socket; t.links.remove(l); t.links.new(n.outputs['Vector'],x)
    return m
def chiave_regola(nome='m05_chiave',cam=((-6.8,6.0,42),(1.35,-2.45,0),74,11,(0,-1.2,.7))):
    d={}; exec(compile(f"def {nome}():\n    'chiave a rullino {cam!r}'\n    d=_monta_chiave_r(); cam_cm(*{cam!r}); return d",'chiave_regola_'+nome,'exec'),globals(),d); return ripresa(d[nome])
