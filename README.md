# E-Book: HTML Fundamental Untuk Pemula (PERMATA)

Repositori materi ajar **HTML Fundamental Untuk Pemula** untuk keluarga besar **PERMATA (Persatuan Mahasiswa Teknik Informatika)**, dirancang selaras dengan standar tata letak dan pedagogis e-book PHP PERMATA: berformat A5 dua-lintasan (107 halaman), alur materi terstruktur untuk pemula non-IT dari praktik pertama hingga proyek portofolio, definisi konsep berupa alinea berpola tutur variatif tanpa cetak tebal, blok kode bersih tanpa *card* dengan *syntax highlighting* terang, diagram minimalis, ilustrasi autentik, serta tangkapan layar browser Chrome tema terang klasik.

## Struktur Direktori

- `BUKU AJAR HTML PERMATA.pdf` — E-book final berformat A5 (107 halaman) dengan judul `BAB` dan judul bab seragam (`15.5pt`), catatan kaki halaman bolak-balik (*mirrored footer*), Daftar Isi bertitik tersinkronisasi 100%, Bab 1–15 (alur praktik-awal & pendalaman Mentor/Engineer), Kata Penutup, Lampiran A/B/C, serta Glosarium A–Z & Indeks Topik Cepat.
- `ANALISIS_EBOOK.md` — Ringkasan lengkap audit format naskah awal serta hasil tinjauan pedagogis **Mentor Pemula Non-IT** dan teknis **Senior Software Engineer** beserta seluruh perbaikannya.
- `src/` — Kode sumber HTML/CSS dan modul konten (`style.css`, `helpers.py`, `content_part1.py`, `content_part2.py`, `content_part3.py`).
- `assets/original/` — Aset sampul, badge tumpukan halaman, ilustrasi asli tiga pilar web, foto Tim Berners-Lee, 5 tangkapan layar instalasi VS Code berpanah merah, panel VS Code, panduan embed YouTube, dan diagram pengiriman POST.
- `assets/screenshots/` — 33 tangkapan layar autentik hasil render HTML5 (Bab 1, 4–15, termasuk demo *Block vs Inline*, *Nested List*, jadwal `colspan`/`rowspan`, ARIA, Chrome DevTools, hasil lolos W3C Validator, serta keempat halaman proyek portofolio Bab 15) dalam bingkai Google Chrome Windows terang minimalis.
- `scripts/` — Skrip otomatisasi `generate_screenshots.py` dan `build_book.py` (kompilasi PDF A5 dua-lintasan via Headless Chrome).

## Cara Membangun Ulang PDF

Prasyarat: Python 3 + Pillow, `pdftotext` (`poppler-utils`), dan Google Chrome.

```bash
rtk python3 scripts/generate_screenshots.py
rtk python3 scripts/build_book.py
```
