
exec(compile(open('/home/claude/corso/lezioni/comuni/spaccato.py').read(),'spaccato.py','exec'),globals())
_ev9=__import__('os').environ.get
CC9=eval(_ev9('CAM9','((-7.5,10.5,33.5),(0,.1,-.4),58,12,(0,0,.5))'))
def filetto9(r,a,b,p=.30,h=.17,dentro=False):
    L=[]; n=max(1,int(round(abs(b-a)/p))); s=-1 if not dentro else 1
    for i in range(n): L+=[(r,a+(b-a)*i/n),(r+s*h,a+(b-a)*(i+.5)/n)]
    return L+[(r,b)]
def costole9(o,r,n=36,q=.13):
    for v in o.data.vertices:
        x,y=v.co.x-o.get('cx',0.)*K,v.co.y; d=math.hypot(x,y)
        if d>(r-.22)*K: k=math.sin(math.atan2(y,x)*n/2)**2; f=1-q*K*(1-k)/d*(1 if d>(r-.05)*K else .6); v.co.x=o.get('cx',0.)*K+x*f; v.co.y=y*f
def attacco9c(x0,giusta,D):
    c=(x0,0,0); da,a=0.,math.pi; T=lambda nome,P,m,n=96: torn_s(nome,P,m,c,da,a,n)
    bi=T('bicchiere9',[(1.92,5.4),(1.92,1.55),(2.52,.25),(2.62,.10)]+[(2.74,.10)]+filetto9(3.02,.30,2.9)+[(3.02,3.1),(2.62,3.35),(2.40,3.7),(2.40,5.4)],D['pp'])
    tu=T('tubo_b',[(1.56,-6.2),(1.80,-6.2),(1.80,4.2),(1.56,4.2)],D['tu'])
    gh=T('ghiera9',[(1.90,-2.05),(3.50,-2.05),(3.66,-1.88),(3.66,2.35),(3.52,2.5),(3.10,2.5)]+filetto9(3.06,2.4,-.55,dentro=False)[::1]+[(3.12,-.75),(3.12,-1.05),(1.90,-1.05)],D['gh'],144); gh['cx']=x0; costole9(gh,3.66)
    G=[(1.82,1.28),(1.95,1.28),(2.56,.02),(2.62,-.20),(2.62,-1.00),(1.82,-1.00)] if giusta else [(1.82,.18),(2.62,.18),(2.62,-.02),(2.30,-1.00),(1.82,-1.00)]
    gu=T('guarnizione9',G,D['go'])
    return gh,gu
def filo9(P,r,m,nome):
    o=tubo([v3(*p) for p in P],r*K,16,m,nome); o['nome']=nome; return o
@ripresa
def a09_cono():
    luce_stanza('apartment',330,.80,[('finestra',(-7,-10,11),(0,0,0),(6,6),900,(1,.985,.95)),('riempi',(8,-9,4),(0,0,0),(6,6),420,(.95,.975,1)),('dietro',(0,8,8),(0,0,0),(8,3),420,(1,1,1))])
    D=dict(pp=mat('pp9c',c=(.80,.80,.78),r=.34,coat=.2)[0],tu=mat('tubo9c',c=(.66,.67,.68),r=.36)[0],gh=mat('ghiera9c',c=(.86,.86,.84),r=.30,coat=.25)[0],go=mat('gomma9c',c=(.028,.028,.030),r=.55)[0])
    sf=bl('retro9',-60,60,-40,40,-9.2,-9.0,m_spac('parete9c',(.55,.56,.555),(.60,.61,.605),.9,1.4,.12,.01),0.); cam_cm(*CC9); M=[]; F_=[]; aq=acqua_tagliata_l('acqua_vista9',1.4,(.10,.34,.46),(.52,.74,.82))
    for x0,ok in ((-4.7,True),(4.7,False)):
        gh,gu=attacco9c(x0,ok,D); M+=[(gh,gh.matrix_world.copy(),1.),(gu,gu.matrix_world.copy(),1.)]
    P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1))
    for x0 in (-4.7,4.7): q=polig(P,[(x0-1.55,5.4),(x0+1.55,5.4),(x0+1.55,-6.2),(x0-1.55,-6.2)],aq,.02,'acqua')
    m=acqua(sporca=.05,nome='acqua_p9'); pe=[filo9([(6.62,1.5,-.06),(7.08,.55,-.06),(7.30,.10,-.06),(7.34,-.70,-.06),(6.70,-1.06,-.10),(6.62,-1.5,.0),(6.62,-2.05,.02)],.055,m,'perdita'),filo9([(6.62,-2.05,.02),(6.60,-4.0,.02),(6.60,-6.4,.02)],.085,m,'perdita')]
    G=[goccia_mesh('goccia') for _ in range(5)]
    def anim(f):
        s=sm(fra(f,6,44)); d=-2.35*(1-s)
        for o,m0,_ in M: o.matrix_world=Matrix.Translation(v3(0,d,0))@m0
        [setattr(o,'hide_render',f<47) for o in pe]
        for k,o in enumerate(G): u=(f-47-k*5)%25; ok=f>47+k*5; y=-2.2-3.0*(u/24.)-260*(u/24.)**2*.25; o.hide_render=not(ok and y>-7.5); o.location=v3(6.6,y,.1); o.scale=(.055,.055,.075)
    return dict(n=74,anim=anim,camp=10,lastra=60,mobili=[q[0] for q in M]+pe+G,mar=.03)
@ripresa
def a09_corre():
    Z=cucina9a(C9G,TUT9,False,torcia=(46,62,70)); bpy.context.view_layer.update(); V=[]
    for i in Z.P:
        if i.split('.')[0] in('scar','sif_c','tubo_vasche','attacco_pil_dx'): V+=[o for o in Z.oggetti(i) if o.type=='MESH' and not o.hide_render and 'acqua' not in o.name and o not in V]
    T=bvh_mondo(V); m=acqua(sporca=.30,nome='acqua_c9',tinta=(.42,.50,.50))
    def linea(x0,ya,yb,on,s):
        L=[]
        for y in np.linspace(ya,yb,70):
            x=x0+on*math.sin(y*.55+s); h=T.ray_cast(v3(x,y,64),Vector((0,1,0)),80)[0]
            if h: L.append((x,y,-h.y/K+.01))
        return L
    A_,B_=linea(20.9,61.35,38,.14,0.),linea(18.9,61.3,38,.10,1.7); print('LINEA',[tuple(round(float(v),1) for v in q) for q in A_[::9]]); G=[Rivolo(A_,T,.21,.17,m=m,seme=1,verso=(30,52,80),onde=.8),Rivolo(B_,T,.13,.11,m=m,seme=4,verso=(30,52,80),onde=.8)]
    D=[goccia_mesh() for _ in range(4)]
    for o in D: o.data.materials.clear(); o.data.materials.append(m)
    def anim(f):
        G[0].posa(f*1.7,testa=min(1,max(0,(f-6)/26.))); G[1].posa(f*1.9,testa=min(1,max(0,(f-22)/30.)))
        for k,o in enumerate(D):
            u=(f-14-k*7)%28; ok=f>14+k*7; gonfia=min(1,u/9.); y=61.05-(0 if u<9 else 490*((u-9)/24.)**2); o.hide_render=not(ok and y>36); o.location=v3(22.4,y,34.9); o.scale=(.020*gonfia+.004,.020*gonfia+.004,.027*gonfia+.004)
    return dict(n=68,anim=anim,camp=10,lastra=64,mobili=[g.o for g in G]+D,mar=.02)
