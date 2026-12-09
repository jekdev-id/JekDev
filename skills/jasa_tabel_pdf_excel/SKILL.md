---
name: jasa_tabel_pdf_excel
description: Ambil tabel dari PDF berbasis teks ke Excel (per tabel atau digabung), perbaiki header yang tergabung. pdfplumber (MIT) + skrip sendiri MIT. JekDev 2026.
---

# Jasa Tabel PDF jadi Excel

**Skrip:** `scripts/tabel_pdf_ke_excel.py` · pdfplumber 0.11.11 (MIT).

```
python scripts/tabel_pdf_ke_excel.py dokumen.pdf hasil.xlsx --halaman 1-3 [--gabung]
```
- Hanya PDF yang teksnya bisa diblok/dicopy. PDF hasil scan/foto → skrip bilang "halaman tanpa teks"; jangan janjikan ke klien (OCR belum terpasang).
- Selalu bandingkan beberapa baris hasil dengan PDF asli; lalu bisa dirapikan dengan jasa_rapikan_sheets.
- Ubah PDF/Word/PPT jadi teks rapi: pakai konverter dokumen-ke-teks (mis. MarkItDown, MIT).
Uji 27 Nov: PDF tabel 4 baris → Excel dengan header & data cocok.
