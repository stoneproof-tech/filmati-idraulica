





_MT={**globals()}
for _k,_f in (('Man10','dita.py'),('Telefono','tavolo.py')):
    if _k not in _MT or (_k=='Man10' and 'palmo_a' not in _MT): exec(compile(open('/home/claude/corso/lezioni/comuni/'+_f).read(),_f,'exec'),_MT)
_np,_mt=_MT['np'],_MT['math']
_NUDA_MT='''def _nuda_mt(H,manica=(.075,.16,.19),unghie=True):          # la mano del cliente: senza guanto, con la manica del maglione. Si vede subito che non e' la tua
    S=H.S; me=H.mo.data; n=len(S.V); N_=getattr(H,'N0',None); V=S.V*100; u=np.zeros(len(me.vertices))
    if unghie and N_ is not None:                         # le unghie: sul dorso dell'ultima falange, piu' chiare e lucide
        M=S.posa({})
        for f in list(DITA)+['thumb']:
            a,b=M[S.nomi.index(f+'-phalanx-distal')],M[S.nomi.index(f+'-tip')]; p,q=a[:3,3]*100,b[:3,3]*100; d=q-p; l=np.linalg.norm(d); d=d/l; su=b[:3,1]/np.linalg.norm(b[:3,1]); t=((V-p)@d)/l; la=np.cross(d,su); k=np.clip((t-.42)/.14,0,1)*np.clip((1.30-t)/.10,0,1)*np.clip(((N_@su)-.55)/.25,0,1)*(np.abs((V-q)@la)<.75)*(np.linalg.norm(V-q,axis=1)<2.2); u[:n]=np.maximum(u[:n],k)
    a_=me.attributes.new('unghia','FLOAT','POINT'); a_.data.foreach_set('value',u.astype(np.float32))
    m,n_=mat('pelle18',r=.5,sss=.10,spec=.4); at=lambda k_: n_('ShaderNodeAttribute',attribute_name=k_).outputs['Fac']; g=n_('ShaderNodeAttribute',attribute_name='riposo5').outputs['Vector']; mx=lambda k_,a,b: (lambda x: ([setattr(x.inputs[6],'default_value',(*a,1)) if isinstance(a,tuple) else n_.t.links.new(a,x.inputs[6]),setattr(x.inputs[7],'default_value',(*b,1)) if isinstance(b,tuple) else n_.t.links.new(b,x.inputs[7])],x.outputs[2])[1])(n_('ShaderNodeMix',{0:k_},data_type='RGBA'))
    t=n_('ShaderNodeTexNoise',{'Vector':g,'Scale':5.,'Detail':6.,'Roughness':.6}).outputs[0]; f=n_('ShaderNodeTexVoronoi',{'Vector':g,'Scale':52.}).outputs[0]; w=n_('ShaderNodeTexNoise',{'Vector':g,'Scale':30.,'Detail':4.}).outputs[0]
    c=mx(t,(.50,.265,.175),(.66,.395,.285)); c=mx(n_('ShaderNodeMath',{0:at('palmo'),1:.55},operation='MULTIPLY').outputs[0],c,(.68,.345,.265)); c=mx(at('unghia'),c,(.74,.50,.42))
    lana=mx(w,tuple(x*.62 for x in manica),tuple(min(1,x*1.45) for x in manica)); q=n_('ShaderNodeMapRange',{'Value':at('manica'),'From Min':.50,'From Max':.505}).outputs[0]; n_.su('Base Color',mx(q,c,lana))
    ro=n_('ShaderNodeMix',{0:q,2:.50,3:.95},data_type='FLOAT').outputs[0]; ro=n_('ShaderNodeMix',{0:at('unghia'),3:.24},data_type='FLOAT'); n_.t.links.new(n_('ShaderNodeMix',{0:q,2:.50,3:.95},data_type='FLOAT').outputs[0],ro.inputs[2]); n_.su('Roughness',ro.outputs[0])
    h=n_('ShaderNodeMix',{0:q},data_type='FLOAT'); n_.t.links.new(f,h.inputs[2]); n_.t.links.new(w,h.inputs[3]); b=n_('ShaderNodeBump',{'Height':h.outputs[0],'Strength':.22,'Distance':.006}); n_.su('Normal',b.outputs[0]); sw=n_('ShaderNodeMix',{0:q,2:.10,3:0.},data_type='FLOAT'); n_.su('Subsurface Weight',sw.outputs[0])
    me.materials.clear(); me.materials.append(m); return H
'''
exec(_NUDA_MT,_MT)
MANICA_MT=(.030,.075,.165)
NUDA_MT=_MT['os'].environ.get('GUANTO_MT') is None
def _sistema_mt(p,n,su=(0,1,0),rolla=0.):
    n=_np.array(n,float); n/=_np.linalg.norm(n); u=_np.array(su,float); u=u-n*(u@n); u/=_np.linalg.norm(u); r=_np.cross(u,n); a=_mt.radians(rolla); r,u=r*_mt.cos(a)+u*_mt.sin(a),u*_mt.cos(a)-r*_mt.sin(a); M=_np.eye(4); M[:3,:3]=_np.c_[r,u,n]; M[:3,3]=p; return M
