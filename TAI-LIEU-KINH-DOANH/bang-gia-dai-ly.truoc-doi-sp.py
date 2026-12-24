"""Bảng giá sỉ thùng cho đại lý: đơn giá = giá nét x 1,5 (anh dặn 24/12/2026). Chạy: python bang-gia-dai-ly.py
Nguồn: san-noben/listings.json (net). Tuyệt đối không in giá nét ra bảng."""
import base64, html, io, json, subprocess, sys
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parent
WEB = R.parent.parent / 'thuysannoben'
HE_SO, NGAY = 1.5, '24/12/2026'
# Số chai/gói mỗi thùng. None = chưa có số chắc chắn -> chỉ in đơn giá.
THUNG = {'super-yucca': 16, 'aqua-biotic': 16, 'aminovit': 16, 'hepaliver-fs': 16, 'ben-iq': 16,
         'bacpower': 30, 'prawnzyme': 30, 'pro-aq': 30, 'prozym': 30, 'edta-99': 10, 'bio-premix': None, 'kia-c-tat': None}
QC = {'pro-aq': 'Hũ 500 g', 'prozym': 'Hũ 500 g', 'kia-c-tat': 'Xô 5 kg'}  # theo ảnh bao bì
NHOM = [('Xử lý nước và đáy ao', ['super-yucca', 'edta-99', 'ben-iq', 'bacpower', 'prawnzyme']),
        ('Khoáng và vitamin tạt ao', ['bio-premix', 'kia-c-tat']),
        ('Trộn thức ăn', ['pro-aq', 'prozym', 'aqua-biotic', 'aminovit', 'hepaliver-fs'])]
SP = {s['slug']: s for s in json.loads((R / 'san-noben/listings.json').read_text(encoding='utf8'))['items']}
CO = json.loads((WEB / 'content/company.json').read_text(encoding='utf8'))
e = html.escape
tien = lambda v: f'{v:,.0f}'.replace(',', '.')
def anh(p, h):
    im = Image.open(p).convert('RGBA'); im.thumbnail((h, h)); b = io.BytesIO(); im.save(b, 'PNG')
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
def dong(s):
    x = SP[s]; ten, _, cd = x['ten'].partition(' - '); ten = ten.split(' Noben')[0]
    gia = round(x['net'] * HE_SO); n = THUNG[s]; qc = QC.get(s, x['quy_cach']); dv = qc.split()[0].lower()
    p = WEB / f'public/images/products-cutout/{s}.webp'
    p = p if p.exists() else R / f'san-noben/anh/{s}.jpg'
    t = f'<b>{tien(gia * n)}</b><i>thùng {n} {dv}</i>' if n else '<i>Báo theo số lượng đặt</i>'
    return f'<tr><td class=a><img src="{anh(p, 260)}" alt=""></td><td><b>{e(ten)}</b><i>{e(cd[:1].upper() + cd[1:])}</i></td><td class=q>{e(qc)}</td><td class=g>{tien(gia)}</td><td class=t>{t}</td></tr>'
than = ''.join(f'<tr class=n><th colspan=5>{e(n)}</th></tr>' + ''.join(map(dong, ds)) for n, ds in NHOM)
doc = f'''<!doctype html><html lang=vi><meta charset=utf-8><title>Bảng giá đại lý Noben</title>
<link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&display=swap"><style>
@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;width:794px;height:1123px;padding:26px 42px;font:400 12px/1.4 'Be Vietnam Pro',Arial,sans-serif;color:#16323a;display:flex;flex-direction:column;background:#fff}}
header{{display:flex;align-items:center;gap:16px;border-bottom:2px solid #0b6b74;padding-bottom:10px}}header img{{height:68px}}h1{{font-size:26px;line-height:1.2;margin:0;color:#0b6b74}}header p{{margin:4px 0 0}}
table{{width:100%;border-collapse:collapse;margin-top:6px}}thead th{{font-size:11px;font-weight:600;text-align:left;padding:4px 6px;color:#4c666d}}.n th{{text-align:left;font-size:13px;font-weight:700;color:#0b6b74;padding:6px 6px 4px;background:#e9f4f4}}
td{{border-bottom:1px solid #dbe6e8;padding:3px 6px;vertical-align:middle}}td b{{display:block;font-size:14px;font-weight:600}}td i{{font-style:normal;font-size:11px;color:#4c666d;display:block}}
.a{{width:62px;text-align:center}}.a img{{height:54px;max-width:54px;object-fit:contain;display:block;margin:auto}}.q{{width:80px;white-space:nowrap}}.g,.t,thead .p{{text-align:right!important;white-space:nowrap;font-variant-numeric:tabular-nums}}.g{{width:100px;font-size:16px;font-weight:700}}.t{{width:145px}}.t b{{font-size:16px;font-weight:700;color:#b3401d}}
footer{{margin-top:auto;border-top:2px solid #0b6b74;padding-top:10px;display:flex;justify-content:space-between;gap:26px}}footer p{{margin:0}}footer b{{font-weight:600}}</style>
<header><img src="{anh(WEB / 'public/images/brand/logo-noben.png', 260)}" alt="Noben"><div><h1>Bảng giá sỉ theo thùng</h1><p>Dành cho đại lý và nhà phân phối. Áp dụng từ {NGAY}. Đơn vị: đồng.</p></div></header>
<table><thead><tr><th></th><th>Sản phẩm</th><th>Quy cách</th><th class=p>Đơn giá sỉ</th><th class=p>Giá cả thùng</th></tr></thead><tbody>{than}</tbody></table>
<footer><p><b>{e(CO["legal"])}</b><br>{e(CO["address"])}</p><p style="text-align:right;white-space:nowrap"><b>Hotline {e(CO["hotline"])} · Zalo {e(CO["zalo_display"])}</b><br>thuysannoben.com</p></footer></html>'''
f = R / 'BANG-GIA-DAI-LY-NOBEN.html'; f.write_text(doc, encoding='utf8')
JS = '''const{chromium}=require(process.argv[1]);(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:794,height:1123},deviceScaleFactor:2});
const f=process.argv[2];await p.goto('file:///'+f,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
console.log('cao',await p.evaluate(()=>document.documentElement.scrollHeight),'font',await p.evaluate(()=>[...document.fonts].filter(x=>x.status=='loaded').length));
await p.screenshot({path:f.replace('.html','.jpg'),type:'jpeg',quality:90});await p.pdf({path:f.replace('.html','.pdf'),format:'A4',printBackground:true,preferCSSPageSize:true});await b.close()})()'''
pw = sys.argv[1] if len(sys.argv) > 1 else 'playwright'
subprocess.run(['node', '-e', JS, pw, f.as_posix()], check=True)
