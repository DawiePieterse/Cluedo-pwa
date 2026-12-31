"""Turn NAME.raw frames into small WebP pictures. Usage: python3 pack.py RAWDIR OUTDIR prefix [prefix...]"""
import sys,os,numpy as np
from PIL import Image
raw,out,pre=sys.argv[1],sys.argv[2],sys.argv[3:];os.makedirs(out,exist_ok=True);tot=0
for l in open(os.path.join(raw,'list.txt')):
    n,w,h=l.split();w,h=int(w),int(h)
    if not any(n.startswith(p) for p in pre):continue
    a=np.fromfile(os.path.join(raw,n+'.raw'),np.uint8).reshape(h,w,4).copy()
    if n.startswith('r_'):im=Image.fromarray(a[...,:3],'RGB');q=80
    else:
        yy,xx=np.mgrid[0:h,0:w];m=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy))/(.09*min(w,h));al=a[...,3].astype(np.float32)
        soft=al<235;al=np.where(soft,al*np.clip(m,0,1),al)   # let cast shadows fade out before the picture edge
        if n in('mm_hole','mm_pinh'):
            R=3.35*13 if n=='mm_hole' else 1.3*16;d=np.hypot((xx-w/2+.5)/R,(yy-h/2+.5)/(R*.8134));al=np.clip((1-d)*R,0,1)*255
        a[...,3]=al.astype(np.uint8);im=Image.fromarray(a,'RGBA');q=86
    f=os.path.join(out,n+'.webp');im.save(f,'WEBP',quality=q,method=6,alpha_quality=90);tot+=os.path.getsize(f)
print(out,tot//1024,'KB')
