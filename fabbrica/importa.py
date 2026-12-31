

import sys,struct,json; sys.path.insert(0,'/home/claude/corso/blender_prova'); from scena import *
SC='/home/claude/corso/fabbrica/scene/'; MAT=json.load(open(APP+'motore/materiali.json')); K=.1
C2=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1))); W0=Matrix.Scale(K,4)@C2; v3=lambda x,y,z: (W0@Vector((x,y,z)))
_IMG={}; _MM={}
def _imm(n,s,colore):
    k=(n,s)
    if k not in _IMG or _IMG[k].name not in bpy.data.images:
        q=f'{TMP}{n}_{s}.png'
        if not os.path.exists(q): import cv2; cv2.imwrite(q,cv2.imread(f'{APP}tex/{n}_{s}.webp',cv2.IMREAD_UNCHANGED))
        i=bpy.data.images.load(q,check_existing=True); i.colorspace_settings.name='sRGB' if colore else 'Non-Color'; _IMG[k]=i
    return _IMG[k]
def _disegno(d):
    sys.path.insert(0,'/home/claude/corso/cycles'); import disegni; return bpy.data.images.load(disegni.fai(json.loads(d)),check_existing=True)
SPECIALI={}
def speciale(*nomi):
    def g(f): [SPECIALI.__setitem__(n,f) for n in nomi]; return f
    return g
def _rum(n,m,sc,forza,dist=.02,det=4.0,co='Object'):
    tc=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':tc.outputs[co],'Scale':sc,'Detail':det}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':forza,'Distance':dist}); n.su('Normal',b.outputs[0]); return t
@speciale('cromo')
def _cromo(q): m,n=mat('cromo_',c=(.80,.81,.82),m=1.0,r=.06); t=_rum(n,m,1.2,.012,.02); a=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.3,'From Max':.7,'To Min':.035,'To Max':.10}); n.su('Roughness',a.outputs[0]); return m
@speciale('cromo_satinato')
def _cromos(q): m,n=mat('cromo_s',c=(.70,.70,.71),m=1.0,r=.27); _rum(n,m,2.0,.02,.02); return m
@speciale('ottone','ottone_vecchio')
def _ottone(q): v=q['n']=='ottone_vecchio'; m,n=mat('ottone_',c=(.60,.40,.13) if v else (.72,.50,.19),m=1.0,r=.36 if v else .24); t=_rum(n,m,4.0,.05,.03); a=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.3,'From Max':.7,'To Min':.18,'To Max':.42}); n.su('Roughness',a.outputs[0]); return m
@speciale('rame')
def _rame(q): m,n=mat('rame_',c=(.78,.36,.20),m=1.0,r=.26); t=_rum(n,m,3.0,.04,.03); a=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.3,'From Max':.7,'To Min':.16,'To Max':.38}); n.su('Roughness',a.outputs[0]); return m
@speciale('ceramica')
def _cer(q): m,n=mat('ceramica_',c=(.88,.875,.86),r=.10,coat=.5,spec=.5); n.su('Coat Roughness',.03); _rum(n,m,.35,.05,.10,2.0); return m
@speciale('gomma','epdm','gomma_grigia')
def _gomma(q): c=(.026,.026,.028) if q['n']!='gomma_grigia' else (.22,.22,.22); m,n=mat('gomma_n',c=c,r=.55,spec=.35); _rum(n,m,7.0,.10,.02); return m
@speciale('acqua','acqua_goccia')
def _acqua(q): return acqua(sporca=.06,nome='acqua_i')
@speciale('acqua_getto')
def _getto(q): return acqua(sporca=.42,nome='getto_i',tinta=(.86,.88,.88))
@speciale('acqua_sporca')
def _acs(q): return acqua(sporca=.62,nome='acqua_s_i',tinta=(.40,.36,.24))
@speciale('teflon')
def _tef(q): m,n=mat('teflon_',c=(.90,.90,.89),r=.45,sss=.2); _rum(n,m,9.0,.18,.02); return m
# ---------- pennello e spazzola di ferro veri (25/12: prima i ciuffi erano bastoncini d'ottone) ----------
@speciale('setole9')
def _setole(q):
    m,n=mat('setole_v9',c=(.55,.40,.22),r=.48,sss=.05); o=n('ShaderNodeTexCoord').outputs['Object']; r=n('ShaderNodeMapping',{'Vector':o}); r.inputs['Scale'].default_value=(9.,.35,9.); t=n('ShaderNodeTexNoise',{'Vector':r.outputs[0],'Scale':1.6,'Detail':3.}).outputs[0]; c=n('ShaderNodeValToRGB',{0:t}); e=c.color_ramp.elements; e[0].position=.30; e[0].color=(.30,.19,.085,1); e[1].position=.70; e[1].color=(.74,.58,.35,1); n.su('Base Color',c.outputs[0]); return m
