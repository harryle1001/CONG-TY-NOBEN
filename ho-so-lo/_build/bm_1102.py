# Biểu mẫu 12 quy định cho ngày SX 02/11/2026 (dữ liệu lấy từ kế hoạch lô trong NOBEN_KH, bảng kê MISA tháng 11).
# Dùng: python3 bm_1102.py <thư mục mẫu biểu mẫu> <thư mục ra> <bang-ke.csv>   (NOBEN_KH mặc định /tmp/kh)
import sys, os, re, csv, io, contextlib, collections
SRC, OUT, CSV = sys.argv[1], sys.argv[2], sys.argv[3]
sys.argv = ["x", "", OUT]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_2109 as B
KH = os.environ.get("NOBEN_KH", "/tmp/kh"); sys.path.insert(0, KH)
with contextlib.redirect_stdout(io.StringIO()):
    from lots import K, prep
import docx
from docx.oxml.ns import qn
NGAY, NGAY_HSD = "02/11/2026", "02/11/2028"
ptext, set_par_text, set_cell, replace_all, fill_rows, rows, cells = B.ptext, B.set_par_text, B.set_cell, B.replace_all, B.fill_rows, B.rows, B.cells
DATE_PAIRS = [("04 THÁNG 09 NĂM 2026", "02 THÁNG 11 NĂM 2026"), ("13 THÁNG 06 NĂM 2026", "02 THÁNG 11 NĂM 2026"),
              ("04 tháng 09 năm 2026", "02 tháng 11 năm 2026"), ("04 Tháng 09 năm 2026", "02 Tháng 11 năm 2026"),
              ("04 tháng 09 Năm 2026", "02 tháng 11 Năm 2026"), ("04/092026", NGAY), ("04/09/2028", NGAY_HSD), ("04/09/2026", NGAY)]
plan = sorted(K.PA["A"], key=lambda x: (x[1] > 100, x[1], x[2], x[3]))
LOTS = [prep(l, c, a) + () if False else (prep(l, c, a), c, a, b) for l, c, a, b in [(p[0], p[1], p[3], p[4]) for p in plan]]
def hm(m): return f"{m//60} giờ {m%60} phút"
SPL = []
for L, crew, a, b in LOTS:
    SPL.append(dict(ten=L["sp"], lo=L["lo"], qc=L["qc"].upper(), sl=f'{L["u"]} {L["dv"].capitalize()}', doi="nuoc" if L["doi"] == "nước" else "bot", L=L, end=b))
def tong(vals):  # cộng các chuỗi "1.900 g" / "58,2 kg" / "40,1 lít"
    t = collections.OrderedDict()
    for n, k in vals:
        m = re.match(r"([\d\.,]+)\s*(kg|g|lít)", k.replace("*", ""))
        if not m: continue
        v = float(m.group(1).replace(".", "").replace(",", ".")); u = m.group(2)
        if u == "g": v, u = v / 1000, "kg"
        key = (re.sub(r"\s*vừa đủ", "", n), u); t[key] = t.get(key, 0) + v
    def fmt(v, u):
        d = lambda x: f"{x:,.0f}".replace(",", ".")
        if u == "kg":
            if v < 10:
                g = v * 1000; g = int(round(g / (5 if g < 100 else 10 if g < 1000 else 100)) * (5 if g < 100 else 10 if g < 1000 else 100)); return f"{d(g)} g"
            if v < 100: return (f"{v:.1f}".rstrip("0").rstrip(".")).replace(".", ",") + " kg"
            return f"{d(v)} kg"
        return (d(v) if v >= 100 else f"{v:.1f}".rstrip("0").rstrip(".").replace(".", ",")) + " lít"
    return [(n, fmt(v, u)) for (n, u), v in t.items()]
NLT = tong([(n, k) for s in SPL for n, k in s["L"]["nl"] if k != "……"])
# bao bì: gộp theo tên; kích thước theo mẫu đã biết, chưa biết để trống "……" (hỏi anh)
SIZE = {"Hũ 1KG": "Cao: 145mm Đ/K: 115mm", "Túi PE 1kg": "Cao: 300mm ngang: 210mm", "Túi PE 500g": "Cao: 270mm ngang: 170mm", "Túi 3kg": "Cao: 390mm ngang: 310mm",
        "Chai 1 lít (BVT2)": "Cao: 238mm Đ/K: 86mm", "Bộ chai 250ml": "Cao: 150mm Đ/K: 60mm", "Xô 10 kg": "Cao: 350mm Đ/K: 300mm", "Xô 3 kg": "Cao: 189mm Đ/K: 176mm", "Xô 5kg": "Cao: 260mm Đ/K: 240mm", "Bao 10kg": "Cao: 560mm ngang: 400mm", "Túi 5kg": "Cao: 390mm ngang: 310mm", "Túi 500g": "Cao: 270mm ngang: 170mm", "GÓI zip 227g": "Cao: 220mm ngang: 170mm", "Túi PE 227g": "Cao: 220mm ngang: 170mm", "Túi LƯU MẪU 100g": "Cao: 150mm ngang: 100mm", "Túi 100g (lưu mẫu)": "Cao: 150mm ngang: 100mm", "Chai 100ml (lưu mẫu)": "Cao: 110mm Đ/K: 45mm"}
