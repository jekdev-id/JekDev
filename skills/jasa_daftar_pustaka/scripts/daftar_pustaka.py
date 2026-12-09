#!/usr/bin/env python3
"""daftar_pustaka.py — rapikan daftar pustaka ke APA 7 / IEEE (+ DOCX hanging indent). MIT, JekDev 2026.

Pakai:  python daftar_pustaka.py sumber.json --gaya apa|ieee [--docx hasil.docx] [--bahasa id|en]
sumber.json = list entri:
 {"jenis": "jurnal"|"buku"|"web"|"skripsi"|"prosiding",
  "penulis": ["Nama Belakang, Nama Depan", ...]  (format "Belakang, Depan"),
  "tahun": "2023", "judul": "...", "jurnal": "...", "volume": "5", "nomor": "2", "halaman": "10-20",
  "penerbit": "...", "kota": "...", "edisi": "2", "doi": "10.xxx/yyy", "url": "...",
  "diakses": "1 Desember 2026", "institusi": "...", "situs": "...", "tanggal": "12 Mei 2024"}
Hanya MEMFORMAT data yang diberikan klien — tidak mengarang sumber. Field kosong dilewati
dan dicatat sebagai peringatan (bukan diisi tebakan).
"""
import json, sys, argparse, re

WAJIB = {"jurnal": ["penulis", "tahun", "judul", "jurnal"], "buku": ["penulis", "tahun", "judul", "penerbit"],
         "web": ["judul", "url"], "skripsi": ["penulis", "tahun", "judul", "institusi"],
         "prosiding": ["penulis", "tahun", "judul"]}


def inisial(depan):
    bag = [b for b in re.split(r"[\s\-]+", depan.strip()) if b]
    return " ".join(b[0].upper() + "." for b in bag)


def pisah(nama):
    if "," in nama:
        bel, dep = [x.strip() for x in nama.split(",", 1)]
    else:
        bag = nama.split(); bel, dep = (bag[-1], " ".join(bag[:-1])) if len(bag) > 1 else (nama, "")
    return bel, dep


def penulis_apa(lst, dan="&"):
    nm = []
    for n in lst:
        bel, dep = pisah(n); nm.append(f"{bel}, {inisial(dep)}" if dep else bel)
    if not nm: return ""
    if len(nm) == 1: return nm[0]
    if len(nm) <= 20: return ", ".join(nm[:-1]) + f", {dan} " + nm[-1]
    return ", ".join(nm[:19]) + ", . . . " + nm[-1]


def penulis_ieee(lst):
    nm = []
    for n in lst:
        bel, dep = pisah(n); nm.append(f"{inisial(dep)} {bel}".strip())
    if len(nm) > 6: return nm[0] + " et al."
    if len(nm) <= 2: return " and ".join(nm)
    return ", ".join(nm[:-1]) + ", and " + nm[-1]


def ordinal(n):
    n = str(n)
    if not n.isdigit(): return n
    k = int(n)
    suf = "th" if 10 <= k % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(k % 10, "th")
    return f"{k}{suf}"


def miring(t):
    return f"*{t}*" if t else ""


def hlm(h):
    return h.replace("-", "\u2013") if h else h


def apa(e, b):
    j = e.get("jenis", "jurnal"); dan = "&"
    a = penulis_apa(e.get("penulis", []), dan); th = e.get("tahun") or ("t.t." if b == "id" else "n.d.")
    doi = f" https://doi.org/{e['doi']}" if e.get("doi") else (f" {e['url']}" if e.get("url") else "")
    if j == "jurnal":
        vol = f", *{e['volume']}*" if e.get("volume") else ""
        no = f"({e['nomor']})" if e.get("nomor") else ""
        h = f", {hlm(e['halaman'])}" if e.get("halaman") else ""
        jur = miring(e.get('jurnal', ''))
        return f"{a} ({th}). {e['judul']}." + (f" {jur}{vol}{no}{h}." if jur else "") + doi
    if j == "buku":
        ed = ((f" ({ordinal(e['edisi'])} ed.)" if b == "en" else f" (Edisi ke-{e['edisi']})") if e.get("edisi") else "")
        return f"{a} ({th}). *{e['judul']}*{ed}. {e.get('penerbit','')}.{doi}"
    if j == "skripsi":
        jenis = e.get("jenis_karya", "Skripsi" if b == "id" else "Undergraduate thesis")
        return f"{a} ({th}). *{e['judul']}* [{jenis}, {e.get('institusi','')}].{doi}"
    if j == "prosiding":
        return f"{a} ({th}). {e['judul']}. Dalam *{e.get('jurnal','')}*" + (f" (hlm. {hlm(e['halaman'])})" if e.get("halaman") else "") + "." + doi
    if j == "web":
        tgl = f"{th}" + (f", {e['tanggal']}" if e.get("tanggal") else "")
        siapa = a or (e.get("situs", "") + ".")
        situs = f" {e['situs']}." if e.get("situs") and a else ""
        ak = (f" Diakses {e['diakses']}, dari" if b == "id" else f" Retrieved {e['diakses']}, from") if e.get("diakses") else ""
        return f"{siapa} ({tgl}). *{e['judul']}*.{situs}{ak} {e.get('url','')}"
    return f"{a} ({th}). {e.get('judul','')}."


