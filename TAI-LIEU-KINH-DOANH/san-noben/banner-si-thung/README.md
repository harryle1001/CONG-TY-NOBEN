# Banner "Giá sỉ theo thùng" Noben (Shopee + TikTok Shop)

Giá lấy từ `../listings.json`. Ảnh ra ở `out/`. Bản tông navy cũ ở `ban-cu/`. Chạy: `node build.mjs [lọc-tên]`.

## Ảnh 3D sản phẩm với nhãn mới (`sp3d/`)

Nhãn chuẩn ở `thuysannoben/brand/bo-nhan-T/sang/out-chuan/`. Chạy trong `thuysannoben/brand/bo-nhan-T`:

```bash
O=sang/out-chuan; D="D:/CLAUDE CODE/CONG-TY-NOBEN/TAI-LIEU-KINH-DOANH/san-noben/banner-si-thung/sp3d-raw"
# chai 1 lít
ALPHA=1 node noben3d.js --labels $O/super-yucca.png --out "$D/super-yucca.png" --shot front --w 1800 --h 2400
# túi bạc có sẵn + decal mặt trước: texture dựng bằng tui_tex.py (cắt mặt trước nhãn nhan-tui-88.3 / 79.1),
# --items dùng đường dẫn tương đối vì dấu ":" của ổ D làm script tách sai
T=../../../CONG-TY-NOBEN/TAI-LIEU-KINH-DOANH/san-noben/banner-si-thung/sp3d-tex
SILVER=1 ALPHA=1 node pouch3d.js --items "$T/bacpower-truoc.png:17:22" --shot single --out "$D/bacpower.png" --w 1800 --h 2400
```

Sau đó `uv run --with pillow python crop.py sp3d-raw sp3d` (cắt sát viền, ghi `sp3d/ar.json`), rồi `node build.mjs`.
`SILVER=1` (pouch3d.js): túi bạc kim loại, decal giấy. `ALPHA=1` là tùy chọn của noben3d.js / pouch3d.js: nền trong suốt, không sàn, không bóng (mặc định không đổi).
