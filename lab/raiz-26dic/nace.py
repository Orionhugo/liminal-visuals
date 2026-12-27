# RAIZ · NACE: una sola escena seguida. Cada cosa provoca la siguiente; una sola figura; lo de delante tapa lo de detras.
import sys,numpy as np
from scipy.ndimage import binary_fill_holes
import explota as X
from explota import V,Q,G,ss,curva,tono,pieza,cuerpo,deriva,golpe,w,h,X2,Y2,LZ,P,BT,cielo,tinta,W,H
def tr(i,*seg):                      # recorrido continuo, empujado por el groove: (compas, valor) ...
    b=i/30/BT
    if b<=seg[0][0]: return seg[0][1]
    for (a,x),(c,y) in zip(seg,seg[1:]):
        if a<=b<c: return Q.av(i,a,c,x,y,True)
    return seg[-1][1]
def sua(b,*k): return float(curva(b,*k))
def pon(C,m,l,z,ir,op=1.,des=0.,sombra=0.):   # opaco de verdad, con una sombra suave que separa
    if op<=.004: return C
    if des>0: a=G(m*l,des); m=G(m,des); l=a/np.maximum(m,.04)
    m=np.clip(m*1.05,0,1)*op
    if sombra: C=C*(1-sombra*op*np.clip(G(m,16)*1.3,0,1))[...,None]
    return C*(1-m[...,None])+tono(np.clip(l,0,1),z,ir)*m[...,None]
def libe(C,i,b,ir):
    T=[((1.2,8.4),[(1.2,.62,-.34,.13),(4,.16,-.30,.15),(6.2,-.22,-.36,.12),(8.4,-.62,-.24,.10)]),
       ((29.8,40),[(29.8,.60,-.36,.12),(32.2,.26,-.27,.17),(33.8,.02,-.12,.20),(35.2,-.09,.005,.21),(36.1,-.09,.01,.21),(37.4,-.26,-.26,.17),(40,-.64,-.46,.11)]),
       ((44.6,52),[(44.6,-.62,-.20,.10),(47,-.24,-.34,.13),(49.4,.20,-.28,.12),(52,.62,-.38,.09)])]
    for (a,z),k in T:
        if a<=b<z:
            f=lambda b:[sua(b,*[(q[0],q[n]) for q in k]) for n in (1,2,3)]
            t=i/30; mm=0; ll=0
            for j in range(3):
                x,y,e=f(b-j*.07); x2,_,_=f(b-j*.07+.12); x+=.012*np.sin(t*5.1-j*.2); y+=.016*np.sin(t*3.7+1-j*.2)
                m,d=pieza('libelula_s',((i-j)*1.35)%15,i,e*1.25,x,y,.3,giro=float(np.clip((x2-x)*300,-35,35))); u=[1,.5,.25][j]; mm=np.maximum(mm,m*u); ll=np.maximum(ll,d*m*u)
            mm=G(mm,1.2); ll=G(ll,1.2); lu=.55+.35*max(LZ[i],0)+(.25 if 33<b<37 else 0)
            return np.maximum(C,tono(np.clip(ll/np.maximum(mm,.05)*lu,0,1),.2,ir*.5)*np.clip(mm*1.2,0,1)[...,None])
    return C
