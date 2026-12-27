# Versiones difuminadas y mate de la luna, la libelula, la gente y la mano.
import numpy as np
from scipy.ndimage import gaussian_filter as G
def ab(n): z=np.load('ver/%s.npz'%n); return z['M']/255.,z['D']/255.
def guarda(n,m,d): q=lambda a:(np.clip(a,0,1)*255).astype(np.uint8); np.savez('ver/%s.npz'%n,M=q(m),D=q(d))
f=lambda a,s:np.stack([G(x,s) for x in a])
m,d=ab('eclipse'); a=m*d; guarda('luna_s',f(m,9)*1.25,.80*f(a,3.2)+.45*f(a,14))
m,d=ab('libelula'); a=m*d; guarda('libelula_s',f(m,5)*1.6,.95*f(a,1.5)+1.5*f(a,9))
m,d=ab('puntos'); m,d=m[:1],d[:1]; a=m*d; guarda('puntos_s',f(m,4)*1.25,.95*f(a,1.8)+.5*f(a,10))
m,d=ab('mano'); a=m*d; guarda('mano_s',f(m,8.5)*1.05,.03+.36*np.clip(f(a,3.5),0,1)**.85+.17*f(a,13))
m,d=ab('brote'); y=np.arange(540); s=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); guarda('brote_s',m*(s(70,150,y)*(1-s(405,490,y)))[None,:,None],d)      # sin linea de corte