def _sdf_mt(P): d=_np.abs(P-_np.array((0,0,.43)))-_np.array((3.66,7.65,.43)); return _np.linalg.norm(_np.maximum(d,0),axis=1)+_np.minimum(d.max(1),0)
def _calcola_mt(quale):
    if quale=='tiene':
        H=_MT['Man10']('left'); T0=_MT['palmo_a'](H,(.84,.48,-.25),(0,0,1),(-1.3,-4.0,-2.2)); return H.prendi({'t':((-3.66,-2.3,.45),(1,0,0)),'i':((3.66,.2,.43),(-1,0,0)),'m':((3.66,-2.0,.43),(-1,0,0)),'a':((3.66,-4.2,.43),(-1,0,0))},T0,_sdf_mt,go=(-20,-40,6),dice='tiene il telefono',polso=60.)
    H=_MT['Man10']('right'); T0=_MT['palmo_a'](H,(-.40,.62,-.67),(-.30,-.74,-.60),(4.6,-9.2,6.4)); g0=_np.array([0,16,20,10, 0,60,70,36, 0,68,78,40, 0,72,80,42, 18,26,0,30,30],float); return H.prendi({'i':((0,-4.,.86),(0,0,-1))},T0,_sdf_mt,go=(22,-36,26),g0=g0,dice='tocca lo schermo',polso=60.,pg=6.)
PRESE_MT={'tiene':([4.485,16.789,20.419,15.286,.447,20.193,41.722,24.606,-.654,29.01,31.312,16.867,1.137,24.896,31.203,18.741,-24.349,9.927,-8.13,11.977,10.532],[[-.25957,-.70564,.65932,-2.18701],[-.31474,-.58363,-.74854,-5.35485],[.913,-.40181,-.0706,-4.97636],[0,0,0,1]]),
 'tocca':([-.215,15.687,18.961,8.735,-.232,59.886,69.975,36.041,-.001,68.,77.972,40.047,0,72.,79.975,42.041,18.,26.,0,30.,30.],[[-.50797,.25384,.82312,2.6541],[-.30611,-.94641,.10295,-13.59369],[.80515,-.19967,.55845,.46916],[0,0,0,1]])}
def presa_mt(quale):
    if quale not in PRESE_MT: PRESE_MT[quale]=_calcola_mt(quale)
    g,T=PRESE_MT[quale]; return _np.array(g,float),_np.array(T,float)
_CORICATO_MT=_np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1.]])
class TelefonoInMano:
    def __init__(s,p,n,su=(0,1,0),rolla=0.,lum=1.15,gomito=(-20,-40,6),nome='telefono',manica=60.,nuda=NUDA_MT):
        s.M=_sistema_mt(p,n,su,rolla); s.T=_MT['Telefono'](lum=lum,nome=nome); s.H=_MT['Man10']('left',manica); s.g,s.P=presa_mt('tiene'); s.go=_np.array(gomito,float); s.schermo=s.T.O[2]; s.O=s.T.O+s.H.O; nuda and _MT['_nuda_mt'](s.H.H,MANICA_MT); s.posa()
    def nel(s,q): return (s.M@_np.array((*q,1.)))[:3]
    def pixel(s,x,y,c=.86): return ((x/686.-.5)*6.86,(.5-y/1470.)*14.70,c)
    def posa(s,d=(0,0,0)):
        D=_np.eye(4); D[:3,3]=d; A=D@s.M; s.T.p.matrix_world=_MT['nel'](A@_CORICATO_MT); s.H.posa(s.g,A@s.P,(A@_np.array((*s.go,1.)))[:3])
    def mostra(s,I,chiave=None): s.T.mostra(I,chiave)
    def via(s,si): [setattr(o,'hide_render',bool(si)) for o in s.O]
class DitoMT:
    def __init__(s,tel,gomito=(22,-36,26),esce=(17,-24,15),manica=60.,nuda=NUDA_MT): s.t=tel; s.H=_MT['Man10']('right',manica); s.g,s.P=presa_mt('tocca'); s.O=s.H.O; s.go=_np.array(gomito,float); s.esce=_np.array(esce,float); nuda and _MT['_nuda_mt'](s.H.H,MANICA_MT)
    def tocca(s,q,su=0.,via=0.,d=(0,0,0)):
        D=_np.eye(4); D[:3,3]=_np.array(q,float)-_np.array((0,-4.,.86))+_np.array((0,0,su))+s.esce*via; W=_np.eye(4); W[:3,3]=d; A=W@s.t.M; s.H.posa(s.g,A@D@s.P,(A@_np.array((*(s.go+D[:3,3]*.6),1.)))[:3]); s.H.mo.hide_render=bool(via>.985)
