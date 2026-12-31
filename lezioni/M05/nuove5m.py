
exec(compile(open('/home/claude/corso/lezioni/comuni/spaccato.py').read(),'spaccato.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/comuni/bagno_tagliato.py').read(),'bagno_tagliato.py','exec'),globals())
_evm=__import__('os').environ.get
ZTA=58.; YV5=94.; XV=-53.5; RP=5.2; LB=31.0; YTP=88.0
C5M=eval(_evm('CAM5M','((92,136,304),(3,57.2,36),50.5,11,(0,60,45))')); C5V=eval(_evm('CAM5V','((-8,128,150),(-30,84,40),50,11,(-35,90,40))')); C5S=eval(_evm('CAM5S','((-60,114,131),(-68.5,91.0,40),50,11,(-62,93,42))')); C5D=eval(_evm('CAM5D','((-59,107,97),(-56.2,91.6,40),50,11,(-57,93,42))'))
def mats5():
    D={}; D['ot']=mat('ott_v9',c=(.68,.52,.27),m=1.,r=.30)[0]; D['ac']=mat('acc_v9',c=(.60,.61,.62),m=1.,r=.24)[0]; D['zi']=mat('zinco_v9',c=(.60,.61,.62),m=1.,r=.34)[0]; D['go']=mat('gomma_v9',c=(.035,.033,.032),r=.55)[0]; D['pp']=mat('pp_v9',c=(.33,.34,.35),r=.45)[0]; D['ve']=m_serb9(); D['vc']=m_serb9('serb_c',(.085,.20,.15)); D['vt']=mat('serb_tg',c=(.30,.47,.38),r=.8)[0]
    m,n=mat('rame_v9',c=(.72,.33,.17),m=1.,r=.24); g=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':3.2,'Detail':7.}); q=n('ShaderNodeValToRGB',{0:g.outputs[0]}); e=q.color_ramp.elements; e[0].position=.36; e[0].color=(.44,.17,.085,1); e[1].position=.62; e[1].color=(.76,.36,.19,1); n.su('Base Color',q.outputs[0]); D['ra']=m
    m,n=mat('acq5',c=(.20,.46,.52),r=.05,spec=.6); n.su('Alpha',.36); n.su('Emission Color',(.16,.38,.44,1)); n.b.inputs['Emission Strength'].default_value=.10; D['aq']=m; m,n=mat('get5',c=(.62,.80,.85),r=.03,spec=.8); n.su('Alpha',.60); D['ge']=m; return D
def taglio_chiaro(O,m):
    for o in O:
        o.data.materials.append(m)
        for p in o.data.polygons: p.material_index=len(o.data.materials)-1 if p.normal.y<-.9 else 0
