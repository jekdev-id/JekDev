---
name: jasa_daftar_pustaka
description: Rapikan daftar pustaka ke APA 7 atau IEEE (urut otomatis, miring, hanging indent DOCX), dengan peringatan field kosong. Skrip sendiri MIT. JekDev 2026.
---

# Jasa Rapikan Daftar Pustaka

**Skrip:** `scripts/daftar_pustaka.py` · **MIT**.

```
python scripts/daftar_pustaka.py sumber.json --gaya apa --docx Daftar_Pustaka.docx
python scripts/daftar_pustaka.py sumber.json --gaya ieee --bahasa en
```
1. Ubah daftar klien jadi `sumber.json` (jenis: jurnal/buku/web/skripsi/prosiding; penulis "Belakang, Depan").
2. Jalankan; baca peringatan "field kosong" → TANYA klien, jangan menebak tahun/halaman/DOI.
3. APA: urut abjad, Indonesia pakai "t.t." & "Diakses ..., dari"; IEEE: urut sesuai nomor kutipan di naskah.
- Nama Indonesia satu kata: tulis apa adanya (mis. "Sukarno") — cek manual.
- Format saja; isi & pemilihan sumber tetap milik klien (bukan joki).
Uji 27 Nov: 5 entri (jurnal+DOI, buku edisi 3, web lembaga, skripsi, 1 entri tak lengkap) → APA & IEEE benar, DOCX hanging indent 1,27 cm dicek visual.
