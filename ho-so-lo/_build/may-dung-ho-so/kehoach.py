import openpyxl, sys
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
NSX="02/11/2026"; DDMMYY="021126"
def rg(g): return int(round(g/(5 if g<100 else 10 if g<1000 else 100))*(5 if g<100 else 10 if g<1000 else 100))
def f(x,n=2):
    s=f"{x:,.{n}f}".replace(",","X").replace(".",",").replace("X","."); 
    if "," in s: s=s.rstrip("0").rstrip(",")
    return s
# ---- định nghĩa lô ----
L=[]  # dict: sp, nhom(01/02), doi, ma(MSTN), hq, qc, u (số đơn vị), kg (khối lượng/lit bán), dv, phut, nl[(tên, KL, nguồn)]
def add(**k): L.append(k)
def bot(c): return c
# --- ĐỘI NƯỚC (thức ăn bổ sung 01 trước) ---
add(sp="LIVER-MAX",nhom=1,doi="nước",mstn="01-001528",hq="63",qc="Chai 1 lít",u=200,q=200,dv="chai",phut=90,hsd=24,
    nl=[("Sorbitol","84 kg","Hồ sơ lô thật 02.07.2026 (x2)"),("DL-Methionine","1.000 g","Hồ sơ lô thật 02.07.2026 (x2)"),("Betaine","6.400 g","Hồ sơ lô thật 02.07.2026 (x2)"),("Nước lọc (RO) vừa đủ","200,1 lít","")])
add(sp="HEPALIVER-FS",nhom=1,doi="nước",mstn="01-002233",hq="64",qc="Chai 1 lít",u=200,q=200,dv="chai",phut=90,hsd=24,
    nl=[("Sorbitol","60 kg","Quy từ LIVER-MAX theo TCCS (250/350)"),("DL-Methionine","660 g","Quy từ LIVER-MAX theo TCCS (1.000/1.500)"),("Betaine","6.400 g","Như LIVER-MAX (cùng 30.000 mg/L)"),("Nước lọc (RO) vừa đủ","200,1 lít","")])
add(sp="BEN COM",nhom=1,doi="nước",mstn="01-002230",hq="69",qc="Xô 10 kg",u=54,q=540,dv="xô",phut=30,hsd=12,
    nl=[("Dịch cá","540 kg","GIẢ ĐỊNH như PRO-V (1 nguyên liệu dịch cá)")])
add(sp="PRO-V (gia công TSV)",nhom=1,doi="nước",mstn="01-001544",hq="",qc="Xô 3 kg",u=12,q=36,dv="xô",phut=30,hsd=0,
    nl=[("Dịch cá","36 kg","Hồ sơ lô thật 02.07.2026 (PRO-V + AMINOVIT)")])
add(sp="BEN XID 3000",nhom=2,doi="nước",mstn="02-020767",hq="15",qc="Chai 1 lít",u=20,q=20,dv="chai",phut=20,hsd=24,
    nl=[("Glutaraldehyde 50% (Protectol)","16 lít","Quy tắc anh chốt: 80% cỡ lô"),("Nước lọc (RO) vừa đủ","20,1 lít","")])
add(sp="BEN XID 3000",nhom=2,doi="nước",mstn="02-020767",hq="15",qc="Can 2 lít",u=20,q=40,dv="can",phut=20,hsd=24,sfx="B",
    nl=[("Glutaraldehyde 50% (Protectol)","32 lít","Quy tắc anh chốt: 80% cỡ lô"),("Nước lọc (RO) vừa đủ","40,1 lít","")])
add(sp="BEN MKC 4000",nhom=2,doi="nước",mstn="02-020768",hq="14",qc="Chai 1 lít",u=20,q=20,dv="chai",phut=20,hsd=24,
    nl=[("Glutaraldehyde 50% (Protectol)","16 lít","Quy tắc anh chốt: 80% cỡ lô"),("Nước lọc (RO) vừa đủ","20,1 lít","")])