class Valvola5:
    def __init__(s,D,x=XV,y=YV5,z=40.,palla=True,dado=True,corpo=True):
        ot,ac=D['ot'],D['ac']; s.p=(x+6.1,y+.55,z); s.C=[]; s.B=[]
        if corpo:
            P=[(.001,-3.6),(.80,-3.6),(.80,-5.2)]+dentini(1.12,-5.2,-.2)+[(1.12,-.1),(1.95,-.05),(1.95,.35),(1.42,.45),(1.42,3.9),(1.20,4.1),(1.20,5.0),(.55,5.0),(.55,4.0),(.001,4.0)]; o=lungo_(cil('corpo9',P,ot,64),(x,y,z),(x+1,y,z)); solco_scuro(o,1.12,.10,-5.2,-.2); o['nome']='valvola_gall9'; s.C.append(o)
            o=cil('becco9',[(.62,-1.0),(.82,-1.0),(.82,.6),(.62,.6)],ot,40,True); o.matrix_world=Matrix.Translation(v3(x+3.3,y-.95,z)); o['nome']='valvola_gall9'; s.C.append(o)
            for q in (-1.02,1.02): o=scatola('forca9',v3(x+5.6,y+.35,z+q),(.26,.034,.20),ot,.010); o['nome']='valvola_gall9'; s.C.append(o)
            o=lungo_(cil('perno9',[(.001,0),(.30,0),(.30,2.9),(.001,2.9)],ac,24),(x+6.1,y+.55,z-1.45),(x+6.1,y+.55,z+1.45)); o['nome']='valvola_gall9'; s.C.append(o)
            o=lungo_(cil('guarnp9',[(1.12,0),(1.9,0),(1.9,.22),(1.12,.22)],D['go'],40,True),(x-.27,y,z),(x+1,y,z)); o['nome']='guarnizione_parete'; s.C.append(o)
        s.dado=None
        if dado: s.dado=lungo_(dado_vero9('dado9',1.75,1.13,1.25,ot),(x-2.80,y,z),(x,y,z)); s.dado['nome']='dado_carico'
        px,py,pz=s.p; o=lungo_(cil('braccio9',[(.001,0),(.34,0),(.34,LB-RP+.4),(.001,LB-RP+.4)],ac,28),(px-.7,py,pz),(px+1,py,pz)); o['nome']='braccio9'; s.B.append(o)
        o=lungo_(cil('manicotto9',[(.36,0),(.62,0),(.62,1.6),(.36,1.6)],ot,6),(px+LB-RP-1.5,py,pz),(px+LB,py,pz)); o['nome']='braccio9'; s.B.append(o)
        if palla: A=np.linspace(0,math.pi,49); o=cil('palla9',[(RP*math.sin(a)+(.10 if abs(a-math.pi/2)<.045 else 0),-RP*math.cos(a)) for a in A],D['ra'],96); o.matrix_world=Matrix.Translation(v3(px+LB,py,pz))@Matrix.Rotation(.5,4,'Y')@Matrix.Rotation(.9,4,'X'); o['nome']='palla_gall9'; s.B.append(o)
        bpy.context.view_layer.update(); s.M=[o.matrix_world.copy() for o in s.B]; s.MC=[o.matrix_world.copy() for o in s.C]
    def braccio(s,a,sp=(0,0,0)): c=Vector(v3(*s.p)); d=Vector(v3(*sp))-Vector(v3(0,0,0)); [setattr(o,'matrix_world',Matrix.Translation(d)@Matrix.Translation(c)@Matrix.Rotation(-a,4,'Y')@Matrix.Translation(-c)@m) for o,m in zip(s.B,s.M)]; [setattr(o,'matrix_world',Matrix.Translation(d)@m) for o,m in zip(s.C,s.MC)]
    def su_acqua(s,y,affonda=0.): return math.asin(max(-.80,min(.10,(y+1.0-affonda-s.p[1])/LB)))
def getto5(D,x,z,r=.5,nome='acqua'):
    n=18; k_=34; o=oggetto('getto5',[(0,0,0)]*(k_*n),[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(k_-1) for k in range(n)],D['ge']); o['nome']=nome
    def posa(f,alto,basso,k=1.):
        if k<=.02 or alto-basso<.5: o.hide_render=True; return
        o.hide_render=False; V=[]
        for i in range(k_):
            q=i/(k_-1); y=alto+(basso-alto)*q; R=r*k**.5*(1-.34*q)*(1+.12*math.sin(y*.55+f*1.9)+.07*math.sin(y*1.3+f*2.7)); a=.16*q*math.sin(y*.21+f*.8)
            V+=[tuple(v3(x+a+R*math.cos(2*math.pi*j/n)*(1+.12*math.sin(6*math.pi*j/n+y*.3+f)),y,z+R*math.sin(2*math.pi*j/n))) for j in range(n)]
        o.data.vertices.foreach_set('co',np.asarray(V,np.float32).ravel()); o.data.update()
    return o,posa
def PF5(k):
    y=YV5; A=[(-86.2,y+7,40),(-83.,y+7,40),(-77.5,y+4.6,40),(-71.,y-3.5,40),(-65.5,y-3.2,40),(-61.4,y-.30,40),(-58.9,y,40)]; B=[(-86.2,y+7,40),(-83.,y+7,40),(-78.6,y+5.0,40.4),(-75.4,y-1.5,41.),(-74.0,y-9.5,41.6),(-73.4,y-17.,42.),(-73.2,y-22.,42.)]
    return [tuple(a_*(1-k)+b_*k for a_,b_ in zip(a,b)) for a,b in zip(A,B)]
