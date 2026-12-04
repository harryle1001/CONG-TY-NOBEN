// Bộ banner "Giá sỉ theo thùng" Noben cho Shopee + TikTok Shop — bản "Quý tộc".
// Tông ấm 60-30-10: 60% nền (ngà hoặc đỏ rượu vang) · 30% màu đối (vang/ngà) · 10% vàng kim.
// Mỗi ảnh một ý tưởng riêng (thiệp mời, phòng trưng bày, bìa tạp chí, vòm cửa, thực đơn, chứng thư,
// thẻ treo, huy chương, khung tranh, chữ lớn, xoắn ốc vàng) nhưng cùng màu, cùng chữ → một bộ.
// Mọi số đo theo φ: chữ 10·16·26·42·68·110·178, khoảng cách 6·10·16·26·42·68·110, chia vùng 61.8/38.2.
// Bản cũ (tông navy): ban-cu/build-v1-navy.mjs
// Chạy: node build.mjs [lọc-tên]   (PLAYWRIGHT_BROWSERS_PATH=D:\ai-cache\ms-playwright)
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { pathToFileURL, fileURLToPath } from 'node:url';

const require = createRequire('D:/CLAUDE CODE/package.json');
const { chromium } = require('playwright');

const PHI = 1.61803;
const HERE = path.dirname(fileURLToPath(import.meta.url));
const WEB = 'D:/CLAUDE CODE/thuysannoben/public';
const OUT = path.join(HERE, 'out');
fs.mkdirSync(OUT, { recursive: true });

const data = JSON.parse(fs.readFileSync(path.join(HERE, '..', 'listings.json'), 'utf8'));
const url = (p) => pathToFileURL(p).href;
// Biểu tượng Noben (chỉ phần hình thoi); KHÔNG dùng lockup có dòng "THUỐC THỦY SẢN" (từ cấm trên sàn).
const ICON_D = fs.readFileSync('D:/CLAUDE CODE/thuysannoben/brand/logo/noben-logo-trang.svg', 'utf8').match(/<path[^>]* d="([^"]+)"/)[1];
const POND = url(`${WEB}/images/minh-hoa/quat-nuoc-giua-ao-1600.webp`);
const POND2 = url(`${WEB}/images/minh-hoa/ao-tom-nhieu-quat-1600.webp`);
// Ảnh 3D sản phẩm với NHÃN MỚI (bộ chuẩn bo-nhan-T/sang/out-chuan): chai 1 lít dán nhãn, túi bạc có sẵn dán decal mặt trước.
// Dựng: ALPHA=1 node noben3d.js / pouch3d.js (xem README.md cạnh file này) → sp3d/<slug>.png + sp3d/ar.json
const cut = (slug) => url(path.join(HERE, 'sp3d', slug + '.png'));
const AR = JSON.parse(fs.readFileSync(path.join(HERE, 'sp3d', 'ar.json'), 'utf8'));

// Chỉ sản phẩm có bậc giá thùng; bỏ BEN IQ (PVP Iodine, cùng nhóm VH-DIO 99 không đưa lên sàn).
const items = data.items.filter((i) => i.bac_gia.length > 1 && i.slug !== 'ben-iq');

const money = (n) => n.toLocaleString('de-DE');
const donVi = (i) => (i.quy_cach.startsWith('Chai') ? 'chai' : 'gói');
const tenNgan = (i) => i.ten.split(' Noben')[0].trim();
const quyCach = (i) => (i.quy_cach === '500 g' ? 'Gói 500 g' : i.quy_cach);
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
const rows = (i) => {
  const le = i.bac_gia[0].don_gia, dv = donVi(i);
  return i.bac_gia.map((t, k) => ({
    lbl: t.ten.replace(/gói/g, dv).replace('2 thùng ', '2 thùng · '),
    price: money(t.don_gia), unit: dv,
    pct: Math.floor((1 - t.don_gia / le) * 100),
    best: k === i.bac_gia.length - 1,
  }));
};
const maxSave = Math.max(...items.map((i) => rows(i).at(-1).pct));
const minBy = (f) => money(Math.min(...items.filter(f).map((i) => i.bac_gia.at(-1).don_gia)));
const tuChai = minBy((i) => donVi(i) === 'chai'), tuHu = minBy((i) => i.quy_cach === '500 g'), tuGoi = minBy((i) => i.quy_cach === 'Gói 227 g');
const FOOT = 'Sản phẩm dùng trong nuôi trồng thủy sản';

