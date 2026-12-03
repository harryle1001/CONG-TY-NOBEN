// Bộ banner "Giá sỉ theo thùng" Noben cho Shopee + TikTok Shop.
// Chạy: node build.mjs  (cần playwright ở D:\CLAUDE CODE\node_modules, PLAYWRIGHT_BROWSERS_PATH=D:\ai-cache\ms-playwright)
// Ảnh: ảnh thật sản phẩm + ảnh ao nuôi có sẵn trên web thuysannoben. Số đo theo φ.
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { pathToFileURL, fileURLToPath } from 'node:url';

const require = createRequire('D:/CLAUDE CODE/package.json');
const { chromium } = require('playwright');

const HERE = path.dirname(fileURLToPath(import.meta.url));
const WEB = 'D:/CLAUDE CODE/thuysannoben/public';
const OUT = path.join(HERE, 'out');
fs.mkdirSync(OUT, { recursive: true });

const data = JSON.parse(fs.readFileSync(path.join(HERE, '..', 'listings.json'), 'utf8'));
const url = (p) => pathToFileURL(p).href;
// Biểu tượng + chữ Noben; KHÔNG dùng lockup có dòng "THUỐC THỦY SẢN" (từ cấm trên sàn).
const ICON = url('D:/CLAUDE CODE/thuysannoben/brand/logo/noben-logo-trang.svg');
const logo = (h) => `<div style="display:inline-flex;align-items:center;gap:${Math.round(h*.24)}px"><img src="${ICON}" style="height:${h}px"><span style="font-family:PFD;font-weight:800;font-size:${Math.round(h*.78)}px;line-height:1">Noben</span></div>`;
const BG_HERO = url(`${WEB}/images/minh-hoa/quat-nuoc-giua-ao-1600.webp`);
const BG_SQ = url(`${WEB}/images/minh-hoa/ao-tom-nhieu-quat-1600.webp`);
const cut = (slug) => url(`${WEB}/images/products-cutout/${slug === 'prozym' ? 'prozyme' : slug}.webp`);

// Chỉ sản phẩm có bậc giá thùng; bỏ BEN IQ (PVP Iodine, cùng nhóm VH-DIO 99 không đưa lên sàn).
const SKIP = new Set(['ben-iq']);
const items = data.items.filter((i) => i.bac_gia.length > 1 && !SKIP.has(i.slug));

const money = (n) => n.toLocaleString('de-DE'); // 359.000
const donVi = (i) => (i.quy_cach.startsWith('Chai') ? 'chai' : i.quy_cach === '500 g' ? 'hũ' : 'gói');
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
const tenNgan = (i) => i.ten.split(' Noben')[0].trim();
const quyCach = (i) => (donVi(i) === 'hũ' ? 'Hũ 500 g' : i.quy_cach);
const tietKiem = (i) => Math.floor((1 - i.bac_gia.at(-1).don_gia / i.bac_gia[0].don_gia) * 100);
const maxSave = Math.max(...items.map(tietKiem));
const minBy = (f) => Math.min(...items.filter(f).map((i) => i.bac_gia.at(-1).don_gia));
const tuChai = minBy((i) => donVi(i) === 'chai');
const tuHu = minBy((i) => donVi(i) === 'hũ');
const tuGoi = minBy((i) => donVi(i) === 'gói');

