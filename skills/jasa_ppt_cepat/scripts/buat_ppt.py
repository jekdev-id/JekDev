#!/usr/bin/env python3
"""buat_ppt.py — outline JSON -> PPTX 16:9 rapi (python-pptx). MIT, JekDev 2026.

Pakai:  python buat_ppt.py outline.json hasil.pptx [--tema navy|hijau|merah|abu]
Format outline.json:
{"judul": "...", "subjudul": "...", "penulis": "...",
 "slides": [
   {"tipe": "poin", "judul": "...", "poin": ["...", "..."]},
   {"tipe": "dua_kolom", "judul": "...", "kiri": ["..."], "kanan": ["..."], "label_kiri": "", "label_kanan": ""},
   {"tipe": "angka", "judul": "...", "angka": [["85%", "keterangan"], ["3", "keterangan"]]},
   {"tipe": "gambar", "judul": "...", "gambar": "path.png", "keterangan": "..."},
   {"tipe": "penutup", "judul": "Terima kasih", "teks": "..."}
 ]}
"""
import json, sys, argparse, os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

TEMA = {
    "navy":  ("1F3A5F", "F28C28", "F4F6F9", "1E1E1E"),
    "hijau": ("1E6B52", "F2B705", "F3F8F5", "1E1E1E"),
    "merah": ("8C1C13", "F2A541", "FBF5F3", "1E1E1E"),
    "abu":   ("333F48", "2BA6A0", "F5F5F5", "1E1E1E"),
}
FONT = "Calibri"
W, H = Inches(13.333), Inches(7.5)


def rgb(h):
    return RGBColor.from_string(h)


def kotak(slide, x, y, w, h, warna, bentuk=MSO_SHAPE.RECTANGLE):
    s = slide.shapes.add_shape(bentuk, x, y, w, h)
    s.fill.solid(); s.fill.fore_color.rgb = rgb(warna)
    s.line.fill.background(); s.shadow.inherit = False
    return s