bb = collections.OrderedDict()
for s in SPL:
    for r in s["L"].get("bb1", []):
        n, u, q = r[0], r[1], r[2]
        try: q = int(q)
        except Exception: continue
        bb[n] = bb.get(n, 0) + q
thung = sum(int(x[2]) for s in SPL for x in s["L"].get("bb2", []) if x[0].upper().startswith("THÙNG") and str(x[2]).isdigit())
# bảng kê MISA: gộp theo ngày + khách
lot_of = lambda ten, dv: next((s for s in SPL if ten in s["ten"] and (dv == "" or dv in s["qc"].lower())), None)
def norm(s): return s.replace("Xo", "xô").replace("Goi", "gói").replace("Hu", "hũ").replace("lit", "lít")
import openpyxl
KHN = {}
_xl = os.environ.get("NOBEN_BANGKE_XLSX", "")
if _xl:
    for r in openpyxl.load_workbook(_xl).active.iter_rows(values_only=True):
        if r and isinstance(r[2], str) and r[2].isdigit(): KHN[r[2]] = r[5]
BK = collections.OrderedDict()
for r in csv.DictReader(open(CSV, encoding="utf-8-sig")):
    if "nguyen lieu" in r["Ten hang"]: continue
    name = re.sub(r"\s*\((?:TA bo sung|XLMT)\)\s*", " ", r["Ten hang"]).strip(" -")
    prod, qc = [x.strip() for x in name.split(" - ")] if " - " in name else (name, "")
    prod = prod.replace("1.3-1.6", "1,3-1,6")
    dv = qc.split()[0].lower() if qc else ""
    s = next((x for x in SPL if any(p.strip() == prod for p in x["ten"].replace("+", "|").split("|")) and (x["L"]["dv"].replace("ô", "o").replace("ó", "o") in qc.replace("ô", "o").lower().replace("hu", "hũ") or True)), None)
    BK.setdefault((r["Ngay HD"], KHN.get(r["So HD"], r["Khach hang"].title())), []).append((prod, qc, int(r["So luong"]), r["Ten hang"]))
def lo_for(prod, qc):
    q = qc.lower()
    cand = [s for s in SPL if any(p.strip() == prod for p in s["ten"].replace("+", "|").split("|"))]
    if prod == "VITA C TAT NEW": cand = [s for s in cand if (("goi" in q and s["L"]["dv"] == "gói") or ("xo" in q and s["L"]["dv"] == "xô"))]
    if prod == "BEN XID 3000": cand = [s for s in cand if (("can" in q) == (s["L"]["dv"] == "can"))]
    return cand[0] if cand else None
