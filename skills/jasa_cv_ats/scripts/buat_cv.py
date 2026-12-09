#!/usr/bin/env python3
"""buat_cv.py — data JSON -> CV ATS (DOCX + PDF) + surat lamaran opsional. MIT, JekDev 2026.

Pakai:  python buat_cv.py data.json folder_hasil [--pdf]
Aturan ATS yang dipakai: 1 kolom, tanpa tabel/gambar/ikon, judul bagian standar,
font Calibri, tanggal rata kanan via tab, bullet teks biasa. JANGAN mengarang isi:
semua isi berasal dari data klien.

data.json:
{"nama": "", "kontak": ["email", "kota", "linkedin"], "bahasa": "id"|"en",
 "ringkasan": "",
 "pengalaman": [{"posisi": "", "tempat": "", "periode": "", "keterangan": "", "poin": [""]}],
 "pendidikan": [{"sekolah": "", "jurusan": "", "periode": "", "poin": [""]}],
 "keahlian": {"Kategori": "a, b, c"},
 "sertifikat": [""], "organisasi": [{"posisi":"","tempat":"","periode":"","poin":[]}],
 "surat": {"kepada": "HRD PT ...", "posisi": "...", "paragraf": ["...", "..."], "kota_tanggal": "Jakarta, 1 Desember 2026"}}
"""
import json, sys, os, argparse, subprocess
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

LABEL = {
    "id": {"ringkasan": "RINGKASAN", "pengalaman": "PENGALAMAN", "pendidikan": "PENDIDIKAN",
           "keahlian": "KEAHLIAN", "sertifikat": "SERTIFIKAT", "organisasi": "ORGANISASI"},
    "en": {"ringkasan": "SUMMARY", "pengalaman": "EXPERIENCE", "pendidikan": "EDUCATION",
           "keahlian": "SKILLS", "sertifikat": "CERTIFICATIONS", "organisasi": "ORGANIZATIONS"},
}
WARNA = RGBColor(0x1F, 0x3A, 0x5F)


def dasar(doc):
    st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10.5)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    st.paragraph_format.space_after = Pt(0); st.paragraph_format.space_before = Pt(0)
    for s in doc.sections:
        s.page_height, s.page_width = Cm(29.7), Cm(21.0)
        s.left_margin = s.right_margin = Cm(1.8); s.top_margin = s.bottom_margin = Cm(1.5)


def garis_bawah(p):
    pPr = p._p.get_or_add_pPr(); b = OxmlElement("w:pBdr"); bt = OxmlElement("w:bottom")
    for k, v in (("w:val", "single"), ("w:sz", "6"), ("w:space", "1"), ("w:color", "1F3A5F")):
        bt.set(qn(k), v)
    b.append(bt); pPr.append(b)


def judul_bagian(doc, t):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(9); p.paragraph_format.space_after = Pt(3)
    r = p.add_run(t); r.bold = True; r.font.size = Pt(11.5); r.font.color.rgb = WARNA
    garis_bawah(p)


def baris_tab(doc, kiri, kanan, bold=True, italic=False):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(4)
    lebar = doc.sections[0].page_width - doc.sections[0].left_margin - doc.sections[0].right_margin
    p.paragraph_format.tab_stops.add_tab_stop(lebar, WD_TAB_ALIGNMENT.RIGHT)
    r = p.add_run(kiri); r.bold = bold; r.italic = italic
    if kanan:
        p.add_run("\t" + kanan)
    return p


def bullet(doc, t):
    p = doc.add_paragraph(style="List Bullet"); p.paragraph_format.space_after = Pt(1)
    p.add_run(t)


def blok_item(doc, it, kunci_judul):
    judul = it.get(kunci_judul[0], "")
    tempat = it.get(kunci_judul[1], "")
    baris_tab(doc, f"{judul}, {tempat}" if tempat else judul, it.get("periode", ""))
    if it.get("keterangan"):
        p = doc.add_paragraph(); r = p.add_run(it["keterangan"]); r.italic = True
    for t in it.get("poin", []):
        bullet(doc, t)


def cv(data, out_docx):
    lb = LABEL.get(data.get("bahasa", "id"), LABEL["id"])
    doc = Document(); dasar(doc)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(data["nama"].upper()); r.bold = True; r.font.size = Pt(18)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run("  |  ".join(data.get("kontak", [])))
    if data.get("ringkasan"):
        judul_bagian(doc, lb["ringkasan"]); doc.add_paragraph(data["ringkasan"]).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if data.get("pengalaman"):
        judul_bagian(doc, lb["pengalaman"])
        for it in data["pengalaman"]:
            blok_item(doc, it, ("posisi", "tempat"))
    if data.get("pendidikan"):
        judul_bagian(doc, lb["pendidikan"])
        for it in data["pendidikan"]:
            blok_item(doc, it, ("sekolah", "jurusan"))
    if data.get("organisasi"):
        judul_bagian(doc, lb["organisasi"])
        for it in data["organisasi"]:
            blok_item(doc, it, ("posisi", "tempat"))
    if data.get("keahlian"):
        judul_bagian(doc, lb["keahlian"])
        for k, v in data["keahlian"].items():
            p = doc.add_paragraph(style="List Bullet"); r = p.add_run(k + ": "); r.bold = True; p.add_run(v)
    if data.get("sertifikat"):
        judul_bagian(doc, lb["sertifikat"])
        for t in data["sertifikat"]:
            bullet(doc, t)
    doc.save(out_docx)


def surat(data, out_docx):
    s = data["surat"]; doc = Document(); dasar(doc)
    for sec in doc.sections:
        sec.left_margin = sec.right_margin = Cm(2.5); sec.top_margin = Cm(2.0)
    doc.styles["Normal"].font.size = Pt(11)
    def par(t, after=8, align=None):
        p = doc.add_paragraph(t); p.paragraph_format.space_after = Pt(after)
        if align is not None: p.alignment = align
        return p
    par(s.get("kota_tanggal", ""), 12, WD_ALIGN_PARAGRAPH.RIGHT)
    if data.get("bahasa", "id") == "en":
        par(f"To: {s.get('kepada','')}", 2); par(f"Re: Application for {s.get('posisi','')}", 12); par("Dear Hiring Manager,")
    else:
        par("Kepada Yth.", 0); par(s.get("kepada", ""), 0); par("di tempat", 12)
        par(f"Perihal: Lamaran Pekerjaan sebagai {s.get('posisi','')}", 12); par("Dengan hormat,")
    for t in s.get("paragraf", []):
        par(t, 8, WD_ALIGN_PARAGRAPH.JUSTIFY)
    par("Sincerely," if data.get("bahasa") == "en" else "Hormat saya,", 40)
    par(data["nama"], 0)
    doc.save(out_docx)


def ke_pdf(path, folder):
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", folder, path],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("data"); ap.add_argument("folder"); ap.add_argument("--pdf", action="store_true")
    a = ap.parse_args(); data = json.load(open(a.data, encoding="utf-8")); os.makedirs(a.folder, exist_ok=True)
    nama = data["nama"].replace(" ", "_")
    f1 = os.path.join(a.folder, f"CV_{nama}.docx"); cv(data, f1); hasil = [f1]
    if data.get("surat"):
        f2 = os.path.join(a.folder, f"Surat_Lamaran_{nama}.docx"); surat(data, f2); hasil.append(f2)
    if a.pdf:
        for f in hasil: ke_pdf(f, a.folder)
    print("OK", *hasil)
