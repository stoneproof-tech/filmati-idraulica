
for _p in ('/home/claude/corso/lezioni/O01/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
def _schermo_chiamata(inlinea=False):
    W_,H_=Telefono.W,Telefono.H; a=np.linspace(0,1,H_)[:,None,None]; c0,c1=np.array([22,62,84.]),np.array([8,18,28.]); g=np.repeat(c0*(1-a)+c1*a,W_,1).astype(np.uint8); I=Image.fromarray(g); d=ImageDraw.Draw(I); C=W_//2
    d.ellipse((C-16,34,C+16,66),fill=(4,4,5)); d.text((52,26),'8:07',font=car('uib',30),fill=(235,240,243)); d.rounded_rectangle((W_-104,32,W_-56,56),6,outline=(235,240,243),width=3); d.rectangle((W_-100,36,W_-70,52),fill=(235,240,243))
    d.text((C,206),'00:04' if inlinea else 'Chiamata in arrivo',font=car('ui',42),fill=(178,204,216),anchor='mm'); d.text((C,300),'Cliente nuovo',font=car('uib',74),fill=(255,255,255),anchor='mm'); d.text((C,378),'333 •••• 218',font=car('ui',42),fill=(178,204,216),anchor='mm')
    d.ellipse((C-140,470,C+140,750),fill=(222,126,58)); d.ellipse((C-48,524,C+48,620),fill=(255,240,226)); d.pieslice((C-92,632,C+92,816),180,360,fill=(255,240,226)); I2=Image.new('L',(W_,H_),0); q=ImageDraw.Draw(I2); q.ellipse((C-140,470,C+140,750),fill=255); base=Image.fromarray(g); base.paste(I,mask=I2); d2=I.crop((0,0,W_,470)); base.paste(d2,(0,0)); I=base; d=ImageDraw.Draw(I)
    def corn(x,y,r,col,giu):
        d.ellipse((x-r,y-r,x+r,y+r),fill=col); T=Image.new('RGBA',(4*r,4*r),(0,0,0,0)); t=ImageDraw.Draw(T); k=r/92.; m=2*r; t.arc((m-46*k*1.3,m-30*k*1.3,m+46*k*1.3,m+62*k*1.3),200,340,fill=(255,255,255,255),width=int(21*k)); t.rounded_rectangle((m-66*k,m-22*k,m-34*k,m+22*k),7*k,fill=(255,255,255,255)); t.rounded_rectangle((m+34*k,m-22*k,m+66*k,m+22*k),7*k,fill=(255,255,255,255)); T=T.rotate(0 if giu else -135+0,resample=Image.BICUBIC,center=(m,m)); I.paste(T,(int(x-m),int(y-m)),T)
    if inlinea: corn(C,1240,96,(206,52,44),True)
    else: corn(158,1240,96,(206,52,44),True); corn(W_-158,1240,96,(38,160,92),False); d.text((158,1376),'Rifiuta',font=car('ui',36),fill=(214,228,234),anchor='mm'); d.text((W_-158,1376),'Rispondi',font=car('ui',36),fill=(214,228,234),anchor='mm')
    return I
def _tavolo_chiamata(inlinea):
    tavolo_vero(((0,40,30),(0,0,0),50,9,(0,.9,0)),tazza=False); tazza_caffe(-14.2,-6.8); T_=Telefono(1.0,.6,-13,lum=1.35); T_.mostra(_schermo_chiamata(inlinea)); C_=attrezzo('chiave_rullino')
    M=W0@Matrix.Translation((14.6,1.0,-4.5))@Matrix.Rotation(math.radians(98),4,'Y')@Matrix.Rotation(math.radians(-90),4,'X'); C_[1].matrix_basis=M; bpy.context.view_layer.update()
    z=min((o.matrix_world@v.co).z for o in C_[0].oggetti('a.chiave_rullino') if o.type=='MESH' and not o.hide_render for v in o.data.vertices); C_[1].matrix_basis=Matrix.Translation((0,0,-z+.002))@M; inquadra([(-6.6,0,-8.2),(8.6,0,-8.2),(-6.6,0,9.4),(8.6,0,9.4)],da=(.02,.86,.50),mm=50,f=8,marg=(.10,.045)); return dict(n=1,anim=lambda f:None,camp=24,lastra=70)
@ripresa
def ch_squilla(): return _tavolo_chiamata(False)
@ripresa
def ch_inlinea(): return _tavolo_chiamata(True)
