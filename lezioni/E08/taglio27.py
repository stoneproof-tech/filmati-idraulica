







YO27=21.0; XS27=-26.; PE27=.042; yt27=lambda x: YO27-PE27*(x+21.)
XA27=-9.2; YV27=yt27(XA27)+10.5
_c27=__import__('os').environ.get
C27=eval(_c27('CAM27','((-58,17,138),(1.5,28.6,-8),58,13,(0,26,0))')); C27D=eval(_c27('CAM27D','((-33,27,52),(-8.8,30.4,0),62,11,(-9,30,2))')); C27M=eval(_c27('CAM27M','((-66,60,134),(1.5,42.,-6),52,13,(0,42,0))'))
def colonna27(cam,valvola=None):
    from types import SimpleNamespace; S=SimpleNamespace(); luce_tagliato(); cam_cm(*cam); P=S.P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); a,b=pvc_grigio(); pv=mat('pvc_ar',c=(.72,.26,.07),r=.38)[0]; pt=tinta_taglio('pvc_ar_t',(.92,.40,.12)); y0=yt27(0); y16=yt27(16.); D=(y16-4.9)-25.4; nic=valvola=='muro'
    LW=[(-2,yt27(-2),1.8,1.8),(6,yt27(6),1.8,1.8),(16,y16,1.8,1.8),(20.2,y16-.8,2.0,2.0),(23.2,y16-3.1,2.7,2.2),(25.0,y16-4.9,3.4,2.4)]; S.c=Canale(P,LW,160,ang=[(0,0,0),(.80,0,0),(1,0,1)]); S.col=Canale(P,[(XC,92,5.0,5.0),(XC,-40,5.0,5.0)],60); xb=S.c.dove(17.0,y16-.1)
    S.c.pezzo(a,b,.22,S.c.dove(5.6,yt27(5.6)),xb,'scarico_lavabo',fuori_m=a); S.c.pezzo(pv,pt,.30,xb-.004,1.,'colonna',fuori_m=pv); S.col.pezzo(pv,pt,.32,nome='colonna',lati=(0,0),fuori_m=pv); [polig(P,Q,pt,-.01,'colonna') for Q in ([(XC+5,-40),(XC+5.32,-40),(XC+5.32,92),(XC+5,92)],[(XC-5.32,-40),(XC-5,-40),(XC-5,21.9+D),(XC-5.32,21.9+D)],[(XC-5.32,28.9+D),(XC-5,28.9+D),(XC-5,92),(XC-5.32,92)])]
    muro_vero(-36,88,-62,(y0,3.5),(YN0,YN1,11.3,-7.8) if nic else None,(7.0,y0+2.4,YN0+.4,2.9) if nic else None); cavedio(12.1,42.,-40,92,-26.); piastrelle_fondo(-96,0,-36,88,-62.); bicchiere_muro(P,y0,tubo_r=1.62); rosone_t(P,-.05,y0+.04,1.64)
    anello_x(P,16.6,y16,[(2.04,-2.6),(2.95,-2.6),(3.1,-2.3),(3.1,-1.5),(2.9,-1.2),(2.9,1.0),(2.3,1.9),(2.04,1.9)],pv,'colonna',pt); anello_x(P,16.6,y16,[(2.03,-2.2),(2.5,-2.2),(2.5,-1.5),(2.03,-1.5)],mat('gom_b',c=(.022,.022,.024),r=.5)[0],'colonna'); colonna_vera(P,XC,None,giunti=((40.,46.),(-6.,0.)))
    lavabo_tagliato(); rubinetto_intero(); ott=tinta_taglio('tg_ott',(.80,.58,.20)); cro=mat('cro_pil',c=(.80,.81,.82),m=1.,r=.12)[0]; q=XS27; giro(P,[(1.57,.3),(3.0,.32),(3.05,.12),(2.09,.0),(2.09,-12.6),(1.57,-12.6)],q,40.6,0,cro,ott,'piletta',64); giro(P,[(2.1,-2.0),(3.3,-2.0),(3.3,-3.2),(2.1,-3.2)],q,40.6,0,mat('ott_p',c=(.70,.50,.18),m=1.,r=.3)[0],ott,'piletta.sotto',6); giro(P,[(2.12,-1.55),(3.4,-1.55),(3.4,-1.98),(2.12,-1.98)],q,40.6,0,mat('gom_b',c=(.022,.022,.024),r=.5)[0],tinta_taglio('tg_gom8',(.05,.05,.052)),'piletta.sotto',48)

    chi=['corpo','tazza','canotto','ghiera_canotto','ghiera_alta','gomma_su','gomma_canotto','gomma_tazza','ghiera_tubo','gomma_tubo']+([] if valvola=='sotto' else ['tubo']); O=SV9['sifone01'](SV9['mats01'](),26.,0.,False,False); bpy.context.view_layer.update(); T=W0@Matrix.Translation((q,YO27,0))@W0.inverted(); g=math.degrees(math.atan(PE27)); PD=W0@Matrix.Translation((5.0,0,0))@gx9(-g,'Z')@Matrix.Translation((-5.0,0,0))@W0.inverted()
    de=mat('sif_dentro27',c=(.60,.61,.62),m=.6,r=.34)[0]; go=mat('gomma_t9',c=(.028,.028,.030),r=.6)[0]; S.si={}
    for k,o in O.items():
        [bpy.data.objects.remove(c) for c in list(o.children)]
        if k not in chi: bpy.data.objects.remove(o); continue
        M=o.matrix_world.copy(); o.data.transform(T@(PD if k in ('tubo','ghiera_tubo','gomma_tubo') else Matrix.Identity(4))@M); o.matrix_world=Matrix.Identity(4); gm=k.startswith('gomma'); o.data.materials.clear(); o.data.materials.append(go if gm else de); mezzo9(o,'z',0.,go if gm else mat('tag9_'+k,c=TAG9[k],r=.55)[0]); o['nome']={'gomma_su':'guarnizione_alta','gomma_tubo':'gomma_tubo','gomma_canotto':'gomma_canotto'}.get(k,NOM9.get(k,k)); S.si[k]=o

    S.sale=None; bi=mat('pp_bi',c=(.80,.80,.78),r=.32,coat=.2)[0]; bt=tinta_taglio('pp_bi_t',(.80,.80,.77))
    if valvola=='sotto': S.tv=Canale(P,[(-22.6,yt27(-22.6),1.42,1.42),(4.4,yt27(4.4),1.42,1.42)],60); S.tv.pezzo(bi,bt,.18,0,1,'tubo_valvola',fuori_m=bi); S.at=Canale(P,[(XA27,yt27(XA27)+.4,1.79,1.79),(XA27,YV27,1.79,1.79)],30); S.at.pezzo(bi,bt,.21,.10,1,'attacco_valvola',fuori_m=bi); giro(P,[(1.60,-3.4),(1.86,-3.4),(2.1,-3.1),(2.1,3.1),(1.86,3.4),(1.60,3.4)],XA27,yt27(XA27),-90-g,bi,bt,'tubo_valvola',56)
    if nic: S.sal=Canale(P,[(7.0,yt27(7.)+.3,1.8,1.8),(7.0,YV,1.8,1.8)],30); S.sal.pezzo(a,b,.22,.04,1,'scarico_lavabo',fuori_m=a); S.sale=[o for o in bpy.data.objects if o.get('nome')=='scarico_lavabo'][-1]; giro(P,[(2.04,2.0),(2.75,2.0),(2.9,2.3),(2.9,5.2),(2.6,5.5),(2.04,5.5)],7.0,yt27(7.),0,a,b,'scarico_lavabo',56)

    S.F=Faccia(P,-30,6,YO27-13,YO27+4,.03,acqua_tagliata_l('acqua_vista8',1.5,(.10,.34,.46),(.52,.74,.82))); R_=[(2.45,-12.42),(3.02,-12.12),(3.32,-11.72),(3.32,-10.37),(2.90,-9.93),(2.90,-9.60),(2.95,-9.5),(2.95,-8.0),(3.21,-7.72),(3.21,2.0)]; w=lambda L: np.array([(q+x,YO27+y) for x,y in L])
    zt=S.F.zona([w([(r,y) for r,y in R_]+[(-r,y) for r,y in R_[::-1]])]); m1=S.F.zona([w([(-1.60,-10.2),(1.60,-10.2),(1.60,3.),(-1.60,3.)])]); S.zi=S.F.zona([w([(-1.45,-10.25),(1.45,-10.25),(1.45,3.),(-1.45,3.)])]); S.za=np.clip(zt.astype(int)-m1,0,255).astype(np.uint8); S.mp=acqua_tagliata_l('acqua_pelo8',1.0,(.10,.34,.46),(.52,.74,.82)); S.pe=[]
    for r0,r1,n_ in ((.0,1.44,'pi'),(1.61,2.93,'p1'),(1.61,3.20,'p2'),(.0,3.0,'p3')): o=torn_s('acqua',[(max(r0,.001),0),(r1,0),(r1,-.02),(max(r0,.001),-.02)],S.mp,(q,YO27,0),0.,math.pi,40); S.pe.append(o)
    livelli27(S,-1.45,-1.45); return S
