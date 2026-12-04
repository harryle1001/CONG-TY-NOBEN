// Bộ 5 ảnh cho từng sản phẩm Noben (Shopee + TikTok Shop), 1200×1200.
// Màu chủ đạo Noben theo 60-30-10: xanh navy 60% · trắng ngà 30% · vàng Noben 10%.
// Số đo theo φ (chữ 16·26·42·68·110, khoảng cách 10·16·26·42·68·110, chia vùng 61.8/38.2) — không vẽ hình tỷ lệ vàng lên ảnh.
// 5 ảnh: 1 bìa · 2 bảng giá thùng · 3 công dụng · 4 thành phần & quy cách · 5 hướng dẫn sử dụng.
// Ảnh sản phẩm: sp3d/<slug>.png (nhãn mới; chai dán nhãn, túi bạc có sẵn dán decal). Giá: ../listings.json.
// Chạy: node san-pham.mjs [lọc-slug]   → out-san-pham/<slug>/1-bia.jpg … 5-huong-dan.jpg
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { pathToFileURL, fileURLToPath } from 'node:url';

const require = createRequire('D:/CLAUDE CODE/package.json');
const { chromium } = require('playwright');

const PHI = 1.61803;
const HERE = path.dirname(fileURLToPath(import.meta.url));
const WEB = 'D:/CLAUDE CODE/thuysannoben/public';
const OUT = path.join(HERE, 'out-san-pham');
const url = (p) => pathToFileURL(p).href;
const data = JSON.parse(fs.readFileSync(path.join(HERE, '..', 'listings.json'), 'utf8'));
const AR = JSON.parse(fs.readFileSync(path.join(HERE, 'sp3d', 'ar.json'), 'utf8'));
const ICON_D = fs.readFileSync('D:/CLAUDE CODE/thuysannoben/brand/logo/noben-logo-trang.svg', 'utf8').match(/<path[^>]* d="([^"]+)"/)[1];
const items = data.items.filter((i) => i.bac_gia.length > 1 && i.slug !== 'ben-iq' && AR[i.slug]);