@speciale('latta9')
def _latta(q): m,n=mat('latta_v9',c=(.66,.67,.68),m=1.0,r=.30); t=_rum(n,m,3.0,.06,.03); a=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.3,'From Max':.7,'To Min':.22,'To Max':.42}); n.su('Roughness',a.outputs[0]); return m
@speciale('manico9')
def _manico(q): m,n=mat('manico_v9',c=(.36,.045,.028),r=.30,coat=.6); _rum(n,m,1.2,.03,.03); return m
@speciale('filo9')
def _filo(q): m,n=mat('filo_v9',c=(.40,.385,.36),m=1.0,r=.40); o=n('ShaderNodeTexCoord').outputs['Object']; t=n('ShaderNodeTexNoise',{'Vector':o,'Scale':1.3,'Detail':3.}).outputs[0]; c=n('ShaderNodeValToRGB',{0:t}); e=c.color_ramp.elements; e[0].position=.40; e[0].color=(.46,.445,.42,1); e[1].position=.72; e[1].color=(.30,.20,.12,1); n.su('Base Color',c.outputs[0]); return m
# ---------- attrezzi scolpiti (fabbrica/modelli/sculto.py): vernice consumata sugli spigoli, plastica, gomma, acciaio. In uv: x usura, y sporco negli angoli ----------
def _usura(n,sc=2.6,soglia=.42):
    uv=n('ShaderNodeSeparateXYZ',{0:n('ShaderNodeUVMap').outputs[0]}); o=n('ShaderNodeTexCoord').outputs['Object']; r=n('ShaderNodeTexNoise',{'Vector':o,'Scale':sc,'Detail':6.,'Roughness':.62}).outputs[0]; w=_mis(n,'ADD',uv.outputs[0],_mis(n,'MULTIPLY',_mis(n,'SUBTRACT',r,.5),1.5)); return _fra(n,w,soglia,soglia+.16),uv.outputs[1],o
@speciale('smalto9')
def _smalto(q):
    b=lin(q['c']); m,n=mat('smalto_v9',c=b,r=.36,coat=.25); us,sp,o=_usura(n); mu=n('ShaderNodeMix',{0:us},data_type='RGBA'); sc=n('ShaderNodeMix',{0:_mis(n,'MULTIPLY',sp,.22)},data_type='RGBA'); sc.inputs[6].default_value=(*b,1); sc.inputs[7].default_value=(.03,.028,.025,1); n.t.links.new(sc.outputs[2],mu.inputs[6]); mu.inputs[7].default_value=(.44,.43,.41,1); n.su('Base Color',mu.outputs[2]); n.su('Metallic',us); n.su('Roughness',_fra(n,us,0.,1.,.36,.46)); n.su('Coat Weight',_fra(n,us,0.,1.,.25,0.)); t=n('ShaderNodeTexNoise',{'Vector':o,'Scale':7.,'Detail':3.}); bu=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.10,'Distance':.02}); n.su('Normal',bu.outputs[0]); return m
@speciale('plastica9')
def _plast9(q):
    b=lin(q['c']); m,n=mat('plast_v9',c=b,r=.42,spec=.5); o=n('ShaderNodeTexCoord').outputs['Object']; t=n('ShaderNodeTexNoise',{'Vector':o,'Scale':26.,'Detail':2.}); bu=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.16,'Distance':.006}); n.su('Normal',bu.outputs[0]); g=n('ShaderNodeTexNoise',{'Vector':o,'Scale':.7,'Detail':5.}).outputs[0]; n.su('Roughness',_fra(n,g,.3,.7,.34,.52)); return m
@speciale('gomma9')
def _gom9(q): b=lin(q['c']); m,n=mat('gomma_m9',c=b,r=.62,spec=.35); o=n('ShaderNodeTexCoord').outputs['Object']; t=n('ShaderNodeTexNoise',{'Vector':o,'Scale':18.,'Detail':3.}); bu=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.22,'Distance':.008}); n.su('Normal',bu.outputs[0]); return m
@speciale('acciaio9','lama9')
def _acc9(q):
    b=lin(q['c']); m,n=mat('acc_v9',c=b,m=1.,r=.27); o=n('ShaderNodeTexCoord').outputs['Object']; r=n('ShaderNodeMapping',{'Vector':o}); r.inputs['Scale'].default_value=(.8,14.,14.) if q['n']=='lama9' else (3.,3.,3.); t=n('ShaderNodeTexNoise',{'Vector':r.outputs[0],'Scale':2.4 if q['n']=='lama9' else .5,'Detail':5.,'Roughness':.65}).outputs[0]; n.su('Roughness',_fra(n,t,.3,.7,.22,.31)); bu=n('ShaderNodeBump',{'Height':t,'Strength':.02,'Distance':.01}); n.su('Normal',bu.outputs[0]); return m