const F = (w) => url(`${WEB}/fonts/${w}.woff2`);
const CSS = `
:root{--phi:${PHI};--ivory:#F4ECDF;--ivory2:#E9DCC6;--wine:#5B1B20;--wineD:#3A1013;--gold:#C9A45C;--goldL:#EBD49A;--goldD:#9A773A;--ink:#3A1013}
@font-face{font-family:PF;font-weight:400 900;src:url(${F('playfair-display-vietnamese-wght-normal')})}
@font-face{font-family:PF;font-weight:400 900;src:url(${F('playfair-display-latin-wght-normal')});unicode-range:U+0000-00FF,U+2013-2014,U+2022}
@font-face{font-family:BV;font-weight:400;src:url(${F('be-vietnam-pro-vietnamese-400-normal')})}
@font-face{font-family:BV;font-weight:500;src:url(${F('be-vietnam-pro-vietnamese-500-normal')})}
@font-face{font-family:BV;font-weight:600;src:url(${F('be-vietnam-pro-vietnamese-600-normal')})}
@font-face{font-family:BV;font-weight:400;src:url(${F('be-vietnam-pro-latin-400-normal')});unicode-range:U+0000-00FF}
@font-face{font-family:BV;font-weight:500;src:url(${F('be-vietnam-pro-latin-500-normal')});unicode-range:U+0000-00FF}
@font-face{font-family:BV;font-weight:600;src:url(${F('be-vietnam-pro-latin-600-normal')});unicode-range:U+0000-00FF}
*{margin:0;padding:0;box-sizing:border-box}
.c{position:relative;overflow:hidden;font-family:BV,sans-serif;color:var(--ink);background:var(--ivory)}
.abs{position:absolute}
.pf{font-family:PF,serif;font-weight:800;line-height:1.05;letter-spacing:-.005em}
.sc{font-family:BV;font-weight:600;text-transform:uppercase;letter-spacing:.32em}
.foil{background:linear-gradient(120deg,#9A773A 0%,#EBD49A 28%,#B8914A 50%,#F3E2B4 72%,#9A773A 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.foilbg{background:linear-gradient(135deg,#9A773A 0%,#EBD49A 30%,#B8914A 55%,#F3E2B4 78%,#A9853F 100%)}
.prod{position:absolute;filter:drop-shadow(0 26px 26px rgba(30,8,8,.42))}
.sepia{position:absolute;inset:0;background-size:cover;background-position:center;filter:sepia(.85) saturate(.7) brightness(1.05) contrast(.9)}
.lead{flex:1;border-bottom:1.5px dotted currentColor;opacity:.45;margin:0 10px;transform:translateY(-8px)}
.pill{display:inline-block;border-radius:999px;font-family:BV;font-weight:600;letter-spacing:.04em}
.plinth{position:absolute;border-radius:50%}
`;
const page = (w, h, body, bg = 'var(--ivory)') => `<!doctype html><html lang="vi"><head><meta charset="utf-8"><style>${CSS}</style></head><body><div class="c" id="c" style="width:${w}px;height:${h}px;background:${bg}">${body}</div></body></html>`;

// ---------- mảnh dùng chung ----------
const logo = (h, mark = 'var(--gold)', word = 'var(--wine)') =>
  `<div style="display:inline-flex;align-items:center;gap:${Math.round(h / PHI / 2)}px"><svg width="${h}" height="${h}" viewBox="0 0 512 512" style="display:block"><path fill="${mark.replace(/var\(--(\w+)\)/, (_, v) => ({ gold: '#C9A45C', ivory: '#F4ECDF', wine: '#5B1B20' })[v])}" fill-rule="evenodd" d="${ICON_D}"/></svg><span class="pf" style="font-size:${Math.round(h / 1.15)}px;color:${word};line-height:1">Noben</span></div>`;
const orn = (w, col = 'var(--gold)') =>
  `<svg width="${w}" height="16" viewBox="0 0 ${w} 16" style="display:block"><line x1="0" y1="8" x2="${w / 2 - 16}" y2="8" stroke="${col}" stroke-width="1.2"/><line x1="${w / 2 + 16}" y1="8" x2="${w}" y2="8" stroke="${col}" stroke-width="1.2"/><path d="M${w / 2} 1 L${w / 2 + 7} 8 L${w / 2} 15 L${w / 2 - 7} 8Z" fill="${col}"/><circle cx="${w / 2 - 12}" cy="8" r="2" fill="${col}"/><circle cx="${w / 2 + 12}" cy="8" r="2" fill="${col}"/></svg>`;
const img = (slug, h, left, bottom, z = 1) => `<img class="prod" src="${cut(slug)}" style="height:${h}px;left:${left}px;bottom:${bottom}px;z-index:${z}">`;
const imgC = (slug, h, cx, bottom, z = 1) => img(slug, h, cx - (h * AR[slug]) / 2, bottom, z);
const row = (cx, base, list, gap = -42) => {
  const ws = list.map(([s, h]) => h * AR[s]);
  let x = cx - (ws.reduce((a, b) => a + b, 0) + gap * (list.length - 1)) / 2;
  return list.map(([s, h, z = 1], k) => { const o = img(s, h, x, base, z); x += ws[k] + gap; return o; }).join('');
};
// huy hiệu vàng "tiết kiệm đến 12%"
const seal = (d, style, ink = 'var(--wineD)') => `<div class="abs foilbg" style="${style};width:${d}px;height:${d}px;border-radius:50%;box-shadow:0 10px 26px rgba(40,10,10,.35);display:flex;align-items:center;justify-content:center;transform:rotate(-8deg);z-index:6">
  <div style="width:${d - 16}px;height:${d - 16}px;border-radius:50%;border:1.5px solid rgba(58,16,19,.45);display:flex;flex-direction:column;align-items:center;justify-content:center;color:${ink};text-align:center">
    <div class="sc" style="font-size:${Math.round(d / 13)}px;letter-spacing:.12em">Tiết kiệm đến</div>
    <div class="pf" style="font-size:${Math.round(d / 2.6)}px;font-weight:900;line-height:1">${maxSave}%</div>
    <div class="sc" style="font-size:${Math.round(d / 15)}px;letter-spacing:.12em">khi mua thùng</div></div></div>`;
