
if 'bagno_tagliato_pronto' not in globals():
    exec(compile(open('/home/claude/corso/lezioni/comuni/spaccato.py').read(),'spaccato.py','exec'),globals()); exec(compile(open('/home/claude/corso/lezioni/comuni/bagno_tagliato.py').read(),'bagno_tagliato.py','exec'),globals()); bagno_tagliato_pronto=True
C5_PAR=eval(_os.environ.get('CAM5','None')) or ((-25,18,35),(.2,.3,-2.5),60,13,(0,0,0))
def parete5(cam):
    from types import SimpleNamespace; S=SimpleNamespace(); luce_tagliato(); cam_cm(*cam); P=S.P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); muro_vero(-34.1,34.,-46.,(0.,3.5)); bicchiere_muro(P,0.,gomma=False); a,b=pvc_grigio(); S.bi=tubo_arco([(5.6,0,0),(46,-.9,0)],2.05,.22,a,'scarico_lavabo',180,360); piastrelle_fondo(-70,0,-34.1,34.,-46.); bl('cavedio',12.1,90,-60,60,-49,-46,M_MALTA(),.0); return S
def gomma_t(S,u,secca=False):
    k=.955 if secca else 1.; m=mat('gomma5s' if secca else 'gomma5n',c=(.16,.135,.105) if secca else (.028,.028,.030),r=.85 if secca else .42)[0]; t=mat('gomma5st' if secca else 'gomma5nt',c=(.24,.205,.16) if secca else (.060,.060,.064),r=.8)[0]
    if secca:
        for q in (m,t): n=N(q); v=n('ShaderNodeTexVoronoi',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':62.},feature='DISTANCE_TO_EDGE'); r=n('ShaderNodeMapRange',{'Value':v.outputs[0],'From Min':0.,'From Max':.05}); b=n('ShaderNodeBump',{'Height':r.outputs[0],'Strength':.55,'Distance':.006}); n.su('Normal',b.outputs[0])
    return giro(S.P,[(1.60*k,.0),(1.74*k,.22),(1.64*k,.55),(1.74*k,.85),(1.64*k,1.15),(1.74*k,1.45),(1.64*k,1.75),(1.8*k,2.05),(2.60,2.1),(2.60,1.8),(2.48*k,1.6),(2.48*k,.35),(3.05,.05),(3.05,-.28),(2.0*k,-.28)],u,0,-90,m,t,'gomma_vecchia_m' if secca else 'gomma_nuova_m',72)
def tubo_c(S,u,ros=0.):
    cr=mat('cromo_5',c=(.80,.81,.82),m=1.,r=.09)[0]; ct=mat('ott_5',c=(.62,.50,.27),m=.7,r=.45)[0]; d_=mat('ott_dentro',c=(.42,.37,.27),m=.25,r=.6)[0]; o=giro(S.P,[(1.53,0),(1.60,0),(1.60,-58),(1.53,-58)],u,0,-90,cr,ct,'sifone.tubo',64); S.dentro=giro(S.P,[(1.44,0),(1.531,0),(1.531,-58),(1.44,-58)],u,0,-90,d_,ct,'sifone.tubo',64); S.ros=rosone_t(S.P,-ros-.3,0,1.63); return o
@ripresa
def e05_crepe():
    S=parete5(C5_PAR); gomma_t(S,.3,True); tubo_c(S,4.4,8.5); L=[Odore(S.P,[(16,.2*s,.5),(8,1.2*s,.3),(5.2,2.2*s,.12),(2.6,2.35*s,.05),(1.2,1.70*s,.03),(.2,1.85*s,.05),(-1.2,2.6*s,.3),(-4,4.4*s,.9),(-9,7*s+1,1.6)],26,r=(.10,.24),seme=3+i) for i,s in enumerate((1,-1))]
    print('DOVE5',dict(muro=dove_s(6,14,0),gomma=dove_s(1.2,2.2,0),gomma_giu=dove_s(1.2,-2.2,0),tubo=dove_s(-14,0,0),grigio=dove_s(12,0,0),pias=dove_s(0,10,-16),malta=dove_s(8,2.9,0),bicch=dove_s(3.4,2.8,0),rosone=dove_s(-9,0,0)))
    def anim(f): [q.posa(f+i*20,110) for i,q in enumerate(L)]
    return dict(n=70,anim=anim,camp=8,lastra=40,mobili=[o for q in L for o in q.oggetti],mar=.02)
@ripresa
def e05_entra():
    S=parete5(C5_PAR); g=gomma_t(S,.3); t=tubo_c(S,4.4,8.5); r=S.ros; td=S.dentro; Mg,Mt,Mr,Md=[o.matrix_world.copy() for o in (g,t,r,td)]; O=Odore(S.P,[(22,0,.9),(14,0,1.1),(8,0,1.0),(5.5,0,1.0),(3.0,0,.9),(1.5,0,.8)],22,r=(.10,.24),seme=3); d=S.P.asse(S.P.u)
    def anim(f): a=1-sm(fra(f,3,26)); b=1-sm(fra(f,32,66)); c=sm(fra(f,72,88)); g.matrix_world=Matrix.Translation(-d*1.05*a)@Mg; t.matrix_world=Matrix.Translation(-d*2.35*b)@Mt; td.matrix_world=Matrix.Translation(-d*2.35*b)@Md; r.matrix_world=Matrix.Translation(-d*2.35*b+d*.85*c)@Mr; O.posa(f,120)
    return dict(n=94,anim=anim,camp=8,lastra=40,mobili=[g,t,td,r]+O.oggetti,mar=.02)
