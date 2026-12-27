"""Bảng giá theo thùng cho trại nuôi. Chạy: python bang-gia-trai-nuoi.py <đường dẫn playwright>
Bản 18 sản phẩm danh mục Sơn Hà (đang bán trên sàn, bỏ PRO ALGA NEW), 2 trang; đơn giá theo thùng = giá nét x 1,6; giá bán lẻ = giá nét x 3,5 (anh chốt 25/12); cuối trang ghi nhận thiết kế mẫu mã.
Giá nét đọc từ viec-nen/san/gia-net-noben.json (nội bộ, không commit). Tuyệt đối không in giá nét ra bảng.
Số trong 1 thùng theo SKU đang bán trên sàn (12/2026)."""
import base64, html, io, json, subprocess, sys
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parent
WEB = R.parent.parent / 'thuysannoben'
HE_SO, HE_SO_LE, NGAY = 1.6, 3.5, '25/12/2026'
BO = {'PROALGANEW'}  # chưa có mã số lưu hành trong DM Sơn Hà; bán lại thì xoá khỏi đây
ANH = WEB / 'brand/bo-nhan-T/sang/out-chuan/ANH-SAN-PHAM'
# KHOÁ (anh chốt 25/12/2026): sản phẩm dạng gói luôn dùng ảnh túi bạc dán nhãn decal, không dùng ảnh túi in. Dựng: sang/tach_tui_decal.py
DECAL = WEB / 'brand/bo-nhan-T/sang/out-chuan/ANH-TUI-DECAL'
MA_GOI = {'PROALGANEW': 'pro-alga-new', 'EDTA99': 'edta-99', 'BACPOWER': 'bacpower', 'PRAWNZYME': 'prawnzyme', 'BIOPREMIX': 'bio-premix', 'KIACTAT': 'kia-c-tat', 'PROAQ': 'pro-aq', 'PROZYM': 'prozym'}
# mã SKU: (tên, công dụng, quy cách, số/thùng); lời ghi nhẹ, không ghi trị bệnh
SP = {
 'SUPERAQUA80': ('SUPER AQUA 80', 'Làm sạch nguồn nước, ổn định môi trường ao', 'Chai 1 lít', 20),
 'VHGLUBENCOPRO': ('VH-GLUBENCO PRO', 'Làm sạch nguồn nước ao nuôi', 'Chai 1 lít', 20),
 'BENIQ': ('BEN IQ', 'Xử lý nguồn nước ao nuôi tôm, cá', 'Chai 1 lít', 20),
 'DEZOO': ('DE-ZOO', 'Hỗ trợ giảm tảo, ổn định màu nước', 'Chai 1 lít', 20),
 'PROALGANEW': ('PRO ALGA NEW', 'Hỗ trợ cắt tảo, giảm tảo trong nước ao nuôi', 'Gói 227 g', 30),
 'EDTA99': ('EDTA 99', 'Làm trong nước, giảm kim loại nặng', 'Gói 3 kg', 10),
 'BACPOWER': ('BACPOWER', 'Vi sinh làm sạch đáy ao', 'Gói 227 g', 30),
 'PRAWNZYME': ('PRAWNZYME', 'Vi sinh xử lý đáy ao, giảm khí độc', 'Gói 227 g', 30),
 'SUPERYUCCA': ('SUPER YUCCA', 'Chiết xuất Yucca, hấp thụ khí NH3', 'Chai 1 lít', 20),
 'BIOPREMIX': ('BIO PREMIX', 'Khoáng tạt ao, giúp tôm lột xác, cứng vỏ', 'Gói 5 kg', 6),
 'KIACTAT': ('KIA C TẠT', 'Vitamin C tạt ao, giúp tôm, cá giảm stress', 'Gói 5 kg', 6),
 'PROAQ': ('PRO AQ', 'Men vi sinh trộn thức ăn, hỗ trợ tiêu hóa', 'Gói 500 g', 30),
 'PROZYM': ('PROZYM', 'Enzyme trộn thức ăn, hỗ trợ hấp thu', 'Gói 500 g', 30),
 'AQUABIOTIC': ('AQUA BIOTIC', 'Men vi sinh nước, hỗ trợ tiêu hóa', 'Chai 1 lít', 20),
 'AMINOVIT': ('AMINOVIT', 'Đạm cá, acid amin, giúp tôm, cá ăn khỏe', 'Chai 1 lít', 20),
 'HEPALIVERFS': ('HEPALIVER-FS', 'Bổ sung Sorbitol, Methionine, Betaine', 'Chai 1 lít', 20),
 'HEPAPLUS': ('HEPAPLUS', 'Bổ sung Sorbitol, Methionine, Betaine', 'Chai 1 lít', 20),
 'PREMIXORA': ('PREMIX ORA', 'Khoáng trộn thức ăn, bổ sung K, Mg', 'Chai 1 lít', 20),
 'MEGACIDNEW': ('MEGA CID NEW', 'Acid hữu cơ trộn thức ăn, hỗ trợ tiêu hóa', 'Chai 500 ml', 30)}
