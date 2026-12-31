
import json
TUTTI='chiave_rullino chiave_fissa pappagallo pinza_becchi giratubi cacciavite_taglio cacciavite_croce brugola chiave_lavabo chiave_sfiato chiave_dinamometrica avvitatore tassellatore mazzetta scalpello seghetto tagliatubi forbice_tubi sbavatore calibratore pressatrice cannello pistola_silicone spatola cazzuola spatola_dentata frattazzo_gomma frattazzo pennello spazzola_ferro smussatore chiave_ghiere scovolino sonda ventosa straccio spugna carta_palla filo_stagno teflon_rotolo canapa_ciuffo fresa_sedi raschiatubo lima filiera filiera_muro leva_cricchetto tela_abrasiva carta torcia livella metro_lungo metro pennarello matita calibro manometro_prova cercatubi termometro tester_sotto tester cacciavite_isolato spray spray_fughe spruzzino flacone flacone_rosso brocca telefono cutter leva aspiraliquidi smerigliatrice'.split()
DRITTI={'spray','spray_fughe','spruzzino','brocca','aspiraliquidi','filo_stagno','teflon_rotolo','manometro_prova'}
ROVESCI=set()
def fai(nome):
    def f():
        luce_stanza('apartment',330,.85,[('finestra',(-9,-7,13),(0,0,.4),(7,7),1500,(1,.985,.96)),('riempi',(9,-9,8),(0,0,.4),(6,6),520,(.97,.98,1)),('dietro',(0,9,8),(0,0,.4),(8,2),520,(1,.97,.93))]); m,_=mat('tavolo_ch',c=(.70,.71,.72),r=.55); o=scatola('tavolo',v3(0,-.5,0),(30,30,.1),m,.02); o['nome']='tavolo'
        A_,c=attrezzo(nome); O=[q for q in A_.oggetti('a.'+nome) if q.type=='MESH' and not q.hide_render]
        def scat(M):
            c.matrix_basis=M; bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); P=[]
            for q in O:
                e=q.evaluated_get(dg); me=e.to_mesh(); n=len(me.vertices); a=np.empty(n*3,np.float32); me.vertices.foreach_get('co',a); a=a.reshape(-1,3); W=np.array(q.matrix_world); P.append(a@W[:3,:3].T+W[:3,3]); e.to_mesh_clear()
            P=np.concatenate(P); return P.min(0),P.max(0),P
        a,b,_=scat(W0.copy()); d=(b-a)/K; R=Matrix.Identity(4)
        if nome not in DRITTI and d[2]>max(d[0],d[1])*1.1: R=Matrix.Rotation(math.radians(-90),4,'X')
        elif nome not in DRITTI and d[2]>min(d[0],d[1])*2.2: R=Matrix.Rotation(math.radians(-90),4,'X') if d[1]<d[0] else Matrix.Rotation(math.radians(90),4,'Z')
        R=Matrix.Rotation(math.pi,4,'X')@R if nome in ROVESCI else R; g=0 if nome in DRITTI else -38; R=Matrix.Rotation(math.radians(g),4,'Y')@R; a,b,_=scat(W0@R); T=W0@Matrix.Translation((-(a[0]+b[0])/2/K,-a[2]/K,(a[1]+b[1])/2/K))@R; a,b,P=scat(T); ce=(P.min(0)+P.max(0))/2; al=52 if nome not in DRITTI else 22; v=np.array([0,-math.cos(math.radians(al)),math.sin(math.radians(al))]); up=np.array([0,math.sin(math.radians(al)),math.cos(math.radians(al))]); dx=np.array([1.,0,0]); Q=P-ce; ang=math.tan(math.radians(12)); D=max(np.max(np.abs(Q@dx)/ang+Q@v),np.max(np.abs(Q@up)/ang+Q@v))*1.27; cam=ce+v*D; q=lambda p: (p[0]/K,p[2]/K,-p[1]/K); s=bpy.context.scene
        u=cam_cm(q(cam),q(ce),85,11,q(ce)); k=s.camera.data; k.angle_y=math.radians(24) if hasattr(k,'angle_y') else k.angle; k.dof.use_dof=False
        return dict(n=1,anim=lambda f:None,camp=14,lastra=60)
    f.__name__='ic_'+nome; return f
for _n in TUTTI: ripresa(fai(_n))
