

YA2,PL2,GA2=53.,.23,6.
AZ2=lambda z: Matrix.Translation((0,YA2,z))@gx9(-90,'X')
NO2=('mano','sifone.corpo','sifone.fondello','sifone.canotto','sifone.guarnizione','sifone.ghiera_canotto','sifone.ghiera_alta','sifone.ghiera_tubo','sifone.tubo','rosone','canotto','segno')
def buco2(Z):
    Z.mostra('bocca_lavabo',False); Z.mostra('scarico_lavabo',False); bu=mat('buio2',c=(.006,.006,.006),r=1.)[0]
    for o in [q for q in Z.oggetti('muro') if q.type=='MESH']:
        ms=[x.material for x in o.material_slots]; t=torn9('t',[(0,-3),(2.37,-3),(2.37,15.5),(0,15.5)],bu); posa9(t,AZ2(0)); bpy.context.view_layer.update(); G9['scava'](o,[t]); me=o.data; me.materials.clear(); [me.materials.append(m) for m in ms]; [setattr(x,'link','DATA') for x in o.material_slots]; me.polygons.foreach_set('material_index',[0]*len(me.polygons)); [me.attributes.remove(a) for a in list(me.attributes) if 'normal' in a.name and not a.is_required]; me.polygons.foreach_set('use_smooth',[False]*len(me.polygons)); me.update()
    gr=mat('pp_g2',c=(.30,.315,.33),r=.42)[0]; go=mat('gomma_n2',c=(.022,.022,.024),r=.40)[0]
    B=[torn9('scarico_lavabo',[(2.02,-.12),(2.36,-.12),(2.36,5.6),(1.95,5.9),(1.95,15.),(1.72,15.),(1.72,5.05),(2.02,5.0)],gr),torn9('scarico_lavabo',[(0,14.),(1.8,14.),(1.8,14.2),(0,14.2)],bu),torn9('gomma_muro',[(1.61,-.30),(2.22,-.30),(2.32,-.24),(2.32,-.135),(2.0,-.125),(1.99,1.9),(1.90,2.15),(1.66,2.2),(1.61,2.05),(1.72,1.8),(1.61,1.5),(1.72,1.2),(1.61,.9),(1.72,.6)],go)]; posa9(B,AZ2(0)); return B
def porta2(Z,x=0.,y=0.,z=0.,giu=0.,g=0.):
    for i in SIF+TUB_SIF: Z.muovi(i,su=(x,y-(giu if i=='sifone.ghiera_alta' else 0),z),giri=g/360 if i=='sifone.ghiera_alta' else 0.)
SIN2=lambda i,s=1.,via=0.: P9(i,(0,46.4,26),(0,1,0),ang9(150,'y'),3.62,s,(-30,26,62),via=via)
@ripresa
def e02_alta():
    Z=bagno_e02(C2_ALTA); L=Mano9('left'); D=Mano9('right'); D.pmin=.8; D.pz=-.9; U=(0,1,0); an=lambda g: ang9(g,'y'); yt,ra=59.3,2.74; gt=(58,44,6); fu=(54,40,24); fg=(104,30,34); a1,a2=-98,-38; c=(0,yt,26)
    KS=[P9(.2,fu,U,an(-50),ra,.3,fg),P9(4,c,U,an(a1),ra,.45,gt,(3,2,0),via=.5),P9(4.8,c,U,an(a1),ra,1.,gt),P9(11,c,U,an(a2),ra,1.,gt),P9(11.8,c,U,an(a2),ra,.45,gt,via=.4),P9(16,c,U,an(a1),ra,.45,gt,via=.4),P9(16.8,c,U,an(a1),ra,1.,gt),P9(23.2,c,U,an(a2),ra,1.,gt),P9(28.4,c,U,an(a2),ra,1.,gt),P9(29.2,c,U,an(a2),ra,.4,gt,via=.8),P9(35,fu,U,an(-30),ra,.3,fg)]
    def anim(f):
        i=f/1.25; gA=(a2-a1)*(sm(fra(i,4.8,11))+sm(fra(i,16.8,23.2))) if i<24.4 else 360*GA2; giu=gA/360*PL2+(1.7-GA2*PL2)*sm(fra(i,25.2,28)); porta2(Z,giu=giu,g=gA); mossa9(L,i,[SIN2(0)]); mossa9(D,i,KS,piu=(0,-giu,0)); [setattr(o,'hide_render',bool(i<.3 or i>34.9)) for o in D.O]
    return dict(n=52,anim=anim,camp=8,lastra=48,mobili=Z.oggetti('sifone.ghiera_alta')+D.O,mar=.03,fuori_no=NO2)
@ripresa
def e02_tubo():
    Z=bagno_e02(((62,37,78),(2,51.0,13),46,8,(0,53,14))); B=buco2(Z); L=Mano9('left'); D=Mano9('right'); N=(0,0,1); gd=(48,24,40); a=(0,YA2,12.1); gi=28
    KD=[P9(.2,(46,34,30),N,ang9(20),1.62,.3,(90,20,50)),P9(6.4,a,N,ang9(gi),1.62,.35,gd,(5,-3,0),via=.6),P9(7.6,a,N,ang9(gi),1.62,1.,gd)]
    def anim(f): i=f/1.25; e=ESCE*sm(fra(i,8,40)); porta2(Z,z=e,giu=1.7,g=360*GA2); mossa9(L,i,[SIN2(0)],piu=(0,0,e)); mossa9(D,i,KD,piu=(0,0,e)); [setattr(o,'hide_render',bool(i<.3)) for o in D.O]
    return dict(n=60,anim=anim,camp=8,lastra=48,mobili=Z.oggetti(*SIF,*TUB_SIF)+L.O+D.O,mar=.03,fuori_no=NO2)
@ripresa
def e02_giu():
    Z=bagno_e02(((44,64,140),(0,35,20),46,8,(0,40,30))); B=buco2(Z); L=Mano9('left'); D=Mano9('right')
    def anim(f): i=f/1.25; s=sm(fra(i,2.4,32)); q=(0,-12.5*s,ESCE+1.5*s); porta2(Z,*q,giu=1.7,g=360*GA2); mossa9(L,i,[SIN2(0)],piu=q); mossa9(D,i,[P9(0,(0,YA2,12.1),(0,0,1),ang9(28),1.62,1.,(48,24,40))],piu=q)
    return dict(n=46,anim=anim,camp=8,lastra=44,mobili=Z.oggetti(*SIF,*TUB_SIF)+L.O+D.O,mar=.03,fuori_no=NO2)
