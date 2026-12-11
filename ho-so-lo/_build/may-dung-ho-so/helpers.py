import copy, re, sys, datetime, shutil, os
import docx, openpyxl
from docx.oxml.ns import qn
from docx.shared import Pt, Mm, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
# ---------- tiện ích ----------
def ptext(p): return ''.join(t.text or '' for t in p.iter(qn('w:t')))

def set_par_text(p, text):
    """Ghi text vào đoạn, giữ định dạng run đầu tiên."""
    runs = p.findall(qn('w:r'))
    keep = next((r for r in runs if r.find(qn('w:t')) is not None), runs[0] if runs else None)
    for r in runs:
        if r is not keep: p.remove(r)
    if keep is None:
        keep = OxmlElement('w:r'); p.append(keep)
    for t in keep.findall(qn('w:t')): keep.remove(t)
    t = OxmlElement('w:t'); t.text = text; t.set(qn('xml:space'), 'preserve'); keep.append(t)

def set_cell(tc, text):
    ps = tc.findall(qn('w:p'))
    for p in ps[1:]: tc.remove(p)
    set_par_text(ps[0], text)

def replace_all(root, pairs):
    """Thay chuỗi trong mọi đoạn (kể cả trong bảng, khung chữ); gộp run khi chuỗi bị tách."""
    for p in root.iter(qn('w:p')):
        if p.find('.//' + qn('w:txbxContent')) is not None: continue  # đoạn chứa khung: xử lý đoạn con
        full = ptext(p)
        new = full
        for a, b in pairs: new = new.replace(a, b)
        if new == full: continue
        done = False
        for t in p.iter(qn('w:t')):  # thử thay trong từng run
            for a, b in pairs:
                if t.text and a in t.text: t.text = t.text.replace(a, b)
        if ptext(p) != new: set_par_text(p, new)

def rows(tbl): return tbl.findall(qn('w:tr'))
def cells(tr): return tr.findall(qn('w:tc'))

def fill_rows(tbl, start, data, proto_idx=None):
    """Ghi data (list các list) vào bảng từ hàng start; thiếu hàng thì nhân bản, dư thì xóa trắng."""
    rs = rows(tbl)
    proto = rs[proto_idx if proto_idx is not None else start]
    need = start + len(data)
    while len(rows(tbl)) < need:
        rs = rows(tbl); rs[-1].addnext(copy.deepcopy(proto))
    rs = rows(tbl)
    for i in range(1, len(data)):  # các hàng dữ liệu sau hàng đầu: cùng định dạng hàng mẫu
        r = rs[start + i]
        if r is not proto:
            nr = copy.deepcopy(proto); r.addprevious(nr); tbl.remove(r)
    rs = rows(tbl)
    for i, vals in enumerate(data):
        cs = cells(rs[start + i])
        for j, c in enumerate(cs):
            set_cell(c, vals[j] if j < len(vals) else "")
    for r in rs[need:]:
        for c in cells(r): set_cell(c, "")

