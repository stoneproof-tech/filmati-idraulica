
for _p in ('/home/claude/corso/lezioni/A05/riprese.py','/home/claude/corso/lezioni/comuni/casa.py'): exec(compile(open(_p).read(),_p,'exec'),globals())
class Quadrante12p(Quadrante15): MAX=6.
@ripresa
def a04_casa(): casa(); cantina_c(); return dict(n=1,anim=lambda f:None,camp=22,lastra=92)
@ripresa
def a04_fredda():
    casa(); cantina_c(); F=fredda_c().perline(2.4); F.metti(0)
    def anim(f): k=fra(min(96,max(4,f)),4,96); F.metti(k); F.corri(f*.22,k)
    return dict(n=120,anim=anim,camp=10,lastra=56,mobili=F.oggetti,mar=.02)
@ripresa
def a04_calda():
    casa(); cantina_c(); F=fredda_c(); F.metti(1); C=calda_c().perline(2.4); C.metti(0)
    def anim(f): k=fra(min(84,max(4,f)),4,84); C.metti(k); C.corri(f*.22,k)
    return dict(n=108,anim=anim,camp=10,lastra=56,mobili=C.oggetti,mar=.02)
@ripresa
def a04_scarichi():
    casa(); cantina_c(); F=fredda_c(); F.metti(1); C=calda_c(); C.metti(1); S=scarichi_c().perline(2.8,.34); S.metti(0)
    def anim(f): k=fra(min(92,max(4,f)),4,92); S.metti(k); S.corri(f*.26,k); [setattr(o,'hide_render',True) for o in S.p[-1][2]]
    return dict(n=118,anim=anim,camp=10,lastra=56,mobili=S.oggetti,mar=.02)
def tutto4(cam=C_CASA): casa(cam); cantina_c(); F=fredda_c(); F.metti(1); C=calda_c(); C.metti(1); S=scarichi_c(); S.metti(1); return F,C,S
@ripresa
def a04_tutto(): tutto4(); return dict(n=1,anim=lambda f:None,camp=24,lastra=94)
@ripresa
def a04_aria():
    F,C,S=tutto4(((13,30,74),(4.5,20.5,3),38,12,(5.6,20,1))); A_=[]; m,_=mat('aria4',c=(.72,.86,.95),r=.3); m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(.6,.8,1,1); m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.7
    for i in range(6): V=[(-.16,0,0),(.16,0,0),(.16,0,-1.1),(.42,0,-1.1),(0,0,-1.9),(-.42,0,-1.1),(-.16,0,-1.1)]; o=oggetto('aria4',[(x*K,y*K+d,z*K) for d in (-.006,.006) for x,y,z in V],[tuple(range(7)),tuple(range(13,6,-1))]+[(j,j+7,(j+1)%7+7,(j+1)%7) for j in range(7)],m,False); o['nome']='aria4'; A_.append(o)
    def anim(f):
        for i,o in enumerate(A_): y=38.4-((i*3.6+f*.20)%21.6); o.location=v3(XC,y,ZS+1.3); o.hide_render=y<14.5
    return dict(n=70,anim=anim,camp=10,lastra=56,mobili=A_,mar=.03)
@ripresa
def a04_pressione():
    tutto4(); a=Quadrante12p((-29.6,-5.6,10.4),4.5,'man_basso'); a.metti(3.0); b=Quadrante12p((-29.6,16.4,10.4),4.5,'man_alto'); b.metti(2.4); [Percorso([(0,1,[(-29.6,y,8.6),(-21.8,y,8.6),(-21.8,y,ZT_),(-21.8,y1,ZT_),(RF,y1,ZT_)])],(.55,.40,.16),r=.17,nome='presa_man').metti(1) for y,y1 in ((-5.6,YCT),(16.4,16.4))]; return dict(n=1,anim=lambda f:None,camp=22,lastra=92)
