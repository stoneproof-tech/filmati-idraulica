
for _p in ('parete','cantina'): exec(compile(open(f'/home/claude/corso/lezioni/comuni/{_p}.py').read(),_p+'.py','exec'),globals()) if 'cantina' not in globals() else None
def m_serb9(nome='serb_v',c=(.105,.235,.175)):
    m,n=mat(nome,c=c,r=.52,coat=.05); g=n('ShaderNodeNewGeometry'); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':1.6,'Detail':6.}); q=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=q.color_ramp.elements; e[0].position=.30; e[0].color=(*[x*.86 for x in c],1); e[1].position=.72; e[1].color=(*[x*1.10 for x in c],1); s=n('ShaderNodeSeparateXYZ',{0:g.outputs['Normal']}); po=n('ShaderNodeMapRange',{'Value':s.outputs[2],'From Min':.75,'From Max':1.,'To Min':0.,'To Max':.42}); mx=n('ShaderNodeMix',{0:po.outputs[0],6:q.outputs[0],7:(.42,.41,.37,1)},data_type='RGBA'); n.su('Base Color',mx.outputs[2]); b=n('ShaderNodeBump',{'Height':n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':22.,'Detail':3.}).outputs[0],'Strength':.10,'Distance':.02}); n.su('Normal',b.outputs[0]); return m
def dolce_(f,a,b): u=min(1,max(0,(f-a)/(b-a))); return u*u*(3-2*u)
def lungo_(o,a,b): a,b=Vector(v3(*a)),Vector(v3(*b)); o.matrix_world=Matrix.Translation(a)@Vector((0,0,1)).rotation_difference((b-a).normalized()).to_matrix().to_4x4(); return o
def serbatoio_vero(cam=((26,112,362),(4,57,30),50,11,(0,60,60))):
    cantina(cam); ve=m_serb9(); zi,_=mat('zinco_v9',c=(.60,.61,.62),m=1.,r=.34); ot,_=mat('ott_v9',c=(.68,.52,.27),m=1.,r=.31); gr,_=mat('pp_v9',c=(.33,.34,.35),r=.45); ce,_=mat('cem_v9',c=(.40,.39,.37),r=.92); Z=40.; O=[]
    q=scatola('basamento',v3(0,3,Z),(12.6,7.4,.6),ce,.02); q['nome']='basamento9'; b=scatola('serb',v3(0,55,Z),(11.0,6.0,9.8),ve,.42); b['nome']='serbatoio9'
    for y in (24,42,60,78): r=scatola('nerv',v3(0,y,Z),(11.16,6.16,.42),ve,.18); r['nome']='serbatoio9'
    c=scatola('cop',v3(0,105.6,Z),(11.5,6.5,.62),m_serb9('serb_c',(.085,.20,.15)),.16); c['nome']='coperchio9'; t=cil('tappo',[(.001,0),(19,0),(19,2.2),(17.6,3.2),(.001,3.4)],m_serb9('serb_c',(.085,.20,.15)),72); t.matrix_world=Matrix.Translation(v3(-14,108.4,Z)); t['nome']='coperchio9'
    for i in range(10): a=i/10*2*math.pi; w=scatola('presa',v3(-14+19*math.cos(a),109.4,Z+19*math.sin(a)),(.16,.32,.18),m_serb9('serb_c',(.085,.20,.15)),.05); w.rotation_euler[2]=-a; w['nome']='coperchio9'

    y=92.; p=tubo([v3(-118,y,3),v3(-118,y,Z-6),v3(-117.2,y,Z-2.6),v3(-114.6,y,Z-.4),v3(-111,y,Z),v3(-55,y,Z)],1.35*K,40,zi,'tubo_t'); p['nome']='tubo_t'
    for a,b_,P in ((-61.5,-55,[(.001,0),(2.5,0),(2.5,2.4),(2.05,2.7),(2.05,6.4),(.001,6.4)]),(-84,-76,[(.001,0),(1.9,0),(1.9,1.6),(2.35,2.2),(2.35,5.6),(1.9,6.2),(1.9,8.),(.001,8.)])): o=lungo_(cil('valv',P,ot,6 if a<-80 else 48),(a,y,Z),(b_,y,Z)); o['nome']='valvola_gall9' if a>-80 else 'rubinetto_t'
    o=cil('perno',[(.001,0),(.55,0),(.55,3.4),(.001,3.4)],ot,24); o.matrix_world=Matrix.Translation(v3(-80,y+2,Z)); o['nome']='rubinetto_t'; l=scatola('leva',v3(-75.6,y+5.2,Z),(1.05,.22,.045),mat('leva_r9',c=(.52,.03,.025),r=.38,coat=.3)[0],.02); l['nome']='rubinetto_t'

    y=83.; o=tubo([v3(54,y,Z),v3(66,y,Z),v3(70.4,y-1.1,Z),v3(73.2,y-4.2,Z),v3(74,y-8.5,Z),v3(74,14,Z)],2.5*K,48,gr,'troppopieno9'); o['nome']='troppopieno9'; o=lungo_(cil('ghiera_t',[(.001,0),(4.4,0),(4.4,2.6),(3.4,3.2),(3.4,5.),(.001,5.)],gr,12),(55,y,Z),(60,y,Z)); o['nome']='troppopieno9'
    g=scatola('griglia',v3(74,.5,Z),(1.7,1.7,.10),mat('ghisa_v9',c=(.05,.05,.052),m=.6,r=.55)[0],.03); g['nome']='scarico_t'; return b