class Flex5:
    def __init__(s,D,k=0.):
        s.t=flessibile_t(PF5(k),.72,'flessibile5',q=130); s.O=[s.t.o]; ni=mat('nichel5',c=(.66,.64,.60),m=1.,r=.24)[0]; bu=mat('bussola5',c=(.62,.63,.64),m=1.,r=.30)[0]; s.E=[]
        for i in (0,1):
            L=[]
            for g,m,q in (([(.72,-2.3),(.84,-2.25),(.84,-1.5),(.78,-1.4),(.78,-1.2),(.84,-1.1),(.84,-.35),(.74,-.30),(.72,-.30)],bu,40),([(.60,-.30),(.95,-.30),(.95,.0),(.60,.0)],bu,40),([(.80,-.15),(1.36,-.15),(1.50,.02),(1.50,1.34),(1.38,1.48),(1.12,1.48),(1.04,1.36),(1.04,.0),(.80,.0)],ni,6)): e=cil('dado_flex5' if q==6 else 'flessibile5',g,m,q,True,q!=6); e['nome']='dado_flex5' if q==6 else 'flessibile5'; L.append(e)
            s.E.append(L); s.O+=L
        s.dado=s.E[1][2]; s.posa(k)
    def posa(s,k,g=0.,via=0.):
        P=[Vector(p) for p in PF5(k)]; s.t.posa([tuple(p) for p in P])
        for i,(a,b) in enumerate(((P[0],P[1]),(P[-1],P[-2]))):
            d=(Vector(v3(*a))-Vector(v3(*b))).normalized(); M=Matrix.Translation(Vector(v3(*a)))@d.to_track_quat('Z','Y').to_matrix().to_4x4()
            for j,e in enumerate(s.E[i]): e.matrix_world=M@(Matrix.Translation((0,0,-via*K))@Matrix.Rotation(math.radians(g),4,'Z') if (i==1 and j==2) else Matrix())
def rub5(D,xa,v,y,nome,z=40.,chiusa=False):
    o=lungo_(cil('valv',[(.001,0),(1.9,0),(1.9,1.6),(2.35,2.2),(2.35,5.6),(1.9,6.2),(1.9,8.),(.001,8.)],D['ot'],6),(xa,y,z),(xa+8*v,y,z)); o['nome']=nome; o=cil('perno',[(.001,0),(.55,0),(.55,3.4),(.001,3.4)],D['ot'],24); o.matrix_world=Matrix.Translation(v3(xa+4*v,y+2,z)); o['nome']=nome
    l=scatola('leva',(4.4*v*K,0,0),(1.05,.22,.045),mat('leva_r9',c=(.52,.03,.025),r=.38,coat=.3)[0],.02); l['nome']=nome; e=bpy.data.objects.new('perno_l',None); bpy.context.scene.collection.objects.link(e); e.matrix_world=Matrix.Translation(v3(xa+4*v,y+5.2,z)); l.parent=e; gira=lambda k: setattr(e,'rotation_euler',(0,0,-math.pi/2*v*(1-k))); gira(0. if chiusa else 1.); return l,gira
def attacco5(D,x,v,y,nome,z=40.):
    q=lambda P,a,b,m,n=48: (lambda o: o.__setitem__('nome',nome))(lungo_(cil('att5',P,m,n),(a,y,z),(b,y,z))); q([(.8,0),(2.5,0),(2.5,1.1),(.8,1.1)],x,x+1.1*v,D['ot'],6); q([(.8,0),(2.4,0),(2.4,.5),(.8,.5)],x-1.4*v-.7*v,x-1.4*v,D['ot']); q([(.8,0),(2.3,0),(2.3,.2),(.8,.2)],x-1.4*v-.2*v,x-1.4*v,D['go'])
