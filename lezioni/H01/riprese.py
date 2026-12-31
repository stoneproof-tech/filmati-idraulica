
for _p in ('/home/claude/corso/lezioni/G05/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CH1=((32,64,128),(12,33,27),40,8,(12,36,32)); CH1F=((-16,34,56),(6.6,55.8,3.8),52,8,(7.5,56,4)); CH1P=((44,50,86),(20.0,65.6,31),55,8,(20,66,36))
def carta_fondo(x=8,y=16.4,z=30,w=30.,h=21.): fo=scat('fondo_nuovo',-52,52,y-1.6,y-.12,4,55,legno_c('legno_n9',(.62,.52,.38),(.74,.64,.50),0,.5,.05),.1); w_,n=mat('carta9',c=(.90,.90,.88),r=.85,sss=.1); a=scatola('foglio9',v3(x,y,z),(w*K,h*K,.006),w_,.0); a.rotation_euler=(0,0,.10); a['nome']='foglio9'; return a
def cucinaH(cam,torcia=(40,62,90),e=70): Z=cucina9a(cam,TUT9+('cas.muffa',),False,fondo=False,torcia=None); l=torcia_luce(torcia,cam[1],e); l.data.spot_size=math.radians(44); l.data.shadow_soft_size=.12; return Z
@ripresa
def h01_foglio(): Z=cucinaH(CH1); carta_fondo(); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def h01_fermo():
    Z=cucinaH(CH1F,(-30,58,60),46); g=goccia_mesh(); q=goccia_mesh(); c=in_cm(Z.centro('flex_f.dado')); p0=(c[0]-.5,c[1]-1.3,c[2]+1.0)
    def anim(f): u=f%34; r=.10+.24*min(1,u/26.); g.location=v3(p0[0],p0[1]-r*.8,p0[2]); g.scale=(r*K,)*3; g.hide_render=u>26; w=(u-26)/24.; y=p0[1]-.5-490*w*w; q.hide_render=not(w>=0 and y>34); q.location=v3(p0[0],y,p0[2]); q.scale=(.032,.032,.040)
    return dict(n=68,anim=anim,camp=10,lastra=64,mobili=[g,q],mar=.03)
@ripresa
def h01_piena():
    Z=cucinaH(CH1P,(52,60,84),60); g=goccia_mesh(); q=goccia_mesh(); c=in_cm(Z.centro('ghiera_pil_dx')); p0=(c[0]+3.4,c[1]-1.2,c[2]+3.2)
    def anim(f): u=f%30; r=.14+.32*min(1,u/23.); g.location=v3(p0[0],p0[1]-r*.8,p0[2]); g.scale=(r*K,)*3; g.hide_render=u>23; w=(u-23)/24.; y=p0[1]-.5-490*w*w; q.hide_render=not(w>=0 and y>38); q.location=v3(p0[0],y,p0[2]); q.scale=(.044,.044,.056)
    return dict(n=60,anim=anim,camp=10,lastra=64,mobili=[g,q],mar=.03)
def sezpil1(cam=((0,.6,22),(0,.6,0),56,11,(0,0,0))):
    sala_sez(cam,(.055,.075,.095)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; ac,cr,gh=T('acc1',(.50,.52,.55)),T('cro3',(.66,.68,.71)),T('gh9',(.80,.80,.78))
    for s_ in (1,-1): polig(P,[(s_*2.6,.0),(s_*3.4,.0),(s_*3.9,.35),(s_*9,.75),(s_*9,1.0),(s_*3.8,.60),(s_*3.35,.25),(s_*2.6,.25)],ac,0.,'lavello'); polig(P,[(s_*1.9,.50),(s_*3.7,.95),(s_*3.75,1.1),(s_*1.7,.72),(s_*1.7,-4.6),(s_*1.95,-4.6),(s_*1.95,.40)],cr,-.004,'pil_dx'); polig(P,[(s_*1.98,-.42),(s_*3.5,-.42),(s_*3.5,-1.5),(s_*1.98,-1.5)],gh,-.003,'ghiera_pil_dx')
    return P,T
def gomme1(P,T,buona): go=T('gua6',(.72,.07,.05)) if buona else T('gomv',(.24,.17,.14)); return [polig(P,[(s_*2.0,.27),(s_*3.30,.27),(s_*3.66,.62),(s_*3.60,.88),(s_*2.0,.48)] if buona else [(s_*2.0,.27),(s_*2.9,.27),(s_*3.0,.40),(s_*2.7,.55),(s_*2.0,.46)],go,-.006,'gomma1') for s_ in (1,-1)]+[polig(P,[(s_*2.05,-.02),(s_*3.4,-.02),(s_*3.4,-.38),(s_*2.05,-.38)],go,-.006,'gomma1') for s_ in (1,-1)]
@ripresa
def h01_sezione():
    P,T=sezpil1(); gomme1(P,T,False); aq=T('acq1',(.16,.42,.52)); polig(P,[(-9,1.0),(-3.8,.60),(-3.7,1.0),(-1.7,.72),(-1.7,-4.6),(1.7,-4.6),(1.7,.72),(3.7,1.0),(3.8,.60),(9,1.0),(9,4.6),(-9,4.6)],aq,.02,'acqua'); L=[polig(P,[(3.75,1.05),(3.82,.62),(3.36,.27),(2.75,.24),(2.35,-.02),(2.10,-.02),(2.0,-.40),(1.98,-y),(2.12,-y),(2.18,-.45),(2.45,.0),(2.85,.18),(3.45,.20),(3.95,.60),(3.9,1.05)] if y>.5 else [(3.75,1.05),(3.82,.62),(3.36,.27),(3.0,.27),(3.0,.20),(3.45,.20),(3.95,.60),(3.9,1.05)],aq,-.008,'perdita') for y in np.linspace(.3,4.4,12)]
    def anim(f): j=int(sm(fra(f,6,48))*11); [setattr(o,'hide_render',f<6 or i!=j) for i,o in enumerate(L)]
    return dict(n=58,anim=anim,camp=8,lastra=48,mobili=L,mar=.03)
@ripresa
def h01_nuova():
    P,T=sezpil1(); G=gomme1(P,T,True); aq=T('acq1',(.16,.42,.52)); polig(P,[(-9,1.0),(-3.8,.60),(-3.7,1.0),(-1.7,.72),(-1.7,-4.6),(1.7,-4.6),(1.7,.72),(3.7,1.0),(3.8,.60),(9,1.0),(9,4.6),(-9,4.6)],aq,.02,'acqua'); return dict(n=1,anim=lambda f:None,camp=18,lastra=88)
@ripresa
def h01_ghiera():
    Z=cucinaH(CH1P,(52,60,84),60); [Z.mostra(i,False) for i in ('sif_c','scar.d2','scar.d3','scar.d4','tubo_vasche','att_lavast','tubo_lavast') if i in Z.P]
    def anim(f): t=min(1,max(0,fra1(f,4,46))); s=sm(fra(f,50,70)); Z.muovi('ghiera_pil_dx',giri=2.6*t,lungo=1.8*t+13*s)
    return dict(n=76,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('ghiera_pil_dx'),mar=.03)
@ripresa
def h01_carte():
    Z=cucinaH(((48,56,104),(19.5,52.5,31),33,8,(20,53,36)),(54,62,92),66); ba,_=mat('carta_b',c=(.36,.37,.37),r=.45,coat=.35)
    for (x,y,z),k,ry,bag in (((20,69.0,33.5),2.95,40,False),((20,61.4,33.5),2.05,-20,True),((20,37.6,33.5),3.0,15,False)):
        A_,c=attrezzo('carta_avvolta'); c.matrix_basis=W0@Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(ry),4,'Y')@Matrix.Diagonal((k,1.1,k,1))
        for o in A_.oggetti('a.carta_avvolta'):
            o['nome']='carta_bagnata' if bag else 'carta_asciutta'
            if bag: [setattr(q,'link','OBJECT') or setattr(q,'material',ba) for q in o.material_slots]
    g=goccia_mesh(); g.location=v3(22.4,58.9,36.6); g.scale=(.036,.036,.046); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
