# JekDev 🚀

Home of **Jek Dev** — web, apps & games by JekDev.

Things people actually use, built step by step.

## 🛠️ What's here
- Web projects
- Apps
- Games
- **AI agent skills** — see [`skills/`](skills/)

New projects are being built — stay tuned.

## 🤖 AI agent skills (`skills/`)

Self-written skills (instructions in Bahasa Indonesia) for AI agents that support
`SKILL.md` skill folders. MIT licensed.

| Skill | What it does |
|---|---|
| [jasa_cek_puebi](skills/jasa_cek_puebi) | Cek ejaan bahasa Indonesia (PUEBI/EYD) + perbaikan aman otomatis (TXT/DOCX) |
| [jasa_cv_ats](skills/jasa_cv_ats) | Data JSON → CV 1 kolom ramah ATS (DOCX + PDF) + surat lamaran ID/EN |
| [jasa_daftar_pustaka](skills/jasa_daftar_pustaka) | Rapikan daftar pustaka ke APA 7 / IEEE (+ DOCX hanging indent) |
| [jasa_format_laporan](skills/jasa_format_laporan) | Format laporan/skripsi DOCX ke standar kampus umum tanpa mengubah isi |
| [jasa_lamaran_kerja_remote](skills/jasa_lamaran_kerja_remote) | Panduan lamaran kerja remote / AI-training yang jujur (teks saja) |
| [jasa_ppt_cepat](skills/jasa_ppt_cepat) | Outline JSON → PPTX 16:9 rapi + PDF pratinjau |
| [jasa_rapikan_sheets](skills/jasa_rapikan_sheets) | Bersihkan Excel/CSV + pisahkan data dobel + laporan |
| [jasa_sertifikat_massal](skills/jasa_sertifikat_massal) | Isi nama otomatis ke template sertifikat/undangan (PNG + PDF) |
| [jasa_tabel_pdf_excel](skills/jasa_tabel_pdf_excel) | Ambil tabel dari PDF berbasis teks ke Excel |
| [skala_aplikasi](skills/skala_aplikasi) | Checklist 10 tahap membuat web/app/APK siap skala dengan layanan gratis |
| [unduh_video_ytdlp](skills/unduh_video_ytdlp) | Resep yt-dlp (video, audio, playlist, perbaikan error) + aturan hak cipta |

### Install
1. Clone or download this repo.
2. Copy the skill folder you want (e.g. `skills/jasa_ppt_cepat/`) into your agent's skills folder
   (for example `~/.claude/skills/`, or wherever your agent loads `SKILL.md` skills from).
3. For skills with a `scripts/` folder, install the Python dependencies:
   `pip install python-docx python-pptx openpyxl Pillow pandas pdfplumber`
   (some steps also use LibreOffice `soffice` and Poppler `pdftoppm`/`pdftotext`).
4. Commands in each `SKILL.md` run from inside that skill's folder (`python scripts/<file>.py ...`).

These are helpers — always review the output before using or sending it.

## ⚡ Stack
JavaScript · HTML · CSS · Three.js · Cloudflare

## 📄 License
MIT — see [LICENSE](LICENSE). Each skill folder also carries its own MIT `LICENSE`.