def apri_fronte(O): [setattr(o,'hide_render',True) for o in O]
class Serb5:
    def __init__(s,cam,coperchio=True,chiuso=False,staccato=False,intero=False,**k):
        cantina(cam); D=s.D=mats5(); ce=mat('cem_v9',c=(.40,.39,.37),r=.92)[0]; ve=D['ve']; q=scatola('basamento',v3(0,3,40),(12.6,7.4,.6),ce,.02); q['nome']='basamento9'
        pi=lambda o: lungo_(o,(0,0,0),(0,1,0))
        L=bl('serbatoio9',-55,-53.6,6,104,10,ZTA,ve,.3); scava(L,[tubo_s([(-57,YV5,40),(-50,YV5,40)],1.2,.1,D['vt'],'t',cavo=False,n=40)]); R=bl('serbatoio9',53.6,55,6,104,10,ZTA,ve,.3); scava(R,[tubo_s([(50,YTP,40),(58,YTP,40)],2.55,.1,D['vt'],'t',cavo=False,n=48)])
        [o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons)) for o in (L,R)]; F=bl('serbatoio9',-55,55,6,7.6,10,ZTA,ve,.3); B=bl('serbatoio9',-55,55,6,104,10,11.4,ve,.2); N=[]
        for y in (24,42,60,78):
            for a,b in ((-55.8,-54.9),(54.9,55.8)): N.append(bl('serbatoio9',a,b,y-2.1,y+2.1,9.2,ZTA,ve,.3))
        s.CO=[]
        if coperchio:
            s.CO=[bl('coperchio9',-57.5,57.5,102.5,108.7,7.5,ZTA,D['vc'],.5)]; scava(s.CO[0],[bl('t',-53.5,53.5,100,105.6,11.5,80,D['vt'],0)]); s.CO[0].data.polygons.foreach_set('use_smooth',[False]*len(s.CO[0].data.polygons)); t=cil('tappo',[(.001,0),(17,0),(17,2.2),(15.8,3.2),(.001,3.4)],D['vc'],72); t.matrix_world=Matrix.Translation(v3(-14,108.4,33)); t['nome']='coperchio9'; s.CO.append(t)
        taglio_chiaro([L,R,F]+N+s.CO[:1],D['vt']); I=[bl('serbatoio9',-55.05,55.05,6,104,68.6,70,ve,.3),bl('serbatoio9',53.7,55.05,6,104,10,70,ve,.3),bl('serbatoio9',-55.05,-53.7,6,104,10,70,ve,.3)]+[bl('serbatoio9',-55.85,55.85,y-2.12,y+2.12,9.1,70.8,ve,.3) for y in (24,42,60,78)]
        if coperchio: I.append(bl('coperchio9',-57.55,57.55,102.5,108.72,7.45,72.5,D['vc'],.5))
        s.I=I
        if not intero: apri_fronte(I)
        s.v=Valvola5(D,palla=True); y=YV5; XR=-88.
        p=tubo([v3(XR-20,y+7,3),v3(XR-20,y+7,34),v3(XR-19.2,y+7,37.4),v3(XR-16.6,y+7,39.6),v3(XR-13,y+7,40),v3(XR-6,y+7,40)],1.35*K,40,D['zi'],'tubo_t'); p['nome']='tubo_t'
        o=lungo_(cil('valv',[(.001,0),(1.9,0),(1.9,1.6),(2.35,2.2),(2.35,5.6),(1.9,6.2),(1.9,8.),(.001,8.)],D['ot'],6),(XR-8,y+7,40),(XR,y+7,40)); o['nome']='rubinetto_t'; o=lungo_(cil('valv',[(.001,0)]+[(1.05,0)]+dentini(1.12,.1,1.2)+[(.001,1.2)],D['ot'],40),(XR,y+7,40),(XR+1.2,y+7,40)); o['nome']='rubinetto_t'
        o=cil('perno',[(.001,0),(.55,0),(.55,3.4),(.001,3.4)],D['ot'],24); o.matrix_world=Matrix.Translation(v3(XR-4,y+9,40)); o['nome']='rubinetto_t'; l=scatola('leva',(0,0,0),(1.05,.22,.045),mat('leva_r9',c=(.52,.03,.025),r=.38,coat=.3)[0],.02); l['nome']='rubinetto_t'; l.matrix_world=Matrix.Translation(v3(XR-4+(0 if chiuso else 4.4),y+12.2,40+(4.4 if chiuso else 0)))@Matrix.Rotation(-math.pi/2 if chiuso else 0,4,'Z')
        s.fl=Flex5(D,1. if staccato else 0.)

        yu=16.5; attacco5(D,-55,-1,yu,'uscita5'); o=tubo([v3(-56,yu,40),v3(-111,yu,40),v3(-114.6,yu,39.6),v3(-117.2,yu,37.4),v3(-118,yu,34),v3(-118,yu,3)],1.35*K,40,D['zi'],'uscita5'); o['nome']='uscita5'; rub5(D,-72,-1,yu,'uscita5')
        ys=9.6; attacco5(D,55,1,ys,'scarico5'); o=tubo([v3(56,ys,40),v3(69.5,ys,40)],1.2*K,40,D['zi'],'scarico5'); o['nome']='scarico5'; s.rs=rub5(D,59.2,1,ys,'scarico5',chiusa=True)
        y=YTP; gr=D['pp']; o=tubo_s([(51.8,y,40),(66,y,40),(70.4,y-1.1,40),(73.2,y-4.2,40),(74,y-8.5,40),(74,15,40)],2.5,.3,gr,'troppopieno9',1.2); o=torn_s('troppopieno9',[(2.5,0),(4.45,0),(4.6,.15),(4.6,.75),(4.45,.9),(2.5,.9)],gr,(0,0,0),n=64); o.matrix_world=Matrix.Translation(v3(52.7,y,40))@Matrix.Rotation(math.pi/2,4,'Y'); o=torn_s('troppopieno9',[(2.5,0),(4.25,0),(4.4,.15),(4.4,2.45),(4.28,2.67),(3.4,3.2),(3.4,4.86),(3.26,5.),(2.5,5.)],gr,(0,0,0),n=64); o.matrix_world=Matrix.Translation(v3(55,y,40))@Matrix.Rotation(math.pi/2,4,'Y')
        g=scatola('griglia',v3(74,.5,40),(1.7,1.7,.10),mat('ghisa_v9',c=(.05,.05,.052),m=.6,r=.55)[0],.03); g['nome']='scarico_t'
        s.w=scatola('acqua5',(0,0,0),(107.*K,(ZTA-11.5-.25)*K,1.),D['aq'],0); s.w['nome']='acqua'; s.g1,s.p1=getto5(D,XV+3.3,40,.55); s.g2,s.p2=getto5(D,74,40,1.0)
    def livello(s,y): s.y=y; s.w.matrix_world=Matrix.Translation(v3(0,(7.6+y)/2,(11.5+ZTA-.25)/2))@Matrix.Diagonal((1,1,(y-7.6)*K,1))
    def flusso(s,f,entra,esce): s.p1(f*.55,YV5-2.0,s.y,float(entra)); s.p2(f*.55+3,15,.8,float(esce))
    def oggetti(s): return [s.w,s.g1,s.g2]+s.v.B
