import sys, math, io, contextlib
sys.path.insert(0,'/tmp/kh')
with contextlib.redirect_stdout(io.StringIO()):
    import kehoach as K
from engine import *
PROD={
 "LIVER-MAX":dict(tpl="HSO LÔ YUCCA 99 21.09.2026.docx",loai="nuoc",cq="Dạng dung dịch, màu nâu, mùi đặc trưng",dt="Sorbitol, DL-Methionine, Betaine, nước",szt="1 LÍT",per=20,hsd="02/11/2028"),
 "HEPALIVER-FS":dict(tpl="HSO LÔ YUCCA 99 21.09.2026.docx",loai="nuoc",cq="Dạng dung dịch, màu nâu, mùi đặc trưng",dt="Sorbitol, DL-Methionine, Betaine, nước",szt="1 LÍT",per=20,hsd="02/11/2028"),
 "BEN COM":dict(tpl="HSO LÔ YUCCA 99 21.09.2026.docx",loai="nuoc",cq="Dạng lỏng/keo/sệt, màu nâu, mùi đặc trưng",dt="Protein (dịch cá), nước",szt="10KG",per=1,hsd="Theo COA của nhà sản xuất"),
 "PRO-V (gia công TSV)":dict(tpl="HSO LÔ YUCCA 99 21.09.2026.docx",loai="nuoc",cq="Dạng lỏng, mùi đặc trưng",dt="Dịch cá",szt="3KG",per=6,hsd="Theo COA của nhà sản xuất"),
 "BEN XID 3000":dict(tpl="HSO LÔ YUCCA 99 21.09.2026.docx",loai="nuoc",cq="Dạng dung dịch, trong suốt, mùi đặc trưng",dt="Glutaraldehyde, nước lọc (RO)",hsd="02/11/2028"),
 "BEN MKC 4000":dict(tpl="HSO LÔ YUCCA 99 21.09.2026.docx",loai="nuoc",cq="Dạng dung dịch, trong suốt, mùi đặc trưng",dt="Glutaraldehyde, nước lọc (RO)",szt="1 LÍT",per=20,hsd="02/11/2028"),
 "BEN COPPER 500":dict(tpl="HSO LÔ BEN COPPER 500 21.09.2026.docx",loai="nuoc",cq=None,dt=None,szt="250ML",per=20,hsd="02/11/2028"),
 "C MAX 25%":dict(tpl="HSO LÔ C MAX 25% 21.09.2026.docx",loai="bot",cq=None,dt=None,szt="1KG",per=24,hsd="02/11/2028"),
 "AP 79":dict(tpl="HSO EDTA 99 21.09.2026.docx",loai="bot",cq="Dạng bột, màu vàng nâu nhạt, mùi đặc trưng",dt="Bacillus subtilis, Dextrose monohydrate",szt="500G",per=30,hsd="02/11/2028"),
 "BETA 1,3-1,6 GLUCAN":dict(tpl="HSO EDTA 99 21.09.2026.docx",loai="bot",cq="Dạng bột, màu vàng nâu nhạt, mùi đặc trưng của sản phẩm, không có mùi men mốc, mùi lạ khác",dt="Beta glucan, Dextrose monohydrate",szt="500G",per=30,hsd="02/11/2028"),
 "EDTA 99":dict(tpl="HSO EDTA 99 21.09.2026.docx",loai="bot",cq=None,dt=None,szt="3KG",per=10,hsd="02/11/2028"),
 "BZT-V (gia công TSV)":dict(tpl="HS BZT 21.09.2026.docx",loai="bot",cq=None,dt=None,szt="227G",per=30,hsd="02/11/2028"),
 "RIMIX":dict(tpl="HSO EDTA 99 21.09.2026.docx",loai="bot",cq="Dạng bột, màu xám, mùi đặc trưng",dt="CaHPO4, MgO, Dextrose monohydrate",szt="10KG",per=None,hsd="02/11/2028"),
 "VITA C TAT NEW":dict(tpl="HSO EDTA 99 21.09.2026.docx",loai="bot",cq="Dạng bột, màu trắng ngà, mùi đặc trưng",dt="Vitamin C, Na2SO4, Dextrose monohydrate",hsd="02/11/2028"),
}
SKIP=set()
PROD["C MAX 250 (gia công TSV)"]=dict(tpl="HSO LÔ C MAX 25% 21.09.2026.docx",loai="bot",cq=None,dt=None,szt="1KG",per=24,hsd="……")
PROD["YUCCA-CTAT (gia công TSV)"]=dict(tpl="HSO EDTA 99 21.09.2026.docx",loai="bot",cq="Dạng bột, mùi đặc trưng",dt="……",szt="3KG",per=10,hsd="……")
def clnum(lot):
    q=lot["q"]; 
    if lot["sp"]=="BEN COPPER 500": return "4,1 lít"
    if lot["doi"]=="nước" and lot["dv"] in ("chai","can") : return vi(q+0.1,1)+" lít"
    return vi(q+0.1,1)+(" kg" if lot["doi"]=="bột" or lot["dv"]=="xô" else " lít")