const money = (n) => n.toLocaleString('de-DE');
const dv = (i) => (i.quy_cach.startsWith('Chai') ? 'chai' : 'gói');
const ten = (i) => i.ten.split(' Noben')[0].trim();
const qc = (i) => (i.quy_cach === '500 g' ? 'Gói 500 g' : i.quy_cach);
const MOTA = {
  'super-yucca': 'Hấp thu khí độc NH3 trong ao nuôi',
  bacpower: 'Vi sinh Bacillus làm sạch đáy ao',
  prawnzyme: 'Vi sinh Bacillus xử lý đáy ao, giảm khí NH3, H2S',
  'pro-aq': 'Lợi khuẩn trộn thức ăn, giúp tôm cá tiêu hóa tốt',
  prozym: 'Enzyme Amylase, Protease trộn thức ăn',
  'aqua-biotic': 'Lợi khuẩn Bacillus dạng nước trộn thức ăn',
  aminovit: 'Đạm cá, acid amin giúp tôm cá ăn khỏe',
  'hepaliver-fs': 'Bổ sung sorbitol, methionine, betaine',
};
const FOOT = 'Sản phẩm dùng trong nuôi trồng thủy sản';
const F = (w) => url(`${WEB}/fonts/${w}.woff2`);
const CSS = `
:root{--phi:${PHI};--navy:#0a2a63;--navy2:#14479a;--ivory:#F7F4EC;--gold:#f2a900;--goldL:#ffc20e;--goldP:#ffdb57;--ink:#0a2a63}
@font-face{font-family:PF;font-weight:400 900;src:url(${F('playfair-display-vietnamese-wght-normal')})}
@font-face{font-family:PF;font-weight:400 900;src:url(${F('playfair-display-latin-wght-normal')});unicode-range:U+0000-00FF,U+2013-2014,U+2022}
@font-face{font-family:BV;font-weight:400;src:url(${F('be-vietnam-pro-vietnamese-400-normal')})}
@font-face{font-family:BV;font-weight:500;src:url(${F('be-vietnam-pro-vietnamese-500-normal')})}
@font-face{font-family:BV;font-weight:600;src:url(${F('be-vietnam-pro-vietnamese-600-normal')})}
@font-face{font-family:BV;font-weight:700;src:url(${F('be-vietnam-pro-vietnamese-700-normal')})}
@font-face{font-family:BV;font-weight:400;src:url(${F('be-vietnam-pro-latin-400-normal')});unicode-range:U+0000-00FF}
@font-face{font-family:BV;font-weight:500;src:url(${F('be-vietnam-pro-latin-500-normal')});unicode-range:U+0000-00FF}
@font-face{font-family:BV;font-weight:600;src:url(${F('be-vietnam-pro-latin-600-normal')});unicode-range:U+0000-00FF}
@font-face{font-family:BV;font-weight:700;src:url(${F('be-vietnam-pro-latin-700-normal')});unicode-range:U+0000-00FF}
*{margin:0;padding:0;box-sizing:border-box}
.c{position:relative;overflow:hidden;width:1200px;height:1200px;font-family:BV,sans-serif;color:#fff;background:radial-gradient(90% 80% at 30% 40%,var(--navy2),var(--navy) 70%)}
.abs{position:absolute}
.pf{font-family:PF,serif;font-weight:800;line-height:1.08}
.sc{font-family:BV;font-weight:600;text-transform:uppercase;letter-spacing:.28em}
.gold{color:var(--goldL)}
.prod{position:absolute;filter:drop-shadow(0 26px 26px rgba(0,10,40,.5))}
.panel{position:absolute;background:var(--ivory);color:var(--ink)}
.frame{position:absolute;border:1.5px solid var(--gold)}
.pill{display:inline-block;border-radius:999px;font-weight:700}
.shadow{position:absolute;border-radius:50%;background:radial-gradient(closest-side,rgba(0,8,30,.55),transparent)}
`;
const page = (body) => `<!doctype html><html lang="vi"><head><meta charset="utf-8"><style>${CSS}</style></head><body><div class="c" id="c">${body}</div></body></html>`;
const logo = (h, word = '#fff') => `<div style="display:inline-flex;align-items:center;gap:${Math.round(h / PHI / 2)}px"><svg width="${h}" height="${h}" viewBox="0 0 512 512"><path fill="#f2a900" fill-rule="evenodd" d="${ICON_D}"/></svg><span class="pf" style="font-size:${Math.round(h / 1.15)}px;color:${word};line-height:1">Noben</span></div>`;
const orn = (w, col = '#f2a900') => `<svg width="${w}" height="16" viewBox="0 0 ${w} 16" style="display:block"><line x1="0" y1="8" x2="${w / 2 - 16}" y2="8" stroke="${col}" stroke-width="1.2"/><line x1="${w / 2 + 16}" y1="8" x2="${w}" y2="8" stroke="${col}" stroke-width="1.2"/><path d="M${w / 2} 1 L${w / 2 + 7} 8 L${w / 2} 15 L${w / 2 - 7} 8Z" fill="${col}"/></svg>`;
const prod = (i, h, cx, bottom, z = 2) => `<div class="shadow" style="left:${cx - h * AR[i.slug] * 0.7}px;width:${h * AR[i.slug] * 1.4}px;bottom:${bottom - 22}px;height:42px"></div><img class="prod" src="${url(path.join(HERE, 'sp3d', i.slug + '.png'))}" style="height:${h}px;left:${cx - (h * AR[i.slug]) / 2}px;bottom:${bottom}px;z-index:${z}">`;
const prodH = (i, maxH, maxW) => Math.min(maxH, maxW / AR[i.slug]);
const head = (n, title) => `
  <div class="abs" style="left:68px;top:68px">${logo(42)}</div>
  <div class="abs sc" style="right:68px;top:82px;font-size:16px;color:var(--goldL)">${n}/5 · ${title}</div>`;
