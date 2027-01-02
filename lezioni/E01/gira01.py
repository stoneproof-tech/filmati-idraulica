# gira i fotogrammi del filmato del lavabo: come gira13.py, ma nel bagno.  SOLI=… NOME=… python3 giri.py E13 esegui …/lezioni/E01/gira01.py
_s=open('/home/claude/corso/lezioni/E13/gira13.py').read(); _a="R['e13_mh']=_U4['R']['e13_mh']"; assert _s.count(_a)==1
exec(compile(_s.replace("prendi('e13_mh')","prendi('e01_mh')").replace(_a,"exec(compile(open('/home/claude/corso/lezioni/E01/bagno13.py').read(),'bagno13.py','exec'),_U4); R['e01_mh']=_U4['R']['e01_mh']; "+_a),'gira01.py','exec'),globals())
