A=../../piezas/td-prueba-547/assets/547v2_210-270.wav
for n in "$@"; do (ffmpeg -v error -y -f concat -i ver/lp$n.txt -ss 39.2667 -t 15 -i $A -map 0:v -map 1:a -vf "format=gbrp,lut1d=color_portada.cube,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -threads 4 -preset medium -b:v 6300k -maxrate 9000k -bufsize 12000k -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -af "afade=t=in:d=0.02,afade=t=out:st=14.6:d=0.4" -t 15 -movflags +faststart proto_$n.mp4
ffmpeg -v error -i proto_$n.mp4 -f null - && echo $n $(ffprobe -v error -count_frames -show_entries stream=nb_read_frames,duration -of csv=p=0 proto_$n.mp4)
ffmpeg -v error -y -i proto_$n.mp4 -vf "fps=4,scale=110:-1,tile=20x3" -frames:v 1 ver/h$n.png) & done; wait
python - "$@" <<'P'
import sys,subprocess,numpy as np
for n in sys.argv[1:]:
    v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','proto_%s.mp4'%n,'-vf','scale=54:68','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout,np.uint8).reshape(-1,68,54)/255.
    f=(((v[1:]-v[:-1])>.1).mean((1,2))>.25)|(((v[:-1]-v[1:])>.1).mean((1,2))>.25); w=np.convolve(f.astype(int),np.ones(30),'valid'); print(n,'brillo medio',round(v.mean()*255,1),'cambios grandes de pantalla por segundo, max',w.max())
P
ffmpeg -v error -y $(for n in "$@"; do echo -i ver/h$n.png; done) -filter_complex vstack=inputs=$# ver/hojas.png