const foot = (txt = `${FOOT} · Chat với shop để đặt số lượng lớn`) => `<div class="abs" style="left:0;right:0;bottom:0;height:68px;background:rgba(4,20,52,.9);border-top:1.5px solid var(--gold);display:flex;align-items:center;justify-content:center;font-size:18px;color:#cfdaf0">${txt}</div>`;
const tiers = (i) => { const le = i.bac_gia[0].don_gia; return i.bac_gia.map((t) => ({ ...t, pct: Math.round((1 - t.don_gia / le) * 100) })); };
const si = (i) => tiers(i).at(-1);
const sup = (x) => x.replace(/10\^(\d+)/g, '10<sup style="font-size:.6em">$1</sup>');
const fitName = (i, w) => Math.min(68, Math.floor(w / (Math.max(...ten(i).split(' ').map((p) => p.length)) * 0.74)));

// 1 — BÌA: sản phẩm lớn bên trái (61.8%), tên + huy hiệu giảm 33% bên phải (38.2%)
function bia(i) {
  const L = 742, h = prodH(i, 860, 600), t = si(i);
  return page(`
  <div class="panel" style="left:${L}px;top:0;right:0;bottom:68px"></div>
  <div class="frame" style="left:${L + 26}px;top:26px;right:26px;bottom:94px"></div>
  <div class="abs" style="left:68px;top:68px">${logo(52)}</div>
  ${prod(i, h, L / 2 + 20, 140)}
  <div class="abs" style="left:${L + 52}px;right:52px;top:110px;color:var(--ink)">
    <div class="sc" style="font-size:16px;color:#b98200">Giá sỉ theo thùng</div>
    <div class="pf" style="margin-top:16px;font-size:${fitName(i, 354)}px">${ten(i).split(' ').join('<br>')}</div>
    <div style="margin-top:16px;font-size:26px;font-weight:500;line-height:1.45">${MOTA[i.slug]}</div>
    <div style="margin:26px 0">${orn(354)}</div>
    <div style="font-size:22px;font-weight:600">${qc(i)}</div>
  </div>
  <div class="abs" style="left:${L + 52}px;right:52px;bottom:120px;color:var(--ink)">
    <div class="sc" style="font-size:13px;color:#5a6b8c;letter-spacing:.18em">Giá lẻ</div>
    <div class="pf" style="font-size:42px;color:#5a6b8c;text-decoration:line-through;text-decoration-thickness:2px">${money(tiers(i)[0].don_gia)} ₫</div>
    <div class="sc" style="margin-top:16px;font-size:13px;color:#b98200;letter-spacing:.18em">${t.ten}</div>
    <div class="pf" style="font-size:68px;font-weight:900">${money(t.don_gia)}<span style="font-family:BV;font-size:22px;font-weight:600"> ₫/${dv(i)}</span></div>
  </div>
  <div class="abs" style="left:${L - 110}px;top:${1200 - 68 - 600}px;width:220px;height:220px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffe27a,var(--goldL) 45%,var(--gold));box-shadow:0 16px 42px rgba(0,10,40,.45);display:flex;flex-direction:column;align-items:center;justify-content:center;color:var(--navy);text-align:center;transform:rotate(-8deg);z-index:5">
    <div class="sc" style="font-size:14px;letter-spacing:.14em">Mua theo thùng</div>
    <div class="pf" style="font-size:82px;font-weight:900;line-height:1">−${t.pct}%</div>
    <div style="font-size:14px;font-weight:600">${t.ten.replace('Thùng', 'thùng')}</div></div>
  ${foot('Chính hãng từ nhà sản xuất Noben · Đóng thùng nguyên kiện')}`);
}

