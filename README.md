# E-Book: HTML Fundamental Untuk Pemula (PERMATA)

Repositori materi ajar **HTML Fundamental Untuk Pemula** untuk keluarga besar **PERMATA (Persatuan Mahasiswa Teknik Informatika)**, dirancang selaras dengan standar tata letak dan pedagogis e-book PHP PERMATA: berformat A5 dua-lintasan (107 halaman), alur materi terstruktur untuk pemula non-IT dari praktik pertama hingga proyek portofolio, definisi konsep berupa alinea berpola tutur variatif tanpa cetak tebal, blok kode bersih tanpa *card* dengan *syntax highlighting* terang, diagram minimalis, ilustrasi autentik, serta tangkapan layar browser Chrome tema terang klasik.

## Struktur Direktori

- `result/BUKU AJAR HTML PERMATA.pdf` & `result/BUKU AJAR HTML PERMATA.docx` — E-book final berformat A5 dan berkas Word siap sunting (*editable DOCX*) dengan judul `BAB` dan judul bab seragam (`15.5pt`), catatan kaki halaman bolak-balik (*mirrored footer*), Daftar Isi bertitik tersinkronisasi 100%, Bab 1–15 (alur praktik-awal & pendalaman Mentor/Engineer), Kata Penutup, Lampiran A/B/C, serta Glosarium A–Z berhuruf indeks besar & Indeks Topik Cepat.
- `ANALISIS_EBOOK.md` — Ringkasan lengkap audit format naskah awal serta hasil tinjauan pedagogis **Mentor Pemula Non-IT** dan teknis **Senior Software Engineer** beserta seluruh perbaikannya.
- `src/` — Kode sumber HTML/CSS dan modul konten (`style.css`, `helpers.py`, `content_part1.py`, `content_part2.py`, `content_part3.py`).
- `assets/original/` — Aset sampul, badge tumpukan halaman, ilustrasi asli tiga pilar web, foto Tim Berners-Lee, 5 tangkapan layar instalasi VS Code berpanah merah, panel VS Code, panduan embed YouTube, dan diagram pengiriman POST.
- `assets/screenshots/` — 33 tangkapan layar autentik hasil render HTML5 (Bab 1, 4–15, termasuk demo *Block vs Inline*, *Nested List*, jadwal `colspan`/`rowspan`, ARIA, Chrome DevTools, hasil lolos W3C Validator, serta keempat halaman proyek portofolio Bab 15) dalam bingkai Google Chrome Windows terang minimalis.
- `assets/illustrations/` — Ilustrasi analogi bersih untuk pemula non-IT (`ai_html_client_server.jpg`, `ai_html_dom_pohon.jpg`).
- `scripts/` — Skrip otomatisasi `generate_screenshots.py`, `build_book.py` (kompilasi PDF A5 dua-lintasan ke `result/`), dan `export_docx.py` (ekspor Word `.docx` ke `result/`).

## Cara Membangun Ulang PDF

Prasyarat: Python 3 + Pillow, `pdftotext` (`poppler-utils`), dan Google Chrome.

```bash
rtk python3 scripts/generate_screenshots.py
rtk python3 scripts/build_book.py
rtk python3 scripts/export_docx.py --html src/book.html --out "result/BUKU AJAR HTML PERMATA.docx" --footer "HTML FUNDAMENTAL UNTUK PEMULA"
```
