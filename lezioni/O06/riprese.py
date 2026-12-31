
for _p in ('/home/claude/corso/lezioni/O01/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())

@ripresa
def o06_smontati(): return dict(n=74,**senza_n(ordine_o((('cartuccia','CARTUCCE'),('scarico','SIFONI'),('wc','CASSETTE'),('valvola','VALVOLE'),('pompa','POMPE')),passo=5.1,h=.62,num=False)))
@ripresa
def o06_maestro(): return fumetti([(4,None,'sx',3.7,('Vieni qui.','Ti faccio vedere.'),'b',None),(32,None,'dx',-.6,('Arrivo!',),'v',None)],56,nomi=('IL MAESTRO','TU'))
@ripresa
def e10_vicino(): return fumetti([(4,None,'dx',3.7,('Buongiorno. Posso vedere','il suo bagno?'),'v',None),(34,None,'sx',.0,('Certo, venga.',),'b',None)],62,nomi=('IL VICINO','TU'))


exec(compile(open('/home/claude/corso/lezioni/O01/vere2.py').read(),'vere2.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/O06/nuove18.py').read(),'nuove18.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/O06/nuove27.py').read(),'nuove27.py','exec'),globals())