@speciale('brunito9')
def _brun9(q): b=lin(q['c']); m,n=mat('brun_v9',c=b,m=1.,r=.40); us,sp,o=_usura(n,3.,.36); mu=n('ShaderNodeMix',{0:us},data_type='RGBA'); mu.inputs[6].default_value=(*b,1); mu.inputs[7].default_value=(.42,.42,.42,1); n.su('Base Color',mu.outputs[2]); n.su('Roughness',_fra(n,us,0.,1.,.42,.28)); return m
@speciale('alu9')
def _alu9(q): b=lin(q['c']); m,n=mat('alu_v9',c=b,m=1.,r=.44); us,sp,o=_usura(n,2.,.5); n.su('Roughness',_fra(n,us,0.,1.,.46,.26)); t=n('ShaderNodeTexNoise',{'Vector':o,'Scale':11.,'Detail':3.}); bu=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.14,'Distance':.012}); n.su('Normal',bu.outputs[0]); return m
@speciale('spugna9')
def _spu9(q): b=lin(q['c']); m,n=mat('spugna_v9',c=b,r=.88,sss=.12); us,sp,o=_usura(n); mu=n('ShaderNodeMix',{0:_mis(n,'MULTIPLY',sp,.8)},data_type='RGBA'); mu.inputs[6].default_value=(*b,1); mu.inputs[7].default_value=(b[0]*.30,b[1]*.22,b[2]*.2,1); t=n('ShaderNodeTexNoise',{'Vector':o,'Scale':14.,'Detail':3.}); n.su('Base Color',mu.outputs[2]); bu=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.5,'Distance':.02}); n.su('Normal',bu.outputs[0]); return m
@speciale('feltro9')
def _fel9(q): b=lin(q['c']); m,n=mat('feltro_v9',c=b,r=.95); o=n('ShaderNodeTexCoord').outputs['Object']; t=n('ShaderNodeTexNoise',{'Vector':o,'Scale':9.,'Detail':8.,'Roughness':.8,'Distortion':1.5}); c=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=c.color_ramp.elements; e[0].position=.36; e[0].color=(b[0]*.25,b[1]*.25,b[2]*.25,1); e[1].position=.66; e[1].color=(b[0]*1.5,b[1]*1.5,b[2]*1.5,1); n.su('Base Color',c.outputs[0]); bu=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.9,'Distance':.05}); n.su('Normal',bu.outputs[0]); return m
@speciale('cotone9','straccio')
def _cot9(q):
    b=lin(q['c']); m,n=mat('cotone_v9',c=b,r=.94,sss=.04); o=n('ShaderNodeTexCoord').outputs['Object']; s=n('ShaderNodeSeparateXYZ',{0:o}); si=lambda k: n('ShaderNodeMath',{0:_mis(n,'MULTIPLY',s.outputs[k],46.)},operation='SINE').outputs[0]; tr=_mis(n,'MULTIPLY',si(0),si(2)); t=n('ShaderNodeTexNoise',{'Vector':o,'Scale':.5,'Detail':6.}).outputs[0]; c=n('ShaderNodeValToRGB',{0:t}); e=c.color_ramp.elements; e[0].position=.34; e[0].color=(b[0]*.62,b[1]*.60,b[2]*.56,1); e[1].position=.66; e[1].color=(b[0]*1.08,b[1]*1.08,b[2]*1.08,1); n.su('Base Color',c.outputs[0]); bu=n('ShaderNodeBump',{'Height':tr,'Strength':.30,'Distance':.012}); n.su('Normal',bu.outputs[0]); return m
@speciale('canapa9')
def _can9(q): m,n=mat('canapa_v9',c=(.70,.54,.30),r=.62,sss=.08); o=n('ShaderNodeTexCoord').outputs['Object']; t=n('ShaderNodeTexNoise',{'Vector':o,'Scale':2.6,'Detail':4.}).outputs[0]; c=n('ShaderNodeValToRGB',{0:t}); e=c.color_ramp.elements; e[0].position=.32; e[0].color=(.50,.35,.16,1); e[1].position=.68; e[1].color=(.80,.66,.42,1); n.su('Base Color',c.outputs[0]); return m
@speciale('schermo9')
def _sch9(q): b=lin(q['c']); m,n=mat('schermo_v9',c=b,r=.18,coat=.8); return m
@speciale('alunero9')
def _alun9(q): b=lin(q['c']); m,n=mat('alun_v9',c=b,m=.6,r=.38); us,sp,o=_usura(n,3.,.55); mu=n('ShaderNodeMix',{0:us},data_type='RGBA'); mu.inputs[6].default_value=(*b,1); mu.inputs[7].default_value=(.5,.5,.5,1); n.su('Base Color',mu.outputs[2]); return m
@speciale('lurido')
def _lur9(q):
    m,n=mat('lurido_v9',c=(.36,.34,.30),r=.93,sss=.03); o=n('ShaderNodeTexCoord').outputs['Object']; s=n('ShaderNodeSeparateXYZ',{0:o}); si=lambda k: n('ShaderNodeMath',{0:_mis(n,'MULTIPLY',s.outputs[k],40.)},operation='SINE').outputs[0]; tr=_mis(n,'MULTIPLY',si(0),si(2)); a=n('ShaderNodeTexNoise',{'Vector':o,'Scale':.16,'Detail':7.,'Roughness':.62}).outputs[0]; c=n('ShaderNodeValToRGB',{0:a}); e=c.color_ramp.elements; e[0].position=.36; e[0].color=(.115,.095,.07,1); e[1].position=.60; e[1].color=(.40,.385,.35,1); w=e.new(.47); w.color=(.27,.235,.18,1); r=n('ShaderNodeTexNoise',{'Vector':o,'Scale':.33,'Detail':5.}).outputs[0]; mu=n('ShaderNodeMix',{0:_fra(n,r,.60,.72,0.,.65)},data_type='RGBA'); n.t.links.new(c.outputs[0],mu.inputs[6]); mu.inputs[7].default_value=(.23,.10,.035,1); n.su('Base Color',mu.outputs[2]); bu=n('ShaderNodeBump',{'Height':tr,'Strength':.30,'Distance':.015}); n.su('Normal',bu.outputs[0]); return m
@speciale('microfibra9')
def _mic9(q):
    b=lin(q['c']); m,n=mat('micro_v9',c=b,r=.95,sss=.05); o=n('ShaderNodeTexCoord').outputs['Object']; t=n('ShaderNodeTexNoise',{'Vector':o,'Scale':22.,'Detail':4.,'Roughness':.7}); g=n('ShaderNodeTexNoise',{'Vector':o,'Scale':.6,'Detail':4.}).outputs[0]; c=n('ShaderNodeValToRGB',{0:_mis(n,'ADD',_mis(n,'MULTIPLY',t.outputs[0],.55),_mis(n,'MULTIPLY',g,.45))}); e=c.color_ramp.elements; e[0].position=.34; e[0].color=(b[0]*.55,b[1]*.55,b[2]*.60,1); e[1].position=.64; e[1].color=(min(1,b[0]*1.35),min(1,b[1]*1.3),min(1,b[2]*1.2),1); n.su('Base Color',c.outputs[0]); bu=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.7,'Distance':.03}); n.su('Normal',bu.outputs[0])
    try: n.su('Sheen Weight',.5); n.su('Sheen Roughness',.5)
    except Exception: pass
    return m
