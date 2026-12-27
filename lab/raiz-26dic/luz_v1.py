# Una cosa cada vez. La figura y el fondo comparten luz: sube, cambian de lado, se apaga. El color va al final del todo.
import sys,subprocess,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G, zoom
W,H,F,BT=864,1080,30,.46875
def ss(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def curva(b,*k):
    for (a,x),(c,y) in zip(k,k[1:]):
        if a<=b<c: return x+(y-x)*float(ss(a,c,b))
    return k[0][1] if b<k[0][0] else k[-1][1]
C={}
def clip(n):
    if n not in C: z=np.load('ver/%s.npz'%n); C[n]=(z['M'].astype(np.float32)/255,z['D'].astype(np.float32)/255)
    return C[n]
def cuadro(n,x):                                   # fotograma intermedio: funde dos vecinos, como una estela
    M,D=clip(n); x=min(max(x,0),len(M)-1.001); i=int(x); f=x-i; f=float(ss(.1,.9,f)); return tuple(np.asarray(Image.fromarray(a[i]*(1-f)+a[i+1]*f).resize((W,H),Image.BICUBIC)) for a in (M,D))
def peq(a,s): return np.asarray(Image.fromarray(G(np.asarray(Image.fromarray(a.astype(np.float32)).resize((W//4,H//4),Image.BILINEAR)),s/4).astype(np.float32)).resize((W,H),Image.BICUBIC))
def vaiven(t,n): t=t%(2*n); return n-abs(t-n)
port=np.asarray(Image.open(r'C:/Users/hugos/Downloads/ABLETON LIVE/EP - In Between/COVER/Portada - EP - In Between.png').convert('RGB').resize((841,841)),np.float32)/255@np.array([.3,.59,.11],np.float32)
def trozo(x,y,w,h,s): a=G(port[y:y+h,x:x+w],s); a=np.asarray(Image.fromarray(a).resize((W+80,H+100),Image.BICUBIC)); return a
cielo=trozo(480,90,240,300,.9); cielo=cielo/np.percentile(cielo,90); tinta=trozo(20,470,280,350,.7); tinta=np.clip((tinta-np.percentile(tinta,60))*2.2,0,1)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); xx/=W; yy/=H
RAMPAS={'bn':[(0,(8,8,8)),(.35,(70,70,70)),(.7,(165,165,165)),(1,(240,240,238))],'portada':[(0,(5,12,15)),(.30,(38,52,60)),(.65,(140,154,161)),(1,(238,241,241))]}
def color(L,r): p=RAMPAS[r]; x=[a for a,_ in p]; return np.stack([np.interp(L,x,[c[k] for _,c in p]) for k in range(3)],-1).astype(np.uint8)
def plano(b):
    if b<9.6: n='baileA'; x=vaiven((b-.5)*BT*4.2,5); s=curva(b,(1.6,0),(4.2,.66),(6.4,.58),(9.2,0)); g=curva(b,(2,.0),(5,.05),(9,0)); c=curva(b,(.4,0),(2.2,.55),(4.4,.05),(7.5,.05),(8.6,.22),(9.5,0))
    elif b<22: n='baileB'; x=vaiven((b-9.6)*BT*5.0,8); s=curva(b,(10,0),(11.6,.66),(12.4,.60),(13.8,.04),(19,.04),(20,.34),(21.7,0)); g=curva(b,(11.9,.02),(14,.56),(18.4,.50),(20,.05),(21.6,0)); c=curva(b,(9.6,0),(10.8,.5),(12.4,0),(20.4,0),(21,.2),(21.9,0))
    elif b<42: n='tulipan'; x=curva(b,(22,0),(32,22),(36,34),(40.5,71),(42,72)); s=curva(b,(22.8,0),(25.6,.80),(30.8,.62),(32.4,.0),(35.8,.0),(36.4,1.0),(38.2,.82),(41.6,0)); g=curva(b,(24,0),(27,.05),(32,.0),(36,.0),(36.4,.10),(41,0)); c=curva(b,(22.2,0),(23.8,.42),(25.6,0),(31.4,0),(33,.40),(35.6,.55),(36.6,0),(40.6,0),(41.2,.15),(41.9,0))
    else: n='chica'; x=vaiven((b-42)*BT*9.5,83); s=curva(b,(43,0),(45.4,.72),(48.4,.66),(50.4,.04),(56,.04),(57.8,.62),(60,.5),(63.4,0)); g=curva(b,(48,.02),(50.8,.60),(55.6,.54),(57.8,.04),(63,0)); c=curva(b,(42.2,0),(44,.5),(45.8,0),(61.6,0),(62.4,.25),(63.8,0))
    return n,x,s,g,c
def luz(i):
    t=i/F; b=(t/BT)%64; n,x,s,g,c=plano(b); m,d=cuadro(n,x); calla=32<=b<36
    ola=1. if calla else .80+.26*(.5+.5*np.cos(2*np.pi*(b%2)/2))                               # la respiracion: cada dos golpes
    golpe=0 if calla else (1-b%1)**3
    dx,dy=int(40+36*np.sin(t*.13)),int(50+44*np.cos(t*.11)); pap=cielo[dy:dy+H,dx:dx+W]; tin=tinta[dy:dy+H,dx:dx+W]
    foco=np.exp(-(((xx-.5-.10*np.sin(t*.31))/.62)**2+((yy-.52-.05*np.cos(t*.27))/.72)**2)); fondo=.030+.035*tin*(.5+.5*foco)+g*pap*(.42+.62*foco)
    dentro=.10+.82*d if n=='tulipan' else (.62+.42*d)*(.34+1.05*np.clip(1-peq(m,44),0,1)*(.75+.5*(xx-.2)))
    mp=G(m[::2,::2],2.2); e=np.hypot(*np.gradient(mp))*7.5; e=np.asarray(Image.fromarray(np.clip(e,0,1).astype(np.float32)).resize((W,H),Image.BICUBIC))*(.35+.65*d*(n!='baileA')+.3*foco)
    c*=.42 if not calla else .62; L=(fondo*(1-m)+(s*dentro*(.88+.12*pap)+.022)*m)*ola*(1+.06*golpe)+c*e*(.75+.25*ola); L=L+.17*peq(L,36)
    r=np.random.default_rng(int(t*15)); gr=r.normal(0,1,(H,W)).astype(np.float32); g2=np.asarray(Image.fromarray(r.normal(0,1,(H//2,W//2)).astype(np.float32)).resize((W,H),Image.BILINEAR)); return np.clip(L+(gr*.55+g2*.6)*.030*(.45+1.5*np.sqrt(np.clip(L,0,1))),0,1)
def tramo(a):
    r,i0,i1=a; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','gray','-s','%dx%d'%(W,H),'-r',str(F),'-i','-','-c:v','libx264','-threads','2','-preset','veryfast','-crf','8','-pix_fmt','gray','ver/t_%s_%04d.mp4'%(r,i0)],stdin=subprocess.PIPE)
    for i in range(i0,i1): p.stdin.write((luz(i)*255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    from multiprocessing import Pool
    if sys.argv[1]=='mira':
        B=[1.5,2.5,4.5,8.5,11,12.5,14.4,16.5,20,21.3,24,26,30,34,35.5,36.5,38.2,40.6,44,46,49.6,53,58,62.5]
        with Pool(5) as p: L=p.map(luz,[int(b*BT*F) for b in B],1)
        I=[Image.fromarray(color(l,sys.argv[2])).resize((225,281)) for l in L]; o=Image.new('RGB',(1800,843))
        for k,x in enumerate(I): o.paste(x,(225*(k%8),281*(k//8)))
        o.save('ver/mira_%s.png'%sys.argv[2])
    else:
        r=sys.argv[2]; T=[(r,k,min(k+60,900)) for k in range(0,900,60)]
        with Pool(5) as p: p.map(tramo,T,1)
        open('ver/l_%s.txt'%r,'w').write(''.join("file 't_%s_%04d.mp4'\n"%(r,k) for _,k,_ in T))
