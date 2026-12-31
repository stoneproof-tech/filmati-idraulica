
for _p in ('/home/claude/corso/lezioni/C05/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
VR=1.25; C6_V=((12,70,72),(-3,60,-3),40,7,(-4,60,-4)); C6_P=((7,66,46),(-3.6,60,-4),46,8,(-4,60,-4)); C6_G=((8,60,42),(-3.6,53.5,-4),46,8,(-4,53,-4))
def m_ppr(opaco=False):
    m,n=mat('ppr_o' if opaco else 'ppr_v',c=(.17,.46,.29) if opaco else (.045,.27,.13),r=.62 if opaco else .30,coat=0 if opaco else .15,sss=.05); g=n('ShaderNodeTexCoord')
    if opaco: mp=n('ShaderNodeMapping',{'Vector':g.outputs['Object']}); mp.inputs['Scale'].default_value=(6,6,30); t=n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':3.0,'Detail':5.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.4,'Distance':.015}); n.su('Normal',b.outputs[0])
    return m
def ppr(y0,y1,nome='tubo_ppr',r=VR,opaco=None):
    d,_=mat('ppr_d',c=(.02,.12,.06),r=.6); t,_=mat('ppr_t',c=(.09,.40,.20),r=.5); L=[cil(nome,[(r-.42,y0),(r-.02,y0),(r,y0+.02),(r,y1-.02),(r-.02,y1),(r-.42,y1)],m_ppr(),64,True)]
    for y,sg in ((y0,-1),(y1,1)): V,F=tornio([((r-.42)*K,(y+.003*sg)*K),((r-.02)*K,(y+.003*sg)*K)],64); L.append(nm(oggetto('bordo_p',V,F if sg<0 else [tuple(reversed(f)) for f in F],t,False),nome)); L.append(cil(nome,[(r-.42,y),(r-.42,y-sg*1.6),(.001,y-sg*1.6)][::1 if sg<0 else -1],d,40))
    if opaco: L.append(raschiato6(*opaco))
    return L
def raschiato6(a,b): return cil('tubo_ppr',[(VR+.004,a),(VR+.004,b)],m_ppr(True),64)
def muro6(cam=C6_V,freddo=True):
    P=parete2(cam,(1,2,3,4)); P.C.metti(P.Hf,P.colori(P.Hf)); torcia_luce((14,84,78),(-3,60,-4),20); posa_t(ppr(19,116),PX_C); T=posa_t(ppr(19,116),PX_F) if freddo else None; return P,T
def crepa6(y=60.):
    bu,_=mat('buio_p',c=(.004,.006,.005),r=1.); rg=np.random.default_rng(4); L=[]; n_=40; V=[]
    for i in range(n_): t=i/(n_-1); a=-.12+.05*math.sin(t*9)+.03*math.sin(t*23); w=.050*math.sin(math.pi*t)**.6+.004; yy=y-2.4+4.8*t; V+=[(math.sin(a-w)*(VR+.006),yy,math.cos(a-w)*(VR+.006)),(math.sin(a+w)*(VR+.006),yy,math.cos(a+w)*(VR+.006))]
    o=oggetto('crepa6',[v3(PX_F+x,yy,PZ+z) for x,yy,z in V],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n_-1)],bu,False); o['nome']='crepa6'; return o
@ripresa
def c06_crepa():
    P,T=muro6(C6_P); crepa6(); B=bvh_di(T); R=[]; m=acqua(sporca=.26,nome='getto_c6',tinta=(.80,.90,.92))
    for x0,y0,w,s in ((-.22,61.4,.40,3),(-.05,59.0,.52,7),(.28,58.2,.30,9)):
        L=[]
        for y in np.linspace(y0,40.5,26): x=PX_F+x0+.14*math.sin(y*.7+s); h=B.ray_cast(v3(x,y,6),Vector((0,1,0)),3)[0]; L.append((x,y,(-h.y/K if h else -3.7)+.03))
        R.append(Rivolo(L,None,w,.17,m=m,norm=(0,0,1),onde=.8,nome='perdita',seme=s))
    Z_=[Zampillo((PX_F-.12,60.2+.8*k,PZ+VR+.05),(20+26*k,30-20*k,62-10*k),.045,.19,n=40,apre=1.6,gocce=10,seme=k+2) for k in range(3)]
    def anim(f): [r.posa(f*.7,1.) for r in R]; [z.posa(f+i*3,1.,1.) for i,z in enumerate(Z_)]
    return dict(n=46,anim=anim,camp=8,lastra=48,mobili=[r.o for r in R]+[o for z in Z_ for o in z.oggetti],mar=.03)
