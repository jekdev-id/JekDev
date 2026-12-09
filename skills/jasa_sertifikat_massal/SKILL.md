---
name: jasa_sertifikat_massal
description: Isi nama otomatis ke template sertifikat/undangan PNG dari CSV — 1 PNG per orang + 1 PDF siap cetak, nama panjang otomatis mengecil. Skrip sendiri MIT (Pillow). JekDev 2026.
---

# Jasa Undangan / Sertifikat + Isi Nama Otomatis

**Skrip:** `scripts/sertifikat_massal.py` · **MIT**.

```
python scripts/sertifikat_massal.py template.png peserta.csv hasil/ \
   --kolom Nama --y 0.52 --ukuran 0.06 --warna 1F3A5F [--kolom2 Instansi --y2 0.63 --ukuran2 0.03] [--font font.ttf]
```
1. Desain template di Canva (atau editor desain lain) dengan area nama KOSONG, ekspor PNG ukuran besar.
2. Atur posisi (pecahan 0–1 dari lebar/tinggi); uji 1 nama terpanjang dulu, lihat gambarnya, baru semua.
3. Kirim folder PNG + SEMUA_SERTIFIKAT.pdf (zip).
Font bawaan DejaVu Serif Bold; font klien hanya kalau lisensinya boleh.
Uji 27 Nov: 3 nama (termasuk 45 huruf) → PNG + PDF, nama panjang mengecil pas di area.