@speciale('cartone9')
def _crt9(q):
    b=lin(q['c']); m,n=mat('cartone_v9',c=b,r=.88); us,sp,o=_usura(n,.5,.34); t=n('ShaderNodeTexNoise',{'Vector':o,'Scale':.22,'Detail':6.,'Roughness':.6}).outputs[0]; f=n('ShaderNodeTexNoise',{'Vector':o,'Scale':6.,'Detail':3.}).outputs[0]; c=n('ShaderNodeValToRGB',{0:_mis(n,'ADD',_mis(n,'MULTIPLY',t,.7),_mis(n,'MULTIPLY',f,.3))}); e=c.color_ramp.elements; e[0].position=.36; e[0].color=(b[0]*.80,b[1]*.78,b[2]*.74,1); e[1].position=.64; e[1].color=(b[0]*1.12,b[1]*1.12,b[2]*1.12,1); x=n('ShaderNodeMix',{0:_mis(n,'MULTIPLY',us,.55)},data_type='RGBA'); n.t.links.new(c.outputs[0],x.inputs[6]); x.inputs[7].default_value=(min(1,b[0]*1.7),min(1,b[1]*1.75),min(1,b[2]*1.8),1); y=n('ShaderNodeMix',{0:_mis(n,'MULTIPLY',sp,.6)},data_type='RGBA'); n.t.links.new(x.outputs[2],y.inputs[6]); y.inputs[7].default_value=(b[0]*.35,b[1]*.33,b[2]*.30,1); n.su('Base Color',y.outputs[2])
    w=n('ShaderNodeTexWave',{'Vector':o,'Scale':.55},wave_type='BANDS',bands_direction='X').outputs[1]; bu=n('ShaderNodeBump',{'Height':_mis(n,'ADD',_mis(n,'MULTIPLY',w,.25),_mis(n,'MULTIPLY',f,.5)),'Strength':.16,'Distance':.03}); n.su('Normal',bu.outputs[0]); return m
@speciale('nastro9')
def _nas9(q): b=lin(q['c']); m,n=mat('nastro_v9',c=b,r=.22,coat=.5); _rum(n,m,.5,.10,.05); return m
@speciale('carta9')
def _car9(q):
    b=lin(q['c']); m,n=mat('carta_v9',c=b,r=.9,sss=.25); o=n('ShaderNodeTexCoord').outputs['Object']; v=n('ShaderNodeTexVoronoi',{'Vector':o,'Scale':4.2,'Randomness':.05}); t=n('ShaderNodeTexNoise',{'Vector':o,'Scale':16.,'Detail':4.}); h=_mis(n,'ADD',_fra(n,v.outputs[0],.12,.30,0.,1.),_mis(n,'MULTIPLY',t.outputs[0],.35)); bu=n('ShaderNodeBump',{'Height':h,'Strength':.35,'Distance':.03}); n.su('Normal',bu.outputs[0]); return m
@speciale('nichel9','ottone9')
def _nic9(q):
    b=lin(q['c']); m,n=mat('nichel_v9' if q['n']=='nichel9' else 'ottone_v9',c=b,m=1.,r=.27); us,sp,o=_usura(n); mu=n('ShaderNodeMix',{0:_mis(n,'MULTIPLY',sp,.55)},data_type='RGBA'); mu.inputs[6].default_value=(*b,1); mu.inputs[7].default_value=(b[0]*.30,b[1]*.28,b[2]*.24,1); n.su('Base Color',mu.outputs[2]); t=n('ShaderNodeTexNoise',{'Vector':o,'Scale':.8,'Detail':5.}).outputs[0]; n.su('Roughness',_fra(n,t,.3,.7,.20,.34)); bu=n('ShaderNodeBump',{'Height':n('ShaderNodeTexNoise',{'Vector':o,'Scale':14.,'Detail':2.}).outputs[0],'Strength':.05,'Distance':.01}); n.su('Normal',bu.outputs[0]); return m
@speciale('vetrino9')
def _vet9(q):
    m,n=mat('vetrino_v9',c=(1,1,1)); t=n('ShaderNodeBsdfTransparent',{0:(.985,.99,.99,1)}); g=n('ShaderNodeBsdfGlossy',{0:(1,1,1,1),1:.03}); w=n('ShaderNodeLayerWeight',{0:.35}); r=n('ShaderNodeMapRange',{'Value':w.outputs['Facing'],'From Min':.2,'From Max':1.,'To Min':.05,'To Max':.55}); x=n('ShaderNodeMixShader',{0:r.outputs[0]}); L=n.t.links; L.new(t.outputs[0],x.inputs[1]); L.new(g.outputs[0],x.inputs[2]); L.new(x.outputs[0],n.o.inputs[0]); return m
