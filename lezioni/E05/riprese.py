
exec(compile(open('/home/claude/corso/lezioni/E02/riprese.py').read(),'/home/claude/corso/lezioni/E02/riprese.py','exec'),globals())
def acqua_sif(S,liv,lc=None):
    lc=liv if lc is None else lc
    if getattr(S,'acq',None): m=S.acq.data; bpy.data.objects.remove(S.acq); bpy.data.meshes.remove(m); S.acq=None
    if liv<4.17: return
    S.am=getattr(S,'am',None) or acqua_tagliata_l(); P=[(.001,4.07),(.31,4.075),(.327,4.15),(.327,liv)]+([(.164,liv),(.164,4.63),(.143,4.63),(.143,lc+.02),(.001,lc+.02)] if liv>4.64 else [(.001,liv)]); a=mezzo_tornio('acqua_s',P,S.am,S.am,48); a.location=(0,-2.6+.006,0); a['nome']='acqua'; S.acq=a; bm=bmesh.new(); bm.from_mesh(a.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmesh.ops.delete(bm,geom=[q for q in bm.faces if not(q.normal.y<-.9 or q.normal.z>.75)],context='FACES'); bm.to_mesh(a.data); bm.free()
PS=Piano((0,0,26),(1,0,0),(0,1,0),(0,0,-1)); VS=[(0,53.2,.5),(1.6,52.6,.5),(2.4,50.5,.4),(2.3,46.8,.4),(1.3,43.0,.5),(0,43.6,.5),(0,47.5,.6),(0,58,.7),(0,72,.9),(-.8,78,2.2),(-2.5,86,4.0)]
@ripresa
def e05_puzza():
    Z=bagno_e01(((30,128,132),(0,80,18),36,9,(0,78,26))); O=Odore(PS,[(0,72,1.0),(0,78,2.0),(-2,88,4.0),(2,100,7.0),(-1,116,11.0)],60,r=(.5,1.5),seme=5); W=Odore(Piano((0,53,6),(1,0,0),(0,1,0),(0,0,-1)),[(2,0,3.0),(6,8,4.0),(5,18,6.0),(8,30,8.0)],26,r=(.4,1.1),seme=8)
    def anim(f): O.posa(f,120); W.posa(f,130)
    return dict(n=80,anim=anim,camp=8,lastra=40,mobili=O.oggetti+W.oggetti,mar=.02)
@ripresa
def e05_buono():
    bagno_e01(((30,128,132),(0,80,18),36,9,(0,78,26))); return dict(n=1,anim=lambda f:None,camp=10,lastra=44)
@ripresa
def e05_asciutto():
    Z=bagno_e01(((9,49.5,80),(0,50.6,24),54,9,(0,48,27))); S=sifone_taglio(Z,.25,None); O=Odore(PS,VS,64,r=(.18,.42),seme=2)
    def anim(f): O.posa(f,96)
    return dict(n=72,anim=anim,camp=8,lastra=30,mobili=O.oggetti,mar=.02)
@ripresa
def e05_riempie():
    Z=bagno_e01(((9,49.5,80),(0,50.6,24),54,9,(0,48,27))); S=sifone_taglio(Z,.25,None); O=Odore(PS,VS,64,r=(.18,.42),seme=2); m=acqua(sporca=.03,nome='acqua_v'); R_=Rivolo([(-.6,60.0,26.3),(-.6,56,26.3),(-.5,51,26.3),(-.4,44.4,26.3)],None,.7,.45,m=m,norm=(0,0,1),onde=.8,nome='acqua')
    def anim(f):
        k=min(1,max(0,fra(f,14,60))); l=mix(4.10,5.13,k); acqua_sif(S,l); tb=14+46*(4.66-4.10)/1.03; O.posa(f,96,O.posto(l*10) if l>4.17 else 1.,1.,O.posto(l*10,True) if l>4.17 else None,tb if l>=4.64 else 1e6); R_.posa(f,min(1,max(0,fra(f,4,12)))+.001,1-.9*sm(fra(f,58,68))); R_.o.hide_render=bool(f<4 or f>68)
    return dict(n=80,anim=anim,camp=8,lastra=30,mobili=lambda f:O.oggetti+[R_.o]+([S.acq] if getattr(S,'acq',None) else []),mar=.02)
@ripresa
def e05_rosone():
    Z=bagno_e01(((34,70,52),(1,53.5,3),50,8,(0,53,2))); torcia_luce((30,74,46),(0,53,2),14); PR=Piano((0,53,1.6),(1,0,0),(0,1,0),(0,0,-1)); L=[Odore(PR,[(3.2*math.cos(a),3.2*math.sin(a),.3),(5.2*math.cos(a),5.2*math.sin(a)+1,1.0),(6.6*math.cos(a)+.5,8*math.sin(a)+6,1.8),(7*math.cos(a)+1,9*math.sin(a)+13,2.8)],9,r=(.25,.62),seme=4+i) for i,a in enumerate(np.linspace(.3,6.0,6))]
    def anim(f): [q.posa(f+i*13,110) for i,q in enumerate(L)]
    return dict(n=60,anim=anim,camp=8,lastra=40,mobili=[o for q in L for o in q.oggetti],mar=.02)
def anello_g(nome,secca=False,seme=3):
    go,n=mat('gomma_s' if secca else 'gomma_nu',c=(.10,.095,.085) if secca else (.022,.022,.024),r=.85 if secca else .38); 
    if secca:
        tc=n('ShaderNodeTexCoord').outputs['Object']; ns=n('ShaderNodeTexNoise',{'Vector':tc,'Scale':14.,'Detail':5.}); mv=n('ShaderNodeMix',{0:.10,4:tc,5:ns.outputs[1]},data_type='VECTOR'); v=n('ShaderNodeTexVoronoi',{'Vector':mv.outputs[1],'Scale':52.0},feature='DISTANCE_TO_EDGE'); r=n('ShaderNodeMapRange',{'Value':v.outputs[0],'From Min':0.,'From Max':.05}); fz=n('ShaderNodeTexNoise',{'Vector':tc,'Scale':5.,'Detail':3.}); fk=n('ShaderNodeMapRange',{'Value':fz.outputs[0],'From Min':.46,'From Max':.64}); hh=n('ShaderNodeMix',{0:fk.outputs[0],2:1.,3:r.outputs[0]}); b=n('ShaderNodeBump',{'Height':hh.outputs[0],'Strength':.75,'Distance':.010}); n.su('Normal',b.outputs[0])
        cr=n('ShaderNodeMix',{0:hh.outputs[0],6:(.012,.011,.010,1),7:(.062,.056,.049,1)},data_type='RGBA'); po=n('ShaderNodeTexNoise',{'Vector':tc,'Scale':22.,'Detail':6.}); pk=n('ShaderNodeMapRange',{'Value':po.outputs[0],'From Min':.56,'From Max':.72,'To Max':.55}); c2=n('ShaderNodeMix',{0:pk.outputs[0],6:cr.outputs[2],7:(.17,.155,.135,1)},data_type='RGBA'); n.su('Base Color',c2.outputs[2])
    P=[(.160,0),(.172,.02),(.166,.05),(.172,.08),(.166,.11),(.172,.14),(.166,.17),(.176,.20),(.215,.21),(.255,.20),(.255,.17),(.232,.16),(.232,.03),(.215,.0),(.160,0)]; V,F=tornio(P,96); V=[list(p) for p in V]
    if secca:
        rg=np.random.default_rng(seme)
        for p in V: a=math.atan2(p[1],p[0]); t=.94+.018*math.sin(a*3+1)+.012*math.sin(a*7); p[0]*=t; p[1]*=t; p[2]+=.018*math.sin(a*2)
        F=[f for f in F if not any(abs((math.atan2(sum(V[i][1] for i in f)/len(f),sum(V[i][0] for i in f)/len(f))-g+math.pi)%(2*math.pi)-math.pi)<w for g,w in ((-1.15,.055),(1.9,.035)))]
    o=oggetto(nome,V,F,go); o['nome']=nome
    if secca: s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.012
    return o
@ripresa
def e05_gomme():
    banco2(((1,25,24),(0,.4,0),62,9,(0,1,0))); a=anello_g('gomma_vecchia_m',True); a.location=v3(-3.6,.2,0); b=anello_g('gomma_nuova_m'); b.location=v3(3.4,.1,.3); return dict(n=1,anim=lambda f:None,camp=12,lastra=60)
def parete5(cam):
    from types import SimpleNamespace; S=SimpleNamespace(); sala_sez(cam); P=S.P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); a,b=pvc_grigio(); S.bi=giro(P,[(2.62,-.2),(2.90,-.2),(2.90,5.2),(2.22,6.0),(2.22,40),(1.98,40),(1.98,5.8),(2.62,5.0)],0,0,-90,a,b,'scarico_lavabo',64); M=MuroT(P,-40,40,-30,30,.03); M.strato(0,.9,-30,30,(.05,.19,.20),.05).strato(.9,2.4,-30,30,(.60,.57,.52),.04).mattoni(2.4,10.6,-30,30,12.,.9,sfasa=1.2).strato(10.6,12.1,-30,30,(.60,.57,.52),.04); M.togli([np.array([(-1,-2.88),(5.2,-2.88),(6.0,-2.2),(40,-2.2),(40,2.2),(6.0,2.2),(5.2,2.88),(-1,2.88)])]); S.M=M.fine(); return S
