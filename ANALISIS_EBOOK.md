# Analisis & Revisi E-Book HTML Fundamental Untuk Pemula

Dokumen ini merangkum hasil audit dua tahap terhadap [`result/BUKU AJAR HTML PERMATA.pdf`](result/BUKU%20AJAR%20HTML%20PERMATA.pdf) (serta berkas suntingan [`result/BUKU AJAR HTML PERMATA.docx`](result/BUKU%20AJAR%20HTML%20PERMATA.docx)): (1) pembersihan naskah awal & penyeragaman standar tipografi PERMATA, serta (2) audit mendalam dari sudut pandang **Mentor Pemula Non-IT** dan **Senior Software Engineer** terhadap urutan Daftar Isi, gaya bahasa, serta kecukupan kedalaman materi.

---

## 1. Temuan Masalah Naskah Awal (Format & Akurasi)

1. **Kebocoran Sintaks Markdown Mentah & Kode/Angka Hilang:**
   - Bab 15 (`15.1`–`15.7`) awalnya mencetak sintaks Markdown mentah ke PDF (`` ```html ``, `####`, `* `), sementara banyak angka, tahun browser, panjang karakter meta, serta penutup tag terpotong pada ekspor awal.
2. **Placeholder, Gambar Rusak, & Screenshot Taskbar:**
   - Bab 13.3 sempat menampilkan ikon gambar rusak, Bab 15.3–15.6 mencetak nama file placeholder mentah, dan beberapa screenshot lama menangkap taskbar Windows penuh sehingga tulisan halaman web tampak terlalu kecil.
3. **Tipografi Bab, Definisi Kaku, & Blok Kode:**
   - Ukuran badge `BAB X` tidak seragam dengan judul bab, definisi masih berpola seragam, blok kode belum berwarna terang tanpa *card*, serta belum tersedia Lampiran A–C, Glosarium A–Z, dan Indeks Topik Cepat.

---

## 2. Audit Mentor Pemula Non-IT & Senior Software Engineer

### A. Penataan Ulang Alur Daftar Isi (*Instructional Sequencing*)
1. **Bab 1: Dari Sekadar Teori ke Kemenangan Pertama (`pertamaku.html`):**
   - **Temuan:** Pembaca non-IT sebelumnya menunggu hingga Bab 4 baru melihat kode pertamanya dan langsung dihadapkan istilah teknis (`Markup`, `Tag`, `Browser`, `Server`, `Render`, `Ekstensi`) tanpa pengantar kamus sederhana.
   - **Perbaikan:** Bab 1 kini dilengkapi **1.2 Kamus Istilah Dasar Web untuk Pemula Non-IT**, analogi *Hypertext* & *Markup* serta arsitektur **Client-Server**, dan **1.5 Praktik Cepat** membuat `pertamaku.html` plus peringatan jebakan Windows ekstensi ganda tersembunyi (`.html.txt`) lengkap tangkapan layar Chrome `ss_01_pertamaku.png`.
2. **Tukar Posisi Bab 2 & Bab 3 (Praktik Setup Dulu Baru Sejarah):**
   - **Temuan:** Sebelumnya **Sejarah Web & Browser War** berada di Bab 2 (bahkan sempat menyinggung `@keyframes` dan XHTML) sebelum pembaca memasang VS Code di Bab 3. Bagi pemula tanpa latar belakang IT, membahas politik peramban 1995 dan XHTML sebelum menulis HTML justru memicu kebingungan.
   - **Perbaikan:** **BAB 2** kini membahas **Setup Ruang Kerja Modern (VS Code, `Add to PATH`, `127.0.0.1:5500` Live Server, & Emmet)**, sedangkan **BAB 3** ditempatkan setelah pembaca siap menyentuh HTML membahas **Sejarah Web, Browser War, Evolusi HTML5 Living Standard, & Uji Dukungan Fitur (`caniuse.com`)**.

### B. Pendalaman Teknis & Kejelasan Penjelasan (Bab 4–15)
1. **Bab 4 & 5 (`DOCTYPE`, DOM, `UTF-8`, `viewport`, Open Graph):**
   - Memperjelas **Quirks Mode vs Standards Mode** pada `<!DOCTYPE html>`, koreksi teknis bahwa `UTF-8` adalah **pengodean karakter (*encoding*)**—bukan "enkripsi"—membedah arti `width=device-width, initial-scale=1.0` pada `viewport`, serta mengenalkan **Open Graph (`og:title`, `og:description`)** untuk pratinjau tautan WhatsApp/media sosial.
2. **Bab 6 & 7 (Teks Semantik, Block vs Inline, Nested List & `<dl>`):**
   - Melengkapi `<hr>`, `<mark>`, dan `<blockquote>`, menyajikan bukti kode + screenshot visual `Block` (`<div>`/`<p>`) vs `Inline` (`<span>`) pada `ss_06_04_block_inline.png`, menambahkan pembahasan wajib **Nested List** (aturan menempatkan sub-list di dalam `<li>`) plus **Description List (`<dl>`, `<dt>`, `<dd>`)** dengan `ss_07_nested_list.png`, serta praktik kode HTML Entities (`&nbsp;`, `&lt;`, `&copy;`).
3. **Bab 8 & 9 (`../` Relative Path, `<figure>`, Gambar Modern):**
   - Mengurai kebingungan klasik `href`/`src` antarfoder lewat peta direktori serta contoh masuk folder (`images/logo.png`) dan naik folder (`../index.html`), aturan praktis kapan memakai `<a>` vs `<button>`, `rel="noopener noreferrer"` pada `target="_blank"`, serta `<figure>`/`<figcaption>`, dimensi `width`/`height` pencegah lonjakan tata letak (*Layout Shift*), `loading="lazy"`, tabel perbandingan **JPG vs PNG vs WebP vs SVG**, dan `title` aksesibel pada `<iframe>`.
4. **Bab 10 & 11 (Formulir `<label for>`, `name` vs `id` vs `value`, & `rowspan`):**
   - Menekankan ikatan wajib `<label for="...">` dan `id` input, alasan `radio` dalam satu kelompok harus berbagi `name` yang sama namun `value` berbeda dibanding `checkbox`, rujukan atribut validasi HTML5, serta `<caption>`, `scope="col"`, dan demonstrasi kode + screenshot **`rowspan`/`colspan`** (`ss_11_04_jadwal_span.png`) yang menunjukkan mengapa baris di bawah `rowspan` harus mengurangi jumlah `<td>`.
5. **Bab 12, 13, 14, & 15 (`<article>` vs `<section>`, WCAG POUR, DevTools Box Model, W3C Validator):**
   - Memberikan pembedaan tajam `<article>` vs `<section>`, memperkenalkan `<time>` dan `<details>/<summary>`, melengkapi keempat pilar resmi **WCAG POUR** (*Perceivable, Operable, Understandable, Robust*), menjelaskan `aria-hidden="true"` bersama `aria-label`, memperluas Bab 14 dengan **Box Model**, simulasi layar ponsel (**Toggle Device Toolbar**), contoh kode bug *before/after*, dan hasil lolos **W3C Validator** (`ss_14_03_w3c_validator.png`), lalu menyinkronkan proyek portofolio murni HTML5 pada Bab 15 hingga **Lampiran A–C**, **Glosarium A–Z**, dan **Indeks Topik Cepat**.

---

## 3. Ringkasan Standar Visual & Hasil Bangun Ulang

- **Definisi Alinea Bervariasi Tanpa Cetak Tebal:** Seluruh definisi (`def_alinea`) ditulis sebagai kalimat naratif hangat tanpa tag `<b>`/`<strong>` dan tanpa pola pembuka kaku `"[Istilah] adalah ..."`.
- **Blok Kode Bersih & *Syntax Highlighting*:** Menggunakan `.code-block` tanpa kartu/*border-left* dengan palet warna terang yang seragam.
- **Aset Visual Autentik, Ilustrasi Analogi AI, & 33 Screenshot Chrome Minimalis:** Gabungan aset asli dokumen (`assets/original/`), ilustrasi analogi bersih (`ai_html_client_server.jpg` untuk alur Client–Server Request/Response serta `ai_html_dom_pohon.jpg` untuk silsilah DOM HTML), dan **33 tangkapan layar Chrome bertema terang klasik** (`assets/screenshots/`) serta diagram `.diagram-card` minimalis.
- **Glosarium A–Z Berhuruf Besar & Keluaran Dual Format (`result/`):** Glosarium dikelompokkan dengan huruf besar `A–W` agar mudah dipindai, dikompilasi ke `result/BUKU AJAR HTML PERMATA.pdf` berstandar A5 (`420 x 594.96 pts`) tersinkronisasi 100% bersama `result/BUKU AJAR HTML PERMATA.docx` yang siap disunting langsung di Microsoft Word.
