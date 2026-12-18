# Nhật ký điều phối Dream Labs

Phiên điều phối: Giám đốc kinh doanh Dream Labs (session_012QLWn8J7kt2DoH9Kc6EsMF). Chủ studio duyệt cuối.

## Tài sản (lập nền 2026-11-18)

| Tài sản | Vị trí | Ghi chú |
|---|---|---|
| Web chính | https://dreamlabs.vn, repo harryle1001/DreamLabs-Studio (main, GitHub Pages) | build: `node build.js`; kiểm tra: `node tools/check.js` |
| Trang chủ showroom mẫu vuốt kèm giá | DreamLabs-Studio | commit 13b95df đã lên; phiên con vẫn đang làm (gom video sản phẩm) |
| Trang dịch vụ | 7+ trang (website, landing, bao bì, motion/video, edit video, tự động hóa quy trình, bảng giá) | |
| Trang ngành | `giai-phap-theo-nganh/` 60 trang | liên kết từ trang chủ (68b9cf4) |
| Blog | `blog/` 6 bài SEO | |
| Phòng mẫu + 360 | 44+ mẫu, trình xem xoay 360 | |
| Demo | 16 demo website/landing (Ombrève, Lavrène, Halvesse, Ysmarène, Orvanthe, Élorne, Vauquelle, Séraval, Vọng Giang, Đồi Lặng, Ondinea…) | |
| Bản sao mã nguồn + BRIEF.md | repo này `dreamlab/` | nội bộ |
| Lịch nội dung 30 ngày | repo này `dreamlab-social/` (từ 2026-11-20) | CHƯA có trên nhánh, phiên con đang làm |
| Mạng xã hội (qua vidIQ, cập nhật 18/11 tối) | Instagram dreamlabs.vn: đăng được (đổi tên từ har.ryy). TikTok vẫn hiện "KAKASHI". Facebook chỉ có Page "THUỐC THỦY SẢN NOBEN" (KHÔNG dùng cho Dream Labs) | Chưa thấy Page Dream Labs, X. Threads, Zalo OA đăng tay (không có công cụ) |

## Phiên con đang có (Dream Labs)

- session_012QLWn7yfVf3caDP4EXAAfG: trang chủ gọn, showroom mẫu vuốt (đang chạy)
- session_012QLWn8ct7zRsaaYJqde32v: nội dung mạng xã hội 30 ngày (đang chạy)

## Việc tồn đọng

1. Sức khỏe web: chưa chạy được build/check trong phiên điều phối (lệnh npm/node bị chặn quyền). Cần chủ studio cho phép, hoặc giao phiên con kiểm tra.
2. Chờ `dreamlab-social/lich-dang.json` để làm bản nháp bài đăng hằng ngày.
3. Tài khoản TikTok/Instagram đang kết nối mang tên cá nhân, không phải tên Dream Labs. Cần chủ studio xác nhận có đăng nội dung Dream Labs lên đó không.
4. Facebook Page và Zalo OA chưa nối qua công cụ: Zalo đăng tay; Facebook cần kết nối trong vidIQ nếu muốn tạo nháp.
5. Ý tưởng việc sau: bài blog SEO theo từ khóa còn thiếu, tối ưu chuyển đổi (nút Zalo/form) ở trang dịch vụ.

---

## 2026-11-18 (lần đầu, lập nền)

- Git 1 ngày: DreamLabs-Studio có khoảng 30 commit (showroom trang chủ, gỡ kéo ngang trên điện thoại, 63 trang SEO dịch vụ/ngành, 360 độ, 10 demo landing mới, 6 bài blog). CONG-TY-NOBEN: c08044c đồng bộ mã nguồn.
- Sức khỏe web: CHƯA kiểm tra (npm install/node build bị chặn quyền).
- Mạng xã hội: chưa có lịch đăng nên chưa tạo nháp. Không đăng gì.
- Việc giao mới: không (lần đầu chỉ lập nền).
- Chờ chủ studio: mục 1, 3, 4 ở trên.

