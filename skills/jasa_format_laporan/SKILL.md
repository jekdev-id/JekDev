---
name: jasa_format_laporan
description: Format laporan/skripsi DOCX ke standar kampus (A4, margin 4-3-3-3, TNR 12, spasi 1,5, BAB halaman baru, nomor halaman, daftar isi otomatis) tanpa mengubah isi. Skrip sendiri MIT. JekDev 2026.
---

# Jasa Format Laporan / Skripsi

**Skrip:** `scripts/format_laporan.py` · **MIT**.

```
python scripts/format_laporan.py naskah.docx naskah_rapi.docx --daftar-isi --pdf
# opsi: --margin 4,3,3,3  --font "Times New Roman"  --ukuran 12  --spasi 1.5  --nomor-hal bawah-tengah|kanan-atas
```
- Paragraf "BAB I ..." / gaya Title → Heading 1 (tengah, kapital, halaman baru). Subbab sebaiknya sudah bergaya Heading 2/3 di Word; kalau belum, set dulu.
- Daftar isi = field Word: klien buka di Word → klik kanan → Update Field (LibreOffice tidak mengisinya otomatis di PDF pratinjau).
- **Selalu tanya pedoman kampus klien** (margin, font, posisi nomor halaman berbeda tiap kampus) lalu sesuaikan opsi.
- Isi tidak diubah. Tidak menerima joki skripsi.
Uji 27 Nov: dokumen berantakan (Arial 10, spasi 1) → A4, TNR 12, spasi 1,5, BAB I & II tiap halaman baru, nomor halaman, daftar isi — 4 halaman dicek.
