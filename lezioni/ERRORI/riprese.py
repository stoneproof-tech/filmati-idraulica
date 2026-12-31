

for _p in ('/home/claude/corso/lezioni/D04/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
def ruota_e(Z,ids,p,gradi,su=(0,0,0),asse='X'):
    M=Matrix.Translation(su)@Matrix.Translation(p)@Matrix.Rotation(math.radians(gradi),4,asse)@Matrix.Translation(tuple(-q for q in p))
    for i in ids:
        if i in Z.P: Z.libera(i); Z.P[i].matrix_basis=W0@M@Z.MW[i]
    return Matrix.Translation(v3(*su))@Matrix.Translation(v3(*p))@Matrix.Rotation(math.radians(gradi),4,asse)@Matrix.Translation(-v3(*p))
def anello_storto(nome,m,R,y,z,r=.42,forza=.35,seme=2,x=0.,n=96,k=14):
    rg=np.random.default_rng(seme); f=[rg.uniform(0,6.28,5) for _ in range(3)]; on=lambda a,q: sum(math.sin((j+1)*a+f[q][j])/(j+1.2) for j in range(5))/1.6; V=[]
    for i in range(n):
        a=2*math.pi*i/n; R_=R+forza*.35*on(a,0); r_=r*(1+forza*1.3*on(a,1)); y_=y+forza*.7*on(a,2)
        for j in range(k): b=2*math.pi*j/k; q=R_+max(.05,r_)*.75*math.cos(b); V.append(tuple(v3(x+q*math.sin(a),y_+max(.05,r_)*1.1*math.sin(b),z+q*math.cos(a))))
    F=[(i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n) for j in range(k)]; o=oggetto(nome,V,F,m,True); o['nome']=nome; return o
def cil_e(nome,P,m,n=72,aperto=False): V,F=tornio([(r*K,h*K) for r,h in P],n,aperto); o=oggetto(nome,V,F,m); o['nome']=nome; return o
C_ELAV=((62,48,86),(.5,54.0,13),45,11,(0,51,20))
def e_lavabo(male):
    Z=bagno_e02(C_ELAV); nomi4(); [Z.mostra(i,False) for i in ('bacinella','panno_piletta') if i in Z.P]; torcia_luce((50,60,96),(0,55,14),16)
    if male:
        S=('sifone.corpo','sifone.fondello','sifone.guarnizione','sifone.ghiera_canotto','sifone.ghiera_tubo','sifone.tubo','sifone.acqua','sifone.morchia','sifone.morchia_corpo'); G=ruota_e(Z,S,(0,53,1),9.)
        for a,b in (('arresto_c',15.),('arresto_f',-15.)): Z.muovi(a,su=(b,0,0))
        [Z.mostra(i,False) for i in Z.P if i.startswith('flex_f')]; P=Piano((0,0,3.6),(1,0,0),(0,1,0),(0,0,-1)); flessibile4(P,[(7.5,60.3),(7.3,63),(7.7,66.2),(10.8,70.0),(13.4,70.7),(13.3,69.0),(9.4,69.2),(5.6,72.8),(2.4,79.0),(1.0,85.0)],False,'flex_piegato')
        si,_=mat('silicone_e',c=(.86,.86,.83),r=.32,coat=.3,sss=.2); anello_storto('silicone_e',si,3.0,60.2,26,.50,.55,4); anello_storto('silicone_e',si,2.9,61.6,26,.32,.6,7)
        na,n=mat('nastro_e',c=(.135,.14,.148),r=.36,coat=.2); g=n('ShaderNodeTexWave',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':30.},wave_type='BANDS',bands_direction='Z'); b=n('ShaderNodeBump',{'Height':g.outputs[0],'Strength':.12,'Distance':.004}); n.su('Normal',b.outputs[0])
        for y0,y1,r,t in ((41.6,45.4,3.70,2.5),(43.6,46.8,3.78,-3.)): o=cil_e('nastro_e',[(r-.03,0),(r,.02),(r,y1-y0-.02),(r-.03,y1-y0)],na,72,True); o.matrix_world=G@Matrix.Translation(v3(0,y0,26))@Matrix.Rotation(math.radians(t),4,'X')@Matrix.Rotation(math.radians(t*.8),4,'Y'); o['nome']='nastro_e'
        V=[]; r=3.80
        for j in range(12):
            for y in (44.0,46.6): a=.35+j*.045; q=r+.02*j**1.5; V.append(tuple(v3(q*math.sin(a),y-.03*j,26+q*math.cos(a))))
        o=oggetto('nastro_e',V,[(2*j,2*j+2,2*j+3,2*j+1) for j in range(11)],na,True); o.matrix_world=G; o['nome']='nastro_e'; s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.0022
    return dict(n=1,anim=lambda f: None,camp=20,lastra=88)
@ripresa
def er_lavabo_no(): return e_lavabo(True)
@ripresa
def er_lavabo_si(): return e_lavabo(False)

# ---------- LO SCALDABAGNO ----------
import os
def in_cm(p): return (p[0]/K,p[2]/K,-p[1]/K)
def carica_e(*F):
    for q in F: exec(compile(open('/home/claude/corso/lezioni/'+q).read(),q,'exec'),globals())
def tubo_vario(nome,L,R,m,k=20,rumore=0.,seme=1,s=.5):
    V=curva([v3(*q) for q in L],.06,s); n=len(V); rg=np.random.default_rng(seme); X=np.linspace(0,1,len(R)); r=[(np.interp(i/(n-1),X,R)*(1+rumore*rg.uniform(-1,1)*(0<i<n-1)))*K for i in range(n)]; o=tubo(V,r,k,m,nome); o['nome']=nome
    if rumore:
        for v in o.data.vertices: v.co+=Vector(rg.normal(0,rumore*.12*float(np.mean(R))*K,3))
    return o
def cavo_e(nome,L,r=.42,c=(.80,.80,.78)): m,_=mat('cavo_'+nome,c=c,r=.42,coat=.1); return tubo_vario(nome,L,[r,r],m,20,0.,1,.8)
def scatola_der(x,y,nome='scatola_e'):
    b,_=mat('der_b',c=(.70,.71,.71),r=.38,coat=.1); v_,_=mat('der_v',c=(.55,.55,.54),m=1.,r=.3); g_,_=mat('der_g',c=(.30,.31,.32),r=.5); O=[scatola(nome,v3(x,y,2.0),(1.10,.40,.80),b,.05),scatola(nome,v3(x,y,4.2),(1.02,.05,.72),b,.03)]
    for a in (-1,1):
        for c in (-1,1): V,F=tornio([(.001,.022),(.032,.022),(.036,.0)],20); q=oggetto(nome,[(u,-w,z) for u,z,w in V],F,v_); q.location=v3(x+a*4.4,y+c*2.9,4.4); O.append(q)
    for o in O: o['nome']=nome
    V,F=tornio([(.075,.0),(.075,.10),(.055,.13)],24); q=oggetto(nome,[(z,-u,w) for u,w,z in V],F,g_); q.location=v3(x+5.4,y,2.0); q['nome']=nome; return O
C_EBOI=((40,84,112),(2,93,20),46,10,(6,97,25))
def e_boiler(male):
    carica_e('I04/riprese.py','O01/vere2.py','C01/riprese.py'); Z=boiler2(C_EBOI,aperto=False,stretta=.74); [Z.mostra(i,False) for i in ('boil.dado_1',) if i in Z.P and False]; bi=(.82,.82,.80)
    ne,_=mat('passacavo_e',c=(.03,.03,.032),r=.45); cil_e('passacavo_e',[(.62,0),(.62,1.3),(.42,1.5)],ne).matrix_world=Matrix.Translation(v3(-5.4,101.9,25.5))@Matrix.Rotation(math.pi,4,'X')
    if not male:
        cavo_e('cavo_e',[(-5.4,101.2,25.5),(-5.4,96.2,24.0),(-9.0,92.6,14.0),(-15.0,91.6,4.5),(-20.0,92.0,2.0)]); scatola_der(-26.5,92.0); return dict(n=1,anim=lambda f: None,camp=20,lastra=88)
    G=('gruppo','gruppo.dado','gruppo.rubinetto','gruppo.sicurezza'); giu=7.4
    for i in G: Z.libera(i) if Z.P[i].parent is not None else None
    for i in G: Z.metti(i,Matrix.Translation((0,-giu,0))@Z.MW[i])
    [Z.mostra(i,False) for i in ('scarico_sic','flex_bf') if i in Z.P]
    p,O=valvola9('rubinetto_e',(),True); p.matrix_world=Matrix.Translation(v3(12,105.6-giu/2,25))@Matrix.Rotation(math.radians(float(os.environ.get('GI','214'))),4,'Z')@Matrix.Rotation(math.pi/2,4,'Y')@Matrix.Scale(giu/9.4,4)
    P=Piano((12,0,25),(1,0,0),(0,1,0),(0,0,1)); ac,_=mat('treccia4',c=(.60,.61,.62),m=1.,r=.34); tubo_vario('flex_bf2',[(12,96.0-giu,25),(12.1,84,24),(14.6,77,12),(16.6,73.5,5),(16.8,72.0,3.4)],[.55,.55],ac,24)
    ot,_=mat('tappo_ot',c=(.72,.50,.19),m=1.,r=.28); nt,_=mat('teflon_e',c=(.88,.88,.86),r=.6); q=(12.0,95.5-giu,28.0)
    for nome,pr,m,k in (('tappo_e',[(1.02,0),(1.02,.35),(1.10,.4)],nt,40),('tappo_e',[(1.55,-1.35),(1.55,-.05),(1.2,.0),(.001,.0)][::1],ot,6),('tappo_e',[(.001,-2.1),(.62,-2.1),(.68,-2.0),(.68,-1.35),(1.55,-1.35)],ot,6)): o=cil_e(nome,pr,m,k); o.matrix_world=Matrix.Translation(v3(*q))@Matrix.Rotation(math.radians(12),4,'Z'); [f.__setattr__('use_smooth',False) for f in o.data.polygons] if k==6 else None

    A,B_=(-5.0,91.4,25.0),(-3.2,85.4,23.5); cavo_e('cavo_e',[(-5.4,101.2,25.5),(-5.5,96,25.4),A]); cavo_e('cavo_e',[B_,(-1.6,80.5,21.0),(1.0,76.0,14.0),(3.2,75.2,8.0),(3.6,76.6,5.0)])
    for k,(c,dx,dz) in enumerate((((.20,.075,.03),-.9,.3),((.05,.16,.55),.1,.9),((.42,.50,.03),.9,-.1))):
        m,_=mat('filo_e%d'%k,c=c,r=.4,coat=.2); tubo_vario('giunta_e',[A,(A[0]+dx*.7+.2,90.2,A[2]+dz),(A[0]+dx*1.25+.8,88.4,A[2]-.6+dz*1.3),(B_[0]+dx*.6-.2,86.6,B_[2]+dz),B_],[.17,.17],m,12)
        n_,_=mat('nastro_n',c=(.018,.018,.02),r=.32,coat=.25); tubo_vario('giunta_e',[(A[0]+dx*.95+.38,89.7,A[2]-.2+dz*1.15),(A[0]+dx*1.25+.8,88.4,A[2]-.6+dz*1.3),(B_[0]+dx*.85-.35,87.2,B_[2]+.2+dz*1.1)],[.24,.52,.50,.55,.26],n_,18,.10,3+k)
    presa1(3.6,78.0); sp,_=mat('spina_e',c=bi,r=.35,coat=.15); cil=scatola('spina_e',v3(3.6,77.6,4.0),(.46,.52,.30),sp,.08); cil['nome']='spina_e'

    ru,n=mat('ruggine_e',c=(.30,.10,.03),r=.8); tc=n('ShaderNodeTexCoord').outputs['Object']; g=n('ShaderNodeTexNoise',{'Vector':tc,'Scale':5.5,'Detail':9.,'Roughness':.74}); r_=n('ShaderNodeValToRGB',{0:g.outputs[0]}); e=r_.color_ramp.elements; e[0].position=.30; e[0].color=(.075,.024,.008,1); e[1].position=.53; e[1].color=(.46,.45,.42,1); x=e.new(.41); x.color=(.33,.105,.022,1); x=e.new(.475); x.color=(.32,.20,.11,1); n.su('Base Color',r_.outputs[0]); q_=n('ShaderNodeValToRGB',{0:g.outputs[0]}); e=q_.color_ramp.elements; e[0].position=.47; e[0].color=(0,0,0,1); e[1].position=.54; e[1].color=(.9,.9,.9,1); n.su('Metallic',q_.outputs[0])
    w1=n('ShaderNodeTexWave',{'Vector':tc,'Scale':20.},wave_type='BANDS',bands_direction='DIAGONAL'); mp=n('ShaderNodeMapping',{'Vector':tc,'Rotation':(0,math.pi/2,0)}); w2=n('ShaderNodeTexWave',{'Vector':mp.outputs[0],'Scale':20.},wave_type='BANDS',bands_direction='DIAGONAL'); mx=n('ShaderNodeMath',{0:w1.outputs[0],1:w2.outputs[0]},operation='MULTIPLY'); s_=n('ShaderNodeMath',{0:mx.outputs[0],1:g.outputs[0]},operation='ADD'); b=n('ShaderNodeBump',{'Height':s_.outputs[0],'Strength':.8,'Distance':.012}); n.su('Normal',b.outputs[0])
    for i in ('flex_bc','flex_bc.dado'):
        for o in Z.O[i]:
            for s in o.material_slots: s.link='OBJECT'; s.material=ru
    vr,_=mat('verderame_e',c=(.10,.36,.30),r=.95); anello_storto('flex_vecchio',vr,1.32,103.9,25,.16,.8,5,-12.)
    return dict(n=1,anim=lambda f: None,camp=20,lastra=88)
@ripresa
def er_boiler_no(): return e_boiler(True)
@ripresa
def er_boiler_si(): return e_boiler(False)

# ---------- LA LAVATRICE (da dietro) ----------
C_ELAVA=((36,92,232),(-3,33.5,60),40,9,(-14,40,80))
def dove_e(Z,su=('',)):
    bpy.context.view_layer.update()
    for i in sorted(Z.P):
        L=[o for o in Z.O[i] if not o.hide_render]
        if L and i.startswith(su): B=[in_cm(o.matrix_world@Vector(c)) for o in L for c in o.bound_box]; print('SCATOLA',i,[round(min(b[k] for b in B),1) for k in range(3)],[round(max(b[k] for b in B),1) for k in range(3)])
def e_lavatrice(male):
    carica_e('H03/riprese.py'); Z=lavanderia(C_ELAVA,cas=male); bpy.context.view_layer.update(); o0=[o for o in Z.O['lavatrice'] if not o.hide_render][0]
    if male:
        S=[i for i in Z.P if i in ('lavatrice','lav.dado','lav.filtrino','lav.valvola','lav.scarico','lav.sportello','lav.filtro')]; b=[in_cm(o0.matrix_world@Vector(c)) for c in o0.bound_box]; g=[q for q in b if q[1]<2]; sx=min(g,key=lambda q:q[0]); dx=max(g,key=lambda q:q[2]); dx2=max(g,key=lambda q:q[0]); print('PIEDI',[tuple(round(float(c),1) for c in q) for q in g]); a=math.degrees(math.asin(3.0/60.)); ruota_e(Z,S,(sx[0],0,sx[2]),a,(0,0,0),'Y'); bpy.context.view_layer.update()
        le=legno_c('zep',(.42,.27,.14),(.56,.38,.21),0,.6,.12) if 'legno_c' in globals() else mat('zep',c=(.46,.30,.16),r=.7)[0]
    Mw=o0.matrix_world.copy(); inv=Mw.inverted(); q=inv@v3(-39.6,78,96.2); sy=1 if q.z>0 else -1; yb=max(c[2] for c in o0.bound_box) if sy>0 else min(c[2] for c in o0.bound_box); nn=(Mw.to_3x3()@Vector((0,0,sy))).normalized()
    ac,_=mat('bull_e',c=(.50,.49,.46),m=1.,r=.33); ros,_=mat('dist_e',c=(.62,.035,.02),r=.42,coat=.1); tp,_=mat('tappo_b',c=(.80,.80,.79),r=.4)
    for x in (-.62,.62):
        for z in (.36,-.46):
            p=Mw@Vector((x*max(c[0] for c in o0.bound_box),z*max(c[1] for c in o0.bound_box),yb)); R_=nn.to_track_quat('Z','Y').to_matrix().to_4x4(); f=(1. if male else 1.)
            for nome,pr,m,k in ((('bullone_e',[(2.3,-.2),(2.3,.7),(1.9,1.1),(1.25,1.15)],ros,48),('bullone_e',[(1.75,1.12),(1.75,1.36),(.9,1.36)],ac,48),('bullone_e',[(1.12,1.36),(1.12,2.25),(.95,2.4),(.001,2.42)],ac,6)) if male else (('tappo_b',[(2.1,.1),(2.1,.86),(1.85,1.02),(.001,1.05)],tp,40),)):
                o=cil_e(nome,pr,m,k); o.matrix_world=Matrix.Translation(p)@R_; [f_.__setattr__('use_smooth',False) for f_ in o.data.polygons] if k==6 else None
    if not male: return dict(n=1,anim=lambda f: None,camp=20,lastra=88)
    [Z.mostra(i,False) for i in ('tubo_scarico_lav','tubo_carico','lav.cavo','lav.spina') if i in Z.P]
    Z.mostra('tubo_carico.dado',True); dg=bpy.context.view_layer; dg.update(); B=lambda i: Vector([sum(c)/8 for c in zip(*[in_cm(o.matrix_world@Vector(c)) for o in Z.O[i][:1] for c in o.bound_box])]); s0=B('lav.scarico'); d0=B('lav.dado'); n_=Vector((nn.x,nn.z,-nn.y))
    gr,_=mat('tubo_g',c=(.34,.35,.37),r=.45,coat=.1); p1=s0+n_*3.; tubo_vario('scarico_e',[tuple(s0),tuple(p1),(5.5,52,100),(9.8,37,96),(14.6,27.0,91),(17.6,41.0,88.0),(19.8,27.0,84.0),(26,28,75),(33,31,65),(44,38,56),(56,49,41),(68,65,27),(76,82,16),(81,88,11)],[1.2]*4+[1.22,1.05,.50,1.05]+[1.2]*7,gr,24,0,1,.28)
    bi,_=mat('tubo_bi',c=(.74,.74,.72),r=.42,coat=.1); J=(8.0,17.5,83.0); tubo_vario('carico_e',[tuple(d0),tuple(d0+n_*4),(-43,69,111),(-45.5,52,115),(-38,33,115),(-20,21,106),(-3,18.5,92.5),J],[.95,.95],gr,22,0,1,.7); tubo_vario('carico_e',[J,(16,14.5,71),(26,14.3,57),(37,17,41),(47,25,27),(55,40,13),(58,56,6),(57.9,72.2,4.4)],[.95,.95],bi,22,0,1,.7)
    na,n=mat('nastro_e',c=(.30,.31,.32),m=.35,r=.38,coat=.1); g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':22.,'Detail':5.}); b_=n('ShaderNodeBump',{'Height':g.outputs[0],'Strength':.35,'Distance':.01}); n.su('Normal',b_.outputs[0]); tubo_vario('nastro_l',[(1.5,20.0,90.2),(4.8,18.5,86.6),J,(11.2,16.2,78.2),(13.8,15.1,74.4)],[1.12,1.55,1.45,1.72,1.5,1.62,1.15],na,26,.05,4,.6)
    cavo_e('cavo_l',[(1.6,71.5,79.0),(4.2,66,80.5),(6.0,45,74),(8.5,18,58),(14,4.5,40),(19.5,3.2,30.5),(22.5,6.6,26.6)],.36,(.72,.72,.70))
    q=Mw@Vector((max(c[0] for c in o0.bound_box)*(.86 if (Mw@Vector((1,0,0))-Mw@Vector((0,0,0))).x>0 else -.86),min(c[1] for c in o0.bound_box),yb*.80)); q=in_cm(q); z_=scatola('zeppa_e',v3(q[0],max(.2,q[1]/2),q[2]),(1.3,1.9,max(.4,q[1])*K*1.0),le,.02); z_.rotation_euler=(0,0,math.radians(17)); z_['nome']='zeppa_e'
    return dict(n=1,anim=lambda f: None,camp=20,lastra=88)
@ripresa
def er_lavatrice_no(): return e_lavatrice(True)
@ripresa
def er_lavatrice_si(): return e_lavatrice(False)

# ---------- IL MURO APERTO ----------
C_EMUR=((44,80,124),(13.5,62.5,0),45,11,(0,60,-2))
def corrugato_t(nome,L,r,m,passo=.012,giro=.55,s=.5,k=22):
    V=curva([v3(*q) for q in L],passo,s); d=0.; R=[]
    for i,q in enumerate(V):
        if i: d+=(Vector(q)-Vector(V[i-1])).length/K
        R.append(r*(1+.10*math.copysign(abs(math.sin(2*math.pi*d/giro))**.6,math.sin(2*math.pi*d/giro)))*K)
    o=tubo(V,R,k,m,nome); o['nome']=nome; return o
def macerie_e(cx,cz,R,n,h,y0=0.,seme=5,nome='macerie_e'):
    ml,_=mat('sch_0_9',c=(.50,.19,.09),r=.95); mi,_=mat('sch_1_9',c=(.55,.52,.47),r=.95); rg=np.random.default_rng(seme)
    for i in range(n):
        a=rg.uniform(0,6.28); r=R*rg.uniform(0,1)**.62; k=1-r/R; g=grumo(rg.uniform(.05,.12)+.20*k*rg.random(),i*1.37,'macerie'); g.data.materials[0]=ml if rg.random()<.55 else mi; g.location=v3(cx+1.25*r*math.cos(a),y0+.4+h*k*k*rg.uniform(.2,1),cz+.72*r*math.sin(a)); g.rotation_euler=tuple(rg.uniform(0,6,3)); g.hide_render=False; g['nome']=nome
def e_muro(male):
    carica_e('C07/riprese.py'); globals()['tubi7']=lambda: None; P=muro7(C_EMUR,um=.40 if male else None); z=[o for o in bpy.data.objects if o.get('nome') in ('tubo_freddo','tubo_caldo')]; print('TUBI',[(o.name,[round(float(c),1) for c in in_cm(o.matrix_world.translation)]) for o in z][:6])
    if not male:
        posa_t(guaina(20,115,BLU,nome='tubo_freddo'),PX_F); posa_t(guaina(20,115,ROS,nome='tubo_caldo'),PX_C); return dict(n=1,anim=lambda f: None,camp=20,lastra=88)
    a=guaina(20,54,BLU,nome='tubo_freddo'); posa_t(a,PX_F); posa_t(guaina(68,115,BLU,nome='tubo_freddo'),PX_F); bpy.context.view_layer.update(); L_=a if isinstance(a,(list,tuple)) else [a]; b=[in_cm(o.matrix_world@Vector(c)) for o in L_ if hasattr(o,'bound_box') for c in o.bound_box]; zf=(min(q[2] for q in b)+max(q[2] for q in b))/2; print('GUAINA z',zf,PX_F,PX_C)
    bi,_=mat('multi_e',c=(.80,.80,.78),r=.35,coat=.15); tubo_vario('tubo_freddo',[(PX_F,50,zf),(PX_F,72,zf)],[1.0,1.0],bi,28)
    ra,n=mat('rame_e',c=(.66,.30,.16),m=1.,r=.30); g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':4.,'Detail':6.}); q=n('ShaderNodeValToRGB',{0:g.outputs[0]}); e=q.color_ramp.elements; e[0].color=(.30,.12,.06,1); e[1].color=(.72,.34,.19,1); e[0].position=.35; e[1].position=.62; n.su('Base Color',q.outputs[0]); tubo_vario('tubo_nudo',[(PX_C,18,zf),(PX_C,116,zf)],[1.1,1.1],ra,32)
    na,n=mat('nastro_e',c=(.30,.31,.32),m=.35,r=.38,coat=.1); g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':22.,'Detail':5.}); b_=n('ShaderNodeBump',{'Height':g.outputs[0],'Strength':.35,'Distance':.01}); n.su('Normal',b_.outputs[0]); tubo_vario('toppa_e',[(PX_F,54.6,zf),(PX_F,57,zf),(PX_F+.1,59.5,zf),(PX_F,61.5,zf+.1),(PX_F,64,zf),(PX_F,67.2,zf)],[1.15,1.95,2.15,1.85,2.2,2.0,1.2],na,30,.06,3,.8)
    ac,_=mat('fasc_e',c=(.60,.60,.58),m=1.,r=.26)
    for y in (57.2,63.6): o=cil_e('toppa_e',[(2.08,0),(2.32,.02),(2.32,1.1),(2.08,1.12)],ac,56,True); o.matrix_world=Matrix.Translation(v3(PX_F,y,zf)); s=scatola('toppa_e',v3(PX_F+.9,y+.55,zf+2.45),(.17,.09,.13),ac,.02); s['nome']='toppa_e'; V,F=tornio([(.001,.0),(.045,.0),(.045,.05),(.001,.05)],6); v=oggetto('toppa_e',[(w,u,h) for u,h,w in V],F,ac); v.location=v3(PX_F+2.0,y+.55,zf+2.45); v['nome']='toppa_e'
    co,_=mat('corr_e',c=(.10,.105,.11),r=.42,coat=.1); xc=PX_F-3.3; corrugato_t('corrugato_e',[(xc-1.2,116,zf+.2),(xc-.4,84,zf+.4),(xc+.1,72,zf+.8),(xc+.1,63,zf+1.0),(xc-.2,59.0,zf+1.3)],1.05,co)
    for k,c in enumerate(((.20,.075,.03),(.05,.16,.55),(.42,.50,.03))): m,_=mat('filo_e%d'%k,c=c,r=.4,coat=.2); d=(k-1)*.42; tubo_vario('corrugato_e',[(xc-.2+d*.6,60.5,zf+1.3),(xc-.3+d,57.4,zf+1.5+.2*k),(xc-1.0+d*2.7,54.0,zf+2.3-.3*k),(xc-.5+d*2.2,50.2,zf+1.9),(xc+.2+d,45.6,zf+.5)],[.24,.24],m,12)
    e,O,g=specchio2(); e.matrix_world=Matrix.Translation(v3(45,111,0))@Matrix.Rotation(math.radians(-4.5),4,'Y'); 

    X,Y=griglia7(); H1,n1,n2=prima7(X,Y); lim=49.5+5.0*(n1)+1.6*np.sin(X*.55)+.10*X; k=np.clip((lim-Y)/1.6,0,1); k=k*k*(3-2*k); H0=fondo7(P,X,Y); H=np.where(k<=0,H0-.6,H0*(1-k)+(H1+.35)*k+.55*np.exp(-((Y-lim+1.2)/1.1)**2)*(k>0)); M=Campo(-20.05,20.05,39.95,80.05,.22,m_malta('malta_e'),'malta_e'); M.metti(H,COL_F*(1+.22*n2[...,None]+.16*n1[...,None])); M.o['nome']='malta_e'
    aq=acqua(nome='acqua_e') if 'acqua' in globals() else None; bpy.context.view_layer.update(); T=bvh_mondo([o for o in bpy.data.objects if o.get('nome') in ('tubo_freddo','toppa_e','malta_e') and o.type=='MESH' and not o.hide_render]); r=Rivolo([(PX_F+1.0+.3*math.sin(y*.7),y,zf+9) for y in np.linspace(58.2,40.5,40)],T,.62,.16,m=aq,nome='acqua',verso=(PX_F,54,60),onde=1.); r.posa(0,1.)
    for x_,y_,q_ in ((PX_F+1.3,56.4,.30),(PX_F-.4,56.6,.24),(PX_F+.5,53.0,.26)): g=goccia_mesh('acqua'); h=T.ray_cast(v3(x_,y_,zf+9),Vector((0,1,0)),20*K)[0]; g.location=v3(x_,y_,(-h.y/K if h else zf+2)+.06); g.scale=(q_*K,q_*K,q_*1.35*K); g.data.materials.clear() if aq else None; g.data.materials.append(aq) if aq else None; g['nome']='acqua'
    return dict(n=1,anim=lambda f: None,camp=20,lastra=88)
@ripresa
def er_muro_no(): return e_muro(True)
@ripresa
def er_muro_si(): return e_muro(False)

# ---------- IL WC ----------
C_EWC=((122,62,118),(2,22,24),50,11,(0,24,24))
def bordo_e(nome,O,m,largo,alto,rum=0.,seme=3,salta=None,y0=2.5,n=260,k=9,fuori=0.):
    from scipy.spatial import ConvexHull; bpy.context.view_layer.update(); Q=np.array([in_cm(o.matrix_world@v.co) for o in O for v in o.data.vertices if in_cm(o.matrix_world@v.co)[1]<y0])[:,[0,2]]; H=Q[ConvexHull(Q).vertices]; H=np.r_[H,H[:1]]; d=np.r_[0,np.cumsum(np.hypot(*np.diff(H,axis=0).T))]; s=np.linspace(0,d[-1],n,endpoint=False); C=np.c_[np.interp(s,d,H[:,0]),np.interp(s,d,H[:,1])]; T=np.roll(C,-1,0)-np.roll(C,1,0); T/=np.hypot(*T.T)[:,None]; N=np.c_[T[:,1],-T[:,0]]; c=C.mean(0); N*=np.sign(((C-c)*N).sum(1))[:,None]; rg=np.random.default_rng(seme); f=rg.uniform(0,6.28,(2,7)); on=lambda q: sum(np.sin((j+2)*2.1*math.pi*2*np.arange(n)/n+f[q][j])/(j+1.) for j in range(7))/2.2; W=largo*(1+rum*on(0)); A=alto*(1+rum*on(1)); V=[];F=[]
    for i in range(n):
        for j in range(k): a=math.pi/2*j/(k-1); r=fuori-.25+(W[i]+.25)*(1-math.sin(a)**.8); y=A[i]*(1-math.cos(a)**.8)+(.18*rum*math.sin(i*1.9+j*2.3) if 0<j<k-1 else 0); V.append(tuple(v3(C[i,0]+N[i,0]*r,max(.01,y),C[i,1]+N[i,1]*r)))
    for i in range(n):
        if salta and salta(*C[i]): continue
        for j in range(k-1): q=(i+1)%n; F.append((i*k+j,q*k+j,q*k+j+1,i*k+j+1))
    o=oggetto(nome,V,F,m,True); o['nome']=nome; return o
def e_wc(male):
    carica_e('F05/riprese.py'); Z=bagno_f05(C_EWC); V=[o for o in Z.O['t.vaso'] if o.type=='MESH' and not o.hide_render]; si,_=mat('silicone_b',c=(.86,.86,.84),r=.3,coat=.3,sss=.15)
    if not male: bordo_e('silicone_b',V,si,.75,.62,.04,2,lambda x,z: z<16); return dict(n=1,anim=lambda f: None,camp=20,lastra=88)
    muovi_vaso(Z,0,5.5); [Z.muovi(i,su=(0,0,5.5)) for i in ('t.vite_dx','t.vite_sx') if i in Z.P and Z.P[i].parent is None]; bpy.context.view_layer.update()
    ce,n=mat('cemento_e',c=(.36,.345,.32),r=.95); g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':14.,'Detail':10.,'Roughness':.75}); q=n('ShaderNodeValToRGB',{0:g.outputs[0]}); e=q.color_ramp.elements; e[0].color=(.20,.19,.175,1); e[1].color=(.47,.455,.42,1); e[0].position=.32; e[1].position=.68; n.su('Base Color',q.outputs[0]); b=n('ShaderNodeBump',{'Height':g.outputs[0],'Strength':.7,'Distance':.03}); n.su('Normal',b.outputs[0]); bordo_e('cemento_e',V,ce,3.5,3.5,.24,5)
    na,n=mat('nastro_e',c=(.30,.31,.32),m=.35,r=.38,coat=.1); g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':22.,'Detail':5.}); b_=n('ShaderNodeBump',{'Height':g.outputs[0],'Strength':.35,'Distance':.01}); n.su('Normal',b_.outputs[0]); tubo_vario('nastro_wc',[(0,18,1.2),(0,18,2.6),(0,18.05,5.0),(0,17.95,7.4),(0,18,10.2),(0,18,12.6)],[5.8,6.3,6.75,6.45,6.9,6.6,6.1],na,48,.03,6,.8)
    c=Vector((0,42,22)); [Z.libera(i) for i in ('t.sedile',) if Z.P['t.sedile'].parent is not None]; M=Z.P['t.sedile'].matrix_world.copy(); Z.P['t.sedile'].matrix_world=Matrix.Translation(v3(*c))@Matrix.Rotation(math.radians(15),4,'Z')@Matrix.Translation(-v3(*c))@M; bpy.context.view_layer.update()
    ne,_=mat('crepa_e',c=(.05,.042,.036),r=.9); T=bvh_mondo(V); rg=np.random.default_rng(11); z0=45.5
    def linea(P,r): L=[]; [L.extend([(np.interp(u,[0,1],[a[0],b[0]])+rg.normal(0,.10),np.interp(u,[0,1],[a[1],b[1]])+rg.normal(0,.10),np.interp(u,[0,1],[a[2],b[2]])+rg.normal(0,.10)) for u in np.linspace(0,1,7,endpoint=False)]) for a,b in zip(P,P[1:])]; w=Rivolo(L,T,r,.010,m=ne,nome='crepa_e',verso=(90,30,60),onde=0.); w.posa(0,1.); return w
    linea([(13,5.4,z0),(13,9.5,z0-1.6),(13,13.4,z0+.7),(13,18.2,z0-1.4),(13,22.6,z0+.6),(13,27.5,z0-2.3)],.085); linea([(13,13.4,z0+.7),(13,15.8,z0+3.6),(13,18.6,z0+5.2)],.06); linea([(13,4.6,z0),(13,4.0,z0-3.4),(13,4.9,z0-6.6)],.065)
    return dict(n=1,anim=lambda f: None,camp=20,lastra=88)
@ripresa
def er_wc_no(): return e_wc(True)
@ripresa
def er_wc_si(): return e_wc(False)

# ---------- DENTRO LA CASSETTA ----------
def e_cassetta(male):
    carica_e('F01/riprese.py'); Z,_=bagno_wc(CW_SOPRA,coperchio=False,pulsante=False); torcia_luce((92,130,40),(82,58,8),26)
    if not male: return dict(n=1,anim=lambda f: None,camp=20,lastra=88)

    m,n=mat('mattone_e',c=(.42,.13,.055),r=.92); tc=n('ShaderNodeTexCoord').outputs['Object']; g=n('ShaderNodeTexNoise',{'Vector':tc,'Scale':10.,'Detail':10.,'Roughness':.72}); q=n('ShaderNodeValToRGB',{0:g.outputs[0]}); e=q.color_ramp.elements; e[0].color=(.24,.065,.028,1); e[1].color=(.56,.21,.095,1); e[0].position=.33; e[1].position=.66; n.su('Base Color',q.outputs[0]); b=n('ShaderNodeBump',{'Height':g.outputs[0],'Strength':.8,'Distance':.03}); n.su('Normal',b.outputs[0])
    o=scatola('mattone_e',v3(96.6,55.0,8.2),(1.17,.54,2.46),m,.035); o.rotation_euler=(0,math.radians(1.5),math.radians(9)); o['nome']='mattone_e'; s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=4; s.subdivision_type='SIMPLE'; tx=bpy.data.textures.new('rovina_m','CLOUDS'); tx.noise_scale=.09; d=o.modifiers.new('d','DISPLACE'); d.texture=tx; d.strength=.07; d.mid_level=.55; d.texture_coords='LOCAL'; rg=np.random.default_rng(4)
    for i in range(46): g=grumo(rg.uniform(.05,.20)*(1 if i%5 else 1.7),i*1.31,'briciole') if 'grumo' in globals() else None; g.data.materials.clear(); g.data.materials.append(m); g.location=v3(rg.uniform(88.5,102.2),42.75+rg.uniform(0,.15),rg.uniform(2.4,13.8)); g.rotation_euler=tuple(rg.uniform(0,6,3)); g.hide_render=False; g['nome']='mattone_e'

    ta,_=mat('tavoletta_e',c=(.05,.62,.55),r=.5,sss=.1); c=cil_e('tavoletta_e',[(2.75,0),(2.9,.3),(2.8,1.9),(2.4,2.3),(.001,2.4)],ta,64,True); c.matrix_world=Matrix.Translation(v3(77.2,42.5,5.4))@Matrix.Rotation(math.radians(5),4,'X'); ve=acqua(sporca=.13,nome='acqua_verde',tinta=(.50,.93,.86))
    for w in Z.O['wc.acqua_cassetta']:
        for s in w.material_slots: s.link='OBJECT'; s.material=ve

    su,n=mat('sughero_e',c=(.50,.31,.16),r=.9); g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':26.,'Detail':8.}); q=n('ShaderNodeValToRGB',{0:g.outputs[0]}); e=q.color_ramp.elements; e[0].color=(.22,.11,.05,1); e[1].color=(.60,.40,.22,1); e[0].position=.36; e[1].position=.56; n.su('Base Color',q.outputs[0]); c=cil_e('sughero_e',[(1.10,-1.2),(1.42,1.9),(1.34,2.05),(.001,2.05)],su,48,True); c.matrix_world=Matrix.Translation(v3(85.0,69.7,8.0))@Matrix.Rotation(math.radians(4),4,'Y')

    sp,n=mat('spago_e',c=(.62,.50,.33),r=.95); w1=n('ShaderNodeTexWave',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':60.},wave_type='BANDS',bands_direction='DIAGONAL'); b=n('ShaderNodeBump',{'Height':w1.outputs[0],'Strength':.7,'Distance':.008}); n.su('Normal',b.outputs[0]); cx,cz=70.5,8.0; r=.20
    for a in (.35,1.95): L=[(cx+3.12*math.cos(t)*math.cos(a),62.0+3.55*math.sin(t),cz+3.12*math.cos(t)*math.sin(a)) for t in np.linspace(0,2*math.pi,40)]; tubo_vario('spago_e',L,[r,r],sp,12,.04,3)
    for j,x in enumerate((68.4,68.9,69.4)): L=[(x+.05*math.sin(3*t),72.0+1.92*math.sin(t),cz+1.92*math.cos(t)) for t in np.linspace(0,2*math.pi,34)]; tubo_vario('spago_e',L,[r,r],sp,12,.04,5+j)
    tubo_vario('spago_e',[(69.6,65.6,cz+.4),(69.3,68.0,cz+1.7),(68.9,70.4,cz+2.0),(68.9,73.0,cz+1.8)],[r,r],sp,12); tubo_vario('spago_e',[(68.9,73.9,cz+.6),(69.6,74.3,cz+1.6),(70.8,73.7,cz+2.9),(71.6,72.2,cz+3.3)],[r,r],sp,12); tubo_vario('spago_e',[(68.9,73.9,cz+.6),(68.0,74.5,cz+1.7),(66.9,74.0,cz+3.1)],[r,r],sp,12); tubo_vario('spago_e',[(68.6,73.9,cz+.3),(68.9,74.35,cz+.7),(69.3,73.9,cz+1.0)],[.42,.5,.42],sp,14,.05)
    return dict(n=1,anim=lambda f: None,camp=20,lastra=88)
@ripresa
def er_cassetta_no(): return e_cassetta(True)
@ripresa
def er_cassetta_si(): return e_cassetta(False)
