# RAIZ · DESENCAJADO largo: respira con casi nada y explota con cabeza. Color por profundidad, blancos que dejan rastro, libelula al fondo.
import sys,subprocess,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
import luz as V, protos as Q
from luz import W,H,ss,curva,cielo,tinta,xx,yy
K,LZ,AV,P=Q.K,Q.LZ,Q.AV,Q.P; BT=.46875; N=900; w,h=W//2,H//2; X2,Y2=xx[::2,::2],yy[::2,::2]
rg=lambda *a:np.random.default_rng([int(abs(x)) for x in a])
# ---- color: la gama de la portada, abierta en tonos. Lejos = azul hondo; cerca = plata y blanco
R_=[0,.18,.38,.62,.82,1.]
LEJ=np.array([(4,10,13),(15,27,33),(35,51,59),(68,88,97),(118,137,144),(180,196,200)],np.float32)/255
MED=np.array([(4,10,15),(24,37,44),(56,74,83),(107,126,134),(168,184,190),(224,232,234)],np.float32)/255
CER=np.array([(6,11,14),(32,43,50),(72,86,94),(136,149,155),(203,208,206),(250,247,238)],np.float32)/255
def rampa(L,T): L=np.clip(L,0,1); return np.stack([np.interp(L,R_,T[:,k]) for k in range(3)],-1).astype(np.float32)
def tono(l,z,ir):              # z: 0 lejos, 1 cerca; ir: deriva lenta de tono dentro del propio cuerpo
    q=np.clip(z+ir,0,1)[...,None]; a,b,c=rampa(l,LEJ),rampa(l,MED),rampa(l,CER); return np.where(q<.5,a+(b-a)*q*2,b+(c-b)*(q-.5)*2)
def sube(a): return np.stack([np.asarray(Image.fromarray(a[...,k]).resize((W,H),Image.BICUBIC)) for k in range(a.shape[-1])],-1) if a.ndim==3 else np.asarray(Image.fromarray(a).resize((W,H),Image.BICUBIC))
def deriva(t): return .30*np.sin(3.1*X2+2.3*Y2+t*.55+1.7*np.sin(2.2*Y2-t*.37))+.16*np.sin(6.3*Y2-2.7*X2-t*.8)
# ---- cuanto hay en pantalla
def lleno(b): return curva(b,(0,5),(1.9,5),(2.5,1),(8.6,1),(9.2,3),(12,3),(12.8,1),(19,1),(19.6,4),(23.4,4),(24.4,1),(35.9,1),(36,7),(43,7),(44.2,1),(47.4,1),(48.5,3),(51.8,4),(52,8),(57.6,8),(59.4,1),(64,1))
def hueco(b): n=lleno(b); return 2.3 if n<1.6 else (.70 if n<4.5 else .42)
def sucesos():
    o=[(0,.9,54711,0),(7,.8,1207,1),(12,.8,88123,2),(21,.8,5402,3),(28,.9,777,4),(38,.7,54711,5)]; u=2.7
    for i,a,s,sem in K:
        b=i/30/BT
        if a<.30 or 31.4<b<35.95 or b>58.6: continue
        if b-u>=hueco(b): o.append((i,a,sem,len(o))); u=b
    return o