def livelli27(S,l,r,fuori=0.):
    F=S.F; M=[F.livello(S.zi,YO27+l) if l>-10.2 else None,F.livello(S.za,YO27+r)]; M=[m for m in M if m is not None]
    if fuori>.02: r_=1.42; a,b=XS27+3.21,5.6; M.append(F.zona([np.array([(a,yt27(a)-r_),(b,yt27(b)-r_),(b,yt27(b)-r_+fuori),(a,yt27(a)-r_+fuori)])]))
    F.mostra(*M); pi,p1,p2,p3=S.pe; pi.hide_render=l<=-10.2; p2.hide_render=not r>-7.7; p1.hide_render=not(-7.7>=r>-10.2); p3.hide_render=r>-10.2
    for o,h in ((pi,l),(p1,r),(p2,r),(p3,r)): o.matrix_world=Matrix.Translation(v3(0,h,0)-v3(0,0,0))
VIAP27=[(29,2,2.6),(27.5,11,2.0),(22.5,17.0,1.4),(10,yt27(10),1.1),(-6,yt27(-6),1.0),(-19,yt27(-19),.9),(-22.6,YO27-.2,.7),(-23.6,YO27-2.5,.6),(-23.65,YO27-8.5,.55),(-24.2,YO27-10.7,.35),(-25.2,YO27-10.7,.35),(-26,YO27-8.8,.7),(-26,28,.9),(-26,40,1.0),(-26,47,3.0),(-24,57,5.0)]
@ripresa
def e08_risucchio():
    S=colonna27(C27); w=AcquaT('e08_col',Faccia(S.P,23,37,-14,62,.06)); n=math.ceil(G8/PASSO); rg=np.random.default_rng(4); B=[bolla8() for _ in range(26)]; T=[(rg.uniform(33,66),rg.uniform(.16,.42),rg.choice([-1,1]),rg.uniform(-.35,.35)) for _ in B]
    def anim(f):
        w.posa(min(round(f/PASSO),n-1)); t=sm(fra(f,20,34)); u=sm(fra(f,36,66)); q=.35*math.sin(f*1.3)*max(0,1-abs(f-50)/18); l=-1.45-4.6*t-5.0*sm(fra(f,34,46)); r=-1.45+.75*t*(1-u)-9.6*u+q; l=max(l,-10.3) if f<60 else -11.; livelli27(S,l,r,1.0*sm(fra(f,22,30))*(1-sm(fra(f,58,68))))
        for o,(t0,s,la,d) in zip(B,T): k=(f-t0)/9.; y=-10.4+(r+10.4)*min(1,max(0,k)); o.hide_render=bool(k<0 or k>1 or r<-9.6); x=la*(1.55+.75*min(1,2.5*k)+.25*math.sin(k*9+t0)+d*.4*k); o.location=v3(XS27+x,YO27+y,-.35); o.scale=(s*K,)*3
    return dict(n=G8,anim=anim,camp=8,lastra=36,mobili=lambda f:[w.F.o,w.w.o,S.F.o]+S.pe+B,bordo=(.10,.98,.0,1),mar=.02)
