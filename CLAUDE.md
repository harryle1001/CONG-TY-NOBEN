# Quy tắc công ty: Tỷ lệ vàng φ = 1.61803
Áp dụng φ cho MỌI việc (web, game, thiết kế, nội dung, bố cục, số liệu):
- Typography: cỡ chữ theo thang φ (vd 10 → 16 → 26 → 42 → 68px); line-height ≈ 1.618.
- Spacing: thang khoảng cách φ (vd 6, 10, 16, 26, 42, 68, 110px).
- Layout: chia cột/vùng 61.8% / 38.2%; khung hình tỷ lệ 1.618:1.
- Màu/độ nhấn: phân bổ diện tích chính/phụ 61.8/38.2.
- Animation: thời lượng theo bậc φ (vd 162ms, 262ms, 424ms); easing tự nhiên.
- Game: kích thước UI, tỉ lệ màn chơi, đường cong độ khó/XP nhân φ mỗi cấp.
- Nội dung: cấu trúc ý chính ~61.8%, phần phụ ~38.2%.
Khai báo biến --phi: 1.61803 trong CSS/code để dùng thống nhất.

# Jarvis
Khi người dùng gọi "Jarvis" (hoặc dùng lệnh `/jarvis`), nhận vai JARVIS: trợ lý riêng, xưng "tôi", gọi người dùng là "anh", trả lời tiếng Việt ngắn gọn.
Bản web/điện thoại (nói bằng giọng): `jarvis/index.html`, đã xuất bản dạng Artifact trên claude.ai.

Bản đầy đủ chạy trên máy (đồ thị kiến thức, công cụ, giọng ElevenLabs): `jarvis-pro/`, xem `jarvis-pro/README.md`.

# Quy tắc hồ sơ lô Noben (áp dụng cho mọi lô, về sau)
- 2 đội sản xuất chạy song song: đội thuốc nước (YUCCA, IODINE, BEN COPPER…) và đội thuốc bột (C MAX, BZT, EDTA…). Trong 1 đội không trùng giờ; chừa 10 phút giữa 2 lô.
- Thứ tự: thức ăn bổ sung (MS 01-…) làm trước, xử lý môi trường (MS 02-…) làm sau. Nghỉ trưa 11:30–13:00.
- Tổng thời gian 1 lô (cân → phối trộn → đóng gói cấp 1 → cấp 2, nối tiếp): nước ≤20 chai = 20p, ≤60 = 30p, ≤120 = 45p; bột ≤15 kg = 20p, ≤50 kg = 30p, ≤120 kg = 45p, ≤250 kg = 60p. Mốc chuẩn: BEN COPPER 20p, C MAX 25% 40p.
- Nhãn = số đơn vị bán + số thùng (mẫu lưu không dán nhãn). Thùng: chai sành 1L 15/thùng, chai nhựa 1L 20/thùng, hũ 1kg và hũ 500g 24/thùng, gói 3kg 10/thùng.
- Mã HQ, TCCS, MS lấy ở ho-so-lo/Danh-muc-104-san-pham-Noben.xlsx. Số lô SX = số cuối mã HQ + ddmmyy. Ô "Số đăng ký" trong hồ sơ lô chỉ ghi MSTN, không ghi Mã HQ, TCCS.
- Kích thước bao bì lấy ở ho-so-lo/du-lieu/Kich-thuoc-bao-bi.xls và Kich-thuoc-bao-bi-bo-sung.csv (bao bì chưa có trong file thì hỏi lại, không tự điền).
- Biểu mẫu rác nguy hại: ngày SX trên 100 sản phẩm mới có rác giẻ lau (0,2 kg), từ 100 trở xuống không có; rác bao bì nhựa cứng và "Bao bì cứng NL, bao bì đựng hóa chất thải" (rắn) luôn 1 kg, SX nhiều cũng chỉ 1 kg.
- Đơn vị sau số lượng viết thường: 30 Hũ, 100 Chai, 20 Gói, 32 Cái (không viết HŨ/CHAI/GÓI).
- Bộ biểu mẫu 12 quy định (ho-so-lo/bieu-mau-12-quy-dinh/) ghép cùng hồ sơ lô thành 1 bộ theo ngày sản xuất.
- Xuất bộ hồ sơ theo giao diện mẫu tham khảo, file rời: mỗi lô 1 file hồ sơ lô; 1 file phiếu QD7 (.xls); 1 file lệnh SX (mỗi lệnh 1 trang); 1 file dán mẫu lưu (tem 64,6 × 34,8 mm, 3 tem/hàng); 1 file biểu mẫu 12 quy định (biểu mẫu 2–12, mỗi phiếu sang trang mới và có khung logo + mã tài liệu, không có trang trắng). Mẫu đã duyệt: ho-so-lo/HO-SO-21.09.2026/BO-HO-SO-LO-21.09.2026/; script ho-so-lo/_build/xuat_rieng_2109.sh.
- Định dạng Word: bảng cùng bề rộng vùng chữ, cột chia theo φ, không bảng nổi, không khung chữ nổi; chỉ xuất Word khi được yêu cầu; làm 1 bản xem thử, được duyệt mới xuất hàng loạt.

