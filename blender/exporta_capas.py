# Saca cada elemento (lab/raiz-26dic/ver/*.npz) a una secuencia PNG con transparencia, y el groove a JSON. Se ejecuta en el PC de origen.
import os,sys,json; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); L=os.path.join(R,'lab','raiz-26dic'); os.chdir(L); sys.path.insert(0,L)
import numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
O=os.path.join(R,'blender'); info={}
def g(a): Image.merge('LA',(Image.fromarray(a[1]),Image.fromarray(a[2]))).save(a[0],optimize=False)
for c in ['brote_s','tulipan','mano_s','baileA_mov','baileB_mov','libelula_s','luna_s','puntos_s','diente']:
    z=np.load('ver/%s.npz'%c); M,D=z['M'],z['D']; d=os.path.join(O,'capas',c); os.makedirs(d,exist_ok=True)
    with ThreadPoolExecutor(4) as p: list(p.map(g,[(os.path.join(d,'%04d.png'%(k+1)),D[k],M[k]) for k in range(len(M))]))
    info[c]={'fotogramas':len(M),'ancho':int(M.shape[2]),'alto':int(M.shape[1])}
import protos as Q
json.dump(info,open(os.path.join(O,'datos','capas.json'),'w'),indent=1)
json.dump({'bpm':128,'fps':30,'fotogramas':900,'luz':[round(float(v),4) for v in Q.LZ],'vaiven_x_y_escala_giro':[[round(float(v),4) for v in f] for f in Q.P],'golpes':[{'fotograma':int(k[0]),'fuerza':round(float(k[1]),3)} for k in Q.K]},open(os.path.join(O,'datos','groove.json'),'w'))
print(info,len(Q.LZ),len(Q.P),len(Q.K))
