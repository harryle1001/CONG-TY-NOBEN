import sys,os,json
from PIL import Image
src,dst=sys.argv[1],sys.argv[2]; os.makedirs(dst,exist_ok=True); ar={}
for f in sorted(os.listdir(src)):
    im=Image.open(os.path.join(src,f)).convert('RGBA'); a=im.split()[3].point(lambda v:255 if v>8 else 0)
    bb=a.getbbox(); im=im.crop((bb[0]-6,bb[1]-6,bb[2]+6,bb[3]+6)); im.save(os.path.join(dst,f))
    ar[f[:-4]]=round(im.width/im.height,4); print(f,im.size)
json.dump(ar,open(os.path.join(dst,'ar.json'),'w'),indent=1)