// dòng thực đơn: nhãn …… giá
const menu = (rs, { col = 'var(--ink)', price = 'var(--wine)', fs = 26, fp = 42, best = 'var(--goldD)', gap = 16, light = true } = {}) =>
  `<div style="display:flex;flex-direction:column;gap:${gap}px">${rs.map((r) => `
   <div style="display:flex;align-items:baseline;color:${col}">
     <div style="font-size:${fs}px;font-weight:${r.best ? 600 : 500};white-space:nowrap">${r.lbl}${r.pct ? ` <span class="pill" style="font-size:${Math.round(fs * .62)}px;padding:2px 10px;margin-left:6px;vertical-align:middle;background:${r.best ? 'var(--wine)' : 'transparent'};color:${r.best ? 'var(--goldL)' : best};border:1px solid ${r.best ? 'var(--gold)' : best}">−${r.pct}%</span>` : ''}</div>
     <div class="lead"></div>
     <div class="pf ${r.best && !light ? 'foil' : ''}" style="font-size:${r.best ? Math.round(fp * 1.25) : fp}px;${r.best ? (light ? 'color:var(--wine);font-weight:900;box-shadow:inset 0 -6px 0 rgba(201,164,92,.55)' : '') : `color:${price}`};white-space:nowrap">${r.price}<span style="font-family:BV;font-weight:500;font-size:${Math.round(fp * .42)}px;${r.best ? 'color:var(--goldD)' : ''}"> ₫/${r.unit}</span></div>
   </div>`).join('')}</div>`;
// cột giá (nhãn trên, giá dưới)
const cols = (rs, { lab = 'var(--ivory)', pr = 'var(--goldL)', fl = 16, fp = 42, note = true, light = false } = {}) =>
  `<div style="display:flex;justify-content:space-around;text-align:center">${rs.map((r) => `<div><div class="sc" style="font-size:${fl}px;letter-spacing:.14em;color:${lab}">${r.lbl}</div><div class="pf ${r.best && !light ? 'foil' : ''}" style="font-size:${r.best ? Math.round(fp * 1.2) : fp}px;${r.best ? (light ? 'color:var(--wine);font-weight:900;box-shadow:inset 0 -6px 0 rgba(201,164,92,.55)' : '') : `color:${pr}`};margin-top:6px;white-space:nowrap">${r.price}<span style="font-family:BV;font-size:${Math.round(fp * .45)}px;font-weight:500"> ₫</span></div>${note ? `<div style="font-size:${fl}px;color:${lab};opacity:.75;margin-top:4px">${r.pct ? `tiết kiệm ${r.pct}%` : 'giá lẻ'}</div>` : ''}</div>`).join('')}</div>`;
const fromPrices = (lab, fl, fp) => cols([
  { lbl: 'Chai 1 lít từ', price: tuChai, best: true },
  { lbl: 'Gói 500 g từ', price: tuHu, best: true },
  { lbl: 'Gói 227 g từ', price: tuGoi, best: true },
], { lab, fl, fp, note: false });

// =====================================================================================
// 1) THIỆP MỜI — banner ngang 1200×600. Ngà 61.8% | vang 38.2%, khung chỉ vàng.
function hero2x1() {
  const W = 1200, H = 600, L = 742;
  return page(W, H, `
  <div class="abs" style="left:${L}px;top:0;right:0;bottom:0;background:radial-gradient(120% 90% at 50% 70%,var(--wine),var(--wineD))"></div>
  <div class="abs" style="inset:16px;border:1.5px solid var(--gold)"></div><div class="abs" style="inset:22px;border:.8px solid var(--gold);opacity:.6"></div>
  <div class="abs" style="left:68px;top:42px;width:${L - 136}px">
    ${logo(36)}
    <div class="sc" style="margin-top:26px;font-size:13px;color:var(--goldD)">Noben trân trọng gửi tới nhà nuôi</div>
    <div class="pf" style="margin-top:10px;font-size:68px;color:var(--wine)">Ưu đãi giá sỉ</div>
    <div class="pf foil" style="font-size:68px">theo thùng</div>
    <div style="margin:16px 0">${orn(300)}</div>
    ${menu([{ lbl: 'Chai 1 lít · chỉ từ', price: tuChai, unit: 'chai' }, { lbl: 'Gói 500 g · chỉ từ', price: tuHu, unit: 'gói' }, { lbl: 'Gói 227 g · chỉ từ', price: tuGoi, unit: 'gói' }], { fs: 16, fp: 26, gap: 10 })}
    <div class="sc" style="margin-top:16px;font-size:13px;color:var(--wine);letter-spacing:.22em">Chọn phân loại thùng khi đặt hàng</div><div style="margin-top:6px;font-size:13px;color:var(--goldD)">${FOOT}</div>
  </div>
  <div class="plinth" style="left:${L + 42}px;width:${W - L - 84}px;bottom:42px;height:42px;background:radial-gradient(closest-side,rgba(0,0,0,.5),transparent)"></div>
  <div class="plinth" style="left:${L + 52}px;width:${W - L - 104}px;bottom:52px;height:26px;border:1.2px solid var(--gold);opacity:.7"></div>
  ${row(L + (W - L) / 2, 62, [['aminovit', 290, 1], ['super-yucca', 350, 2], ['hepaliver-fs', 290, 1]], 16)}
  ${seal(136, `left:${L - 68}px;top:42px`)}
  `);
}