@ripresa
def a04_tubi():
    banco_b(((1.5,16,45),(1.5,-3.2,0),44,11,(1,-4,1)),False); D=mats_tubo(); gr,_=mat('pp4',c=(.36,.37,.38),r=.45); lbl,_=mat('nero12',c=(.02,.02,.02),r=.5); T=[]
    def tubo4(x,r,s,m,nome,t,L=9.0,h=1.1): o=cil(nome,[(r-s,-L/2),(r,-L/2),(r,L/2),(r-s,L/2)],m,72,True); o.matrix_world=Matrix.Translation(v3(x,-9+r,1.5))@Matrix.Rotation(math.radians(8),4,'Z')@Matrix.Rotation(math.pi/2,4,'X'); o['nome']=nome; ca=scatola('cartello4',v3(x,-8.93,8.6),(.36,.22,.01),mat('carta4',c=(.88,.87,.82),r=.8)[0],.003); ca['nome']='cartello4'; T.append(testo12(t,h*K,lbl,Matrix.Translation(v3(x,-8.86,8.6)),'cartello4'))
    tubo4(-9.6,1.0,.2,D['bianco'],'tubo15','20'); tubo4(-5.4,2.0,.18,gr,'scarico_40','40'); tubo4(.2,2.5,.18,gr,'scarico_50','50'); tubo4(9.4,5.5,.27,gr,'scarico_110','110'); a=cil('tubo15',[(.835,-4.52),(.865,-4.52),(.865,4.52),(.835,4.52)],D['inox'],56,True); a.matrix_world=Matrix.Translation(v3(-9.6,-8.0,1.5))@Matrix.Rotation(math.radians(8),4,'Z')@Matrix.Rotation(math.pi/2,4,'X'); a['nome']='tubo15'; return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
@ripresa
def a04_facciata():
    casa(); cantina_c(); F_=m_muro_c('facciata4',(.74,.60,.42)); bi,_=mat('infisso4',c=(.82,.81,.78),r=.35,coat=.3); ve,_=mat('vetro4',c=(.05,.075,.10),r=.06,coat=.8); da=m_muro_c('davanzale4',(.60,.58,.54)); pe=legno_c('persiana4',(.05,.13,.10),(.08,.19,.15),0,.45,.2); po=legno_c('porta4',(.13,.055,.025),(.24,.11,.05),0,.35,.3); te=m_terra(); er=m_muro_c('erba4',(.055,.13,.028)); [setattr(o,'hide_render',False) for o in bpy.data.objects if o.get('nome')=='tetto']
    FI=[(-7.2,-1.2,3.6,9.0),(12.6,18.2,4.0,9.0),(-20.2,-16.2,15.2,20.6),(-6.6,-2.2,15.6,20.6),(12.6,18.2,15.2,20.6)]; PO=(-20.0,-15.6,.15,8.9); BU=FI+[PO]
    cu=bpy.data.curves.new('facciata4','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=.45*K; cu.materials.append(F_)
    for q in [(-23.6,23.6,-.5,24.2)]+BU: z=cu.splines.new('POLY'); z.points.add(3); z.use_cyclic_u=True; [setattr(t,'co',(x*K,y*K,0,1)) for t,(x,y) in zip(z.points,((q[0],q[2]),(q[1],q[2]),(q[1],q[3]),(q[0],q[3])))]
    fo=bpy.data.objects.new('facciata',cu); bpy.context.scene.collection.objects.link(fo); fo.matrix_world=Matrix.Translation(v3(0,0,ZF+.45))@Matrix.Rotation(math.pi/2,4,'X'); fo['nome']='facciata'
    for a,b,c,d in FI:
        scat('finestra4',a,b,c,d,ZF+.05,ZF+.15,ve,.0); m_=(a+b)/2
        for q in ((a,a+.35,c,d),(b-.35,b,c,d),(m_-.18,m_+.18,c,d),(a,b,c,c+.35),(a,b,d-.35,d)): scat('finestra4',*q,ZF+.15,ZF+.40,bi,.05)
        scat('finestra4',a-.6,b+.6,c-.55,c-.02,ZF+.3,ZF+1.5,da,.08); l=(b-a)/2-.1
        for x0,x1 in ((a-l-.15,a-.15),(b+.15,b+l+.15)):
            scat('persiana4',x0,x1,c,d,ZF+.9,ZF+1.12,pe,.05); [scat('persiana4',x0+.2,x1-.2,c+.35+i*.42,c+.55+i*.42,ZF+1.10,ZF+1.22,pe,.03) for i in range(int((d-c-.7)/.42))]
    a,b,c,d=PO; scat('porta4',a,b,c,d,ZF+.1,ZF+.45,po,.05); [scat('porta4',a+.4+k*2.05,a+1.95+k*2.05,c+.6+j*4.1,c+4.1+j*4.0,ZF+.45,ZF+.58,po,.10) for k in (0,1) for j in (0,1)]; scat('gradino4',a-.7,b+.7,-.45,.15,ZF+.2,ZF+2.6,da,.1)
    scat('terra',-23.6,23.6,-14.4,-.5,ZF-.3,ZF+.02,te,.0); return dict(n=1,anim=lambda f:None,camp=22,lastra=92)