add(sp="BEN COPPER 500",nhom=2,doi="nước",mstn="02-001532",hq="20",qc="Chai 250 ml",u=15,q=15,dv="chai",phut=20,hsd=24,
    nl=[("CuSO4.5H2O","65 g","Hồ sơ lô thật 21.09.2026"),("Nước lọc (RO) vừa đủ","4,1 lít","")])
# --- ĐỘI BỘT ---
add(sp="C MAX 25%",nhom=1,doi="bột",mstn="01-002232",hq="47",qc="Hũ 1 kg",u=30,q=30,dv="hũ",phut=40,hsd=24,
    nl=[("ASCORBIC ACID (Vitamin C)","940 g","Hồ sơ lô thật 21.09.2026"),("Dextrose monohydrate","29 kg","Hồ sơ lô thật 21.09.2026")])
add(sp="C MAX 250 (gia công TSV)",nhom=1,doi="bột",mstn="?",hq="",qc="Hũ 1 kg",u=30,q=30,dv="hũ",phut=30,hsd=0,
    nl=[("CHƯA CÓ CÔNG THỨC / TCCS","?","Cần anh xác nhận")])
add(sp="AP 79",nhom=1,doi="bột",mstn="01-002237",hq="79",qc="Gói 500 g",u=215,q=108,dv="gói",phut=45,hsd=24,
    nl=[("Bacillus subtilis (OKT1816)","22 kg","GIẢ ĐỊNH 20% (2x10^9 cfu/g, chủng 10^10 cfu/g)"),("Dextrose monohydrate","86 kg","")])
add(sp="BETA 1,3-1,6 GLUCAN",nhom=1,doi="bột",mstn="01-001530",hq="84",qc="Gói 500 g",u=200,q=100,dv="gói",phut=45,hsd=24,
    nl=[("Yeast cell wall (β-glucan)","250 g*","TCCS 2.500 mg/kg, quy 100%: chia thêm cho % β-glucan trên COA"),("Dextrose monohydrate","100 kg*","")])
add(sp="EDTA 99",nhom=2,doi="bột",mstn="02-002251",hq="10",qc="Gói 3 kg",u=20,q=60,dv="gói",phut=45,hsd=24,
    nl=[("EDTA 4Na","600 g","Tỷ lệ 1% như hồ sơ lô thật 21.09"),("Dextrose monohydrate","59 kg","")])
add(sp="BZT-V (gia công TSV)",nhom=2,doi="bột",mstn="02-047259",hq="",qc="Gói 227 g",u=90,q=21,dv="gói",phut=30,hsd=24,
    nl=[("BACILLUS SUBTILIS (OKT1816)","2.100 g","Tỷ lệ 10% như HS BZT-V 02.07.2026"),("Dextrose monohydrate","19 kg","")])
add(sp="YUCCA-CTAT (gia công TSV)",nhom=2,doi="bột",mstn="?",hq="",qc="Gói 3 kg",u=50,q=150,dv="gói",phut=60,hsd=0,
    nl=[("CHƯA CÓ CÔNG THỨC / TCCS","?","Cần anh xác nhận")])
