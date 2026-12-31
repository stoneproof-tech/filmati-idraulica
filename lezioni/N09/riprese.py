
for _p in ('/home/claude/corso/lezioni/N08/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CL9=((60,140,260),(-10,95,0),32,9,(-7,95,10)); CS9=((22,104,104),(-6,91,18),46,8,(-6,91,26)); AV=Vector((.67,-.74,0)).normalized()
def vap9(cam=CL9,via=(),mostra=(),lib=()):
    Z=importa('N09',togli=('cas','telo'),nomi={'muro':'muro_ind','fascia':'muro_ind','pavimento':'pavimento'}); luce_bagno(forza=.8); area('davanti',v3(cam[0][0]+60,cam[0][1]+70,cam[0][2]+40),v3(*cam[1]),(9,9),900,(1,.98,.95)); [Z.mostra(i,False) for i in via if i in Z.P and i not in mostra]; [Z.mostra(i,True) for i in mostra if i in Z.P]; L=('v.valv_1.leva','v.valv_2.leva','v.bypass.leva','v.filtro.tappo','v.filtro.rete','v.coperchio','v.vite_1','v.vite_2','v.vite_3','v.vite_4','v.gall','v.man.lancetta'); [Z.libera(i) for i in L if i in Z.P and Z.P[i].parent is not None]; ago_rosso(Z,'v.man.lancetta'); cam_cm(*cam); return Z
@ripresa
def n09_linea(): vap9(); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
class ScarS:
    def __init__(s,P,x=0.,y=0.,k=1.,rotto=None):
        T=tinta_taglio; s.P,s.k,s.x,s.y=P,k,x,y; q=s.q=lambda Q: [(x+a*k,y+b*k) for a,b in Q]; gh,va,aq,ac,ot,in_=T('ghi9',GHI9),T('vap9',(.70,.74,.78)),T('acq1',(.16,.42,.52)),T('acs2',(.62,.64,.67)),T('ott1',(.80,.58,.20)),T('int9',(.10,.12,.14)); ve=T('tug9',(.56,.57,.59))
        polig(P,q([(-9.5,.7),(-4.6,.7),(-4.6,2.7),(-9.5,2.7)]),ve,.012,'tubo_v9'); polig(P,q([(-9.5,1.0),(-4.0,1.0),(-4.0,2.4),(-9.5,2.4)]),va,.005,'vapore9'); polig(P,q([(4.4,-3.7),(9.5,-3.7),(9.5,-1.7),(4.4,-1.7)]),ve,.012,'tubo_v9'); s.us=polig(P,q([(3.6,-3.4),(9.5,-3.4),(9.5,-2.0),(3.6,-2.0)]),in_,.0055,'tubo_v9'); s.uq=polig(P,q([(3.6,-3.4),(9.5,-3.4),(9.5,-2.0),(3.6,-2.0)]),aq,.005,'condensa9'); s.uv=polig(P,q([(3.6,-3.4),(9.5,-3.4),(9.5,-2.0),(3.6,-2.0)]),va,.005,'vapore9')
        polig(P,q([(-4.9,-4.2),(4.9,-4.2),(4.9,4.2),(-4.9,4.2)]),gh,.008,'corpo_v9'); polig(P,q([(-4.3,-3.6),(3.2,-3.6),(3.2,3.6),(-4.3,3.6)]),va,.006,'vapore9'); polig(P,q([(-5.0,1.0),(-4.2,1.0),(-4.2,2.4),(-5.0,2.4)]),va,.0052,'vapore9'); polig(P,q([(3.1,-3.0),(5.0,-3.0),(5.0,-2.4),(3.1,-2.4)]),in_,.004,'sede9v'); s.hh=np.linspace(.5,4.6,18); s.W=[polig(P,q([(-4.3,-3.6),(3.2,-3.6),(3.2,-3.6+h),(-4.3,-3.6+h)]),aq,.0055,'condensa9') for h in s.hh]
        s.pf=(2.6,-2.7); s.L=[polig(P,[((a)*k,(b)*k) for a,b in ((0,-.13),(-4.0,-.13),(-4.0,.13),(0,.13))],ac,-.002,'leva9v'),polig(P,[((-4.1+a)*k,b*k) for a,b in cerchio_p(0,0,1.25,34)],T('pal8',(.72,.74,.77)),-.003,'galleggiante9'),polig(P,[(a*k,b*k) for a,b in cerchio_p(.38,0,.40,18)],ot,-.004,'otturatore9')]; s.M=[(o,o.matrix_world.copy()) for o in s.L]
    def posa(s,h,esce='acqua',affonda=0.):
        j=int(np.argmin(np.abs(s.hh-h))); [setattr(o,'hide_render',i!=j) for i,o in enumerate(s.W)]; y=-3.6+s.hh[j]-.15-affonda; a=math.asin(max(-.15,min(.8,(y-s.pf[1])/4.1))); c=v3(s.x+s.pf[0]*s.k,s.y+s.pf[1]*s.k,0); [setattr(o,'matrix_world',Matrix.Translation(c)@Matrix.Rotation(a,4,'Y')@m) for o,m in s.M[:2]]; s.L[2].matrix_world=Matrix.Translation(c)@Matrix.Translation(v3((-.72 if esce else 0)*s.k,0,0))@s.M[2][1]; s.us.hide_render=esce is not None; s.uq.hide_render=esce!='acqua'; s.uv.hide_render=esce!='vapore'; return a
    def oggetti(s): return s.W+s.L+[s.us,s.uq,s.uv]
@ripresa
def n09_dentro():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); S=ScarS(P,0,0,1.25); T=tinta_taglio; G=Sciame(P,S.q([(-9.4,1.3),(-4.6,1.2),(-3.9,.2),(-3.6,-1.6)]),10,.17,T('sil2',(.24,.60,.82)),-.006,'condensa9',4,.12); F=Sciame(P,S.q([(2.2,-2.9),(4.2,-2.7),(9.4,-2.7)]),10,.14,T('bolle_t',(.86,.93,.97)),-.006,'condensa9',5,.22)
    def anim(f): h=1.0+2.6*fra1(f,2,34)-2.3*fra1(f,42,72)+.3*fra1(f,78,92); su=38<=f<74; S.posa(h,'acqua' if su else None); G.posa(f/30.); F.posa(f/16.,su)
    return dict(n=92,anim=anim,camp=8,lastra=48,mobili=S.oggetti()+G.o+F.o,mar=.03)
