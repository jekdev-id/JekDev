#!/usr/bin/env python3
"""sertifikat_massal.py — isi nama otomatis ke template sertifikat/undangan (PNG/JPG) -> PNG + 1 PDF. MIT, JekDev 2026.

Pakai:  python sertifikat_massal.py template.png daftar.csv folder_hasil --kolom Nama
        [--y 0.52] [--x 0.5] [--ukuran 0.06] [--warna 1F3A5F] [--font path.ttf] [--kolom2 Instansi --y2 0.60 --ukuran2 0.03]
- template = desain Canva klien yang sudah diekspor PNG dengan area nama kosong
- posisi x/y & ukuran font = pecahan lebar/tinggi gambar (0.5 = tengah); nama panjang otomatis dikecilkan
- hasil: 001_Nama.png ... + SEMUA_SERTIFIKAT.pdf (siap cetak)
"""
import argparse, csv, os, re
from PIL import Image, ImageDraw, ImageFont

FONT_DEFAULT = ["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]


def font(path, px):
    for p in ([path] if path else []) + FONT_DEFAULT:
        if p and os.path.exists(p): return ImageFont.truetype(p, px)
    return ImageFont.load_default()


def tulis(draw, teks, W, H, x, y, ukuran, warna, fpath, maks_lebar=0.8):
    px = int(H * ukuran)
    while True:
        f = font(fpath, px); b = draw.textbbox((0, 0), teks, font=f)
        if b[2] - b[0] <= W * maks_lebar or px < 10: break
        px -= 2
    draw.text((W * x, H * y), teks, font=f, fill="#" + warna, anchor="mm")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("template"); ap.add_argument("daftar"); ap.add_argument("folder")
    ap.add_argument("--kolom", default="Nama"); ap.add_argument("--x", type=float, default=0.5); ap.add_argument("--y", type=float, default=0.52)
    ap.add_argument("--ukuran", type=float, default=0.06); ap.add_argument("--warna", default="1F3A5F"); ap.add_argument("--font")
    ap.add_argument("--kolom2"); ap.add_argument("--y2", type=float, default=0.60); ap.add_argument("--ukuran2", type=float, default=0.03)
    a = ap.parse_args(); os.makedirs(a.folder, exist_ok=True)
    with open(a.daftar, encoding="utf-8-sig") as f:
        baris = [r for r in csv.DictReader(f) if (r.get(a.kolom) or "").strip()]
    hasil = []
    for i, r in enumerate(baris, 1):
        im = Image.open(a.template).convert("RGB"); W, H = im.size; d = ImageDraw.Draw(im)
        tulis(d, r[a.kolom].strip(), W, H, a.x, a.y, a.ukuran, a.warna, a.font)
        if a.kolom2 and r.get(a.kolom2): tulis(d, r[a.kolom2].strip(), W, H, a.x, a.y2, a.ukuran2, a.warna, a.font)
        nama = re.sub(r"[^\w\-]+", "_", r[a.kolom].strip())[:40]
        p = os.path.join(a.folder, f"{i:03d}_{nama}.png"); im.save(p); hasil.append(im)
    if hasil:
        hasil[0].save(os.path.join(a.folder, "SEMUA_SERTIFIKAT.pdf"), save_all=True, append_images=hasil[1:], resolution=150)
    print(f"OK {len(hasil)} sertifikat -> {a.folder}")


if __name__ == "__main__":
    main()