// 2) PHÒNG TRƯNG BÀY — vuông 1080×1080. Vang 60% · vòm ngà 30% · vàng 10%.
function heroSquare() {
  const S = 1080, aw = Math.round(S / PHI), ax = (S - aw) / 2, at = Math.round(S / PHI / PHI) + 26;
  return page(S, S, `
  <div class="abs" style="inset:0;background:radial-gradient(90% 70% at 50% 35%,var(--wine),var(--wineD) 75%)"></div>
  <div class="abs" style="inset:0;opacity:.07;background:repeating-linear-gradient(90deg,var(--goldL) 0 1px,transparent 1px 26px)"></div>
  <div class="abs" style="left:0;right:0;top:68px;text-align:center">
    <div style="display:flex;justify-content:center">${logo(42, 'var(--gold)', 'var(--ivory)')}</div>
    <div class="sc" style="margin-top:26px;font-size:16px;color:var(--goldL)">Bộ sưu tập ưu đãi mua thùng</div>
    <div class="pf" style="margin-top:10px;font-size:110px;color:var(--ivory);line-height:1">Giá sỉ <span class="foil">theo thùng</span></div>
  </div>
  <div class="abs" style="left:${ax - 10}px;top:${at - 10}px;width:${aw + 20}px;bottom:58px;border-radius:${(aw + 20) / 2}px ${(aw + 20) / 2}px 0 0;border:2px solid var(--gold)"></div>
  <div class="abs" style="left:${ax}px;top:${at}px;width:${aw}px;bottom:68px;border-radius:${aw / 2}px ${aw / 2}px 0 0;overflow:hidden;background:var(--ivory)">
    <div class="sepia" style="background-image:url(${POND});opacity:.22"></div>
    <div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(244,236,223,.2),rgba(244,236,223,.9) 70%)"></div>
  </div>
  <div class="plinth" style="left:${ax + 42}px;width:${aw - 84}px;bottom:176px;height:42px;background:radial-gradient(closest-side,rgba(60,20,10,.45),transparent)"></div>
  ${row(S / 2, 196, [['bacpower', 214, 1], ['aminovit', 290, 2], ['super-yucca', 336, 3], ['hepaliver-fs', 290, 2], ['prozym', 228, 1]], 2)}
  <div class="abs" style="left:${ax}px;width:${aw}px;bottom:68px;height:118px;background:var(--wineD);border-top:2px solid var(--gold);padding-top:16px">${fromPrices('var(--ivory)', 13, 32)}</div>
  <div class="sc abs" style="left:0;right:0;bottom:26px;text-align:center;font-size:12px;color:var(--goldL);letter-spacing:.24em">${FOOT}</div>
  ${seal(150, `left:${ax + aw - 110}px;top:${at - 30}px`)}
  `, 'var(--wineD)');
}

// 3) BÌA TẠP CHÍ — dọc 1080×1920. Ngà 60% · vòng tròn + dải vang 30% · vàng 10%.
function heroVertical() {
  const W = 1080, H = 1920, d = Math.round(W / PHI), cy = 1190, band = 330;
  return page(W, H, `
  <div class="abs" style="left:68px;right:68px;top:68px;text-align:center">
    <div class="pf" style="font-size:178px;font-weight:900;color:var(--wine);letter-spacing:.06em;line-height:1">NOBEN</div>
    <div style="display:flex;align-items:center;gap:16px;margin-top:16px"><div style="flex:1;height:1.5px;background:var(--gold)"></div><div class="sc" style="font-size:16px;color:var(--goldD);letter-spacing:.28em">Ấn bản ưu đãi · Tháng 12</div><div style="flex:1;height:1.5px;background:var(--gold)"></div></div>
    <div class="sc" style="margin-top:68px;font-size:26px;color:var(--goldD)">Dành cho nhà nuôi mua số lượng</div>
    <div class="pf" style="margin-top:16px;font-size:178px;color:var(--wine);line-height:.95">Giá sỉ</div>
    <div class="pf foil" style="font-size:150px;line-height:1.05">theo thùng</div>
  </div>
  <div class="abs" style="left:${(W - d) / 2 - 16}px;top:${cy - d / 2 - 16}px;width:${d + 32}px;height:${d + 32}px;border-radius:50%;border:1.5px solid var(--gold)"></div>
  <div class="abs" style="left:${(W - d) / 2}px;top:${cy - d / 2}px;width:${d}px;height:${d}px;border-radius:50%;background:radial-gradient(circle at 50% 35%,var(--wine),var(--wineD))"></div>
  ${row(W / 2, H - (cy + d / 2) + 42, [['aminovit', 500, 1], ['super-yucca', 600, 3], ['hepaliver-fs', 500, 1]], 26)}
  ${seal(200, `left:${W / 2 + d / 2 - 150}px;top:${cy - d / 2 - 40}px`)}
  <div class="abs" style="left:0;right:0;bottom:0;height:${band}px;background:var(--wineD);border-top:2px solid var(--gold);padding:42px 42px 0">
    ${fromPrices('var(--ivory)', 16, 52)}
    <div class="sc" style="margin-top:26px;text-align:center;font-size:16px;color:var(--goldL);letter-spacing:.24em">Chọn phân loại thùng khi đặt hàng</div>
    <div style="margin-top:10px;text-align:center;font-size:16px;color:var(--ivory2);opacity:.8">${FOOT}</div>
  </div>
  `);
}

