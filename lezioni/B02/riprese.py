
for _p in ('/home/claude/corso/lezioni/B01/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
def m_teflon(): return mat('teflon_b',c=(.88,.88,.87),r=.42,sss=.15,coat=.15)[0]
def nastro2(k=1.,libero=False,verso=1,**kk): A=Nastro(m_teflon(),verso=verso,**kk); A.metti(k,libero); return A
@ripresa
def b02_banco():
    base1(((7,24,44),(4.2,-3.0,2),46,9,(3,-2,3))); V=Valvola_b(); V.E.matrix_world=Matrix.Translation(v3(10.5,-7.2,6))@Matrix.Rotation(.35,4,'Z'); O,E=rotolo_b(); E.matrix_world=Matrix.Translation(v3(3.2,-8.2,8.5)); return dict(n=1,anim=lambda f:None,camp=16,lastra=76)
def dado_flex2(x,y,z):
    ni,_=mat('nichel',c=(.62,.58,.50),m=1.,r=.22); go,_=mat('gomma_n2',c=(.02,.02,.02),r=.55); in_,n=mat('treccia2',c=(.55,.56,.58),m=1.,r=.35); g=n('ShaderNodeTexCoord'); w=n('ShaderNodeTexWave',{'Vector':g.outputs['Object'],'Scale':18.0},wave_type='BANDS',bands_direction='DIAGONAL'); b=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.8,'Distance':.04}); n.su('Normal',b.outputs[0]); O=[cil('dado_flex',[(.83,.0),(1.18,.0),(1.26,.08),(1.26,1.25),(1.18,1.35),(.5,1.35)],ni,6,False,False),cil('dado_flex',[(.83,.0),(.83,.95),(.35,.95)][::-1],ni,48),cil('guarn_flex',[(.42,.62),(.80,.62),(.80,.86),(.42,.86)],go,48,True),cil('dado_flex',[(.55,1.35),(.55,2.2),(.62,2.3),(.62,3.6),(.52,3.65)],ni,40),cil('dado_flex',[(.52,3.6),(.52,9)],in_,40)]; [o.__setitem__('nome','guarn_flex' if i==2 else 'dado_flex') for i,o in enumerate(O)]; E=gruppo_t(O,None); E.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(-20),4,'Z')@Matrix.Rotation(math.radians(-90),4,'X'); return O
def codolo2(x,y,z):
    ot,_=mat('ottone_b',c=(.70,.50,.20),m=1.,r=.22); go,_=mat('gomma_n2',c=(.02,.02,.02),r=.55); in_=bpy.data.materials.get('treccia2'); O=[filetto_b('codolo10',0,1.5,.50,ot,passo=.10,prof=.06,cono=0.),cil('codolo10',[(.30,0),(.46,0)][::-1],ot,32),cil('codolo10',[(.50,1.5),(.40,1.52),(.40,1.72),(.50,1.74),(.60,1.74),(.60,1.9)],ot,6 if False else 40),cil('codolo10',[(.45,1.9),(.72,1.9),(.76,1.96),(.76,2.6),(.72,2.66),(.45,2.66)],ot,6,True,False),cil('codolo10',[(.46,2.66),(.46,9)],in_,40)]; g=cil('oring2',[(.50+.13*math.cos(t),1.62+.11*math.sin(t)) for t in np.linspace(0,2*math.pi,20)[:-1]],go,48,True); [o.__setitem__('nome','codolo10') for o in O]; g['nome']='oring2'; O.append(g); E=gruppo_t(O,None); E.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(24),4,'Z')@Matrix.Rotation(math.radians(-90),4,'X'); return O
@ripresa
def b02_tre():
    banco_b(((1.6,7.5,24.5),(1.0,-7.6,8.6),50,10,(1,-7.5,9.6)),False); T=tubo_ferro_b(-12,0); E=gruppo_t(T,None); [setattr(o,'matrix_basis',Matrix.Rotation(math.pi/2,4,'Y')) for o in T]; E.matrix_world=Matrix.Translation(v3(-6.4,-7.9,7.6))@Matrix.Rotation(math.radians(-68),4,'Z'); dado_flex2(1.4,-7.7,10.2); codolo2(7.8,-8.2,10); return dict(n=1,anim=lambda f:None,camp=18,lastra=80)
@ripresa
def b02_avvolgi():
    base1(((4.2,11,24),(1.2,-.1,0),50,8,(.9,.2,1))); A=nastro2(.0,True); O,E=rotolo_b()
    def anim(f):
        k=.02+.98*fra(min(118,max(6,f)),6,118); (x,y,z),th=A.metti(k,f<120,7.5); t=Vector((0,math.cos(th),-math.sin(th))); r=Vector((0,math.sin(th),math.cos(th))); p=Vector((x,y,z))-r*1.75; q=sm(fra(f,119,127)); p=p+Vector((3*q,4*q,7*q)); X=Vector((1,0,0)); M=Matrix.Translation(v3(*p))@Matrix.Rotation(math.pi/2,4,'Y')@Matrix.Rotation(-k*30,4,'Z'); E.matrix_world=M
    return dict(n=130,anim=anim,camp=8,lastra=56,mobili=[A.o]+O,mar=.02)
