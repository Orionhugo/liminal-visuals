# RAIZ v3. Ella baila y de cada gesto nace algo. La luz, el sitio y el tiempo los mueve el groove (groove.py), no el bombo.
import sys,subprocess,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
import luz as V, groove
from luz import W,H,F,BT,ss,curva,peq,cielo,tinta,xx,yy,color
Q=groove.construye(); LZ,AV,P,K=Q['luz'],Q['av'],Q['P'],Q['K']; N=900
# escena: nombre, clip, desde, hasta (golpes), tramo del clip, modo, escala, x, y, cuanto baila
E=[('sol','luna_s',0,5.2,(4,40),'luz',.50,.17,-.13,.7),
('ella1','baileA_mov',3.6,11.6,(0,100),'cuerpo',1.06,.0,.0,1.),
('mano','mano_s',11,19.6,(0,60),'luz',1.02,.03,.02,.9),
('brote','brote_s',17.6,27,(2,68),'luz',1.10,.02,-.03,.8),
('tulipan','tulipan',26,41,(0,72),'luz',1.,.0,.0,.55),
('ella2','baileB_mov',40.4,49.6,(0,160),'cuerpo',1.06,.0,.0,1.1),
('libelula','libelula_s',46.2,52,(0,60),'luz',.44,-.24,-.24,3.4),
('gente','puntos_s',51.2,59.4,(0,0),'luz',.58,.0,.10,1.1),
('ella3','baileB_mov',57.6,64,(60,150),'sombra',1.02,.0,.0,.8),
('sol2','luna_s',59,64.2,(46,104),'luz',.56,.20,-.14,.5)]
AZ={k:np.random.default_rng(900+k) for k in range(20)}
def presencia(j,i):                 # entra y sale a tirones: parpadea con los golpes reales, no funde
    _,_,a,z,*_=E[j]; b=i/F/BT
    if not a<=b<z: return 0.
    ent=1. if a==0 else min((b-a)/1.6,1); sal=min((z-b)/1.6,1) if z<64 else 1.; q=min(ent,sal)
    if q>=1: return 1.
    k=[h for h in K if h[0]<=i]; s=(k[-1][3] if k else 7)+j*7919; u=np.random.default_rng(s).random()
    return float(.10*q+(.9 if u<q*1.15 else 0.)*min(1,.35+q))
def tiempo(j,i):                    # las figuras avanzan a empujones del groove, a veces hacia atras
    _,_,a,z,(x0,x1),*_=E[j]; i0,i1=int(a*BT*F),min(int(z*BT*F),N); av=AV[i0:i1]
    if E[j][0] in('mano','brote','tulipan'): av=np.maximum(av,.05)
    if E[j][0]=='tulipan':          # callado el bombo casi no respira; al volver, se abre
        bb=np.arange(i0,i1)/F/BT; av=av*np.where((bb>=32)&(bb<35.9),.35,np.where(bb<32,.55,1.7))
    c=np.cumsum(av); c=np.maximum.accumulate(c)*.7+c*.3; c=(c-c[0])/(c.max()-c[0]); return x0+(x1-x0)*float(np.clip(c[min(max(i-i0,0),len(c)-1)],0,1))
def capa(j,i):
    n,cl,a,z,r,modo,e,ox,oy,q=E[j]; M,D=V.clip(cl); x=tiempo(j,i); L=len(M)
    if n=='libelula': x=x%(L-1)
    if n=='mano': x=x if x<22 else x+56     # del dorso salta a la palma ya abierta
    x=min(max(x,0),L-1.001) if L>1 else 0; k=int(x); f=x-k
    if L>1 and n not in('sombras','fila','gente'): f=float(ss(.15,.85,f)); m,d=(t[k].astype(np.float32)*(1-f)+t[k+1]*f for t in (M,D))
    else: m,d=M[k].astype(np.float32),D[k].astype(np.float32)
    p=P[i]; b=i/F/BT; e*=1+.035*q*p[2]
    if n=='gente': e*=1+.40*max((b-a)/(z-a),0)**1.4
    if n=='sol2': e*=1+.25*(b-a)/(z-a)
    an=np.radians(2.2*q*p[3]); tx=(ox+.028*q*p[0])*W; ty=(oy+.022*q*p[1])*H; c,s=np.cos(an)/e/2,np.sin(an)/e/2; cx,cy=W/2+tx,H/2+ty; cw,ch=432/2,540/2
    if modo in('cuerpo','sombra'): cy=H+max(ty,0)*.5+14; ch=540            # apoyada abajo: nunca se le ve el corte
    T=(c,s,cw-c*cx-s*cy,-s,c,ch+s*cx-c*cy); return tuple(np.asarray(Image.fromarray(t).transform((W,H),Image.AFFINE,T,Image.BICUBIC))/255 for t in (m,d))
TEN={'sol':(.50,.75),'sol2':(.46,.75),'gente':(.34,1.15),'libelula':(.34,1.25)}   # luz de base (poca) y destello
def tenue(n,i):                     # apenas estan; de pronto un golpe suelto las enciende y se van
    o=0.
    for q,a,s,sem in K:
        if q<=i<q+30 and a>.34 and np.random.default_rng([sem,len(n),3]).random()<.42: o=max(o,min(a*1.25,1)*np.exp(-(i-q)/(3.+sem%5)))
    u,v=TEN[n]; return float(u+v*o)
