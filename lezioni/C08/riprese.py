
for _p in ('/home/claude/corso/lezioni/C07/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
C8V=((9,70,90),(0,60,0),40,8,(0,60,0))
def muro8(cam=C8V,quali=(),fughe=True,finita=True):
    P=Parete(cam,umido=None); [setattr(P.T[ij],'hide_render',k not in quali) for ij,k in CENTRO.items()]; [o.__setitem__('nome',f'nuova.{k}') for ij,k in CENTRO.items() for o in [P.T[ij]]]; [setattr(o,'hide_render',True) for o in bpy.data.objects if o.get('nome')=='fughe']
    for a,b,c_,d in ((-100,-20.05,0,140),(20.05,100,0,140),(-20.05,20.05,0,40),(-20.05,20.05,80,140)): q=scatola('stucco',v3((a+b)/2,(c_+d)/2,-.62),((b-a)*K,.08,(d-c_)*K),P.st); q['nome']='fughe'
    P.M=finita7(P) if finita else None; return P
def croce8(x,y):
    b,_=mat('croc8',c=(.86,.87,.88),r=.35,sss=.2); L=[]
    for d in ((2.0,.26),(.26,2.0)): o=scatola('croc8',v3(x,y,.05),(d[0]*K,.55*K,d[1]*K),b,.002); o['nome']='crocette'; L.append(o)
    return L
def vola8(o,B,e,dz=16,dx=5,dy=-3,rot=.0,scala=0.):
    c=B.translation.copy(); o.matrix_world=Matrix.Translation(v3(dx*e,dy*e,dz*e+scala))@Matrix.Translation(c)@Matrix.Rotation(rot*e,4,'X')@Matrix.Translation(-c)@B
@ripresa
def c08_secco():
    P=muro8(quali=(1,2,3,4)); O=[P.T[-1,2],P.T[0,2],P.T[-1,3],P.T[0,3]]; B=[o.matrix_world.copy() for o in O]; C=[croce8(0,60),croce8(0,40.0),croce8(-20,60),croce8(20,60),croce8(0,80)]; T0=[3,20,37,54]
    def anim(f): [vola8(o,b,1-sm(fra(f,t,t+20)),16,6 if i%2 else -6,-3,.3,-.12) for i,(o,b,t) in enumerate(zip(O,B,T0))]; [setattr(q,'hide_render',bool(f<72+3*i)) for i,c in enumerate(C) for q in c]
    return dict(n=92,anim=anim,camp=8,lastra=48,mobili=O+[q for c in C for q in c],mar=.02)
def righe8(X): return np.abs(((X*1.25)%1)-.5)*2
@ripresa
def c08_colla():
    P=muro8(); X,Y=griglia7(); n2=rum2(X,Y,1.3,51,4)-.5; r=np.clip((righe8(X)-.35)/.30,0,1); H1=LIV2+.06+.34*r+.05*n2; T_=np.full(X.shape,9.); PASS=[-11,3.5,12.5]
    for k,xc in enumerate(PASS): m=(np.abs(X-xc)<8.9); T_=np.where(m&(T_>8),(k+(79.5-Y)/40*.86)/3,T_)
    m_,n=mat('colla8',c=(.80,.80,.78),r=.55,sss=.05); g=n('ShaderNodeNewGeometry'); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':30.0,'Detail':4.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.25,'Distance':.015}); n.su('Normal',b.outputs[0]); M=Campo(-20.05,20.05,39.95,80.05,.22,m_,'colla8'); M2=None; A_,c=attrezzo('spatola_dentata')
    def anim(f):
        t=fra(min(126,max(16,f)),16,126)*3; k=min(2,int(t)); u=t-k; giu=min(1,u/.86); su=sm(max(0,(u-.86)/.14)); xa=PASS[k]; xb=PASS[min(2,k+1)]; x=xa+(xb-xa)*su; y=79.5-40*giu+40*su*(k<2); v=1-sm(fra(f,2,16))+sm(fra(f,128,142)); a=(T_*3<k+giu*.86) if f>16 else np.zeros(X.shape,bool); M.metti(np.where(a,H1,LIV2-.5)); c.matrix_basis=W0@Matrix.Translation((x,max(41,y)-.2+2*v,LIV2+.12+1.6*su*(k<2)+13*v))@Matrix.Rotation(math.radians(58),4,'X')
    return dict(n=146,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.spatola_dentata')+[M.o],mar=.02)
def colla8(P,via=()):
    X,Y=griglia7(); n2=rum2(X,Y,1.3,51,4)-.5; r=np.clip((righe8(X)-.35)/.30,0,1); m_,_=mat('colla8',c=(.80,.80,.78),r=.55,sss=.05); M=Campo(-20.05,20.05,39.95,80.05,.22,m_,'colla8'); M.metti(LIV2+.06+.34*r*.55+.05*n2-.0); return M
@ripresa
def c08_posa():
    P=muro8(quali=(3,)); colla8(P); o=P.T[-1,2]; B=o.matrix_world.copy(); C=croce8(-20,60)+croce8(-20,40)+croce8(0,40)
    def anim(f): e=1-sm(fra(f,3,28)); p=1-sm(fra(f,28,58)); w=.22*math.sin((f-28)*.75)*(1 if 28<f<56 else 0)*p; vola8(o,B,e,15,-6,-3,.35,.32*p); o.matrix_world=Matrix.Translation(v3(w,0,0))@o.matrix_world; [setattr(q,'hide_render',bool(f<60)) for q in C]
    return dict(n=70,anim=anim,camp=8,lastra=48,mobili=[o]+C,mar=.02)
@ripresa
def c08_altre():
    P=muro8(quali=(1,2,3,4)); colla8(P); O=[P.T[0,2],P.T[-1,3],P.T[0,3]]; B=[o.matrix_world.copy() for o in O]; C0=croce8(-20,60)+croce8(-20,40)+croce8(0,40); C=[croce8(20,60)+croce8(20,40),croce8(0,60),croce8(0,80)+croce8(-20,80)+croce8(20,80)]; T0=[3,34,65]
    def anim(f):
        for i,(o,b,t) in enumerate(zip(O,B,T0)): e=1-sm(fra(f,t,t+20)); p=1-sm(fra(f,t+20,t+30)); vola8(o,b,e,15,6 if i!=1 else -6,-3,.35,.32*p); [setattr(q,'hide_render',bool(f<t+29)) for q in C[i]]
    return dict(n=102,anim=anim,camp=8,lastra=48,mobili=O+[q for c in C for q in c],mar=.02)
def con_croci8(): return [q for x,y in ((-20,60),(-20,40),(0,40),(20,60),(20,40),(0,60),(0,80),(-20,80),(20,80)) for q in croce8(x,y)]
@ripresa
def c08_livella():
    P=muro8(((10,78,82),(0,62,0),40,8,(0,63,0)),quali=(1,2,3,4)); colla8(P); con_croci8(); A_,c=attrezzo('livella')
    def anim(f): a=1-sm(fra(f,3,24)); b=sm(fra(f,40,60)); c.matrix_basis=W0@Matrix.Translation((1.5*b,70-9*b+3*a,.75+14*a+2.5*math.sin(math.pi*b)))@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Rotation(0,4,'Y')
    return dict(n=66,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.livella'),mar=.03)
# ---------- stucco ----------
class Velo8:
    def __init__(s,Ta,Tb,x0,x1,y0,y1,z=.02,c=(.84,.83,.80),forza=.70,nome='velo8'):
        A=mappa('velo_a',np.clip(Ta,0,1.2)/1.2); B=mappa('velo_b',np.clip(Tb,0,1.2)/1.2); m,n=mat('velo8',c=c,r=.85); uv=n('ShaderNodeUVMap'); L=n.t.links; s.v=[]; W=[]
        for im in (A,B): t=n('ShaderNodeTexImage',{'Vector':uv.outputs[0]},image=im,extension='EXTEND'); v=n('ShaderNodeValue'); v.outputs[0].default_value=-1; s.v.append(v); q=n('ShaderNodeMath',{0:v.outputs[0],1:t.outputs[0]},operation='SUBTRACT'); W.append(n('ShaderNodeMapRange',{'Value':q.outputs[0],'From Min':0.,'From Max':.03}).outputs[0])
        i=n('ShaderNodeMath',{0:1.,1:W[1]},operation='SUBTRACT'); k=n('ShaderNodeMath',{0:W[0],1:i.outputs[0]},operation='MULTIPLY'); g=n('ShaderNodeNewGeometry'); no=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':5.0,'Detail':6.0}); nr=n('ShaderNodeMapRange',{'Value':no.outputs[0],'From Min':.3,'From Max':.7,'To Min':.35,'To Max':1.}); k2=n('ShaderNodeMath',{0:k.outputs[0],1:nr.outputs[0]},operation='MULTIPLY'); k3=n('ShaderNodeMath',{0:k2.outputs[0],1:forza},operation='MULTIPLY'); n.su('Alpha',k3.outputs[0]); o=oggetto('velo8',[v3(x0,y0,z),v3(x1,y0,z),v3(x1,y1,z),v3(x0,y1,z)],[(0,1,2,3)],m,False); u=o.data.uv_layers.new(name='UVMap'); u.data.foreach_set('uv',np.array([(0,0),(1,0),(1,1),(0,1)],np.float32).ravel()); o['nome']=nome; o.visible_shadow=False; s.o=o
    def metti(s,a,b): s.v[0].outputs[0].default_value=a/1.2; s.v[1].outputs[0].default_value=b/1.2
FUGHE8=[((-20,40),(-20,80)),((20,40),(20,80)),((0,40),(0,80)),((-20,40),(20,40)),((-20,60),(20,60)),((-20,80),(20,80))]
def vuote8(): bu,_=mat('fuga_v8',c=(.10,.095,.085),r=1.); return [nm(scatola('fv',v3((a[0]+b[0])/2,(a[1]+b[1])/2,-.52),((abs(b[0]-a[0])+.30)*K,.02,(abs(b[1]-a[1])+.30)*K),bu),'fuga_vuota8') for a,b in FUGHE8]
def giri8(L,X,Y,l): T,d=scia7(L,X,Y,l); return T,d
def base8(cam=C8V): x=np.linspace(-24,24,200); y=np.linspace(36,84,200); X,Y=np.meshgrid(x,y); PA=[(-18,42),(-8,52),(2,42),(12,52),(20,44),(20,58),(8,66),(-4,56),(-18,62),(-18,74),(-6,80),(4,70),(18,78),(20,66)]; Ta,da=scia7(PA,X,Y,(9.5,7.5)); Ta=np.where(Ta<8,cv2.GaussianBlur(np.minimum(Ta,1.3),(0,0),2.2),Ta)+.11*(rum2(X,Y,3.2,5,4)-.5); PB=[(-20,80),(-4,66),(12,80),(20,72),(4,58),(-14,72),(-20,62),(-2,46),(16,62),(20,52),(6,40),(-10,54),(-20,44)]; Tb,db=scia7(PB,X,Y,(7.5,6.8)); Tb=np.where(Tb<8,cv2.GaussianBlur(np.minimum(Tb,1.3),(0,0),2.2),Tb)+.07*(rum2(X,Y,3.0,9,4)-.5); return Ta,da,Tb,db
def stuccate8(P,Ta):
    m,n=mat('stucco8',c=(.74,.72,.67),r=.85); im=mappa('st_a',np.clip(Ta,0,1.2)/1.2); g=n('ShaderNodeNewGeometry'); se=n('ShaderNodeSeparateXYZ',{0:g.outputs['Position']}); a=n('ShaderNodeMapRange',{'Value':se.outputs[0],'From Min':-24*K,'From Max':24*K}); b=n('ShaderNodeMapRange',{'Value':se.outputs[2],'From Min':36*K,'From Max':84*K}); v=n('ShaderNodeCombineXYZ',{0:a.outputs[0],1:b.outputs[0]}); t=n('ShaderNodeTexImage',{'Vector':v.outputs[0]},image=im,extension='EXTEND'); w=n('ShaderNodeValue'); q=n('ShaderNodeMath',{0:w.outputs[0],1:t.outputs[0]},operation='SUBTRACT'); k=n('ShaderNodeMapRange',{'Value':q.outputs[0],'From Min':0.,'From Max':.02}); n.su('Alpha',k.outputs[0]); L=[nm(scatola('fs',v3((a_[0]+b_[0])/2,(a_[1]+b_[1])/2,-.12),((abs(b_[0]-a_[0])+.30)*K,.02,(abs(b_[1]-a_[1])+.30)*K),m),'fuga_nuova8') for a_,b_ in FUGHE8]; return L,(lambda x:setattr(w.outputs[0],'default_value',x/1.2))
@ripresa
def c08_stucco():
    P=muro8(quali=(1,2,3,4)); vuote8(); Ta,da,Tb,db=base8(); S,mostra=stuccate8(P,Ta); W=Velo8(Ta,Tb,-24,24,36,84); A_,c=attrezzo('frattazzo_gomma'); g=grumo(.5,2,'stucco8'); g.data.materials[0]=mat('stucco_g8',c=(.74,.72,.67),r=.7)[0]; g.hide_render=False
    def anim(f):
        t=fra(min(122,max(16,f)),16,122); x,y=da(t); v=1-sm(fra(f,2,16))+sm(fra(f,124,138)); k=t if f>16 else -.3; mostra(k); W.metti(k,-1); x2,y2=da(min(1,t+.012)); an=math.degrees(math.atan2(y2-y,x2-x)) if t<.985 else 0; an=(an+90)%180-90; c.matrix_basis=W0@Matrix.Translation((x+5*v,y-3*v,.12+13*v))@Matrix.Rotation(math.radians(max(-38,min(38,an))),4,'Z')@Matrix.Rotation(math.radians(90+16),4,'X'); g.location=v3(x+1.5,y+3.0-3*v,.5+13*v); g.scale=(.42*(1-.6*t),.20*(1-.5*t),.16)
    return dict(n=142,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.frattazzo_gomma')+S+[W.o,g],mar=.02)
@ripresa
def c08_lava():
    P=muro8(quali=(1,2,3,4)); vuote8(); Ta,da,Tb,db=base8(); S,mostra=stuccate8(P,Ta); mostra(1.19); W=Velo8(Ta,Tb,-24,24,36,84); A_,c=attrezzo('spugna')
    def anim(f): t=fra(min(110,max(14,f)),14,110); x,y=db(t); v=1-sm(fra(f,2,14))+sm(fra(f,112,126)); W.metti(1.19,t if f>14 else -1); c.matrix_basis=W0@Matrix.Translation((x+5*v,y-3*v,.05+14*v))@Matrix.Rotation(math.radians(-32),4,'Z')@Matrix.Rotation(math.radians(90),4,'X')
    return dict(n=130,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.spugna')+[W.o],mar=.02)
@ripresa
def c08_finito():
    P=Parete(C1_T,umido=None); presa1(34,27); return dict(n=1,anim=lambda f:None,camp=16,lastra=72)
@ripresa
def c08_silicone():
    P=Parete(((24,111,66),(-1,90,1.5),44,8,(0,91,.6)),umido=None,mobile=False,attacchi=True); p=legno_c('mob_p'); q=scatola('piano8',v3(0,88,32),(16,6.36,.40),p,.03); q['nome']='piano8'; L=[(-22+44*i/70,90.02,.05) for i in range(71)]; r=Rivolo(L,None,.38,.34,m=silicone_b(),norm=(0,.7,.7),onde=.0,nome='silicone'); A_,c=attrezzo('pistola_silicone')
    def anim(f): t=fra(min(84,max(14,f)),14,84); x=-22+44*t; v=1-sm(fra(f,2,14))+sm(fra(f,86,100)); r.posa(0,t if f>14 else 0); c.matrix_basis=W0@asse_y((x+.3+4*v,90.5+3*v,.75+12*v),(.55,.52,.66),0)
    return dict(n=104,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.pistola_silicone')+[r.o],mar=.03)