@ripresa
def b02_vicino(): base1(((2.4,5.6,11.5),(.85,.1,0),60,9,(.9,.6,.8))); nastro2(); return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
@ripresa
def b02_foro():
    base1(((13,5.5,13),(1.2,-.1,0),56,9,(1.7,0,.4))); A=nastro2(1,False,x0=1.98,x1=.4); m=m_teflon(); V=[]; nx,ny=18,14
    for j in range(ny):
        for i in range(nx): u,v=i/(nx-1)-.5,j/(ny-1); V.append(v3(1.78+.22*math.sin(v*2.4)+.10*math.sin(u*7+v*5),.62-1.55*v+.05*math.sin(u*9),.95*u+.12*math.sin(v*6)))
    o=oggetto('teflon',V,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],m); o['nome']='lembo2'; return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
@ripresa
def b02_mano():
    base1(B_M); nastro2(); V=Valvola_b()
    def anim(f):
        if f<28: e=1-sm(fra(f,2,26)); V.posa(1.76+11*e,0,2.5*e,3*e)
        else: filo_mano(V,f,30,84,1.76,AMANO,3.)
    return dict(n=92,anim=anim,camp=8,lastra=52,mobili=V.oggetti,mar=.03)
@ripresa
def b02_contrario():
    base1(B_M); A=nastro2(1,False,-1); V=Valvola_b(); m=m_teflon(); R=[]; rg=np.random.default_rng(4)
    for i in range(9): a=rg.uniform(0,6.28); L=[Vector((-.02+.16*math.sin(t*3+a)*t-.10*t,(1.12+.45*t*math.sin(t*2.2+a))*math.cos(a+t*1.3),(1.12+.45*t*math.sin(t*2.2+a))*math.sin(a+t*1.3)))*K for t in np.linspace(0,2.2,26)]; R.append(tubo(L,.028,6,m,'ricc2')); R[-1]['nome']='teflon'; R[-1].scale=(1,1,1)
    def anim(f):
        if f<14: e=1-sm(fra(f,0,12)); V.posa(1.76+9*e,0,2*e,2*e); [setattr(o,'hide_render',True) for o in R]
        else:
            t=filo_mano(V,f,16,84,1.76,AMANO-.1,3.4); x=1.76+(AMANO-.1-1.76)*t; A.metti(max(.02,1-.5*t),False)
            for i,o in enumerate(R): k=sm(fra(t,i*.08,i*.08+.35)); o.hide_render=k<.05; o.matrix_world=Matrix.Translation(v3(x-.05,0,0))@Matrix.Rotation(-t*8+i,4,'X')@Matrix.Diagonal((1+.8*k,.86+.25*k,.86+.25*k,1))
    return dict(n=92,anim=anim,camp=8,lastra=52,mobili=lambda f:V.oggetti+R+[A.o],mar=.03)
@ripresa
def b02_chiave():
    base1(((8,20,38),(2.6,1.5,0),46,8,(2,.5,.8))); nastro2(); V=Valvola_b(); A_,c=attrezzo('chiave_rullino'); T=[(16,34),(46,64),(76,94)]
    def anim(f): g=sum(sm(fra(f,a,b)) for a,b in T)/3; r=sum(sm(fra(f,b,b+12)) for a,b in T[:2]); v=1-sm(fra(f,2,14))+sm(fra(f,98,112)); x=AMANO+(FINE-AMANO)*g; V.posa(x,-198+198*g); chiave_x(c,x+.68,-78+198*g-66*r,(1*v,5*v,10*v))
    return dict(n=116,anim=anim,camp=8,lastra=52,mobili=V.oggetti+A_.oggetti('a.chiave_rullino'),mar=.03)
@ripresa
def b02_carta():
    base1(((7,16,32),(1.8,-.3,0),48,8,(1.2,0,.9))); nastro2(); V=Valvola_b(); V.posa(FINE,0); o,bagna_=carta1(); bagna_(-1)
    def anim(f): s=1-sm(fra(f,3,26)); a=.5*math.sin(max(0,f-28)*.14); o.location=v3(FINE-.2+8*s,-.4-3*s+.5*a,1.95+9*s); o.rotation_euler=(.12+.5*a,.05,.08); o.scale=(.36,.36,.36)
    return dict(n=54,anim=anim,camp=8,lastra=52,mobili=[o],mar=.03)