### 2026-11-18 (tối) – giao việc theo duyệt của chủ studio
- session_012QLWn8QkNPqTN1JPvkkk8e: SEO kỹ thuật toàn site + 2 bài blog (chi phí thiết kế website; tự động hóa báo cáo bằng AI) + sự kiện dataLayer zalo_click/call_click/form_submit. Đẩy main DreamLabs-Studio.
- session_012QLWn7TJsTajqumKmWs7Jd: bộ quảng cáo 3 triệu/tháng (Google ~1,85tr, FB/IG ~1,15tr) → `dreamlab-ads/`. Chỉ soạn, không chạy/chi tiền.
- Chủ studio tự làm: Google Search Console, Google Business Profile, tài khoản Google Ads + Meta Ads, thanh toán; nối TikTok/Page Dream Labs/X (chưa xong).
- Đã dùng 2/2 phiên mới hôm nay.
- Mạng xã hội cập nhật: X @dreamlabsvn (2123013416453586944) kết nối, đăng được. Chủ studio quyết dùng TikTok KAKASHI (_000wEA6UHqpUV68h6jKDjjO2YGxcrDnyZvq) làm kênh Dream Labs, sẽ đổi tên. Facebook Page Dream Labs vẫn chưa vào (chỉ có Page Noben, không dùng).
- Chủ studio DUYỆT 4 mục bộ nội dung 30 ngày (18/11): (1) bài 29 ưu đãi cuối năm giữ nguyên; (2) tư vấn 30 phút miễn phí: đúng; (3) nhạc nền chọn khi duyệt từng bài; (4) Zalo OA ưu tiên bài 2, 8, 13, 23, 26, 29, 30 nếu thiếu lượt. Đây là duyệt nội dung, KHÔNG phải duyệt đăng: mỗi bài vẫn cần duyệt riêng trước khi đăng.
- Facebook: vidIQ vẫn chỉ nhận Page Noben; Page Dream Labs đăng tay qua Meta Business Suite nếu vẫn không vào.
- ĐĂNG THỬ (chủ studio duyệt "Đăng ngay" 18/11): clip demo trợ lý AI Zalo (p02) + bài "5 bước chuẩn hóa tiếp nhận khách hỏi giá". vidIQ postId 305809cd-c490-4379-959a-14b35c08a001. X: https://x.com/i/status/2123111727516512450 (5 credit). Instagram, TikTok (công khai, cho bình luận, đồng ý nhạc, gắn nhãn tự quảng bá thương hiệu): đang xử lý.
- Yêu cầu nội dung mới của chủ studio: mỗi bài có clip demo + hướng dẫn từng bước chuẩn hóa doanh nghiệp, viết chi tiết. Đã gửi cho phiên nội dung session_012QLWn8ct7zRsaaYJqde32v sửa 30 bài.
- 30 bài chuỗi "Chuẩn hóa doanh nghiệp" xong (07c0a45). Chủ studio chốt: bài 27 số là ví dụ, không phải báo giá; bài 29 bỏ câu "điều khoản cụ thể…"; bài 30 bỏ cam kết thời gian trả lời (không hứa 24/7); bài 26 dùng tên Cơ bản/Chuyên nghiệp/Cao cấp cho mọi dịch vụ. Đã gửi phiên nội dung sửa.
- ĐĂNG BÀI 1 (chủ studio chọn "Đăng ngay cả 3 kênh", 18/11 tối): vidIQ postId ee9f77b0-82a6-4bf0-8707-f8e46954e5d3. X: https://x.com/i/status/2123119761714233474 (5 credit). IG Reel + TikTok đang xử lý. IG đăng dạng Reel (không phải carousel) vì mạng phiên chặn mcp.vidiq.com nên không tải được ảnh slide. Bài 1 không còn đăng ngày 20/11.
- Bài 1: IG https://www.instagram.com/reel/Df5I8uVPDtx/ , TikTok https://www.tiktok.com/@ka.ka.shiii/video/7709578684256013620 . Facebook Page Dream Labs vẫn chưa nối vidIQ → chuẩn bị bản đăng tay dreamlab-social/dang-tay/bai-01-facebook.txt.
- Chủ studio duyệt 3 việc (19/11 rạng sáng giờ VN): (1) bản đăng hội nhóm FB + (3a) bộ câu trả lời mẫu/từ khóa tự động Meta → giao phiên nội dung session_012QLWn8ct7zRsaaYJqde32v (không tính phiên mới); (2) mỗi sáng phiên điều phối đọc bình luận IG/TikTok (vidIQ, 5 credit/lượt đọc), soạn câu trả lời chờ duyệt; vidIQ không có công cụ gửi trả lời bình luận IG/TikTok → chủ studio trả lời tay; (3b) phiên mới session_012QLWnBAvkXmMom7VgNnnzA dựng trợ lý AI (FB/IG/Zalo OA, DRY_RUN mặc định) trong dreamlab-ai-assistant/. Hạn mức: 1/2 phiên mới ngày 19/11.

