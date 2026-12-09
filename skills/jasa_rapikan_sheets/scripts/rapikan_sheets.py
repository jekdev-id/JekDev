#!/usr/bin/env python3
"""rapikan_sheets.py — bersihkan data Excel/CSV + hapus data dobel + tampilan rapi. MIT, JekDev 2026.

Pakai:  python rapikan_sheets.py masuk.xlsx|.csv keluar.xlsx [--sheet NAMA] [--kunci "Nama,No HP"]
        [--kapital "Nama,Kota"] [--telepon "No HP"] [--tanggal "Tgl Order"] [--format-tanggal %d/%m/%Y]
        [--angka "Harga,Qty"]
Yang dikerjakan:
- hapus spasi berlebih di semua sel teks, hapus baris & kolom yang kosong total
- --kapital  : kolom nama/kota jadi Huruf Kapital Tiap Kata
- --telepon  : nomor HP diseragamkan ke format 08xxxxxxxxxx (dari +62 / 62 / 8xx / spasi / strip)
- --tanggal  : kolom tanggal dibaca (format campur) lalu ditulis seragam
- --angka    : "Rp 15.000" / "15,000" -> angka 15000
- data dobel : sama persis (atau sama pada kolom --kunci) -> baris pertama disimpan, sisanya pindah ke sheet "Duplikat"
- hasil: sheet "Data" (header tebal berwarna, freeze baris 1, filter, lebar kolom otomatis),
  "Duplikat", dan "Laporan" (ringkasan perubahan). Data asli tidak ditimpa.
"""
import argparse, re
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter


def daftar(s):
    return [x.strip() for x in s.split(",") if x.strip()] if s else []


def telp(v):
    if pd.isna(v): return v
    d = re.sub(r"\D", "", str(v).split(".")[0] if isinstance(v, float) else str(v))
    if not d: return v
    if d.startswith("62"): d = "0" + d[2:]
    elif d.startswith("8"): d = "0" + d
    return d


def angka(v):
    if pd.isna(v) or isinstance(v, (int, float)): return v
    s = re.sub(r"[^\d,.\-]", "", str(v))
    if not s: return v
    if re.search(r"\.\d{3}(\D|$)", s) and "," not in s: s = s.replace(".", "")
    elif re.search(r",\d{3}(\D|$)", s) and "." not in s: s = s.replace(",", "")
    else: s = s.replace(".", "").replace(",", ".")
    try:
        f = float(s); return int(f) if f.is_integer() else f
    except ValueError: return v


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("masuk"); ap.add_argument("keluar")
    ap.add_argument("--sheet"); ap.add_argument("--kunci"); ap.add_argument("--kapital"); ap.add_argument("--telepon")
    ap.add_argument("--tanggal"); ap.add_argument("--format-tanggal", default="%d/%m/%Y"); ap.add_argument("--angka")
    a = ap.parse_args(); log = []
    if a.masuk.lower().endswith(".csv"):
        df = pd.read_csv(a.masuk, dtype=str, keep_default_na=False, sep=None, engine="python")
    else:
        df = pd.read_excel(a.masuk, sheet_name=a.sheet or 0, dtype=str, keep_default_na=False)
    awal = len(df); df.columns = [re.sub(r"\s+", " ", str(c)).strip() for c in df.columns]
    df = df.apply(lambda col: col.map(lambda v: re.sub(r"\s+", " ", v).strip() if isinstance(v, str) else v))
    df = df.replace("", pd.NA)
    kosong_baris = int(df.isna().all(axis=1).sum()); df = df.dropna(how="all")
    kol_kosong = [c for c in df.columns if df[c].isna().all() or str(c).startswith("Unnamed")and df[c].isna().all()]
    df = df.drop(columns=kol_kosong)
    log += [f"Baris awal: {awal}", f"Baris kosong dihapus: {kosong_baris}", f"Kolom kosong dihapus: {len(kol_kosong)} {kol_kosong if kol_kosong else ''}"]
    for c in daftar(a.kapital):
        if c in df: df[c] = df[c].map(lambda v: v.title() if isinstance(v, str) else v); log.append(f"Kapital tiap kata: {c}")
    for c in daftar(a.telepon):
        if c in df: df[c] = df[c].map(telp); log.append(f"Nomor HP diseragamkan (08...): {c}")
    for c in daftar(a.angka):
        if c in df: df[c] = df[c].map(angka); log.append(f"Teks angka/rupiah jadi angka: {c}")
    for c in daftar(a.tanggal):
        if c in df:
            def baca_tgl(v):
                if pd.isna(v): return pd.NaT
                v = str(v)
                m = re.match(r"^(\d{4})[-/.](\d{1,2})[-/.](\d{1,2})", v)  # tahun-bulan-hari (-, / atau .)
                if m:
                    return pd.to_datetime(f"{m[1]}-{m[2]}-{m[3]}", errors="coerce", format="%Y-%m-%d")
                return pd.to_datetime(v, errors="coerce", dayfirst=True)
            t = df[c].map(baca_tgl)
            gagal = int((t.isna() & df[c].notna()).sum())
            df[c] = [x.strftime(a.format_tanggal) if pd.notna(x) else o for x, o in zip(t, df[c])]
            log.append(f"Tanggal diseragamkan ({a.format_tanggal}): {c}" + (f" — {gagal} sel tidak terbaca, dibiarkan" if gagal else ""))
    kunci = [c for c in daftar(a.kunci) if c in df] or list(df.columns)
    banding = df[kunci].apply(lambda col: col.map(lambda v: str(v).lower() if pd.notna(v) else ""))
    dobel = banding.duplicated(keep="first")
    duplikat = df[dobel]; df = df[~dobel]
    log += [f"Data dobel (kunci: {', '.join(kunci)}): {len(duplikat)} baris dipindah ke sheet Duplikat", f"Baris akhir: {len(df)}"]
    with pd.ExcelWriter(a.keluar, engine="openpyxl") as w:
        df.to_excel(w, sheet_name="Data", index=False)
        duplikat.to_excel(w, sheet_name="Duplikat", index=False)
        pd.DataFrame({"Laporan": log}).to_excel(w, sheet_name="Laporan", index=False)
    wb = load_workbook(a.keluar); tipis = Side(style="thin", color="D0D7DE")
    for ws in wb.worksheets:
        for cell in ws[1]:
            cell.font = Font(bold=True, color="FFFFFF"); cell.fill = PatternFill("solid", fgColor="1F3A5F")
            cell.alignment = Alignment(vertical="center", horizontal="center", wrap_text=True)
        ws.freeze_panes = "A2"
        if ws.max_row > 1 and ws.title != "Laporan": ws.auto_filter.ref = ws.dimensions
        for i, col in enumerate(ws.columns, 1):
            panjang = max((len(str(c.value)) for c in col if c.value is not None), default=8)
            ws.column_dimensions[get_column_letter(i)].width = min(max(10, panjang + 2), 60)
            for c in col[1:]:
                c.border = Border(top=tipis, bottom=tipis, left=tipis, right=tipis)
                if isinstance(c.value, (int, float)) and get_column_letter(i) and ws.cell(1, i).value in daftar(a.angka):
                    c.number_format = "#,##0"
        for r in range(2, ws.max_row + 1, 2):
            for c in ws[r]: c.fill = PatternFill("solid", fgColor="F3F6F9")
    wb.save(a.keluar)
    print("OK", a.keluar); [print(" -", x) for x in log]


if __name__ == "__main__":
    main()
