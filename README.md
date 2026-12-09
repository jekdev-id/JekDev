# JekDev 🚀

Home of **Jek Dev** — web, apps & games by JekDev.

Things people actually use, built step by step.

## 🛠️ What's here
- Web projects
- Apps
- Games
- **AI agent skills** — one repo per skill, see the index below

New projects are being built — stay tuned.

## 🤖 AI agent skills

Self-written skills (instructions in Bahasa Indonesia) for AI agents that support
`SKILL.md` skill folders (Claude Code, OpenCode, and others). MIT licensed.
Each skill now lives in its own repository — open one for its README, install steps and dependencies.

| Skill | Repo | What it does |
|---|---|---|
| [Cek Ejaan PUEBI](https://github.com/jekdev-id/cek-ejaan-puebi-skill) | `cek-ejaan-puebi-skill` | Indonesian spelling checker (PUEBI/EYD) for AI agents: rule-based report + safe auto-fix for TXT/DOCX. |
| [CV ATS Generator](https://github.com/jekdev-id/cv-ats-generator-skill) | `cv-ats-generator-skill` | ATS-friendly CV generator for AI agents: JSON data to 1-column CV (DOCX + PDF) plus cover letter in Indonesian/English. |
| [Daftar Pustaka APA 7 / IEEE](https://github.com/jekdev-id/daftar-pustaka-apa-ieee-skill) | `daftar-pustaka-apa-ieee-skill` | Bibliography formatter for AI agents: APA 7 or IEEE references, auto-sorted, DOCX hanging indent, missing-field warnings. |
| [Format Laporan / Skripsi](https://github.com/jekdev-id/format-laporan-skripsi-skill) | `format-laporan-skripsi-skill` | Thesis/report DOCX formatter for AI agents: A4, campus margins, Times New Roman 12, 1.5 spacing, chapters on new pages, page numbers, TOC — content unchanged. |
| [Lamaran Kerja Remote & AI-Training](https://github.com/jekdev-id/lamaran-kerja-remote-skill) | `lamaran-kerja-remote-skill` | Honest remote / AI-training job application guide for AI agents: screen listings, check AI-use rules, write short proposals, summarize guidelines. |
| [PPT Cepat (JSON → PPTX)](https://github.com/jekdev-id/ppt-generator-skill) | `ppt-generator-skill` | PowerPoint generator for AI agents: JSON outline to clean 16:9 PPTX (title, bullets, two columns, numbers, images, closing) + PDF preview. |
| [Rapikan Excel / Hapus Data Dobel](https://github.com/jekdev-id/excel-data-cleaner-skill) | `excel-data-cleaner-skill` | Excel/CSV cleaner for AI agents: trim spaces, capitalize names, normalize phone numbers & dates, Rp to numbers, move duplicates to a separate sheet + report. |
| [Sertifikat / Undangan Massal](https://github.com/jekdev-id/sertifikat-massal-skill) | `sertifikat-massal-skill` | Bulk certificate & invitation generator for AI agents: fill names from CSV into a PNG template — one PNG per person + one print-ready PDF. |
| [Tabel PDF ke Excel](https://github.com/jekdev-id/pdf-table-to-excel-skill) | `pdf-table-to-excel-skill` | PDF table extractor for AI agents: pull tables from text-based PDFs into Excel (per table or merged), fix merged headers. |
| [Siap Skala Aplikasi](https://github.com/jekdev-id/app-scaling-checklist-skill) | `app-scaling-checklist-skill` | App scaling checklist for AI agents: 10 steps from laptop to production (deploy, env, DNS, HTTPS, load balancer, DB, cache, replication, CDN, auto scaling) using free tiers. |
| [Unduh Video dengan yt-dlp](https://github.com/jekdev-id/yt-dlp-downloader-skill) | `yt-dlp-downloader-skill` | yt-dlp recipes for AI agents: download video/audio/playlists from YouTube, TikTok, Facebook, fix common errors (JS runtime, impersonation), copyright rules. |

### Install (any skill)
1. Clone or download the skill's repo.
2. Copy its folder into your agent's skills folder (for example `~/.claude/skills/<skill-name>/`).
3. If the skill has a `scripts/` folder, install the Python dependencies listed in its README.

These are helpers — always review the output before using or sending it.

## ⚡ Stack
JavaScript · HTML · CSS · Three.js · Cloudflare

## 📄 License
MIT — see [LICENSE](LICENSE). Each skill repo also carries its own MIT `LICENSE`.
