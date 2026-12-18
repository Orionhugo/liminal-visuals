# Vista previa de los looks de touchdesigner/looks/*.glsl calculada en CPU (numpy), con las mismas fórmulas.
import numpy as np, sys
from PIL import Image
W,H=int(sys.argv[1]) if len(sys.argv)>1 else 360, int(sys.argv[2]) if len(sys.argv)>2 else 640
def fract(x): return x-np.floor(x)
def hash2(x,y):
    px=fract(x*123.34); py=fract(y*456.21); d=px*(px+45.32)+py*(py+45.32); px+=d; py+=d; return fract(px*py)
def noise(x,y):
    ix,iy=np.floor(x),np.floor(y); fx,fy=x-ix,y-iy; ux=fx*fx*(3-2*fx); uy=fy*fy*(3-2*fy)
    a=hash2(ix,iy); b=hash2(ix+1,iy); c=hash2(ix,iy+1); d=hash2(ix+1,iy+1)
    return (a+(b-a)*ux)+((c+(d-c)*ux)-(a+(b-a)*ux))*uy
def fbm(x,y):
    v=0; a=.5
    for _ in range(6):
        v=v+a*noise(x,y); x,y=.8*x+(-.6)*y, .6*x+.8*y  # mat2(.8,.6,-.6,.8) columnas
        x=x*2.03+3.1; y=y*2.03+3.1; a*=.5
    return v
def smooth(e0,e1,x): t=np.clip((x-e0)/(e1-e0),0,1); return t*t*(3-2*t)
def mix(a,b,t): return a+(b-a)*t
yy,xx=np.mgrid[0:H,0:W]; u=(xx+.5)/W; v=1-(yy+.5)/H; asp=W/H
def col3(c): return np.array(c,dtype=np.float32).reshape(1,1,3)
def luz_agua(t,s,w,I=1.):
    px=(u-.5)*asp*2.6+s*7.31; py=(v-.5)*2.6+s*7.31; tt=t*.06
    qx=fbm(px+tt,py+tt); qy=fbm(px+5.2-tt,py+1.3-tt)
    rx=fbm(px+3.5*qx+1.7+tt*1.3,py+3.5*qy+9.2+tt*1.3); ry=fbm(px+3.5*qx+8.3-tt,py+3.5*qy+2.8-tt)
    f=fbm(px+2.8*rx,py+2.8*ry); ridge=(1-np.abs(np.sin(f*10+tt*2)))**7; zona=smooth(.25,.85,fbm(px*.45-tt*.5,py*.45-tt*.5))
    cal=mix(col3([.55,.62,.48]),col3([.95,.66,.32]),w)
    c=mix(col3([.035,.06,.058]),col3([.10,.19,.16]),smooth(.3,.8,f)[...,None]); return c+cal*(ridge*(.25+.75*zona)*I)[...,None]
def niebla_luz(t,s,w,I=1.):
    px=(u-.5)*asp; py=(v-.5); tt=t*.035; ox,oy=s*3.1,s*1.7
    n=fbm(px*2.2+tt+ox,py*2.2+tt*.3+oy)*.6+fbm(px*5.5-tt*1.6+ox,py*5.5+oy)*.4
    cx,cy=.06*np.sin(s*2),.08; d=np.sqrt(((px-cx)*1.7)**2+((py-cy)*.62)**2); haz=np.exp(-d*d*8)*(.35+.95*n)
    cal=mix(col3([.80,.82,.74]),col3([.98,.70,.40]),w)
    c=col3([.03,.04,.036])+col3([.16,.20,.18])*(n*.65)[...,None]; return mix(c,cal,np.clip(haz*1.05*I,0,1)[...,None])
def humo(t,s,w,I=1.):
    px=(u-.5)*asp*2.2+s*4.7; py=(v-.5)*2.2+s*4.7; tt=t*.05; py=py-tt*.7
    wx=fbm(px*1.4,py*1.4+tt); wy=fbm(px*1.4+3.1,py*1.4-tt); sm=smooth(.42,.86,fbm(px*2+2.6*wx,py*2+2.6*wy))
    borde=sm*(1-sm)*4; lado=smooth(.75,-.35,(u-.5)*2); cal=mix(col3([.78,.76,.70]),col3([1,.72,.45]),w)
    c=col3([.028,.033,.034])+mix(col3([.30,.38,.34]),cal,lado[...,None])*(sm**1.4*.85*I)[...,None]; return c+col3([.18,.24,.21])*(borde*.25)[...,None]
def pelicula(img,frame,g=.09,h=.6,vg=.55):
    from PIL import ImageFilter
    hi=np.clip(img-.5,0,None); hb=np.asarray(Image.fromarray((np.clip(hi,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(W*.012)),dtype=np.float32)/255
    c=img+hb*col3([1,.42,.18])*h*2.2; l=c@np.array([.299,.587,.114])
    c=mix(c*col3([.86,1.03,.99]),c*col3([1.07,.98,.86]),smooth(.15,.65,l)[...,None]); c=c*.93+col3([.024,.03,.027])
    gr=hash2(u*W+fract(frame*.6180339)*311.7,v*H+fract(frame*.6180339)*311.7)-.5; c=c+(gr*g*(.55+.9*(1-l)))[...,None]
    c=c*(1-vg*((u-.5)**2+(v-.5)**2)*1.8)[...,None]; return np.clip(c,0,1)
if __name__=='__main__':
    out=sys.argv[3] if len(sys.argv)>3 else 'frames/looks-v1'
    V=[(5,0.,.85),(40,1.3,.55),(90,2.7,1.),(150,4.1,.3)]
    for name,fn in [('luz_agua',luz_agua),('niebla_luz',niebla_luz),('humo',humo)]:
        for j,(t,s,w) in enumerate(V):
            Image.fromarray((pelicula(fn(t,s,w),t*60+j)*255).astype(np.uint8)).save(f'{out}/{name}_{j+1}.png')
        print(name,'ok')