const F = (w) => url(`${WEB}/fonts/${w}.woff2`);
const CSS = `
:root{--phi:1.61803;--navy:#0a2a63;--navy2:#14479a;--blue:#1f5fbf;--gold:#ffc20e;--gold2:#f2a900}
@font-face{font-family:BVP;font-weight:400;src:url(${F('be-vietnam-pro-vietnamese-400-normal')})}
@font-face{font-family:BVP;font-weight:600;src:url(${F('be-vietnam-pro-vietnamese-600-normal')})}
@font-face{font-family:BVP;font-weight:700;src:url(${F('be-vietnam-pro-vietnamese-700-normal')})}
@font-face{font-family:BVP;font-weight:400;src:url(${F('be-vietnam-pro-latin-400-normal')});unicode-range:U+0000-00FF}
@font-face{font-family:BVP;font-weight:600;src:url(${F('be-vietnam-pro-latin-600-normal')});unicode-range:U+0000-00FF}
@font-face{font-family:BVP;font-weight:700;src:url(${F('be-vietnam-pro-latin-700-normal')});unicode-range:U+0000-00FF}
@font-face{font-family:PFD;font-weight:400 900;src:url(${F('playfair-display-latin-wght-normal')})}
@font-face{font-family:ARC;font-weight:100 900;font-stretch:62% 125%;src:url(${F('archivo-vietnamese-wdth-normal')})}
@font-face{font-family:ARC;font-weight:100 900;font-stretch:62% 125%;src:url(${F('archivo-latin-wdth-normal')});unicode-range:U+0000-00FF}
*{margin:0;padding:0;box-sizing:border-box}
.c{position:relative;overflow:hidden;font-family:BVP,sans-serif;color:#fff;background:var(--navy)}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.ov{position:absolute;inset:0}
.disp{font-family:ARC;font-weight:900;font-stretch:72%;line-height:.92;letter-spacing:-.01em;text-transform:uppercase}
.gold{color:var(--gold)}
.logo{display:block}
.chip{display:inline-flex;align-items:baseline;gap:10px;border-radius:999px;background:rgba(255,255,255,.12);border:1.5px solid rgba(255,255,255,.28)}
.chip b{font-family:ARC;font-weight:800;font-stretch:80%;color:var(--gold)}
.badge{position:absolute;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffe27a,var(--gold) 45%,var(--gold2));color:var(--navy);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;box-shadow:0 10px 26px rgba(0,0,0,.35);transform:rotate(-10deg)}
.badge small{font-weight:700;letter-spacing:.04em}
.badge span{font-family:ARC;font-weight:900;font-stretch:75%;line-height:.9}
.prod{position:absolute;filter:drop-shadow(0 16px 16px rgba(0,0,0,.45))}
.shadow{position:absolute;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.55),rgba(0,0,0,0))}
.cta{display:inline-flex;align-items:center;border-radius:10px;background:var(--gold);color:var(--navy);font-weight:700}
.foot{position:absolute;left:0;right:0;bottom:0;background:rgba(5,22,54,.85);color:#cfdaf0;text-align:center;font-weight:400}
.tier{display:flex;align-items:center;justify-content:space-between;border-radius:16px;background:rgba(255,255,255,.1);border:1.5px solid rgba(255,255,255,.22)}
.tier .l{font-weight:600}
.tier .p{font-family:ARC;font-weight:800;font-stretch:78%;line-height:1}
.tier.best{background:linear-gradient(135deg,#fff3c4,var(--gold));color:var(--navy);border-color:var(--gold)}
.tier .u{font-family:BVP;font-weight:600}
.save{display:inline-block;border-radius:6px;background:#e63b2e;color:#fff;font-weight:700}
`;

const page = (w, h, body) => `<!doctype html><html lang="vi"><head><meta charset="utf-8"><style>${CSS}</style></head><body><div class="c" id="c" style="width:${w}px;height:${h}px">${body}</div></body></html>`;

// [slug, tỉ lệ chiều cao, dx, z-index]
const lineup = (x0, base, hMax, list) =>
  list.map(([slug, h, dx, z]) => `<img class="prod" src="${cut(slug)}" style="height:${hMax * h}px;left:${x0 + dx}px;bottom:${base}px;z-index:${z}">`).join('');

const AR = { 'super-yucca': .59, 'aqua-biotic': .59, aminovit: .59, 'hepaliver-fs': .59, bacpower: .82, prawnzyme: .82, prozym: 1.09, 'pro-aq': .95 };
// Một hàng, căn giữa trong [x0, x0+w], chồng nhẹ phần nền trong suốt (gap âm)
const row = (x0, w, base, hMax, list, gap = -36) => {
  const ws = list.map(([slug, h]) => hMax * h * AR[slug]);
  let x = x0 + (w - ws.reduce((a, b) => a + b, 0) - gap * (list.length - 1)) / 2;
  return list.map(([slug, h, z], k) => { const html = `<img class="prod" src="${cut(slug)}" style="height:${hMax * h}px;left:${x}px;bottom:${base}px;z-index:${z}">`; x += ws[k] + gap; return html; }).join('');
};

const chips = (pad, fs, fb, dir = 'row') => `
  <div style="display:flex;flex-direction:${dir};flex-wrap:wrap;gap:10px;${dir === 'column' ? 'align-items:center' : ''}">
    <div class="chip" style="padding:${pad};font-size:${fs}px">Chai 1 lít từ <b style="font-size:${fb}px">${money(tuChai)}đ</b></div>
    <div class="chip" style="padding:${pad};font-size:${fs}px">Hũ 500 g từ <b style="font-size:${fb}px">${money(tuHu)}đ</b></div>
    <div class="chip" style="padding:${pad};font-size:${fs}px">Gói 227 g từ <b style="font-size:${fb}px">${money(tuGoi)}đ</b></div>
  </div>`;