def k_unknown(lot): return lot["nl"][0][0].startswith("CHƯA CÓ")
def prep(lot,crew,start):
    p=dict(PROD[lot["sp"]]); L=dict(lot); L.update(p)
    sp=L["sp"]; dv=lot["dv"]; u=lot["u"]
    szt=L.get("szt")
    if sp=="BEN XID 3000": szt="1 LÍT" if lot["qc"]=="Chai 1 lít" else "2 LÍT"; L["per"]=20 if dv=="chai" else 8
    if sp=="VITA C TAT NEW": szt="5KG"; L["per"]=5 if dv=="gói" else None
    L["szt"]=szt; L["sz"]=szt
    sfx=lot.get("sfx","")
    L["lo"]=(lot["hq"] if lot["hq"] else "……")+"-"+K.DDMMYY+sfx
    L["cl"]=clnum(lot)
    L["start"]=start; L["loai"]=p["loai"]
    L["nl"]=[(n,k) for n,k,_ in lot["nl"]]
    if k_unknown(lot): L["nl"]=[("……","……")]; L["mstn"]="……"
    L["u_txt"]=str(u)
    UNIT=dv.upper(); per=L["per"]
    thung=math.ceil(u/per) if per else None
    nhan=(u+thung) if per else None
    N=lambda x: str(x) if x is not None else "……"
    tkeo=lambda t: "……" if t is None else ("1/4" if t<=2 else "1/2" if t<=8 else "1")
    qcl=szt.replace("KG"," KG").replace("LÍT"," lít").lower() if False else szt
    if L["loai"]=="nuoc":
        L["luu_ten"],L["luu_kl"]="Chai lưu mẫu","100ml"
        if dv=="chai" and "250" in szt: bb1=[("Bộ chai 250ml","Bộ",u),("Chai 100ml (lưu mẫu)","Bộ",1)]
        elif dv=="chai": bb1=[("Chai 1 lít (BVT2)","Cái",u),("Nắp chai 1 lít","Cái",u),("Màng siu nắp chai 1 lít","Cái",u),("Chai 100ml (lưu mẫu)","Cái",1)]
        elif dv=="can": bb1=[("Can 2 lít","Cái",u),("Nắp can 2 lít","Cái",u),("Chai 100ml (lưu mẫu)","Cái",1)]
        else: bb1=[(f"Xô {szt.replace('KG',' kg')}","Cái",u),(f"Nắp xô {szt.replace('KG',' kg')}","Cái",u),("Chai 100ml (lưu mẫu)","Cái",1)]
        bb2=[(f"Nhãn {sp} ({szt.replace('KG',' kg').lower() if dv=='xô' else szt.lower()})","Cái",N(nhan)),("THÙNG SỐ","Cái",N(thung))]
        if dv=="chai" and "250" not in szt: bb2.append(("Màng co ngoài 1 lít","Cái",u))
        bb2.append(("BĂNG KEO","Cuộn",tkeo(thung)))
    else:
        L["luu_ten"],L["luu_kl"]="Gói lưu mẫu","100g"
        if sp=="C MAX 25%": bb1=[("Hũ 1KG","Cái",u),("Túi PE 1kg","Cái",u),("Hút ẩm 2g","Cái",u),("Túi LƯU MẪU 100g","Cái",1)]
        elif sp=="BZT-V (gia công TSV)": bb1=[("GÓI zip 227g","Cái",u),("Túi PE 227g","Cái",u),("Hút ẩm 2g","Cái",u),("Túi 100g (lưu mẫu)","Cái",1)]
        else: bb1=[(("Xô " if dv=="xô" else "Bao " if dv=="bao" else "Túi ")+szt.lower(),"Cái",u),("Túi 100g (lưu mẫu)","Cái",1)]
        if dv=="xô" or sp=="X": pass
        bb2=[(f"Nhãn {sp} ({szt.lower()})","CÁI",N(nhan)),("THÙNG SỐ","CÁI",N(thung)),("BĂNG KEO","CUỘN",tkeo(thung))]
    L["bb1"]=bb1; L["bb2"]=bb2
    L["qcs"]=(f"{UNIT} {szt}" if True else "")
    L["qcs2"]=szt.lower().replace("lít"," lít") if L["loai"]=="nuoc" else szt
    L["camquan"]=p.get("cq"); L["dinhtinh"]=p.get("dt")
    return L