YC5=82.4; YS5=86.4
@ripresa
def m05_giusto():
    S=Serb5(C5M)
    def anim(f): y=mix(56.,YC5,fra1(f,4,64)); S.livello(y); S.v.braccio(S.v.su_acqua(y)); S.flusso(f,1-.9*sm(fra(f,52,64)) if f<64 else 0,0)
    return dict(n=76,anim=anim,camp=8,lastra=48,mobili=S.oggetti(),mar=.03)
@ripresa
def m05_trabocca():
    S=Serb5(C5M)
    def anim(f): y=mix(80.5,YS5,fra1(f,2,26)); S.livello(y); S.v.braccio(S.v.su_acqua(y)); S.flusso(f,1,sm(fra(f,23,30)))
    return dict(n=64,anim=anim,camp=8,lastra=48,mobili=S.oggetti(),mar=.03)
@ripresa
def m05_palla():
    S=Serb5(C5M)
    def anim(f): y=mix(78.,YS5,fra1(f,2,40)); S.livello(y); S.v.braccio(S.v.su_acqua(y,2.+7.5*sm(fra(f,2,40)))); S.flusso(f,1,sm(fra(f,37,44)))
    return dict(n=62,anim=anim,camp=8,lastra=48,mobili=S.oggetti(),mar=.03)
@ripresa
def m05_alza():
    S=Serb5(C5M); C0=[o.matrix_world.copy() for o in S.CO]; y=74.; S.livello(y); a0=S.v.su_acqua(y)
    def anim(f):
        c=sm(fra(f,3,24)); M=Matrix.Translation(v3(-30*c*c,70*c,0)); [setattr(o,'matrix_world',M@m) for o,m in zip(S.CO,C0)]; [setattr(o,'hide_render',c>.985) for o in S.CO]; u=sm(fra(f,30,55)); S.v.braccio(a0+(.06-a0)*u); S.flusso(f,max(0,1-u*1.15),0)
    return dict(n=70,anim=anim,camp=8,lastra=48,mobili=S.oggetti()+S.CO,mar=.03)
@ripresa
def m05_alza2():
    S=Serb5(C5M,coperchio=False); y=74.; S.livello(y); a0=S.v.su_acqua(y)
    def anim(f): u=sm(fra(f,3,24)); S.v.braccio(a0+(.06-a0)*u); S.flusso(f,1-.45*u,0)
    return dict(n=38,anim=anim,camp=8,lastra=48,mobili=S.oggetti(),mar=.03)
AX5=(-1,0,0)
def gira5(o,M0,g,d=0.,giu=(0,0,0),c=None):
    c=Vector(v3(-55,YV5,40)); o.matrix_world=Matrix.Translation(Vector(v3(-d+giu[0],giu[1],giu[2])))@Matrix.Translation(c)@Matrix.Rotation(math.radians(-g),4,'X')@Matrix.Translation(-c)@M0
@ripresa
def m05_stacca():
    S=Serb5(C5S,coperchio=False,chiuso=True); S.livello(64.); S.flusso(0,0,0); S.v.braccio(-.34); A_,u=attrezzo('chiave_rullino'); c=(-58.15,YV5,40); g5,p5=getto5(S.D,0,0,.36)
    def anim(f):
        e=1-sm(fra(f,3,16)); g,h,al=corse(f,17,2,58.,C=13.); w=sm(fra(f,44,54)); posa_chiave(u,c,AX5,(-.10,-.42,.90),h-22,via=11*e+13*w,alto=1.5*al+.8*w,entra=(-5*w,2*e,6*e+8*w))
        m=sm(fra(f,48,66)); k5=sm(fra(f,68,86)); S.fl.posa(k5,g+540*m,1.7*(.12*g/116+.88*m)); q5=PF5(k5)[-1]; g5.location=v3(q5[0],0,q5[2]); p5(f*.8,q5[1]-.4,48.,sm(fra(f,69,74))*(1-.92*sm(fra(f,80,93))))
    return dict(n=94,anim=anim,camp=10,lastra=52,mobili=S.fl.O+[g5]+A_.oggetti('a.chiave_rullino'),mar=.03)
