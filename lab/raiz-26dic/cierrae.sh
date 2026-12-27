A=../../piezas/td-prueba-547/assets/547v2_210-270.wav; O=$1
ffmpeg -v error -y -f concat -i ver/le.txt -ss 28 -t 30 -i $A -map 0:v -map 1:a -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -threads 12 -preset medium -b:v 6700k -maxrate 9500k -bufsize 13000k -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -t 30 -movflags +faststart $O
ffmpeg -v error -i $O -f null - ; ffprobe -v error -count_frames -show_entries stream=codec_type,nb_read_frames,duration -of csv $O; ls -la $O
ffmpeg -v error -y -i $O -vf "fps=4,scale=150:-1,tile=15x8" -frames:v 1 ver/ex.png
python - $O <<'P'
import sys,subprocess,numpy as np
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf','scale=54:68','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout,np.uint8).reshape(-1,68,54)/255.
f=(((v[1:]-v[:-1])>.1).mean((1,2))>.25)|(((v[:-1]-v[1:])>.1).mean((1,2))>.25); w=np.convolve(f.astype(int),np.ones(30),'valid'); m=v.mean((1,2))*255; d=np.abs(np.diff(v,axis=0)).mean((1,2))*255
print('brillo por compas',[round(m[int(k*56.25):int((k+1)*56.25)].mean()) for k in range(16)],'quemado max',round((v>.95).mean((1,2)).max(),3)); print('cambios grandes/s max',w.max(),'en',round(w.argmax()/30,1)); print('cortes de trozo',[round(d[k-1],1) for k in range(60,900,60)],'mediana',round(np.median(d),2))
P
