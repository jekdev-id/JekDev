---
name: unduh_video_ytdlp
description: Unduh video/audio/playlist referensi dari YouTube, TikTok, Facebook, dll. pakai yt-dlp. Berisi resep resolusi, ambil audio MP3, playlist, metadata, urutan perbaikan error umum (JS runtime YouTube, impersonasi), dan aturan hak cipta. JekDev 2026, MIT.
---

# Unduh Video dengan yt-dlp

## Pasang
- yt-dlp (Unlicense / public domain): https://github.com/yt-dlp/yt-dlp
- Disarankan di virtualenv: `python3 -m venv venv && venv/bin/pip install -U "yt-dlp[default,curl-cffi]"`
  (`default` membawa solver JS YouTube `yt-dlp-ejs`; `curl-cffi` untuk impersonasi browser).
- FFmpeg wajib (gabung video+audio, konversi MP3).
- Runtime JavaScript wajib untuk YouTube: Deno (bawaan) **atau** Node. Kalau pakai Node: tambahkan `--js-runtimes node`. Tanpa runtime JS, YouTube sering memberi "Requested format is not available".

## Resep
```sh
Y=venv/bin/yt-dlp
BASE="--js-runtimes node --no-playlist"
$Y $BASE -o '%(id)s.%(ext)s' "<link>"                              # kualitas terbaik
$Y $BASE -S res:1080 -o '%(id)s.%(ext)s' "<link>"                  # batasi resolusi (720/1080/2160)
$Y $BASE -f 'bv*[height<=1080]+ba/b' -o '%(id)s.%(ext)s' "<link>"   # alternatif pemilihan format
$Y $BASE -x --audio-format mp3 -o '%(id)s.%(ext)s' "<link>"        # audio saja
$Y --js-runtimes node --yes-playlist -o '%(playlist_index)03d_%(id)s.%(ext)s' "<link playlist>"  # playlist
$Y $BASE -J "<link>" > meta.json                                    # metadata saja (judul, durasi, stats)
```
- Di jaringan dengan proxy yang memotong TLS, mungkin perlu `--no-check-certificate` (pahami risikonya).
- Simpan hasil sementara di folder kerja dan hapus setelah selesai dibedah.

## Kalau error (urutan coba)
1. Format hilang / pesan "update" → update paket di venv (`pip install -U ...`). Kalau dipasang lewat pip, jangan pakai `yt-dlp -U`.
2. YouTube "Requested format is not available" → pastikan runtime JS aktif (`--js-runtimes node` atau Deno terpasang).
3. Peringatan "impersonate target" → pasang `curl-cffi`; bisa paksa `--impersonate chrome`.
4. "No video formats found" untuk video tertentu padahal video lain di situs yang sama bisa → video itu dibatasi; **jangan cari jalan memutar** (cookie orang lain, situs pengunduh pihak ketiga). Minta filenya langsung ke pemilik.
5. "Sign in to confirm" / butuh login → berhenti; minta pemilik video mengirim file. Jangan pakai cookie akun orang tanpa izin.
6. Situs yang tidak didukung (mis. beberapa URL Threads) → baca caption lewat API/halaman resminya; minta file videonya.
7. HTTP 429 / rate limit → berhenti untuk situs itu, jangan dipaksa.

## Aturan pakai (wajib)
- Unduhan hanya untuk **referensi / riset / bedah gaya**, atau **konten milik sendiri**. Konten orang lain tidak diunggah ulang dan tidak dipotong jadi klip tanpa izin pemiliknya (risiko klaim hak cipta & monetisasi).
- Musik/audio dari unduhan tidak dipakai di karya sendiri kecuali lisensinya jelas.
- Jangan sebar file unduhan, jangan simpan cookie/token di repo.
- Jangan unduh massal akun orang.

## Contoh pemakaian
- Bedah video referensi: unduh → potong jadi contact sheet (ffmpeg) → transkrip (Whisper) → catat teknik.
- Arsip & QC konten sendiri: cek durasi/resolusi hasil upload, ambil audio untuk cek transkrip.
- Aplikasi editor video: **jangan bundel yt-dlp ke aplikasi publik** (risiko aturan toko aplikasi); biarkan pengguna mengunggah filenya sendiri.