@ripresa
def m05_dado():
    S=Serb5(C5D,coperchio=False,chiuso=True,staccato=True); S.livello(64.); S.flusso(0,0,0); S.v.braccio(-.34); o=S.v.dado; M0=o.matrix_world.copy(); A_,u=attrezzo('chiave_rullino'); c=(-55.67,YV5,40)
    def anim(f):
        e=1-sm(fra(f,3,14)); g,h,al=corse(f,15,2,58.,C=13.); w=sm(fra(f,42,52)); posa_chiave(u,(c[0]-.10*g/116,c[1],c[2]),AX5,(-.10,-.42,.90),h-22,via=11*e+13*w,alto=1.5*al+.8*w,entra=(-5*w,2*e,6*e+8*w))
        m=sm(fra(f,45,68)); z=sm(fra(f,68,78)); gira5(o,M0,g+900*m,.10*g/116+3.75*m,(-2.2*z,-24*z**1.6,4.5*z)); k=sm(fra(f,80,97)); S.v.braccio(-.34,(6.6*k,0,0))
    return dict(n=104,anim=anim,camp=10,lastra=52,mobili=[o]+S.v.B+S.v.C+A_.oggetti('a.chiave_rullino'),fuori_no=('dado_carico',),mar=.03)
def verso5(M0,M1,u,alto=0.):
    a,q,_=M0.decompose(); b,r,_=M1.decompose(); p=a.lerp(b,u)+Vector((0,0,alto*K*math.sin(math.pi*u))); return Matrix.Translation(p)@q.slerp(r,u).to_matrix().to_4x4()