SU=sucesos()
GUION=[(0,2.4,['brote','ella','mano','brote','ella']),(2.4,8.6,['ella']),(8.6,12.6,['ella','mano','ella']),(12.6,19,['mano','ella']),(19,24.2,['ella','brote','ella','mano']),(24.2,31.4,['ella']),(36,44.1,['ella','brote','mano','ella','brote']),(44.1,47.5,['ella']),(47.5,52,['brote','ella','mano']),(52,58.6,['brote','flor','ella','brote','mano','brote'])]
def golpe(b,c,t): return float(np.exp(-(b-c)/t)) if b>=c else 0.
def pieza(cl,x,i,e,ox,oy,q,suelo=False,esp=False,giro=0.,filo=0.):
    M,D=V.clip(cl); L=len(M); x=min(max(x,0),max(L-1.001,0)); k=int(x); f=float(ss(.15,.85,x-k)) if L>1 else 0
    m=M[k].astype(np.float32)*(1-f)+(M[k+1]*f if L>1 else 0); d=D[k].astype(np.float32)*(1-f)+(D[k+1]*f if L>1 else 0)
    if cl=='brote_s' and e<1.3:      # desvanecido redondo: nunca un corte recto
        yy_,xx_=np.mgrid[0:m.shape[0],0:m.shape[1]]; m=m*(1-ss(.62,.98,np.hypot(xx_-m.shape[1]/2,yy_-m.shape[0]/2)/(m.shape[1]/2))).astype(np.float32); filo=0
    if filo: r=np.arange(432)/431.; m=m*(ss(0,filo,r)*ss(0,filo,1-r))[None].astype(np.float32)
    if esp: m,d=m[:,::-1],d[:,::-1]
    p=P[i]; e=e*(1+.035*q*p[2]); an=np.radians(2.2*q*p[3]+giro); tx=(ox+.028*q*p[0])*w; ty=(oy+.022*q*p[1])*h; c,s=np.cos(an)/e,np.sin(an)/e; cx,cy,ch=w/2+tx,h/2+ty,270
    if suelo: cy,ch=h+max(ty,0)*.5+7,540
    T=(c,s,216-c*cx-s*cy,-s,c,ch+s*cx-c*cy); return [np.asarray(Image.fromarray(np.ascontiguousarray(a)).transform((w,h),Image.AFFINE,T,Image.BICUBIC))/255 for a in (m,d)]
def cuerpo(m,d): b=G(m,22); return (.60+.42*d)*(.26+1.12*np.clip(1-b,0,1)*(.75+.5*(X2-.2)))
def pon(C,m,l,z,ir,op=1.,desen=0.,suma=0.):
    if desen>0: a=G(m*l,desen); m=G(m,desen); l=a/np.maximum(m,.04)
    m=np.clip(m,0,1)*op; c=tono(np.clip(l,0,1),z,ir); m=m[...,None]; return np.maximum(C*(1-.72*m*(1-suma)),c*m+C*(1-m)*(1-suma)+C*suma*(1-c*m))
def libelula(C,i,ir):              # siempre al fondo: viene, cruza, se aleja y se pierde
    t=i/30; f=lambda t:(.46*np.sin(.62*t+.4)+.16*np.sin(1.73*t+1.1),-.20+.17*np.sin(.91*t+2.)+.07*np.sin(2.6*t),.12+.13*(.5+.5*np.sin(.47*t-1.2)))
    b=t/BT; ve=.5+.5*np.sin(.78*t+.9); ve=float(ss(.12,.6,ve))*(1.25 if 31.5<b<36 else 1.); 
    if ve<.02: return C
    lu=.30+.45*max([a*np.exp(-(i-q)/5) for q,a,s,sem in K if q<=i<q+20 and rg(sem,8).random()<.35] or [0])
    mm=0;ll=0
    for k in range(4):
        x,y,e=f(t-k*.028); x2,_,_=f(t-k*.028+.05); g=np.clip((x2-x)*420,-38,38); m,d=pieza('libelula_s',((i-k*.8)*1.35)%15,i,e*1.25,x,y,.5,giro=g); u=[1,.55,.32,.18][k]; mm=np.maximum(mm,m*u); ll=np.maximum(ll,d*m*u)
    dl=1.3+1.5*(1-(e-.12)/.13); a=G(ll,dl); mm=G(mm,dl); return np.maximum(C,tono(np.clip(a/np.maximum(mm,.05)*lu*1.3,0,1),.12,ir*.6)*(np.clip(mm*1.3,0,1)*ve)[...,None])