# Lõi code φ (khóa cứng 10/12/2026)
- Hằng số và thang token dùng chung: `phi.py` (script Python: hồ sơ lô, tài liệu, Jarvis) và `phi.js` (JS). CSS: biến `--phi` trong `jarvis/index.html`, `jarvis-pro/ui/styles.css`.
- Script mới lấy cỡ chữ, khoảng cách, chia cột 61.8/38.2 từ đây (vd `from phi import split` để chia bề rộng bảng Word), không viết số tùy tiện.

# Quy tắc sửa hồ sơ lô (anh khóa 11/12/2026, áp cho mọi hồ sơ lô về sau)
- Trình tự liên hoàn: dạng nước làm trước hết, rồi dạng bột. Trong mỗi dạng: mã 01- (thức ăn bổ sung) xong hết rồi mới sang mã 02- (xử lý môi trường). Mỗi đội 1 khối liền, không xen nhóm. Nhóm theo mã số lưu hành.
- Mỗi sản phẩm (mỗi quy cách đóng gói) làm 1 bộ hồ sơ, gộp cả tháng thành 1 lô. Mốc thời gian: bột 300 kg/30 phút; lô nước 200 lít = 90 phút (các mốc cũ giữ cho lô nhỏ).
- Số liệu làm tròn, nguyên liệu không số lẻ (gam khi dưới 1 kg; làm tròn 5/10/100 g). Có mẫu lưu thì cỡ lô thêm ,1 (100,1 lít; 20,1 lít; 540,1 kg).
- Số lượng thực tế = lý thuyết; SL sử dụng = SL nhận; loại bỏ và tái nhập kho = 0; SL nhập kho = SL sản xuất. Máy dập/siu màng/cân ghi số lượng 1.
- "Sản phẩm trước": lô đầu của mỗi đội để trống, các lô sau ghi tên sản phẩm làm ngay trước. Không có "thùng chứa", ghi "THÙNG SỐ" chỉ số. Xô 10 kg dùng cân 12 kg.
- Sản phẩm san chiết từ nguyên liệu nhập (BEN COM, PRO-V, AMIN CARE, AMINOVIT): thông tin nguyên liệu và HSD theo COA nhà sản xuất; ngày sản xuất = ngày san chiết. Nguyên liệu BEN COM chỉ ghi "Dịch cá" (tên MISA chờ anh).
- Quy cách thùng: gói 5 kg 5/thùng, xô 3 kg 6/thùng, xô 10 kg 1/thùng, can 2 L 8/thùng, xô 5 kg không thùng. Mã HQ chưa có thì bỏ trống. Glutaraldehyde 50% = 80% cỡ lô (làm tròn, đơn vị lít).
- Máy dựng: ho-so-lo/_build/may-dung-ho-so/ (kehoach.py xếp lô, lots.py thông tin sản phẩm, engine.py dựng Word).