def monconi6(op=None,op2=None): return posa_t(ppr(19,54.,opaco=op),PX_F),posa_t(ppr(66.,116,opaco=op2),PX_F)
@ripresa
def c06_taglia():
    P,_=muro6(((10,101,47),(-2.6,61.0,-2.5),40,7,(-4,61,-4)),False); monconi6(); M=posa_t(ppr(54.02,65.98,'tratto6'),PX_F); crepa6(); S=Cesoia(); S.E.scale=(1.12,)*3
    def anim(f): g=f if f<62 else f-62; y=66. if f<62 else 54.; v=1-sm(fra(g,2,14))+sm(fra(g,40,54)); S.E.matrix_world=Matrix.Translation(v3(PX_F+5*v,y+1.5*v,PZ+17*v))@Matrix.Rotation(math.radians(58),4,'Z')@Matrix.Scale(1.14,4); S.apri(40*(1-sm(fra(g,18,34))+sm(fra(g,36,42))))
    return dict(n=120,anim=anim,camp=8,lastra=48,mobili=S.oggetti+M,mar=.03)
@ripresa
def c06_togli():
    P,_=muro6(C6_V,False); monconi6(); M=posa_t(ppr(54.05,65.95,'tratto6'),PX_F); c=crepa6(); E=gruppo_t(M+[c],None); G=[goccia_mesh('goccia') for _ in range(4)]
    def anim(f):
        e=sm(fra(f,3,34)); q=v3(PX_F,60,PZ); E.matrix_world=Matrix.Translation(v3(8*e,1.5*e,26*e))@Matrix.Translation(q)@Matrix.Rotation(.35*e,4,'Y')@Matrix.Translation(-q)
        for i,g in enumerate(G): u=(f-10-i*7)/24; y=65.7-490*u*u; g.hide_render=bool(u<0 or y<40); g.location=v3(PX_F+.1*(i%3-1),y,PZ+.3); g.scale=(.032,.032,.046)
    return dict(n=46,anim=anim,camp=8,lastra=48,mobili=M+[c]+G,mar=.03)
@ripresa
def c06_asciuga():
    P,_=muro6(C6_G,False); a,_b=monconi6(); m,n=mat('asp6',c=(.05,.05,.055),r=.55); g=n('ShaderNodeTexCoord'); w=n('ShaderNodeTexWave',{'Vector':g.outputs['Object'],'Scale':16.0},wave_type='BANDS',bands_direction='Z'); b=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.6,'Distance':.05}); n.su('Normal',b.outputs[0]); T=tubo(curva([Vector((0,0,0)),Vector((0,0,.55)),Vector((.25,-.35,1.0)),Vector((.7,-1.2,1.2)),Vector((1.3,-3.0,1.1))],.05,.5),.15,24,m,'asp'); co=cil('aspiraliquidi',[(1.0,-.6),(1.72,-.6),(1.72,1.2),(1.55,1.35),(1.0,1.35)],mat('gomma_n2',c=(.02,.02,.02),r=.55)[0],40,True); T['nome']='aspiraliquidi'; E=gruppo_t([T,co],None); ac=cil('goccia',[(.83,52.4),(.001,52.4)],acqua(sporca=.3,nome='acqua_v'),40); ac.matrix_world=Matrix.Translation(v3(PX_F,0,PZ))
    def anim(f): v=1-sm(fra(f,3,24)); u=sm(fra(f,58,76)); E.matrix_world=Matrix.Translation(v3(PX_F+8*(v+u),54+3*(v+u),PZ+13*(v+u)))@Matrix.Rotation(.02*math.sin(f*2.1)*(1-v),4,'Y'); ac.location=v3(PX_F,-1.4*sm(fra(f,28,40)),PZ); ac.hide_render=bool(f>40)
    return dict(n=80,anim=anim,camp=8,lastra=48,mobili=[T,co,ac],mar=.03)
