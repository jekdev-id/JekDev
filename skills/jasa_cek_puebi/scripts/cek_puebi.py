#!/usr/bin/env python3
"""cek_puebi.py — pemeriksa ejaan bahasa Indonesia (PUEBI/EYD V) berbasis aturan. MIT, JekDev 2026.

Pakai:  python cek_puebi.py naskah.docx|.txt|.md [--laporan laporan.md] [--perbaiki hasil.docx|.txt]
Memeriksa:
 1. "di"/"ke" kata depan yang salah disambung (dirumah -> di rumah, kesana -> ke sana)
 2. "di" awalan pasif yang salah dipisah (di lakukan -> dilakukan)
 3. kata tidak baku -> baku (praktek -> praktik, analisa -> analisis, resiko -> risiko, ...)
 4. kata informal (nggak, udah, bikin, ...) — hanya ditandai, tidak diganti otomatis
 5. spasi ganda, spasi sebelum tanda baca, tanpa spasi sesudah koma/titik
 6. kata ganda tidak sengaja (yang yang), huruf kecil di awal kalimat
--perbaiki hanya menerapkan perbaikan AMAN (1, 2, 3, 5). Sisanya tetap perlu dicek manusia.
Ini alat bantu, bukan pengganti editor: hasil tetap dibaca ulang sebelum dikirim ke klien.
"""
import re, sys, argparse

TEMPAT = ("rumah sekolah kampus kantor pasar kelas sana sini situ mana atas bawah dalam luar depan belakang "
          "tengah samping antara sekitar jalan desa kota kampung toko kebun sawah laut pantai masjid gereja "
          "lapangan lokasi tempat perpustakaan hotel bandara stasiun terminal pinggir ujung balik seberang "
          "indonesia jakarta jawa daerah wilayah lingkungan masyarakat lapangan dunia mana-mana").split()
KE_TEMPAT = ("sana sini situ mana rumah sekolah kampus kantor pasar atas bawah dalam luar depan belakang "
             "tengah samping kota desa jakarta mana-mana").split()
BAKU = {
 "praktek": "praktik", "sistim": "sistem", "analisa": "analisis", "resiko": "risiko", "nasehat": "nasihat",
 "ijin": "izin", "jaman": "zaman", "merubah": "mengubah", "survey": "survei", "kedepannya": "ke depannya", "kedepan": "ke depan", "rubah": "ubah", "kwalitas": "kualitas",
 "kwantitas": "kuantitas", "aktifitas": "aktivitas", "efektifitas": "efektivitas", "produktifitas": "produktivitas",
 "kreatifitas": "kreativitas", "sensitifitas": "sensitivitas", "frekwensi": "frekuensi", "apotik": "apotek",
 "hutang": "utang", "karir": "karier", "obyek": "objek", "subyek": "subjek", "obyektif": "objektif",
 "subyektif": "subjektif", "sekedar": "sekadar", "standarisasi": "standardisasi", "tehnik": "teknik",
 "tehnologi": "teknologi", "tekhnologi": "teknologi", "nampak": "tampak", "silahkan": "silakan", "antri": "antre",
 "atlit": "atlet", "cabe": "cabai", "trampil": "terampil", "ketrampilan": "keterampilan", "kadaluarsa": "kedaluwarsa",
 "kadaluwarsa": "kedaluwarsa", "jadual": "jadwal", "telor": "telur", "tahta": "takhta", "ijasah": "ijazah",
 "propinsi": "provinsi", "konkrit": "konkret", "kongkrit": "konkret", "hakekat": "hakikat", "himbauan": "imbauan",
 "himbau": "imbau", "hembus": "embus", "faham": "paham", "fikir": "pikir", "fikiran": "pikiran", "nafas": "napas",
 "jenasah": "jenazah", "mesjid": "masjid", "sholat": "salat", "do'a": "doa", "ramadhan": "Ramadan",
 "methode": "metode", "metoda": "metode", "tauladan": "teladan", "utang-piutang": "utang piutang",
 "diagnosa": "diagnosis", "hipotesa": "hipotesis", "sintesa": "sintesis", "azas": "asas", "azan": "azan",
 "milyar": "miliar", "milyard": "miliar", "trilyun": "triliun", "kwitansi": "kuitansi", "kwartal": "kuartal",
 "persen": "persen", "prosen": "persen", "relijius": "religius", "sekertaris": "sekretaris", "seksama": "saksama",
 "terlanjur": "telanjur", "terlantar": "telantar", "memparkir": "memarkir", "mengkonsumsi": "mengonsumsi",
 "mengkoordinasi": "mengoordinasi", "mengkoordinasikan": "mengoordinasikan", "mempengaruhi": "memengaruhi",
 "mensukseskan": "menyukseskan", "mentaati": "menaati", "menterjemahkan": "menerjemahkan", "pengrajin": "perajin",
 "merubahnya": "mengubahnya", "dirubah": "diubah", "perduli": "peduli", "pebruari": "Februari", "nopember": "November",
 "photo": "foto", "foto copy": "fotokopi", "fotocopy": "fotokopi", "online": "daring", "offline": "luring",
 "orang tua": "orang tua", "acara-acara": "acara-acara", "dimana": "di mana", "kemana": "ke mana", "darimana": "dari mana",
}
INFORMAL = {"nggak": "tidak", "gak": "tidak", "ga": "tidak", "enggak": "tidak", "udah": "sudah", "aja": "saja",
            "bikin": "membuat", "gimana": "bagaimana", "kayak": "seperti", "banget": "sekali", "nggak": "tidak",
            "pake": "pakai", "kalo": "kalau", "dapet": "dapat", "ngga": "tidak", "tau": "tahu", "emang": "memang",
            "sampe": "sampai", "biar": "agar", "gitu": "begitu", "gini": "begini", "dong": "(hapus)", "sih": "(hapus)"}
