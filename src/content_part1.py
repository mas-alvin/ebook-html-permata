"""Front matter and Chapters 1-5 for BUKU AJAR HTML PERMATA (Mentor & Software Engineer Revised)."""

from helpers import (
    callout,
    chapter_close,
    chapter_open,
    code_box,
    def_alinea,
    diag_fig,
    illus_fig,
    latihan_bab,
    orig_fig,
    ringkasan_bab,
    sec,
    ss_fig,
    table_box,
)


def build_front_matter(toc_pages: dict[str, str] | None = None) -> str:
    p = toc_pages or {}

    def pg(key: str) -> str:
        return p.get(key, "00")

    def toc_row(key: str, label: str, major: bool = False) -> str:
        cls = "toc-item toc-major" if major else "toc-item toc-sub"
        return (
            f'<li class="{cls}"><a href="#{key}">'
            f'<span class="toc-label">{label}</span>'
            f'<span class="toc-dots"></span>'
            f'<span class="toc-page">{pg(key)}</span>'
            f"</a></li>"
        )

    toc_items = "\n".join([
        toc_row("hak-cipta", "KETENTUAN HAK CIPTA", True),
        toc_row("kata-pengantar", "KATA PENGANTAR", True),
        toc_row("daftar-isi", "DAFTAR ISI", True),

        toc_row("bab-1", "BAB 1 Mengenal Dunia Web &amp; Halaman HTML Pertama", True),
        toc_row("sec-1-1", "1.1 Mengapa Web Dibangun dari HTML?"),
        toc_row("sec-1-2", "1.2 Kamus Istilah Dasar Web untuk Pemula Non-IT"),
        toc_row("sec-1-3", "1.3 Cara Kerja Web &amp; Tiga Pilar: HTML, CSS, JavaScript"),
        toc_row("sec-1-4", "1.4 Anatomi Tag HTML &amp; Cara Memberi Perintah ke Browser"),
        toc_row("sec-1-5", "1.5 Praktik Cepat: Membuat Halaman pertamaku.html"),
        toc_row("sec-1-6", "1.6 Kesalahan Umum Hari Pertama, Tips &amp; Best Practice"),
        toc_row("ringkasan-1", "Ringkasan Bab 1"),
        toc_row("latihan-1", "Latihan Bab 1"),

        toc_row("bab-2", "BAB 2 Setup Ruang Kerja Modern (VS Code, Live Server &amp; Emmet)", True),
        toc_row("sec-2-1", "2.1 Mengapa Memakai Code Editor daripada Notepad Biasa"),
        toc_row("sec-2-2", "2.2 Langkah Instalasi Visual Studio Code (Pahami Opsi PATH)"),
        toc_row("sec-2-3", "2.3 Memasang Extension Wajib: Live Server, Prettier &amp; Lainnya"),
        toc_row("sec-2-4", "2.4 Produktivitas Kilat dengan Shortcut Emmet"),
        toc_row("ringkasan-2", "Ringkasan Bab 2"),
        toc_row("latihan-2", "Latihan Bab 2"),

        toc_row("bab-3", "BAB 3 Sejarah Web, Browser War &amp; Evolusi Standar HTML5", True),
        toc_row("sec-3-1", "3.1 Kelahiran World Wide Web di CERN (Tim Berners-Lee)"),
        toc_row("sec-3-2", "3.2 Perang Browser Pertama dan Kedua (Browser War)"),
        toc_row("sec-3-3", "3.3 Konflik Standarisasi (W3C vs WHATWG)"),
        toc_row("sec-3-4", "3.4 Era HTML5 Living Standard &amp; Perbandingan Kode"),
        toc_row("sec-3-5", "3.5 Kesalahan Umum &amp; Menguji Dukungan Fitur via Can I Use"),
        toc_row("ringkasan-3", "Ringkasan Bab 3"),
        toc_row("latihan-3", "Latihan Bab 3"),

        toc_row("bab-4", "BAB 4 Anatomi Dokumen HTML (Tag, Atribut, Elemen &amp; DOM)", True),
        toc_row("sec-4-1", "4.1 Mengenal Tag, Atribut, dan Elemen Secara Utuh"),
        toc_row("sec-4-2", "4.2 Membedah Deklarasi &lt;!DOCTYPE html&gt;"),
        toc_row("sec-4-3", "4.3 Tiga Serangkai: Tag &lt;html&gt;, &lt;head&gt;, dan &lt;body&gt;"),
        toc_row("sec-4-4", "4.4 Konsep DOM (Document Object Model)"),
        toc_row("sec-4-5", "4.5 Kesalahan Umum &amp; Best Practice Penulisan Kode"),
        toc_row("ringkasan-4", "Ringkasan Bab 4"),
        toc_row("latihan-4", "Latihan, Challenge &amp; Mini Project Bab 4"),

        toc_row("bab-5", "BAB 5 Menguasai &lt;head&gt;: Judul, Encoding, Viewport &amp; Metadata SEO", True),
        toc_row("sec-5-1", "5.1 Identitas Tab &amp; Pencarian Google lewat Tag &lt;title&gt;"),
        toc_row("sec-5-2", "5.2 Pengodean Karakter UTF-8 &amp; Meta Description untuk SEO"),
        toc_row("sec-5-3", "5.3 Membuat Tampilan Ramah Ponsel dengan Viewport Meta"),
        toc_row("sec-5-4", "5.4 Memasang Favicon &amp; Pengenalan Meta Open Graph"),
        toc_row("ringkasan-5", "Ringkasan Bab 5"),
        toc_row("latihan-5", "Latihan Bab 5"),

        toc_row("bab-6", "BAB 6 Format Teks Semantik &amp; Perilaku Block vs Inline", True),
        toc_row("sec-6-1", "6.1 Hierarki Judul dengan Heading &lt;h1&gt; - &lt;h6&gt;"),
        toc_row("sec-6-2", "6.2 Paragraf &lt;p&gt;, Garis Pemisah &lt;hr&gt;, &amp; Baris Baru &lt;br&gt;"),
        toc_row("sec-6-3", "6.3 Tag Penekanan Semantik: &lt;strong&gt;, &lt;em&gt;, &lt;mark&gt;, &lt;code&gt;, &lt;pre&gt;"),
        toc_row("sec-6-4", "6.4 Aturan Perilaku Elemen Block vs Inline (&lt;div&gt; vs &lt;span&gt;)"),
        toc_row("ringkasan-6", "Ringkasan Bab 6"),
        toc_row("latihan-6", "Latihan Bab 6"),

        toc_row("bab-7", "BAB 7 Mengelola Daftar (List), Nested List &amp; Karakter Khusus", True),
        toc_row("sec-7-1", "7.1 Daftar Tak Berurutan (&lt;ul&gt;) dan Berurutan (&lt;ol&gt;)"),
        toc_row("sec-7-2", "7.2 Daftar Bersarang (Nested List) &amp; Daftar Istilah (&lt;dl&gt;)"),
        toc_row("sec-7-3", "7.3 Karakter Khusus dan Simbol Aman (HTML Entities)"),
        toc_row("ringkasan-7", "Ringkasan Bab 7"),
        toc_row("latihan-7", "Latihan &amp; Mini Project Bab 7"),

        toc_row("bab-8", "BAB 8 Navigasi Hyperlink, Jalur Folder (Path), &amp; Button", True),
        toc_row("sec-8-1", "8.1 Menghubungkan Halaman lewat Tag Anchor (&lt;a&gt;)"),
        toc_row("sec-8-2", "8.2 Atribut href, target=&quot;_blank&quot;, rel, dan download"),
        toc_row("sec-8-3", "8.3 Memahami Peta Jalur Folder: Absolute vs Relative Path (../)"),
        toc_row("sec-8-4", "8.4 Navigasi Lompat Satu Halaman dengan ID Anchor"),
        toc_row("sec-8-5", "8.5 Tag &lt;button&gt;, Variasi type, &amp; Atribut Identitasnya"),
        toc_row("ringkasan-8", "Ringkasan Bab 8"),
        toc_row("latihan-8", "Latihan &amp; Challenge Bab 8"),

        toc_row("bab-9", "BAB 9 Multimedia Web: Gambar, Figure, Audio, Video &amp; Iframe", True),
        toc_row("sec-9-1", "9.1 Tag &lt;img&gt;, Atribut Wajib src/alt, &amp; &lt;figure&gt;"),
        toc_row("sec-9-2", "9.2 Memilih Format Gambar Modern (JPG, PNG, WebP, SVG)"),
        toc_row("sec-9-3", "9.3 Menyematkan Pemutar Suara &lt;audio&gt; dan Video &lt;video&gt;"),
        toc_row("sec-9-4", "9.4 Menyematkan Konten Eksternal Menggunakan &lt;iframe&gt;"),
        toc_row("ringkasan-9", "Ringkasan Bab 9"),
        toc_row("latihan-9", "Latihan &amp; Challenge Bab 9"),

        toc_row("bab-10", "BAB 10 Formulir Interaktif HTML5 &amp; Validasi Bawaan", True),
        toc_row("sec-10-1", "10.1 Mekanisme Form Kirim Data (&lt;form&gt;, action, GET vs POST)"),
        toc_row("sec-10-2", "10.2 Hubungan &lt;label&gt; dan Input Modern HTML5"),
        toc_row("sec-10-3", "10.3 Pilihan Dropdown &lt;select&gt; dan Area Tulis &lt;textarea&gt;"),
        toc_row("sec-10-4", "10.4 Panduan Lengkap Jenis Atribut type pada Input"),
        toc_row("sec-10-5", "10.5 Validasi Sederhana Tanpa JavaScript &amp; Atribut name vs id"),
        toc_row("ringkasan-10", "Ringkasan Bab 10"),
        toc_row("latihan-10", "Latihan &amp; Challenge Bab 10"),

        toc_row("bab-11", "BAB 11 Menyusun Data Terstruktur dengan Tabel HTML", True),
        toc_row("sec-11-1", "11.1 Mengenal Fungsi Tabel &amp; Komponen &lt;table&gt;, &lt;tr&gt;, &lt;th&gt;, &lt;td&gt;"),
        toc_row("sec-11-2", "11.2 Merapikan Tabel dengan &lt;caption&gt;, &lt;thead&gt;, &lt;tbody&gt;, &lt;tfoot&gt;"),
        toc_row("sec-11-3", "11.3 Menggabungkan Sel dengan colspan dan rowspan Secara Tepat"),
        toc_row("ringkasan-11", "Ringkasan Bab 11"),
        toc_row("latihan-11", "Latihan &amp; Challenge Bab 11"),

        toc_row("bab-12", "BAB 12 Arsitektur Modern: Semantic HTML5 vs Div-Soup", True),
        toc_row("sec-12-1", "12.1 Mengapa Kita Harus Menghindari Penyakit &quot;Div-Soup&quot;?"),
        toc_row("sec-12-2", "12.2 Mengenal Elemen Semantik Layout (&lt;article&gt; vs &lt;section&gt;)"),
        toc_row("sec-12-3", "12.3 Elemen Pendukung: &lt;time&gt;, &lt;details&gt;, serta Pembungkus Netral"),
        toc_row("sec-12-4", "12.4 Contoh Kode Tata Letak Lengkap Berstandar Industri"),
        toc_row("ringkasan-12", "Ringkasan Bab 12"),
        toc_row("latihan-12", "Latihan &amp; Challenge Bab 12"),

        toc_row("bab-13", "BAB 13 SEO Teknikal &amp; Aksesibilitas Web Standar WCAG", True),
        toc_row("sec-13-1", "13.1 Cara Struktur Semantik Membantu SEO Google"),
        toc_row("sec-13-2", "13.2 Empat Pilar Aksesibilitas WCAG (Prinsip POUR)"),
        toc_row("sec-13-3", "13.3 Menggunakan Atribut ARIA (aria-label &amp; aria-hidden)"),
        toc_row("ringkasan-13", "Ringkasan Bab 13"),
        toc_row("latihan-13", "Latihan &amp; Challenge Bab 13"),

        toc_row("bab-14", "BAB 14 Detektif Kode: Chrome DevTools, Debugging &amp; Validasi W3C", True),
        toc_row("sec-14-1", "14.1 Mengintip DOM, Box Model, &amp; Layar HP via Chrome DevTools"),
        toc_row("sec-14-2", "14.2 Melacak &amp; Memperbaiki Bug Penulisan Tag HTML"),
        toc_row("sec-14-3", "14.3 Memeriksa Standar Kode di W3C Markup Validation Service"),
        toc_row("ringkasan-14", "Ringkasan Bab 14"),
        toc_row("latihan-14", "Latihan &amp; Challenge Bab 14"),

        toc_row("bab-15", "BAB 15 Proyek Akhir: Website Portofolio Sekolah Multi-Halaman", True),
        toc_row("sec-15-1", "15.1 Analisis Kebutuhan Konten &amp; Desain Layout"),
        toc_row("sec-15-2", "15.2 Menyusun Struktur Folder Proyek Standar Industri"),
        toc_row("sec-15-3", "15.3 Membuat Halaman Utama (index.html)"),
        toc_row("sec-15-4", "15.4 Membuat Halaman Profil dan Prestasi (profil.html)"),
        toc_row("sec-15-5", "15.5 Pembuatan Halaman Galeri (galeri.html)"),
        toc_row("sec-15-6", "15.6 Pembuatan Halaman Kontak (kontak.html)"),
        toc_row("sec-15-7", "15.7 Pengujian Navigasi Akhir &amp; Validasi W3C"),
        toc_row("ringkasan-15", "Ringkasan Bab 15"),
        toc_row("latihan-15", "Latihan &amp; Challenge Proyek Akhir"),

        toc_row("penutup", "KATA PENUTUP PENULIS", True),
        toc_row("lampiran-a", "LAMPIRAN A: REFERENSI CEPAT TAG &amp; ATRIBUT HTML5", True),
        toc_row("lampiran-b", "LAMPIRAN B: PEMECAHAN MASALAH &amp; ERROR UMUM HTML", True),
        toc_row("lampiran-c", "LAMPIRAN C: SHORTCUT VS CODE, EMMET &amp; REFERENSI RESMI", True),
        toc_row("glosarium", "GLOSARIUM A&ndash;Z &amp; INDEKS TOPIK CEPAT", True),
    ])

    return f"""
<!-- PAGE 1: COVER -->
<div class="cover-page">
  <img src="../assets/original/cover_html.png" alt="Sampul HTML Fundamental Untuk Pemula">
</div>

<!-- PAGE 2: INNER TITLE -->
<div class="title-page">
  <div>
    <div class="book-title">HTML FUNDAMENTAL UNTUK PEMULA</div>
    <div class="book-subtitle">Panduan Langkah Demi Langkah Menguasai Fondasi Web Modern</div>
  </div>
  <div class="edition-block">
    <div>EDISI TERBARU 2026</div>
    <div>Disusun oleh: Alfiansyah, Rika</div>
  </div>
  <div class="credits-block">
    <div>Penulis: Alfiansyah, Rika</div>
    <div>Penyunting: Putri Nor Laylatul Fitriah</div>
    <div>Desainer Sampul: Muhyiddin Abdulqodir</div>
    <div>Penata Letak: Shely Imanda Ledisma</div>
  </div>
</div>

<!-- PAGE 3: COPYRIGHT -->
<div class="copyright-page page-break" id="hak-cipta">
  <h1 class="section-heading-center">KETENTUAN HAK CIPTA</h1>
  <p>Sanksi Pelanggaran Undang-Undang Republik Indonesia Nomor 28 Tahun 2014 tentang Hak Cipta Pasal 113:</p>
  <ol>
    <li>Setiap Orang yang dengan tanpa hak melakukan pelanggaran hak ekonomi sebagaimana dimaksud dalam Pasal 9 ayat (1) huruf i untuk Penggunaan Secara Komersial dipidana dengan pidana penjara paling lama 1 (satu) tahun dan/atau pidana denda paling banyak Rp100.000.000 (seratus juta rupiah).</li>
    <li>Setiap Orang yang dengan tanpa hak dan/atau tanpa izin Pencipta atau pemegang Hak Cipta melakukan pelanggaran hak ekonomi Pencipta sebagaimana dimaksud dalam Pasal 9 ayat (1) huruf c, huruf d, huruf f, dan/atau huruf h untuk Penggunaan Secara Komersial dipidana dengan pidana penjara paling lama 3 (tiga) tahun dan/atau pidana denda paling banyak Rp500.000.000 (lima ratus juta rupiah).</li>
    <li>Setiap Orang yang dengan tanpa hak dan/atau tanpa izin Pencipta atau pemegang Hak Cipta melakukan pelanggaran hak ekonomi Pencipta sebagaimana dimaksud dalam Pasal 9 ayat (1) huruf a, huruf b, huruf e, dan/atau huruf g untuk Penggunaan Secara Komersial dipidana dengan pidana penjara paling lama 4 (empat) tahun dan/atau pidana denda paling banyak Rp1.000.000.000 (satu miliar rupiah).</li>
  </ol>
</div>

<!-- PAGE 4-5: PREFACE -->
<div class="preface-page page-break" id="kata-pengantar">
  <h1 class="section-heading-center">KATA PENGANTAR</h1>
  <p>Selamat datang di dunia pengembangan web! Buku <b>HTML Fundamental untuk Pemula</b> ini lahir dari sebuah keresahan sederhana yang sering penulis temui selama lebih dari 5 tahun mengajar di kelas: banyak pemula yang belum pernah menyentuh dunia IT merasa langsung terintimidasi oleh istilah asing dan baris kode yang tampak rumit di awal. Mereka sering mengira <i>coding</i> hanya milik orang jenius matematika—padahal dengan urutan belajar yang runtut dan bahasa yang membumi, belajar membangun halaman web terasa logis, menyenangkan, bahkan bikin ketagihan.</p>
  <p>Buku ini bukan buku teori akademis yang kaku, melainkan peta jalan (<i>roadmap</i>) taktis yang dirancang khusus untuk mahasiswa baru, siswa SMK RPL, maupun siapa saja yang berangkat dari nol mutlak tanpa latar belakang IT. Setiap bab disusun mengikuti prinsip <i>"Dopamine Hit"</i>: penjelasan konsep selalu langsung diikuti pembedahan kode langkah demi langkah dan hasil visual yang bisa kamu lihat sendiri di layar browser.</p>
  <p>Susunan materi buku ini telah ditata ulang mengikuti alur belajar insinyur perangkat lunak: mulai dari langsung membuka halaman web pertama di Bab 1, menyiapkan editor VS Code dan Live Server di Bab 2, memahami sejarah standar web di Bab 3, membedah anatomi tag hingga formulir dan tabel pada Bab 4–11, mendalami semantik modern, SEO, aksesibilitas WCAG, dan Chrome DevTools di Bab 12–14, sampai merakit website portofolio utuh di Bab 15.</p>
  <p>Terima kasih kepada keluarga besar <b>PERMATA (Persatuan Mahasiswa Teknik Informatika)</b> serta semua pihak yang mendukung hadirnya buku ini. Tarik napas dalam-dalam, santai, dan mari kita mulai perjalananmu menjadi kreator web yang andal.</p>
  <div class="preface-sign">
    <div>Pamekasan, Juli 2026</div>
    <div><b>Tim Penulis</b></div>
  </div>
</div>

<!-- DAFTAR ISI -->
<div class="toc-page-section page-break" id="daftar-isi">
  <h1 class="section-heading-center">DAFTAR ISI</h1>
  <div class="toc-title-sub">Contents</div>
  <ul class="toc-list">
    {toc_items}
  </ul>
</div>
"""


