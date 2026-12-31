@ripresa
def e04_mano():
    exec(compile(open('/home/claude/corso/lezioni/comuni/mani.py').read(),'mani.py','exec'),globals())
    S=sotto_n(bac=BAC); anta(S); cam_bac(); b=S.bic; z0=Q['testa1']+.10; H=Mano('left',k=.1); rs=float(os.environ.get('RS','.36'))*10
    def anim(f): H.presa((0,0,(Q['testa0']+Q['testa1'])/2+float(os.environ.get('DZ','0.05'))),(0,0,1),eval(os.environ.get('VE','(-.75,-.65,0)')),rs,1.)
    return dict(n=1,anim=anim,camp=10)