def suceso(C,s,i,b,ir,g,k,vivos,se=1.):
    q,a,sem,num=s; bq=q/30/BT; ed=i-q; n=lleno(bq); den=n>=4.5; r=rg(sem,21); cosas=next(c for x,y,c in GUION if x<=bq<y); cosa=cosas[num%len(cosas)]
    ult=k==0; fu=1. if ult else float(np.exp(-ed/(9 if n<2 else 13 if not den else 22)))*(.75 if den else .6)
    fu*=se
    if fu<.05: return C
    ph=num*2.39996; ra=.12+.24*((num*.618)%1); ox,oy=(ra*np.cos(ph)*1.15,ra*np.sin(ph)*.95) if den else (r.uniform(-.20,.20),r.uniform(-.08,.06))
    z=(.92 if ult else [.15,.55,.85][num%3]) if den else (.95 if ult else .35); de=0 if ult or not den else [4.5,1.8,0.][num%3]; mv=min(ed,26)*(.9 if den else .75); x=r.uniform(0,1); ii=i if ult else min(q+4,i)
    e=r.choice([.62,.9,1.15]) if n<2 else r.choice([.8,1.0,1.25]); na=(1-np.exp(-ed/2.5))**.6 if den else 1.; e=e*(.86+.14*na)*(1+.0035*ed*den)
    if cosa=='ella':
        cl,NN=('baileA_mov',100) if r.random()<.3 else ('baileB_mov',160); vm=.62 if n<2 else .9; m,d=pieza(cl,min(x*NN*.62+ed*vm,NN),ii,e,ox if not(den and ult) else ox*.4,0,1.6,True,r.random()<.45,0.,.16 if e<1.1 else .06); l=cuerpo(m,d)
    elif cosa=='mano': m,d=pieza('mano_s',(x*12 if r.random()<.4 else 80+x*30)+mv*.4,ii,e*.9,ox,oy+.03,1.2,False,r.random()<.5); l=d*1.15; de+=1.2
    elif cosa=='flor': m,d=pieza('tulipan',30+x*24+mv*.7,ii,e*.62,ox,oy,1.2,False,r.random()<.5,r.uniform(-14,14),.2); rr=np.exp(-(np.hypot((X2-.5-ox)*.8,Y2-.56-oy)/(.30*e*.8))**6); m=m*rr; l=.05+.92*d
    elif cosa=='gente': m,d=pieza('puntos_s',0,ii,.75,0,.06,1.); l=d*1.5; z=.3
    else: m,d=pieza('brote_s',16+x*26+mv*.9,ii,e*.8,ox,oy,1.2,False,r.random()<.5,r.uniform(0,90)+ed*.25,.22); l=.07+.9*d
    return pon(C,m,l*g*(1. if ult else .9),z,ir,fu*(1 if ult or cosa!='ella' or not den else .5),de,(0. if cosa=='ella' and ult else .35 if ult and b<52 else .8) if den else 0.)
def que(s): bq=s[0]/30/BT; c=next(c for x,y,c in GUION if x<=bq<y); return c[s[3]%len(c)]
def retira(i):                       # 0: el tulipan manda; 1: manda ella
    o=0.
    for k in range(7): v=[s for s in SU if s[0]<=i-k and s[0]>=505]; o+=(1. if v and que(v[-1])=='ella' else 0.)/7
    return o