@ripresa
def e08_dopo():
    S=colonna27(C27); livelli27(S,-11.4,-11.4); O=Odore(S.P,VIAP27,100,r=(.45,1.05),seme=3)
    def anim(f): O.posa(f,130)
    return dict(n=80,anim=anim,camp=8,lastra=36,mobili=O.oggetti,mar=.02)
def aria27(): dx,dy=XA27-7.,YV27-64.6; return [(-13.5,8,2.4),(-16.6,17,1.7),(-17.6,24.5,1.0),(3.1+dx,63.9+dy,.45),(4.4+dx,64.7+dy,.28),(4.5+dx,66.7+dy,.24),(5.0+dx,67.62+dy,.18),(5.9+dx,67.6+dy,.22),(6.8+dx,66.2+dy,.45),(XA27,YV27-2.6,.8),(XA27,yt27(XA27)+2.2,.8),(XA27+2.2,yt27(XA27+2.2),.8),(0,yt27(0),.9),(10,yt27(10),1.0),(18,yt27(18)-.3,1.1),(26,14,1.8),(30,4,3.0),(30,-6,3.5),(30,-14,3.5)]
@ripresa
def e08_valvola():
    S=colonna27(C27,'sotto'); w=AcquaT('e08_col',Faccia(S.P,23,37,-14,62,.06)); n=math.ceil(G8/PASSO); Vv=ValvolaV(XA27,YV27,0,FETTA8); O=Odore(S.P,aria27(),90,r=(.30,.70),seme=6,**AZZ)
    def anim(f): w.posa(min(round(f/PASSO),n-1)); a=sm(fra(f,20,28))*(1-sm(fra(f,76,88))); Vv.apri(a*(1+.03*math.sin(f*.30))); O.posa(f,70,1.,a); q=.12*math.sin(f*.9)*a; livelli27(S,-1.45-q,-1.47+q*.3)
    return dict(n=G8,anim=anim,camp=8,lastra=36,mobili=lambda f:[w.F.o,w.w.o,S.F.o]+S.pe+O.oggetti+Vv.tutti,bordo=(.0,.98,.0,1),mar=.02)