BUKAN_VERBA = set(TEMPAT) | {"mana", "antara", "pihak", "satu", "sisi", "awal", "akhir", "tahun", "bulan", "hari", "masa"}


def baca(path):
    if path.lower().endswith(".docx"):
        from docx import Document
        return [p.text for p in Document(path).paragraphs]
    return open(path, encoding="utf-8").read().split("\n")


def sama_kapital(asal, ganti):
    if asal.isupper() and len(asal) > 1: return ganti.upper()
    if asal[:1].isupper(): return ganti[:1].upper() + ganti[1:]
    return ganti


def periksa_baris(t):
    temuan = []  # (jenis, asal, saran, aman)
    for m in re.finditer(r"\b([Dd]i|[Kk]e)(" + "|".join(sorted(TEMPAT, key=len, reverse=True)) + r")\b", t):
        if m.group(1).lower() == "ke" and m.group(2).lower() not in KE_TEMPAT: continue
        kata = m.group(0)
        if kata.lower() in ("diantara", "disamping") : pass
        temuan.append(("kata depan disambung", kata, f"{m.group(1)} {m.group(2)}", True))
    for m in re.finditer(r"\b([Dd]i) ([a-z]{3,}(?:kan|i|nya)?)\b", t):
        w = m.group(2)
        if w in BUKAN_VERBA or w in TEMPAT: continue
        if w.endswith("kan") or w in ("buat", "tulis", "baca", "ambil", "pakai", "kirim", "terima", "bahas", "ukur",
                                      "olah", "susun", "jual", "beli", "bayar", "cek", "uji", "tanya", "jawab", "lihat",
                                      "dengar", "sebut", "beri", "minta", "bawa", "pilih", "isi", "catat", "hitung"):
            temuan.append(("awalan di- dipisah", m.group(0), f"{m.group(1)}{w}", True))
    for m in re.finditer(r"\b[\w'-]+\b", t):
        w = m.group(0); lw = w.lower()
        if lw in BAKU and BAKU[lw].lower() != lw:
            temuan.append(("tidak baku", w, sama_kapital(w, BAKU[lw]), lw not in ("online", "offline", "dimana", "kemana", "darimana")))
        elif lw in INFORMAL:
            temuan.append(("informal", w, INFORMAL[lw], False))
    for m in re.finditer(r"\b(\w+) \1\b", t, flags=re.I):
        if m.group(1).lower() not in ("sama", "kira", "pura", "laki", "masing"):
            temuan.append(("kata ganda / kata ulang tanpa tanda hubung", m.group(0), f"{m.group(1)} (hapus dobel) atau {m.group(1)}-{m.group(1)} (kata ulang)", False))
    if re.search(r"  +", t): temuan.append(("spasi ganda", "  ", " ", True))
    for m in re.finditer(r" +([,.;:!?])", t): temuan.append(("spasi sebelum tanda baca", m.group(0), m.group(1), True))
    for m in re.finditer(r"([,;])([A-Za-z])", t): temuan.append(("tanpa spasi sesudah koma", m.group(0), m.group(1) + " " + m.group(2), True))
    for m in re.finditer(r"\b([a-z]{2,})\.([A-Z][a-z])", t):
        temuan.append(("tanpa spasi sesudah titik", m.group(0), f"{m.group(1)}. {m.group(2)}", True))
    for m in re.finditer(r"([.!?]) +([a-z])", t):
        temuan.append(("huruf kecil awal kalimat", m.group(0), m.group(1) + " " + m.group(2).upper(), False))
    return temuan


def perbaiki_baris(t):
    for jenis, asal, saran, aman in periksa_baris(t):
        if not aman: continue
        if jenis == "spasi ganda": t = re.sub(r"  +", " ", t)
        elif jenis == "tidak baku": t = re.sub(r"\b" + re.escape(asal) + r"\b", saran, t)
        else: t = t.replace(asal, saran)
    return t


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("naskah"); ap.add_argument("--laporan"); ap.add_argument("--perbaiki")
    a = ap.parse_args(); baris = baca(a.naskah)
    out = ["# Laporan cek ejaan (PUEBI)", "", f"Berkas: {a.naskah}", "", "| Baris | Jenis | Tertulis | Saran | Otomatis? |", "|---|---|---|---|---|"]
    total = 0; per_jenis = {}
    for i, t in enumerate(baris, 1):
        for jenis, asal, saran, aman in periksa_baris(t):
            total += 1; per_jenis[jenis] = per_jenis.get(jenis, 0) + 1
            out.append(f"| {i} | {jenis} | `{asal.strip() or '(spasi)'}` | `{saran}` | {'ya' if aman else 'cek manual'} |")
    out += ["", f"**Total temuan: {total}**", ""] + [f"- {k}: {v}" for k, v in sorted(per_jenis.items())]
    out += ["", "_Alat bantu berbasis aturan; baca ulang hasil sebelum dikirim._"]
    teks = "\n".join(out)
    if a.laporan: open(a.laporan, "w", encoding="utf-8").write(teks)
    else: print(teks)
    if a.perbaiki:
        if a.naskah.lower().endswith(".docx") and a.perbaiki.lower().endswith(".docx"):
            from docx import Document
            d = Document(a.naskah)
            for p in d.paragraphs:
                baru = perbaiki_baris(p.text)
                if baru != p.text and p.runs:
                    p.runs[0].text = baru
                    for r in p.runs[1:]: r.text = ""
            d.save(a.perbaiki)
        else:
            open(a.perbaiki, "w", encoding="utf-8").write("\n".join(perbaiki_baris(t) for t in baris))
    print(f"OK: {total} temuan", file=sys.stderr)


if __name__ == "__main__":
    main()