// =====================================================================================
// Ảnh giá từng sản phẩm 1200×1200 — mỗi mã một ý tưởng.
const S = 1200;
const head = (i, col = 'var(--wine)', sub = 'var(--goldD)', fs = 68) => `
  <div class="sc" style="font-size:16px;color:${sub}">Giá sỉ theo thùng</div>
  <div class="pf" style="margin-top:10px;font-size:${fs}px;color:${col}">${tenNgan(i)}</div>
  <div style="margin-top:10px;font-size:22px;font-weight:500;color:${col};opacity:.85">${quyCach(i)} · ${MOTA[i.slug]}</div>`;
const footLine = (col, left = 68, bottom = 42, center = false, fs = 16) => `<div class="abs" style="left:${left}px;right:${center ? left : 68}px;bottom:${bottom}px;font-size:${fs}px;color:${col};${center ? 'text-align:center' : ''};letter-spacing:.04em">${FOOT} · Chat với shop để đặt số lượng lớn</div>`;
const shadow = (cx, w, top) => `<div class="plinth" style="left:${cx - w / 2}px;width:${w}px;top:${top}px;height:42px;background:radial-gradient(closest-side,rgba(30,8,8,.5),transparent);z-index:1"></div>`;

// A. VÒM CỬA (super-yucca): ngà 60 · vòm vang 30 · vàng 10
function cardArch(i) {
  const aw = 520, ax = 68, at = 110, base = 150, h = 742;
  return page(S, S, `
  <div class="abs" style="left:${ax - 12}px;top:${at - 12}px;width:${aw + 24}px;bottom:98px;border-radius:${(aw + 24) / 2}px ${(aw + 24) / 2}px 0 0;border:1.5px solid var(--gold)"></div>
  <div class="abs" style="left:${ax}px;top:${at}px;width:${aw}px;bottom:110px;border-radius:${aw / 2}px ${aw / 2}px 0 0;overflow:hidden;background:radial-gradient(circle at 50% 30%,var(--wine),var(--wineD))">
    <div class="sepia" style="background-image:url(${POND});opacity:.16;mix-blend-mode:screen"></div></div>
  ${shadow(ax + aw / 2, 420, S - base - 26)}
  ${imgC(i.slug, h, ax + aw / 2, base, 2)}
  <div class="abs" style="left:650px;right:68px;top:110px">
    ${logo(42)}
    <div style="margin-top:68px">${head(i, 'var(--wine)', 'var(--goldD)', 68)}</div>
    <div style="margin:26px 0">${orn(482)}</div>
    ${menu(rows(i), { fs: 22, fp: 42, gap: 26 })}
  </div>
  ${footLine('var(--goldD)', 650, 42, false, 14)}
  `);
}

// B. THỰC ĐƠN (bacpower): vang 60 · thẻ ngà 30 · vàng 10
function cardMenu(i) {
  const cw = 742, cx = (S - cw) / 2, ct = 470, ph = 520, base = S - ct - 150;
  return page(S, S, `
  <div class="abs" style="inset:0;background:radial-gradient(80% 60% at 50% 30%,var(--wine),var(--wineD))"></div>
  <div class="abs" style="left:42px;top:42px">${logo(42, 'var(--gold)', 'var(--ivory)')}</div>
  <div class="sc abs" style="right:42px;top:58px;font-size:16px;color:var(--goldL)">Giá sỉ theo thùng</div>
  <div class="abs" style="left:${cx}px;top:${ct}px;width:${cw}px;bottom:68px;background:var(--ivory);box-shadow:0 26px 68px rgba(0,0,0,.35)">
    <div class="abs" style="inset:16px;border:1.5px solid var(--gold)"></div><div class="abs" style="inset:22px;border:.8px solid var(--gold);opacity:.6"></div>
    <div class="abs" style="left:68px;right:68px;top:178px;text-align:center">
      <div class="pf" style="font-size:68px;color:var(--wine)">${tenNgan(i)}</div>
      <div style="margin-top:10px;font-size:22px;font-weight:500;color:var(--ink)">${quyCach(i)} · ${MOTA[i.slug]}</div>
      <div style="margin:26px auto;width:420px">${orn(420)}</div>
      <div style="text-align:left">${menu(rows(i), { fs: 22, fp: 42, gap: 26 })}</div>
    </div>
    ${footLine('var(--goldD)', 42, 42, true, 14)}
  </div>
  ${shadow(S / 2, 380, S - base - 26)}
  ${imgC(i.slug, ph, S / 2, base, 2)}
  `, 'var(--wineD)');
}