@ripresa
def e08_dentro():
    S=colonna27(C27D,'sotto'); Vv=ValvolaV(XA27,YV27,0,FETTA8); D=Odore(S.P,[(4,yt27(4),.9),(XA27+2.5,yt27(XA27+2.5),.9),(XA27,yt27(XA27)+1.6,.9),(XA27,YV27-3.,1.),(XA27,YV27+1.2,.9),(XA27,YV27+3.7,.8),(XA27-1.0,YV27+4.3,.5),(XA27-2.6,YV27+3.9,.3)],40,r=(.18,.36),seme=2); O=Odore(S.P,aria27()[:12],130,r=(.13,.28),seme=6,**AZZ)
    def anim(f): a=sm(fra(f,34,42)); Vv.apri(a*(1+.03*math.sin(f*.30))); D.posa(f,110,1.,1-sm(fra(f,30,40))); O.posa(f,60,1.,a)
    return dict(n=84,anim=anim,camp=8,lastra=40,mobili=lambda f: D.oggetti+O.oggetti+Vv.m,mar=.02)
@ripresa
def e08_monta():
    S=colonna27(C27M,'muro'); Vv=ValvolaV(7,YV); L=griglia8(S); sal=S.sale; bpy.context.view_layer.update(); M0=sal.matrix_world.copy(); G0=[o.matrix_world.copy() for o in L]; up=S.P.asse(S.P.v); du=S.P.asse(S.P.u)
    def anim(f):
        a=1-sm(fra(f,3,26)); b=1-sm(fra(f,30,54)); c=1-sm(fra(f,60,82)); sal.matrix_world=Matrix.Translation(up*3.2*a)@M0; Vv.apri(0,0,14*b); [setattr(o,'matrix_world',Matrix.Translation(-du*3.6*c)@M) for o,M in zip(L,G0)]; [setattr(o,'hide_render',bool(f<58)) for o in L]; [setattr(o,'hide_render',bool(f<28)) for o in Vv.tutti]
    return dict(n=88,anim=anim,camp=8,lastra=40,mobili=lambda f:[sal]+L+Vv.tutti,mar=.03)