def teks(slide, x, y, w, h, isi, size=20, warna="1E1E1E", bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    baris = isi if isinstance(isi, list) else [isi]
    for i, b in enumerate(baris):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = str(b)
        r.font.size = Pt(size); r.font.bold = bold; r.font.name = FONT; r.font.color.rgb = rgb(warna)
    return tb


def poin(slide, x, y, w, h, items, aksen, size=22):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame; tf.word_wrap = True
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(12)
        r1 = p.add_run(); r1.text = "\u25A0  "; r1.font.size = Pt(size - 8); r1.font.color.rgb = rgb(aksen)
        r2 = p.add_run(); r2.text = str(it); r2.font.size = Pt(size); r2.font.name = FONT; r2.font.color.rgb = rgb("2B2B2B")
    if len(items) > 6:
        print(f"  ! peringatan: {len(items)} poin di satu slide (maks ideal 6)", file=sys.stderr)


def kepala(slide, judul, t, no):
    utama, aksen, bg, _ = t
    kotak(slide, 0, 0, W, H, bg)
    kotak(slide, 0, 0, Inches(0.25), H, utama)
    teks(slide, Inches(0.7), Inches(0.45), Inches(11.5), Inches(1.0), judul, 34, utama, True)
    kotak(slide, Inches(0.72), Inches(1.45), Inches(1.2), Inches(0.07), aksen)
    teks(slide, Inches(12.2), Inches(6.9), Inches(0.9), Inches(0.4), str(no), 12, "888888", align=PP_ALIGN.RIGHT)


def buat(outline, out, tema="navy"):
    t = TEMA.get(tema, TEMA["navy"]); utama, aksen, bg, _ = t
    prs = Presentation(); prs.slide_width, prs.slide_height = W, H
    kosong = prs.slide_layouts[6]
    # slide judul
    s = prs.slides.add_slide(kosong)
    kotak(s, 0, 0, W, H, utama)
    kotak(s, Inches(0.8), Inches(4.35), Inches(1.6), Inches(0.09), aksen)
    teks(s, Inches(0.8), Inches(1.8), Inches(11.7), Inches(2.4), outline.get("judul", ""), 44, "FFFFFF", True, anchor=MSO_ANCHOR.BOTTOM)
    teks(s, Inches(0.8), Inches(4.6), Inches(11.7), Inches(1.0), outline.get("subjudul", ""), 22, "E8ECF1")
    if outline.get("penulis"):
        teks(s, Inches(0.8), Inches(6.3), Inches(11.7), Inches(0.6), outline["penulis"], 16, "C9D3DE")
    for no, sl in enumerate(outline.get("slides", []), start=2):
        s = prs.slides.add_slide(kosong); tp = sl.get("tipe", "poin")
        if tp == "penutup":
            kotak(s, 0, 0, W, H, utama)
            teks(s, Inches(0.8), Inches(2.4), Inches(11.7), Inches(1.5), sl.get("judul", "Terima kasih"), 48, "FFFFFF", True, PP_ALIGN.CENTER)
            teks(s, Inches(0.8), Inches(4.0), Inches(11.7), Inches(1.2), sl.get("teks", ""), 20, "E8ECF1", align=PP_ALIGN.CENTER)
            continue
        kepala(s, sl.get("judul", ""), t, no)
        if tp == "poin":
            poin(s, Inches(0.8), Inches(1.9), Inches(11.8), Inches(5.0), sl.get("poin", []), aksen)
        elif tp == "dua_kolom":
            for j, (k, lab) in enumerate([("kiri", "label_kiri"), ("kanan", "label_kanan")]):
                x = Inches(0.8 + j * 6.1)
                kotak(s, x, Inches(1.9), Inches(5.8), Inches(4.9), "FFFFFF", MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0] = 0.05
                if sl.get(lab):
                    teks(s, x + Inches(0.3), Inches(2.05), Inches(5.2), Inches(0.6), sl[lab], 22, aksen if j else utama, True)
                poin(s, x + Inches(0.3), Inches(2.75), Inches(5.2), Inches(4.0), sl.get(k, []), aksen, 18)
        elif tp == "angka":
            data = sl.get("angka", [])[:4]; n = max(len(data), 1); lebar = 11.8 / n
            for j, (a, ket) in enumerate(data):
                x = Inches(0.8 + j * lebar)
                kotak(s, x + Inches(0.1), Inches(2.3), Inches(lebar - 0.2), Inches(3.6), "FFFFFF", MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0] = 0.06
                teks(s, x + Inches(0.1), Inches(2.6), Inches(lebar - 0.2), Inches(1.5), a, 54, aksen, True, PP_ALIGN.CENTER)
                teks(s, x + Inches(0.3), Inches(4.2), Inches(lebar - 0.6), Inches(1.5), ket, 18, "444444", align=PP_ALIGN.CENTER)
        elif tp == "gambar":
            g = sl.get("gambar")
            if g and os.path.exists(g):
                pic = s.shapes.add_picture(g, Inches(0.8), Inches(1.9), height=Inches(4.6))
                if pic.width > Inches(11.8):
                    rasio = Inches(11.8) / pic.width; pic.width = Inches(11.8); pic.height = int(pic.height * rasio)
            else:
                kotak(s, Inches(0.8), Inches(1.9), Inches(11.8), Inches(4.6), "DDDDDD")
                teks(s, Inches(0.8), Inches(3.9), Inches(11.8), Inches(0.6), "[gambar belum ada]", 18, "777777", align=PP_ALIGN.CENTER)
            teks(s, Inches(0.8), Inches(6.6), Inches(11.8), Inches(0.5), sl.get("keterangan", ""), 14, "666666")
        if sl.get("catatan"):
            s.notes_slide.notes_text_frame.text = sl["catatan"]
    prs.save(out)
    return len(prs.slides)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("outline"); ap.add_argument("out"); ap.add_argument("--tema", default="navy")
    a = ap.parse_args()
    n = buat(json.load(open(a.outline, encoding="utf-8")), a.out, a.tema)
    print(f"OK {a.out} ({n} slide)")