// C. CHỨNG THƯ (prawnzyme): ngà 61.8% trên · dải vang 38.2% dưới · khung + dấu vàng
function cardCert(i) {
  const split = Math.round(S / PHI), base = S - split - 96;
  const b = rows(i).at(-1);
  return page(S, S, `
  <div class="abs" style="left:0;right:0;top:${split}px;bottom:0;background:linear-gradient(180deg,var(--wine),var(--wineD))"></div>
  <div class="abs" style="inset:26px;border:2px solid var(--gold)"></div><div class="abs" style="inset:36px;border:.8px solid var(--gold);opacity:.7"></div>
  ${[[26, 26], [S - 26, 26], [26, S - 26], [S - 26, S - 26]].map(([x, y]) => `<div class="abs foilbg" style="left:${x - 10}px;top:${y - 10}px;width:20px;height:20px;transform:rotate(45deg)"></div>`).join('')}
  <div class="abs" style="left:0;right:0;top:78px;text-align:center">
    <div style="display:flex;justify-content:center">${logo(42)}</div>
    <div class="sc" style="margin-top:26px;font-size:16px;color:var(--goldD)">Chứng thư ưu đãi mua thùng</div>
    <div class="pf" style="margin-top:10px;font-size:110px;color:var(--wine)">${tenNgan(i)}</div>
    <div style="margin:10px auto 0;font-size:22px;font-weight:500">${quyCach(i)} · ${MOTA[i.slug]}</div>
    <div style="margin:26px auto 0;width:420px">${orn(420)}</div>
  </div>
  ${shadow(320, 380, S - base - 26)}
  ${imgC(i.slug, 500, 320, base, 2)}
  <div class="abs" style="left:600px;right:110px;top:${split + 110}px">${menu(rows(i), { col: 'var(--ivory)', price: 'var(--goldL)', best: 'var(--goldL)', fs: 22, fp: 42, gap: 26, light: false })}</div>
  ${footLine('var(--goldL)', 68, 58, true, 14)}
  <div class="abs" style="left:${S - 330}px;top:${split - 130}px;width:200px;height:200px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#7a2a2e,var(--wineD));box-shadow:0 10px 26px rgba(0,0,0,.4);display:flex;align-items:center;justify-content:center;transform:rotate(-10deg)">
    <div style="width:172px;height:172px;border-radius:50%;border:2px dashed var(--gold);display:flex;flex-direction:column;align-items:center;justify-content:center;color:var(--goldL);text-align:center">
      <div class="sc" style="font-size:13px;letter-spacing:.12em">${b.lbl}</div><div class="pf" style="font-size:52px;line-height:1">−${b.pct}%</div><div class="sc" style="font-size:11px;letter-spacing:.16em">Noben</div></div></div>
  `);
}

// D. THẺ TREO (pro-aq): vang sẫm 60 · thẻ ngà 30 · dây + chữ vàng 10
function cardTag(i) {
  const tx = 560, tw = 560, tt = 168, th = 900, base = 168;
  return page(S, S, `
  <div class="abs" style="inset:0;background:var(--wineD)"></div>
  <div class="abs" style="inset:0;opacity:.1;background:repeating-linear-gradient(45deg,var(--goldL) 0 1px,transparent 1px 16px)"></div>
  <div class="abs" style="left:68px;top:68px">${logo(42, 'var(--gold)', 'var(--ivory)')}</div>
  <svg class="abs" style="left:0;top:0" width="${S}" height="${S}"><path d="M${tx + tw / 2} ${tt + 68} C ${tx + tw / 2 - 40} 80, ${tx + 120} 10, ${tx + 40} -10" stroke="#C9A45C" stroke-width="3" fill="none"/></svg>
  <div class="abs" style="left:${tx}px;top:${tt}px;width:${tw}px;height:${th}px;transform:rotate(3deg);transform-origin:50% 0;filter:drop-shadow(0 26px 42px rgba(0,0,0,.45))">
    <div class="abs" style="inset:0;background:var(--ivory);clip-path:polygon(16% 0,84% 0,100% 10%,100% 100%,0 100%,0 10%)"></div>
    <div class="abs" style="left:${tw / 2 - 16}px;top:52px;width:32px;height:32px;border-radius:50%;background:var(--wineD);box-shadow:0 0 0 5px var(--gold)"></div>
    <div class="abs" style="left:42px;right:42px;top:142px;text-align:center">${head(i, 'var(--wine)', 'var(--goldD)', 68)}
      <div style="margin:26px auto;width:380px">${orn(380)}</div>
      <div style="text-align:left">${menu(rows(i), { fs: 22, fp: 42, gap: 26 })}</div></div>
    <div class="abs" style="left:42px;right:42px;bottom:42px;text-align:center;font-size:14px;color:var(--goldD)">${FOOT}<br>Chat với shop để đặt số lượng lớn</div>
  </div>
  ${shadow(300, 400, S - base - 26)}
  ${imgC(i.slug, 600, 300, base, 2)}
  `, 'var(--wineD)');
}

