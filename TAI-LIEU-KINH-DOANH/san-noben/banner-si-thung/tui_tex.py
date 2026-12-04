import sys
from PIL import Image, ImageDraw, ImageFilter
out=sys.argv[1]
# màu túi theo túi thật (ảnh người dùng 04/12): 227 g = túi bạc đứng nhỏ, 500 g cũng túi bạc (người dùng: chỉ dùng túi bạc)
COL={'bac':(240,242,245),'do':(178,34,40),'vang':(214,170,40)}
jobs={'bacpower':('nhan-tui-88.3',170,220,'bac'),'prawnzyme':('nhan-tui-88.3',170,220,'bac'),'pro-aq':('nhan-tui-79.1',180,260,'bac'),'prozym':('nhan-tui-79.1',180,260,'bac')}
for slug,(fol,wmm,hmm,mau) in jobs.items():
    br,bg_,bb=COL[mau]
    im=Image.open(f'{fol}/{slug}-concept-t.png').convert('RGB')
    W,H=im.size; px=im.load(); y=int(H*0.015)
    cols=[x for x in range(W) if (max(px[x,y])-min(px[x,y]))>60]
    x0,x1=cols[0],cols[-1]
    front=im.crop((x0,0,x1+1,H))
    fw_mm=(x1-x0)/(H/100.0)
    S=10; TW,TH=wmm*S,hmm*S
    tex=Image.new('RGB',(TW,TH)); d=ImageDraw.Draw(tex)
    for xx in range(TW):
        t=xx/TW; k=0.82+0.22*max(0,1-abs(t-0.38)*2.2)
        d.line([(xx,0),(xx,TH)],fill=(min(255,int(br*k)),min(255,int(bg_*k)),min(255,int(bb*k))))
    sb=int(TH*0.085)
    dk=lambda f:(int(br*f),int(bg_*f),int(bb*f))
    d.rectangle([0,0,TW,sb],fill=dk(.95)); d.rectangle([0,int(TH*0.975),TW,TH],fill=dk(.92))
    for i in range(0,TW,6): d.line([(i,3),(i,sb-3)],fill=dk(.86))
    zy=int(TH*0.115); d.rectangle([0,zy,TW,zy+10],fill=dk(.74)); d.rectangle([0,zy+14,TW,zy+18],fill=dk(1.0))
    tex=tex.filter(ImageFilter.GaussianBlur(1.2))
    fw=int(fw_mm*S); fh=1000; dec=front.resize((fw,fh),Image.LANCZOS)
    top=int(TH*0.25); left=(TW-fw)//2
    sh=Image.new('L',(fw+60,fh+60),0); ImageDraw.Draw(sh).rectangle([30,30,fw+30,fh+30],fill=70); sh=sh.filter(ImageFilter.GaussianBlur(9))
    tex.paste((70,72,76),(left-30+4,top-30+8),sh); tex.paste(dec,(left,top))
    a=Image.new('L',tex.size,255); ImageDraw.Draw(a).rectangle([left,top,left+fw-1,top+fh-1],fill=250); tex.putalpha(a)
    tex.save(f'{out}/{slug}-truoc.png'); print(slug,x0,x1,W,H,'front mm',round(fw_mm,1))