@ripresa
def n09_guasti():
    P=foglio_s(((0,0,44),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; D=[]; bi,ca,fr=T('sc3',(.97,.97,.95)),T('ro1',(.98,.45,.30)),T('fre9',(.45,.75,.95))
    for i,(x,t,a,b,n,c) in enumerate(((-9.1,'SANO','152°','100°','si9',(.45,.85,.50)),(0,'BLOCCATO|APERTO','152°','148°','no9',(.95,.35,.25)),(9.1,'BLOCCATO|CHIUSO','48°','40°','no9',(.95,.35,.25)))):
        S=ScarS(P,x,.4,.47); S.posa((2.6,2.2,4.6)[i],('acqua','vapore',None)[i],0. if i!=1 else -.9); prima=set(bpy.data.objects); testo_p(P,x-3.1,3.6,.90,a,ca if a!='48°' else fr,-.03,'prima9'); testo_p(P,x+3.0,-3.6,.90,b,ca if b in('148°',) else (bi if b=='100°' else fr),-.03,'dopo9'); [testo_p(P,x,-5.6-1.05*j,.80,r,T(n,c),-.03,'gradi5') for j,r in enumerate(t.split('|'))]; D.append([o for o in bpy.data.objects if o not in prima])
    def anim(f): [setattr(o,'hide_render',f<4+k*18) for k,L in enumerate(D) for o in L]
    return dict(n=62,anim=anim,camp=8,lastra=48,mobili=[o for L in D for o in L],mar=.03)
@ripresa
def n09_vapore():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ve=T('tug9',(.56,.57,.59)); polig(P,[(-12.8,-5.6),(12.8,-5.6),(12.8,-2.6),(-12.8,-2.6)],ve,.004,'tubo_v9'); polig(P,cerchio_p(-5.0,-2.9,.22,14),T('sc4',(.05,.05,.06)),-.002,'foro_tubo'); x0,y0=-5.0,-2.6; rg=np.random.default_rng(4); inv=[tratti_p(P,[(x0+d*(.10+.16*i),y0+.4+i*.75),(x0+d*(.10+.16*(i+.55)),y0+.4+(i+.55)*.75)],.10,T('ro1',(.98,.45,.30)),-.004,'invisibile9') for d in (-1,1) for i in range(5)]; N_=[]
    for i in range(44): r=rg.uniform(.45,1.15); o=polig(P,cerchio_p(0,0,r,18),T('nuv%d'%(i%3),((.80,.83,.86),(.88,.90,.92),(.72,.76,.80))[i%3]),-.002-.0001*i,'nuvola9'); o['nome']='nuvola9'; N_.append((o,o.matrix_world.copy(),rg.uniform(0,1),rg.uniform(-1,1)))
    l1=[testo_p(P,5.6,-.2,.90,'QUI NON SI VEDE',T('ro1',(.98,.45,.30)),-.03,'invisibile9'),testo_p(P,5.6,-1.4,.90,'150 GRADI',T('ro1',(.98,.45,.30)),-.03,'invisibile9')]+freccia_p(P,[(.6,-.8),(-3.6,-.8)],.16,T('ro1',(.98,.45,.30)),-.02,'invisibile9'); l2=[testo_p(P,5.6,4.6,.90,'QUI SI VEDE LA NUVOLA',T('sc3',(.97,.97,.95)),-.03,'nuvola9')]
    def anim(f):
        for o,m,u0,d in N_: u=(f/46.+u0)%1; y=1.4+5.2*u; w=.5+1.9*u; o.matrix_world=Matrix.Translation(v3(x0+d*w,y,0))@Matrix.Diagonal((.6+.7*u,1,.6+.7*u,1))@m
        [setattr(o,'hide_render',f<20) for o in l1]; [setattr(o,'hide_render',f<36) for o in l2]; [setattr(o,'hide_render',(i+f//2)%5==0) for i,o in enumerate(inv)]
    return dict(n=62,anim=anim,camp=8,lastra=48,mobili=[d[0] for d in N_]+l1+l2+inv,mar=.03)
@ripresa
def n09_colpo():
    P=foglio_s(((0,0,44),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ve,va,aq=T('tug9',(.56,.57,.59)),T('vap9',(.70,.74,.78)),T('acq1',(.16,.42,.52)); L=[(-13,0),(9.0,0),(9.0,7.6)]; nastro_l(P,L,4.0,ve,.012,'tubo_v9'); nastro_l(P,L,3.1,T('int9',(.10,.12,.14)),.010,'tubo_v9'); V=[polig(P,[(-13,-1.55),(x,-1.55),(x,1.55),(-13,1.55)],va,.006,'vapore9') for x in np.linspace(-12.6,6.2,22)]; Q=[polig(P,[(x,-1.55),(x+a,-1.55),(x+a,-1.55+h),(x+a*.55,-1.55+h*1.05),(x,-1.55+h)],aq,.004,'condensa9') for x,a,h in [(-9.0+15.2*u,13.2*(1-u)+4.35*u,.75+2.35*u) for u in np.linspace(0,1,22)]]; X_=[quadri_p(P,[[(10.55+r*math.cos(a-.16),0+r*math.sin(a-.16)) if False else (10.6+.9*math.cos(a-.14),.9*math.sin(a-.14)),(10.6+.9*math.cos(a+.14),.9*math.sin(a+.14)),(10.6+2.4*math.cos(a),2.4*math.sin(a))] for a in np.linspace(-1.2,1.2,6)],T('ge1',(.95,.85,.35)),-.02,'urto9')]
    def anim(f): u=fra1(f,16,34)**2; j=min(21,int(u*21.99)); [setattr(o,'hide_render',i!=j) for i,o in enumerate(V)]; [setattr(o,'hide_render',i!=j) for i,o in enumerate(Q)]; X_[0].hide_render=not(34<=f<46)
    return dict(n=54,anim=anim,camp=8,lastra=48,mobili=V+Q+X_,mar=.03)
@ripresa
def n09_valvole():
    Z=vap9(((30,138,170),(-8,97,14),40,9,(-8,97,18)))
    def anim(f): gira_p(Z,'v.valv_1.leva',(-60,97.1,18),(0,1,0),-math.radians(90)*sm(fra(f,6,40))); gira_p(Z,'v.valv_2.leva',(46,97.1,18),(0,1,0),-math.radians(90)*sm(fra(f,48,70)))
    return dict(n=78,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('v.valv_1.leva','v.valv_2.leva'),mar=.03)
@ripresa
def n09_filtro():
    Z=vap9(((2,72,92),(-31,86,17),48,8,(-31,86,20))); A_,u=attrezzo('chiave_rullino'); Q=AV.to_track_quat('Z','Y').to_matrix().to_4x4(); c=Vector((-29.8,83.8,18))
    def anim(f): e1=1-sm(fra(f,2,14)); e2=sm(fra(f,44,54)); g,h,al=corse(f,16,2,75.); posa_chiave(u,c,AV,(0,0,1),h-8,alto=.6+13*e1+1.2*al+3*e2,via=16*e2,entra=(4*e1,0,9*e1+6*e2)); w0=sm(fra(f,42,60)); gt=math.radians(g)+w0*4.4; q=fra1(f,16,60); t=.35*g/150+.65*w0; s=sm(fra(f,60,76)); w=sm(fra(f,66,90)); Z.metti('v.filtro.tappo',Matrix.Translation(AV*(2.2*t+9*s)+Vector((4*s,-6*s,6*s)))@Matrix.Translation(c)@Matrix.Rotation(gt,4,AV)@Matrix.Translation(-c)@Z.MW['v.filtro.tappo']); Z.metti('v.filtro.rete',Matrix.Translation(AV*(13*w)+Vector((1*w,0,7*w*w)))@Z.MW['v.filtro.rete'])
    return dict(n=96,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.chiave_rullino')+Z.oggetti('v.filtro.tappo','v.filtro.rete'),mar=.03)
@ripresa
def n09_coperchio():
    Z=vap9(CS9); O=(2,3,1,4)
    def anim(f):
        for k,i in enumerate(O): a=sm(fra(f,4+k*10,22+k*10)); c={1:(-14,96,28.6),2:(2,96,28.6),3:(-14,85,28.6),4:(2,85,28.6)}[i]; Z.metti(f'v.vite_{i}',Matrix.Translation((0,-3*a*a,13*a))@Matrix.Translation(Vector(c))@Matrix.Rotation(11*a,4,'Z')@Matrix.Translation(-Vector(c))@Z.MW[f'v.vite_{i}']); [setattr(o,'hide_render',a>=1) for o in Z.oggetti(f'v.vite_{i}')]
        s=sm(fra(f,56,84)); Z.metti('v.coperchio',Matrix.Translation((15*s,-2*s,13*s))@Z.MW['v.coperchio'])
    return dict(n=90,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('v.vite_1','v.vite_2','v.vite_3','v.vite_4','v.coperchio'),mar=.03)
@ripresa
def n09_gall():
    Z=vap9(CS9,via=('v.coperchio','v.vite_1','v.vite_2','v.vite_3','v.vite_4')); bpy.context.view_layer.update()
    dn,_=mat('ghisa_dentro9',c=(.085,.070,.060),m=.35,r=.62); T=scatola('scava9',v3(-6,91.5,20.6),(16.0*K,16.0*K,15.6*K),dn,1.1*K); bpy.context.view_layer.update()
    import bmesh
    for o in [q for q in Z.oggetti('v.scar') if q.type=='MESH']:
        B_=bmesh.new(); B_.from_mesh(o.data); bmesh.ops.remove_doubles(B_,verts=B_.verts,dist=2e-4); bmesh.ops.holes_fill(B_,edges=[e for e in B_.edges if e.is_boundary],sides=0); bmesh.ops.recalc_face_normals(B_,faces=B_.faces); B_.to_mesh(o.data); B_.free(); o.data.update()
        b=o.modifiers.new('scava','BOOLEAN'); b.object=T; b.operation='DIFFERENCE'; b.solver='EXACT'; b.material_mode='TRANSFER'; bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.remove(b); o.data=me; w=o.modifiers.new('normali','WEIGHTED_NORMAL'); w.mode='FACE_AREA'; w.weight=100
    bpy.data.objects.remove(T)
    ot,_=mat('ottone_s9',c=(.72,.50,.19),m=1.,r=.28); bu,_=mat('buio_s9',c=(.01,.01,.01),r=1.); se=cil('v.sede',[(.42,0),(1.5,0),(1.5,.9),(1.3,1.1),(.62,1.1),(.42,.9)],ot,6,True,False); se.matrix_world=Matrix.Translation(v3(-1.7,86.6,13.2))@Matrix.Rotation(math.pi/2,4,'X'); fo=cil('v.sede',[(.001,.5),(.44,.5)],bu,24); fo.matrix_world=se.matrix_world.copy(); [q.__setitem__('nome','v.sede') for q in (se,fo)]
    def anim(f): s=sm(fra(f,4,44)); Z.metti('v.gall',Matrix.Translation((4*s*s,3*s,24*s))@Z.MW['v.gall'])
    return dict(n=52,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('v.gall'),mar=.03)
