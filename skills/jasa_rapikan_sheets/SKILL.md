---
name: jasa_rapikan_sheets
description: Rapikan data Excel/CSV — spasi, baris/kolom kosong, Kapital nama, nomor HP 08..., tanggal seragam, Rp jadi angka, data dobel dipindah ke sheet Duplikat, header & filter rapi + laporan. Skrip sendiri MIT (pandas+openpyxl). JekDev 2026.
---

# Jasa Rapikan Excel / Hapus Data Dobel

**Skrip:** `scripts/rapikan_sheets.py` · **MIT**.

```
python scripts/rapikan_sheets.py data.xlsx data_rapi.xlsx \
   --kunci "Nama,No HP" --kapital "Nama,Kota" --telepon "No HP" --tanggal "Tgl Order" --angka "Harga"
```
- Hasil 3 sheet: Data, Duplikat (yang dibuang, bisa dicek klien), Laporan. File asli klien tidak ditimpa.
- Tanggal ISO (2026-11-01) dibaca tahun-bulan-hari; lainnya hari dulu (format Indonesia).
- Untuk Google Sheets klien: minta file diunduh .xlsx (kita tidak minta akses akun). Rumus/dashboard: tulis rumus di openpyxl atau Google Sheets API di sheet milik kita sendiri.
Uji 27 Nov: CSV 6 baris kotor → 3 baris bersih, 2 dobel terdeteksi (beda huruf besar & format HP), kolom kosong dibuang, HP "0812..." tersimpan sebagai teks.