def kl_ngay(d): return d
DONVI = {"xo": "xô", "goi": "gói", "hu": "hũ", "chai": "chai", "can": "can", "bao": "bao"}
nsx = f"NSX: {NGAY} HSD: {NGAY_HSD}"
out = os.path.join(OUT, "5-Bieu-mau-12-quy-dinh"); os.makedirs(out, exist_ok=True)
bot = [s for s in SPL if s["doi"] == "bot"]; nuoc = [s for s in SPL if s["doi"] == "nuoc"]
for f in sorted(os.listdir(SRC)):
    if not f.endswith(".docx"): continue
    d = docx.Document(os.path.join(SRC, f)); b = d.element.body; tb = b.findall('.//' + qn('w:tbl')); extra = []
    if f.startswith("8."):
        extra = [("MIRAL N.8; PREMIX KHOÁNG NEW, SUPER CAL; EDTA 99; BZT; PRAWNZYME", "; ".join(s["ten"] for s in bot)),
                 ("AMINOVIT; CANCI MILK; F.X ORGANIC; F.X ENZYME; LIVER-MAX; NO TOXIN; BEN MKC 4000", "; ".join(s["ten"] for s in nuoc))]
    if f.startswith("12."):
        extra = [("2. BIỂU MẪU THU GOM RÁC NGUY HẠI", "BIỂU MẪU THU GOM RÁC NGUY HẠI"), ("TRẠNG THÁI( RẮN/ ƯỚT)", "TRẠNG THÁI  (RẮN/ ƯỚT)"), ("Trạng thái( Rắn/lỏng)", "Trạng thái  (Rắn/lỏng)"), ("Số lượng(kg)", "Số lượng (kg)")]
    replace_all(b, extra + DATE_PAIRS)
    if f.startswith("8."):
        ps = [p for p in b.iter(qn('w:p')) if ptext(p).startswith("Giờ kết thúc sản xuất")]
        set_par_text(ps[0], "Giờ kết thúc sản xuất: " + hm(max(s["end"] for s in bot)))
        set_par_text(ps[1], "Giờ kết thúc sản xuất: " + hm(max(s["end"] for s in nuoc)))
    if f.startswith("3."):
        data = [[NGAY if i == 0 else "", n, k, "Đ"] for i, (n, k) in enumerate(NLT)]
        fill_rows(tb[1], 1, data, proto_idx=2)
    if f.startswith("4."):
        data = [["", NGAY if i == 0 else "", n, SIZE.get(n, "……"), f"{q} cái", "Đ"] for i, (n, q) in enumerate(bb.items())]
        data.append(["", "", "Thùng chứa (carton)", "D400 × R300 × C260 mm", f"{thung} cái", "Đ"])
        for i, r in enumerate(data): r[0] = str(i + 1)
        fill_rows(tb[1], 1, data, proto_idx=2)
    if f.startswith("5."):
        data = [[nsx if i == 0 else "", f'{s["ten"]} – Lô {s["lo"]}', s["qc"], s["sl"], "Đ"] for i, s in enumerate(SPL)]
        fill_rows(tb[0], 1, data, proto_idx=2)
        els = [e for e in b if e.tag != qn('w:sectPr')]
        heads = [i for i, e in enumerate(els) if e.tag == qn('w:p') and ptext(e).strip().startswith(("PHIẾU XUẤT KHO THÀNH PHẨM", "PHIẾU LƯU KHO"))]
        proto = els[heads[0]:heads[1]]; luu_title = els[heads[-1]]
        for e in els[heads[0]:heads[-1]]: b.remove(e)
        import copy
        for (ngay, kh), items in BK.items():
            nb = [copy.deepcopy(e) for e in proto]
            for e in nb:
                if e.tag == qn('w:p') and ptext(e).startswith("Ngày xuất kho"): set_par_text(e, f"Ngày xuất kho: {ngay}")
            t = next(e for e in nb if e.tag == qn('w:tbl'))
            rowsd = []
            for i, (prod, qc, q, raw) in enumerate(items):
                s = lo_for(prod, qc); dvn = DONVI.get(qc.split()[0].lower(), "") if qc else ""
                rowsd.append([nsx if i == 0 else "", f'{prod} – Lô {s["lo"] if s else "……"}', qc.upper().replace("XO", "XÔ").replace("GOI", "GÓI").replace("HU", "HŨ").replace("LIT", "LÍT"), f"{q} {dvn.capitalize()}", kh if i == 0 else ""])
            fill_rows(t, 1, rowsd, proto_idx=2)
            for e in nb: luu_title.addprevious(e)
        tl = b.findall('.//' + qn('w:tbl'))[-1]
        data = [[nsx if i == 0 else "", f'{s["ten"]} – Lô {s["lo"]}', s["qc"], s["sl"], "Chờ xuất bán" if i == 0 else ""] for i, s in enumerate(SPL)]
        fill_rows(tl, 1, data, proto_idx=2)
    if f.startswith("12."):
        tg = sum(int(s["sl"].split()[0]) for s in SPL)
        for tr in b.iter(qn('w:tr')):
            cs = cells(tr); vals = [ptext(c).strip() for c in cs]
            if any(v.startswith("Rác giẻ lau") for v in vals) and tg <= 100:
                for c in cs: set_cell(c, "")
            if any(v.startswith("Rác bao bì nhựa cứng") for v in vals): set_cell(cs[3], "1 kg")
            if any(v.startswith("Bao bì cứng NL") for v in vals): set_cell(cs[3], "1 kg")
    if f.startswith("10."):  # 02/11/2026 là thứ 2
        t = tb[1]
        for tr in rows(t)[1:]:
            cs = cells(tr); vals = [ptext(c) for c in cs]
            if "KHÔNG" in vals:
                for c in cs[1:]: set_cell(c, "")
                set_cell(cs[1], "KHÔNG")
    if f[:2] in ("3.", "4.", "5.", "8."):  # bảng dài: bỏ khoảng trắng thừa trong ô để chữ ký không rơi sang trang trống
        from docx.oxml import OxmlElement
        for t in (b.findall('.//' + qn('w:tbl')) + ([b] if f.startswith('8.') else [])):
            for p in t.iter(qn('w:p')):
                pPr = p.find(qn('w:pPr'))
                if pPr is None:
                    pPr = OxmlElement('w:pPr'); p.insert(0, pPr)
                sp = pPr.find(qn('w:spacing'))
                if sp is None:
                    sp = OxmlElement('w:spacing'); pPr.append(sp)
                sp.set(qn('w:before'), '0'); sp.set(qn('w:after'), '0'); sp.set(qn('w:line'), '240'); sp.set(qn('w:lineRule'), 'auto')
    d.save(os.path.join(out, f))
print("xong", len(SPL), "lô;", len(BK), "phiếu xuất kho")
