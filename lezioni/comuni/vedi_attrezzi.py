
@ripresa
def attrezzi_a(): return _att(['sonda','brocca','ventosa','straccio','panno','spugna'])
@ripresa
def attrezzi_b(): return _att(['flacone','flacone_rosso','torcia','carta','carta_palla','scovolino'])
def _att(L):
    luce_bagno(); m,_=mat('piano_g',c=(.55,.55,.54),r=.6); scatola('piano',v3(60,-1,0),(16,8,.2),m)
    for i,t in enumerate(L): A_,c=attrezzo(t); c.matrix_basis=W0@Matrix.Translation((i*24,1,0))
    cam_cm((60,60,170),(60,20,0),38,11,(60,15,0)); return dict(n=1,anim=lambda f:None,camp=6,lastra=20,mobili=[])
