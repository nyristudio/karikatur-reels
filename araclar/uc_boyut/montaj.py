import cv2, json, glob, numpy as np, os, sys
D='/home/claude/demo-3d/kare/'
def cut(i): return 'A' if i/24<1.98 else ('B' if i/24<5.46 else 'C')
_t={}
def frame(i):
    s=cut(i); T=_t.setdefault(s, cv2.imread(D+f'taban_{s}.png')); f=D+f'{s}_{i:04d}.png'; x=cv2.imread(f); b=json.load(open(f[:-4]+'.json')); h,w=T.shape[:2]
    x0,x1=int(np.ceil(b[0]*w))+1,int(b[1]*w)-1; y0,y1=int(np.ceil((1-b[3])*h))+1,int((1-b[2])*h)-1
    m=np.zeros((h,w),np.uint8); m[y0:y1,x0:x1]=255; k=22
    e=np.zeros((h,w),np.uint8); e[(0 if y0<4 else y0+k):(h if y1>h-4 else y1-k),(0 if x0<4 else x0+k):(w if x1>w-4 else x1-k)]=255
    e=cv2.blur(e,(2*k-3,2*k-3)); e=cv2.min(e,m); a=cv2.merge([e]*3).astype(np.float32)/255
    return (x*a+T*(1-a)).astype(np.uint8)
if __name__=='__main__':
    cv2.imwrite('/tmp/f.png', np.hstack([frame(int(i)) for i in sys.argv[1:]]))