NHOM = [('Xử lý nước, đáy ao và khoáng tạt', [s for s in list(SP)[:11] if s not in BO]), ('Trộn thức ăn', list(SP)[11:])]
NET = json.loads((R.parent.parent / 'viec-nen/san/gia-net-noben.json').read_text(encoding='utf8'))
assert all(s in NET for s in SP) and len(SP) == 19
CO = json.loads((WEB / 'content/company.json').read_text(encoding='utf8'))
e = html.escape
tien = lambda v: f'{v:,.0f}'.replace(',', '.')
def anh(p, h):
    im = Image.open(p).convert('RGBA'); im.thumbnail((h, h)); b = io.BytesIO(); im.save(b, 'PNG')
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
assert set(MA_GOI) == {s for s in SP if SP[s][2].startswith('Gói')}
def anh_sp(s): return DECAL / f'{MA_GOI[s]}.png' if s in MA_GOI else next(ANH.glob(f'{list(SP).index(s) + 1:02d}-*/1-*.png'))
def dong(s):
    ten, cd, qc, n = SP[s]; dv = qc.split()[0].lower(); net = NET[s]
    gia = f'<td class=g>{tien(net * HE_SO)}</td><td class=t><b>{tien(net * HE_SO * n)}</b>' if net else '<td class="g lh">Liên hệ</td><td class=t>'
    le = f'<td class=l>{tien(net * HE_SO_LE) if net else ""}</td>'
    return f'<tr><td class=a><img src="{anh(anh_sp(s), 260)}" alt=""></td><td><b>{e(ten)}</b><i>{e(cd)}</i></td><td class=q>{e(qc)}</td>{le}{gia}<i>thùng {n} {dv}</i></td></tr>'
def trang(nh):
    than = f'<tr class=n><th colspan=6>{e(nh[0])}</th></tr>' + ''.join(map(dong, nh[1]))
    return f'''<section><header><img src="{anh(WEB / 'public/images/brand/logo-noben.png', 260)}" alt="Noben"><div><h1>Bảng giá theo thùng</h1><p>Dành cho trại nuôi và bà con nuôi tôm, cá. Áp dụng từ {NGAY}.{' Đơn vị: đồng.' if NET else ''}</p></div></header>
<table><thead><tr><th></th><th>Sản phẩm</th><th>Quy cách</th><th class=p>Giá bán lẻ</th><th class=p>Đơn giá theo thùng</th><th class=p>{"Giá cả thùng" if NET else "Đóng thùng"}</th></tr></thead><tbody>{than}</tbody></table>
<p class=tk>Cần tư vấn sản phẩm, bà con nhắn Zalo {e(CO["zalo_display"])}</p>
<footer><p><b>{e(CO["legal"])}</b><br>{e(CO["address"])}</p><p style="text-align:right;white-space:nowrap"><b>Hotline {e(CO["hotline"])} · Zalo {e(CO["zalo_display"])}</b><br>thuysannoben.com</p></footer></section>'''
doc = f'''<!doctype html><html lang=vi><meta charset=utf-8><title>Bảng giá trại nuôi Noben</title>
<link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&display=swap"><style>
@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0}}section{{width:794px;height:1123px;break-after:page;overflow:hidden;padding:26px 42px;font:400 12px/1.4 'Be Vietnam Pro',Arial,sans-serif;color:#16323a;display:flex;flex-direction:column;background:#fff}}
header{{display:flex;align-items:center;gap:16px;border-bottom:2px solid #0b6b74;padding-bottom:10px}}header img{{height:68px}}h1{{font-size:26px;line-height:1.2;margin:0;color:#0b6b74}}header p{{margin:4px 0 0}}
table{{width:100%;border-collapse:collapse;margin-top:6px}}thead th{{font-size:11px;font-weight:600;text-align:left;padding:4px 6px;color:#4c666d}}.n th{{text-align:left;font-size:13px;font-weight:700;color:#0b6b74;padding:6px 6px 4px;background:#e9f4f4}}
td{{border-bottom:1px solid #dbe6e8;padding:3px 6px;vertical-align:middle}}td b{{display:block;font-size:14px;font-weight:600}}td i{{font-style:normal;font-size:11px;color:#4c666d;display:block}}
.a{{width:78px;text-align:center}}.a img{{height:68px;max-width:68px;object-fit:contain;display:block;margin:auto}}.q{{width:80px;white-space:nowrap}}.g,.t,.l,thead .p{{text-align:right!important;white-space:nowrap;font-variant-numeric:tabular-nums}}.g{{width:100px;font-size:16px;font-weight:700}}.t{{width:120px}}.l{{width:100px;font-size:16px;font-weight:600;color:#4c666d}}.t b{{font-size:16px;font-weight:700;color:#b3401d}}
.lh{{font-size:13px;font-weight:600;color:#0b6b74}}.tk{{margin-top:auto;margin-bottom:10px;background:#0b6b74;color:#fff;padding:10px 16px;font-size:16px;font-weight:600;text-align:center}}footer{{border-top:2px solid #0b6b74;padding-top:10px;display:flex;justify-content:space-between;gap:26px}}footer p{{margin:0}}footer b{{font-weight:600}}</style>
{''.join(map(trang, NHOM))}</html>'''
f = R / 'BANG-GIA-TRAI-NUOI-NOBEN.html'; f.write_text(doc, encoding='utf8')
JS = '''const{chromium}=require(process.argv[1]);(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:794,height:1123},deviceScaleFactor:2});
const f=process.argv[2];await p.goto('file:///'+f,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
console.log('cao',await p.evaluate(()=>document.documentElement.scrollHeight),'font',await p.evaluate(()=>[...document.fonts].filter(x=>x.status=='loaded').length));
await p.screenshot({path:f.replace('.html','.jpg'),fullPage:true,type:'jpeg',quality:90});await p.pdf({path:f.replace('.html','.pdf'),format:'A4',printBackground:true,preferCSSPageSize:true});await b.close()})()'''
pw = sys.argv[1] if len(sys.argv) > 1 else 'playwright'
subprocess.run(['node', '-e', JS, pw, f.as_posix()], check=True)
