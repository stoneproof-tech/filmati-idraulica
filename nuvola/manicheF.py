# le maniche dei gesti del water (F04) su tanti computer: python3 nuvola/manicheF.py VERSIONE PRIMO_GRUPPO A:right:0-168,128-320 …
import sys; s=open('/home/claude/filmati-idraulica/nuvola/maniche04.py').read()
s=s.replace("man04{che}","manF{che}").replace("pose04_{che}","posef4_{che}").replace("'lez':'E04'","'lez':'F04'").replace("maniche04.json","manicheF.json")
exec(compile(s,'mF','exec'))