// 2 — BẢNG GIÁ: hai thẻ giá lẻ / giá thùng, tiền tiết kiệm mỗi thùng
function gia(i) {
  const [le, t] = [tiers(i)[0], si(i)], u = dv(i), tk = (le.don_gia - t.don_gia) * t.so;
  const h = prodH(i, 560, 360);
  return page(`${head(2, 'Bảng giá')}
  <div class="abs" style="left:68px;top:178px;right:68px">
    <div class="pf" style="font-size:68px">${ten(i)} <span class="gold">giá thùng</span></div>
    <div style="margin-top:10px;font-size:22px;color:#cfdaf0">${qc(i)} · chọn phân loại thùng khi đặt hàng</div>
  </div>
  ${prod(i, h, 250, 120)}
  <div class="abs" style="left:470px;right:68px;top:400px;display:flex;flex-direction:column;gap:26px">
    <div class="panel" style="position:relative;padding:26px 42px;border-radius:16px">
      <div class="sc" style="font-size:16px;color:#5a6b8c">${le.ten}</div>
      <div class="pf" style="font-size:68px;margin-top:6px">${money(le.don_gia)}<span style="font-family:BV;font-size:22px;font-weight:500"> ₫/${u}</span></div>
    </div>
    <div style="position:relative;padding:26px 42px;border-radius:16px;background:linear-gradient(135deg,#ffe27a,var(--goldL) 50%,var(--gold));color:var(--navy);box-shadow:0 16px 42px rgba(0,10,40,.35)">
      <div style="display:flex;justify-content:space-between;align-items:center"><div class="sc" style="font-size:16px">${t.ten}</div><span class="pill" style="background:var(--navy);color:var(--goldP);font-size:22px;padding:4px 16px">−${t.pct}%</span></div>
      <div class="pf" style="font-size:110px;font-weight:900;line-height:1;margin-top:6px">${money(t.don_gia)}<span style="font-family:BV;font-size:26px;font-weight:600"> ₫/${u}</span></div>
      <div style="margin-top:10px;font-size:20px;font-weight:600">Cả thùng ${money(t.thanh_tien)} ₫ · tiết kiệm ${money(tk)} ₫</div>
    </div>
  </div>
  ${foot()}`);
}

// 3 — CÔNG DỤNG: danh sách lợi ích (bên trái 61.8%), sản phẩm trên đế ngà (bên phải)
function congDung(i) {
  const h = prodH(i, 640, 360);
  return page(`${head(3, 'Công dụng')}
  <div class="panel" style="left:742px;top:178px;right:68px;bottom:178px;border-radius:${195}px ${195}px 16px 16px"></div>
  ${prod(i, h, 742 + (1200 - 742 - 68) / 2, 230)}
  <div class="abs" style="left:68px;top:178px;width:620px">
    <div class="sc" style="font-size:16px;color:var(--goldL)">${ten(i)} · ${qc(i)}</div>
    <div class="pf" style="margin-top:16px;font-size:68px">Công dụng</div>
    <div style="margin:26px 0 42px">${orn(300)}</div>
    ${i.mo_ta.map((m, k) => `<div style="display:flex;gap:26px;margin-bottom:42px;align-items:flex-start">
      <div class="pf" style="flex:none;width:68px;height:68px;border-radius:50%;border:2px solid var(--gold);display:flex;align-items:center;justify-content:center;font-size:32px;color:var(--goldL)">${k + 1}</div>
      <div style="font-size:30px;font-weight:500;line-height:1.45;padding-top:6px">${m}</div></div>`).join('')}
  </div>
  ${foot()}`);
}

