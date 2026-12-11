import sys, copy, re, math, os
sys.path.insert(0,'/tmp/kh')
from helpers import *
import docx
W='/home/user/CONG-TY-NOBEN/ho-so-lo/word/'
NSX="02/11/2026"
def ten(t): return t.replace("\n"," ")
def txt(e): return ptext(e)
def tbl_by(doc, *keys):
    out=[]
    for t in doc.element.body.iter(qn('w:tbl')):
        fr=rows(t)[0] if rows(t) else None
        if fr is None: continue
        s=' '.join(ptext(c) for c in cells(fr))
        if all(k in s for k in keys): out.append(t)
    return out
def setcols(tr, d):
    cs=cells(tr)
    for j,v in d.items():
        if j<len(cs): set_cell(cs[j],str(v))
def rewrite(tbl, data, start=1):
    """data: list of dict col->text. Dòng đầu giữ tên người; dòng thêm nhân bản từ dòng 2 (hoặc dòng 1 xóa tên)."""
    rs=rows(tbl)
    first=rs[start]
    proto=copy.deepcopy(rs[start+1] if len(rs)>start+1 else first)
    if len(rs)<=start+1:
        for c in cells(proto): set_cell(c,"")
    for r in rs[start+1:]: tbl.remove(r)
    setcols(first,data[0])
    last=first
    for d in data[1:]:
        nr=copy.deepcopy(proto)
        for c in cells(nr): set_cell(c,"")
        setcols(nr,d); last.addnext(nr); last=nr
def vi(x,n=2):
    s=f"{x:,.{n}f}".replace(",","X").replace(".",",").replace("X","."); 
    if "," in s: s=s.rstrip("0").rstrip(",")
    return s
GAP={ # đơn vị/thùng đã chốt
 ("chai",1.0):20,("chai",0.5):30,("hũ",1.0):24,("gói",3.0):10,("gói",0.5):30,("gói",0.227):30,("chai",0.25):20}
def phan(D,loai):
    if loai=="bot": T={20:(5,5,5,5),30:(10,5,10,5),40:(10,5,20,5),45:(10,5,25,5),60:(15,5,30,10)}
    else: T={20:(5,5,5,5),30:(10,5,10,5),45:(15,5,15,10)}
    return T[D] if D in T else (15,5,D-30,10)
