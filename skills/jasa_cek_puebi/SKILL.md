---
name: jasa_cek_puebi
description: Cek ejaan bahasa Indonesia (PUEBI/EYD) berbasis aturan — di-/ke- salah sambung/pisah, kata tidak baku, kata informal, spasi & tanda baca, kata ganda — laporan tabel + perbaikan aman otomatis (TXT/DOCX). Skrip sendiri MIT. JekDev 2026.
---

# Jasa Cek Ejaan PUEBI + proofreading naskah/caption/QA bahasa

**Skrip:** `scripts/cek_puebi.py` · **MIT**.

```
python scripts/cek_puebi.py naskah.docx --laporan laporan.md --perbaiki naskah_rapi.docx
```
- Otomatis (aman): dirumah→di rumah, di lakukan→dilakukan, praktek→praktik, analisa→analisis, resiko→risiko, spasi.
- "Cek manual": kata informal (nggak, udah), huruf kecil awal kalimat, kata ganda — putuskan sendiri, lalu baca ulang seluruh naskah.
- Catatan: `--perbaiki` di DOCX menyatukan format huruf (tebal/miring) dalam paragraf yang diubah — cek paragraf itu.
- Ini alat bantu; editor manusia (agen) tetap membaca ulang. Tidak ada layanan online/API.
Uji 27 Nov: naskah 5 baris → 19 temuan benar, baris benar ("di kantor", "di antara", "diambil") tidak ditandai.
