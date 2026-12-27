# mira cada clip entero: 10 momentos por fila
import luz as V,numpy as np
from PIL import Image,ImageDraw
R=[]
for c in ['brote_s','tulipan','mano_s','baileA_mov','baileB_mov','libelula_s','luna_s','puntos_s','diente']:
    try: M,D=V.clip(c)
    except Exception as e: print(c,'no',e); continue
    n=len(M); I=np.linspace(0,n-1,10).astype(int); f=[]
    bb=[]
    for i in I:
        m=M[i].astype(float)/255; f.append(np.asarray(Image.fromarray((m*(40+215*D[i]/255.)).clip(0,255).astype(np.uint8)).resize((190,238))))
        q=np.argwhere(m>.4); bb.append((i,*(np.r_[q.min(0),q.max(0)] if len(q) else [0]*4)))
    r=Image.fromarray(np.hstack(f)); d=ImageDraw.Draw(r)
    for k,i in enumerate(I): d.text((k*190+4,4),'%s %d/%d'%(c,i,n),fill=255)
    R.append(np.asarray(r)); print(c,M.shape,'caja y0x0y1x1',[tuple(int(z) for z in b) for b in bb[::3]])
Image.fromarray(np.vstack(R)).save('ver/catalogo.png')
