# Mide un vídeo de referencia: cortes, duración de planos, curva de luz, movimiento, color.
import sys, subprocess, json, numpy as np, os
vid, outdir = sys.argv[1], sys.argv[2]
W, H = 72, 128
probe = json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','stream=width,height,r_frame_rate:format=duration','-of','json',vid],capture_output=True,text=True).stdout)
st = [s for s in probe['streams'] if 'width' in s][0]; n,d = st['r_frame_rate'].split('/'); fps = float(n)/float(d)
raw = subprocess.run(['ffmpeg','-v','error','-i',vid,'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
f = np.frombuffer(raw,np.uint8).reshape(-1,H,W,3).astype(np.float32)/255
L = f@np.array([.299,.587,.114],np.float32)
lum = L.mean((1,2))
diff = np.abs(np.diff(L,axis=0)).mean((1,2))
# histograma de luma para detectar cortes reales (robusto a movimiento)
hist = np.stack([np.histogram(l,32,(0,1))[0] for l in L]).astype(np.float32); hist/=hist.sum(1,keepdims=True)
hd = np.abs(np.diff(hist,axis=0)).sum(1)
cut = (hd > .5) & (diff > .06)
cuts = np.where(cut)[0]+1
shots = np.diff(np.r_[0,cuts,len(L)])/fps
sat = (f.max(3)-f.min(3)).mean((1,2))
warm = (f[...,0]-f[...,2]).mean((1,2))
res = dict(id=os.path.basename(vid)[:-4], w=st['width'], h=st['height'], fps=round(fps,2), dur=round(len(L)/fps,2),
  cortes=int(len(cuts)), plano_medio=round(float(shots.mean()),2), plano_min=round(float(shots.min()),2), plano_max=round(float(shots.max()),2),
  luz_media=round(float(lum.mean()),3), luz_min=round(float(lum.min()),3), luz_max=round(float(lum.max()),3),
  luz_oscila=round(float(np.std(lum)),3), mov_medio=round(float(diff.mean()),4), sat=round(float(sat.mean()),3), calido=round(float(warm.mean()),3),
  negros_pct=round(float((L<.06).mean()),3), blancos_pct=round(float((L>.9).mean()),3))
np.save(os.path.join(outdir,res['id']+'_curvas.npy'), np.stack([lum,np.r_[0,diff],np.r_[0,hd]]))
print(json.dumps(res))
