for _p in ('/home/claude/corso/lezioni/A10/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
def vedi(nome,cam,togli=(),solo=None): Z=importa(nome,togli=togli,solo=solo); luce_bagno(); cam_cm(*cam); return Z
F0=lambda: dict(n=1,anim=lambda f:None,camp=8,lastra=20)
@ripresa
def ve_1(): vedi('I01',((60,140,190),(0,120,10),34,9,(0,120,20))); return F0()
@ripresa
def ve_2(): Z=vedi('I01',((30,84,84),(0,112,18),44,9,(0,112,20))); [Z.mostra(i,False) for i in ('boil.calotta','boil.vite_calotta')]; return F0()
@ripresa
def ve_3(): vedi('I09',((70,130,210),(0,130,10),34,9,(0,130,20))); return F0()
@ripresa
def ve_4(): Z=vedi('I09',((30,120,130),(0,125,10),34,9,(0,130,20))); Z.mostra('cald.mantello',False); return F0()
@ripresa
def ve_5(): vedi('I05',((90,110,210),(0,50,10),34,9,(0,60,20))); return F0()
@ripresa
def ve_6(): banco_b(((0,30,44),(0,-6,0),40,11,(0,-6,0)),False); A_,c=attrezzo('tester'); c.matrix_basis=W0@Matrix.Translation((8,-3,0)); B_,d=attrezzo('termometro'); d.matrix_basis=W0@Matrix.Translation((-16,-9,0)); return F0()
@ripresa
def ve_7(): banco_b(((0,30,44),(0,-6,0),40,11,(0,-6,0)),False); A_,c=attrezzo('tester_sotto'); c.matrix_basis=W0@Matrix.Translation((-8,-6,0)); B_,d=attrezzo('telefono'); d.matrix_basis=W0@Matrix.Translation((14,-22,0)); return F0()
@ripresa
def ve_8(): vedi('L04',((90,110,230),(0,50,10),32,9,(0,60,20))); return F0()
@ripresa
def ve_9(): vedi('G01',((60,150,230),(0,110,10),32,9,(0,110,20))); return F0()
@ripresa
def ve_10(): Z=vedi('H05',((62,70,120),(28,44,14),42,9,(30,46,20)),togli=('cas','telo')); torcia_luce((50,72,90),(30,46,10),30); return F0()
@ripresa
def ve_11(): Z=vedi('H05',((44,58,44),(36,50,2),50,9,(36,50,3)),togli=('cas','telo')); torcia_luce((50,66,60),(36,50,3),30); return F0()
@ripresa
def ve_12(): Z=vedi('H06',((-22,60,110),(-38,46,18),42,9,(-42,48,20)),togli=('cas','telo')); torcia_luce((-20,72,90),(-42,46,20),30); return F0()
@ripresa
def ve_13(): vedi('H07',((40,150,190),(0,104,8),36,9,(0,108,10)),togli=('cas','telo')); return F0()
@ripresa
def ve_14(): vedi('H07',((-8,120,70),(-28,107,9),46,9,(-28,108,10)),togli=('cas','telo')); return F0()
@ripresa
def ve_15(): vedi('H08',((92,134,150),(46,92,34),40,9,(46,96,36)),togli=('cas','telo')); return F0()
def vedi2(nome,cam): Z=importa(nome,togli=('cas','telo')); luce_bagno(); area('davanti',v3(cam[0][0]+60,cam[0][1]+70,cam[0][2]+40),v3(*cam[1]),(9,9),900,(1,.98,.95)); cam_cm(*cam); return Z
@ripresa
def ve_20(): vedi2('I11',((30,96,120),(0,74,-4),34,9,(0,74,0))); return F0()
@ripresa
def ve_21(): vedi2('I10',((30,120,90),(8,121,14),44,9,(10,122,16))); return F0()
@ripresa
def ve_22(): vedi2('L05',((60,60,220),(0,10,60),32,9,(0,20,60))); return F0()
@ripresa
def ve_23(): vedi2('M01',((120,150,320),(-14,62,20),32,9,(0,70,30))); return F0()
@ripresa
def ve_24(): vedi2('M04',((90,90,300),(-6,-10,20),30,9,(0,0,30))); return F0()
@ripresa
def ve_25(): vedi2('N01',((90,170,330),(-14,80,0),30,9,(0,90,10))); return F0()
@ripresa
def ve_26(): vedi2('N07',((120,170,320),(20,95,0),30,9,(20,95,10))); return F0()
@ripresa
def ve_27(): vedi2('N08',((60,150,260),(0,115,-20),32,9,(0,110,-20))); return F0()
@ripresa
def ve_28(): vedi2('N09',((60,140,260),(-10,95,0),32,9,(-7,95,10))); return F0()
@ripresa
def ve_29(): vedi2('N10',((60,140,240),(-10,95,0),32,9,(-7,95,10))); return F0()
@ripresa
def ve_30(): vedi2('N11',((90,130,300),(-30,55,20),32,9,(-30,60,40))); return F0()
@ripresa
def ve_31(): vedi2('L02',((60,110,220),(-4,60,-5),32,9,(-4,60,0))); return F0()