const badge = (style, d, a, b, c) =>
  `<div class="badge" style="${style};width:${d}px;height:${d}px"><small style="font-size:${a}px">TIẾT KIỆM ĐẾN</small><span style="font-size:${b}px">${maxSave}%</span><small style="font-size:${c}px">KHI MUA THÙNG</small></div>`;

// 1) Banner ngang 1200×600 (Shopee banner đơn / TikTok Shop banner)
function hero2x1() {
  const L = 742; // 61.8%
  return page(1200, 600, `
  <div class="bg" style="background-image:url(${BG_HERO});background-position:60% 55%"></div>
  <div class="ov" style="background:linear-gradient(90deg,rgba(10,42,99,.97) 0,rgba(10,42,99,.93) 52%,rgba(10,42,99,.35) 78%,rgba(10,42,99,.15) 100%)"></div>
  <div style="position:absolute;left:42px;top:42px;width:${L - 42}px">
    ${logo(55)}
    <div style="margin-top:26px;font-size:16px;font-weight:600;letter-spacing:.18em;color:#9fc0f5">HÀNG CHÍNH HÃNG TỪ NHÀ SẢN XUẤT</div>
    <div class="disp" style="margin-top:26px;font-size:110px">Giá sỉ <span class="gold">theo thùng</span></div>
    <div style="margin-top:16px;font-size:26px;font-weight:600;line-height:1.3">Mua càng nhiều · giá mỗi sản phẩm càng thấp</div>
    <div style="margin-top:26px">${chips('10px 16px', 16, 26)}</div>
  </div>
  <div class="shadow" style="left:${L - 20}px;bottom:4px;width:470px;height:60px"></div>
  ${lineup(L - 30, 26, 300, [['aqua-biotic', .92, 40, 1], ['super-yucca', 1.02, 150, 2], ['hepaliver-fs', .92, 280, 1], ['bacpower', .7, -10, 3], ['prozym', .5, 250, 4]])}
  ${badge('right:42px;top:42px', 150, 12, 68, 11)}
  `);
}

// 2) Banner vuông 1080×1080
function heroSquare() {
  return page(1080, 1080, `
  <div class="bg" style="background-image:url(${BG_SQ});background-position:50% 70%"></div>
  <div class="ov" style="background:linear-gradient(180deg,rgba(10,42,99,.98) 0,rgba(10,42,99,.94) 40%,rgba(10,42,99,.55) 70%,rgba(10,42,99,.25) 100%)"></div>
  <div style="position:absolute;left:68px;top:68px;right:68px">
    ${logo(55)}
    <div style="margin-top:42px;font-size:26px;font-weight:600;letter-spacing:.14em;color:#9fc0f5">HÀNG CHÍNH HÃNG TỪ NHÀ SẢN XUẤT</div>
    <div class="disp" style="margin-top:42px;font-size:150px">Giá sỉ<br><span class="gold">theo thùng</span></div>
    <div style="margin-top:26px">${chips('10px 26px', 22, 36)}</div>
  </div>
  <div class="shadow" style="left:110px;bottom:40px;width:860px;height:90px"></div>
  ${row(0, 1080, 68, 360, [['bacpower', .66, 3], ['aminovit', .95, 1], ['super-yucca', 1.05, 2], ['prozym', .55, 3], ['hepaliver-fs', .95, 1]])}
  ${badge('right:68px;top:68px', 178, 14, 82, 13)}
  `);
}

// 3) Dọc 1080×1920 (ảnh bìa video TikTok / story)
function heroVertical() {
  return page(1080, 1920, `
  <div class="bg" style="background-image:url(${BG_HERO});background-position:55% 50%"></div>
  <div class="ov" style="background:linear-gradient(180deg,rgba(10,42,99,.98) 0,rgba(10,42,99,.93) 45%,rgba(10,42,99,.45) 72%,rgba(10,42,99,.55) 100%)"></div>
  <div style="position:absolute;left:68px;right:68px;top:178px;text-align:center">
    ${logo(88)}
    <div style="margin-top:68px;font-size:26px;font-weight:600;letter-spacing:.14em;color:#9fc0f5">HÀNG CHÍNH HÃNG TỪ NHÀ SẢN XUẤT</div>
    <div class="disp" style="margin-top:68px;font-size:220px">Giá sỉ</div>
    <div class="disp gold" style="font-size:178px">theo thùng</div>
    <div style="margin-top:26px;font-size:42px;font-weight:600;line-height:1.3">Mua càng nhiều<br>giá mỗi sản phẩm càng thấp</div>
    <div style="margin-top:42px">${chips('16px 42px', 30, 50, 'column')}</div>
  </div>
  <div class="shadow" style="left:110px;bottom:236px;width:860px;height:90px"></div>
  ${row(0, 1080, 262, 360, [['bacpower', .66, 3], ['aminovit', .95, 1], ['super-yucca', 1.05, 2], ['prozym', .55, 3], ['hepaliver-fs', .95, 1]])}
  ${badge('right:68px;top:1110px;z-index:5', 200, 15, 92, 14)}
  <div class="foot" style="padding:42px 68px 68px;font-size:26px;line-height:1.5"><div class="cta" style="padding:16px 42px;font-size:32px;margin-bottom:16px">Chọn phân loại THÙNG khi đặt hàng</div><br>Sản phẩm dùng trong nuôi trồng thủy sản</div>
  `);
}