@ripresa
def m05_vero(): serbatoio_vero(); return dict(n=1,anim=lambda f: None,camp=14,lastra=64)
exec(compile(open('/home/claude/corso/lezioni/comuni/tavolo.py').read(),'tavolo.py','exec'),globals()) if 'tavolo_vero' not in globals() else None
def dentini(r,a,b,p=.18,h=.10): L=[]; n=int(abs(b-a)/p); [L.extend([(r,a+(b-a)*i/n),(r-h,a+(b-a)*(i+.5)/n)]) for i in range(n)]; return L+[(r,b)]
@ripresa
def m05_valvola(cam=((9.5,45,53),(7.6,1.6,1.6),50,11,(4,2,2))):
    tavolo_vero(cam,tazza=False); ot,_=mat('ott_v9',c=(.68,.52,.27),m=1.,r=.30); ac,_=mat('acc_v9',c=(.60,.61,.62),m=1.,r=.24); ra,n=mat('rame_v9',c=(.72,.33,.17),m=1.,r=.24); g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':3.2,'Detail':7.}); rr=n('ShaderNodeMapRange',{'Value':g.outputs[0],'From Min':.3,'From Max':.7,'To Min':.16,'To Max':.40}); n.su('Roughness',rr.outputs[0]); q=n('ShaderNodeValToRGB',{0:g.outputs[0]}); e=q.color_ramp.elements; e[0].position=.36; e[0].color=(.44,.17,.085,1); e[1].position=.62; e[1].color=(.76,.36,.19,1); n.su('Base Color',q.outputs[0]); y=1.75; X=-9.
    P=[(.001,-3.2),(.80,-3.2),(.80,-3.0)]+dentini(1.12,-3.2,-.2)+[(1.12,-.1),(1.75,-.05),(1.75,.35),(1.42,.45),(1.42,3.9),(1.20,4.1),(1.20,5.0),(.55,5.0),(.55,4.0),(.001,4.0)]; o=lungo_(cil('corpo9',P,ot,64),(X,y,0),(X+1,y,0)); o['nome']='valvola_gall9'
    o=lungo_(dado_vero9('dado9',1.66,1.13,1.25,ot),(X-1.9,y,0),(X-1,y,0)); o['nome']='dado_carico'; o=cil('becco9',[(.62,-1.0),(.82,-1.0),(.82,.6),(.62,.6)],ot,40,True); o.matrix_world=Matrix.Translation(v3(X+3.3,y-.95,0)); o['nome']='valvola_gall9'
    for z in (-1.02,1.02): o=scatola('forca9',v3(X+5.6,y+.35,z),(.26,.034,.20),ot,.010); o['nome']='valvola_gall9'
    o=lungo_(cil('perno9',[(.001,0),(.30,0),(.30,2.9),(.001,2.9)],ac,24),(X+6.1,y+.55,-1.45),(X+6.1,y+.55,1.45)); o['nome']='valvola_gall9'; R_=5.2; B=(X+31.,R_,1.5)
    o=lungo_(cil('braccio9',[(.001,0),(.34,0),(.34,20.4),(.001,20.4)],ac,28),(X+5.4,y+.45,.05),(B[0]-R_*.95,B[1]-.4,B[2]-.2)); o['nome']='braccio9'; o=lungo_(cil('manicotto9',[(.36,0),(.62,0),(.62,1.6),(.36,1.6)],ot,6),(B[0]-R_*1.22,B[1]-.55,B[2]-.25),(B[0]-R_*.6,B[1]-.2,B[2]-.1)); o['nome']='braccio9'
    A=np.linspace(0,math.pi,49); s=cil('palla9',[(R_*math.sin(a)+(.10 if abs(a-math.pi/2)<.045 else 0),-R_*math.cos(a)) for a in A],ra,96); s.matrix_world=Matrix.Translation(v3(*B))@Matrix.Rotation(.5,4,'Y')@Matrix.Rotation(.9,4,'X'); s['nome']='palla_gall9'
    gu,_=mat('gomma_v9',c=(.035,.033,.032),r=.55); o=cil('guarn9',[(.42,0),(1.05,0),(1.12,.08),(1.12,.42),(1.05,.5),(.42,.5)],gu,48,True); o.matrix_world=Matrix.Translation(v3(X+3.5,.05,8.4)); o['nome']='guarn9'; return dict(n=1,anim=lambda f: None,camp=14,lastra=64)
@ripresa
def m05_dado():
    d=m05_valvola(((-4.8,25,28),(-8.0,1.3,3.1),50,11,(-9,2,1))); o=[x for x in bpy.context.scene.objects if x.get('nome')=='dado_carico'][0]; M0=o.matrix_world.copy(); X=-9.; y=1.75
    def anim(f):
        u=min(1,max(0,(f-4)/36)); g=-u*36*18; s=-1.35*u; e=dolce_(f,40,50); s-=1.9*e; k=dolce_(f,50,66)
        P=v3(X-1.9+s-1.2*k,y*(1-k)+.02*k+1.1*math.sin(math.pi*k),4.6*k); R=(M0.to_3x3()@Matrix.Rotation(math.radians(g),3,'Z')); R=Matrix.Rotation(-math.pi/2*k,3,'Y')@R; o.matrix_world=Matrix.Translation(P)@R.to_4x4()
    return dict(n=70,anim=anim,camp=14,lastra=64,mobili=[o],mar=.03)