# ---- el recorrido de cada cosa, en compases
HOMBRE=[(16.4,8),(20,40),(24,62),(28,74),(32.4,96),(37.6,20),(41,54),(44,68),(48,92),(51.6,112),(54,60),(58,46),(62,80)]
def cuadro(i):
    b=i/30/BT; t=i/30; ir=deriva(t); lz=float(LZ[i]); calla=31.6<=b<35.95
    g=.46+.10*lz if calla else float(np.clip(.80+.50*lz,.34,1.25)); ex=.9*golpe(b,36,1.7)+.8*golpe(b,52,1.7)
    vivo=sua(b,(0,.2),(8,.35),(20,.8),(26,.4),(31,.1),(35.9,.0),(36.1,1),(43,.8),(46,.3),(51.9,.4),(52.1,1),(58,.7),(62,.15))
    dx,dy=int(40+18*P[i][0]),int(50+18*P[i][1]); pap=cielo[dy:dy+H,dx:dx+W][::2,::2]; tin=tinta[dy:dy+H,dx:dx+W][::2,::2]
    foco=np.exp(-(((X2-.5)/.55)**2+((Y2-.45)/.60)**2)); C=tono(.04+.05*foco*pap+.03*tin*foco+(.09*vivo+.10*ex)*foco*pap,.10,ir*.5)
    # LUNA + HOJAS QUE ABRE SU LUZ (final)
    if b>=50:
        ab=tr(i,(51.9,14),(54.5,46),(57.6,62),(61.8,3),(64,0)); f=float(ss(51.9,52.3,b)); e=sua(b,(52,1.36),(57.6,1.52),(61.8,.62),(64,.60))
        if b<59.6: m,d=pieza('brote_s',ab,i,e,.0,-.155,.4,giro=-3*(b-52)); C=pon(C,m,(.06+.85*d)*g*.72,.18,ir,f*float(1-ss(57.9,59.5,b)),2.2)
        lx=tr(i,(50,36),(52,50),(57.6,60),(63,104)); m,d=pieza('luna_s',lx,i,sua(b,(50,.40),(52,.50),(57.6,.54),(62,.62)),0,sua(b,(50,.16),(52,-.19),(58,-.19),(64,-.10)),.4)
        C=pon(C,m,d*(.60+.40*max(lz,0)),.62,ir,float(ss(50,51.4,b)),.8)
        if b>=57.9: m,d=pieza('brote_s',ab,i,e,sua(b,(57.9,0),(61.8,.028),(64,.028)),sua(b,(57.9,-.155),(61.8,-.14),(64,-.14)),.4,giro=-3*(b-52)); C=pon(C,m,(.10+.88*d)*(.55+.4*max(lz,0)),.75,ir,float(ss(57.9,59.2,b)),.6)
    # BROTE: semilla -> en la mano -> detras de el
    if b<32.2:
        ab=tr(i,(.0,1),(2.2,13),(8,25),(15.6,31),(17,34),(20,48),(24,62),(31.4,4)); e=sua(b,(0,1.),(8,1.08),(15.6,.92),(17.4,1.),(22,1.42),(24.6,1.46),(31.4,.7)); oy=sua(b,(0,.03),(8,.02),(12,-.10),(16,-.13),(22,-.07),(31,-.06)); pr=float(ss(16.5,20,b))
        m,d=pieza('brote_s',ab,i,e,-.02,oy,.9*(1-.4*pr),giro=5*(b-4)*.6); C=pon(C,m,(.07+.92*d)*g*(1-.22*pr),.85-.5*pr,ir,float(1-ss(30,32,b)),1.4*pr)
    C=libe(C,i,b,ir)
    # HOJAS GRANDES detras de la flor (misma planta que se abre)
    if 35.95<=b<46: m,d=pieza('brote_s',tr(i,(36,26),(40,48),(43,54),(46,38)),i,1.5+.03*(b-36),-.02,-.12,1.,giro=3*(b-36)); C=pon(C,m,(.06+.8*d)*g*.80,.12,ir,float(1-ss(43,45.6,b)),4.)
    # GENTE al fondo, mirando lo mismo que el
    if 44<=b<54.8: m,d=pieza('puntos_s',0,i,.98,.02,.12,.5); C=pon(C,m,d*(.42+.40*max(lz,0))*(1+.5*float(ss(51,52.3,b))),.30,ir,float(ss(44.4,47.4,b)*(1-ss(52.6,54.8,b))),1.1)
    # EL: una sola persona, un solo movimiento
    if 16.4<=b<32.4 or 37.4<=b<62.4:
        dos=b>=37.4; x=tr(i,*HOMBRE[5:]) if dos else tr(i,*HOMBRE[:5])
        if dos: e=sua(b,(37.4,1.1),(40.4,1.24),(43.2,1.24),(47.6,.76),(51.4,.72),(53.6,1.2),(58,1.22),(62,1.05)); oy=sua(b,(37.4,.42),(40.4,-.13),(42.6,-.13),(46,0),(58,0),(62.2,.62)); ox=sua(b,(37.4,-.02),(44,.0),(64,0)); sue=b>=45.99
        else: e=sua(b,(16.4,1.05),(20,1.24),(28,1.24),(32,1.1)); oy=sua(b,(16.4,1.05),(19.6,0),(28.4,0),(32.2,.9)); ox=sua(b,(16.4,0),(25,0),(30,-.16)); sue=True
        if dos and b<46: k=float(ss(41.6,43.8,b)); oy=oy*(1-k)+k*(.5+(9-270*e)/h); m,d=pieza('baileB_mov',x,i,e,ox,oy,1.1*(1-.6*k),False,filo=.06)
        else: m,d=pieza('baileB_mov',x,i,e,ox,oy,1.1,sue,filo=.06)
        lleno=binary_fill_holes(m>.45); m=np.maximum(m,G(lleno.astype(np.float32),1.)*lleno); l=cuerpo(m,d)
        if 37<b<46: l=l*(1+.9*(Y2-.45)*float(1-ss(43,46,b)))
        C=pon(C,m,l*(1.05 if dos else 1.)*g,.90,ir,1.,0,.55)
    # TULIPAN: capullo -> la libelula lo toca -> se abre -> el nace dentro (la flor queda delante)
    if 25<=b<47:
        ab=tr(i,(25,0),(35.9,7),(36.1,12),(37.4,40),(40,58),(43.4,72),(47,60)); e=sua(b,(25,.98),(35.9,1.06),(37.4,1.16),(43,1.24),(47,1.30)); oy=sua(b,(25,.95),(30.4,.09),(36,.07),(40,.17),(43,.19),(47,.80)); ox=sua(b,(25,.06),(36,.06),(43,.05))
        lu=sua(b,(25,.40),(31.6,.52),(35.9,.50),(36,.95),(41,.90),(44,.55),(47,.3)); m,d=pieza('tulipan',ab,i,e,ox,oy,.8); C=pon(C,m,(.06+.94*d)*lu*(.75+.35*g),.45+.2*float(ss(36,37,b)),ir,float(ss(25,25.4,b)),1.2*float(1-ss(35.9,36.2,b)),.45*float(ss(36,38,b)))
        if 31.4<b<35.95: C=libe(C,i,b,ir)
    # MANO: sube, sostiene, suelta
    if 7<=b<19:
        x=tr(i,(7,92),(11,106),(15.4,119),(19,84)); oy=sua(b,(7,.80),(10.8,.27),(15.4,.25),(19,.95)); m,d=pieza('mano_s',x,i,1.06,.10,oy,.7); C=pon(C,m,d*1.12*(.72+.35*g),.70,ir,1.,1.2)
    return C,ex,1+6*vivo
X.cuadro=cuadro
if __name__=='__main__':
    from multiprocessing import Pool
    if sys.argv[1]=='mira':
        I=[int(float(q)*BT*30) for q in sys.argv[2].split(',')] if len(sys.argv)>2 else [int((k+.5)*900/40) for k in range(40)]
        with Pool(5) as p: L=p.map(X.mini,I,1)
        L+=[L[0]*0]*(-len(L)%8); X.Image.fromarray(np.vstack([np.hstack(L[k:k+8]) for k in range(0,len(L),8)])).save('ver/nmira.png')
    else:
        T=[(k,k+60) for k in range(0,900,60)]; S=[int(q) for q in sys.argv[2:]] or [k for k,_ in T]
        with Pool(4) as p: p.map(X.tramo,[q for q in T if q[0] in S],1)
        open('ver/le.txt','w').write(''.join("file 'e_%04d.mp4'\n"%k for k,_ in T))
