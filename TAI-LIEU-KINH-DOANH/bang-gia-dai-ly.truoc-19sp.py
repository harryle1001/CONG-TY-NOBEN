"""Catalô sỉ thùng cho đại lý. Chạy: python bang-gia-dai-ly.py <đường dẫn playwright>
Anh dặn 24/12/2026: KHÔNG đưa sản phẩm đang bán trên sàn; đơn giá = giá nét x 1,5; cuối trang ghi nhận thiết kế mẫu mã.
Giá nét điền vào san-noben/net-dai-ly.json {"bzt": 100000}; chưa có thì in "Liên hệ". Tuyệt đối không in giá nét ra bảng."""
import base64, html, io, json, subprocess, sys
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parent
WEB = R.parent.parent / 'thuysannoben'
HE_SO, NGAY = 1.5, '24/12/2026'
# slug: (tên, công dụng, quy cách, số/thùng) theo data/bang-gia-noben-2026.json, lời ghi nhẹ lại, không ghi trị bệnh
SP = {
 'bzt': ('BZT', 'Men vi sinh làm sạch nước, giảm nhớt bạt', 'Gói 227 g', 30),
 'nb-biopond': ('NB-BIOPOND', 'Men vi sinh xử lý và làm sạch đáy ao', 'Gói 454 g', 20),
 'iodine-99': ('IODINE 99', 'Sát khuẩn nguồn nước ao nuôi', 'Chai 1 lít', 15),
 'no-toxin': ('NOTOXIN', 'Làm sạch nước, giảm váng bọt', 'Can 5 lít', 4),
 'down-max-ha-phen': ('DOWNMAX', 'Hạ phèn, giảm kim loại nặng trong nước', 'Gói 500 g', 30),
 'sun-blue': ('SUN BLUE', 'Tạo màu nước nhanh cho ao nuôi', 'Gói 250 g', 50),
 'rocaphos': ('ROCAPHOS', 'Khoáng nước, giúp tôm lột vỏ và cứng vỏ', 'Chai 1 lít', 20),
 'nb-mix-5000-ho-tro-phong-cong-than-duc-co-mem-vo': ('NB-MIX 5000', 'Khoáng tạt ao, giúp tôm cứng vỏ', 'Gói 5 kg', 5),
 'prolac': ('PROLAC', 'Men tiêu hóa trộn thức ăn, hỗ trợ đường ruột', 'Gói 500 g', 30),
 'top-weigh': ('TOPWEIGH', 'Vitamin tổng hợp, giúp tôm ăn khỏe, mau lớn', 'Gói 500 g', 30),
 'beta-13-16-glucan': ('BETA 1.3-1.6 GLUCAN', 'Hỗ trợ tăng sức đề kháng', 'Gói 1 kg', 20),
 'ben-com': ('BENCOM', 'Đạm cá thủy phân, kích thích bắt mồi', 'Chai 1 lít', 20)}
NHOM = [('Xử lý nước và đáy ao', list(SP)[:6]), ('Khoáng', list(SP)[6:8]), ('Trộn thức ăn', list(SP)[8:])]
F_NET = R / 'san-noben/net-dai-ly.json'
NET = json.loads(F_NET.read_text(encoding='utf8')) if F_NET.exists() else {}
# Chặn: tên đang bán trên Shopee Noben (đọc 24/12/2026) + 19 sản phẩm Thủy Sản Tím
CAM = ['SUPER AQUA 80', 'VH-GLUBENCO', 'AQUA BIOTIC', 'AMINOVIT', 'PROZYM', 'PRO ALGA', 'HEPALIVER', 'MEGA CID', 'BIO PREMIX', 'PRO AQ', 'EDTA 99', 'PRAWNZYME', 'DE-ZOO', 'BACPOWER', 'BEN IQ', 'KIA C', 'HEPAPLUS', 'SUPER YUCCA', 'PREMIX ORA',
       'BEN BKC', 'AQUA SQUICK', 'VH-DIO', 'BEN COPPER', 'SUPER CUT', 'CLEAR 12H', 'ROVAZYME', 'VH-YUCCA', 'MIX 79', 'VITA C', 'NB BIOBEST', 'BIOTIC 99', 'AMIN CARE', 'LIVER', 'CANCI', 'DAVI CID']