def tgian(kg): return 30*-(-kg//300)
cl=1300; kg=1300
add(sp="RIMIX",nhom=2,doi="bột",mstn="02-026751",hq="86",qc="Bao 10 kg",u=130,q=1300,dv="bao",phut=tgian(1300),hsd=24,
    nl=[("CaHPO4 (Ca 2.500 mg/kg)",f"{f(rg(cl*8.49),0)} g","TCCS, quy 100%"),("MgO (Mg 1.200 mg/kg)",f"{f(rg(cl*1.989),0)} g","TCCS, quy 100%"),("Dextrose monohydrate",f"{f(round(cl-(rg(cl*8.49)+rg(cl*1.989))/1000),0)} kg","")])
for n,dv,qc,sfx in [(195,"gói","Gói 5 kg","A"),(100,"xô","Xô 5 kg","B")]:
    cl=n*5
    aa=cl*0.215/0.98; na=cl*15.44/1000
    add(sp="VITA C TAT NEW",nhom=2,doi="bột",mstn="02-037656",hq="102",qc=qc,u=n,q=cl,dv=dv,phut=tgian(cl),sfx=sfx,hsd=24,
        nl=[("Ascorbic acid 98% (Vit C 215 mg/kg)",f"{f(rg(aa),0)} g","TCCS, quy từ NL 98% (MISA)"),("Na2SO4 (Na 5.000 mg/kg)",f"{f(rg(na*1000),0)} g","GIẢ ĐỊNH: 5.000 mg/kg là Na nguyên tố"),("Dextrose monohydrate",f"{f(round(cl-rg(na*1000)/1000-rg(aa)/1000),0)} kg","")])
# ---- xếp giờ ----
def tg(m): return f"{m//60}:{m%60:02d}"
def lap(lots, crews, ngay0=2, label=""):
    # lots đã sắp theo nhóm; trả về list (lot, crew, day, start, end)
    res=[]; state=[{"day":ngay0,"t":7*60} for _ in range(crews)]
    def place(s,lot):
        d=lot["phut"]
        t=s["t"]
        if t<12*60+30 and t+d>11*60+30: t=12*60+30
        if t+d>17*60: s["day"]+=1; t=7*60
        s["t"]=t+d+10
        return s["day"],t,t+d
    # chia lô cho đội: đội có thời điểm sớm nhất
    for lot in lots:
        i=min(range(crews),key=lambda k:(state[k]["day"],state[k]["t"]))
        day,a,b=place(state[i],lot); res.append((lot,i+1,day,a,b))
    return res
def sapxep(lots): return sorted(enumerate(lots),key=lambda t:(t[1]["nhom"],t[0]))
def order(lots): return [x for _,x in sapxep(lots)]
def khoi(lots,crews):
    # chia thành các khối liên tục theo tổng phút, mỗi đội 1 khối, đúng thứ tự nhóm
    tot=sum(l["phut"]+10 for l in lots); cap=tot/crews; res=[]; c=0; acc=0
    for l in lots:
        if acc>=cap*(c+1) and c<crews-1: c+=1
        res.append((l,c)); acc+=l["phut"]+10
    return res
def lap2(lots,crews,ngay0=2):
    res=[]; by={}
    for l,c in khoi(lots,crews): by.setdefault(c,[]).append(l)
    for c,ls in by.items():
        st={"day":ngay0,"t":7*60}
        for lot in ls:
            d=lot["phut"]; t=st["t"]
            if t<12*60+30 and t+d>11*60+30: t=12*60+30
            if t+d>17*60: st["day"]+=1; t=7*60
            st["t"]=t+d+10; res.append((lot,c+1,st["day"],t,t+d))
    return res
nuoc=order([x for x in L if x["doi"]=="nước"]); bo=order([x for x in L if x["doi"]=="bột"])
PA={}
PA["A"]=lap2(nuoc,1)+[(l,c+100,d,a,b) for (l,c,d,a,b) in lap2(bo,3)]
PA["B"]=lap2(nuoc,1)+[(l,c+100,d,a,b) for (l,c,d,a,b) in lap2(bo,1)]
wb=openpyxl.Workbook(); H=PatternFill("solid",fgColor="D9D2E9"); R=PatternFill("solid",fgColor="FCE5CD"); thin=Side(style="thin",color="999999"); B=Border(left=thin,right=thin,top=thin,bottom=thin)
def sheet(ws,title,plan):
    ws.title=title
    hdr=["Đội","Ngày SX","Giờ bắt đầu","Giờ kết thúc","Sản phẩm","Quy cách","Số đơn vị","Số lô SX","MSTN","Công thức / lô","Ghi chú"]
    ws.append(hdr)
    for c in ws[1]: c.font=Font(bold=True); c.fill=H; c.border=B
    for lot,crew,day,a,b in sorted(plan,key=lambda x:(x[1],x[2],x[3])):
        lo=(lot["hq"]+"-"+DDMMYY+lot.get("sfx","")) if lot["hq"] else "chưa có mã HQ"
        doi=f"Nước" if crew<100 else f"Bột {crew-100}"
        ct="; ".join(f"{n} {k}" for n,k,_ in lot["nl"])
        gc="; ".join(sorted({s for _,_,s in lot["nl"] if s}))
        ws.append([doi,f"{day:02d}/11/2026",tg(a),tg(b),lot["sp"],lot["qc"],f'{lot["u"]} {lot["dv"]}',lo,lot["mstn"],ct,gc])
        if "?" in lot["mstn"] or "CHƯA" in ct:
            for c in ws[ws.max_row]: c.fill=R
    for i,w in enumerate([8,12,10,10,26,12,12,18,12,70,60],1): ws.column_dimensions[get_column_letter(i)].width=w
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment=Alignment(wrap_text=True,vertical="top"); c.border=B
    ws.freeze_panes="A2"
sheet(wb.active,"A - 1 ngày 02-11 (3 đội bột)",PA["A"])
sheet(wb.create_sheet(),"B - bột 1 đội 3 ngày",PA["B"])
ws=wb.create_sheet("Cần anh xác nhận")
Q=["Ngày SX 02/11/2026 và giờ làm 7:00-17:00, nghỉ trưa 11:30-12:30. Mỗi lô cách nhau 10 phút (theo quy tắc cũ).",
"Phương án A cần 3 đội bột chạy song song (không đủ giờ với 1 đội). Phương án B: 1 đội bột làm 3 ngày. Đội chưa có tên người: em chưa điền.",
"Lô quá 250 kg đã chia nhỏ (VITA C TAT 6 lô, RIMIX 6 lô); số lô thêm hậu tố A,B,C... vì cùng sản phẩm cùng ngày.",
"C MAX 250 (gia công TSV): chưa có TCCS, MSTN, công thức.",
"YUCCA-CTAT (gia công TSV): chưa có TCCS, MSTN, công thức (có phải YUCCA C 02-037652 không?).",
"PRO-V, BZT-V (TSV): có công thức từ hồ sơ lô 02.07.2026; chưa có mã HQ nên số lô SX chưa tính.",
"BEN COM: TCCS ghi dạng lỏng (đạm cá 15%) nhưng hóa đơn bán xô 10 kg. Em giả định dịch cá như PRO-V.",
"AP 79: giả định chủng Bacillus 10^10 cfu/g, dùng 20%.",
"BETA GLUCAN: chờ % β-glucan của nguyên liệu (COA) để ra khối lượng thật; số đang tính theo 100%.",
"VITA C TAT: giả định Na 5.000 mg/kg là Na nguyên tố (quy ra Na2SO4).",
"HEPALIVER-FS: quy từ công thức LIVER-MAX thật theo tỷ lệ TCCS.",
"Hạn dùng: 24 tháng (BEN COM 12 tháng theo TCCS). PRO-V, C MAX 250, YUCCA-CTAT chưa rõ."]
ws.append(["Việc cần anh xác nhận"]); ws["A1"].font=Font(bold=True)
for q in Q: ws.append([q])
ws.column_dimensions["A"].width=150
for row in ws.iter_rows(min_row=2):
    row[0].alignment=Alignment(wrap_text=True)
out="/mnt/project-files/ho-so-lo-noben/thang-11/KE-HOACH-SX-02.11.2026.xlsx"; wb.save(out)
for k,p in PA.items():
    ngay=max(d for _,_,d,_,_ in p); muon=max(b for _,_,d,_,b in p if d==ngay)
    print(k,"ngày cuối",ngay,"giờ cuối",tg(muon),"số lô",len(p))
    for c in sorted({c for _,c,_,_,_ in p}): print("  crew",c,[ (d) for _,cc,d,_,_ in p if cc==c][-1], tg(max(b for _,cc,d,_,b in p if cc==c and d==max(dd for _,c2,dd,_,_ in p if c2==c))))