// 4 — THÀNH PHẦN & QUY CÁCH: bảng thành phần trên thẻ ngà, thông số đóng gói
function thanhPhan(i) {
  const h = prodH(i, 420, 300), t = si(i);
  const rows = i.thanh_phan.map((x) => { const k = x.indexOf(':'); let a = x.slice(0, k).trim(), b = x.slice(k + 1).trim(), n = ''; const m = b.match(/^(.*?)\s*\((.+)\)$/); if (m) { b = m[1]; n = m[2]; } return [a, sup(b), n]; });
  const spec = [['Quy cách', qc(i)], ['Đóng thùng', `${t.so} ${dv(i)}/thùng`], ['Bảo quản', 'Nơi khô, thoáng, tránh nắng'], ['Dùng cho', 'Tôm, cá nuôi']];
  return page(`${head(4, 'Thành phần')}
  <div class="abs" style="left:68px;top:178px;right:68px"><div class="pf" style="font-size:68px">Thành phần <span class="gold">&amp; quy cách</span></div></div>
  <div class="abs" style="left:68px;width:742px;top:300px;bottom:110px;display:flex;align-items:center"><div class="panel" style="position:relative;width:100%;border-radius:16px;padding:42px;font-size:1.1em">
    <div class="sc" style="font-size:16px;color:#b98200">${ten(i)} · trong ${i.quy_cach.startsWith('Chai') ? '1 lít' : '1 kg'}</div>
    <div style="margin-top:16px">${rows.map(([a, b, n]) => `<div style="padding:16px 0;border-bottom:1px solid #d9d2c0"><div style="display:flex;justify-content:space-between;gap:26px;font-size:24px"><div style="font-weight:500">${a}</div><div class="pf" style="font-size:26px;white-space:nowrap">${b}</div></div>${n ? `<div style="margin-top:6px;font-size:18px;color:#5a6b8c;font-style:italic">${n}</div>` : ''}</div>`).join('')}</div>
    <div style="margin-top:26px;display:grid;grid-template-columns:1fr 1fr;gap:16px 26px">${spec.map(([a, b]) => `<div><div class="sc" style="font-size:13px;color:#5a6b8c;letter-spacing:.18em">${a}</div><div style="font-size:22px;font-weight:600;margin-top:4px">${b}</div></div>`).join('')}</div>
  </div></div>
  ${prod(i, prodH(i, 620, 300), 742 + 68 + (1200 - 742 - 68 - 68) / 2 + 10, 160)}
  ${foot()}`);
}

// 5 — HƯỚNG DẪN SỬ DỤNG: các bước đánh số trên thẻ ngà lớn
function huongDan(i) {
  
  return page(`${head(5, 'Cách dùng')}
  <div class="abs" style="left:68px;top:178px;right:68px"><div class="pf" style="font-size:68px">Hướng dẫn <span class="gold">sử dụng</span></div>
    <div style="margin-top:10px;font-size:22px;color:#cfdaf0">${ten(i)} · ${qc(i)}</div></div>
  <div class="abs" style="left:68px;width:742px;top:330px;bottom:110px;display:flex;align-items:center"><div class="panel" style="position:relative;width:100%;border-radius:16px;padding:42px 42px 110px">
    ${i.cach_dung.map((c, k) => `<div style="display:flex;gap:26px;align-items:flex-start;margin-bottom:26px;max-width:658px">
      <div style="flex:none;width:52px;height:52px;border-radius:50%;background:var(--navy);color:var(--goldL);display:flex;align-items:center;justify-content:center;font-family:PF;font-weight:800;font-size:26px">${k + 1}</div>
      <div style="font-size:30px;font-weight:500;line-height:1.5;padding-top:4px">${c}</div></div>`).join('')}
    <div class="abs" style="left:42px;right:42px;bottom:26px;font-size:16px;color:#5a6b8c">Đọc kỹ hướng dẫn trên bao bì trước khi dùng. Đậy kín sau khi sử dụng, để xa tầm tay trẻ em.</div>
  </div></div>
  ${prod(i, prodH(i, 620, 300), 742 + 68 + (1200 - 742 - 68 - 68) / 2 + 10, 160, 3)}
  ${foot()}`);
}

const SLOTS = [['1-bia', bia], ['2-bang-gia', gia], ['3-cong-dung', congDung], ['4-thanh-phan', thanhPhan], ['5-huong-dan', huongDan]];
const only = process.argv[2];
const browser = await chromium.launch();
const pg = await browser.newPage({ viewport: { width: 1200, height: 1200 }, deviceScaleFactor: 1 });
for (const i of items) {
  if (only && !i.slug.includes(only)) continue;
  const dir = path.join(OUT, i.slug); fs.mkdirSync(dir, { recursive: true });
  for (const [name, fn] of SLOTS) {
    const f = path.join(dir, name + '.html');
    fs.writeFileSync(f, fn(i));
    await pg.goto(url(f)); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(300);
    await pg.locator('#c').screenshot({ path: path.join(dir, name + '.jpg'), type: 'jpeg', quality: 93 });
    fs.unlinkSync(f);
  }
  console.log('ok', i.slug);
}
await browser.close();