TASTI_MT=('qwertyuiop','asdfghjkl','zxcvbnm')
def tasto_mt(c,y0=940,W=686.,H=1470.):
    c={'à':'a','è':'e','é':'e','ì':'i','ò':'o','ù':'u'}.get(c.lower(),c.lower()); h=(H-y0-60)/4.; w=W/10.
    if c=='<': return W*.935,y0+18+2*h+h/2
    for j,r in enumerate(TASTI_MT):
        if c in r: return (W-len(r)*w)/2+(r.index(c)+.5)*w,y0+18+j*h+(h-6)/2
    return W*.5,y0+18+3*h+(h-6)/2
INVIA_MT=(618.,870.)
def strada_mt(f,scrive,tocca=()):
    S=lambda t: (lambda u:u*u*(3-2*u))(min(1.,max(0.,t))); E=[]
    for a,b,t,cz in scrive:
        fine=(cz if cz else b); n=max(1,int((fine-a)/3.)); L=len(t)
        for k in range(n): u=a+(k+.5)*(fine-a-2)/n; j=int(round(L*min(1.,(u-a)/max(1.,fine-a-2)))); E.append((u,*tasto_mt(t[max(0,j-1):max(1,j)] or 'a')))
        if cz: E+=[(u,*tasto_mt('<')) for u in _np.arange(cz+1.5,b-1,3.)]
        else: E.append((b,*INVIA_MT))
    E+=[(c,*(INVIA_MT if q=='invia' else (343.,1330.) if q=='scatto' else q)) for a,c,q in tocca]; E.sort()
    if not E: return 343.,1200.,3.,1.
    if f<=E[0][0]: u=(E[0][0]-f)/7.; return E[0][1],E[0][2],.7*min(1.,(E[0][0]-f)/1.5),S(u)
    for (a,x0,y0),(b,x1,y1) in zip(E,E[1:]):
        if a<=f<=b:
            if b-a>16: u=min(1.,(f-a)/7.,(b-f)/7.); return ((x0,y0) if f<(a+b)/2 else (x1,y1))+(.7*min(1.,(f-a)/1.5,(b-f)/1.5),S(u))
            u=S((f-a)/(b-a)); return x0+(x1-x0)*u,y0+(y1-y0)*u,min(.95,.30+.10*(b-a))*_mt.sin(_mt.pi*u),0.
    a,x,y=E[-1]; return x,y,.7*min(1.,(f-a)/1.5),S((f-a-1.)/7.)
def telefono_mano(n,schermo,tocca=(),scrive=(),cam=None,sfondo=True,centro=None,guarda=(.02,.74,.67),rolla=-3.,camp=10,lastra=36,vedi=(7.72,-3.3),**k):
    centro=centro or ((0,15.,3.) if vedi[1]>-5 else (0,40.,6.))
    if sfondo: _MT['tavolo_vero'](((3.2,37,25.5),(.4,0,-.4),50,9,(0,.8,0)),tazza=False)
    T=TelefonoInMano(centro,guarda,rolla=rolla); D=DitoMT(T) if tocca or scrive else None
    if cam: _MT['cam_cm'](*cam)
    else: (globals().get('inquadra') or _MT['inquadra'])([tuple(T.nel((a,b,.86))) for a in (-3.7,3.7) for b in vedi],(.05,.80,.60),mm=55,f=4.5,marg=(.05,.03),fuoco=tuple(T.nel((0,1.5,.86))))
    def anim(f):
        T.mostra(schermo(f),round(f*2))
        if D: x,y,su,v=strada_mt(f,scrive,tocca); D.tocca(T.pixel(x,y),su,v)
    return dict(vero=k.pop('vero','superfici'),n=n,anim=anim,camp=camp,lastra=lastra,mobili=[T.schermo]+(D.O if D else []),mar=.02,fuori_no=('mano','telefono'),**(dict(schermo=dict(o=T.schermo,f=T.T.f,img=schermo,modo='luce',cassa='telefono')) if _MT['os'].environ.get('RIP') or _MT['os'].environ.get('CARTA') else {}),**k)
def chat_mano(n,nome,M,scrive=(),sotto='in linea',**k):
    sc=globals().get('schermo_chat') or _MT['schermo_chat']
    def img(f): I=sc(nome,M,f,scrive,sotto); _MT['tastiera'](_MT['ImageDraw'].Draw(I),686,940,1470,''); return I
    return telefono_mano(n,img,scrive=scrive,**k)
