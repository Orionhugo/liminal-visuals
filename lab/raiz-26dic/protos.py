# Tres ideas con el mismo material y el mismo groove. 15 s: golpes 24 a 56 de la 5.47 (silencio 32-36, vuelve en 36).
import sys,subprocess,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
import luz as V, luz3 as Z, luz4 as Y
from luz import W,H,ss,curva,peq,cielo,tinta,xx,yy,color
K,LZ,AV,P=Z.K,Z.LZ,Z.AV,Z.P; BT=.46875; I0,I1=338,788
def rg(*a): return np.random.default_rng([int(abs(x)) for x in a])
def cap(cl,x,i,e=1.,ox=0.,oy=0.,q=1.,suelo=False,esp=False,giro=0.,filo=0.):
    M,D=V.clip(cl); L=len(M); x=min(max(x,0),max(L-1.001,0)); k=int(x); f=x-k
    if L>1: f=float(ss(.15,.85,f)); m,d=(t[k].astype(np.float32)*(1-f)+t[k+1]*f for t in (M,D))
    else: m,d=M[0].astype(np.float32),D[0].astype(np.float32)
    if filo: r=np.arange(432)/431.; m=m*(ss(0,filo,r)*ss(0,filo,1-r))[None]
    if esp: m,d=m[:,::-1],d[:,::-1]
    p=P[i]; e=e*(1+.035*q*p[2]); an=np.radians(2.2*q*p[3]+giro); tx=(ox+.028*q*p[0])*W; ty=(oy+.022*q*p[1])*H; c,s=np.cos(an)/e/2,np.sin(an)/e/2; cx,cy,ch=W/2+tx,H/2+ty,270
    if suelo: cy,ch=H+max(ty,0)*.5+14,540
    T=(c,s,216-c*cx-s*cy,-s,c,ch+s*cx-c*cy); return tuple(np.asarray(Image.fromarray(np.ascontiguousarray(t)).transform((W,H),Image.AFFINE,T,Image.BICUBIC))/255 for t in (m,d))
def mate(m,d):                       # la mano: difuminada y mate, sin blancos ni borde duro
    s=lambda a,q:np.asarray(Image.fromarray(G(a[::2,::2],q/2).astype(np.float32)).resize((W,H),Image.BICUBIC))
    a=s(m*d,7.); h=s(m*d,26.); return np.clip(s(m,17.)*1.05,0,1),.035+.40*np.clip(a,0,1)**.85+.20*h
def cuerpo(m,d): return (.60+.42*d)*(.30+1.05*np.clip(1-peq(m,44),0,1)*(.75+.5*(xx-.2)))*.95
def av(i,a,z,x0,x1,mono=False):      # avanza a empujones del groove
    i0,i1=int(a*BT*30),int(z*BT*30); v=AV[i0:i1]; v=np.maximum(v,.05) if mono else v; c=np.cumsum(v); c=(c-c[0])/(c.max()-c[0]); return x0+(x1-x0)*float(np.clip(c[min(max(i-i0,0),len(c)-1)],0,1))
def gan(i,b,k=.62): return float(np.clip(.80+k*LZ[i],.10,1.28)) if not 32<=b<35.95 else float(np.clip(.6+.4*LZ[i],.2,1))
def papel(i): dx,dy=int(40+18*P[i][0]),int(50+18*P[i][1]); return cielo[dy:dy+H,dx:dx+W],tinta[dy:dy+H,dx:dx+W]
def base(i): pap,tin=papel(i); foco=np.exp(-(((xx-.5-.12*P[i][0])/.62)**2+((yy-.52-.08*P[i][1])/.72)**2)); return .030+.035*tin*(.5+.5*foco),pap,foco
def encima(L,m,l): return np.maximum(L*(1-.75*m),l*m+L*(1-m))
def entra(i,b,a,z,n=1.2,sal=1.2,s=0):   # a tirones
    if not a<=b<z: return 0.
    q=min((b-a)/n if n else 1,(z-b)/sal if sal else 1,1)
    if q>=1: return 1.
    k=[h for h in K if h[0]<=i][-1][3]; return .1*q+(.9*min(1,.35+q) if rg(k,s,71).random()<q*1.15 else 0)
