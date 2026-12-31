
exec(compile(open('/home/claude/corso/lezioni/O01/vere.py').read(),'O01/vere.py','exec'),globals()) if 'lista_spunte' not in globals() else None
def tabella(d,W,X,Y,testate,s=.80):
    d.rectangle((X[0]*W,Y[0]*W,X[-1]*W,Y[1]*W),fill=(222,226,222)); [d.line((x*W,Y[0]*W,x*W,Y[-1]*W),fill=(110,116,122),width=2) for x in X]; [d.line((X[0]*W,y*W,X[-1]*W,y*W),fill=(110,116,122),width=2) for y in Y]
    [d.text(((a+b)/2*W,(Y[0]+Y[1])/2*W),t,font=car('stb',s*W),fill=NERO,anchor='mm') for a,b,t in zip(X,X[1:],testate)]
@ripresa
def n14_registro():
    tavolo_vero(((3,44,28),(.3,0,-3.4),50,9,(0,.4,-3)),tazza=True); cartellina(0,1.2,1.5); C=Foglio(21,29.7,0,1.6,1.5,y=.42,ppc=48,seme=4,nome='registro12',ruga=.5); B=C.vuoto(); d=ImageDraw.Draw(B); W=C.ppc
    d.text((1.6*W,2.7*W),'REGISTRO DEGLI IMPIANTI',font=car('stb',1.05*W),fill=NERO); d.text((1.6*W,4.0*W),'una riga per ogni controllo',font=car('st',.74*W),fill=(96,102,108)); X=(1.4,4.6,11.0,15.2,19.7); Y=[5.3,6.7]+[6.7+2.05*k for k in range(1,6)]; tabella(d,W,X,Y,('DATA','CHE COSA','NUMERO','FIRMA')); G=[]
    for i,(a,b,c) in enumerate((('12/3','acqua calda','52 °C'),('12/3','pressione','3,1 bar'),('12/3','valvole','aperte'))): t=4+i*19; y=7.05+2.05*i; G+=[W_(t,t+2.5,1.75,y,a,.98),W_(t+3.5,t+8,4.95,y,b,.98),W_(t+9,t+12,11.3,y-.06,c,1.12,BLU,'manob'),W_(t+13,t+17,15.55,y-.05,'M. Rossi',1.05,BLU,'firma')]
    return scrive(64,C,B,G,zona=(1.0,2.4,20.0,14.6),anche=[C.dove(10.5*W,-1.1*W)],da=(.05,.84,.54),marg=(.05,.045))
if 'torre9v' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/officina.py').read(),'officina.py','exec'),globals())
@ripresa
def n14_vera(): tetto9(((-300,255,980),(0,182,0),46,11,(0,190,80))); torre9v(); return dict(n=1,anim=lambda f: None,camp=16,lastra=80)
