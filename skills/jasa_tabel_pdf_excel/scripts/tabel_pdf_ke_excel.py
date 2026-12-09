#!/usr/bin/env python3
"""tabel_pdf_ke_excel.py — ambil tabel dari PDF (teks, bukan hasil scan) ke Excel. MIT, JekDev 2026.

Pakai:  python tabel_pdf_ke_excel.py dokumen.pdf hasil.xlsx [--halaman 1-3,5] [--gabung]
- tiap tabel jadi 1 sheet (H1_T1, H1_T2, ...), atau --gabung = semua tabel ber-header sama disatukan
- PDF hasil scan/foto tidak punya teks: perlu OCR dulu (belum termasuk), jangan dijanjikan ke klien
Library: pdfplumber (MIT).
"""
import argparse, re
import pdfplumber
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter


def rentang(s, n):
    if not s: return list(range(1, n + 1))
    hasil = []
    for bag in s.split(","):
        if "-" in bag:
            a, b = bag.split("-"); hasil += list(range(int(a), int(b) + 1))
        else: hasil.append(int(bag))
    return [h for h in hasil if 1 <= h <= n]


def bersih(v):
    return re.sub(r"\s+", " ", v).strip() if isinstance(v, str) else v


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("pdf"); ap.add_argument("out")
    ap.add_argument("--halaman"); ap.add_argument("--gabung", action="store_true")
    a = ap.parse_args(); tabel = []
    with pdfplumber.open(a.pdf) as pdf:
        tanpa_teks = 0
        for h in rentang(a.halaman, len(pdf.pages)):
            pg = pdf.pages[h - 1]
            if not (pg.extract_text() or "").strip(): tanpa_teks += 1
            hasil_pg = []
            for tb in pg.find_tables():
                t = tb.extract()
                # perbaiki header yang tergabung jadi 1 sel (umum di PDF dari Excel)
                if len(tb.rows) > 1 and t and sum(1 for c in t[0] if c not in (None, "")) == 1 and len(t[0]) > 1:
                    kolom = [c for c in tb.rows[1].cells]
                    if all(kolom):
                        x0, top, x1, bottom = tb.rows[0].bbox
                        kata = pg.crop((x0, top, x1, bottom)).extract_words()
                        head = [""] * len(kolom)
                        for w in kata:
                            cx = (w["x0"] + w["x1"]) / 2
                            for j, c in enumerate(kolom):
                                if c[0] - 2 <= cx <= c[2] + 2:
                                    head[j] = (head[j] + " " + w["text"]).strip(); break
                        if sum(1 for h_ in head if h_) > 1: t[0] = head
                hasil_pg.append(t)
            for i, t in enumerate(hasil_pg, 1):
                rows = [[bersih(c) for c in r] for r in t if any(c not in (None, "") for c in r)]
                if len(rows) < 2: continue
                head = [c if c else f"Kolom{j+1}" for j, c in enumerate(rows[0])]
                tabel.append((f"H{h}_T{i}", pd.DataFrame(rows[1:], columns=head)))
    if not tabel:
        print("Tidak ada tabel terbaca." + (f" {tanpa_teks} halaman tanpa teks (kemungkinan scan, perlu OCR)." if tanpa_teks else "")); return
    with pd.ExcelWriter(a.out, engine="openpyxl") as w:
        if a.gabung:
            grup = {}
            for nama, df in tabel: grup.setdefault(tuple(df.columns), []).append(df)
            for k, (cols, dfs) in enumerate(grup.items(), 1):
                pd.concat(dfs, ignore_index=True).to_excel(w, sheet_name=f"Tabel{k}", index=False)
        else:
            for nama, df in tabel: df.to_excel(w, sheet_name=nama, index=False)
    wb = load_workbook(a.out)
    for ws in wb.worksheets:
        for c in ws[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1F3A5F")
        ws.freeze_panes = "A2"
        for i, col in enumerate(ws.columns, 1):
            ws.column_dimensions[get_column_letter(i)].width = min(max(10, max(len(str(c.value or "")) for c in col) + 2), 50)
    wb.save(a.out)
    print(f"OK {a.out}: {len(tabel)} tabel", "(digabung)" if a.gabung else "")


if __name__ == "__main__":
    main()