FU=[k for k in K if k[1]>.42]        # golpes con cuerpo
# ---------- A: cada golpe la pilla en otra postura; las anteriores se quedan flotando
def A(i):
    b=i/30/BT; L,pap,foco=base(i); g=gan(i,b,.75)
    if 32<=b<35.95: m,d=cap('tulipan',av(i,32,36,20,30,1),i,1.,0,0,.4); return encima(L,m,(.05+.86*d)*g*.28)
    if 36<=b<38.2: m,d=cap('tulipan',av(i,36,38.2,30,72,1),i,1.05,0,0,1.6); L=encima(L,m,(.08+.86*d)*g*1.05*entra(i,b,30,38.2,0,.8,3))
    v=[k for k in FU if k[0]<=i and (k[0]/30/BT>=36.9 if b>=36 else True)][-5:]
    if b>=36.9 or b<32:
        for n,(q,a,s,sem) in enumerate(v):
            ed=i-q; ult=n==len(v)-1; f=1. if ult else float(np.exp(-ed/11))*.62
            if f<.05: continue
            r=rg(sem,5); u=r.random(); bq=q/30/BT; ox,esc,esp=r.uniform(-.24,.24),r.choice([.72,.95,1.12,1.45]),r.random()<.45; x=r.uniform(0,1); cosa='ella' if u<.56 else ('libelula' if u<.66 and bq>38 else 'mano' if u<.79 else 'brote')
            ii=i if ult else min(q+3,i); mueve=min(ed,16)*.9
            if cosa=='ella': cl,N=(('baileA_mov',100) if r.random()<.3 else ('baileB_mov',160)); m,d=cap(cl,min(x*N*.85+mueve,N),ii,esc,ox,0,1.6,True,esp,0.,.16 if esc<1.3 else .05); l=cuerpo(m,d)*.98
            elif cosa=='libelula': m,d=cap('libelula_s',(ed*1.3)%15,ii,.46,ox*1.3,r.uniform(-.3,-.05),2.5,False,esp,r.uniform(-30,30)); l=np.clip(d*(.35+1.0*np.exp(-ed/5)),0,1.1)
            elif cosa=='mano': m,d=cap('mano',(x*14 if r.random()<.4 else 84+x*30)+mueve*.4,ii,esc*.95,ox*.6,.05,1.2,False,esp); m,l=mate(m,d); l=l*.86
            else: m,d=cap('brote',20+x*30+mueve*.6,ii,esc,ox*.7,r.uniform(-.1,.1),1.2,False,esp,r.uniform(0,90),.14); l=.08+.86*d
            L=np.maximum(L,l*m*g*f) if not ult else encima(L,m,l*g)
    if b>54.6: L=L*float(1-ss(55.2,55.95,b))
    return L
# ---------- B: las plantas crecen dentro de ella y al final se le salen
def B(i):
    b=i/30/BT; L,pap,foco=base(i); g=gan(i,b); calla=32<=b<35.95
    if b<32: cl,x='baileA_mov',av(i,24,33,0,100)
    elif b<47: cl,x='baileB_mov',av(i,32,47,0,160)
    else: cl,x='baileB_mov',av(i,47,56,150,40)
    m,d=cap(cl,x,i,1.14,0,0,1.2,True); m3,_=cap(cl,x,max(i-4,0),1.14,0,0,1.2,True); m=np.maximum(m,m3*.4); lc=cuerpo(m,d); fil=np.where(m.sum(1)>4)[0]; NU=(fil[0]/H if len(fil) else .4)+.20
    if b<32: pm,pd=cap('brote',av(i,25,32,6,66,1),i,1.15,-.02,.24,.7); den=curva(b,(25,0),(27,1)); fue=0.
    elif b<44: pm,pd=cap('tulipan',av(i,32,36,16,26,1) if b<36 else av(i,36,43,26,72,1),i,1.0,.02,.05,.6); den=1.; fue=curva(b,(36.8,0),(38.6,1.),(42.6,1),(43.8,0))
    elif b<50: pm,pd=cap('diente',0,i,.95,-.02,.10,.8); den=1.; fue=curva(b,(47,0),(48.4,.8),(49.6,0))
    else: pm,pd=cap('brote',av(i,49.5,55,20,71,1),i,1.25,0,.20,.8); den=1.; fue=curva(b,(51,0),(53,1),(54.5,.9))
    lp=(.03+1.02*pd)*pm; k=[h for h in K if h[0]<=i]; k=k[-1][3] if k else 1; piel=.20 if rg(k,9).random()<.72 else .85     # a ratos se le ve la piel de luz, a ratos solo el jardin
    nuca=ss(.0,1.,np.clip((yy-NU)/.11,0,1)); den=den*nuca; piel=piel*nuca+(1-nuca)*.80     # la cabeza siempre es luz: nunca una cara
    if calla: piel=piel*.45; lp=lp*.42
    if b<25.5: piel=.95
    fuera=1-.0*nuca
    dentro=np.maximum(lc*piel*(1-.55*pm*den),lp*den*1.05); borde=np.clip(m-peq(m,16),0,1)*.55*(1 if not calla else .5)
    L=L*(1-m)+m*np.maximum(dentro,borde*lc)*g+.012*m; L=np.maximum(L,lp*(1-m)*fue*g*.92)
    e=entra(i,b,24,60,1.4,0,2); L=L*e+.03*(1-e)
    return L*float(1-ss(55.1,55.95,b))