gon = lambda t: ''.join(c for c in t.upper() if c.isalnum())
lot = [x[0] for x in SP.values() if any(gon(c) in gon(x[0]) for c in CAM)]
assert not lot, f'đang bán trên sàn, phải bỏ: {lot}'
CO = json.loads((WEB / 'content/company.json').read_text(encoding='utf8'))
e = html.escape
tien = lambda v: f'{v:,.0f}'.replace(',', '.')
def anh(p, h):
    im = Image.open(p).convert('RGBA'); im.thumbnail((h, h)); b = io.BytesIO(); im.save(b, 'PNG')
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
def dong(s):
    ten, cd, qc, n = SP[s]; dv = qc.split()[0].lower(); net = NET.get(s)
    gia = f'<td class=g>{tien(net * HE_SO)}</td><td class=t><b>{tien(net * HE_SO * n)}</b>' if net else '<td class="g lh">Liên hệ</td><td class=t>'
    return f'<tr><td class=a><img src="{anh(WEB / f"public/images/products-cutout/{s}.webp", 260)}" alt=""></td><td><b>{e(ten)}</b><i>{e(cd)}</i></td><td class=q>{e(qc)}</td>{gia}<i>thùng {n} {dv}</i></td></tr>'
than = ''.join(f'<tr class=n><th colspan=5>{e(n)}</th></tr>' + ''.join(map(dong, ds)) for n, ds in NHOM)
doc = f'''<!doctype html><html lang=vi><meta charset=utf-8><title>Bảng giá đại lý Noben</title>
<link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&display=swap"><style>
@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;width:794px;height:1123px;padding:26px 42px;font:400 12px/1.4 'Be Vietnam Pro',Arial,sans-serif;color:#16323a;display:flex;flex-direction:column;background:#fff}}
header{{display:flex;align-items:center;gap:16px;border-bottom:2px solid #0b6b74;padding-bottom:10px}}header img{{height:68px}}h1{{font-size:26px;line-height:1.2;margin:0;color:#0b6b74}}header p{{margin:4px 0 0}}
table{{width:100%;border-collapse:collapse;margin-top:6px}}thead th{{font-size:11px;font-weight:600;text-align:left;padding:4px 6px;color:#4c666d}}.n th{{text-align:left;font-size:13px;font-weight:700;color:#0b6b74;padding:6px 6px 4px;background:#e9f4f4}}
td{{border-bottom:1px solid #dbe6e8;padding:3px 6px;vertical-align:middle}}td b{{display:block;font-size:14px;font-weight:600}}td i{{font-style:normal;font-size:11px;color:#4c666d;display:block}}
.a{{width:62px;text-align:center}}.a img{{height:54px;max-width:54px;object-fit:contain;display:block;margin:auto}}.q{{width:80px;white-space:nowrap}}.g,.t,thead .p{{text-align:right!important;white-space:nowrap;font-variant-numeric:tabular-nums}}.g{{width:100px;font-size:16px;font-weight:700}}.t{{width:145px}}.t b{{font-size:16px;font-weight:700;color:#b3401d}}
.lh{{font-size:13px;font-weight:600;color:#0b6b74}}.tk{{margin-top:auto;margin-bottom:10px;background:#0b6b74;color:#fff;padding:10px 16px;font-size:16px;font-weight:600;text-align:center}}footer{{border-top:2px solid #0b6b74;padding-top:10px;display:flex;justify-content:space-between;gap:26px}}footer p{{margin:0}}footer b{{font-weight:600}}</style>
<header><img src="{anh(WEB / 'public/images/brand/logo-noben.png', 260)}" alt="Noben"><div><h1>Sản phẩm sỉ theo thùng</h1><p>Dành cho đại lý và nhà phân phối. Áp dụng từ {NGAY}.{' Đơn vị: đồng.' if NET else ''}</p></div></header>
<table><thead><tr><th></th><th>Sản phẩm</th><th>Quy cách</th><th class=p>Đơn giá sỉ</th><th class=p>{"Giá cả thùng" if NET else "Đóng thùng"}</th></tr></thead><tbody>{than}</tbody></table>
<p class=tk>Nhận thiết kế mẫu mã theo yêu cầu của quý công ty và đại lý</p>
<footer><p><b>{e(CO["legal"])}</b><br>{e(CO["address"])}</p><p style="text-align:right;white-space:nowrap"><b>Hotline {e(CO["hotline"])} · Zalo {e(CO["zalo_display"])}</b><br>thuysannoben.com</p></footer></html>'''
f = R / 'BANG-GIA-DAI-LY-NOBEN.html'; f.write_text(doc, encoding='utf8')
JS = '''const{chromium}=require(process.argv[1]);(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:794,height:1123},deviceScaleFactor:2});
const f=process.argv[2];await p.goto('file:///'+f,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
console.log('cao',await p.evaluate(()=>document.documentElement.scrollHeight),'font',await p.evaluate(()=>[...document.fonts].filter(x=>x.status=='loaded').length));
await p.screenshot({path:f.replace('.html','.jpg'),type:'jpeg',quality:90});await p.pdf({path:f.replace('.html','.pdf'),format:'A4',printBackground:true,preferCSSPageSize:true});await b.close()})()'''
pw = sys.argv[1] if len(sys.argv) > 1 else 'playwright'
subprocess.run(['node', '-e', JS, pw, f.as_posix()], check=True)
