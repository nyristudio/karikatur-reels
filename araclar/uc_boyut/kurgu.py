import sys, math, subprocess, numpy as np, cv2, cairo
sys.path.insert(0,'/home/claude/karikatur-reels/araclar'); sys.path.insert(0,'/home/claude/demo-3d')
import toon; from toon import text, rrect, karaoke, caption_chunks
from montaj import frame as kare
W,H,F,END,N=1080,1920,24,10.95,263
WD=[(0,.24,'Eşim'),(.24,.44,'bana'),(.44,.66,'bir'),(.66,.94,'dizi'),(.94,1.56,'izleyeceğiz'),(1.56,1.86,'der.'),(1.98,2.4,'Ben'),(2.4,2.64,'önce'),(2.64,3.14,'giderim,'),(3.16,3.34,'bir'),(3.34,3.6,'güzel'),(3.6,4.0,'dizi'),(4.0,4.36,'izleme'),(4.36,5.0,'pijamalarımı'),(5.0,5.42,'giyerim.'),(5.46,5.8,'Sonra'),(5.8,6.06,'hemen'),(6.06,6.7,'mutfağa'),(6.7,7.08,'kaçarım,'),(7.18,7.38,'iki'),(7.38,7.64,'tane'),(7.64,8.36,'karamelli'),(8.36,8.88,'espresso'),(8.88,9.22,'yaparım,'),(9.28,9.66,'buzlu'),(9.68,10.12,'karamelli'),(10.12,10.6,'frappuccino'),(10.6,10.93,'yaparım.')]
CH=caption_chunks(WD); HOOK=('Eşim "dizi izleyelim" der…','BEN BÖYLE HAZIRLANIRIM!')
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); vg=1-.24*np.clip(np.sqrt(((xx-540)/760)**2+((yy-960)/1250)**2)-.55,0,1)**1.4; VG=cv2.merge([(vg*255).astype(np.uint8)]*3)
def sm(a,b,t): u=min(1,max(0,(t-a)/(b-a))); return u*u*(3-2*u)
def zoom(t):
    if t<1.98: return 1+.035*t/1.98,540,860
    if t<5.46: return 1+.04*(t-1.98)/3.48+.05*max(0,1-abs(t-4.74)/.22),540,820
    return 1+.055*(t-5.46)/5.5+.03*sm(10.32,10.5,t),540,900
def render(i):
    t=i/F; x=cv2.resize(kare(i),(W,H),interpolation=cv2.INTER_LANCZOS4); b=cv2.GaussianBlur(x,(0,0),1.6); x=cv2.addWeighted(x,1.55,b,-.55,0)
    z,cx,cy=zoom(t); M=np.float32([[z,0,cx-z*cx],[0,z,cy-z*cy]]); x=cv2.warpAffine(x,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    for c in (1.98,5.46):                      # yumuşak kesme: yeni sahne hafif büyükten oturur
        if 0<=t-c<.17: k=1+.10*(1-(t-c)/.17)**2; x=cv2.warpAffine(x,np.float32([[k,0,540-k*540],[0,k,960-k*960]]),(W,H),flags=cv2.INTER_LINEAR)
    hsv=cv2.cvtColor(x,cv2.COLOR_BGR2HSV); hsv[...,1]=cv2.convertScaleAbs(hsv[...,1],alpha=1.08); x=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR); x=cv2.multiply(x,VG,scale=1/255)
    buf=np.dstack([x,np.full((H,W),255,np.uint8)]).copy(); s=cairo.ImageSurface.create_for_data(buf,cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); toon.NOW=t
    if t<1.98:
        a=1 if t<1.75 else (1.98-t)/.23; u=min(1,.6+t*4) if t<.1 else 1; c.save(); c.translate(540,165); c.scale(u,u); rrect(c,-480,-112,960,224,40); c.set_source_rgba(1,1,1,.96*a); c.fill()
        text(c,HOOK[0],0,-18,54,'#e8433f' if a>.5 else '#ffffff',None); text(c,HOOK[1],0,62,52,'#1d1a1c',None); c.restore()
    for ch in CH:
        if ch[0]<=t<ch[1]: karaoke(c,t,ch,1645,68); break
    c.set_source_rgb(1,.82,.25); c.rectangle(0,0,W*t/END,12); c.fill(); s.flush(); return buf[...,:3]
if __name__=='__main__':
    if sys.argv[1]=='on': cv2.imwrite('/tmp/k.jpg',cv2.resize(np.hstack([render(int(i)) for i in sys.argv[2:]]),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)); sys.exit()
    p=subprocess.Popen(['/usr/bin/ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-t',str(END),'-i','/home/claude/aday15/7609063064075488519/src.mp4','-map','0:v','-map','1:a','-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-af',f'afade=t=out:st={END-.12}:d=0.12','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(render(i).tobytes())
    p.stdin.close(); sys.exit(p.wait())