import os as _os
C5_PAR=eval(_os.environ.get('CAM5','None')) or ((-3,4,40),(-1.5,0,0),62,9,(0,0,0))
def gomma_t(S,u,secca=False):
    k=.94 if secca else 1.; go,_=mat('gomma_2',c=(.03,.03,.032),r=.55); o=giro(S.P,[(1.60*k,.0),(1.72*k,.2),(1.66*k,.5),(1.72*k,.8),(1.66*k,1.1),(1.72*k,1.4),(1.66*k,1.7),(1.8*k,2.0),(2.60,2.05),(2.60,1.8),(2.40*k,1.6),(2.40*k,.3),(2.15*k,.0)],u,0,-90,go,tinta_taglio('gomma_secca_t',(.42,.36,.28)) if secca else tinta_taglio('gomma_viva_t',(.62,.13,.07)),'gomma_vecchia_m' if secca else 'gomma_nuova_m',64); return o
def tubo_c(S,u): cr,_=mat('cromo_2',c=(.66,.66,.65),m=.55,r=.42); cf,_=mat('cromo_f',c=(.80,.81,.82),m=1.,r=.08); o=giro(S.P,[(1.42,0),(1.60,0),(1.60,-34),(1.42,-34)],u,0,-90,cr,tinta_taglio('tg_cro',(.62,.64,.66)),'sifone.tubo',64); return o
@ripresa
def e05_crepe():
    S=parete5(C5_PAR); gomma_t(S,.3,True); tubo_c(S,4.4); L=[Odore(S.P,[(16,.2*s,.5),(8,1.2*s,.3),(5.2,2.2*s,.12),(2.6,2.35*s,.05),(1.2,1.70*s,.03),(.2,1.85*s,.05),(-1.2,2.6*s,.3),(-4,4.4*s,.9),(-9,7*s+1,1.6)],26,r=(.10,.24),seme=3+i) for i,s in enumerate((1,-1))]
    def anim(f): [q.posa(f+i*20,110) for i,q in enumerate(L)]
    return dict(n=70,anim=anim,camp=8,lastra=40,mobili=[o for q in L for o in q.oggetti],mar=.02)