// E. HUY CHƯƠNG (prozym): ngà 60 · đĩa tròn vang 30 · vòng chữ vàng 10
function cardMedal(i) {
  const d = 742, cx = S / 2, cy = 500, r = d / 2, ph = 500, base = S - cy - 200;
  const ring = `${tenNgan(i)} · GIÁ SỈ THEO THÙNG · NOBEN · `;
  return page(S, S, `
  <div class="abs" style="left:68px;top:68px">${logo(42)}</div>
  <div class="sc abs" style="right:68px;top:84px;font-size:16px;color:var(--goldD)">${quyCach(i)}</div>
  <div class="abs" style="left:${cx - r - 26}px;top:${cy - r - 26}px;width:${d + 52}px;height:${d + 52}px;border-radius:50%;border:1.5px solid var(--gold)"></div>
  <div class="abs" style="left:${cx - r}px;top:${cy - r}px;width:${d}px;height:${d}px;border-radius:50%;background:radial-gradient(circle at 50% 35%,var(--wine),var(--wineD));box-shadow:inset 0 0 0 10px rgba(201,164,92,.35)"></div>
  <svg class="abs" style="left:${cx - r}px;top:${cy - r}px" width="${d}" height="${d}"><defs><path id="rg" d="M ${r} ${r} m -${r - 42} 0 a ${r - 42} ${r - 42} 0 1 1 ${2 * (r - 42)} 0 a ${r - 42} ${r - 42} 0 1 1 -${2 * (r - 42)} 0"/></defs>
    <text font-family="BV" font-weight="600" font-size="22" letter-spacing="7" fill="#EBD49A"><textPath href="#rg">${ring.repeat(2)}</textPath></text></svg>
  ${shadow(cx, 420, S - base - 26)}
  ${imgC(i.slug, ph, cx, base, 2)}
  <div class="abs" style="left:110px;right:110px;top:${cy + r + 42}px;text-align:center">
    <div class="pf" style="font-size:42px;color:var(--wine)">${tenNgan(i)} <span style="font-family:BV;font-weight:500;font-size:22px;color:var(--ink)">· ${MOTA[i.slug]}</span></div>
    <div style="margin:16px auto;width:420px">${orn(420)}</div>
    ${cols(rows(i), { lab: 'var(--ink)', pr: 'var(--wine)', fl: 16, fp: 42, light: true })}
  </div>
  ${footLine('var(--goldD)', 68, 26, true, 14)}
  `);
}

// F. KHUNG TRANH (aqua-biotic): tường vang 60 · tranh + bảng ngà 30 · khung vàng 10
function cardFrame(i) {
  const fw = 556, fh = 700, fx = (S - fw) / 2, ft = 140, ph = 600, base = S - ft - fh + 60;
  return page(S, S, `
  <div class="abs" style="inset:0;background:var(--wine)"></div>
  <div class="abs" style="inset:0;opacity:.18;background:radial-gradient(circle at 50% 50%,var(--goldL) 0 2px,transparent 3px) 0 0/42px 42px,radial-gradient(circle at 50% 50%,var(--goldL) 0 1px,transparent 2px) 21px 21px/42px 42px"></div>
  <div class="abs" style="inset:0;background:radial-gradient(70% 60% at 50% 40%,transparent,rgba(30,6,8,.65))"></div>
  <div class="abs" style="left:42px;top:42px">${logo(36, 'var(--gold)', 'var(--ivory)')}</div>
  <div class="sc abs" style="right:42px;top:54px;font-size:16px;color:var(--goldL)">Giá sỉ theo thùng</div>
  <div class="abs foilbg" style="left:${fx - 26}px;top:${ft - 26}px;width:${fw + 52}px;height:${fh + 52}px;box-shadow:0 26px 42px rgba(0,0,0,.5)">
    <div class="abs" style="inset:10px;border:2px solid rgba(90,60,20,.5)"></div>
    <div class="abs" style="inset:26px;background:var(--ivory);overflow:hidden;box-shadow:inset 0 0 26px rgba(80,40,10,.4)">
      <div class="sepia" style="background-image:url(${POND2});opacity:.2"></div></div></div>
  ${shadow(S / 2, 320, S - base - 26)}
  ${imgC(i.slug, ph, S / 2, base, 2)}
  <div class="abs" style="left:110px;right:110px;top:${ft + fh + 52}px;bottom:68px;background:linear-gradient(180deg,var(--ivory),var(--ivory2));border:2px solid var(--gold);box-shadow:0 10px 26px rgba(0,0,0,.35);padding:16px 26px 0;text-align:center">
    <div class="pf" style="font-size:42px;color:var(--wine)">${tenNgan(i)} <span style="font-family:BV;font-weight:500;font-size:18px;color:var(--ink)">· ${quyCach(i)} · ${MOTA[i.slug]}</span></div>
    <div style="margin-top:10px">${cols(rows(i), { lab: 'var(--ink)', pr: 'var(--wine)', fl: 13, fp: 32, light: true })}</div>
  </div>
  ${footLine('var(--goldL)', 68, 26, true, 14)}
  `, 'var(--wine)');
}

// G. CHỮ LỚN (aminovit): ngà 60 · cột vang 30 · chữ viền + giá vàng 10
function cardType(i) {
  const bw = 420, bx = S - bw, ph = 820, base = 146;
  return page(S, S, `
  <div class="pf abs" style="left:26px;top:${S - 42}px;transform:rotate(-90deg);transform-origin:0 0;font-size:200px;font-weight:900;color:transparent;-webkit-text-stroke:2px var(--gold);letter-spacing:.04em;white-space:nowrap;line-height:1">${tenNgan(i)}</div>
  <div class="abs" style="left:${bx}px;top:0;right:0;bottom:0;background:linear-gradient(180deg,var(--wine),var(--wineD));border-left:2px solid var(--gold)"></div>
  ${shadow(500, 400, S - base - 26)}
  ${imgC(i.slug, ph, 500, base, 2)}
  <div class="abs" style="left:${bx + 42}px;right:42px;top:68px;color:var(--ivory)">
    ${logo(36, 'var(--gold)', 'var(--ivory)')}
    <div style="margin-top:68px">${head(i, 'var(--ivory)', 'var(--goldL)', 52)}</div>
    <div style="margin:26px 0">${orn(bw - 84)}</div>
    ${rows(i).map((r) => `<div style="margin-bottom:26px"><div class="sc" style="font-size:13px;letter-spacing:.18em;color:var(--goldL)">${r.lbl}${r.pct ? ` · −${r.pct}%` : ' · giá lẻ'}</div><div class="pf ${r.best ? 'foil' : ''}" style="font-size:${r.best ? 68 : 42}px;${r.best ? '' : 'color:var(--ivory)'}">${r.price}<span style="font-family:BV;font-weight:500;font-size:16px"> ₫/${r.unit}</span></div></div>`).join('')}
  </div>
  <div class="abs" style="left:${bx + 42}px;right:42px;bottom:42px;font-size:14px;color:var(--ivory2);opacity:.85">${FOOT}<br>Chat với shop để đặt số lượng lớn</div>
  `);
}