@speciale('stampa9')
def _sta9(q): return mat('stampa_v9',c=lin(q['c']),r=.5)[0]
# ---------- il mobile marcio: truciolare bagnato, muffa, patate (25/12: prima sembravano un tappeto leopardato e macchie d'inchiostro) ----------
def _mis(n,tipo,a,b,**k): return n('ShaderNodeMath',{0:a,1:b},operation=tipo,**k).outputs[0]
def _fra(n,x,a,b,c=0.,d=1.): return n('ShaderNodeMapRange',{'Value':x,'From Min':a,'From Max':b,'To Min':c,'To Max':d},interpolation_type='SMOOTHSTEP').outputs[0]
@speciale('marcio')
def _marcio(q):
    m,n=mat('marcio_v',c=(.4,.28,.16),r=.8); o=n('ShaderNodeTexCoord').outputs['Object']; r=n('ShaderNodeMapping',{'Vector':o}); r.inputs['Scale'].default_value=(1.,1.,1.6)
    v=n('ShaderNodeTexVoronoi',{'Vector':r.outputs[0],'Scale':2.1,'Randomness':1.}); w=n('ShaderNodeTexVoronoi',{'Vector':r.outputs[0],'Scale':5.4}); s=n('ShaderNodeSeparateColor',{0:v.outputs['Color']}).outputs[0]; s2=n('ShaderNodeSeparateColor',{0:w.outputs['Color']}).outputs[1]; x=_mis(n,'ADD',_mis(n,'MULTIPLY',s,.62),_mis(n,'MULTIPLY',s2,.38)); c=n('ShaderNodeValToRGB',{0:x}); e=c.color_ramp.elements; e[0].position=.12; e[0].color=(.255,.165,.092,1); e[1].position=.88; e[1].color=(.50,.375,.235,1); k=c.color_ramp.elements.new(.5); k.color=(.375,.262,.152,1)
    b=n('ShaderNodeTexNoise',{'Vector':o,'Scale':.075,'Detail':5.,'Roughness':.58}).outputs[0]; ba=_fra(n,b,.45,.60); mu=n('ShaderNodeMix',{0:ba},data_type='RGBA'); n.t.links.new(c.outputs[0],mu.inputs[6]); sc=n('ShaderNodeMix',{0:1.},data_type='RGBA',blend_type='MULTIPLY'); n.t.links.new(c.outputs[0],sc.inputs[6]); sc.inputs[7].default_value=(.36,.31,.27,1); n.t.links.new(sc.outputs[2],mu.inputs[7]); n.su('Base Color',mu.outputs[2]); n.su('Roughness',_fra(n,ba,0.,1.,.86,.42))
    h=_mis(n,'ADD',_mis(n,'MULTIPLY',s,.5),_mis(n,'MULTIPLY',n('ShaderNodeTexNoise',{'Vector':o,'Scale':.22,'Detail':3.}).outputs[0],3.2)); bu=n('ShaderNodeBump',{'Height':h,'Strength':.42,'Distance':.03}); n.su('Normal',bu.outputs[0]); return m
