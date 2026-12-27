# Inventa los fotogramas que faltan entre dos gestos: calcula hacia donde va cada punto del cuerpo y lo lleva alli (sin doble imagen).
import numpy as np
from multiprocessing import Pool
from PIL import Image
from scipy.ndimage import gaussian_filter as G, map_coordinates as mc, distance_transform_edt as edt
N=20
def ss(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def rs(a,h,w): return np.asarray(Image.fromarray(a.astype(np.float32)).resize((w,h),Image.BILINEAR))
def lleva(a,u,v): y,x=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(np.float32); return mc(a,[y+v,x+u],order=1,mode='nearest')
def lleva2(a,u,v): y=np.arange(a.shape[0],dtype=np.float32)[:,None]+v; return lleva(a,u,v)*np.exp(-np.clip(y-a.shape[0],0,None)/14)   # lo que cae fuera del cuadro se deshace
def dist(m): b=m>.5; return np.clip(edt(b)-edt(~b),-40,40)/40
def flujo(a,b):            # u,v tal que b(x+u) = a(x)
    H,W=a.shape; A=[a*1.,dist(a)]; B=[b*1.,dist(b)]; u=v=None
    for k,it,sg in ((16,120,2.2),(8,120,2.2),(4,90,2.4),(2,50,3.)):
        h,w=H//k,W//k
        if u is None: u=np.zeros((h,w),np.float32); v=u.copy()
        else: r=w/u.shape[1]; u,v=rs(u,h,w)*r,rs(v,h,w)*r
        aa=[rs(G(x,k*.6),h,w) for x in A]; bb=[rs(G(x,k*.6),h,w) for x in B]
        for _ in range(it):
            du=dv=0
            for p,q in zip(aa,bb):
                z=lleva(q,u,v); d=p-z; gy,gx=np.gradient((z+p)/2); n=gx*gx+gy*gy+d*d*.35+1e-4; du=du+d*gx/n; dv=dv+d*gy/n
            u=G(u+np.clip(du*.6,-1.5,1.5),sg); v=G(v+np.clip(dv*.6,-1.5,1.5),sg)
    return rs(u,H,W)*2,rs(v,H,W)*2
def par(a):
    m0,d0,m1,d1=a; u,v=flujo(m0,m1); p,q=flujo(m1,m0); o=[]
    for j in range(N):
        f=j/N; r=[]
        for x,y in ((m0,m1),(d0,d1)):
            r.append(lleva2(x,p*f,q*f)*(1-f)+lleva2(y,u*(1-f),v*(1-f))*f)
        o.append(r)
    return o
if __name__=='__main__':
    for n in ('baileA','baileB'):
        z=np.load('ver/%s.npz'%n); M=z['M']/255.; D=z['D']/255.; M=M.astype(np.float32); D=D.astype(np.float32)
        with Pool(8) as p: R=p.map(par,[(M[i],D[i],M[i+1],D[i+1]) for i in range(len(M)-1)],1)
        o=[x for r in R for x in r]+[[M[-1],D[-1]]]; q=lambda k:(np.clip(np.stack([x[k] for x in o]),0,1)*255).astype(np.uint8)
        a=q(0); np.savez('ver/%s_mov.npz'%n,M=a,D=q(1)); print(n,a.shape)
        s=[a[i] for i in range(0,len(a),5)][:32]; s+=[s[0]*0]*(-len(s)%8)
        Image.fromarray(255-np.vstack([np.hstack(s[k:k+8]) for k in range(0,len(s),8)])).resize((1760,275*len(s)//8)).save('ver/mov_%s.png'%n)