def fijo(C,i,b,ir,g):                # lo que sostiene cada tramo: una sola cosa que no se va
    if b<3.4:
        f=float(1-ss(1.8,3.3,b)); m,d=pieza('brote_s',58+2*b,i,1.4+.06*b,0,-.04,1.2,giro=8*b,filo=.12); C=pon(C,m,(.06+.8*d)*.75,.06,ir,f,5.)
        m,d=pieza('tulipan',56+5*b,i,1.12+.03*b,0,.02,1.2); C=pon(C,m,(.05+.95*d)*.62,.45,ir,f*.85,.8)
    if 12.4<=b<19.8: m,d=pieza('brote_s',Q.av(i,12.4,19.8,3,58,True),i,.72+.02*(b-12),.10,-.10,.9,giro=6*(b-12),filo=.2); C=pon(C,m,(.07+.9*d)*g,.45,ir,float(ss(12.4,13.6,b)*(1-ss(19,19.8,b))),1.2)
    if 24.2<=b<32.2: m,d=pieza('tulipan',Q.av(i,24.2,36,0,24,True),i,.80,.10,.10,.5); C=pon(C,m*np.exp(-(np.hypot((X2-.62)*.8,Y2-.66)/.36)**6),(.05+.8*d)*g*.62,.22,ir,float(ss(24.2,26.5,b)),1.6)
    if 32.2<=b<35.95: m,d=pieza('tulipan',Q.av(i,24.2,36,0,24,True),i,.80,.10,.10,.5); C=pon(C,m*np.exp(-(np.hypot((X2-.62)*.8,Y2-.66)/.36)**6),(.05+.8*d)*(.15+.10*LZ[i]),.18,ir,1.,1.6)
    if 35.95<=b<44.4:
        m,d=pieza('brote_s',Q.av(i,36,44.4,30,71,True),i,1.35+.05*(b-36),0,-.02,1.4,giro=5*(b-36),filo=.12); C=pon(C,m,(.06+.8*d)*g*.62,.06,ir,float(1-ss(42.6,44.3,b)),5.)
        m,d=pieza('tulipan',Q.av(i,36,41,26,72,True),i,1.05+.25*(1-np.exp(-(b-36)*1.6)),.0,.02,1.3); at=retira(i); C=pon(C,m,(.05+.95*d)*min(g,.86)*(.90-.62*at),.62-.42*at,ir,float(1-ss(41.6,43.4,b)),3.2*at)
    if 45.6<=b<48.4: m,d=pieza('puntos_s',0,i,.42+.012*(b-44),.12,-.13,1.); C=pon(C,m,d*(.45+.75*max(LZ[i],0)),.22,ir,float(ss(45.6,46.3,b)*(1-ss(47.4,48.4,b))),.9)
    if 51.95<=b<59.4:
        f=float(1-ss(57.4,59.2,b)); m,d=pieza('brote_s',Q.av(i,52,59.4,24,71,True),i,1.5+.05*(b-52),0,-.04,1.4,giro=-7*(b-52),filo=.12); C=pon(C,m,(.06+.8*d)*g*.68,.05,ir,f,5.5)
        m,d=pieza('diente',0,i,1.05+.03*(b-52),0,-.18,1.6,giro=14*(b-52)); C=pon(C,m,d*g*.8,.35,ir,f*.8,1.3)
        m,d=pieza('baileB_mov',Q.av(i,52,59.4,0,150),i,1.08,0,0,1.5,True,filo=.05); C=pon(C,m,cuerpo(m,d)*1.18*min(g,1.05),.86,ir,float(ss(51.95,52.2,b)*(1-ss(57.6,58.4,b))))
    if b>=58: 
        m,d=pieza('luna_s',Q.av(i,58,64,30,104,True),i,.34,.24,-.24,.6); C=pon(C,m,d*(.45+.45*max(LZ[i],0)),.30,ir,float(ss(58.4,60,b)),.8)
        m,d=pieza('baileB_mov',Q.av(i,58,64,40,150),i,.80,-.10,0,1.2,True,filo=.16); C=pon(C,m,cuerpo(m,d)*g*.9,.8,ir,float(ss(58,59.2,b)))
    return C
def cuadro(i):                       # devuelve color a media resolucion + nitido
    b=i/30/BT; t=i/30; ir=deriva(t); calla=31.6<=b<35.95; n=lleno(b); g=float(np.clip((.78 if n<4.5 else .92)+(.62 if n<4.5 else .42)*LZ[i],.16 if n<4.5 else .5,1.3)) if not calla else .5
    dx,dy=int(40+18*P[i][0]),int(50+18*P[i][1]); pap=cielo[dy:dy+H,dx:dx+W][::2,::2]; tin=tinta[dy:dy+H,dx:dx+W][::2,::2]
    foco=np.exp(-(((X2-.5-.16*np.sin(t*.5))/.55)**2+((Y2-.48-.12*np.cos(t*.37))/.60)**2)); ex=.6*golpe(b,0,.9)+golpe(b,36,1.6)+golpe(b,52,1.6)
    niebla=.045+.050*foco*pap+.05*np.clip(ir+.2,0,1)*foco+(.014*n+.10*ex)*foco*pap+.03*tin*foco; C=tono(niebla,.10,ir*.5)
    C=libelula(C,i,ir); fij=b>=58 or 12.4<=b<19.8 or 24.2<=b<36
    if not fij or b>=58 or True: C=fijo(C,i,b,ir,g)
    v=[s for s in SU if s[0]<=i][::-1][:max(int(round(n)),2)]
    if b>=36: v=[s for s in v if s[0]/30/BT>=35.9]
    for k,s in reversed(list(enumerate(v))): C=suceso(C,s,i,b,ir,g,k,len(v),float(1-ss(31.6,32.6,b)) if calla else (float(1-ss(57.6,59,b)) if b>57.6 else 1.))
    return C,ex,n