def ieee(e, i, b):
    j = e.get("jenis", "jurnal"); a = penulis_ieee(e.get("penulis", []))
    doi = f", doi: {e['doi']}." if e.get("doi") else "."
    if j == "jurnal":
        p = [f'{a}, "{e["judul"]}," ' + miring(e.get('jurnal', ''))]
        if e.get("volume"): p.append(f"vol. {e['volume']}")
        if e.get("nomor"): p.append(f"no. {e['nomor']}")
        if e.get("halaman"): p.append(f"pp. {hlm(e['halaman'])}")
        p.append(e.get("tahun", ""))
        return f"[{i}] " + ", ".join(x for x in p if x) + doi
    if j == "buku":
        ed = f", {ordinal(e['edisi'])} ed." if e.get("edisi") else ""
        kota = f"{e['kota']}: " if e.get("kota") else ""
        return f"[{i}] {a}, *{e['judul']}*{ed} {kota}{e.get('penerbit','')}, {e.get('tahun','')}."
    if j == "web":
        ak = f" (accessed {e['diakses']})." if e.get("diakses") else ""
        return f'[{i}] {a + ", " if a else ""}"{e["judul"]}," {e.get("situs","")}. {e.get("url","")}{ak}'
    if j == "skripsi":
        bag = [x for x in ("thesis", e.get("institusi", ""), e.get("kota", ""), e.get("tahun", "")) if x]
        return f'[{i}] {a}, "{e["judul"]}," ' + ", ".join(bag) + "."
    bag = [x for x in (("in " + miring(e.get("jurnal", ""))) if e.get("jurnal") else "", e.get("tahun", "")) if x]
    return f'[{i}] {a}, "{e.get("judul","")}," ' + ", ".join(bag) + doi


def kunci_urut(e):
    if e.get("penulis"):
        return (pisah(e["penulis"][0])[0].lower(), str(e.get("tahun", "")))
    return ((e.get("situs") or e.get("judul", "")).lower(), str(e.get("tahun", "")))


def periksa(data):
    w = []
    for k, e in enumerate(data, 1):
        for f in WAJIB.get(e.get("jenis", "jurnal"), []):
            if not e.get(f): w.append(f"entri {k} ({e.get('judul','?')[:40]}): field '{f}' kosong")
    return w


def ke_docx(baris, out, judul):
    from docx import Document
    from docx.shared import Pt, Cm
    doc = Document(); st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(12)
    for s in doc.sections:
        s.left_margin = Cm(4); s.top_margin = Cm(3); s.right_margin = Cm(3); s.bottom_margin = Cm(3)
    p = doc.add_paragraph(); p.alignment = 1; r = p.add_run(judul); r.bold = True
    for b in baris:
        p = doc.add_paragraph(); pf = p.paragraph_format
        pf.left_indent = Cm(1.27); pf.first_line_indent = Cm(-1.27); pf.line_spacing = 1.0; pf.space_after = Pt(12)
        for k, bag in enumerate(re.split(r"\*", b)):
            if bag: rr = p.add_run(bag); rr.italic = bool(k % 2)
    doc.save(out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("sumber"); ap.add_argument("--gaya", default="apa")
    ap.add_argument("--docx"); ap.add_argument("--bahasa", default="id")
    a = ap.parse_args(); data = json.load(open(a.sumber, encoding="utf-8"))
    for w in periksa(data): print("! peringatan:", w, file=sys.stderr)
    if a.gaya == "apa":
        baris = [apa(e, a.bahasa) for e in sorted(data, key=kunci_urut)]
    else:
        baris = [ieee(e, i, a.bahasa) for i, e in enumerate(data, 1)]
    print("\n".join(baris))
    if a.docx:
        ke_docx(baris, a.docx, "DAFTAR PUSTAKA" if a.bahasa == "id" else "REFERENCES")
        print("OK", a.docx, file=sys.stderr)
