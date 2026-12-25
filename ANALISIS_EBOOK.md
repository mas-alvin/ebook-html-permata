# Analisis & Revisi E-Book HTML Fundamental Untuk Pemula

Dokumen ini merangkum hasil audit menyeluruh terhadap berkas awal [`BUKU AJAR HTML PERMATA.pdf`](BUKU%20AJAR%20HTML%20PERMATA.pdf) (128 halaman ekspor LibreOffice Writer) serta perancangannya ulang mengikuti standar kualitas yang sama dengan seri PERMATA (`BUKU AJAR PHP PERMATA.pdf`).

---

## 1. Temuan Masalah pada Berkas Awal

### A. Sisa Sintaks Markdown, Angka Hilang, & Kesalahan Ketik
1. **Kebocoran Sintaks Markdown Mentah:**
   - Bab 15 (`15.1`–`15.7`) mencetak langsung teks Markdown mentah ke PDF: heading `#### 15.6`, blok pagar kode ```` ```html ```` dan ```` ``` ````, peluru `* `, *italics* `*Project-Based Learning*`, serta puluhan tanda backtick `` ` `` di Bab 10, Bab 11, dan Bab 15.
2. **Angka, Tahun, dan Kode Terpotong/Hilang saat Ekspor Awal:**
   - Kata Pengantar: `"selama lebih dari tahun mengajar di kelas"` (tahun hilang).
   - Bab 2.2 & 2.5: `"hingga lebih dari."` (`80%`), `"Internet Explorer (IE)."` (`1995`), `"Windows dan Windows."` (`95` & `98`), `"IE versi (IE6)"` (`6`), tahun lahir Firefox (`2004`) dan Chrome (`2008`), serta `animation: berkedip 1s infinite al;` (`alternate`).
   - Bab 4.2, 4.3, 4.4, 4.7: DOCTYPE HTML 4.01 terpotong, `"hanya karakter"` (`15`), `"UTF-"` (`UTF-8`), `"dibagi menjadi peran"` (`3`), `"Document Obeject Model"` (`Object`), nomor daftar kacau (`1./2.` dan `4.`/`7.`/`11.`).
   - Bab 5.1 & 5.2: panjang karakter `50–60` / `150–160` kosong, caption `tag <tittle>`, kode tag terpotong kutip pintar (`”`).
   - Bab 6.3 & 13.3: kode HTML terpotong di tengah baris (`<strong>wajib</strong>` dan `<button aria-label="...">X</b`).
   - Bab 7.3: judul bab menjanjikan *Karakter Khusus*, namun belum memiliki pembahasan HTML Entities (`&lt;`, `&copy;`, dll.).
   - Bab 8.1 & 8.4: `profile.html` tidak konsisten dengan `profil.html`; `"Langsung Lompat ke Kontrak"` (typo dari `Kontak`).
   - Bab 9.1 & 9.3: `"sebuat gambar"` (typo); keterangan gambar audio (`9.3`) masih tertulis `"pemutar video menggunakan tag <video>"`.
   - Bab 10.4 & 11.3–11.4: `<input ype="week"` (typo dari `type`); kode `11.3` belum menyertakan `<tfoot>` meski gambar dan judul membahasnya; `Colspan="2"` huruf besar; komentar `12.1` dan beberapa tag `12.4` tidak ditutup; judul `13.4` salah tertulis **`Ringkasan & Latihan Bab 12`** di dalam Bab 13.

### B. Kelengkapan Gambar & Desain Visual
1. **Placeholder & Gambar Rusak:**
   - Bab 13.3 (`aria-label`) hanya menampilkan ikon gambar rusak kecil (`14x16` px).
   - Bab 15 (`15.3`–`15.6`) mencetak teks mentah `placeholder_image_26.png` s.d. `placeholder_image_29.png` tanpa gambar sama sekali.
2. **Tangkapan Layar Penuh Taskbar Windows:**
   - Banyak screenshot Bab 4–14 menangkap seluruh desktop beserta bilah tugas (*taskbar*) berisi ikon aplikasi non-materi sehingga teks hasil render HTML tampak kecil.
3. **Tata Letak & Blok Kode:**
   - Ukuran `BAB X` tidak seragam dengan judul bab, blok kode belum memiliki pewarnaan sintaks dan tata letak belum dilengkapi **Lampiran A–C**, **Glosarium A–Z**, dan **Indeks Topik Cepat**.

---

## 2. Perbaikan yang Telah Diterapkan

1. **Definisi Berpola Mentor Bervariasi Tanpa Cetak Tebal (`def_alinea`):**
   - Seluruh **68 subbab bernomor pada Bab 1–15** kini diawali alinea definisi luwes tanpa cetak tebal (`<b>`), tanpa pembuka kaku `"[Istilah] adalah ..."`, memakai ragam pola kalimat antar-bab dan antar-subbab (*jembatan prasyarat*, *skenario nyata*, *komparasi*, *alur kerja*, *pertanyaan pemantik*, dan *analogi tujuan*) dengan sapaan yang bervariasi (*kita*, *kamu*, *Anda*).
2. **Blok Kode Bersih Tanpa *Card* & Pewarnaan Sintaks:**
   - Menghapus kartu (*background* & *border*) pada `.code-block` serta menambahkan `highlight_code()` untuk mewarnai sintaks HTML, CSS, JavaScript, dan PHP secara *lossless* mengikuti palet standar terang (`#008000`, `#18147c`, `#b82020`, `#bc7800`, `#0451a5`, `#64748b`).
3. **Pelengkapan Aset Visual, Diagram Minimalis, & Bingkai Chrome Standar:**
   - Mempertahankan sampul asli, ilustrasi tiga pilar web, foto Tim Berners-Lee, 5 screenshot instalasi VS Code berpanah merah, panel VS Code, panduan embed YouTube, dan diagram alur POST.
   - Menghasilkan **28 screenshot Chrome minimalis** bersih tanpa taskbar desktop (termasuk `ss_13_03_aria_button.png`, `ss_14_01_devtools.png`, dan keempat halaman portofolio `ss_15_03`–`ss_15_06`) serta diagram HTML/CSS minimalis (`#f1f5f9`).
4. **Standarisasi PDF A5 Dua-Lintasan & Back-Matter Lengkap:**
   - Memperbaiki seluruh typo, angka/tahun hilang, `Ringkasan & Latihan` konsisten di seluruh Bab 1–15, serta menambahkan **Lampiran A**, **Lampiran B**, **Lampiran C**, **Glosarium A–Z**, dan **Indeks Topik Cepat** dengan sinkronisasi Daftar Isi 100%.
