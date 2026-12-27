# Deja cada referencia en dos mapas a tamano final: M (que es figura) y D (su luz de dentro). Sin fondo y sin marco.
import subprocess,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G, gaussian_filter1d as G1, label, binary_fill_holes
W,H=432,540; R='../../refs/touchdesigner-moodboard/'
def ss(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def gif(n,fr):
    im=Image.open(R+n+'.gif'); o=[]
    for k in fr: im.seek(k); o.append(np.asarray(im.convert('RGB'),np.float32)/255)
    return np.stack(o)@np.array([.3,.59,.11],np.float32)
def pon(a,esc,x,y):        # x,y: donde cae la esquina de arriba a la izquierda, en el lienzo
    h,w=a.shape; t=np.asarray(Image.fromarray(a.astype(np.float32)).resize((int(w*esc),int(h*esc)),Image.BICUBIC)); o=np.zeros((H,W),np.float32); x,y=int(x),int(y); h,w=t.shape
    x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H); o[y0:y1,x0:x1]=t[y0-y:y1-y,x0-x:x1-x]; return o
def baile(fr,u=(.26,.62)):
    M=[];D=[]
    v=gif('17',fr)[:,4:-2,5:-5]
    for l in v:
        l=G(l,1.0); h,w=l.shape; c=G1(np.percentile(l,90 if u[0]>.2 else 80,axis=1),12)[:,None]; m=ss(u[0],u[1],1-l/c)
        yy,xx=np.mgrid[0:h,0:w]; m=m*ss(0,.10,xx/w)*ss(0,.10,1-xx/w)*ss(0,.045,yy/h); q,k=label(m>.12); z=np.bincount(q.ravel()); m=m*~((q>0)&(z[q]<260)); cx=(m*xx).sum()/m.sum()
        e=1.32; M.append(pon(m,e,W*.5-cx*e*.55-w*e*.45*.5,H-h*e+3)); D.append(pon(ss(.0,.6,l/c),e,W*.5-cx*e*.55-w*e*.45*.5,H-h*e+3))
    return np.stack(M),np.stack(D)
def tulipan():
    v=gif('10',range(2,75))[:,14:352,12:400]; M=[];D=[]
    for l in v:
        b=np.percentile(l,30); c=np.percentile(l,97); d=np.clip((l-b)/(c-b),0,1.2); h,w=l.shape; yy,xx=np.mgrid[0:h,0:w]
        f=ss(0,.10,1-xx/w)*ss(0,.10,yy/h); m=ss(.10,.42,G(d,1.6))*f; e=1.30; M.append(pon(m,e,-8,H-h*e+4)); D.append(pon(d*f,e,-8,H-h*e+4))
    M=G1(np.stack(M),.8,axis=0); return M,G1(np.stack(D),.8,axis=0)
def chica():
    p=subprocess.run(['ffmpeg','-v','error','-i','../lugar-25dic/mat/figura.mov','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; v=np.frombuffer(p,np.uint8).reshape(-1,640,360,3).astype(np.float32)/255; M=[];D=[]
    for f in v: a=f.max(-1); e=.92; m=ss(.08,.75,G(a,.6)); h=binary_fill_holes(m>.5)&(m<=.5); q,_=label(h); z=np.bincount(q.ravel()); h=h&(z[q]<160); m=np.maximum(m,np.clip(G(h*1.,1.5)*2,0,1)); M.append(pon(m,e,W*.5-180*e,H-640*e+10)); D.append(pon(f[...,1],e,W*.5-180*e,H-640*e+10))
    return np.stack(M),np.stack(D)
import sys
for n,(M,D) in dict(baileA=baile(range(0,6),(.10,.38)),baileB=baile(range(12,21)),tulipan=tulipan(),chica=chica()).items():
    np.savez('ver/%s.npz'%n,M=(np.clip(M,0,1)*255).astype(np.uint8),D=(np.clip(D,0,1)*255).astype(np.uint8)); k=np.linspace(0,len(M)-1,9).astype(int)
    Image.fromarray((np.clip(np.vstack([np.hstack(M[k]),np.hstack((D*M)[k])]),0,1)*255).astype(np.uint8)).resize((1800,500)).save('ver/x_%s.png'%n); print(n,len(M))
Image.fromarray(np.vstack([np.asarray(Image.open('ver/x_%s.png'%n)) for n in ('baileA','baileB','tulipan','chica')])).save('ver/x.png')