@ripresa
def e05_entra():
    S=parete5(C5_PAR); g=gomma_t(S,.3); t=tubo_c(S,4.4); Mg,Mt=g.matrix_world.copy(),t.matrix_world.copy(); O=Odore(S.P,[(22,0,.9),(14,0,1.1),(8,0,1.0),(5.5,0,1.0),(3.0,0,.9),(1.5,0,.8)],22,r=(.10,.24),seme=3); d=S.P.asse(S.P.u)
    def anim(f): a=1-sm(fra(f,3,26)); b=1-sm(fra(f,32,66)); g.matrix_world=Matrix.Translation(-d*1.1*a)@Mg; t.matrix_world=Matrix.Translation(-d*1.55*b)@Mt; O.posa(f,120)
    return dict(n=76,anim=anim,camp=8,lastra=40,mobili=[g,t]+O.oggetti,mar=.02)
exec(compile(open('/home/claude/corso/lezioni/E05/nuove5.py').read(),'/home/claude/corso/lezioni/E05/nuove5.py','exec'),globals())

@ripresa
def e05_porta():
    exec(compile(open('/home/claude/corso/lezioni/comuni/porta.py').read(),'porta.py','exec'),globals()); A,_,gira=porta_c(((38,142,292),(0,106,0),36,9,(0,106,0)))
    def anim(f): gira(1-sm(fra(f,5,44)))
    return dict(n=52,anim=anim,camp=8,lastra=56,mobili=A,mar=.02)
@ripresa
def e05_versa():
    exec(compile(open('/home/claude/corso/lezioni/E10/nuove10.py').read(),'nuove10.py','exec'),globals()); S=casa10(C10C,doccia=False,sotto=False); S.P['griglia'].hide_render=True; w=S.P['acqua']; Mw=w.matrix_world.copy(); y0=YB+.38; A_,c=attrezzo('brocca'); g,pg=getto10(S.D,XP+.3,-1.5,9.5,-9.,.85); T=acqua_tubo(S.D,.55); T=[q for q in (T if isinstance(T,(list,tuple)) else [T]) if hasattr(q,'hide_render')]
    def anim(f):
        a=sm(fra(f,3,18)); r=sm(fra(f,18,28)); s=sm(fra(f,66,76)); v=sm(fra(f,76,90)); k=fra1(f,30,60); on=26<f<72; w.matrix_world=Matrix.Translation(v3(0,y0,0))@Matrix.Diagonal((1,1,max(.02,k),1))@Matrix.Translation(-v3(0,y0,0))@Mw; w.hide_render=k<.02; [setattr(q,'hide_render',not 52<f<82) for q in T]
        c.matrix_basis=W0@Matrix.Translation((XP-.5-32*(1-a)-34*v,10.2+16*(1-a)+20*v,-1.5))@Matrix.Rotation(math.radians(44-80*r*(1-s)),4,'Z'); g.hide_render=not on
        if on: pg(f)
    return dict(n=98,anim=anim,camp=10,lastra=80,mobili=A_.oggetti('a.brocca')+[g,w]+T,mar=.02)
exec(compile(open('/home/claude/corso/lezioni/E05/nuove18.py').read(),'/home/claude/corso/lezioni/E05/nuove18.py','exec'),globals())
for _q in ('mani27.py','mani27b.py'):
    try: exec(compile(open('/home/claude/corso/lezioni/E05/'+_q).read(),'/home/claude/corso/lezioni/E05/'+_q,'exec'),globals())
    except Exception as _e: import traceback; print('!! E05/'+_q+' non si carica (le altre riprese vanno lo stesso):',traceback.format_exc()[-700:],flush=True)
