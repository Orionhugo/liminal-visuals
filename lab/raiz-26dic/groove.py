# El baile de la 5.47: coge cada golpe real que NO es el bombo y con eso mueve la luz, el sitio y el tiempo de las figuras.
import subprocess,numpy as np
F,BT,N=30,.46875,900
A='../../piezas/td-prueba-547/assets/547v2_210-270.wav'
def golpes():
    sr,n,h=22050,1024,147; x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','28','-t','30','-i',A,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    w=np.hanning(n); T=(len(x)-n)//h; S=np.abs(np.stack([np.fft.rfft(x[i*h:i*h+n]*w) for i in range(T)])); f=np.fft.rfftfreq(n,1/sr); t=(np.arange(T)*h+n/2)/sr; o=np.zeros(T)
    for a,b,p in ((300,1500,1.),(1500,5000,1.),(5000,11000,.6)):
        e=np.log1p(20*S[:,(f>=a)&(f<b)].mean(1)); d=np.maximum(e[3:]-e[:-3],0); d=np.r_[0,0,0,d]; o+=p*d/np.percentile(d,99)
    G=[]; last=-1
    for i in np.argsort(o)[::-1]:
        if o[i]<.55: break
        if all(abs(t[i]-q)>.085 for q,_ in G):
            fase=(t[i]/BT)%1; fase=min(fase,1-fase)*BT
            G.append((t[i],float(min(o[i]/1.8,1.2))*(.35 if fase<.03 else 1.)))     # lo que cae con el bombo pesa poco
    return sorted(G)
def construye():
    g=golpes(); r=np.random.default_rng(547); t=np.arange(N)/F; luz=np.zeros(N); av=np.zeros(N); p=np.zeros(4); v=np.zeros(4); P=np.zeros((N,4)); K=[]
    imp=np.zeros((N,4))
    for q,a in g:
        i=min(int(np.ceil(q*F-.2)),N-1); tau=r.choice([.05,.09,.16,.30],p=[.3,.3,.25,.15]); s=-.85 if r.random()<.30 else 1.; dt=np.clip(t-t[i],0,None); e=np.where(np.arange(N)>=i,np.exp(-dt/tau),0); luz+=s*a*e
        an=r.uniform(0,2*np.pi); imp[i]+=a*np.array([np.cos(an)*1.,np.sin(an)*.75,r.normal()*.8,r.normal()*.8]); av+=a*(2.6 if r.random()>.16 else -1.3)*np.where(np.arange(N)>=i,np.exp(-dt/.13),0); K.append((i,a,s,int(r.integers(1<<30))))
    for i in range(N):                                   # muelle blando: se pasa, vuelve y se cruza con el golpe siguiente
        v+=imp[i]*np.array([2.,2.,2.,2.]); v+=(-34*p-3.4*v)/F; p=p+v/F; P[i]=p
    P/=np.percentile(np.abs(P),97,axis=0); return dict(luz=luz,av=.28+av,P=np.clip(P,-1.6,1.6),K=K,g=g)
if __name__=='__main__':
    c=construye(); g=c['g']; print(len(g),'golpes; separaciones (s):',np.round(np.diff([a for a,_ in g]),2)[:40]); fa=np.array([(a/BT)%1 for a,_ in g]); print('reparto dentro del golpe de bombo',np.histogram(fa,8,(0,1))[0]); print('en el silencio',[round(a,2) for a,_ in g if 15<=a<16.9])
