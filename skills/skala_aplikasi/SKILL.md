---
name: skala_aplikasi
description: Siap Skala Aplikasi — checklist 10 tahap membawa web/app/APK dari "jalan di laptop" sampai siap ribuan–jutaan pengguna (deploy, env, domain/DNS, HTTPS, load balancer, database terpusat, cache, replikasi, CDN, auto scaling), dipetakan ke layanan gratis (contoh Cloudflare Pages/Workers/D1/KV). Pakai saat merancang, merilis, atau menaikkan kapasitas proyek, dan saat bikin konten edukasi developer. JekDev 2026, MIT.
---
# Siap Skala Aplikasi (skala_aplikasi)

Prinsip utama (baca dulu):
1. **Mulai paling sederhana; tambah komponen hanya untuk menghapus masalah yang benar-benar terlihat** (diukur, bukan ditebak). Tiap komponen baru = titik rusak + biaya baru.
2. **Gratis dulu.** Hampir semua tahap di bawah ada versi gratisnya. Server/VPS/berbayar hanya kalau ada kebutuhan nyata (always-on berat, di atas kuota gratis) dan pemilik proyek menyetujui biayanya.
3. **Jangan patok ke satu perangkat.** Pakai standar web umum, tapi tetap ringan untuk HP kelas menengah.
4. **Jangan pernah uji beban ke situs/server orang lain.** Uji beban milik sendiri hanya ringan, ke lingkungan preview, dan tidak melebihi kuota gratis.

## 10 tahap

| # | Konsep | Masalah yang diselesaikan | Versi gratis (contoh) | Cek "sudah?" |
|---|---|---|---|---|
| 1 | Deploy | App mati kalau laptop mati | Hosting statis (mis. Cloudflare Pages) + fungsi serverless (Pages Functions/Workers); game web → platform game; APK → file rilis | URL publik terbuka dari HP lain; laptop mati tetap jalan |
| 2 | Konfigurasi environment | Kode masih panggil `localhost`, kunci tertanam | Variabel/secret platform (mis. `wrangler secret`), config per lingkungan (preview vs produksi), **tidak ada secret di repo/bundle** | grep bundle: tidak ada `localhost`, tidak ada key |
| 3 | Domain & DNS | Alamat panjang/acak | Subdomain gratis bawaan platform; domain sendiri bila memang dibeli | Nama mudah diingat; DNS benar; file verifikasi mesin pencari ikut tiap deploy |
| 4 | HTTPS | Peringatan "tidak aman" | Otomatis di platform modern; tambah header keamanan (HSTS, CSP, X-Frame-Options) | Gembok tampil; tidak ada mixed content; header terpasang |
| 5 | Load balancer | Satu server kewalahan saat ramai | Edge/CDN platform sudah membagi trafik | Logika **stateless** (tidak simpan sesi di memori fungsi) |
| 6 | Database terpusat | Data tiap server beda, stok terjual dua kali | Satu database (mis. D1/SQL) sebagai sumber kebenaran; transaksi/constraint UNIQUE untuk stok/slot; **atau** tanpa server (IndexedDB lokal) | Ada constraint anti-dobel; tidak ada tulis ganda dari dua sumber |
| 7 | Cache | Database kewalahan oleh permintaan sama | `Cache-Control`, Cache API/CDN, KV untuk data jarang berubah | Aset statis cache panjang + nama file ber-hash |
| 8 | Replikasi / cadangan | DB utama rusak = semua hilang | Ekspor/backup berkala; simpan build rilis + catatan rollback; data lokal → fitur ekspor/impor | Ada ROLLBACK.txt + cara pulih yang sudah dicoba sekali |
| 9 | CDN | Pengguna jauh lambat | CDN global platform; kompres gambar (WebP/AVIF), lazy-load, video jangan di-bundle | Halaman awal kecil; Lighthouse lulus |
| 10 | Auto scaling | Kewalahan saat ramai, mubazir saat sepi | Serverless otomatis skala; yang dijaga = **kuota gratis**: batas harian per IP/pengguna + fallback saat kuota habis | Ada pembatas + pesan ramah saat batas tercapai; tidak ada tagihan kejutan |

Wajib di semua tahap: **rate limit/anti-abuse**, **pemantauan** (URL hidup, error rate, kuota), **rollback < 5 menit**, **privasi** (tanpa data pribadi di repo publik).

## Alur kerja
1. **Tentukan skala target** dengan angka kasar: pengguna/hari, puncak serentak, ukuran data, ada uang/stok atau tidak (risiko dobel).
2. **Pilih tingkat** — jangan lompat:
   - **Tingkat A:** statis + hitung di sisi klien. Tahap 1–4, 7, 9.
   - **Tingkat B:** + fungsi serverless + database/KV (chatbot, form, toko kecil). Tambah tahap 6, 8, 10.
   - **Tingkat C:** butuh server always-on/berat/realtime (multiplayer online, render, antrean besar) → rencana tertulis + estimasi biaya → persetujuan pemilik sebelum apa pun.
3. **Isi tabel "Cek sudah?"** untuk proyek itu; yang belum = tiket kerja.
4. **Uji** di preview: buka di ukuran HP (mis. 412 px, UA mobile), cek header, uji batas kuota dengan beberapa request saja.
5. **Rilis**: preview dulu → disetujui → produksi; simpan rollback.
6. **Catat** tingkat + checklist di catatan proyek.

## Contoh pemakaian
- **Web app analisis data di browser** (Tingkat A): data disimpan lokal (IndexedDB) + ekspor/impor file; cek bundle bebas secret tiap rilis, rollback teruji.
- **APK baru**: putuskan di awal apakah proses berat jalan di perangkat (gratis, lambat di HP murah) atau di server (berbayar). Config produksi terpisah, simpan APK lama untuk rollback, **jangan tanam key di APK** (bisa dibongkar).
- **Game web multiplayer** = Tingkat C (server realtime): susun rencana + biaya dulu.
- **Toko/pemesanan slot** (Tingkat B): constraint anti-dobel, cache daftar, batas harian bot.
- **Konten edukasi developer**: format "1 tokoh, 1 aplikasi, 10 masalah → 10 konsep" cocok untuk seri edukasi coding. Tulis naskah sendiri dan cek fakta tiap konsep.

## Batas
- Tidak mendaftar akun, membeli domain/server, atau mengaktifkan billing tanpa persetujuan pemilik.
- Tidak menjalankan uji beban/DDoS ke pihak mana pun tanpa izin tertulis, target, dan cakupan yang jelas.
- Angka kuota gratis platform berubah-ubah — **selalu cek dokumen resmi** sebelum dijadikan dasar keputusan.