def steso5(x,y,z,asse,gira=0.): return Matrix.Translation(v3(x,y,z))@Vector((0,0,1)).rotation_difference(Vector(v3(*asse)).normalized()).to_matrix().to_4x4()@Matrix.Rotation(math.radians(gira),4,'Z')
@ripresa
def m05_esploso():
    tavolo_vero(eval(_evm('CAM5E','((7.4,46,51.8),(6.8,.8,-1.0),47,14,(1,2,4))')),tazza=False); D=mats5(); y=1.96; x=-8.; v=Valvola5(D,x,y,0.,dado=False); T=[q for q in bpy.context.scene.objects if q.get('nome')=='valvola_gall9' and q.name.startswith('perno9')]+[q for q in bpy.context.scene.objects if q.get('nome')=='guarnizione_parete']; [bpy.data.objects.remove(q) for q in T]
    a0=math.asin((RP-y-.55)/LB); v.C=[]; v.MC=[]; v.braccio(a0); bpy.context.view_layer.update(); pv=Vector(v3(x,0,0)); G=Matrix.Translation(pv)@Matrix.Rotation(math.radians(18),4,'Z')@Matrix.Translation(-pv); CO=[q for q in bpy.context.scene.objects if q.get('nome')=='valvola_gall9' and q not in v.B]; B0=[o.matrix_world.copy() for o in v.B]; ax=lambda nome,P,m,n,xa,k='pezzo',chiuso=False: (lambda o: (o.__setitem__('nome',k),lungo_(o,(xa,y,0),(xa+1,y,0)),o)[2])(cil(nome,P,m,n,chiuso))
    da=lungo_(dado_vero9('dado9',1.75,1.13,1.25,D['ot']),(x-1.55,y,0),(x,y,0)); da['nome']='dado_carico'; gp=ax('guarnp9',[(1.12,0),(1.9,0),(1.9,.22),(1.12,.22)],D['go'],48,x-.27,'guarnizione_parete',True)
    di=ax('guarn9',[(.001,0),(.95,0),(1.0,.06),(1.0,.56),(.95,.62),(.001,.62)],D['go'],56,x+1.36,'guarn9'); pi_=ax('pistone9',[(.001,.62),(1.02,.62),(1.02,.0),(1.18,.0),(1.18,3.1),(1.05,3.2),(.001,3.2)],D['ac'],56,x+1.36,'pistone9'); pe=lungo_(cil('perno9',[(.001,0),(.46,0),(.46,.22),(.30,.30),(.30,3.2),(.001,3.2)],D['ac'],28),(x+6.1,y+.55,1.75),(x+6.1,y+.55,-1.45)); pe['nome']='perno5'; bpy.context.view_layer.update()
    m0={o.name:o.matrix_world.copy() for o in (da,gp,di,pi_,pe)}; Z=12.; A_,uc=attrezzo('cacciavite_taglio'); OC=A_.oggetti('a.cacciavite_taglio'); d0,d1=Vector((-.62,.55,.56)).normalized(),Vector((-.16,.72,.67)).normalized(); [setattr(o,'matrix_world',G@o.matrix_world) for o in CO]
    def anim(f):
        u=sm(fra(f,4,16)); w=sm(fra(f,16,30)); pe.matrix_world=verso5(G@Matrix.Translation(v3(0,0,4.4*u))@m0[pe.name],steso5(17.,.46,Z,(1,0,0)),w,3.)
        b=sm(fra(f,34,50)); [setattr(o,'matrix_world',G@Matrix.Translation(v3(2.6*b,0,-.6*b))@m) for o,m in zip(v.B,B0)]
        s=sm(fra(f,54,68)); q=sm(fra(f,68,84)); P1=G@Matrix.Translation(v3(6.4*s,1.6*s,1.4*s)); M1=steso5(8.6,1.19,Z,(1,0,0)); pi_.matrix_world=verso5(P1@m0[pi_.name],M1,q,2.5); di_=verso5(P1@m0[di.name],M1,q,2.5)
        d=sm(fra(f,93,101)); e=sm(fra(f,101,114)); v_=1-sm(fra(f,82,90))+sm(fra(f,102,112)); l_=sm(fra(f,92,100)); dd=d0.lerp(d1,l_).normalized(); uc.matrix_basis=W0@Matrix.Translation(Vector((8.66-.75*l_,1.19+.86,Z+.32))+dd*(11*v_)+Vector((-3*v_,5*v_,6*v_)))@Vector((0,1,0)).rotation_difference(dd).to_matrix().to_4x4(); [setattr(o,'hide_render',not 80<f<113) for o in OC]; di.matrix_world=verso5(Matrix.Translation(v3(-2.0*d,0,0))@di_,steso5(2.2,.01,Z,(0,1,0)),e,1.8)
        g=sm(fra(f,120,138)); h=sm(fra(f,138,152)); da.matrix_world=verso5(G@Matrix.Translation(v3(-4.6*g,0,0))@m0[da.name]@Matrix.Rotation(-2*math.pi*2.6*g,4,'Z'),steso5(-11.4,.01,Z,(0,1,0),10),h,3.)
        j=sm(fra(f,144,154)); i=sm(fra(f,154,166)); gp.matrix_world=verso5(G@Matrix.Translation(v3(-5.6*j,0,0))@m0[gp.name],steso5(-4.6,.01,Z,(0,1,0)),i,3.)
    T=[da,gp,di,pi_,pe]+v.B; return dict(n=172,anim=anim,camp=10,lastra=60,mobili=T+OC,fuori_no=tuple({o['nome'] for o in T}),mar=.03)
