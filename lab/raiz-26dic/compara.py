import subprocess,numpy as np,glob
from PIL import Image
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','raiz_v4_portada.mp4','-vf','scale=150:188','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,188,150,3)
f=sorted(glob.glob('ver/td_*.jpg')); print(len(f)); o=np.zeros((4*188,12*150,3),np.uint8)
for k,p in enumerate(f[:24]):
    i=int(p[-7:-4]); t=np.asarray(Image.open(p).convert('RGB').resize((150,188))); r,c=k//12*2,k%12; o[r*188:(r+1)*188,c*150:(c+1)*150]=v[i]; o[(r+1)*188:(r+2)*188,c*150:(c+1)*150]=t; print(i,round(v[i].mean(),1),round(t.mean(),1),end=' | ')
Image.fromarray(o).save('ver/cmp.png')
