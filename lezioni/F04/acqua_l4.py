# IL TAPPO CHE PASSA, a 24 fotogrammi al secondo (vista tagliata).  python3 giri.py F04 esegui /home/claude/corso/lezioni/F04/acqua_l4.py
_s=open('/home/claude/corso/lezioni/F04/riprese.py').read(); _i=_s.index('def acqua_libero():'); _s=_s[_i:_s.index("R_ACQUA['f04_lib']",_i)].replace("'f04_lib'","'f04_li4'"); assert 'pelli_taglio(' in _s
_p=_s.index('pelli_taglio('); _e=_s.rindex(')'); _s=_s[:_e]+',ogni=1'+_s[_e:]; exec(compile(_s,'lib24','exec'),globals()); acqua_libero()
