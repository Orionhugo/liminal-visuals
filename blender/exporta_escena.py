# Apunta, fotograma a fotograma, que elemento hay en NACE, donde, con que tamano y en que orden (de atras a delante).
import os,sys,json; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); L=os.path.join(R,'lab','raiz-26dic'); os.chdir(L); sys.path.insert(0,L)
import numpy as np, nace as N
F=[]; h,w=N.h,N.w
def pieza(cl,x,i,e,ox,oy,q,suelo=False,esp=False,giro=0.,filo=0.):
    # centro de la imagen (432x540) en pantalla: x,y de 0 a 1 (y hacia abajo); alto = parte de la pantalla que ocupa. Sin el vaiven del groove.
    cy=(h+max(oy*h,0)*.5+7-270*e)/h if suelo else .5+oy
    F[-1].append({'capa':cl,'img':round(float(np.clip(x,0,len(N.V.clip(cl)[0])-1))+1,2),'x':round(.5+float(ox),4),'y':round(float(cy),4),'alto':round(540*float(e)/h,4),'giro':round(float(giro),2),'opacidad':1.})
    z=np.zeros((h,w),np.float32); return z,z
def pon(C,m,l,z,ir,op=1.,des=0.,sombra=0.):
    if F[-1]: F[-1][-1].update(opacidad=round(float(op),3),desenfoque=round(float(des),2),cercania=round(float(z),2))
    return C
N.pieza,N.pon,N.G=pieza,pon,lambda a,s:a; N.binary_fill_holes=lambda a:a>9
for i in range(900):
    F.append([]); N.cuadro(i); o=[]
    for d in F[-1]:            # libelula: solo la imagen nitida, no sus dos rastros
        if o and d['capa']=='libelula_s'==o[-1]['capa']: continue
        o.append(d)
    F[-1]=o
json.dump({'fps':30,'formato':[1080,1350],'orden':'cada lista va de atras a delante','fotogramas':F},open(os.path.join(R,'blender','datos','escena_nace.json'),'w'),separators=(',',':'))
for b in (5,14,24,35,40,48,55,63): print(b,[(d['capa'],d['img'],d['x'],d['y'],d['alto'],d['opacidad']) for d in F[int(b*14.0625)]])