def corre(a,b0):                     # rastro: los blancos se quedan, se difuminan y se van moviendo
    i0,i1=a; S=np.zeros((h//2,w//2,3),np.float32)
    for i in range(max(i0-b0,0),i1):
        C,ex,n=cuadro(i); L=C@np.array([.3,.59,.11],np.float32); hl=ss(.42,.86,L)[...,None]*C; p=P[i]; pv=P[max(i-1,0)]; vx,vy=(p[0]-pv[0])*26+.9*np.sin(i*.05),(p[1]-pv[1])*22-1.0; zo=1.012+.05*ex
        T=(1/zo,0,w/4-(w/4+vx)/zo,0,1/zo,h/4-(h/4+vy)/zo); S=np.stack([G(np.asarray(Image.fromarray(S[...,k]).transform((w//2,h//2),Image.AFFINE,T,Image.BILINEAR)),.9) for k in range(3)],-1)*.895
        q=np.stack([np.asarray(Image.fromarray(hl[...,k]).resize((w//2,h//2),Image.BILINEAR)) for k in range(3)],-1); S=np.maximum(S,q*.95)
        if i<i0: continue
        su=np.stack([G(S[...,k],3.2) for k in range(3)],-1); an=np.stack([G(S[...,k],15) for k in range(3)],-1)
        Z=1+.10*ex; F=sube(C)
        au=sube(su*np.array([.47,.52,.55],np.float32)+an*np.array([.50,.58,.62],np.float32)*(1+.45*ex)); F=1-(1-np.clip(F,0,1))*(1-np.clip(au*.80,0,.92))
        if Z>1.002: F=np.stack([np.asarray(Image.fromarray(F[...,k].astype(np.float32)).transform((W,H),Image.AFFINE,(1/Z,0,W/2*(1-1/Z),0,1/Z,H/2*(1-1/Z)),Image.BICUBIC)) for k in range(3)],-1)
        l=F.max(-1,keepdims=True); s=np.where(l>.80,(.80+.18*(1-np.exp(-(l-.80)/.18)))/np.maximum(l,1e-3),1); F=F*s
        r=np.random.default_rng(int(i/2)); gr=r.normal(0,1,(H,W)).astype(np.float32); g2=np.asarray(Image.fromarray(r.normal(0,1,(H//2,W//2)).astype(np.float32)).resize((W,H),Image.BILINEAR)); F=F+((gr*.5+g2*.55)*.024*(.4+1.4*np.sqrt(np.clip(l[...,0],0,1))))[...,None]*np.array([.92,1,1.06],np.float32)
        b=i/30/BT; F=F*float(1-ss(62.9,63.95,b))*float(ss(-.35,.12,b)); yield i,(np.clip(F,0,1)*255).astype(np.uint8)
def tramo(a):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%(W,H),'-r','30','-i','-','-c:v','libx264','-threads','2','-preset','veryfast','-crf','8','-pix_fmt','yuv444p','ver/e_%04d.mp4'%a[0]],stdin=subprocess.PIPE)
    for _,f in corre(a,22): p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
def mini(i): f=[x for _,x in corre((i,i+1),7)][0]; return np.asarray(Image.fromarray(f).resize((225,281),Image.LANCZOS))
if __name__=='__main__':
    from multiprocessing import Pool
    if sys.argv[1]=='mira':
        I=[int(float(x)*BT*30) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else [int((k+.5)*900/40) for k in range(40)]
        with Pool(4) as p: L=p.map(mini,I,1)
        L+=[L[0]*0]*(-len(L)%8); Image.fromarray(np.vstack([np.hstack(L[k:k+8]) for k in range(0,len(L),8)])).save('ver/emira.png')
    else:
        T=[(k,k+60) for k in range(0,900,60)]; S=[int(x) for x in sys.argv[2:]] or [k for k,_ in T]
        with Pool(4) as p: p.map(tramo,[t for t in T if t[0] in S],1)
        open('ver/le.txt','w').write(''.join("file 'e_%04d.mp4'\n"%k for k,_ in T))