// H. XOẮN ỐC VÀNG (hepaliver-fs): vang sẫm 60 · bảng ngà 30 · đường xoắn ốc φ vàng 10
function cardSpiral(i) {
  const W = S, H = Math.round(S / PHI); // hình chữ nhật vàng 1200×742
  let x = 0, y = 0, w = W, h = H, paths = '', rects = '';
  for (let k = 0; k < 10; k++) {
    const s = Math.min(w, h), dir = k % 4;
    let sq, arc;
    if (dir === 0) { sq = [x, y, s]; arc = `M${x} ${y + h} A${s} ${s} 0 0 1 ${x + s} ${y}`; x += s; w -= s; }
    else if (dir === 1) { sq = [x, y, s]; arc = `M${x} ${y} A${s} ${s} 0 0 1 ${x + s} ${y + s}`; y += s; h -= s; }
    else if (dir === 2) { sq = [x + w - s, y, s]; arc = `M${x + w} ${y} A${s} ${s} 0 0 1 ${x + w - s} ${y + s}`; w -= s; }
    else { sq = [x, y + h - s, s]; arc = `M${x + s} ${y + h} A${s} ${s} 0 0 1 ${x} ${y + h - s}`; h -= s; }
    rects += `<rect x="${sq[0]}" y="${sq[1]}" width="${sq[2]}" height="${sq[2]}" fill="none" stroke="#C9A45C" stroke-width="1" opacity=".3"/>`;
    paths += arc + ' ';
  }
  const eye = [x + w / 2, y + h / 2];
  const pt = H + 42, ph = 680;
  return page(S, S, `
  <div class="abs" style="inset:0;background:radial-gradient(60% 55% at ${(eye[0] / S) * 100}% ${(eye[1] / S) * 100}%,var(--wine),var(--wineD))"></div>
  <svg class="abs" style="left:0;top:0" width="${W}" height="${H}">${rects}<path d="${paths}" fill="none" stroke="#E0C27E" stroke-width="2.2" opacity=".85"/></svg>
  <div class="abs" style="left:68px;top:68px">${logo(42, 'var(--gold)', 'var(--ivory)')}</div>
  <div class="abs" style="left:68px;top:178px;width:560px">${head(i, 'var(--ivory)', 'var(--goldL)', 68)}</div>
  ${shadow(eye[0], 380, pt - 30)}
  ${imgC(i.slug, ph, eye[0], S - pt + 4, 3)}
  <div class="abs" style="left:42px;right:42px;top:${pt}px;bottom:42px;background:var(--ivory);border:2px solid var(--gold);padding:42px 42px 0">
    <div style="width:${eye[0] - 300}px">${menu(rows(i), { fs: 22, fp: 42, gap: 26 })}</div>
    <div class="abs" style="left:42px;right:42px;bottom:26px;font-size:14px;color:var(--goldD)">${FOOT} · Chat với shop để đặt số lượng lớn</div>
  </div>
  `, 'var(--wineD)');
}

const CONCEPT = { 'super-yucca': ['vom-cua', cardArch], bacpower: ['thuc-don', cardMenu], prawnzyme: ['chung-thu', cardCert], 'pro-aq': ['the-treo', cardTag], prozym: ['huy-chuong', cardMedal], 'aqua-biotic': ['khung-tranh', cardFrame], aminovit: ['chu-lon', cardType], 'hepaliver-fs': ['xoan-oc-vang', cardSpiral] };

const jobs = [
  ['01-thiep-moi-ngang-1200x600', hero2x1(), 1200, 600],
  ['02-phong-trung-bay-vuong-1080x1080', heroSquare(), 1080, 1080],
  ['03-bia-tap-chi-doc-1080x1920', heroVertical(), 1080, 1920],
  ...items.map((i, k) => [`sp-${String(k + 1).padStart(2, '0')}-${i.slug}-${CONCEPT[i.slug][0]}-1200x1200`, CONCEPT[i.slug][1](i), 1200, 1200]),
];

const only = process.argv[2];
const browser = await chromium.launch();
const pg = await browser.newPage({ deviceScaleFactor: 1 });
for (const [name, html, w, h] of jobs) {
  if (only && !name.includes(only)) continue;
  const f = path.join(OUT, name + '.html');
  fs.writeFileSync(f, html);
  await pg.setViewportSize({ width: w, height: h });
  await pg.goto(url(f));
  await pg.evaluate(() => document.fonts.ready);
  await pg.waitForTimeout(400);
  await pg.locator('#c').screenshot({ path: path.join(OUT, name + '.jpg'), type: 'jpeg', quality: 93 });
  fs.unlinkSync(f);
  console.log('ok', name);
}
await browser.close();