def fig(j,i,foco):
    m,d=capa(j,i); n=E[j][0]; modo=E[j][5]
    if modo=='cuerpo' : l=(.60+.42*d)*(.30+1.05*np.clip(1-peq(m,44),0,1)*(.75+.5*(xx-.2)))*.95
    elif modo=='papel': l=d*.80
    elif n in TEN: l=np.clip(d*tenue(n,i),0,1.1)
    elif n=='mano': l=d*1.35
    else: l=.08+.86*d
    return np.clip(m,0,1),l
def flip(i):                        # de pronto se da la vuelta: ella oscura, papel claro. Solo en golpes fuertes.
    b=i/F/BT; o=0.
    for q,a,s,sem in K:
        if q<=i and s>0 and (a>.62 and np.random.default_rng(sem+5).random()<.42 or q<175 and a>.40 and np.random.default_rng(sem+5).random()<.55): du=[3,5,9,14][sem%4]; o=max(o,1. if i-q<du else max(0,1-(i-q-du)/5))
    return o if (5.6<b<11 or 42<b<49) else 0.
def recuerdo(i):                    # ella vuelve un instante, siempre en un golpe suelto, mientras nacen las cosas
    b=i/F/BT
    if not(15<b<31.5 or 36.8<b<40 or 52<b<57): return None
    for q,a,s,sem in K[::-1]:
        if q<=i:
            r=np.random.default_rng(sem+11)
            if a>.50 and r.random()<.40 and i-q<4+sem%4: return (r.integers(0,2),r.random(),i-q)
            return None
def luz(i):
    t=i/F; b=t/BT; calla=32<=b<35.95; g=float(np.clip((.62 if calla else .80)+(.38 if calla else .62)*LZ[i],.10 if not calla else .16,1.28)); dx,dy=int(40+30*P[i][0]*.6),int(50+30*P[i][1]*.6)
    pap=cielo[dy:dy+H,dx:dx+W]; tin=tinta[dy:dy+H,dx:dx+W]; foco=np.exp(-(((xx-.5-.12*P[i][0])/.62)**2+((yy-.52-.08*P[i][1])/.72)**2)); fl=flip(i)
    base=.030+.035*tin*(.5+.5*foco)+.56*fl*pap*(.42+.62*foco); L=base.copy()
    if b>=57.6: s=float(ss(59,61.5,b)*(1-ss(63.1,63.95,b))); L=L+.10*s*pap*foco
    for j,e in sorted(enumerate(E),key=lambda q:q[1][5]=='sombra'):
        p=presencia(j,i)
        if p<=0: continue
        m,l=fig(j,i,foco)
        if i>=3 and e[5]!='sombra': m2,l2=fig(j,i-3,foco); k=.42; l=np.maximum(l*m,l2*m2*k)/np.maximum(np.maximum(m,m2*k),1e-3); m=np.maximum(m,m2*k)          # estela
        if e[5]=='sombra': L=L*(1-m*min(1,p*1.2))+.020*m*p; continue
        if e[5]=='cuerpo': a=l*g*.96*(1-fl)+.022
        elif e[0]=='tulipan' and calla: a=l*g*.26
        else: a=l*g*.86
        if e[0]=='tulipan': a=a*(1.25 if 36<=b<37 else 1)
        if e[5]=='luz': L=np.maximum(L*(1-.75*m*p),a*m*p+L*(1-m*p))
        else: L=L*(1-m*p)+a*m*p
    rc=recuerdo(i)
    if rc:
        j=1 if rc[0] else 5; z=E[j]; u=int(z[2]*BT*F+8+rc[1]*(z[3]-z[2]-2)*BT*F)+rc[2]*2; m,l=fig(j,min(u,int(z[3]*BT*F)-2),foco); L=L*.30*(1-m)+m*(l*.62+.02)
    if b>63: L=L*float(1-ss(63.2,63.97,b))
    L=L+.17*peq(L,36); L=np.where(L>.62,.62+.30*(1-np.exp(-(L-.62)/.30)),L); r=np.random.default_rng(int(t*15)); gr=r.normal(0,1,(H,W)).astype(np.float32); g2=np.asarray(Image.fromarray(r.normal(0,1,(H//2,W//2)).astype(np.float32)).resize((W,H),Image.BILINEAR))
    return np.clip(L+(gr*.55+g2*.6)*.030*(.45+1.5*np.sqrt(np.clip(L,0,1))),0,1)
def tramo(a):
    i0,i1=a; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','gray','-s','%dx%d'%(W,H),'-r',str(F),'-i','-','-c:v','libx264','-threads','2','-preset','veryfast','-crf','8','-pix_fmt','gray','ver/t4_%04d.mp4'%i0],stdin=subprocess.PIPE)
    for i in range(i0,i1): p.stdin.write((luz(i)*255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
def mini(i): return np.asarray(Image.fromarray(color(luz(i),'portada')).resize((225,281)))
if __name__=='__main__':
    from multiprocessing import Pool
    if sys.argv[1]=='mira':
        o=float(sys.argv[2]) if len(sys.argv)>2 else .5; I=[int((k+o)*900/40) for k in range(40)]
        with Pool(6) as p: L=p.map(mini,I,1)
        Image.fromarray(np.vstack([np.hstack(L[k:k+8]) for k in range(0,40,8)])).save('ver/mira4.png')
    else:
        T=[(k,k+50) for k in range(0,900,50)]; S=[int(x) for x in sys.argv[2:]] or [k for k,_ in T]
        with Pool(7) as p: p.map(tramo,[q for q in T if q[0] in S],1)
        open('ver/l4.txt','w').write(''.join("file 't4_%04d.mp4'\n"%k for k,_ in T))
