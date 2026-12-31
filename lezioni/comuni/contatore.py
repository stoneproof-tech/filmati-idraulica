
if 'Figura' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/tavolo.py').read(),'tavolo.py','exec'),globals())
def _rullo(I,d,c,R,x,y0,h,s,al,col,fondo,fr):
    if fr<=0: d.text((c+x*R,c+(y0+h/2)*R),s,font=car('uib',R*al),fill=col,anchor='mm'); return
    x0,x1,a,b=int(c+(x-.0645)*R),int(c+(x+.0645)*R),int(c+(y0+.045)*R),int(c+(y0+h-.045)*R); q=Image.new('RGB',(x1-x0,b-a),fondo); e=ImageDraw.Draw(q); f=car('uib',R*al); m=(x1-x0)/2; y=(b-a)/2-fr*h*R; e.text((m,y),s,font=f,fill=col,anchor='mm'); e.text((m,y+h*R),str((int(s)+1)%10),font=f,fill=col,anchor='mm'); I.paste(q,(x0,a))
def quadrante_acqua(px=560,cifre='00273',litri=468.):
    li=float(litri)%1000; l_='%03d'%int(li); fr=li-int(li); fr=max(0.,min(1.,(fr-.55)/.45)); fr=fr*fr*(3-2*fr); P=px*2; I=Image.new('RGB',(P,P),(244,244,240)); d=ImageDraw.Draw(I); c=P/2; R=P/2; ne=(22,24,26); ro=(190,26,20); T=lambda x,y,s,h,f='ui',col=ne: d.text((c+x*R,c+y*R),s,font=car(f,R*h),fill=col,anchor='mm'); d.ellipse((R*.03,R*.03,P-R*.03,P-R*.03),outline=(60,64,68),width=int(R*.012))
    w,h=.145,.225; x0=-.56; y0=-.50; d.rounded_rectangle((c+(x0-.03)*R,c+(y0-.03)*R,c+(x0+8*w+.05)*R,c+(y0+h+.03)*R),R*.03,fill=(18,19,21))
    for k,s in enumerate(cifre+l_):
        x=x0+k*w+(.02 if k>4 else 0); b=(248,248,246) if k<5 else (178,24,18); d.rectangle((c+(x+.008)*R,c+y0*R,c+(x+w-.008)*R,c+(y0+h)*R),fill=b); [d.line((c+(x+.008)*R,c+(y0+h*q)*R+z*s_,c+(x+w-.008)*R,c+(y0+h*q)*R+z*s_),fill=tuple(int(v*(.55+.45*z/(R*.045))) for v in b)) for q,s_ in ((0,1),(1,-1)) for z in range(int(R*.045))]; _rullo(I,d,c,R,x+w/2,y0,h,s,.185,ne if k<5 else (250,248,246),b,fr if k==7 else 0.)
    T(.755,-.385,'m³',.095,'uib'); T(0,-.72,'ACQUA FREDDA',.075,'ui',(70,76,82))
    for k,(x,y,e,v) in enumerate(((.61,.05,'×0,1',li/1000.),(.36,.51,'×0,01',(li/100.)%1),(-.36,.51,'×0,001',(li/10.)%1),(-.61,.05,'×0,0001',li%1))):
        r=.175
        for q in range(50): a=2*math.pi*q/50; g=q%5==0; d.line((c+(x+r*math.sin(a))*R,c+(y-r*math.cos(a))*R,c+(x+(r-(.045 if g else .022))*math.sin(a))*R,c+(y-(r-(.045 if g else .022))*math.cos(a))*R),fill=ne,width=int(R*(.008 if g else .004)))
        [T(x+(r+.048)*math.sin(2*math.pi*q/10),y-(r+.048)*math.cos(2*math.pi*q/10),str(q),.052) for q in range(0,10,2)]; a=2*math.pi*v; n_=a+math.pi/2; Q=lambda z,b: (c+(x+z*math.sin(b))*R,c+(y-z*math.cos(b))*R); d.polygon([Q(r*.93,a),Q(.022,n_),Q(-r*.35,a),Q(-.022,n_)],fill=ro); d.ellipse((c+(x-.028)*R,c+(y-.028)*R,c+(x+.028)*R,c+(y+.028)*R),fill=ro); T(x*(1.0 if y>.3 else 1.16),y+(.285 if y>.3 else .27),e,.052)
    T(0,.42,'Q3 2,5',.055); T(0,.51,'R 100',.055); T(0,.60,'PN 16',.055); T(0,.82,'2026',.052,'ui',(70,76,82)); return I.resize((px,px),Image.LANCZOS)
def fondi9(L,nome):
    bpy.context.view_layer.update(); M=[o.matrix_world.copy() for o in L]
    for o,m in zip(L,M): o.parent=None; o.matrix_world=m; o.data=o.data.copy(); o.data.transform(m); o.matrix_world=Matrix.Identity(4)
    [o.select_set(False) for o in bpy.context.scene.objects]; [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active=L[0]; bpy.ops.object.join(); L[0].name=nome; L[0]['nome']=nome; return L[0]
class Contatore9:
    def __init__(s,x,y,z,gira=0.,px=560,cifre='00273',litri=468.,stella='contatore'):
        s.px,s.cifre,s.l0=px,cifre,litri; s.A,c=attrezzo('contatore9'); c.matrix_basis=W0@Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(gira),4,'Z'); s.O=s.A.oggetti('a.contatore9'); [o.__setitem__('nome','contatore') for o in s.O]; s.F=Figura('quad_acqua%d'%px,px,px); m,n=mat('quadrante_a',r=.45); t=s.F.nodo(n('ShaderNodeTexImage',extension='EXTEND')); n.su('Base Color',t.outputs[0]); s.q=piano_foto('quadrante',7.06,7.06,3.53,0.,m); s.q.matrix_world=Matrix.Translation(v3(x,y,z+2.25))@Matrix.Rotation(math.pi/2,4,'X'); s.q['nome']='contatore'
        rs,_=mat('rosso_t',c=(.60,.035,.02),r=.35); th=np.linspace(0,2*math.pi,128,endpoint=False); r=.052*(1-.26*(np.cos(th*8)>.05)); V=[(r[i]*math.cos(a),r[i]*math.sin(a),h) for h in (0,.008) for i,a in enumerate(th)]; s.st=oggetto('stella',V,[tuple(range(128))[::-1],tuple(range(128,256))]+[(i,(i+1)%128,(i+1)%128+128,i+128) for i in range(128)],rs,False); s.st.rotation_euler=(math.pi/2,0,0); s.st.location=v3(x,y+.15,z+2.30); s.st['nome']=stella; s.metti(0,0)
        if gira: zn,_=mat('zinco_g',c=(.58,.59,.60),m=1.,r=.36); [tubo([v3(x+k*6.2,y,z),v3(x+k*10.,y,z)],.128,40,zn,'tubo_acqua') for k in (-1,1)]
    def metti(s,litri,giri): s.F.metti(quadrante_acqua(s.px,s.cifre,s.l0+litri),'%.3f'%litri); s.st.rotation_euler=(math.pi/2,2*math.pi*giri,0)
