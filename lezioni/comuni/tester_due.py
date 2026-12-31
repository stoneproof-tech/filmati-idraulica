


if 'Mano' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/mani.py').read(),'mani.py','exec'),globals())
VOLT2=(12,24,50,120,230,400); CODA2=(26.0,20.0)
MANO2=((19.2,1.66),(10.9,1.40))
NOMI2={**{'a.due_luci':'manico_luci','a.due_altro':'manico_due','a.cercafase':'cercafase_una'},**{f'a.{m}.{p}':n for m in ('due_luci','due_altro') for p,n in (('punta','punta_due'),('anello','anello_due'))},**{'a.due_luci.'+p:'luci_due' for p in ['pannello']+[f'{q}{i}' for q in 'la' for i in range(6)]},'a.cercafase.dentro':'cercafase_una','a.cercafase.vetro':'cercafase_una'}
dir2=lambda a: Vector((a[0],-a[2],a[1]))
def base2(punta,verso,faccia):
    y=Vector(verso).normalized(); z=Vector(faccia); z=(z-y*z.dot(y)).normalized(); return Matrix.Translation(Vector(punta))@Matrix((y.cross(z),y,z)).transposed().to_4x4()
def allunga2(H,cm=40.):
    me=H.mo.data; V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); m=len(H.orlo); a,b=V[-2*m:-m].mean(0),V[-m:].mean(0); d=(b-a)/np.linalg.norm(b-a); V[-m:]+=d*cm*K; me.vertices.foreach_set('co',V.ravel()); me.update()
class TesterDue:
    def __init__(s,raggio=.245):
        s.Z=importa('tester_due',solo=('a.due_luci','a.due_altro'),nomi=NOMI2); s.P=[s.Z.P['a.due_luci'],s.Z.P['a.due_altro']]; s.M=[Matrix.Identity(4)]*2
        acc,n=mat('lucina_su2',c=(.55,.012,.006),r=.35); n.su('Emission Color',(1.,.018,.004,1)); n.su('Emission Strength',2.3); spe,_=mat('lucina_giu2',c=(.050,.0075,.006),r=.22,coat=.5)
        for i in range(6):
            for q,m in (('l',spe),('a',acc)):
                for o in s.Z.oggetti(f'a.due_luci.{q}{i}'): o.material_slots[0].link='OBJECT'; o.material_slots[0].material=m
        s.cavo=CavoV([(0,0,0),(1,0,0),(2,0,0),(3,0,0)],raggio,mat('cavo_due2',c=(.022,.022,.024),r=.46)[0],'cavo_due',n=14,q=90); s.cavo.o.data.polygons.foreach_set('use_smooth',[True]*len(s.cavo.o.data.polygons)); s.O=s.Z.oggetti('a.due_luci','a.due_altro')+[s.cavo.o]; s.accendi(0)
    def metti(s,k,punta,verso,faccia): s.M[k]=base2(punta,verso,faccia); s.P[k].matrix_basis=W0@s.M[k]; return s.M[k]
    def accendi(s,n):
        for i in range(6): [setattr(o,'hide_render',i<n) for o in s.Z.oggetti(f'a.due_luci.l{i}')]; [setattr(o,'hide_render',i>=n) for o in s.Z.oggetti(f'a.due_luci.a{i}')]
    def dove(s,k,y,x=0.,z=0.): return s.M[k]@Vector((x,y,z))
    def asse(s,k): return (s.M[k].to_3x3()@Vector((0,1,0))).normalized()
    def tira_cavo(s,giu=(0,-1,0),quanto=16.,mezzo=None,dritto=3.2):
        a,b=s.dove(0,CODA2[0]-.35),s.dove(1,CODA2[1]-.35); u,w=s.asse(0),s.asse(1); g=Vector(giu); m=mezzo if mezzo is not None else [(a+u*dritto*2)*.72+(b+w*dritto*2)*.28+g*quanto*.72,(a+u*dritto*2+b+w*dritto*2)/2+g*quanto,(a+u*dritto*2)*.28+(b+w*dritto*2)*.72+g*quanto*.72]
        s.cavo.posa([tuple(p) for p in [a,a+u*dritto,*[Vector(q) for q in m],b+w*dritto,b]])
    def mano(s,H,k,braccio,gomito=None,lungo=None,r=None,stretta=1.,via=0.,obl=32.,gira=0.):
        L,R_=MANO2[k]; lungo=lungo or L; r=r or R_; d=s.asse(k); a=-d; c=s.dove(k,lungo); f=Vector(braccio); f=(f-a*f.dot(a)).normalized(); v=(a.cross(f) if H.dx else f.cross(a)); v=Matrix.Rotation(math.radians(gira),3,a)@v; q=Matrix.Rotation(math.radians(obl if H.dx else -obl),3,v)@a
        H.piega_braccio=tuple(dir2((Vector(gomito)-c).normalized())) if gomito is not None else None; H.presa(v3(*c),dir2(q),dir2(v),r,stretta=stretta,via=via); allunga2(H)
def cercafase2(punta,verso,faccia):
    Z=importa('tester_due',solo=('a.cercafase',),nomi=NOMI2); m,n=mat('cerca_tr2',c=(1.,.86,.78),r=.06,spec=.5); n.su('Transmission Weight',.94); n.su('IOR',1.47)
    for o in Z.oggetti('a.cercafase.vetro'): o.material_slots[0].link='OBJECT'; o.material_slots[0].material=m; o.visible_shadow=False
    Z.P['a.cercafase'].matrix_basis=W0@base2(punta,verso,faccia); return Z.oggetti('a.cercafase')