# ---------- C: todo nace en la palma de una mano
def C(i):
    b=i/30/BT; L,pap,foco=base(i); g=gan(i,b); calla=32<=b<35.95
    if b<27: hx=av(i,24,27,0,20)
    else: hx=av(i,27,56,80,118)
    mh,dh=cap('mano',hx,i,1.12,.03,.17,.7); mh,dh=mate(mh,dh); ph=entra(i,b,24,60,1.,0,4)*(1 if b<25.8 or b>27.2 else entra(i,b,26.9,60,.9,0,5) if b>=26.9 else .15)
    lh=dh*(.34 if calla else curva(b,(43,.88),(44.6,.50),(60,.50))); L=encima(L,mh*ph,lh*g*(.82+.18*LZ[i]))
    def obj(cl,x,e,ox,oy,p,l=None,q=1.,suelo=False,giro=0,corta=False,red=None):
        nonlocal L
        if p<=0: return
        m,d=cap(cl,x,i,e,ox,oy,q,False,False,giro); m2,d2=cap(cl,x,max(i-3,0),e,ox,oy,q,False,False,giro)
        if corta: c=1-ss(.47,.61,yy-(P[i][1]*.022*q)); m=m*c; m2=m2*c
        if red: r=np.exp(-(np.clip(np.hypot((xx-red[0])*.8,yy-red[1])/red[2],0,9))**6); m=m*r; m2=m2*r
        f=l or (lambda m,d:.06+.9*d); a=f(m,d); L=L*(1-.6*peq(m,20)*p); L=encima(L,m*p,a*g); L=np.maximum(L,f(m2,d2)*m2*g*.38*p)
    if b<32.2: obj('brote',av(i,27.6,32,3,40,1),.62,.03,-.06,entra(i,b,27.6,32.2,.9,.8,6),red=(.53,.44,.20))
    if calla: obj('luna_s',av(i,32,36,2,14,1),.24,.20,-.26,entra(i,b,32.2,36.2,.8,0,7)*.9,lambda m,d:d*Y.tenue('sol',i)*.95,.5)
    if 35.95<=b<40.4: obj('tulipan',av(i,36,40,28,72,1),.62,.04,-.10,entra(i,b,35.95,40.4,0,.9,8),q=1.0,red=(.47,.47,.215))
    if 39.8<=b<44.2: obj('libelula_s',(i*.75)%15,.36,.16+.12*P[i][0],-.27+.06*P[i][1],entra(i,b,39.8,44.2,.8,.8,9),lambda m,d:np.clip(d*Y.tenue('libelula',i),0,1.1),3.,giro=12*P[i][3])
    if 48.6<=b<55.9: obj('luna_s',av(i,48.6,55.5,20,104,1),.32,.24,-.29,entra(i,b,48.6,60,1.2,0,11)*.9,lambda m,d:d*Y.tenue('sol2',i)*.75,.5)
    if 43.6<=b: obj('baileB_mov',av(i,43.6,50,0,160) if b<50 else av(i,50,56,160,30),.80,.02,-.10,entra(i,b,43.6,55.9,1.,0,10),lambda m,d:cuerpo(m,d)*1.05,1.8,corta=True)
    return L*float(1-ss(55.1,55.95,b))
FN=dict(A=A,B=B,C=C)
def luz(n,i):
    L=FN[n](i); L=L+.17*peq(L,36); L=np.where(L>.62,.62+.30*(1-np.exp(-(L-.62)/.30)),L); r=np.random.default_rng(int(i/2)); gr=r.normal(0,1,(H,W)).astype(np.float32); g2=np.asarray(Image.fromarray(r.normal(0,1,(H//2,W//2)).astype(np.float32)).resize((W,H),Image.BILINEAR))
    return np.clip(L+(gr*.55+g2*.6)*.030*(.45+1.5*np.sqrt(np.clip(L,0,1))),0,1)
def tramo(a):
    n,i0,i1=a; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','gray','-s','%dx%d'%(W,H),'-r','30','-i','-','-c:v','libx264','-threads','2','-preset','veryfast','-crf','8','-pix_fmt','gray','ver/p%s_%04d.mp4'%(n,i0)],stdin=subprocess.PIPE)
    for i in range(i0,i1): p.stdin.write((luz(n,i)*255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
def mini(a): return np.asarray(Image.fromarray(color(luz(*a),'portada')).resize((180,225)))
if __name__=='__main__':
    from multiprocessing import Pool
    N=list(sys.argv[2]) if len(sys.argv)>2 else list('ABC')
    with Pool(7) as p:
        if sys.argv[1]=='mira':
            I=[int(I0+(k+.5)*450/24) for k in range(24)]; q=p.map(mini,[(n,i) for n in N for i in I],1); Image.fromarray(np.vstack([np.hstack(q[k:k+12]) for k in range(0,len(q),12)])).save('ver/pmira.png')
        else:
            T=[(n,k,k+45) for n in N for k in range(I0,I1,45)]; p.map(tramo,T,1)
            for n in N: open('ver/lp%s.txt'%n,'w').write(''.join("file 'p%s_%04d.mp4'\n"%(n,k) for _,k,_ in T if _==k or True and _!=None and n==_ or False) if False else ''.join("file 'p%s_%04d.mp4'\n"%(n,k) for k in range(I0,I1,45)))
