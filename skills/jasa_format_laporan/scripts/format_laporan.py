#!/usr/bin/env python3
"""format_laporan.py — rapikan DOCX laporan/skripsi ke format kampus umum. MIT, JekDev 2026.

Pakai:  python format_laporan.py masuk.docx keluar.docx [--margin 4,3,3,3] [--font "Times New Roman"]
        [--ukuran 12] [--spasi 1.5] [--daftar-isi] [--nomor-hal bawah-tengah|kanan-atas] [--pdf]
Yang dikerjakan (FORMAT SAJA, isi tidak diubah):
- Kertas A4, margin kiri,atas,kanan,bawah (cm) — default 4,3,3,3
- Font + ukuran body, spasi baris, rata kiri-kanan, indent baris pertama 1,25 cm
- Heading 1 (BAB) tengah, kapital tebal, selalu mulai halaman baru; Heading 2/3 tebal rata kiri
- Paragraf yang diawali "BAB " atau gaya Title dianggap Heading 1
- Nomor halaman (field PAGE) di footer/header
- Daftar isi otomatis (field TOC) di awal dokumen (update di Word: klik kanan > Update Field)
Laporan perubahan dicetak ke layar.
"""
import argparse, re, subprocess, os
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


def field(par, instr):
    r = par.add_run()
    for tipe, isi in (("begin", None), ("instr", instr), ("separate", None), ("end", None)):
        if tipe == "instr":
            t = OxmlElement("w:instrText"); t.set(qn("xml:space"), "preserve"); t.text = isi; r._r.append(t)
        else:
            f = OxmlElement("w:fldChar"); f.set(qn("w:fldCharType"), tipe); r._r.append(f)
            if tipe == "separate":
                tt = OxmlElement("w:t"); tt.text = "(klik kanan > Update Field)" if "TOC" in instr else "1"; r._r.append(tt)
    return r


def set_font(style, nama, ukuran=None, bold=None):
    style.font.name = nama
    rpr = style.element.get_or_add_rPr(); rf = rpr.find(qn("w:rFonts"))
    if rf is None: rf = OxmlElement("w:rFonts"); rpr.append(rf)
    for k in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"): rf.set(qn(k), nama)
    if ukuran: style.font.size = Pt(ukuran)
    if bold is not None: style.font.bold = bold
    from docx.shared import RGBColor
    style.font.color.rgb = RGBColor(0, 0, 0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("masuk"); ap.add_argument("keluar")
    ap.add_argument("--margin", default="4,3,3,3"); ap.add_argument("--font", default="Times New Roman")
    ap.add_argument("--ukuran", type=float, default=12); ap.add_argument("--spasi", type=float, default=1.5)
    ap.add_argument("--daftar-isi", action="store_true"); ap.add_argument("--nomor-hal", default="bawah-tengah")
    ap.add_argument("--pdf", action="store_true")
    a = ap.parse_args()
    ki, at, ka, ba = [float(x) for x in a.margin.split(",")]
    doc = Document(a.masuk); log = []
    for s in doc.sections:
        s.page_width, s.page_height = Cm(21.0), Cm(29.7)
        s.left_margin, s.top_margin, s.right_margin, s.bottom_margin = Cm(ki), Cm(at), Cm(ka), Cm(ba)
    log.append(f"A4, margin {a.margin} cm")
    set_font(doc.styles["Normal"], a.font, a.ukuran)
    for nm, uk in (("Heading 1", 14), ("Heading 2", 12), ("Heading 3", 12), ("Title", 14)):
        try: set_font(doc.styles[nm], a.font, uk, True)
        except KeyError: pass
    n_h1 = n_body = 0
    for p in doc.paragraphs:
        teks = p.text.strip(); gaya = p.style.name if p.style is not None else ""
        pf = p.paragraph_format
        if not teks:
            continue
        if gaya in ("Title",) or re.match(r"^BAB\s+[IVXLC\d]+\b", teks):
            p.style = doc.styles["Heading 1"]; gaya = "Heading 1"
        if gaya == "Heading 1":
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER; pf.first_line_indent = Cm(0)
            pf.space_before = Pt(0); pf.space_after = Pt(18); pf.page_break_before = True; n_h1 += 1
            for r in p.runs: r.text = r.text.upper()
        elif gaya.startswith("Heading"):
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT; pf.first_line_indent = Cm(0); pf.space_before = Pt(12); pf.space_after = Pt(6)
        elif "List" in gaya or "Caption" in gaya:
            pf.line_spacing = a.spasi
        else:
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY; pf.line_spacing = a.spasi
            pf.first_line_indent = Cm(1.25); pf.space_after = Pt(0); pf.space_before = Pt(0); n_body += 1
        for r in p.runs:
            r.font.name = a.font
            if not gaya.startswith("Heading"): r.font.size = Pt(a.ukuran)
    log.append(f"{n_h1} judul BAB, {n_body} paragraf isi: {a.font} {a.ukuran:g} pt, spasi {a.spasi:g}, rata kiri-kanan")
    for s in doc.sections:
        tempat = s.header if a.nomor_hal == "kanan-atas" else s.footer
        p = tempat.paragraphs[0] if tempat.paragraphs else tempat.add_paragraph()
        p.text = ""; p.alignment = WD_ALIGN_PARAGRAPH.RIGHT if a.nomor_hal == "kanan-atas" else WD_ALIGN_PARAGRAPH.CENTER
        field(p, "PAGE")
    log.append(f"nomor halaman: {a.nomor_hal}")
    if a.daftar_isi and doc.paragraphs:
        pertama = doc.paragraphs[0]
        judul = pertama.insert_paragraph_before("DAFTAR ISI"); judul.alignment = WD_ALIGN_PARAGRAPH.CENTER
        judul.runs[0].bold = True; judul.runs[0].font.name = a.font; judul.runs[0].font.size = Pt(14)
        isi = pertama.insert_paragraph_before(""); field(isi, 'TOC \\o "1-3" \\h \\z \\u')
        if not pertama.paragraph_format.page_break_before:
            pb = pertama.insert_paragraph_before(""); br = OxmlElement("w:br"); br.set(qn("w:type"), "page"); pb.add_run()._r.append(br)
        # minta Word memperbarui field saat dibuka
        st = doc.settings.element; u = OxmlElement("w:updateFields"); u.set(qn("w:val"), "true"); st.append(u)
        log.append("daftar isi otomatis disisipkan (Word akan menawarkan update saat dibuka)")
    doc.save(a.keluar)
    if a.pdf:
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", os.path.dirname(os.path.abspath(a.keluar)), a.keluar],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    print("OK", a.keluar); [print(" -", x) for x in log]


if __name__ == "__main__":
    main()