@ripresa
def c06_raschia():
    P,_=muro6(C6_G,False); monconi6(); A_,c=attrezzo('raschiatubo'); r_=raschiato6(47.8,53.98); r_.matrix_world=Matrix.Translation(v3(PX_F,0,PZ)); v_,_=mat('ricciolo6',c=(.14,.52,.28),r=.45,tr=.2,sss=.2); R=[]; rg=np.random.default_rng(3)
    for i in range(16): k=rg.uniform(.10,.22); L=[Vector((k*(1-.25*t/12)*math.cos(t),.022*t,k*(1-.25*t/12)*math.sin(t))) for t in np.linspace(0,rg.uniform(7,12),34)]; o=tubo(L,.010,5,v_,'ricc'); o.scale=(1,1,1); o['nome']='ricciolo6'; R.append((o,(PX_F+rg.uniform(-.8,.8),rg.uniform(49,53),PZ+VR+.3),rg.uniform(16,84),(rg.normal(0,14),rg.uniform(0,20),rg.uniform(14,46)),rg.uniform(-5,5,3)))
    K_=Cade(R,1.); PASSI=5
    def anim(f):
        t=fra(min(86,max(14,f)),14,86); q=t*PASSI; i=min(PASSI-1,int(q)); u=q-i; giu=sm(min(1,u/.68)); su=sm(max(0,(u-.72)/.28)); x=PX_F-1.0+.5*i-0.0+.5*su*(i<PASSI-1); y=53.8-5.4*giu+5.4*su*(i<PASSI-1); v=1-sm(fra(f,2,14))+sm(fra(f,88,102)); a=math.asin(max(-.9,min(.9,(x-PX_F)/VR))); c.matrix_basis=W0@asse_y((x+6*v,y+2*v,PZ+VR*math.cos(a)+.08+.9*su*(i<PASSI-1)+12*v),(.35*math.sin(a),.62,.78),0); K_.metti(f); [setattr(o,'hide_render',bool(f<tt)) for o,_p,tt,*_ in R]; s=max(.02,min(1,(i*5.4+0)/(PASSI*5.4)+giu/PASSI)); r_.hide_render=bool(f<16); r_.scale=(1,1,1); m_=r_.data
        if not hasattr(anim,'v0'): anim.v0=np.array([w.co[:] for w in m_.vertices])
        W=anim.v0.copy(); an=np.arctan2(W[:,0],-W[:,1]); lim=-1.35+2.7*s; W[an>lim,:2]*=.97; m_.vertices.foreach_set('co',W.astype(np.float32).ravel()); m_.update()
    return dict(n=106,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.raschiatubo')+[r_]+[o for o,*_ in R],mar=.03)
@ripresa
def c06_alcol():
    P,_=muro6(C6_G,False); monconi6((47.8,53.98),(66.02,72.2)); m,n=mat('panno8',c=(.78,.80,.82),r=.95); tc=n('ShaderNodeTexCoord'); w=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':16.0,'Detail':5.0}); b=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.6,'Distance':.03}); n.su('Normal',b.outputs[0]); V,F=tornio([(1.30*K,-1.6*K),(1.62*K,-1.7*K),(1.72*K,-.4*K),(1.62*K,.8*K),(1.74*K,1.6*K),(1.30*K,1.6*K)],56,True); o=oggetto('panno6',V,F,m); rg=np.random.default_rng(5)
    for v in o.data.vertices: a=math.atan2(v.co.y,v.co.x); q=1+.07*math.sin(a*5+1)+.04*math.sin(a*13+v.co.z*30); v.co.x*=q; v.co.y*=q
    nx,ny=16,24; V=[]
    for l in (0,1):
        for j in range(ny):
            for i in range(nx): u_,w_=i/(nx-1)-.5,j/(ny-1); V.append((u_*(2.5+1.2*w_)*K,-(1.62+.34*math.sin(u_*9+w_*3)*(.3+w_)+.55*w_*w_+.10*l)*K,(1.3-5.4*w_)*K))
    F=[(l*nx*ny+j*nx+i,l*nx*ny+j*nx+i+1,l*nx*ny+(j+1)*nx+i+1,l*nx*ny+(j+1)*nx+i) for l in (0,1) for j in range(ny-1) for i in range(nx-1)]; co=[oggetto('panno6',V,F,m)]; o['nome']='panno'; co[0]['nome']='panno'; co[0].parent=o
    def anim(f): v=1-sm(fra(f,3,20)); u=sm(fra(f,58,74)); t=fra(min(56,max(20,f)),20,56); o.matrix_world=Matrix.Translation(v3(PX_F+8*(v+u),51+2.0*math.sin(t*9)+5*(v+u),PZ+14*(v+u)))@Matrix.Rotation(math.sin(t*14)*.9,4,'Z')
    return dict(n=78,anim=anim,camp=8,lastra=48,mobili=[o]+co,mar=.03)
# ---------- il manicotto elettrico e la sua saldatrice ----------
class Elettrico6:
    def __init__(s,L=8.0,nome='manicotto6'):
        g,_=mat('man_v',c=(.035,.22,.11),r=.34,coat=.15); ne,_=mat('man_n',c=(.02,.02,.022),r=.4); ot,_=mat('ottone_r',c=(.70,.50,.20),m=1.,r=.26); bi,_=mat('et_b',c=(.88,.88,.85),r=.5); bk,_=mat('et_n',c=(.02,.02,.02),r=.6); r=VR; h=L/2; O=[cil(nome,[(r+.02,-h),(r+.36,-h),(r+.46,-h+.12),(r+.46,h-.12),(r+.36,h),(r+.02,h)],g,64,True)]; s.sp=[]
        for sg in (1,-1):
            V,F=tornio([(.36*K,0),(.36*K,.85*K),(.28*K,.95*K),(.22*K,.95*K),(.22*K,.35*K),(.001,.35*K)],28); o=oggetto(nome,V,F,g); o.matrix_world=Matrix.Translation((.25*K,-(r+.40)*K,sg*2.9*K))@Matrix.Rotation(math.pi/2,4,'X'); O.append(o); V,F=tornio([(.10*K,.30*K),(.10*K,.92*K),(.001,.92*K)],16); o=oggetto('morsetto6',V,F,ot); o.matrix_world=O[-1].matrix_world.copy(); o['nome']='morsetto6'; O.append(o)
            V,F=tornio([(.13*K,-.05*K),(.13*K,.02*K),(.10*K,.05*K),(.001,.05*K)],20); o=oggetto('spia6',V,F,ne); o.matrix_world=Matrix.Translation((-.62*K,-(r+.36)*K,sg*2.2*K))@Matrix.Rotation(math.radians(-24),4,'Z')@Matrix.Rotation(math.pi/2,4,'X'); o['nome']='spia6'; O.append(o); s.sp.append((o,o.matrix_world.copy()))
        n_=20; a0,a1=-.55,.62; R=(r+.468)*K; V=[(R*math.sin(a0+(a1-a0)*i/n_),-R*math.cos(a0+(a1-a0)*i/n_),z*K) for z in (-1.15,1.15) for i in range(n_+1)]; o=oggetto('etichetta6',V,[(i,i+1,n_+2+i,n_+1+i) for i in range(n_)],bi); o['nome']='etichetta6'; O.append(o); rg=np.random.default_rng(6); x=a0+.10
        while x<a1-.12: w=rg.uniform(.008,.03); R2=(r+.473)*K; V=[(R2*math.sin(x+q),-R2*math.cos(x+q),z*K) for z in (-.85,.25) for q in (0,w)]; b=oggetto('codice6',V,[(0,1,3,2)],bk); b['nome']='etichetta6'; O.append(b); x+=w+rg.uniform(.012,.03)
        s.oggetti=O; s.E=gruppo_t(O,None); [o.__setitem__('nome',nome) for o in O if o.get('nome') not in ('morsetto6','spia6','etichetta6')]
    def posa(s,x,y,z): s.E.matrix_world=Matrix.Translation(v3(x,y,z))
    def spie(s,t): [setattr(o,'matrix_basis',Matrix.Translation(Vector((math.sin(math.radians(-24)),-math.cos(math.radians(-24)),0))*.16*K*t)@m) for o,m in s.sp]
def segni6(): return posa_t([segno_t(50.,VR),segno_t(70.,VR)],PX_F)
def nuovo6(): return posa_t(ppr(54.12,65.88,'tratto6',opaco=(54.2,65.8))+[segno_t(58.1,VR),segno_t(61.9,VR)],PX_F)
@ripresa
def c06_scorri():
    P,_=muro6(C6_V,False); monconi6((47.8,53.98),(66.02,72.2)); segni6(); M=Elettrico6(); N_=Elettrico6()
    def anim(f): a=sm(fra(f,3,20)); b=sm(fra(f,20,42)); M.posa(PX_F+5*(1-a),58.4+1.5*(1-a)-8.8*b,PZ+15*(1-a)); c=sm(fra(f,46,63)); d=sm(fra(f,63,86)); N_.posa(PX_F+5*(1-c),61.6-1.5*(1-c)+8.8*d,PZ+15*(1-c)+(200 if f<45 else 0)); [setattr(o,'hide_render',bool(f<45)) for o in N_.oggetti]
    return dict(n=92,anim=anim,camp=8,lastra=48,mobili=M.oggetti+N_.oggetti,mar=.03)
@ripresa
def c06_tratto():
    P,_=muro6(C6_V,False); monconi6((47.8,53.98),(66.02,72.2)); segni6(); T=nuovo6(); E=gruppo_t(T,None); M=Elettrico6(); N_=Elettrico6()
    def anim(f): e=1-sm(fra(f,3,30)); E.matrix_world=Matrix.Translation(v3(6*e,-1*e,18*e)); M.posa(PX_F,49.6+4.4*sm(fra(f,38,62)),PZ); N_.posa(PX_F,70.4-4.4*sm(fra(f,66,90)),PZ)
    return dict(n=98,anim=anim,camp=8,lastra=48,mobili=T+M.oggetti+N_.oggetti,mar=.03)
def pronti6(): monconi6((47.8,53.98),(66.02,72.2)); segni6(); nuovo6(); M=Elettrico6(); N_=Elettrico6(); M.posa(PX_F,54,PZ); N_.posa(PX_F,66,PZ); return M,N_
@ripresa
def c06_salda():
    P,_=muro6(((11,66,74),(1.5,57.5,1),40,8,(-2,57,-2)),False); M,N_=pronti6(); gi,_=mat('sald_g',c=(.72,.40,.02),r=.42,coat=.2); ne,_=mat('sald_n',c=(.025,.025,.028),r=.5); lc,n=mat('lcd6',c=(.35,.55,.42),r=.3); n.su('Emission Color',(.35,.60,.45,1)); n.b.inputs['Emission Strength'].default_value=.6; ro,_=mat('cavo_r',c=(.50,.03,.02),r=.45); ve,n2=mat('tasto_v',c=(.03,.42,.08),r=.35); B=Matrix.Translation(v3(13,49.5,9))@Matrix.Rotation(math.radians(-14),4,'Z')@Matrix.Rotation(math.radians(-18),4,'X'); S=[]
    for p,d,m_,b in (((0,0,0),(1.7,.85,1.15),gi,.10),((0,-.43,.20),(1.10,.03,.42),ne,.02),((0,-.448,.20),(.96,.012,.30),lc,.008),((-.40,-.44,-.30),(.26,.05,.26),ve,.03),((.10,-.44,-.30),(.26,.05,.26),mat('tasto_r',c=(.55,.04,.02),r=.35)[0],.03),((0,.0,.72),(1.2,.18,.14),ne,.05)): o=scatola('saldatrice6',(0,0,0),d,m_,b); o.matrix_world=B@Matrix.Translation(p); o['nome']='saldatrice6'; S.append(o)
    C=Cifre10(B@Matrix.Translation((-.02,-.460,.20))@Matrix.Rotation(math.pi/2,4,'X'),.22,None,2,False); [o.__setitem__('nome','saldatrice6') for o in C.oggetti]; W=[]; bpy.context.view_layer.update(); MO=[Vector(v3(PX_F+.25,54+sg*2.9,PZ+VR+1.35)) for sg in (1,-1)]
    def cavo(k,q):
        a=B@Vector((-.55+.35*k,-.42,.50)); b=MO[k]+Vector(v3(4*q,1*q,12*q)); L=curva([a,a+Vector((-.05,-.55,.12)),(a+b)/2+Vector((0,-1.1,-.35-.25*k)),b+Vector((0,-.55,0)),b],.06,.35); return L,b
    for k in (0,1): o=tubo(cavo(k,1)[0],.030,10,ro if k==0 else ne,'cavo'); o['nome']='cavi6'; s_=cil('cavi6',[(.001,-.2),(.30,-.2),(.34,0),(.34,1.1),(.22,1.5),(.001,1.5)],ro if k==0 else ne,24); W.append([o,s_,None])
    lk=[]
    def anim(f):
        for k in (0,1):
            q=1-sm(fra(f,4+16*k,20+16*k)); L,b=cavo(k,q); o=W[k][0]
            if W[k][2]!=round(q,4): m_=o.data.materials[0]; v=o.data; w=tubo(L,.030,10,m_,'cavo'); o.data=w.data; bpy.data.objects.remove(w); bpy.data.meshes.remove(v); W[k][2]=round(q,4)
            W[k][1].matrix_world=Matrix.Translation(b)@Matrix.Rotation(math.pi/2,4,'X')
        t=fra(min(92,max(44,f)),44,92); C.metti(int(round(60*(1-t)))); M.spie(sm(fra(f,74,90)))
    return dict(n=104,anim=anim,camp=8,lastra=48,mobili=lambda f:[w[0] for w in W]+[w[1] for w in W]+C.oggetti+[o for o,_ in M.sp],mar=.03)
@ripresa
def c06_dentro():
    sala_sez(((1.8,-.2,17.5),(.20,-.6,0),62,11,(.2,-.5,0))); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; g=m_ppr(); g2,_=mat('man_v',c=(.035,.22,.11),r=.34,coat=.15); giro(P,[(.83,-7),(1.25,-7),(1.25,-.06),(.83,-.06)],0,0,0,g,T('ppr6',(.20,.62,.36)),'tubo_ppr',56); giro(P,[(.83,.06),(1.25,.06),(1.25,7),(.83,7)],0,0,0,g,T('ppr6',(.20,.62,.36)),'tratto6',56); giro(P,[(1.27,-4),(1.71,-4),(1.71,4),(1.27,4)],0,0,0,g2,T('man6',(.09,.38,.21)),'manicotto6',56); F=Faccia(P,-.83,.83,-7,7,.02,d=-.03); F.mostra(F.livello(F.zona([np.array([(-.82,-7),(.82,-7),(.82,7),(-.82,7)])]),9)) if False else None; fi=bpy.data.materials.new('filo6'); n=N(fi); n.n.remove(n.b); e=n('ShaderNodeEmission',{'Color':(.62,.42,.20,1),'Strength':.7}); n.t.links.new(e.outputs[0],n.o.inputs[0]); L=[]
    for sg in (1,-1):
        for y in np.arange(-3.2,3.3,.32):
            if abs(y)<.5: continue
            V,F_=tornio([(.001,0),(.052*K,0)],16); o=oggetto('filo6',V,F_,fi,False); o.matrix_world=P.posa(sg*1.33,y,0,-.06)@Matrix.Rotation(math.pi/2,4,'X'); o['nome']='filo6'; L.append(o)
    fu=bpy.data.materials.new('fuso6'); n=N(fu); n.n.remove(n.b); tr=n('ShaderNodeBsdfTransparent'); em=n('ShaderNodeEmission',{'Color':(.95,.50,.12,1),'Strength':.8}); x=n('ShaderNodeMixShader',{0:0.}); n.t.links.new(tr.outputs[0],x.inputs[1]); n.t.links.new(em.outputs[0],x.inputs[2]); n.t.links.new(x.outputs[0],n.o.inputs[0]); Z_=[polig(P,[(s_*1.10,-3.5),(s_*1.48,-3.5),(s_*1.48,-.4),(s_*1.10,-.4)],fu,-.03,'fuso6') for s_ in (1,-1)]+[polig(P,[(s_*1.10,.4),(s_*1.48,.4),(s_*1.48,3.5),(s_*1.10,3.5)],fu,-.03,'fuso6') for s_ in (1,-1)]
    un=[polig(P,[(s_*1.245,a),(s_*1.275,a),(s_*1.275,b),(s_*1.245,b)],T('gap6',(.03,.05,.04)),-.02,'gioco6') for s_ in (1,-1) for a,b in ((-3.9,-.1),(.1,3.9))]
    def anim(f): t=sm(fra(f,8,30))*(1-sm(fra(f,44,62))); e.inputs[0].default_value=(.62+.38*t,.42-.22*t,.20-.17*t,1); e.inputs[1].default_value=.7+1.1*t; x.inputs[0].default_value=.62*t; [setattr(o,'hide_render',bool(f>28)) for o in un]
    return dict(n=68,anim=anim,camp=8,lastra=44,mobili=L+Z_+un,mar=.03)
@ripresa
def c06_carta():
    P,_=muro6(C6_V,False); M,N_=pronti6(); M.spie(1); N_.spie(1); o,bagna_=carta1(); bagna_(-1.)
    def anim(f): s=1-sm(fra(f,3,24)); m=sm(fra(f,34,56)); o.location=v3(PX_F+.6+13*s,49.4+21.2*m-6*s,PZ+2.8+15*s); o.rotation_euler=(-.10,.05+.12*math.sin(f*.4)*(1-s),.10); o.scale=(.62,.62,.62)
    return dict(n=62,anim=anim,camp=8,lastra=48,mobili=[o],mar=.03)