// 4) Ảnh sản phẩm 1200×1200 từng mã (bảng giá thùng)
function productCard(i) {
  const dv = donVi(i), le = i.bac_gia[0].don_gia;
  const tall = dv === 'chai' ? 742 : dv === 'gói' ? 640 : 440;
  const tiers = i.bac_gia.map((t, k) => {
    const last = k === i.bac_gia.length - 1;
    const pct = Math.floor((1 - t.don_gia / le) * 100);
    const lbl = t.ten.replace(/gói/g, dv).replace('2 thùng ', '2 thùng · ');
    return `<div class="tier${last ? ' best' : ''}" style="padding:16px 26px;height:${last ? 136 : 120}px">
      <div><div class="l" style="font-size:26px">${lbl}</div>${pct > 0 ? `<span class="save" style="margin-top:6px;padding:2px 10px;font-size:16px">−${pct}%</span>` : `<div style="font-size:16px;opacity:.75;margin-top:6px">Giá lẻ</div>`}</div>
      <div class="p" style="font-size:${last ? 68 : 52}px;text-align:right">${money(t.don_gia)}<span class="u" style="font-size:16px">đ/${dv}</span></div></div>`;
  }).join('');
  return page(1200, 1200, `
  <div class="bg" style="background-image:url(${BG_SQ});background-position:50% 80%"></div>
  <div class="ov" style="background:linear-gradient(180deg,rgba(10,42,99,.98) 0,rgba(10,42,99,.95) 38%,rgba(10,42,99,.78) 100%)"></div>
  <div style="position:absolute;left:68px;top:68px;right:68px;display:flex;justify-content:space-between;align-items:center">
    ${logo(55)}
    <div style="font-size:26px;font-weight:700;letter-spacing:.14em;color:var(--gold)">GIÁ SỈ THEO THÙNG</div>
  </div>
  <div style="position:absolute;left:68px;top:178px;right:68px">
    <div class="disp" style="font-size:110px">${tenNgan(i)}</div>
    <div style="margin-top:10px;font-size:26px;font-weight:600;color:#9fc0f5">${quyCach(i)} · ${MOTA[i.slug]}</div>
  </div>
  <div class="shadow" style="left:42px;bottom:92px;width:520px;height:70px"></div>
  <div style="position:absolute;left:42px;width:520px;bottom:116px;height:${tall}px;display:flex;justify-content:center"><img class="prod" src="${cut(i.slug)}" style="position:static;height:100%"></div>
  <div style="position:absolute;left:580px;right:68px;bottom:116px;display:flex;flex-direction:column;gap:16px">
    <div style="display:flex;flex-direction:column;gap:10px;margin-bottom:16px;font-size:22px;font-weight:600">
      ${['Chính hãng từ nhà sản xuất Noben', 'Đóng thùng nguyên kiện', `Chọn phân loại thùng khi đặt hàng`].map((t) => `<div style="display:flex;align-items:center;gap:10px"><span style="flex:none;width:26px;height:26px;border-radius:50%;background:var(--gold);color:var(--navy);display:flex;align-items:center;justify-content:center;font-size:16px;font-weight:700">✓</span>${t}</div>`).join('')}
    </div>${tiers}</div>
  <div class="foot" style="padding:16px 68px;font-size:20px">Sản phẩm dùng trong nuôi trồng thủy sản · Chat với shop để đặt số lượng lớn</div>
  `);
}

const jobs = [
  ['01-banner-ngang-1200x600', hero2x1(), 1200, 600],
  ['02-banner-vuong-1080x1080', heroSquare(), 1080, 1080],
  ['03-bia-doc-1080x1920', heroVertical(), 1080, 1920],
  ...items.map((i, k) => [`sp-${String(k + 1).padStart(2, '0')}-${i.slug}-1200x1200`, productCard(i), 1200, 1200]),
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
  await pg.waitForTimeout(300);
  await pg.locator('#c').screenshot({ path: path.join(OUT, name + '.jpg'), type: 'jpeg', quality: 92 });
  fs.unlinkSync(f);
  console.log('ok', name);
}
await browser.close();
