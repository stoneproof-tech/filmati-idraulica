
exec(compile(open('/home/claude/corso/lezioni/E04/riprese.py').read(),'riprese.py','exec'),globals())
def _r13(nome,f):
    def r(): return f()
    r.__name__=nome; R[nome]=r
_r13('e13_u',lambda: _U4['unico'](0,int(_U4['TR0_']))); _r13('e13_fine',lambda: _U4['unico'](int(_U4['TR0_'])-1,int(_U4['TOT_'])-int(_U4['TR0_'])+1)); _r13('e13_k1',lambda: _U4['k1']()); _r13('e13_k2',lambda: _U4['k2']())
