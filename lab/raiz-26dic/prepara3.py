# Recortes de las referencias elegidas por Hugo: M = donde esta la cosa, D = su luz. Sin fondo y sin marco.
import sys,numpy as np
from PIL import Image
from multiprocessing import Pool
from scipy.ndimage import gaussian_filter as G, gaussian_filter1d as G1
W,H=432,540; R='../../refs/touchdesigner-moodboard/'
def ss(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def gif(n,fr=None,ext='.gif'):
    im=Image.open(R+n+ext); o=[]
    for k in (fr if fr is not None else range(getattr(im,'n_frames',1))): im.seek(k); o.append(np.asarray(im.convert('RGB'),np.float32)/255)
    return o
def pon(a,e,cx,cy):          # e: escala; cx,cy: donde cae el centro
    h,w=a.shape; t=np.asarray(Image.fromarray(a.astype(np.float32)).resize((int(w*e),int(h*e)),Image.BICUBIC if e>.5 else Image.LANCZOS)); o=np.zeros((H,W),np.float32); h,w=t.shape; x,y=int(cx-w/2),int(cy-h/2)
    x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H); o[y0:y1,x0:x1]=t[y0-y:y1-y,x0-x:x1-x]; return o
def borde(h,w,q=.08): y,x=np.mgrid[0:h,0:w]; return ss(0,q,x/w)*ss(0,q,1-x/w)*ss(0,q,y/h)*ss(0,q,1-y/h)
Y=np.array([.3,.59,.11],np.float32)
def eclipse():
    o=[]
    for f in gif('02'): r=f[...,0]; d=ss(.32,1,r)*(.55+.45*f[...,1]/.8); o.append((pon(ss(.30,.6,G(r,1)),.62,W/2,H*.40),pon(d,.62,W/2,H*.40)))
    return o
def manos():
    f=gif('12',ext='.jpg')[0]@Y; f=np.asarray(Image.fromarray(f).resize((960,540),Image.LANCZOS)); o=[]
    for x in (0,120,270,430): c=f[:,x:x+432]; o.append((np.ones((H,W),np.float32),ss(.12,.85,c)*(.35+.65*borde(H,W,.25))))
    return o
def brote():
    o=[]; b=None
    for f in gif('09'):
        g=G(f[...,1]-.55*f[...,0]-.55*f[...,2],1.2); m=ss(.06,.17,g); h,w=m.shape; m=m*borde(h,w,.10); d=ss(.12,.80,f@Y); o.append((pon(m,1.25,W/2,H*.52),pon(d,1.25,W/2,H*.52)))
    return o
def libelula():
    o=[]
    for f in gif('03'): l=f.max(-1); d=np.clip(l*2.3,0,1)**.8; o.append((pon(ss(.03,.2,G(l,1.2)),1.0,W/2,H*.5),pon(d,1.0,W/2,H*.5)))
    return o
def gente():
    o=[]
    for f in gif('26',range(18,41)):
        l=f[...,1]; c=l[235:525]; d=ss(.0,.75,c); m=1-ss(.62,.80,G(c,.8)); h,w=m.shape; yy=np.mgrid[0:h,0:w][0]/h; m=m*ss(0,.12,yy)*ss(0,.12,1-yy); o.append((pon(m,1.05,W/2,H*.6),pon(d,1.05,W/2,H*.6)))
    return o
def andan():
    o=[]
    for f in gif('26',range(0,20)): l=f[...,0]; b=np.median(l); m=ss(.10,.32,np.abs(G(l,1.2)-b)); h,w=l.shape; o.append((pon(m*borde(h,w),.75,W/2,H*.55),pon(1-l,.75,W/2,H*.55)))
    return o
def puntos():
    o=[]
    for f in gif('23',range(0,32)): l=f.max(-1); m=ss(.12,.45,G(l,1)); h,w=l.shape; o.append((pon(m*borde(h,w,.05),.62,W/2,H*.55),pon(l*f[...,1]*.6+l*.4,.62,W/2,H*.55)))
    return o
def pelo():
    o=[]
    for f in gif('17',range(6,11)):
        l=G(f@Y,1)[104:,6:-6]; h,w=l.shape; c=G1(np.percentile(l,85,axis=1),8)[:,None]; m=ss(.12,.45,1-l/c)*ss(0,.10,np.mgrid[0:h,0:w][1]/w)*ss(0,.1,1-np.mgrid[0:h,0:w][1]/w); d=l/c; o.append((pon(m,1.75,W/2,H-h*1.75/2+3),pon(ss(0,1.1,d),1.75,W/2,H-h*1.75/2+3)))
    return o
def agua():
    return [(np.ones((H,W),np.float32),np.asarray(Image.fromarray(ss(.12,.95,f@Y)[40:690,5:525]).resize((W,H),Image.BICUBIC))) for f in gif('06')]
def mano():
    import subprocess
    p=subprocess.run(['ffmpeg','-v','error','-i','../../piezas/in-between/banco/manos_11666243.mp4','-vf','fps=15,scale=432:768','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; o=[]
    for f in np.frombuffer(p,np.uint8).reshape(-1,768,432,3)[:,170:710].astype(np.float32)/255: l=f.max(-1); o.append((ss(.035,.13,G(l,1.2)),np.clip((l-.03)/.80,0,1)**.62))
    return o
def diente():
    f=gif('24',ext='.jpg')[0].max(-1); f=np.asarray(Image.fromarray(f).resize((720,720),Image.LANCZOS)); b=G(f,60); d=np.clip((f-b-.03)*2.6,0,1); d=d*borde(720,720,.14); return [(ss(.05,.30,G(d,1.2)),d)]*1 and [(pon(ss(.05,.30,G(d,1.2)),1.35,W/2,H*.62),pon(d,1.35,W/2,H*.62))]
def concha():
    f=gif('20',ext='.jpg')[0]@Y; f=np.asarray(Image.fromarray(f).resize((432,768),Image.LANCZOS)); m=ss(.12,.32,G(f,1)); return [(pon(m,1.5,W/2,H*.5),pon(ss(.05,.9,f),1.5,W/2,H*.5))]
def uno(n):
    v=globals()[n](); M=np.stack([a for a,_ in v]); D=np.stack([b for _,b in v]); q=lambda a:(np.clip(a,0,1)*255).astype(np.uint8); np.savez('ver/%s.npz'%n,M=q(M),D=q(D)); k=np.linspace(0,len(M)-1,10).astype(int); return n,len(M),np.vstack([np.hstack(q(M)[k]),np.hstack(q(M*D)[k])])
if __name__=='__main__':
    N=sys.argv[1:] or 'eclipse manos brote libelula gente andan puntos pelo agua'.split()
    with Pool(5) as p: r=p.map(uno,N,1)
    print([(a,b) for a,b,_ in r]); Image.fromarray(np.vstack([c for *_,c in r])).resize((1500,375*len(r)//1)).save('ver/x3.png')
