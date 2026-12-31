
import sherpa_onnx,numpy as np,json,subprocess,re,difflib; D='/home/claude/orecchie/small/small'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'-encoder.int8.onnx',decoder=D+'-decoder.int8.onnx',tokens=D+'-tokens.txt',language='it',task='transcribe',num_threads=2)
P=json.load(open('uscita/dati.json'))['pezzi']; a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','uscita/film.mp4','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768; print('audio',round(len(a)/16000,1),'s, filmato',P[-1]['b'],'s')
n=lambda s: re.sub(r'[^a-zàèéìòù0-9 ]','',s.lower().replace('’',"'").replace("'",' ')).split(); male=0
for p in P:
    x=a[int(p['a']*16000):int(p['b']*16000)]
    if p['t']=='A':
        m=float(np.abs(x).max()) if len(x) else 0
        if m>.01: male+=1; print('VOCE SOPRA L’AZIONE',p['a'],p['img'],round(m,3))
        continue
    s=r.create_stream(); s.accept_waveform(16000,np.concatenate([np.zeros(3200,np.float32),x,np.zeros(8000,np.float32)])); r.decode_stream(s); v=difflib.SequenceMatcher(None,n(p['voce']),n(s.result.text)).ratio(); fine=np.flatnonzero(np.abs(x)>.012); print(f"{int(p['a']//60)}:{p['a']%60:04.1f} {v:.2f} | {p['voce']} | {s.result.text.strip() if v<1 else '='} | silenzio dopo {round((len(x)-fine[-1])/16000,2) if len(fine) else '?'}")
    if 'punto' in s.result.text.lower(): print('   !!! «punto»'); male+=1
print('problemi',male)