## 2026-11-19 (sáng, 07:40 VN)
- Hôm qua xong: SEO + dataLayer + 2 blog (70bd3cb, web main); bộ quảng cáo dreamlab-ads/ (a479172); 30 bài "Chuẩn hóa doanh nghiệp" + bản hội nhóm + mẫu trả lời (fa85b74, c8e9636, 6f8d1e5); trợ lý AI nháp dreamlab-ai-assistant/ (bcb50a3, DRY_RUN). Web còn có thiết kế lại trang chủ, /en/ /ja/, logo mới, 13 trang mới (phiên khác).
- Đăng: bài thử + bài 1 đã lên IG/X/TikTok; 0 bình luận (IG, TikTok bài 1; 10 credit vidIQ).
- Sức khỏe web: không build được trong phiên này (npm/node bị chặn; mạng chặn dreamlabs.vn). Firecrawl: trang chủ 200 OK. Rà tĩnh: không dấu xung đột gộp; chú thích CSS/JS công khai có nhắc φ; commit 29dbdcf (repo công khai) nhắc φ trong message.
- Giao: session_012QLWn87G9fWbexz44T7dEf kiểm tra sức khỏe web + sửa lỗi nghiêm trọng (gồm gỡ chú thích φ khỏi file công khai). Hạn mức 19/11: 2/2.
- Nháp chờ duyệt: bài 3 (SOP 1 trang) postId 0b1d656a-9fd0-4021-beec-fb08488283dc, IG 12:00 + X 12:30 ngày 20/11, clip quảng cáo 9:16 (kho/7-video-quang-cao). TikTok chờ chủ studio chọn quyền xem/bình luận/nhạc. IG dùng video thay carousel vì mạng chặn mcp.vidiq.com (tải ảnh).
- Chờ chủ studio: duyệt bài 3; Page FB Dream Labs (vidIQ vẫn chỉ nhận Page Noben); Search Console/GA4/Ads; bật trợ lý AI theo README; cho phép mạng mcp.vidiq.com nếu muốn carousel.
- Chủ studio duyệt "làm hết" (19/11): bài 3 đã HẸN GIỜ trên vidIQ: IG 20/11 12:00, X 12:30 (5 credit), TikTok 21:00 (công khai, cho bình luận, đồng ý nhạc). Mạng môi trường NOBEN đã thêm mcp.vidiq.com + dreamlabs.vn (chủ studio duyệt) → từ nay tải được carousel và tự kiểm tra web. Web live: 7 trang chính trả 200.

## 2026-11-20 (sáng, 07:40 VN)
- Hôm qua xong: phiên kiểm tra web (session_012QLWn87G9fWbexz44T7dEf) sửa bản đóng gói thiếu /en/, /ja/, track.js; còn chờ mã GA4/GTM. Phiên khác (không do điều phối giao) thêm ~32 bài blog hỏi-đáp, 15 demo concept mới (trang sức, xe sang, nước hoa), trang /thiet-ke-website/xe-sang/, nhạc nền video, hero mới.
- Web live: 9 trang chính 200, sitemap 139 URL, không lộ φ/tỷ lệ vàng ở trang chủ, blog, xe-sang; không dấu xung đột.
- Mạng xã hội: bài 3 hẹn hôm nay IG 12:00, X 12:30, TikTok 21:00. 0 bình luận ở IG bài thử + bài 1 (10 credit đọc).
- Nháp chờ duyệt: bài 4 "Trang chủ 7 khối" postId f457e83a-bafa-4cfb-911c-8ff93c219043: IG carousel 11 ảnh 21/11 10:30; X 10:00 (5 credit); TikTok 19:30 chờ chọn quyền xem/bình luận/nhạc.
- Giao việc: không giao phiên mới (web đang có nhiều phiên khác làm; tránh trùng, tiết kiệm hạn mức).
- Chờ chủ studio: duyệt bài 4 + lựa chọn TikTok; mã Search Console/GA4/Ads; Page FB Dream Labs.
- Chủ studio chốt mặc định TikTok cho MỌI bài: công khai, cho bình luận, đồng ý điều khoản nhạc (20/11). Bài 4 duyệt + "đăng luôn": postId f457e83a-bafa-4cfb-911c-8ff93c219043, IG carousel 11 ảnh + X 09:32 VN, TikTok ngay (X 5 credit).

### 20/11 – Bài 4 đã lên (09:32 VN)
- IG: https://www.instagram.com/p/Df8lzvBFnL2/
- X: https://x.com/i/status/2123605268881723473
- TikTok: https://www.tiktok.com/@ka.ka.shiii/video/7710074816652430610

