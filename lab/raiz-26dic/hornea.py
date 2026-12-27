# Pasa RAIZ a TouchDesigner: una cinta con todos los recortes (arriba M, abajo D) y una tabla con lo que hace el groove en cada fotograma.
import subprocess,numpy as np,luz3 as Z,groove
CL={'eclipse':1,'baileA_mov':1,'mano':1,'brote':1,'manos':1,'tulipan':1,'baileB_mov':1,'libelula':1,'puntos':1}; of={}; fr=[]
for c in CL:
    z=np.load('ver/%s.npz'%c); n=1 if c=='puntos' else len(z['M']); of[c]=(len(fr),n); fr+= [np.vstack([z['M'][k],z['D'][k]]) for k in range(n)]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','gray','-s','432x1080','-r','30','-i','-','-c:v','mjpeg','-q:v','2','-pix_fmt','yuvj420p','td/cinta.mov'],stdin=subprocess.PIPE)
for f in fr: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait()
MO={'luz':0,'cuerpo':1,'papel':2,'sombra':3}; SL={'sol':0,'ella1':1,'mano':0,'brote':1,'sombras':0,'tulipan':1,'ella2':0,'libelula':1,'gente':0,'ella3':2,'sol2':1}
GA={'sol':(.92,1),'sol2':(.92,1),'gente':(1.35,1),'libelula':(1.5,1),'mano':(1.,1)}
def info(j,i):
    n,c,a,z,r,m,e,ox,oy,q=Z.E[j]; x=Z.tiempo(j,i); b=i/30/Z.BT; o,L=of[c]
    if n=='libelula': x=x%(L-1)
    if n=='mano': x=x if x<22 else x+56
    x=min(max(x,0),L-1.001) if L>1 else 0
    if n in('sombras',): x=int(x)
    if n=='gente': e*=1+.95*max((b-a)/(z-a),0)**1.4
    if n=='sol2': e*=1+.25*(b-a)/(z-a)
    ga=GA.get(n,(.86,0)); return [o+x,MO[m],e,ox,oy,q,ga[0],0 if n in GA or m=='papel' else 1]
cab='luz bx by bz br vuelta calla abre gsol'.split()+[k+str(s) for s in range(3) for k in 'cin modo esc ox oy bai gan base pre'.split()]+['rec']; T=[]
for i in range(900):
    b=i/30/Z.BT; P=Z.P[i]; g=float(.10*Z.ss(59,61.5,b)*(1-Z.ss(63.1,63.95,b))) if b>=57.6 else 0
    f=[Z.LZ[i],*P,Z.flip(i),float(32<=b<35.95),float(36<=b<37),g]; S=[[0,0,1,0,0,0,1,0,0] for _ in range(3)]
    for j,e in enumerate(Z.E):
        pr=Z.presencia(j,i)
        if pr>0: s=SL[e[0]]; assert S[s][8]==0,(i,e[0]); S[s]=info(j,i)+[pr]
    rc=Z.recuerdo(i); R=0
    if rc:
        assert S[2][8]==0; j=1 if rc[0] else 6; z=Z.E[j]; u=int(z[2]*Z.BT*30+8+rc[1]*(z[3]-z[2]-2)*Z.BT*30)+rc[2]*2; S[2]=info(j,min(u,int(z[3]*Z.BT*30)-2))+[1]; R=1
    T.append(f+sum(S,[])+[R])
open('td/groove.tsv','w').write('\t'.join(cab)+'\n'+'\n'.join('\t'.join('%.4f'%float(v) for v in r) for r in T)); print(len(fr),'fotogramas en la cinta',of,len(cab),'canales')
from PIL import Image; import luz as V
q=lambda a,n:Image.fromarray((np.clip(a[:1080,:864],0,1)*255).astype(np.uint8)).save(n)
q(V.cielo/1.6,'td/papel.png'); q(V.tinta,'td/tinta.png'); print('cielo max',V.cielo.max())
subprocess.run(['ffmpeg','-v','error','-y','-ss','28','-t','30','-i',groove.A,'-ar','44100','td/musica.wav'])
