A=../../piezas/td-prueba-547/assets/547v2_210-270.wav
for c in portada bn; do ffmpeg -v error -y -f concat -i ver/l3.txt -ss 28 -t 30 -i $A -map 0:v -map 1:a -vf "format=gbrp,lut1d=color_$c.cube,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -threads 6 -preset medium -b:v 6300k -maxrate 9000k -bufsize 12000k -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -t 30 -movflags +faststart raiz_v3_$c.mp4 & done; wait
for c in portada bn; do (ffmpeg -v error -i raiz_v3_$c.mp4 -f null - && ffprobe -v error -count_frames -show_entries stream=codec_type,nb_read_frames,duration -of csv raiz_v3_$c.mp4) & done
ffmpeg -v error -y -i raiz_v3_portada.mp4 -vf "fps=4,scale=150:-1,tile=15x8" -frames:v 1 ver/v3.png &
python - <<'P' &
import subprocess,numpy as np,groove
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','raiz_v3_portada.mp4','-vf','scale=54:68','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout,np.uint8).reshape(-1,68,54).astype(float)
m=v.mean((1,2)); d=np.r_[0,np.abs(np.diff(v,axis=0)).mean((1,2))]; print('media',m.mean().round(1),'max',m.max().round(1),'negro total',(m<14).mean().round(2))
ks=[int(np.ceil(q*30-.2)) for q,_ in groove.golpes()]; near=np.zeros(900,bool)
for k in ks: near[max(k,0):k+2]=1
kick=np.zeros(900,bool)
for k in range(64): i=int(np.ceil(k*.46875*30)); kick[i:i+2]=1
print('cambio medio en golpes del groove',d[near].mean().round(2),'| solo en bombo',d[kick&~near].mean().round(2),'| resto',d[~near&~kick].mean().round(2))
# destellos: cambios de brillo >10% del maximo en >25% de la pantalla, pares por segundo
a=v/255; up=((a[1:]-a[:-1])>.1).mean((1,2))>.25; dn=((a[:-1]-a[1:])>.1).mean((1,2))>.25; f=np.r_[0,up|dn].astype(int); w=np.convolve(f,np.ones(30),'valid'); print('cambios grandes de pantalla: maximo por segundo',w.max(),'en',(w.argmax()/30).round(1))
P
wait; ls -la raiz_v3*