def mezza_valvola(D,P,x,y,vecchia):
    ot=D['ot']; oc=mat('ott_tg5',c=(.80,.62,.30),m=.35,r=.55)[0]; ac=D['ac']; at=mat('acc_tg5',c=(.66,.67,.69),m=.3,r=.6)[0]; gn=mat('gom5n',c=(.028,.028,.030),r=.5)[0]; gt=mat('gom5nt',c=(.075,.075,.080),r=.8)[0]; gv=mat('gom5v',c=(.17,.125,.09),r=.85)[0]; gvt=mat('gom5vt',c=(.27,.20,.145),r=.85)[0]; O={}
    w=bl('serbatoio9',x-1.67,x-.27,y-4.4,y+4.4,-4.2,-.02,D['ve'],.12); scava(w,[tubo_s([(x-4,y,0),(x+2,y,0)],1.2,.1,D['vt'],'t',cavo=False,n=48)]); w.data.polygons.foreach_set('use_smooth',[False]*len(w.data.polygons)); taglio_chiaro([w],D['vt'])
    c=anello_x(P,x,y,[(.62,-3.6),(1.12,-3.6),(1.12,-.1),(1.95,-.05),(1.95,.35),(1.42,.45),(1.42,5.0),(1.22,5.0),(1.22,.95),(.70,.95),(.62,1.35),(.42,1.35),(.42,.80),(.62,.62)],ot,'valvola_gall9',oc,72); scava(c,[tubo_s([(x+3.3,y-3,0),(x+3.3,y-.6,0)],.62,.1,oc,'t',cavo=False,n=40)]); torn_s('valvola_gall9',[(.62,-2.0),(.84,-2.0),(.84,-1.25),(.62,-1.15)],ot,(x+3.3,y,0),0.,math.pi,40)
    anello_x(P,x,y,[(1.13,-.27),(1.9,-.27),(1.9,-.05),(1.13,-.05)],gn,'guarnizione_parete',gt); d=lungo_(dado_vero9('dado9',1.75,1.13,1.25,ot),(x-2.95,y,0),(x,y,0)); d['nome']='dado_carico'; bpy.context.view_layer.update(); taglia_a_meta([d],v3(0,0,0),(0,-1,0),(.80,.62,.30))
    s=.0; O['gomma']=anello_x(P,x,y,[(.0001,1.37+s),(.36,1.37+s),(.41,1.64+s),(.52,1.72+s),(.64,1.66+s),(.71,1.42+s),(.90,1.40+s),(1.0,1.52+s),(1.0,1.98+s),(.0001,1.98+s)] if vecchia else [(.0001,1.36),(.94,1.36),(1.0,1.42),(1.0,1.98),(.0001,1.98)],gv if vecchia else gn,'guarn9',gvt if vecchia else gt,64)
    anello_x(P,x,y,[(.0001,1.99),(1.01,1.99),(1.01,1.50),(1.18,1.50),(1.18,4.55),(1.05,4.7),(.0001,4.7)],ac,'pistone9',at,64)
    F2=[]
    for q in (-1.02,1.02): f=scatola('forca9',v3(x+5.6,y+.35,q),(.26,.034,.20),ot,.010); f['nome']='valvola_gall9'; F2.append(f)
    apri_fronte(F2[1:])
    lungo_(cil('perno9',[(.001,0),(.30,0),(.30,1.5),(.001,1.5)],ac,24),(x+6.1,y+.55,-1.45),(x+6.1,y+.55,1.45))['nome']='valvola_gall9'; tubo_s([(x+4.75,y+.1,0),(x+5.4,y+.35,0),(x+6.4,y+.55,0),(x+10.2,y+.62,0)],.34,.1,ac,'braccio9',.6,cavo=False,n=24)
    anello_x(P,x,y,[(.0001,-3.55),(.61,-3.55),(.61,.60),(.41,.79),(.41,1.33 if not vecchia else 1.60),(.0001,1.33 if not vecchia else 1.37)],D['aq'],'acqua',mat('acq5t',c=(.30,.55,.60),r=.2)[0],48); return O
@ripresa
def m05_guarn():
    luce_tagliato(); cam_cm(*eval(_evm('CAM5G','((7.5,14,43),(2.0,-1.0,-.6),58,13,(0,0,0))'))); D=mats5(); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); bl('sfondo5',-60,60,-40,40,-16,-15,m_spac('sf5',(.30,.31,.32),(.34,.35,.36),.9,.5,.1,.01),0); mezza_valvola(D,P,-9.2,.6,True); mezza_valvola(D,P,5.6,.6,False); G=[goccia_mesh() for _ in range(7)]; [q.data.materials.__setitem__(0,D['ge']) for q in G]; [q.__setitem__('nome','perdita') for q in G]; g,po=getto5(D,-9.2+3.3,-.25,.20,'perdita')
    L=np.array([(1.45,.50),(1.62,-.35),(1.35,-.95),(2.0,-1.10),(2.9,-1.12),(3.3,-1.3),(3.3,-2.2)]); t_=np.r_[0,np.cumsum(np.hypot(*np.diff(L,axis=0).T))]
    def anim(f):
        for i,q in enumerate(G): k=((f/26.)+i/len(G))%1.; d=k*t_[-1]; q.location=v3(-9.2+np.interp(d,t_,L[:,0]),.6+np.interp(d,t_,L[:,1]),.10); q.scale=(.017,.017,.017); q.hide_render=False
        po(f*.6,-1.4,-9.5,1.)
    return dict(n=52,anim=anim,camp=8,lastra=48,mobili=G+[g],mar=.03)
@ripresa
def m05_vero():
    S=Serb5(((26,112,362),(4,57,30),50,11,(0,60,60)),intero=True); S.livello(YC5); S.v.braccio(S.v.su_acqua(YC5)); S.flusso(0,0,0); return dict(n=1,anim=lambda f: None,camp=14,lastra=64)
