import sys,cv2,numpy as np,glob,re
nome=sys.argv[1]; src=open('clip.py').read()+open('altre.py').read(); W,H=1280,720
m=re.search(r"def "+nome+r"\(\):.*?bordo=\(([^)]*)\)",src,re.S); b=[float(x) for x in m[1].split(',')]; z=(round(b[0]*W),round(b[1]*W),round((1-b[3])*H),round((1-b[2])*H)); ns={'cv2':cv2,'np':np,'W':W,'H':H}; f=src[src.index("def rifondi("):]; f=f[:f.index("if __name__")]; exec(f,ns); n=len(glob.glob(f'fot/{nome}/[0-9]*.jpg')); ns['rifondi'](f'fot/{nome}/',f'fot/{nome}/lastra2.png',z,n); print(nome,z,n)
