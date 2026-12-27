# Que suena y cuando: por bandas, en dieciseisavos, quitando el bombo.
import subprocess,numpy as np
A='../../piezas/td-prueba-547/assets/547v2_210-270.wav'; sr=22050
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','28','-t','30','-i',A,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
n=1024;h=147; w=np.hanning(n); T=(len(x)-n)//h; S=np.abs(np.stack([np.fft.rfft(x[i*h:i*h+n]*w) for i in range(T)])); fr=np.fft.rfftfreq(n,1/sr); t=(np.arange(T)*h+n/2)/sr
B={'bombo':(30,110),'bajo':(110,300),'medio':(300,1500),'agudo':(1500,5000),'plato':(5000,11000)}
print('paso    '+' '.join('%4d'%k for k in range(16)))
E={}
for k,(a,b) in B.items():
    e=np.log1p(20*S[:,(fr>=a)&(fr<b)].mean(1)); f=np.maximum(np.diff(e,prepend=e[0]),0); f=np.convolve(f,np.ones(5)/5,'same'); E[k]=f/np.percentile(f,99.5)
    st=(t/(.46875/4)+.5).astype(int); g=np.array([E[k][st==s].max() if (st==s).any() else 0 for s in range(256)]).reshape(16,16)
    print('%-7s'%k,' '.join('%4.2f'%v for v in g.mean(0))); E[k+'g']=g
print('medio+agudo por compas'); 
for r in range(16): print(r,' '.join('%3.1f'%v for v in ((E['mediog']+E['agudog'])/2)[r]))
