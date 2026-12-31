
if 'tavolo_vero' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/tavolo.py').read(),'tavolo.py','exec'),globals())
def ghiera_v(x,z,m,nome='ghiera9',R=3.35,h=2.7,r0=2.12,dente=16):
    n=dente*10; V=[]; F=[]; L=[(R-.22,0.),(R,.22),(R,h-.18),(R-.16,h),(2.86,h),(2.80,h-.2),(2.80,.62),(r0,.52),(r0,0.)]
    for j,(r,y) in enumerate(L):
        for i in range(n): a=2*math.pi*i/n; k=.13*max(0.,math.cos(a*dente))**3*(1 if j in(1,2) else .5 if j in(0,3) else 0); V.append(((r+k)*math.cos(a)*K,(r+k)*math.sin(a)*K,y*K))
    for j in range(len(L)): j1=(j+1)%len(L); F+=[(j*n+i,j*n+(i+1)%n,j1*n+(i+1)%n,j1*n+i) for i in range(n)]
    o=oggetto('ghiera_v',V,F,m); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.set_sharp_from_angle(angle=math.radians(38)); o.location=v3(x,0,z); o['nome']=nome
    P=[]
    for i in range(3*60+1): a=2*math.pi*i/60; P.append(Vector((2.80*math.cos(a)*K,2.80*math.sin(a)*K,(.95+.42*i/60)*K)))
    t=tubo(P,.075*K,8,m,'filetto_v'); t.location=v3(x,0,z); t['nome']=nome; return o
@ripresa
def a09_gomme():
    tavolo_vero(((1.5,16,30),(0,4,0),50,11,(0,4,2)),tazza=False); gr,_=mat('pp_gr9',c=(.36,.37,.38),r=.38,coat=.15); gh,_=mat('pp_ch9',c=(.60,.61,.61),r=.36,coat=.15); go,n=mat('gom_r9',c=(.030,.030,.032),r=.52,coat=.04); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':40.,'Detail':4.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.10,'Distance':.01}); n.su('Normal',b.outputs[0])
    for x,ok in ((-5.4,True),(5.4,False)):
        o=cil('tubo_v',[(1.80,0.),(1.98,0.),(2.0,.04),(2.0,9.3),(1.96,9.4),(1.84,9.4),(1.80,9.3),(1.80,0.)],gr,96); o.location=v3(x,0,0); o['nome']='tubo_b'; ghiera_v(x,0,gh)
        P=[(2.01,0),(2.88,0),(2.96,.10),(2.96,.62),(2.90,.74),(2.24,1.72),(2.14,1.78),(2.01,1.78),(2.01,0)]; P=P if ok else [(r,1.78-y) for r,y in P][::-1]; g=cil('gomma_v',P,go,96); g.location=v3(x,4.5,0); g['nome']='guarnizione9'
    inquadra([(x+a,y,z) for x in (-5.4,5.4) for a in (-3.6,3.6) for y in (0,9.4) for z in (-3.4,3.4)],(.02,.40,.92),marg=(.12,.07)); return dict(n=1,anim=lambda f: None,camp=16,lastra=80)