def build_bab_1_to_5() -> str:
    parts = []

    # ==================== BAB 1 ====================
    parts.append(chapter_open(
        1,
        "Mengenal Dunia Web &amp; Halaman HTML Pertama",
        [
            "Halo calon pembuat web! Saat kamu membuka Google, berbelanja di toko daring, atau membaca berita dari layar HP, pernahkah terlintas pertanyaan: <i>\"Bagaimana komputer bisa menampilkan teks besar, foto, tombol, dan kotak pencarian begitu rapi di layar?\"</i>",
            "Jawabannya selalu dimulai dari satu teknologi sederhana bernama <b>HTML</b>. Di bab pertama ini kita tidak menunda keseruan terlalu lama: selain mengenal bagaimana internet dan browser bekerja dengan bahasa sehari-hari yang jauh dari istilah rumit, di akhir bab ini kamu akan langsung membuat dan membuka <b>halaman web pertamamu sendiri</b> di browser!"
        ]
    ))

    parts.append(sec("sec-1-1", "1.1 Mengapa Web Dibangun dari HTML?"))
    parts.append(def_alinea([
        "Sebelum melompat ke praktik mengetik kode, kamu perlu tahu dulu apa sebenarnya peran HTML di balik seluruh situs di internet. Singkatnya, HTML (Hypertext Markup Language) bukanlah bahasa matematika rumit untuk menghitung rumus algoritma, melainkan bahasa penanda standar yang memberi tahu browser peran setiap potongan isi halaman—mana yang harus tampil sebagai judul utama, mana paragraf cerita, dan mana tautan yang bisa diklik untuk melompat ke halaman lain.",
    ]))
    parts.append("<p>Mari kita pecah tiga kata pembentuk namanya supaya benar-benar melekat:</p>")
    parts.append("""<ul>
      <li><b>Hypertext (Teks Penghubung):</b> Teks berkemampuan khusus yang bila diklik langsung membawamu melompat ke halaman lain (disebut <i>link</i> atau <i>hyperlink</i>).</li>
      <li><b>Markup (Penanda):</b> Cara kita membungkus teks biasa memakai kurung siku <code>&lt;...&gt;</code> agar browser tahu fungsinya—ibarat memberi stabilo warna dan label pada bagian penting di buku catatan.</li>
      <li><b>Language (Bahasa):</b> Aturan penulisan seragam yang disepakati seluruh pembuat browser di dunia agar halaman web buatanmu tampil rapi di Google Chrome, Safari, Firefox, maupun ponsel mana saja.</li>
    </ul>""")
    parts.append("<p>Mengapa tidak mengetik di Microsoft Word saja? Karena file Word tidak dirancang untuk saling terhubung lewat jaringan internet antar-merek komputer dan tidak dimengerti secara universal oleh browser web.</p>")

    parts.append(sec("sec-1-2", "1.2 Kamus Istilah Dasar Web untuk Pemula Non-IT"))
    parts.append(def_alinea([
        "Bagi seseorang yang baru pertama kali menyentuh dunia IT, mendengar kata seperti <i>server</i>, <i>client</i>, atau <i>frontend</i> sering kali terdengar mengintimidasi. Supaya istilah teknis tersebut langsung terasa akrab, bayangkan saja mekanisme belanja di toko fisik sehari-hari berikut ini.",
    ]))
    parts.append(table_box(
        ["Istilah Asing", "Analogi Dunia Nyata", "Arti Sederhananya di Dunia Web"],
        [
            ["<b>Internet</b>", "Jaringan jalan raya tol antarkota", "Kabel dan sinyal global yang menghubungkan perangkatmu dengan komputer lain di seluruh dunia."],
            ["<b>Server</b>", "Gudang atau toko yang buka 24 jam", "Komputer khusus berdaya tinggi tempat berkas-berkas website disimpan agar bisa diakses siapa saja."],
            ["<b>Client / Browser</b>", "Pembeli atau pengunjung toko", "Aplikasi di perangkatmu (Chrome, Edge, Safari, Firefox) yang meminta lalu menampilkan halaman web."],
            ["<b>URL</b>", "Alamat jalan &amp; nomor rumah toko", "Alamat unik situs yang diketik di bilah browser, misalnya <code>https://permata.ac.id</code>."],
            ["<b>Frontend</b>", "Etalase depan, rak &amp; kasir toko", "Seluruh tampilan yang langsung dilihat dan diklik oleh pengunjung (dibangun dengan HTML, CSS, JavaScript)."],
            ["<b>Backend</b>", "Dapur &amp; ruang arsip di balik meja", "Sistem di server yang tidak terlihat pengunjung, mengurus penyimpanan database, login, dan keamanan (seperti PHP)."],
        ],
        ["20%", "30%", "50%"]
    ))

    parts.append(sec("sec-1-3", "1.3 Cara Kerja Web &amp; Tiga Pilar: HTML, CSS, JavaScript"))
    parts.append(def_alinea([
        "Setiap kali kamu mengetik alamat web lalu menekan tombol Enter, terjadi percakapan tiga tahap dalam hitungan kedipan mata antara browser di laptopmu dan komputer server di internet. Browser lebih dulu mengirim permintaan (<i>request</i>), server mencari file yang diminta lalu mengirim balik jawabannya (<i>response</i>), barulah browser membaca kode HTML dari baris paling atas hingga bawah (<i>parsing</i> dan <i>rendering</i>) menjadi halaman visual yang rapi.",
    ]))
    parts.append(illus_fig("ai_html_client_server.jpg", "Ilustrasi: Analogi percakapan Request dan Response antara Browser (Client) dan Web Server (Pelayan).", max_h="54mm"))
    parts.append("<p><b>Analogi Membangun Rumah Impian:</b> Halaman web modern berdiri di atas kerja sama tiga teknologi yang tugasnya jelas terpisah:</p>")
    parts.append("""<ul>
      <li><b>1. HTML (Pondasi &amp; Dinding Beton):</b> Menentukan kerangka kasar dan letak ruang—di mana judul, paragraf, foto, atau tombol berada. Tanpa HTML, rumah tidak punya bentuk.</li>
      <li><b>2. CSS (Cat, Keramik &amp; Dekorasi Interior):</b> Memperindah bangunan lewat warna latar, jenis huruf, bayangan, serta tata letak sejajar. Tanpa CSS, rumah tetap berdiri, namun tampil polos abu-abu.</li>
      <li><b>3. JavaScript (Kelistrikan &amp; Pintu Otomatis):</b> Membuat rumah hidup dan interaktif—misalnya memunculkan notifikasi pop-up saat tombol diklik atau validasi langsung tanpa memuat ulang halaman.</li>
    </ul>""")
    parts.append(orig_fig("tiga_pilar_web.png", "Gambar: Perbandingan peran tiga pilar teknologi web dalam menyusun sebuah halaman website utuh."))

    parts.append(sec("sec-1-4", "1.4 Anatomi Tag HTML &amp; Cara Memberi Perintah ke Browser"))
    parts.append(def_alinea([
        "Agar browser memahami bagian teks mana yang harus diperbesar sebagai judul dan mana yang dibiarkan sebagai paragraf, kita menggunakan penanda bernama tag HTML yang lazim mengikuti pola pembuka–isi–penutup: <code>&lt;tag_pembuka&gt;Isi Konten&lt;/tag_penutup&gt;</code>. Tag pembuka menandai titik awal efek berlaku, teks diletakkan di tengahnya, lalu tag penutup menyisipkan garis miring maju (<code>/</code>) sebagai tanda efek berhenti.",
    ]))
    parts.append(code_box(
        "HTML: Contoh anatomi satu elemen judul utama &lt;h1&gt;",
        '<h1>Halo Permata!</h1>',
        "<code>&lt;h1&gt;</code> memerintahkan browser menjadikan teks di dalamnya judul tingkat 1; <code>Halo Permata!</code> ialah isi teksnya; <code>&lt;/h1&gt;</code> menutup perintah agar teks baris berikutnya kembali normal."
    ))
    parts.append(diag_fig(
        "ANATOMI SATU ELEMEN HTML",
        """<div class="diag-row">
          <div class="diag-box" style="flex:1"><div class="diag-box-title">Tag Pembuka</div><code>&lt;h1&gt;</code><br>Efek judul mulai</div>
          <div class="diag-arrow">+</div>
          <div class="diag-box green" style="flex:1"><div class="diag-box-title">Isi Konten</div><b>Halo Permata!</b><br>Teks di layar</div>
          <div class="diag-arrow">+</div>
          <div class="diag-box amber" style="flex:1"><div class="diag-box-title">Tag Penutup</div><code>&lt;/h1&gt;</code><br>Wajib garis miring <code>/</code></div>
        </div>""",
        "Gambar: Tiga bagian penyusun satu elemen HTML dari tag pembuka hingga tag penutup."
    ))

    parts.append(sec("sec-1-5", "1.5 Praktik Cepat: Membuat Halaman pertamaku.html"))
    parts.append(def_alinea([
        "Supaya kamu tidak sekadar membaca teori dan langsung merasakan kegembiraan melihat karyamu tampil di browser (<i>quick win</i> pertama!), halaman web sebenarnya hanyalah berkas teks biasa yang disimpan berakhiran <code>.html</code> lalu dibuka dengan Google Chrome atau Edge.",
    ]))
    parts.append("<p>Ikuti langkah super singkat berikut di komputermu (cukup memakai Notepad atau text editor apa saja dulu—di Bab 2 nanti kita beralih ke editor profesional VS Code):</p>")
    parts.append("""<ol>
      <li>Buat folder baru bernama <code>belajar-web</code> di drive <code>C:\\</code> atau folder <i>Documents</i> agar seluruh latihanmu terkumpul rapi di satu tempat.</li>
      <li><b>Penting untuk pengguna Windows:</b> Pastikan ekstensi file tampil! Di File Explorer Windows 10/11, klik menu <b>View</b> (panah 1) &rarr; <b>Show</b> (panah 2) &rarr; centang <b>File name extensions</b> (panah 3) agar Windows tidak diam-diam menyimpan berkasmu menjadi <code>pertamaku.html.txt</code>.</li>
      <li>Buka aplikasi <b>Notepad</b>, ketik kode di bawah ini persis huruf per huruf, lalu simpan di folder <code>belajar-web</code> dengan nama <code>pertamaku.html</code> (pada kotak <i>Save as type</i>, pilih <b>All Files (*.*)</b>!).</li>
      <li>Klik ganda file <code>pertamaku.html</code> tersebut, maka browser otomatis terbuka menampilkan halaman web pertamamu!</li>
    </ol>""")
    parts.append(orig_fig("ss_setup_html_01_win_ext.png", "Screenshot Windows Explorer: Klik View (1) -> arahkan ke Show (2) -> aktifkan centang File name extensions (3) supaya ekstensi .html tampak.", from_screenshots=True, max_h="52mm"))
    parts.append(code_box(
        "HTML: Kode halaman web pertamamu (pertamaku.html)",
        '<h1>Halo Dunia! Ini Web Pertamaku</h1>\n<p>Ternyata membuat halaman web itu seru dan mudah dipahami.</p>'
    ))
    parts.append(ss_fig("ss_01_pertamaku.png", "Screenshot: Halaman pertamaku.html berhasil dibuka langsung di browser sebagai pencapaian pertamamu!"))

    parts.append(sec("sec-1-6", "1.6 Kesalahan Umum Hari Pertama, Tips &amp; Best Practice"))
    parts.append(def_alinea([
        "Sebagian besar hambatan pemula non-IT pada hari pertama bukan berasal dari sulitnya logika, melainkan kekeliruan kecil penamaan berkas maupun lupa menutup tag—karena itulah membiasakan disiplin penulisan bersih sejak langkah awal akan menghemat banyak waktu di bab-bab berikutnya.",
    ]))
    parts.append(callout("danger", "4 Batu Sandungan Hari Pertama yang Paling Sering Terjadi", """<ul>
      <li><b>Ekstensi Ganda (.html.txt):</b> File dibuka di browser malah menampilkan mentahan tag kode <code>&lt;h1&gt;...</code> karena berakhiran tersembunyi <code>.txt</code>. Selalu aktifkan tampilan ekstensi file di Windows Explorer.</li>
      <li><b>Lupa Tag Penutup:</b> Menulis <code>&lt;h1&gt;Judul</code> tanpa <code>&lt;/h1&gt;</code> membuat seluruh tulisan di bawahnya ikut berubah besar.</li>
      <li><b>Garis Miring Terbalik:</b> Menulis <code>&lt;h1\\&gt;</code> alih-alih garis miring maju yang benar <code>&lt;/h1&gt;</code>.</li>
      <li><b>Penamaan Halaman Utama Keliru:</b> Saat nanti mengunggah situs ke server internet, berkas gerbang utama wajib dinamai <code>index.html</code> (bukan <code>utama.html</code> atau <code>beranda.html</code>).</li>
    </ul>"""))
    parts.append(callout("best", "Tips Belajar &amp; Kebiasaan Profesional", """<ul>
      <li><b>Ketik Manual, Jangan Copy-Paste:</b> Mengetik ulang setiap baris di awal membangun refleks jari dan kepekaan mata mendeteksi salah huruf.</li>
      <li><b>Gunakan Huruf Kecil &amp; Indentasi:</b> Biasakan menulis seluruh nama tag dengan huruf kecil (<code>&lt;h1&gt;</code>) serta menjorokkan kode bersarang memakai tombol Tab agar mudah dibaca manusia.</li>
    </ul>"""))

    parts.append(ringkasan_bab(1, [
        "<b>HTML</b> memberi struktur semantik pada halaman web melalui kerja sama dengan <b>CSS</b> (dekorasi) dan <b>JavaScript</b> (interaksi).",
        "Browser (<i>Client</i>) mengirim <i>request</i> ke <i>Server</i>, lalu menerjemahkan kode HTML dari <i>response</i> menjadi tampilan visual.",
        "Setiap file web disimpan murni berakhiran <code>.html</code> dan halaman utama situs wajib bernama <code>index.html</code>."
    ]))
    parts.append(latihan_bab(1, [
        "Jelaskan perbedaan tugas <b>Frontend</b> dan <b>Backend</b> memakai bahasamu sendiri menggunakan analogi restoran atau toko!",
        "Tunjukkan mana tag pembuka, isi konten, dan tag penutup pada baris kode <code>&lt;p&gt;Saya siap belajar web&lt;/p&gt;</code>.",
        "Mengapa file <code>pertamaku.html.txt</code> tidak dirender menjadi judul besar saat diklik ganda di Windows?"
    ], "Ubah berkas <code>pertamaku.html</code> di folder <code>belajar-web</code> agar menampilkan nama lengkapmu di dalam <code>&lt;h1&gt;</code> serta dua baris perkenalan diri memakai tag <code>&lt;p&gt;</code>, lalu buka di browser."))
    parts.append(chapter_close())

    # ==================== BAB 2 ====================
    parts.append(chapter_open(
        2,
        "Setup Ruang Kerja Modern (VS Code, Live Server &amp; Emmet)",
        [
            "Bayangkan seorang koki yang harus memotong ribuan bahan makanan hanya memakai pisau tumpul, atau menulis buku tebal dengan pulpen tanpa penghapus. Pada Bab 1 tadi kita memakai Notepad sekadar membuktikan betapa sederhananya file HTML. Mulai bab ini hingga akhir buku, kita melangkah seperti Software Engineer sungguhan!",
            "Kita akan memasang <b>Visual Studio Code (VS Code)</b> sebagai bengkel kerja utama, menyiapkan folder proyek yang rapi, memasang ekstensi pintar <b>Live Server</b> agar browser otomatis diperbarui setiap kali kamu mengetik, dan menguasai jurus pintas <b>Emmet</b> yang memproduksi kerangka HTML utuh dalam dua ketukan jari."
        ]
    ))

    parts.append(sec("sec-2-1", "2.1 Mengapa Memakai Code Editor daripada Notepad Biasa"))
    parts.append(def_alinea([
        "Berbeda dari Notepad bawaan Windows yang serba polos hitam-putih dan diam saja saat kita lupa menutup tanda kutip, pengembang web modern menggunakan <i>code editor</i> khusus seperti Visual Studio Code (VS Code)—aplikasi gratis sumber terbuka buatan Microsoft yang memberi pewarnaan sintaks otomatis, pelengkap tag instan, serta deteksi salah ketik secara langsung di Windows, macOS, maupun Linux.",
    ]))
    parts.append(table_box(
        ["Kemampuan Alat", "Notepad Polos", "Visual Studio Code (VS Code)"],
        [
            ["<b>Pewarnaan Kode</b>", "Hitam polos semua (sulit dibaca saat panjang)", "Tag, atribut, teks, dan komentar dibedakan warnanya"],
            ["<b>Tutup Tag Otomatis</b>", "Harus diketik manual satu per satu", "Ketik <code>&lt;h1&gt;</code> langsung dibantu menutup <code>&lt;/h1&gt;</code>"],
            ["<b>Periksa Salah Ketik</b>", "Tidak ada peringatan sama sekali", "Langsung menandai bagian janggal secara visual"],
            ["<b>Pratinjau &amp; Ekstensi</b>", "Harus tekan F5 manual di browser tiap edit", "Tersedia Live Server (auto-refresh) &amp; ribuan plugin gratis"],
        ],
        ["26%", "34%", "40%"]
    ))

    parts.append(sec("sec-2-2", "2.2 Langkah Instalasi Visual Studio Code (Pahami Opsi PATH)"))
    parts.append(def_alinea([
        "Untuk memasang Visual Studio Code dengan benar agar seluruh pintasan pentingnya langsung aktif di komputermu, proses instalasinya cukup melalui lima tahap wizard sederhana dari situs resmi Microsoft—termasuk mencentang dua opsi penting di Windows bernama <i>Open with Code</i> dan <i>Add to PATH</i>.",
    ]))
    parts.append("""<ol>
      <li>Kunjungi situs resmi <code>https://code.visualstudio.com/</code> lewat browser, lalu klik tombol <b>Download for Windows</b> (atau pilih versi macOS/Linux sesuai perangkatmu).</li>
      <li>Setelah unduhan berakhiran <code>.exe</code> selesai, buka folder <i>Downloads</i>, klik kanan file <code>VSCodeUserSetup</code>, lalu pilih <b>Open</b>.</li>
      <li>Pada layar persetujuan lisensi (<i>License Agreement</i>), pilih lingkaran <b>I accept the agreement</b> kemudian klik <b>Next</b>.</li>
      <li>Pada layar <b>Select Additional Tasks</b>, pastikan kamu mencentang opsi tambahan di bawah bagian <i>Other</i>—terutama <b>Add "Open with Code" action</b> (memudahkan membuka folder proyek lewat klik kanan Windows Explorer) dan <b>Add to PATH</b> (mendaftarkan perintah VS Code ke sistem komputer supaya nanti bisa dipanggil dari terminal). Klik <b>Next</b>.</li>
      <li>Terakhir klik tombol <b>Install</b> dan tunggu beberapa detik hingga pemasangan selesai, lalu klik <b>Finish</b>.</li>
    </ol>""")
    parts.append(orig_fig("ss_setup_html_02_vscode_web.png", "Screenshot Browser: Halaman resmi code.visualstudio.com/download dengan panah merah ke tombol unduh Windows x64 (1).", from_screenshots=True, max_h="56mm"))
    parts.append(orig_fig("vscode_step2_open.png", "Screenshot Windows Explorer: Mengklik kanan berkas installer di folder Downloads lalu memilih Open.", max_h="44mm"))
    parts.append(orig_fig("vscode_step3_license.png", "Screenshot Wizard VS Code: Menyetujui License Agreement lalu klik Next pada jendela instalasi.", max_h="52mm"))
    parts.append(orig_fig("vscode_step4_tasks.png", "Screenshot Wizard VS Code: Mencentang opsi Open with Code dan Add to PATH sebelum melanjutkan instalasi.", max_h="52mm"))
    parts.append(orig_fig("vscode_step5_install.png", "Screenshot Wizard VS Code: Menekan tombol Install pada tahap akhir pemasangan.", max_h="50mm"))

    parts.append(sec("sec-2-3", "2.3 Memasang Extension Wajib: Live Server, Prettier &amp; Lainnya"))
    parts.append(def_alinea([
        "Kekuatan sejati VS Code lahir dari fitur pengaya tambahan bernama <i>extension</i>—plugin mini pengubah editor sederhana menjadi bengkel super canggih. Bagi pembelajar web pemula, ekstensi paling berjasa adalah Live Server (pembuka server pratinjau lokal otomatis yang langsung menyegarkan browser setiap kali file disimpan) dan Prettier (perapi susunan indentasi kode dalam satu klik).",
    ]))
    parts.append("<p><b>Cara Membuka Folder Proyek &amp; Memasang Ekstensi:</b></p>")
    parts.append("""<ol>
      <li>Buka VS Code, klik menu <b>File &rarr; Open Folder</b> lalu pilih folder <code>belajar-web</code> buatanmu di Bab 1 (folder beserta isinya akan muncul di panel kiri <b>Explorer</b>).</li>
      <li>Klik ikon <b>Extensions</b> di bilah paling kiri (simbol empat kotak dengan satu kotak terlepas).</li>
      <li>Ketik <code>Live Server</code> di kotak pencarian, pastikan memilih karya <b>Ritwick Dey</b>, lalu klik tombol biru <b>Install</b>.</li>
      <li>Ulangi pencarian untuk memasang <b>Prettier - Code formatter</b>, <b>Auto Rename Tag</b> (mengubah tag pembuka otomatis ikut mengubah tag penutupnya), dan <b>Material Icon Theme</b> (ikon warna-warni tiap jenis file).</li>
    </ol>""")
    parts.append(orig_fig("vscode_explorer.png", "Screenshot VS Code: Panel Explorer menampilkan struktur folder dan file proyekmu.", max_h="44mm"))
    parts.append(orig_fig("ss_setup_html_03_liveserver.png", "Screenshot VS Code Extensions: Klik ikon Extensions (1), ketik Live Server (2), lalu klik Install (3).", from_screenshots=True, max_h="52mm"))
    parts.append(orig_fig("ss_setup_html_04_golive.png", "Screenshot VS Code: Klik tombol Go Live di pojok kanan bawah (panah 1) untuk membuka pratinjau langsung di browser.", from_screenshots=True, max_h="50mm"))
    parts.append(callout("tip", "Mengenal Alamat Aneh 127.0.0.1:5500 saat Klik Go Live!", "Begitu kamu mengeklik tombol <b>Go Live</b> di pojok kanan bawah VS Code, browser terbuka pada alamat <code>http://127.0.0.1:5500/index.html</code>. Jangan bingung: angka <code>127.0.0.1</code> adalah alamat rumah komputermu sendiri (sama artinya dengan <code>localhost</code>), sedangkan <code>:5500</code> adalah nomor pintu (<i>port</i>) jalur komunikasi yang dibuka sementara oleh Live Server! Setiap kamu menekan <code>Ctrl+S</code>, halaman di browser otomatis berubah seketika."))

    parts.append(sec("sec-2-4", "2.4 Produktivitas Kilat dengan Shortcut Emmet"))
    parts.append(def_alinea([
        "Pernah melihat developer mengetik satu tanda seru saja lalu seluruh kerangka halaman HTML5 langsung muncul lengkap di layar? Fitur bawaan VS Code di balik keajaiban itu disebut Emmet—mesin penerjemah singkatan ringkas menjadi susunan kode HTML utuh begitu kita menekan tombol <code>Tab</code> atau <code>Enter</code>.",
    ]))
    parts.append(table_box(
        ["Singkatan Emmet", "Tekan Tombol", "Hasil Kode yang Terbentuk Otomatis"],
        [
            ["<code>!</code>", "<code>Tab</code> / <code>Enter</code>", "Struktur lengkap dokumen HTML5 (<code>&lt;!DOCTYPE html&gt;</code> s.d. <code>&lt;/html&gt;</code>)"],
            ["<code>h1</code>", "<code>Tab</code>", "Pasangan utuh <code>&lt;h1&gt;&lt;/h1&gt;</code> dengan kursor siap mengetik di tengah"],
            ["<code>ul&gt;li*3</code>", "<code>Tab</code>", "Daftar <code>&lt;ul&gt;</code> berisi 3 elemen anak <code>&lt;li&gt;</code> sekaligus"],
            ["<code>div.container&gt;h1+p</code>", "<code>Tab</code>", "Elemen <code>&lt;div class=\"container\"&gt;</code> berisi <code>&lt;h1&gt;</code> dan <code>&lt;p&gt;</code> sejajar"],
        ],
        ["26%", "18%", "56%"]
    ))

    parts.append(ringkasan_bab(2, [
        "<b>VS Code</b> menggantikan Notepad dengan pewarnaan sintaks, penutup tag otomatis, dan ribuan ekstensi gratis.",
        "<b>Live Server</b> menjalankan server lokal di <code>127.0.0.1:5500</code> sehingga pratinjau browser otomatis segar setiap <code>Ctrl+S</code>.",
        "<b>Emmet</b> mempercepat penulisan kerangka HTML lewat singkatan cerdas seperti <code>!</code> dan <code>ul&gt;li*3</code>."
    ]))
    parts.append(latihan_bab(2, [
        "Apa fungsi praktis mencentang opsi <b>Add to PATH</b> dan <b>Open with Code</b> saat menginstal VS Code?",
        "Apa maksud alamat <code>http://127.0.0.1:5500/pertamaku.html</code> yang muncul ketika menjalankan Live Server?"
    ], "Buka folder <code>belajar-web</code> di VS Code, buat file <code>tes_emmet.html</code>, ketik <code>!</code> lalu tekan <code>Tab</code>, tambahkan daftar 3 hobi memakai singkatan <code>ul&gt;li*3</code>, lalu jalankan dengan tombol <b>Go Live</b>."))
    parts.append(chapter_close())

    # ==================== BAB 3 ====================
    parts.append(chapter_open(
        3,
        "Sejarah Web, Browser War &amp; Evolusi Standar HTML5",
        [
            "Sekarang VS Code sudah siap di komputermu dan kamu sudah pernah melihat halaman HTML berjalan di browser. Sebelum melangkah membedah anatomi dokumen web secara mendalam, mari luangkan satu bab untuk menengok sejarah singkat bagaimana World Wide Web lahir dan mengapa aturan penulisan HTML saat ini dibuat bersih.",
            "Dengan memahami kisah di balik layar ini, kamu langsung tahu alasan di balik larangan memakai tag-tag lawas yang sering masih muncul di tutorial lama—dan tahu persis di mana mengecek apakah sebuah fitur baru aman dipakai di berbagai browser."
        ]
    ))

    parts.append(sec("sec-3-1", "3.1 Kelahiran World Wide Web di CERN (Tim Berners-Lee)"))
    parts.append(def_alinea([
        "Pernahkah kamu membayangkan jaringan komputer internet sebelum tahun 1989 ketika isinya masih berupa layar teks komando yang kaku tanpa gambar maupun tautan klik? Berawal dari kesulitan ribuan ilmuwan berbeda merek komputer di laboratorium riset CERN (perbatasan Swiss–Prancis) saat hendak saling bertukar laporan riset, ilmuwan muda asal Inggris bernama Tim Berners-Lee pada Maret 1989 mencetuskan gagasan World Wide Web (WWW)—sistem dokumen beralamat URL global yang saling terhubung oleh tautan hiperteks (<i>hyperlink</i>).",
    ]))
    parts.append("<p>Dengan penemuan URL (penunjuk alamat dokumen), HTTP (aturan kirim-terima halaman), dan HTML (bahasa penanda dokumennya), dokumen apa saja dapat dibaca di komputer apa pun layaknya buku raksasa saling bertautan.</p>")
    parts.append(orig_fig("tim_berners_lee.png", "Gambar: Sir Tim Berners-Lee di laboratorium CERN saat merancang pondasi World Wide Web.", max_h="44mm"))

    parts.append(sec("sec-3-2", "3.2 Perang Browser Pertama dan Kedua (Browser War)"))
    parts.append(def_alinea([
        "Begitu web menyebar keluar dari lingkungan akademis menuju dunia bisnis, meletuslah persaingan sengit antar-raksasa perangkat lunak untuk memonopoli penjelajah internet yang disebut Browser War (Perang Browser)—ketika pembuat browser berlomba menciptakan tag sepihak (<i>proprietary tags</i>) buatan sendiri yang tidak berfungsi di browser pesaing.",
    ]))
    parts.append("<p><b>Perang Pertama (Netscape vs Internet Explorer):</b> Pada pertengahan 1990-an, Netscape Navigator mendominasi lebih dari 80% pasar, sebelum Microsoft meluncurkan Internet Explorer (IE) tahun 1995. Netscape menciptakan tag sepihak seperti <code>&lt;blink&gt;</code> (teks berkedip) dan <code>&lt;multicol&gt;</code>, sedangkan IE membalas lewat <code>&lt;marquee&gt;</code> (teks berjalan) dan <code>&lt;bgsound&gt;</code>. Akibatnya developer web frustrasi karena satu website sering rusak saat dibuka di browser pesaing. Microsoft akhirnya memenangkan perang pertama dengan memaketkan IE gratis di dalam Windows 95 dan Windows 98, lalu sisa kode Netscape dilanjutkan komunitas terbuka hingga lahirlah Mozilla Firefox.</p>")
    parts.append("<p><b>Perang Kedua (Firefox &amp; Chrome vs IE6):</b> Merasa tanpa pesaing, Microsoft menghentikan pembaruan IE versi 6 (IE6) selama bertahun-tahun sehingga penuh bug keamanan. Kekecewaan pengguna dijawab oleh kehadiran Mozilla Firefox (2004) yang lebih patuh standar serta peluncuran Google Chrome (2008) dengan kecepatan eksekusi yang sangat tinggi—membuat IE merosot hingga akhirnya dipensiunkan Microsoft di era modern.</p>")

    parts.append(sec("sec-3-3", "3.3 Konflik Standarisasi (W3C vs WHATWG)"))
    parts.append(def_alinea([
        "Trauma atas kekacauan perang browser pertama mendorong lahirnya aturan baku bersama, namun komunitas teknologi sempat terpecah dalam konflik visi antara badan standar resmi W3C dan kelompok kerja praktisi browser WHATWG. Di satu sisi, W3C menginginkan format XHTML yang sangat kaku seperti XML (satu huruf salah tutup langsung menolak menampilkan halaman dan memunculkan pesan error merah), sedangkan kubu WHATWG menuntut HTML tetap toleran terhadap kesalahan kecil pemula (<i>backward compatible</i>) serta mampu memutar video maupun audio langsung tanpa plugin tambahan seperti Flash.",
    ]))

    parts.append(sec("sec-3-4", "3.4 Era HTML5 Living Standard &amp; Perbandingan Kode"))
    parts.append(def_alinea([
        "Perdebatan itu berakhir dengan kesepakatan global mengadopsi HTML5 Living Standard di bawah pengelolaan WHATWG—artinya dokumen spesifikasi HTML tidak pernah dibekukan pada nomor versi kaku (seperti HTML 6 atau HTML 7), melainkan terus dirawat hidup mengikuti kebutuhan browser modern sambil memastikan halaman lama puluhan tahun lalu tetap bisa dibuka hari ini.",
    ]))
    parts.append("<p>Perbedaan paling nyata antara era lama dan standar HTML5 modern tampak pada <b>pemisahan tugas</b>: HTML fokus menandai struktur informasi (judul, paragraf), sedangkan warna dan animasi diserahkan kepada blok gaya CSS (<code>&lt;style&gt;</code>) yang kelak kamu pelajari lebih lanjut setelah buku HTML ini.</p>")
    parts.append(code_box(
        "HTML Era Lama (Sekitar tahun 2000 — JANGAN dipakai lagi)",
        '<!-- Hindari tag visual usang seperti marquee, blink, font, dan center! -->\n<body bgcolor="#000000" text="#FFFFFF">\n  <marquee scrollamount="5">Selamat Datang di Website Saya</marquee>\n  <p><blink>Diskon Hari Ini!</blink></p>\n  <center><font size="6" color="red"><b>TOKO JADUL</b></font></center>\n</body>'
    ))
    parts.append(code_box(
        "HTML5 Modern: Struktur Semantik Bersih &amp; Gaya Terpisah di &lt;style&gt;",
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n  <meta charset="UTF-8">\n  <title>Situs Modern Berstandar Industri</title>\n  <style>\n    /* Pengaturan warna & posisi dikelola rapi oleh CSS */\n    body { background-color: #121212; color: #ffffff; font-family: sans-serif; }\n    .judul-utama { text-align: center; color: #ff3333; font-size: 2rem; }\n  </style>\n</head>\n<body>\n  <h1 class="judul-utama">TOKO MODERN</h1>\n  <p>Diskon Spesial Hari Ini!</p>\n</body>\n</html>',
        "Pada kode modern, atribut <code>bgcolor</code> serta tag <code>&lt;marquee&gt;</code>, <code>&lt;blink&gt;</code>, dan <code>&lt;font&gt;</code> ditinggalkan karena mengacaukan tata letak dan menyulitkan pembaca layar disabilitas."
    ))

    parts.append(sec("sec-3-5", "3.5 Kesalahan Umum &amp; Menguji Dukungan Fitur via Can I Use"))
    parts.append(def_alinea([
        "Meskipun tag jadul sudah resmi ditinggalkan dan Internet Explorer telah pensiun, banyak tutorial video lama di internet masih mengajarkan kebiasaan lawas tersebut—sehingga programmer pemula perlu tahu cara membedakan mana standar usang dan di mana memverifikasi dukungan fitur baru.",
    ]))
    parts.append(callout("warn", "Hindari Jebakan Masa Lalu &amp; Gunakan caniuse.com", """<ul>
      <li>Jangan memakai lagi tag usang (<i>deprecated</i>) seperti <code>&lt;center&gt;</code>, <code>&lt;font&gt;</code>, <code>&lt;marquee&gt;</code>, atau <code>&lt;strike&gt;</code>.</li>
      <li>Selalu uji halaman di minimal dua browser modern berbeda (misalnya Chrome dan Firefox/Safari)—dan jangan buang waktu memaksa dukungan browser purba seperti IE8.</li>
      <li>Kunjungi situs <code>https://caniuse.com</code> untuk mengecek langsung persentase kecocokan fitur HTML5 terbaru di semua browser pengguna!</li>
    </ul>"""))

    parts.append(ringkasan_bab(3, [
        "<b>Tim Berners-Lee</b> merancang WWW pada 1989 di CERN dengan trio URL, HTTP, dan HTML.",
        "<b>Browser War</b> dan konflik <b>W3C vs WHATWG</b> melahirkan standar bersama yang toleran dan modern: <b>HTML5 Living Standard</b>.",
        "HTML modern memisahkan makna konten dari dekorasi tampilan (yang diserahkan kepada CSS)."
    ]))
    parts.append(latihan_bab(3, [
        "Mengapa tag sepihak era perang browser seperti <code>&lt;marquee&gt;</code> dan <code>&lt;blink&gt;</code> menyulitkan pengembang web?",
        "Buka <code>https://caniuse.com</code> lalu ketik kata kunci <code>webp</code> atau <code>video</code> untuk melihat dukungan browser modern."
    ], "Ubah cuplikan kode toko era jadul pada Subbab 3.4 menjadi file <code>modern.html</code> yang hanya memakai tag bersih <code>&lt;h1&gt;</code> dan <code>&lt;p&gt;</code> tanpa tag <code>&lt;font&gt;</code> maupun <code>&lt;center&gt;</code>."))
    parts.append(chapter_close())

    # ==================== BAB 4 ====================
    parts.append(chapter_open(
        4,
        "Anatomi Dokumen HTML (Tag, Atribut, Elemen &amp; DOM)",
        [
            "Sekarang VS Code sudah terpasang dan kamu paham sejarah standar HTML5. Di bab ini kita membongkar struktur lengkap sebuah dokumen HTML berstandar industri yang tadi sempat kamu hasilkan lewat pintasan tanda seru <code>!</code> di VS Code.",
            "Kenali dulu empat kata kunci bab ini: <b>DOCTYPE</b> (instruksi mode standar untuk browser), <b>Root Element</b> (induk terluar <code>&lt;html&gt;</code>), <b>Metadata</b> (informasi balik layar bagi browser dan mesin pencari), serta <b>DOM</b> (pohon hierarki hubungan antarelemen)."
        ]
    ))

    parts.append(sec("sec-4-1", "4.1 Mengenal Tag, Atribut, dan Elemen Secara Utuh"))
    parts.append(def_alinea([
        "Untuk memahami anatomi HTML, kita harus memahami tiga komponen penyusunnya yang saling menyatu. Bayangkan HTML seperti sebuah bangunan: tag adalah label instruksinya (ditulis di antara kurung siku pembuka <code>&lt;p&gt;</code> dan penutup bergaris miring <code>&lt;/p&gt;</code>), atribut merupakan detail spesifikasi tambahan berpasangan nama-nilai di dalam tag pembuka (misalnya <code>class=\"intro\"</code>), sedangkan elemen adalah kesatuan utuh mulai dari tag pembuka, atribut, isi konten, hingga tag penutupnya.",
    ]))
    parts.append(code_box(
        "HTML: Bedah bagian tag, atribut berpasangan, dan satu elemen utuh",
        '<p class="intro">\n    Ini adalah paragraf pengantar.\n</p>',
        "<code>&lt;p ...&gt;</code> dan <code>&lt;/p&gt;</code> adalah tag; <code>class</code> ialah nama atribut; <code>\"intro\"</code> ialah nilai atributnya (wajib diapit tanda kutip ganda); dan seluruh barisnya menyatu menjadi satu elemen HTML."
    ))
    parts.append(diag_fig(
        "HUBUNGAN TAG, ATRIBUT, DAN ELEMEN",
        """<div class="diag-box slate" style="text-align:left;padding:6pt 9pt">
          <div style="text-align:center;font-weight:700;margin-bottom:5pt">Satu Kesatuan <b>Elemen HTML</b> Utuh</div>
          <div class="diag-row">
            <div class="diag-box" style="flex:1.2"><div class="diag-box-title">Tag Pembuka + Atribut</div><code>&lt;p class="intro"&gt;</code></div>
            <div class="diag-arrow">+</div>
            <div class="diag-box green" style="flex:1"><div class="diag-box-title">Isi Konten</div>Teks / elemen anak</div>
            <div class="diag-arrow">+</div>
            <div class="diag-box amber" style="flex:0.8"><div class="diag-box-title">Tag Penutup</div><code>&lt;/p&gt;</code></div>
          </div>
        </div>""",
        "Gambar: Satu elemen HTML lengkap terbentuk dari gabungan tag pembuka ber-atribut, konten, dan tag penutup."
    ))

    parts.append(sec("sec-4-2", "4.2 Membedah Deklarasi &lt;!DOCTYPE html&gt;"))
    parts.append(def_alinea([
        "Begitu kamu mengetik tanda seru <code>!</code> di VS Code, baris paling atas selalu memunculkan <code>&lt;!DOCTYPE html&gt;</code>. Jika pada masa web lawas sebelum HTML5 pengembang dipaksa menghafal mantra panjang mengacu aturan induk SGML (bahasa penanda akademis tahun 1980-an yang kaku), WHATWG memangkasnya menjadi hanya 15 karakter sederhana supaya browser langsung berjalan di mode standar modern dan terhindar dari jebakan tata letak rusak bernama <i>Quirks Mode</i>.",
    ]))
    parts.append(code_box(
        "Perbandingan DOCTYPE Kuno (HTML 4.01) vs HTML5 Modern",
        '<!-- Era kuno yang panjang dan mudah salah ketik: -->\n<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01//EN" "http://www.w3.org/TR/html4/strict.dtd">\n\n<!-- Era HTML5 modern (cukup 15 karakter): -->\n<!DOCTYPE html>',
        "Walau deklarasi ini tidak membedakan huruf besar-kecil, standar profesional menulis huruf kapital untuk <code>DOCTYPE</code> dan huruf kecil untuk <code>html</code>."
    ))

    parts.append(sec("sec-4-3", "4.3 Tiga Serangkai: Tag &lt;html&gt;, &lt;head&gt;, dan &lt;body&gt;"))
    parts.append(def_alinea([
        "Setelah deklarasi DOCTYPE terpasang di baris pertama, seluruh dokumen HTML terbagi rapi ke tiga wilayah kekuasaan layaknya tubuh manusia. Tag <code>&lt;html&gt;</code> bertindak sebagai kulit pembungkus terluar (umumnya dilengkapi atribut <code>lang=\"id\"</code> penanda Bahasa Indonesia untuk SEO dan pembaca layar), tag <code>&lt;head&gt;</code> bekerja ibarat otak penyimpan informasi balik layar seperti judul tab dan pengodean karakter <code>UTF-8</code>, sedangkan tag <code>&lt;body&gt;</code> menjadi tubuh fisik tempat seluruh teks, foto, dan tombol visual diletakkan.",
    ]))
    parts.append("<p>Perhatikan satu poin teknis penting: <code>&lt;meta charset=\"UTF-8\"&gt;</code> di dalam <code>&lt;head&gt;</code> bukanlah sistem <i>enkripsi rahasia</i>, melainkan standar <b>pengodean karakter</b> (<i>character encoding</i>) agar huruf Indonesia, aksara Jepang, simbol Rupiah, hingga emoji diterjemahkan akurat oleh komputer pembaca di mana pun.</p>")
    parts.append(code_box(
        "HTML: Kolaborasi utuh tiga serangkai html, head, dan body",
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n    <meta charset="UTF-8">\n    <title>Halaman Keren Saya</title>\n</head>\n<body>\n    <h1>Selamat Datang di Website Permata!</h1>\n    <p>Ini adalah project pertama saya.</p>\n</body>\n</html>',
        "Semua hal di dalam <code>&lt;head&gt;</code> bekerja di balik layar (hanya teks <code>&lt;title&gt;</code> yang tampil pada tab browser), sedangkan isi <code>&lt;body&gt;</code> tampil di halaman putih browser."
    ))
    parts.append(ss_fig("ss_04_03_dasar.png", "Screenshot: Hasil render kode dasar di browser menampilkan judul h1 dan paragraf dari dalam &lt;body&gt;."))

    parts.append(sec("sec-4-4", "4.4 Konsep DOM (Document Object Model)"))
    parts.append(def_alinea([
        "Pernah bertanya-tanya bagaimana browser membayangkan barisan tag yang bersarang di dalam tag lain? Alih-alih membacanya sebagai baris teks datar biasa, browser menyusun seluruh elemen dokumen menjadi pohon silsilah keluarga bernama DOM (<i>Document Object Model</i>), di mana tiap elemen dihitung sebagai simpul (<i>node</i>) dengan tiga status hubungan: <i>Parent</i> (induk pembungkus langsung), <i>Child</i> (elemen anak satu tingkat di bawahnya), dan <i>Sibling</i> (saudara kandung di bawah induk yang sama).",
    ]))
    parts.append("<p>Memahami hubungan <i>Parent–Child–Sibling</i> sejak bab awal sangat menghemat waktu belajarmu kelak saat memberi gaya selektor CSS (misalnya <i>\"warnai semua &lt;li&gt; di dalam &lt;ul&gt;\"</i>) maupun memanipulasi elemen dengan JavaScript.</p>")
    parts.append(code_box(
        "HTML: Contoh struktur pohon sederhana di dalam &lt;main&gt;",
        '<main>\n    <h1>Tugas yang sudah dipelajari</h1>\n    <ul>\n        <li>Belajar HTML</li>\n        <li>Belajar CSS</li>\n    </ul>\n</main>'
    ))
    parts.append(illus_fig("ai_html_dom_pohon.jpg", "Ilustrasi: Pohon elemen DOM HTML menunjukkan hubungan induk (&lt;html&gt;, &lt;body&gt;), anak, dan saudara kandung.", max_h="62mm"))

    parts.append(sec("sec-4-5", "4.5 Kesalahan Umum &amp; Best Practice Penulisan Kode"))
    parts.append(def_alinea([
        "Begitu struktur HTML mulai bersarang dua sampai tiga tingkat ke dalam, dua kekeliruan yang paling sering merusak halaman adalah tag yang ditutup silang secara ilegal serta penempatan konten visual di zona kepala dokumen.",
    ]))
    parts.append(callout("danger", "Kesalahan Klasik: Tumpang Tindih Tag &amp; Salah Zona &lt;head&gt;", """<ul>
      <li><b>Mismatched Nesting:</b> Tag yang dibuka lebih dulu harus ditutup terakhir. Hindari <code>&lt;p&gt;&lt;strong&gt;tebal&lt;/p&gt;&lt;/strong&gt;</code>; tutup berurutan rapi <code>&lt;p&gt;&lt;strong&gt;tebal&lt;/strong&gt;&lt;/p&gt;</code>.</li>
      <li><b>Menaruh Konten Visual di &lt;head&gt;:</b> Jangan meletakkan <code>&lt;h1&gt;</code> atau foto di dalam <code>&lt;head&gt;</code>; semua konten visual wajib berada di dalam <code>&lt;body&gt;</code>.</li>
    </ul>"""))
    parts.append(callout("best", "Best Practice: Indentasi Konsisten &amp; Huruf Kecil Penuh", "Gunakan indentasi (Tab / 2–4 spasi) pada tiap level anak agar struktur DOM terbaca dalam sedetik, dan selalu tulis nama tag maupun atribut memakai huruf kecil (<code>&lt;body&gt;</code>, bukan <code>&lt;BODY&gt;</code>)."))

    parts.append(ringkasan_bab(4, [
        "Sebuah elemen HTML lengkap tersusun atas tag pembuka + atribut, konten, dan tag penutup.",
        "<code>&lt;!DOCTYPE html&gt;</code> menjaga browser di mode standar; <code>&lt;html lang=\"id\"&gt;</code> membungkus <code>&lt;head&gt;</code> dan <code>&lt;body&gt;</code>.",
        "<b>DOM</b> memetakan halaman sebagai pohon silsilah <i>Parent</i>, <i>Child</i>, dan <i>Sibling</i>."
    ]))
    parts.append(latihan_bab(4, [
        "Sebutkan perbedaan utama antara fungsi tag <code>&lt;head&gt;</code> dan tag <code>&lt;body&gt;</code>!",
        "Pada kode <code>&lt;body&gt;&lt;div&gt;&lt;h2&gt;Judul&lt;/h2&gt;&lt;p&gt;Teks&lt;/p&gt;&lt;/div&gt;&lt;/body&gt;</code>, jelaskan hubungan <code>&lt;div&gt;</code> ke <code>&lt;body&gt;</code> serta <code>&lt;h2&gt;</code> ke <code>&lt;p&gt;</code>.",
        "Tantangan manual: buat <code>silsilah.html</code> tanpa shortcut Emmet sedalam 4 generasi (<i>Grandparent &rarr; Parent &rarr; Child &rarr; Grandchild</i>) beserta komentar <code>&lt;!-- ... --&gt;</code> di tiap level."
    ], "Bangun halaman <b>Profil Tim Pengembang</b> memakai <code>&lt;!DOCTYPE html&gt;</code>, <code>lang=\"id\"</code>, minimal 2 elemen induk serta 3 elemen anak bersaudara kandung tanpa tumpang tindih tag, lalu uji via Live Server."))
    parts.append(chapter_close())

    # ==================== BAB 5 ====================
    parts.append(chapter_open(
        5,
        "Menguasai &lt;head&gt;: Judul, Encoding, Viewport &amp; Metadata SEO",
        [
            "Setelah memahami garis besar struktur dokumen, sekarang kita membedah isi ruang kendali di balik layar yaitu elemen <code>&lt;head&gt;</code>. Walaupun tidak ikut tercetak di lembar putih halaman web, tag-tag di dalam <code>&lt;head&gt;</code> menentukan judul tab browser, keutuhan simbol emoji, tampilan ringkasan di pencarian Google, skala layar ponsel, hingga cuplikan kartu saat link website dibagikan lewat WhatsApp!"
        ]
    ))

    parts.append(sec("sec-5-1", "5.1 Identitas Tab &amp; Pencarian Google lewat Tag &lt;title&gt;"))
    parts.append(def_alinea([
        "Sebagaimana setiap toko memasang papan nama jelas di pinggir jalan raya agar orang tahu apa yang dijual sebelum melangkah masuk, setiap halaman web wajib memiliki identitas resmi lewat tag <code>&lt;title&gt;</code>—yakni elemen tunggal di dalam <code>&lt;head&gt;</code> yang mengisi nama tab jendela browser sekaligus menjadi tautan judul biru utama saat muncul di halaman hasil pencarian Google (SERP).",
    ]))
    parts.append(code_box(
        "HTML: Menentukan judul resmi halaman di dalam &lt;head&gt;",
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n    <meta charset="UTF-8">\n    <meta name="viewport" content="width=device-width, initial-scale=1.0">\n    <title>Permata</title>\n</head>\n<body>\n    <!-- Konten visual berada di sini -->\n</body>\n</html>'
    ))
    parts.append(ss_fig("ss_05_01_title.png", "Screenshot: Nama tab Permata tampil pada bagian atas Google Chrome berkat tag &lt;title&gt;.", max_h="32mm"))
    parts.append(callout("warn", "Hindari Tag &lt;title&gt; Ganda atau Terlalu Panjang", "Jangan menulis lebih dari satu <code>&lt;title&gt;</code> atau membiarkannya kosong (browser akan menuliskan nama berkas panjang yang tidak sedap dipandang di tab). Jaga panjang judul sekitar <b>50–60 karakter</b> agar tidak terpotong titik-titik di Google."))

    parts.append(sec("sec-5-2", "5.2 Pengodean Karakter UTF-8 &amp; Meta Description untuk SEO"))
    parts.append(def_alinea([
        "Supaya huruf beraksen, simbol Rupiah, huruf Arab, maupun emoji tidak berubah menjadi kotak-kotak rusak di layar browser sekaligus calon pembaca tertarik mengeklik link situsmu di Google, dua tag <code>&lt;meta&gt;</code> selalu berpasangan di dalam <code>&lt;head&gt;</code>: <code>&lt;meta charset=\"UTF-8\"&gt;</code> bertindak sebagai kamus penerjemah karakter universal, sedangkan <code>&lt;meta name=\"description\" content=\"...\"&gt;</code> bekerja layaknya sinopsis singkat di sampul belakang buku bagi mesin pencari.",
    ]))
    parts.append(code_box(
        "HTML: Menetapkan UTF-8 dan ringkasan deskripsi SEO Google",
        '<head>\n    <meta charset="UTF-8">\n    <meta name="description" content="Panduan belajar HTML dasar untuk pemula lengkap dengan contoh nyata langkah demi langkah.">\n    <title>Belajar HTML Dasar | PERMATA</title>\n</head>',
        "Buat ringkasan deskripsi di kisaran <b>120–160 karakter</b> agar kalimat ajakannya tampil utuh di hasil pencarian Google."
    ))

    parts.append(sec("sec-5-3", "5.3 Membuat Tampilan Ramah Ponsel dengan Viewport Meta"))
    parts.append(def_alinea([
        "Pernah membuka situs jadul lewat ponsel lalu semua tulisannya tampak amat mungil sampai kamu harus melakukan gerakan cubit layar (<i>pinch to zoom</i>) untuk membaca satu paragraf? Kondisi tidak ramah seluler itu terjadi akibat ketiadaan tag <i>viewport meta</i>—yaitu instruksi wajib di dalam <code>&lt;head&gt;</code> agar browser ponsel menyesuaikan skala lebar halaman dengan ukuran fisik layar perangkat.",
    ]))
    parts.append("<p>Mari bedah arti dua instruksi di dalamnya: <code>width=device-width</code> memerintahkan lebar kanvas mengikuti lebar asli layar HP (bukan memaksa lebar layar monitor desktop), sementara <code>initial-scale=1.0</code> menjaga tingkat zoom awal tepat pada perbandingan 100% yang nyaman langsung dibaca mata.</p>")
    parts.append(code_box(
        "HTML: Tag wajib viewport agar halaman web mobile-friendly",
        '<meta name="viewport" content="width=device-width, initial-scale=1.0">'
    ))

    parts.append(sec("sec-5-4", "5.4 Memasang Favicon &amp; Pengenalan Meta Open Graph"))
    parts.append(def_alinea([
        "Ketika pengguna membuka puluhan tab sekaligus maupun membagikan tautan halamanmu ke grup WhatsApp, identitas visual membuat situs tampak jauh lebih tepercaya. Ikon mungil di sisi kiri tab browser tersebut dipasang lewat tag favicon (<code>&lt;link rel=\"icon\"&gt;</code>), sedangkan cuplikan judul serta deskripsi rapi saat link disebarkan di media sosial diatur oleh meta Open Graph (<code>property=\"og:title\"</code>).",
    ]))
    parts.append(code_box(
        "HTML: Memasang ikon tab (favicon) dan metadata Open Graph dasar",
        '<link rel="icon" type="image/x-icon" href="images/favicon.ico">\n<link rel="icon" type="image/png" sizes="32x32" href="images/favicon-32x32.png">\n\n<!-- Pratinjau rapi saat link dibagikan ke WhatsApp / media sosial -->\n<meta property="og:title" content="Belajar HTML Dasar | PERMATA">\n<meta property="og:description" content="Panduan interaktif menguasai fondasi HTML5 dari nol.">',
        "Ekstensi <code>.ico</code> atau <code>.png</code> berukuran 32x32 piksel sangat cocok dipakai untuk favicon standar semua browser."
    ))

    parts.append(ringkasan_bab(5, [
        "<code>&lt;title&gt;</code> mengisi nama tab browser serta judul hasil pencarian Google (ideal 50–60 karakter).",
        "<code>&lt;meta charset=\"UTF-8\"&gt;</code> mencegah huruf/emoji rusak, sedangkan <code>description</code> menyajikan sinopsis SEO (120–160 karakter).",
        "<code>viewport</code> menyesuaikan lebar layar ponsel, <code>rel=\"icon\"</code> memasang favicon, dan <i>Open Graph</i> mempercantik tautan saat dibagikan."
    ]))
    parts.append(latihan_bab(5, [
        "Jelaskan dengan bahasamu sendiri fungsi masing-masing nilai <code>width=device-width</code> dan <code>initial-scale=1.0</code> pada meta viewport!",
        "Tag apa yang perlu ditambahkan bila ingin link websitemu memunculkan judul rapi ketika dibagikan ke WhatsApp?"
    ], "Siapkan satu berkas <code>profil_seo.html</code> lengkap dengan tag <code>&lt;head&gt;</code> yang memuat <code>UTF-8</code>, <code>viewport</code>, <code>&lt;title&gt;</code>, <code>description</code> maksimal 155 karakter, favicon, serta meta <code>og:title</code>."))
    parts.append(chapter_close())

    return "\n".join(parts)