## 2026-11-21 (sáng, 07:40 VN)
- Hôm qua xong: bài 3 lên đủ (IG https://www.instagram.com/reel/Df82rhARQ60/ · X https://x.com/i/status/2123650065373823317 · TikTok https://www.tiktok.com/@ka.ka.shiii/video/7710253176158571796); bài 4 lên đủ. Phiên khác gắn GA4/Google Ads qua track.js (1b6b1e4), thêm demo trang sức/xe sang concept.
- Web live: trang chủ, blog, /en/, /ja/, sitemap, robots 200; không tràn ngang 390/1440px; không lộ φ/tỷ lệ vàng; không dấu xung đột. Lỗi console duy nhất là tài nguyên Google bị mạng phiên chặn (không phải lỗi web).
- Bình luận: IG bài 4 = 0, TikTok bài 4 = 0 (10 credit).
- Nháp chờ duyệt: bài 5 "Bán hàng 5 giai đoạn" postId 618c0cc9-4c0c-4473-ab69-f5006d7c7317 (rev 9714883b-b6850896-f320d1d7), carousel 10 ảnh: IG 22/11 12:00, X 12:30 (4 ảnh, không link, 5 credit), TikTok 21:00 (ảnh trượt, công khai, cho bình luận, đồng ý nhạc). Lịch gốc 24/11, đề xuất đẩy lên 22/11.
- Giao việc: không giao phiên mới (web đang có phiên khác làm; tiết kiệm hạn mức).
- Chờ chủ studio: duyệt bài 5; kiểm tra TikTok bài 3–4 công khai; Search Console; Page FB Dream Labs (đăng tay); đổi tên TikTok/X.

## 2026-11-22 (sáng, 07:40 VN)
- Hôm qua: không commit mới ở cả 2 repo; phiên con không có việc mới.
- Web live: trang chủ, blog, /en/, /ja/, sitemap 200 (trang chủ 1 lần lỗi mạng, thử lại 3 lần đều 200 ~0,13s); không tràn ngang 390/1440px; không lộ φ; không dấu xung đột.
- vidIQ CÒN 3 CREDIT: không đọc được bình luận (5 credit/lượt). Đăng X tốn 5 credit → X bài 5 sẽ không đăng được nếu chưa nạp. IG/TikTok vẫn miễn phí.
- Bài 5 (postId 618c0cc9-4c0c-4473-ab69-f5006d7c7317) vẫn chờ duyệt; giờ dự kiến 22/11 IG 12:00, X 12:30, TikTok 21:00. Không soạn thêm bài 6 khi bài 5 chưa duyệt.
- Giao việc: không giao phiên mới.
- Chờ chủ studio: duyệt bài 5 (kèm quyết định bỏ X hay nạp credit); kiểm tra TikTok bài 3–4 công khai; Search Console; Page FB Dream Labs.

## 2026-11-23 (sáng, 07:40 VN)
- Hôm qua (phiên khác, web main): +10 bài blog về website; Motion Graphic còn 2 gói (Cơ bản 2tr/video, Chuyên nghiệp 5tr/3 video), bỏ gói Cao cấp; gói Cao cấp 18 vòng sửa cho Landing/Edit Video/Thiết kế SP; sửa khoảng trống mục Mẫu & giá trên điện thoại.
- LƯU Ý: bài 26 (lịch đăng) dùng Cơ bản/Chuyên nghiệp/Cao cấp cho mọi dịch vụ, nay Motion trên web không còn Cao cấp → cần chủ studio chốt trước khi đăng bài 26.
- Web live: trang chủ, blog, /en/, /ja/, sitemap 200; không tràn ngang 390/1440px; không lộ φ; không dấu xung đột.
- vidIQ: 3 credit (add-on), credit gói làm mới 05/12. Không đọc bình luận được; X cần 5 credit.
- Bài 5 chưa duyệt, đã dời giờ dự kiến sang 23/11: IG 12:00, X 12:30, TikTok 21:00 (rev 30a86536-77164d11-faddd87e). Chưa hẹn giờ.
- Giao việc: không. Chờ chủ studio: duyệt bài 5 (bỏ X hoặc nạp credit); chốt gói Motion cho bài 26; TikTok bài 3–4 công khai; Search Console; Page FB.

## 2026-11-24 (sáng, 07:40 VN)
- Hôm qua: không commit mới ở cả 2 repo.
- Web live: trang chủ, blog, /en/, /ja/, sitemap 200 (trang chủ lần đầu lỗi mạng, thử lại 3 lần 200 ~0,13–0,21s; lần thứ 2 liên tiếp, theo dõi); không tràn ngang 390/1440px; không lộ φ; không dấu xung đột.
- Bài 5 vẫn chờ duyệt, dời giờ dự kiến sang 24/11: IG 12:00, X 12:30, TikTok 21:00 (rev 6f7af94b-8bcd0848-ccee262b). vidIQ 3 credit → X không đăng được.
- 23/11 chủ studio hỏi công cụ đăng miễn phí: đề xuất vidIQ (IG+TikTok, miễn phí) + Buffer Free/Meta Business Suite cho X và Page FB (đăng tay theo bản soạn sẵn). HubSpot không có quyền social; Picsart chưa nối tài khoản. Chờ chủ studio chọn.
- Giao việc: không. Chờ chủ studio: duyệt bài 5; chọn cách đăng X/FB; chốt gói Motion cho bài 26.

## 2026-11-25 (sáng, 07:40 VN)
- Hôm qua (phiên khác, web main): thêm tools/blender/ (kịch bản Blender dựng video logo + hai ngôi sao va chạm, preview, render 4K).
- PHÁT HIỆN: tools/blender/*.py có biến PHI và chú thích "xoắn ốc vàng"/φ, thư mục đang phục vụ công khai (dreamlabs.vn/tools/blender/README.md trả 200) → lộ bí mật thiết kế.
- Giao: session_012QLWn77cSpWfF9T96g1vcm đổi tên/xóa chú thích, rà toàn repo, loại tools/ khỏi bản xuất bản web, kiểm tra 390/1440px, không force push. Hạn mức 25/11: 1/2. Dấu vết trong lịch sử git vẫn còn (chờ chủ studio quyết).
- Web live: trang chủ 200 (lần đầu ~0,95s, không còn lỗi kết nối), blog, /en/, /ja/, sitemap 200; không tràn ngang; trang chủ không lộ φ.
- Bài 5 vẫn chờ duyệt (giờ dự kiến 24/11 đã qua; sẽ đặt giờ mới khi chủ studio duyệt). vidIQ 3 credit.
- Chờ chủ studio: duyệt bài 5 + cách đăng X/FB; chốt gói Motion (bài 26); có xử lý lịch sử git công khai không.

### 25/11 – Quy tắc đăng mới của chủ studio
- Không dùng công cụ tốn phí để đăng (bỏ X qua vidIQ, thôi đọc bình luận qua vidIQ). vidIQ chỉ để đăng IG + TikTok (0 credit).
- Chỉ dùng ảnh/video CÓ SẴN trên dreamlabs.vn, không vẽ/dựng thêm; chỉ viết caption + hashtag chuẩn SEO.
- 2 bài/ngày vào giờ rảnh: 12:00 và 20:30 (giờ VN). Ưu tiên video và ảnh thật sản phẩm (motion, edit video, web/landing mockup).
- Bài 5 (ảnh AI demo CRM/báo giá/báo cáo) DUYỆT, đã hẹn IG + TikTok 25/11 12:00 (postId 618c0cc9…; X không đăng).
- Bài 6 nháp: video motion Calvente 9:16 (media/sm-motion-calvente.mp4), postId 27a0b553-eebb-49f9-8002-0f169f124e94, IG + TikTok 25/11 20:30, chờ duyệt.

## 2026-11-26
- Web: 5 trang chính 200; không tràn ngang 390/1440px; tools/ đã 404 (phiên session_012QLWn77cSpWfF9T96g1vcm xong, commit 55cdf566 đổi tên biến trung tính + loại tools/ khỏi bản xuất bản). Phiên khác thêm 10 bài blog (0a66e341).
- Bài 5: IG https://www.instagram.com/p/DgJurf0lgua/ (25/11). TikTok 25/11 bị từ chối (cỡ ảnh) → đăng lại bản ảnh 1080px: https://www.tiktok.com/@ka.ka.shiii/photo/7712340521045331221 (26/11 12:00).
- 12:28 VN: nhận tin từ phiên session_012QLWnBQ7zJGRqRrtRW75Lc: chủ studio yêu cầu NGỪNG toàn bộ đăng bài MXH tự động (mọi thương hiệu, mọi công cụ) cho tới khi tự bật lại. Từ nay điều phối sáng: không soạn nháp, không lên lịch, không publish. Không còn bài nào đang hẹn giờ. Nháp bài 6 (postId 27a0b553…) giữ nguyên, KHÔNG đăng.

## 2026-11-27 (sáng, 07:40 VN)
- Hôm qua (phiên khác, web main): demo concept mới đồng hồ, spa/mỹ phẩm, resort/khách sạn, BĐS hạng sang (ảnh Pexels, logo làm mờ) + trang ngành + 5 bài blog; dựng lại lưới mẫu và sitemap.
- Web live: trang chủ, blog (1 lần lỗi mạng, thử lại 3 lần 200), /en/, /ja/, sitemap, 4 trang ngành mới 200; tools/ 404; không tràn ngang 390/1440px; không lộ φ.
- MXH: TẠM DỪNG theo yêu cầu chủ studio (26/11) — không soạn nháp, không lên lịch, không đăng.
- Giao việc: không.
- 27/11 chủ studio chốt: KHÔNG xóa lịch sử git công khai. Gói Motion theo web: Cơ bản 2tr/video, Chuyên nghiệp 5tr/3 video (dự án dài/3D báo giá riêng); website Cao cấp "liên hệ". Đã sửa bài 26 trong lich-dang.json cho khớp web (MXH vẫn tạm dừng).

## 2026-11-28 (sáng, 07:40 VN) – SỰ CỐ
- dreamlabs.vn KHÔNG truy cập được: DNS trả NXDOMAIN ngay từ máy chủ .vn (VNNIC) → tên miền không còn trong vùng .vn (khả năng: hết hạn, bị tạm ngừng do chưa khai báo/xác thực hồ sơ, hoặc nhà đăng ký gỡ). harryle1001.github.io/DreamLabs-Studio/ chuyển hướng về dreamlabs.vn nên cũng chết → toàn bộ web đang sập với khách.
- Code web bình thường; commit mới nhất b08eaa95 (gỡ email chủ studio khỏi menu/chân trang, phiên khác).
- Cần chủ studio: đăng nhập nhà đăng ký tên miền kiểm tra trạng thái/hạn/hồ sơ. Tạm thời có thể gỡ CNAME để web chạy ở địa chỉ github.io (chờ duyệt, chưa làm).
- MXH vẫn tạm dừng. Không giao phiên mới.

## 2026-11-29 (sáng, 07:40 VN)
- dreamlabs.vn ĐÃ HOẠT ĐỘNG LẠI: trang chủ, blog, /en/, /ja/, bảng giá, sitemap 200; tools/ 404; không tràn ngang 390/1440px. Lỗi console duy nhất là tài nguyên bên thứ ba bị proxy máy kiểm tra chặn (không phải lỗi web).
- Code web không đổi từ 28/11 (mới nhất b08eaa95). Phiên con: không có phiên đang chạy.
- Nên: chủ studio vẫn kiểm tra hồ sơ/hạn tên miền tại nhà đăng ký để tránh bị ngừng lại.
- MXH vẫn tạm dừng (không soạn nháp, không lên lịch, không đăng). Không giao phiên mới.

## 2026-11-30 (sáng, 07:40 VN)
- Web live: trang chủ, blog, /en/, /ja/, bảng giá, sitemap 200; tools/ 404; không tràn ngang 390/1440px.
- Hôm qua (phiên khác) repo web thêm CLAUDE.md, .claude/skills, hook cloud. PHÁT HIỆN: dreamlabs.vn/CLAUDE.md và /README.md được phát hành công khai, CLAUDE.md ghi rõ quy tắc tỷ lệ thiết kế bí mật. ĐÃ SỬA: _config.yml loại CLAUDE.md, README.md, build.js, package*.json (commit eac9b7d1 trên main) → nay 404.
- Còn tồn: repo GitHub công khai vẫn đọc được CLAUDE.md và .claude/skills/dreamlabs-web/SKILL.md (có nhắc quy tắc). Chờ chủ studio quyết: đổi chữ trung tính, hay để repo riêng tư.
- MXH vẫn tạm dừng. Không giao phiên mới.

## 2026-12-01 (sáng, 07:40 VN)
- Hôm qua (phiên khác, web main): 7 video mẫu mới từ cảnh quay thật, demo thay ảnh thật, thêm mẫu sản phẩm xoay 360° dựng 3D (tai nghe, chai nước hoa…).
- PHÁT HIỆN: mô tả một mẫu motion (VI/EN/JA) ghi "chuyển cảnh theo nhịp tỷ lệ vàng" → lộ bí mật thiết kế. ĐÃ SỬA cụm từ trung tính, build lại, kiểm tra local 390/1440 không tràn, không lỗi mới; đẩy main 77e2fb74; web live đã sạch.
- Web live: trang chủ, /en/, /ja/, /lab/, bảng giá, sitemap 200; tools/ và CLAUDE.md 404.
- Còn tồn (chờ chủ studio): repo GitHub công khai vẫn đọc được CLAUDE.md, .claude/skills/dreamlabs-web/SKILL.md có nhắc quy tắc.
- MXH vẫn tạm dừng. Không giao phiên mới.

## 2026-12-02 (sáng, 07:40 VN)
- Hôm qua (máy nhà): render lại 14 mẫu xoay 360° bằng GPU (1600px, nhiều sample hơn) + script render_360_gpu.ps1; đã lên web.
- Web live: trang chủ, blog, /en/, /ja/, /lab/, bảng giá, sitemap 200; tools/ và CLAUDE.md 404; không tràn ngang 390/1440px; quét chữ cấm trên web: sạch.
- Làm bản so sánh CPU (cloud, bản cũ) và GPU (máy nhà): dreamlab-ops/so-sanh-cpu-gpu.html — GPU nét hơn rõ ở kính, kim loại, cạnh nhỏ.
- MXH: vẫn tạm dừng đăng. Ảnh bài 7–30 đã thay bằng concept trên web (01/12); bài 7 chờ duyệt, caption 8–30 chờ viết lại sau khi duyệt.
- Không giao phiên mới.

## 2026-12-03 (sáng, 07:40 VN) – SỰ CỐ BẢO MẬT ĐÃ SỬA
- Bản "Tự lưu" từ máy nhà (b11487d6, 02/12 15:43) thêm file .nojekyll + thư mục docs/giam-doc → GitHub Pages bỏ qua _config.yml, phát hành công khai CLAUDE.md, README, .claude/, tools/, build.js và SỔ CHIẾN LƯỢC (chien-luoc.md, tinh-trang.md: mục tiêu Q1, đề xuất kinh doanh) trên dreamlabs.vn ~17 giờ.
- ĐÃ SỬA (a6d26e41 trên main): xóa .nojekyll, thêm docs/ vào exclude. Kiểm tra lại: các file nội bộ 404; trang chủ, EN, JA, lab, blog, bảng giá, sitemap, CSS/JS, video 200; không tràn 390/1440px.
- Còn tồn: repo GitHub công khai vẫn đọc được docs/giam-doc và .claude (chờ chủ studio quyết: chuyển repo riêng tư hoặc bỏ docs khỏi repo). Script tự lưu ở máy nhà cần không commit .nojekyll/docs nữa.
- Hôm qua (phiên khác): 10 phim Concept ngành cao cấp; đổi tên thương hiệu tự đặt thành "Concept <ngành>".
- MXH vẫn tạm dừng; bài 7 chờ duyệt. Không giao phiên mới.
- 03/12 chủ studio chọn: tách sổ, giữ repo web công khai. Đã xóa docs/giam-doc khỏi repo web (7b1f8099), .gitignore chặn .nojekyll + docs/, CLAUDE.md/skill/agent đổi chữ trung tính. Lưu ý: repo CONG-TY-NOBEN cũng đang CÔNG KHAI.

## 2026-12-04 (sáng, 07:40 VN)
- Web live: trang chủ, blog, /en/, /ja/, /lab/, bảng giá, sitemap 200; tools/, CLAUDE.md, sổ giám đốc 404; không tràn 390/1440px; quét chữ cấm (ngoài tools/): sạch. Không có .nojekyll, không có docs/ trên main.
- Repo web: không commit mới từ 03/12 (máy nhà chưa tự lưu lại).
- CONG-TY-NOBEN vẫn CÔNG KHAI: chờ chủ studio tự chuyển riêng tư trên điện thoại (proxy chặn đổi cài đặt).
- MXH tạm dừng; bài 7 chờ duyệt. Không giao phiên mới.

## 2026-12-05 (sáng, 07:40 VN)
- Web live: trang chính, bảng giá, sitemap 200; tools/, CLAUDE.md, sổ giám đốc 404; không tràn 390/1440px; quét chữ cấm: sạch. Repo web không commit mới.
- CONG-TY-NOBEN vẫn công khai (chờ chủ studio). vidIQ làm mới credit hôm nay (05/12) nhưng MXH vẫn tạm dừng; bài 7 chờ duyệt. Không giao phiên mới.

## 2026-12-06 (sáng, 07:40 VN)
- 05/12: cài skill ponytail (2 repo, không hook); giới hạn context 200k trong .claude/settings.json 2 repo; script tools/claude-200k.ps1 cho máy nhà. Biến môi trường cloud: proxy chặn, chủ studio tự đặt trong Settings.
- Máy nhà (phiên khác): script render tìm Blender ở ổ E: (máy mới).
- Web live: trang chính, bảng giá, sitemap 200; file nội bộ 404; không tràn 390/1440px; quét chữ cấm: sạch.
- CONG-TY-NOBEN vẫn công khai. MXH tạm dừng; bài 7 chờ duyệt. Không giao phiên mới.

## 2026-12-07 (sáng, 07:40 VN)
- Web live: trang chính, bảng giá, sitemap 200; file nội bộ 404; không tràn 390/1440px; quét chữ cấm: sạch. Repo web không commit mới.
- CONG-TY-NOBEN vẫn công khai. MXH tạm dừng; bài 7 chờ duyệt. Không giao phiên mới.

## 2026-12-08 (sáng, 07:40 VN)
- Web live: trang chính, bảng giá, sitemap 200; file nội bộ 404; không tràn 390/1440px; quét chữ cấm: sạch. Repo web không commit mới (2 ngày).
- CONG-TY-NOBEN vẫn công khai. MXH tạm dừng; bài 7 chờ duyệt. Không giao phiên mới.

## 2026-12-09 (sáng, 07:40 VN)
- Web live: trang chính, bảng giá, sitemap 200; file nội bộ 404; không tràn 390/1440px; quét chữ cấm: sạch. Repo web không commit mới (3 ngày).
- CONG-TY-NOBEN vẫn công khai. MXH tạm dừng; bài 7 chờ duyệt. Không giao phiên mới.

## 2026-12-10 (sáng, 07:40 VN)
- 09/12 (phiên khác, PR #2–#6): giá "Liên hệ" toàn site, nút Zalo trái, WhatsApp + Messenger nổi, link Facebook Page Dream Labs (đã có Page), GTM, llms.txt (link dịch vụ đều 200).
- Máy mới SEVERLAB tự lưu đưa graphify-out/ (bản đồ mã nguồn, 240 file) lên repo → web phát hành công khai. ĐÃ CHẶN (637b0b74, _config exclude) → 404; trang chính vẫn 200.
- Web live: không tràn 390/1440px; lỗi console chỉ do GTM bị proxy máy kiểm tra chặn. Quét chữ cấm: sạch.
- Lưu ý MXH: bài 26 còn ghi giá cụ thể, web nay ghi "Liên hệ" → sửa khi viết lại caption.
- CONG-TY-NOBEN vẫn công khai. MXH tạm dừng; bài 7 chờ duyệt. Không giao phiên mới.

## 2026-12-11 (sáng, 07:40 VN)
- Web live: trang chính, bảng giá, sitemap, llms.txt 200; tools/, CLAUDE.md, sổ, graphify-out 404; không tràn 390/1440px; lỗi console chỉ GTM bị proxy chặn; quét chữ cấm: sạch. Repo web không commit mới ngoài 637b0b74.
- CONG-TY-NOBEN vẫn công khai. MXH tạm dừng; bài 7 chờ duyệt. Không giao phiên mới.

## 2026-12-12 (sáng, 07:40 VN)
- 11/12 SEVERLAB tự lưu: thêm .codex/ (cấu hình Codex), AGENTS.md, các skill thiết kế (113 file). AGENTS.md bị phát hành công khai → ĐÃ CHẶN (_config exclude), nay 404. .codex/ vốn không phát hành (thư mục dấu chấm). Nội dung không lộ quy tắc thiết kế.
- Web live: trang chính, bảng giá, sitemap, llms.txt 200; file nội bộ 404; không tràn 390/1440px; quét chữ cấm: sạch.
- CONG-TY-NOBEN vẫn công khai. MXH tạm dừng; bài 7 chờ duyệt. Không giao phiên mới.

## 2026-12-13 (sáng, 07:40 VN)
- Web live: trang chính, bảng giá, sitemap, llms.txt 200; tools/, CLAUDE.md, AGENTS.md, sổ, graphify-out 404; không tràn 390/1440px; quét chữ cấm: sạch. Repo web không commit mới (ngoài chặn AGENTS.md).
- CONG-TY-NOBEN vẫn công khai. MXH tạm dừng; bài 7 chờ duyệt. Không giao phiên mới.

## 2026-12-14 (sáng, 07:40 VN)
- Web live: trang chính, bảng giá, sitemap, llms.txt 200; file nội bộ 404; không tràn 390/1440px; quét chữ cấm: sạch. Repo web không commit mới.
- CONG-TY-NOBEN vẫn công khai. MXH tạm dừng; bài 7 chờ duyệt. Không giao phiên mới.

## 2026-12-15 (sáng, 07:40 VN)
- Web live: trang chính, bảng giá, sitemap, llms.txt 200; file nội bộ 404; không tràn 390/1440px; quét chữ cấm: sạch. Repo web không commit mới (4 ngày).
- CONG-TY-NOBEN vẫn công khai. MXH tạm dừng; bài 7 chờ duyệt. Không giao phiên mới.

## 2026-12-16 (sáng, 07:40 VN)
- Web live: trang chính, bảng giá, sitemap, llms.txt 200; file nội bộ 404; không tràn 390/1440px; quét chữ cấm: sạch. Repo web không commit mới (5 ngày).
- CONG-TY-NOBEN vẫn công khai. MXH tạm dừng; bài 7 chờ duyệt. Không giao phiên mới.

## 2026-12-17/18 (sáng, 07:40 VN; lịch 17/12 đến muộn, gộp)
- 17/12 (phiên khác, PR #7–#8): CLAUDE.md thêm quy tắc tìm mã nguồn mở trước khi tự viết và trỏ định hướng SEO chung 3 công ty (repo Obsidian-Vault). Không lộ quy tắc thiết kế.
- Web live: trang chính, bảng giá, sitemap, llms.txt 200; file nội bộ 404; không tràn 390/1440px; quét chữ cấm: sạch.
- CONG-TY-NOBEN vẫn công khai. MXH tạm dừng; bài 7 chờ duyệt. Không giao phiên mới.
