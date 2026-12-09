---
name: jasa_cv_ats
description: Jasa CV ATS + surat lamaran — data JSON jadi CV 1 kolom ramah ATS (DOCX+PDF) dan surat lamaran Indonesia/Inggris, plus panduan menulis isi & lamaran kerja remote/freelance. Skrip sendiri MIT. JekDev 2026.
---

# Jasa CV ATS + Surat Lamaran

**Skrip:** `scripts/buat_cv.py` · **MIT** (boleh dibagikan).

```
python scripts/buat_cv.py data.json hasil/ --pdf
pdftotext hasil/CV_*.pdf - | head      # cek teksnya terbaca (syarat ATS)
pdftoppm -r 45 -png hasil/CV_*.pdf cek # cek tampilan
```
`data.json`: nama, kontak, bahasa (id/en), ringkasan, pengalaman, pendidikan, organisasi, keahlian, sertifikat, surat (format di kepala skrip).

## Aturan ATS
- 1 kolom, tanpa tabel/foto/ikon/grafik bar skill; judul bagian standar (PENGALAMAN/EXPERIENCE...).
- Bullet = kata kerja + apa + hasil (angka hanya kalau klien punya datanya).
- Cocokkan kata kunci dari iklan lowongan ke bagian Keahlian/Pengalaman — tanpa mengarang.
- **Jujur:** jangan menambah gelar, tahun, sertifikat, level bahasa yang tidak diberikan klien. Data kosong → tanya klien.
- Data pribadi (NIK, alamat lengkap, tanggal lahir) tidak perlu di CV kecuali klien minta.

## Surat lamaran / proposal freelance (3–5 kalimat untuk platform remote)
1. Siapa kamu + posisi yang dilamar. 2. 1–2 bukti relevan (pengalaman nyata). 3. Kecocokan dengan syarat (jujur kalau ada yang belum terpenuhi). 4. Ketersediaan jam + ajakan.

## Latihan wawancara
Ambil 8–10 pertanyaan dari iklan + CV (perkenalan, kenapa posisi ini, pengalaman paling relevan, kelemahan, situasi sulit, gaji/ketersediaan); tulis contoh jawaban pola STAR dari pengalaman ASLI klien.

Referensi (baca saja, kode tidak dijalankan): paramchoudhary/resumeskills (MIT) — resume-ats-optimizer, cover-letter-generator, interview-prep-generator.
Uji 27 Nov: CV contoh + surat lamaran → DOCX & PDF, teks PDF terbaca, tampilan rapi 1 halaman.