def hm(m): return f"{m//60} giờ {m%60} phút"
def hp(m): return f"{m//60}H{m%60}P"
def build(lot, tpl, out):
    d=docx.Document(W+tpl); body=d.element.body
    roots=[body]+[x._element for s in d.sections for x in (s.header,s.first_page_header,s.even_page_header,s.footer,s.first_page_footer)]
    # --- thông tin cũ từ mẫu
    t1=tbl_by(d,"Số đăng ký")[0] if tbl_by(d,"Số đăng ký") else None
    info=[ptext(c) for r in rows(rows and t1) for c in cells(r)] if t1 is not None else []
    T1=[t for t in body.iter(qn('w:tbl')) if 'MSTN' in ptext(t) or 'Số đăng ký' in ptext(t)][0]
    old_mstn=re.search(r'\d{2}-\d{6}',ptext(T1)).group(0)
    old_colo=re.search(r'Cỡ lô:\s*([^\n]+?)\s*(?:$|Ngày)', ' '.join(ptext(c) for c in cells(rows(T1)[1]))).group(1).strip() if False else None
    # đọc cỡ lô cũ từ ô
    cl_cell=[ptext(c) for c in cells(rows(T1)[1])][-1]
    old_cl=cl_cell.split(":")[-1].strip()
    hdr_txt=''.join(ptext(e) for e in roots[1:2])
    old_name=re.search(r'Tên sản phẩm:\s*(.+?)Ngày ban hành',hdr_txt).group(1).strip()
    old_lo=re.search(r'Lô SX:\s*(\S+?)\s*NSX',hdr_txt).group(1)
    per=lot.get("per"); sz=lot["sz"]
    sp=lot["sp"]; u=lot["u"]; unit=lot["dv"]; UNIT=unit.upper()
    qc_up=f'{UNIT} {lot["szt"]}'   # vd "GÓI 5KG"
    qcd=f'{per if per else "……"} {UNIT} x {lot["szt"]}'
    pairs=[(f"Tên sản phẩm: {old_name}",f"Tên sản phẩm: {sp}")]
    pairs+=[("21/09/2028",lot["hsd"]),("21/09/2026",NSX),("21/09/",NSX[:6])]
    pairs+=[(old_lo,lot["lo"]),(old_mstn,lot["mstn"]),(old_cl,lot["cl"]),(old_cl.replace(",","."),lot["cl"]),(old_cl.replace(" ",""),lot["cl"])]
    if old_name!=sp: pairs.append((old_name,sp))
    for r in roots: replace_all(r,pairs)
    # thông tin chung
    T1=[t for t in body.iter(qn('w:tbl')) if 'MSTN' in ptext(t)][0]
    c0=cells(rows(T1)[0]); set_cell(c0[1],f"Dạng phân liều:\n{qc_up}".replace("\n"," ")) if False else None
    for c in cells(rows(T1)[0]):
        s=ptext(c)
        if s.startswith("Dạng phân liều"): set_par_text(c.findall(qn('w:p'))[-1], qc_up)
        elif s.startswith("Quy cách"): set_par_text(c.findall(qn('w:p'))[-1], qcd)
    # công thức
    nl=lot["nl"]  # [(tên, KL)]
    tf=tbl_by(d,"Tên nguyên liệu","Khối lượng")
    tcan=[t for t in tf if 'lý thuyết' in ptext(rows(t)[0])][0]
    tform=[t for t in tf if t is not tcan][0]
    rewrite(tform,[{0:str(i+1),1:n,3:k} for i,(n,k) in enumerate(nl)])
    rewrite(tcan,[{0:str(i+1),1:n,2:k,3:k} for i,(n,k) in enumerate(nl)])
    # tiêu chuẩn nguyên liệu
    tn=tbl_by(d,"NGUYÊN LIỆU","TIÊU CHUẨN ÁP DỤNG")[0]
    old_std={ptext(cells(r)[1]).strip().lower():ptext(cells(r)[2]) for r in rows(tn)[1:] if len(cells(r))>2 and ptext(cells(r)[1]).strip()}
    def std(n):
        k=n.lower()
        for kk,v in old_std.items():
            if kk.split() and k.split() and kk.split()[0] in k.split()[0]: return v
        return "TCCS nhà cung cấp, đạt yêu cầu cảm quan, sản phẩm còn nguyên vẹn, đạt các chỉ tiêu an toàn."
    rewrite(tn,[{0:str(i+1),1:re.sub(r'\s*\(.*?\)','',n) if False else n.split(' (')[0],2:std(n)} for i,(n,k) in enumerate(nl)])
    # tiêu chuẩn thành phẩm
    ttp=tbl_by(d,"Chỉ tiêu","TIÊU CHUẨN CƠ SỞ")[0]
    rs=rows(ttp)
    set_cell(cells(rs[1])[2],lot["camquan"]); set_cell(cells(rs[2])[2],lot["dinhtinh"])
    # giờ
    D=lot["phut"]; S=lot["start"]
    a,b,c,e=phan(D,lot["loai"])
    t0=S; t1_=t0+a; t2=t1_+b; t3=t2+c; t4=t3+e
    segs=[(t0,t1_),(t3,t4)]
    k=0
    for p in body.iter(qn('w:p')):
        s=txt(p)
        if ("Thời gian bắt đầu" in s or "Thời gian kết thúc" in s) and re.search(r'\d+ giờ \d+ phút',s):
            beg="bắt đầu" in s
            seg=segs[0 if k<2 else 1]; v=seg[0] if beg else seg[1]
            set_par_text(p,re.sub(r'\d+ giờ \d+ phút',hm(v),s)); k+=1
    tm=tbl_by(d,"Mẻ","Tên TB")
    # phối trộn (bảng đầu), đóng gói cấp 1 (bảng sau)
    r1=rows(tm[0])[1]; setcols(r1,{3:hp(t1_),4:hp(t2),7:lot["cl"]})
    r2=rows(tm[1])[1]; setcols(r2,{3:hp(t2),4:hp(t3)})
    # KL phối trộn lý thuyết
    th=tbl_by(d,"KL phối trộn lý thuyết")[0]
    rl=rows(th)[-1]; cl_=cells(rl); set_cell(cl_[0],lot['cl']); set_cell(cl_[1],lot['cl'])
    # bao bì
    tb1=tbl_by(d,"Vật liệu","Số lượng LT"); tb1n=tbl_by(d,"Tên vật liệu","SL")
    bb1=lot["bb1"]; bb2=lot["bb2"]
    rewrite(tb1[0],[{0:str(i+1),1:n,2:dv,3:q,4:q} for i,(n,dv,q) in enumerate(bb1)])
    rewrite(tb1[1],[{0:str(i+1),1:n,2:dv,3:q,4:q} for i,(n,dv,q) in enumerate(bb2)])
    rewrite(tb1n[0],[{0:n,1:dv,2:q,3:q} for (n,dv,q) in bb1])
    rewrite(tb1n[1],[{0:n,1:dv,2:q,3:q} for (n,dv,q) in bb2])
    # bán thành phẩm
    tbp=tbl_by(d,"Bán","thành")[0] if tbl_by(d,"Bán","thành") else tbl_by(d,"Bánthànhphẩm")[0]
    rewrite(tbp,[{0:"1",1:sp,2:lot["qcs"],3:str(u)},{0:"2",1:lot["luu_ten"],2:lot["luu_kl"],3:"1"}])
    # qui cách / hiệu suất
    tq=tbl_by(d,"Qui cách","SL ph")
    tq=tq[0] if tq else [t for t in body.iter(qn('w:tbl')) if 'Qui cách' in ptext(rows(t)[0]) and 'Hiệu' in ptext(rows(t)[0])][0]
    rq=rows(tq)
    setcols(rq[3],{0:lot["qcs2"],1:str(u),2:str(u)}); setcols(rq[4],{0:lot["luu_kl"]})
    if lot['sp']=='BEN COM':
        for r in roots: replace_all(r,[('Cân 2kg','Cân 12kg')])
    if lot.get('prev'):
        for r in roots: replace_all(r,[('Sản phẩm trước:',f"Sản phẩm trước: {lot['prev']}")])
    d.save(out)