@speciale('sbollato')
def _sbo9(q):
    m,n=mat('sbollato_v',c=(.74,.72,.66),r=.30,coat=.10); tc=n('ShaderNodeTexCoord'); o=tc.outputs['Object']; g=n('ShaderNodeSeparateXYZ',{0:tc.outputs['Generated']}); hh=_mis(n,'SUBTRACT',1.,g.outputs[1]); b3=_mis(n,'POWER',_mis(n,'MAXIMUM',hh,0.),3.2)
    n1=n('ShaderNodeTexNoise',{'Vector':o,'Scale':.085,'Detail':4.,'Roughness':.55}).outputs[0]; n2=n('ShaderNodeTexNoise',{'Vector':o,'Scale':.42,'Detail':8.,'Roughness':.68}).outputs[0]; val=_mis(n,'ADD',_mis(n,'MULTIPLY',n1,.60),_mis(n,'MULTIPLY',n2,.40)); ex=_mis(n,'MAXIMUM',_fra(n,g.outputs[0],.045,.0),_fra(n,g.outputs[0],.955,1.)); so=_mis(n,'SUBTRACT',_mis(n,'SUBTRACT',.665,_mis(n,'MULTIPLY',b3,.21)),_mis(n,'MULTIPLY',ex,.075)); d=_mis(n,'SUBTRACT',val,so); P=_fra(n,d,0.,.010); al=_fra(n,d,-.115,.004); or_=_mis(n,'MULTIPLY',_fra(n,d,-.022,-.002),_mis(n,'SUBTRACT',1.,P))
    mp=n('ShaderNodeMapping',{'Vector':o}); mp.inputs['Scale'].default_value=(.34,.022,.34); co=_mis(n,'MULTIPLY',_fra(n,n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':1.,'Detail':5.,'Roughness':.6}).outputs[0],.53,.72),_fra(n,hh,.15,.9)); w=n('ShaderNodeTexVoronoi',{'Vector':o,'Scale':3.1}); s=n('ShaderNodeSeparateColor',{0:w.outputs['Color']}).outputs[0]; tr=n('ShaderNodeValToRGB',{0:s}); e=tr.color_ramp.elements; e[0].position=.1; e[0].color=(.150,.092,.050,1); e[1].position=.9; e[1].color=(.330,.225,.130,1)
    def mix(fa,A,B): x=n('ShaderNodeMix',{0:fa},data_type='RGBA'); [n.t.links.new(z,x.inputs[i]) if not isinstance(z,tuple) else setattr(x.inputs[i],'default_value',(*z,1)) for i,z in ((6,A),(7,B))]; return x.outputs[2]
    c=mix(_mis(n,'MULTIPLY',co,.42),(.74,.72,.66),(.44,.33,.19)); c=mix(_mis(n,'MULTIPLY',al,.62),c,(.52,.40,.23)); c=mix(_mis(n,'MULTIPLY',or_,.55),c,(.20,.13,.07)); c=mix(P,c,tr.outputs[0]); n.su('Base Color',c); n.su('Roughness',_fra(n,P,0.,1.,.30,.86)); n.su('Coat Weight',_fra(n,P,0.,1.,.10,0.))
    go=n('ShaderNodeTexNoise',{'Vector':o,'Scale':.11,'Detail':3.}).outputs[0]; h=_mis(n,'ADD',_mis(n,'MULTIPLY',_mis(n,'MULTIPLY',go,b3),5.),_mis(n,'ADD',_mis(n,'MULTIPLY',P,-.55),_mis(n,'ADD',_mis(n,'MULTIPLY',or_,.35),_mis(n,'MULTIPLY',_mis(n,'MULTIPLY',s,P),.35)))); bu=n('ShaderNodeBump',{'Height':h,'Strength':.75,'Distance':.05}); n.su('Normal',bu.outputs[0]); return m
@speciale('muffa_bassa','muffa_alta')
def _muffa_v(q):
    m,n=mat('muffa_v',c=(.05,.055,.045),r=.92); tc=n('ShaderNodeTexCoord'); o=tc.outputs['Object']; no=n('ShaderNodeTexNoise',{'Vector':o,'Scale':.34,'Detail':5.}); off=n('ShaderNodeVectorMath',{0:no.outputs[1],1:(.5,.5,.5)},operation='SUBTRACT').outputs[0]; of=n('ShaderNodeVectorMath',{0:off},operation='SCALE'); of.inputs[3].default_value=1.5; p=n('ShaderNodeVectorMath',{0:o,1:of.outputs[0]},operation='ADD').outputs[0]
    big=n('ShaderNodeTexNoise',{'Vector':o,'Scale':.062,'Detail':4.,'Roughness':.55}).outputs[0]; u=n('ShaderNodeSeparateXYZ',{0:tc.outputs['UV']}); alt=q.get('n')=='muffa_alta'; den=_fra(n,_mis(n,'ADD',big,_mis(n,'MULTIPLY',_mis(n,'SUBTRACT',u.outputs[1],.5) if alt else _mis(n,'SUBTRACT',.5,u.outputs[1]),.22)),.36,.60); S=[]
    for sc,ra,de in ((.36,.62,.80),(.85,.66,.92),(1.9,.64,1.),(4.2,.60,.95)):
        v=n('ShaderNodeTexVoronoi',{'Vector':p,'Scale':sc,'Randomness':1.}); z=n('ShaderNodeSeparateColor',{0:v.outputs['Color']}); rr=_mis(n,'MULTIPLY',_mis(n,'MULTIPLY',_mis(n,'POWER',z.outputs[0],1.25),ra),_mis(n,'ADD',_mis(n,'MULTIPLY',den,1.05),-.05)); d=_mis(n,'SUBTRACT',rr,v.outputs['Distance']); S.append(_mis(n,'MULTIPLY',_fra(n,d,-.06,.16),de))
    al=_mis(n,'MAXIMUM',_mis(n,'MAXIMUM',S[0],S[1]),_mis(n,'MAXIMUM',S[2],S[3])); vel=_mis(n,'MULTIPLY',_fra(n,den,.35,1.),.34); al=_mis(n,'MAXIMUM',al,vel); gr=n('ShaderNodeTexNoise',{'Vector':o,'Scale':3.2,'Detail':4.}).outputs[0]; al=_mis(n,'MULTIPLY',al,_fra(n,gr,.25,.62,.55,1.)); bo=lambda x: _mis(n,'MULTIPLY',_fra(n,x,.0,.14),_fra(n,x,1.,.86)); al=_mis(n,'MULTIPLY',al,_mis(n,'MULTIPLY',bo(u.outputs[0]),bo(u.outputs[1]))); n.su('Alpha',_mis(n,'MULTIPLY',al,.90)); c=n('ShaderNodeValToRGB',{0:gr}); e=c.color_ramp.elements; e[0].position=.30; e[0].color=(.030,.034,.028,1); e[1].position=.72; e[1].color=(.105,.115,.085,1); n.su('Base Color',c.outputs[0]); return m
def patate_vere(O):
    m,n=mat('patata_v',c=(.42,.29,.14),r=.78,sss=.06); o=n('ShaderNodeTexCoord').outputs['Object']; a=n('ShaderNodeTexNoise',{'Vector':o,'Scale':.55,'Detail':6.,'Roughness':.62}).outputs[0]; c=n('ShaderNodeValToRGB',{0:a}); e=c.color_ramp.elements; e[0].position=.32; e[0].color=(.225,.140,.065,1); e[1].position=.70; e[1].color=(.505,.365,.190,1); v=n('ShaderNodeTexVoronoi',{'Vector':o,'Scale':1.25}); pu=_fra(n,v.outputs['Distance'],.05,.15); mu=n('ShaderNodeMix',{0:pu},data_type='RGBA'); mu.inputs[6].default_value=(.13,.080,.040,1); n.t.links.new(c.outputs[0],mu.inputs[7]); n.su('Base Color',mu.outputs[2]); h=_mis(n,'ADD',_mis(n,'MULTIPLY',a,1.),_mis(n,'MULTIPLY',pu,.35)); b=n('ShaderNodeBump',{'Height':h,'Strength':.35,'Distance':.02}); n.su('Normal',b.outputs[0]); g,_=mat('germoglio_v',c=(.56,.47,.42),r=.5,sss=.25)
    for q in O:
        if q.type!='MESH': continue
        for s in q.material_slots:
            if s.material and s.material.name.startswith('truciolare'): s.link='OBJECT'; s.material=m
            elif s.material and s.material.name.startswith('ppr'): s.link='OBJECT'; s.material=g
def materiale(q):
    n_,cc,op,dis=q['n'],q.get('c'),q.get('op',1),q.get('d'); d=MAT.get(n_) or MAT['acciaio']; k=(n_,cc,round(op or 1,2),dis)
    if k in _MM and _MM[k].name in bpy.data.materials: return _MM[k]
    if n_ in SPECIALI and not dis: m=SPECIALI[n_](q); _MM[k]=m; return m
    m=bpy.data.materials.new(n_); n=N(m); base=lin(cc or d['c']); n.su('Base Color',(*base,1)); n.su('Metallic',d.get('m',0)); n.su('Roughness',d.get('r',.5)); t=d.get('t')
    if t:
        s=t.get('s','cnr'); uv=n('ShaderNodeUVMap')
        if 'c' in s: x=n('ShaderNodeTexImage',{'Vector':uv.outputs[0]},image=_imm(t['n'],'c',True)); mu=n('ShaderNodeMix',{0:1.0},data_type='RGBA',blend_type='MULTIPLY'); n.t.links.new(x.outputs[0],mu.inputs[6]); mu.inputs[7].default_value=(*base,1); n.su('Base Color',mu.outputs[2]); 
        if 'c' in s and t.get('uno'): n.su('Alpha',x.outputs[1])
        if 'n' in s: x=n('ShaderNodeTexImage',{'Vector':uv.outputs[0]},image=_imm(t['n'],'n',False)); nm=n('ShaderNodeNormalMap',{'Strength':t.get('k',1),'Color':x.outputs[0]}); n.su('Normal',nm.outputs[0])
        if 'r' in s: x=n('ShaderNodeTexImage',{'Vector':uv.outputs[0]},image=_imm(t['n'],'r',False)); mu=n('ShaderNodeMath',{0:x.outputs[0],1:d.get('r',1)},operation='MULTIPLY'); n.su('Roughness',mu.outputs[0])
    if dis or d.get('d'): x=n('ShaderNodeTexImage',image=_disegno(dis or json.dumps(d['d'])),extension='EXTEND'); n.su('Base Color',x.outputs[0])
    if n_ in('vetro','bolla'): n.su('Transmission Weight',1); n.su('IOR',1.45); n.su('Roughness',.02); n.su('Base Color',(.95,.98,1,1))
    elif op is not None and op<.99: n.su('Alpha',op)
    if d.get('luce'): n.su('Emission Color',(*lin(d['luce']),1)); n.su('Emission Strength',3)
    _MM[k]=m; return m
class Importata:
    def __init__(s,nome,togli=(),solo=None,nomi=None):
        import mmap as _mm; _f=open(SC+nome+'.bin','rb'); B=_mm.mmap(_f.fileno(),0,access=_mm.ACCESS_READ); _f.close();
        n=struct.unpack('<I',B[:4])[0]; H=json.loads(B[4:4+n]); base=(4+n+3)//4*4; arr=lambda q,T:np.frombuffer(B,T,q[1],base+q[0]); s.H=H; s.P={}; s.O={}; s.L0={}; s.Pre={}; s.parti=H['parti']; MW={}
        fuori=lambda i: i is not None and (any(i==t or i.startswith(t+'.') for t in togli) or (solo is not None and not any(i==t or i.startswith(t+'.') for t in solo)))
        for i,p in H['parti'].items():
            if fuori(i): continue
            e=p['m']; MW[i]=Matrix([[e[r+c*4] for c in range(4)] for r in range(4)]); o=bpy.data.objects.new('p.'+i,None); bpy.context.scene.collection.objects.link(o); s.P[i]=o
        for i,o in s.P.items():
            su=H['parti'][i]['su']; 
            if su in s.P: o.parent=s.P[su]; L=MW[su].inverted_safe()@MW[i]; pre=Matrix.Identity(4)
            else: L=MW[i]; pre=W0
            o.matrix_parent_inverse=Matrix.Identity(4); o.matrix_basis=pre@L; s.L0[i]=L.copy(); s.Pre[i]=pre; s.O[i]=[]
        G={}
        for q in H['pezzi']:
            i=q['id']
            if i is None and solo is not None or fuori(i): continue
            g=H['geo'][q['g']]
            if q['g'] not in G:
                P=arr(g['p'],'<f4').reshape(-1,3); Nn=arr(g['n'],'<f4').reshape(-1,3); T=(arr(g['i'],'<u4') if g['i'] else np.arange(len(P),dtype='u4')).reshape(-1,3).copy(); mt=np.zeros(len(T),int)
                for a,cn,mi in (g['gr'] or []): mt[a//3:(a+cn)//3]=mi or 0
                me=bpy.data.meshes.new(q['g'][:30]); me.vertices.add(len(P)); me.vertices.foreach_set('co',P.astype('f4').ravel()); me.loops.add(len(T)*3); me.loops.foreach_set('vertex_index',T.astype('i4').ravel()); me.polygons.add(len(T)); me.polygons.foreach_set('loop_start',np.arange(0,len(T)*3,3,dtype='i4')); me.polygons.foreach_set('use_smooth',np.ones(len(T),bool)); me.polygons.foreach_set('material_index',mt.astype('i4'))
                if g['uv']: U=arr(g['uv'],'<f4').reshape(-1,2); ul=me.uv_layers.new(name='UVMap'); ul.data.foreach_set('uv',U[T.ravel()].ravel())
                me.update(calc_edges=True); me.validate(clean_customdata=False)
                if len(me.loops)==len(T)*3: Nn=Nn/np.maximum(np.linalg.norm(Nn,axis=1,keepdims=True),1e-9); me.normals_split_custom_set(Nn[T.ravel()].tolist())
                G[q['g']]=me
            me=G[q['g']]; o=bpy.data.objects.new((i or 'fisso').replace('.','_'),me); bpy.context.scene.collection.objects.link(o); e=q['m']; M=Matrix([[e[r+c*4] for c in range(4)] for r in range(4)])
            if i in s.P: o.parent=s.P[i]; o.matrix_parent_inverse=Matrix.Identity(4); o.matrix_basis=MW[i].inverted_safe()@M; s.O[i].append(o)
            else: o.matrix_basis=W0@M
            ms=[materiale(x) for x in q['mat']]
            while len(me.materials)<len(ms): me.materials.append(None)
            for j,x in enumerate(ms): o.material_slots[j].link='OBJECT'; o.material_slots[j].material=x
            o.hide_render=not q['v']; o['vis']=q['v']; o['nome']=(nomi or {}).get(i,i) or 'fisso'
            if q['mat'][0]['n'] in('acqua','acqua_goccia','vetro','vetrino9'): o.visible_shadow=False
        s.MW=MW
    def sotto(s,i): return [k for k in s.P if k==i or k.startswith(i+'.') or s._figlio(k,i)]
    def _figlio(s,k,i):
        while k:
            k=s.parti[k]['su']
            if k==i: return True
        return False
    def oggetti(s,*ids): return [o for i in ids for k in s.sotto(i) for o in s.O[k]]
    def mostra(s,i,si=True): [setattr(o,'hide_render',not si) for o in s.oggetti(i)]
    def asse(s,i):
        if not hasattr(s,'_assi'): s._assi={}
        if i not in s._assi:
            g=s.parti[i].get('gi') or {}; a=Vector(g.get('a',(0,1,0))).normalized(); q=s.L0[i].to_3x3().normalized(); al=(q.inverted()@a).normalized()
            if not i.endswith('leva') and abs(al.dot(a))<.98:
                bpy.context.view_layer.update(); V=[s.P[i].matrix_world.inverted()@(o.matrix_world@v.co) for o in s.O[i][:4] if o.type=='MESH' for v in o.data.vertices]
                if len(V)>5: V=np.array(V); C=V-V.mean(0); w,E=np.linalg.eigh(C.T@C/len(C)); k=int(np.argmax([min(abs(w[j]-w[(j+1)%3]),abs(w[j]-w[(j+2)%3])) for j in range(3)])); u=Vector(E[:,k]); a=al if abs(u.dot(al))>.97 and abs(u.dot(a))<.9 else a
            s._assi[i]=a
        return s._assi[i].copy()
    def muovi(s,i,su=(0,0,0),giri=0.0,asse=None,lungo=0.0,perno=None,ang=None):
        a=(Vector(asse).normalized() if asse else s.asse(i)); L=s.L0[i]; R=Matrix.Rotation(ang if ang is not None else giri*2*math.pi,4,a); p=Vector(perno) if perno else None
        if p: R=Matrix.Translation(p)@R@Matrix.Translation(-p)
        s.P[i].matrix_basis=s.Pre[i]@Matrix.Translation(Vector(su))@L@Matrix.Translation(a*lungo)@R
    def libera(s,*ids):
        for i in ids: s.P[i].parent=None; s.L0[i]=s.MW[i].copy(); s.Pre[i]=W0; s.P[i].matrix_basis=W0@s.MW[i]
    def metti(s,i,M): s.P[i].matrix_basis=s.Pre[i]@M
    def viaggio(s,i,t,arrivo,alto=8.0,alto2=None,giro=None,da=None):
        A=(da or s.MW[i]); p,q,_=A.decompose(); P,Q,_=arrivo.decompose(); a=p+Vector((0,alto,0)); b=P+Vector((0,alto if alto2 is None else alto2,0)); k=1-t; x=p*k**3+a*3*k*k*t+b*3*k*t*t+P*t**3; e=min(1,max(0,(t-.15)/.75)); e=e*e*(3-2*e); s.P[i].matrix_basis=s.Pre[i]@Matrix.Translation(x)@q.slerp(Q,e).to_matrix().to_4x4()
    def svita(s,i,t,giri=None,corsa=None,verso=1):
        g=s.parti[i].get('gi') or {}; s.muovi(i,giri=verso*(giri if giri is not None else g.get('n',3))*t,lungo=(corsa if corsa is not None else g.get('c',1))*t)
    def centro(s,i):
        bpy.context.view_layer.update(); V=[o.matrix_world@Vector(c) for o in s.oggetti(i) if not o.hide_render for c in o.bound_box]; return (Vector([min(v[k] for v in V) for k in range(3)])+Vector([max(v[k] for v in V) for k in range(3)]))/2
def importa(nome,**k): return Importata(nome,**k)
def luce_stanza(hd='apartment',giro=200,amb=.8,aree=()):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; t=w.node_tree; bg=next(n for n in t.nodes if n.type=='BACKGROUND'); e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=hdr(hd); mp=t.nodes.new('ShaderNodeMapping'); tc=t.nodes.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['Generated'],mp.inputs[0]); mp.inputs['Rotation'].default_value=(0,0,math.radians(giro)); t.links.new(mp.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=amb
    for n,p,verso,dim,en,c in aree: area(n,p,verso,dim,en,c)
def area(n,p,verso,dim,en,c=(1,.97,.93)):
    l=bpy.data.lights.new(n,'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=dim; l.energy=en; l.color=c; o=bpy.data.objects.new(n,l); o.location=p; o.rotation_euler=(Vector(verso)-Vector(p)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def cam_cm(da,verso,mm=50,f=5,fuoco=None): return camera(tuple(v3(*da)),tuple(v3(*verso)),mm,f,tuple(v3(*(fuoco or verso))))

def quota(x,z,alto=200.0,salta=()):
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); p=v3(x,alto,z)
    for _ in range(12):
        ok,loc,nor,_i,ob,_m=bpy.context.scene.ray_cast(dg,p,Vector((0,0,-1)))
        if not ok: return None
        if ob.hide_render or ob.get('nome') in salta: p=loc-Vector((0,0,.001)); continue
        return loc.z/K
def posa_cm(x,y,z,ry=0,rx=0,rz=0): return Matrix.Translation((x,y,z))@Euler((math.radians(rx),math.radians(ry),math.radians(rz)),'XYZ').to_matrix().to_4x4()
