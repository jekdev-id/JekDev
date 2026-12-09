---
name: jasa_ppt_cepat
description: Jasa PPT cepat — outline JSON jadi PPTX 16:9 rapi (judul, poin, dua kolom, angka, gambar, penutup) + PDF pratinjau. Skrip sendiri MIT (python-pptx). JekDev 2026.
---

# Jasa PPT Cepat

**Skrip:** `scripts/buat_ppt.py` · Lisensi **MIT** (boleh dibagikan).

## Cara pakai
1. Tulis isi slide dari materi klien ke `outline.json` (format lengkap ada di kepala skrip). Tipe slide: `poin`, `dua_kolom`, `angka`, `gambar`, `penutup`; `catatan` = speaker notes.
2. Buat file:
```
python scripts/buat_ppt.py outline.json hasil.pptx --tema navy   # navy|hijau|merah|abu
soffice --headless --convert-to pdf hasil.pptx     # pratinjau / versi PDF
pdftoppm -r 40 -png hasil.pdf cek                  # WAJIB lihat gambarnya sebelum kirim
```
## Aturan kualitas
- Maks 6 poin per slide (skrip memberi peringatan), 1 ide per slide, angka/data hanya dari klien.
- Isi tetap materi klien (bukan joki tugas). Kalau klien mau desain Canva, pakai Canva; skrip ini untuk PPTX cepat yang bisa diedit di PowerPoint/Google Slides.
- Referensi desain (baca saja): prinsip slide dari minimax-ai/skills pptx-generator (MIT) — kodenya TIDAK dijalankan.

Uji 27 Nov: 5 slide (judul, poin, angka, dua kolom, penutup) → PPTX + PDF, dicek visual, rapi.
