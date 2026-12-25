"""Front matter and Chapters 1-5 for BUKU AJAR HTML PERMATA."""

from helpers import (
    callout,
    chapter_close,
    chapter_open,
    code_box,
    def_alinea,
    diag_fig,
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

        toc_row("bab-1", "BAB 1 Berkenalan dengan HTML", True),
        toc_row("sec-1-1", "1.1 Pendahuluan"),
        toc_row("sec-1-2", "1.2 Pengertian HTML"),
        toc_row("sec-1-3", "1.3 Tujuan HTML"),
        toc_row("sec-1-4", "1.4 Cara Kerja HTML &amp; Browser"),
        toc_row("sec-1-5", "1.5 Ilustrasi Alur Penayangan Web"),
        toc_row("sec-1-6", "1.6 Anatomi Tag HTML"),
        toc_row("sec-1-7", "1.7 Kesalahan Umum, Tips &amp; Best Practice"),
        toc_row("ringkasan-1", "Ringkasan Bab 1"),
        toc_row("latihan-1", "Latihan Bab 1"),

        toc_row("bab-2", "BAB 2 Sejarah Singkat Web &amp; Browser War", True),
        toc_row("sec-2-1", "2.1 Kelahiran World Wide Web (Tim Berners-Lee)"),
        toc_row("sec-2-2", "2.2 Perang Browser Pertama dan Kedua"),
        toc_row("sec-2-3", "2.3 Konflik Standarisasi (W3C vs WHATWG)"),
        toc_row("sec-2-4", "2.4 Memahami Era HTML5 Living Standard Modern"),
        toc_row("sec-2-5", "2.5 Contoh Perbandingan Kode Sejarah"),
        toc_row("sec-2-6", "2.6 Kesalahan Umum &amp; Tips Belajar Sejarah Web"),
        toc_row("ringkasan-2", "Ringkasan Bab 2"),
        toc_row("latihan-2", "Latihan Bab 2"),

        toc_row("bab-3", "BAB 3 Setup Lingkungan Kerja (VS Code &amp; Live Server)", True),
        toc_row("sec-3-1", "3.1 Mengenal Code Editor VS Code"),
        toc_row("sec-3-2", "3.2 Langkah Instalasi Visual Studio Code"),
        toc_row("sec-3-3", "3.3 Mengenal Extension: Live Server &amp; Prettier"),
        toc_row("sec-3-4", "3.4 Produktivitas Ekstrem dengan Shortcut Emmet"),
        toc_row("ringkasan-3", "Ringkasan Bab 3"),
        toc_row("latihan-3", "Latihan Bab 3"),

        toc_row("bab-4", "BAB 4 Anatomi Dokumen HTML (Tag, Atribut, Elemen &amp; Struktur)", True),
        toc_row("sec-4-1", "4.1 Pengertian Tag, Atribut, dan Elemen"),
        toc_row("sec-4-2", "4.2 Membedah Deklarasi &lt;!DOCTYPE html&gt;"),
        toc_row("sec-4-3", "4.3 Tiga Serangkai: Tag &lt;html&gt;, &lt;head&gt;, dan &lt;body&gt;"),
        toc_row("sec-4-4", "4.4 Konsep DOM (Document Object Model)"),
        toc_row("sec-4-5", "4.5 Kesalahan Umum &amp; Best Practice Penulisan Kode"),
        toc_row("ringkasan-4", "Ringkasan Bab 4"),
        toc_row("latihan-4", "Latihan, Challenge &amp; Mini Project Bab 4"),

        toc_row("bab-5", "BAB 5 Head Element &amp; Metadata untuk SEO", True),
        toc_row("sec-5-1", "5.1 Judul Halaman lewat Tag &lt;title&gt;"),
        toc_row("sec-5-2", "5.2 Mengatur Charset UTF-8 &amp; Meta Description untuk SEO"),
        toc_row("sec-5-3", "5.3 Web Mobile-Friendly dengan Viewport Meta"),
        toc_row("sec-5-4", "5.4 Memasang Favicon Website"),
        toc_row("ringkasan-5", "Ringkasan Bab 5"),
        toc_row("latihan-5", "Latihan Bab 5"),

        toc_row("bab-6", "BAB 6 Text Formatting: Semantik dan Aksesibilitas", True),
        toc_row("sec-6-1", "6.1 Hierarki Judul dengan Heading &lt;h1&gt; - &lt;h6&gt;"),
        toc_row("sec-6-2", "6.2 Paragraf &lt;p&gt; dan Memaksa Baris Baru &lt;br&gt;"),
        toc_row("sec-6-3", "6.3 Tag Penekanan Semantik: &lt;strong&gt;, &lt;em&gt;, &lt;code&gt;, &lt;pre&gt;"),
        toc_row("sec-6-4", "6.4 Aturan Perilaku Elemen Block vs Inline"),
        toc_row("ringkasan-6", "Ringkasan Bab 6"),
        toc_row("latihan-6", "Latihan Bab 6"),

        toc_row("bab-7", "BAB 7 Mengelola List dan Karakter Khusus", True),
        toc_row("sec-7-1", "7.1 Membuat List Tak Berurutan &lt;ul&gt; &amp; &lt;li&gt;"),
        toc_row("sec-7-2", "7.2 Membuat List Berurutan &lt;ol&gt; &amp; &lt;li&gt;"),
        toc_row("sec-7-3", "7.3 Karakter Khusus (HTML Entities)"),
        toc_row("ringkasan-7", "Ringkasan Bab 7"),
        toc_row("latihan-7", "Latihan &amp; Mini Project Bab 7"),

        toc_row("bab-8", "BAB 8 Hyperlink &amp; Button", True),
        toc_row("sec-8-1", "8.1 Menghubungkan Dunia lewat Tag Anchor (&lt;a&gt;)"),
        toc_row("sec-8-2", "8.2 Atribut href, target=&quot;_blank&quot;, dan download"),
        toc_row("sec-8-3", "8.3 Perbedaan Penting Absolute vs Relative Path"),
        toc_row("sec-8-4", "8.4 Membuat Navigasi Satu Halaman dengan ID Anchor"),
        toc_row("sec-8-5", "8.5 Tag &lt;button&gt; dan Jenis-Jenisnya"),
        toc_row("ringkasan-8", "Ringkasan Bab 8"),
        toc_row("latihan-8", "Latihan &amp; Challenge Bab 8"),

        toc_row("bab-9", "BAB 9 Multimedia: Gambar, Audio, dan Video", True),
        toc_row("sec-9-1", "9.1 Tag &lt;img&gt; dan Atribut alt"),
        toc_row("sec-9-2", "9.2 Format Gambar Masa Depan: SVG dan WebP"),
        toc_row("sec-9-3", "9.3 Menyematkan Pemutar Suara &lt;audio&gt; dan Video &lt;video&gt;"),
        toc_row("sec-9-4", "9.4 Menyematkan Konten Eksternal Menggunakan &lt;iframe&gt;"),
        toc_row("ringkasan-9", "Ringkasan Bab 9"),
        toc_row("latihan-9", "Latihan &amp; Challenge Bab 9"),

        toc_row("bab-10", "BAB 10 Form HTML5 dan Input Data", True),
        toc_row("sec-10-1", "10.1 Mekanisme Form Kirim Data (&lt;form&gt;, action, method)"),
        toc_row("sec-10-2", "10.2 Variasi Input Modern HTML5"),
        toc_row("sec-10-3", "10.3 Pilihan Dropdown &lt;select&gt; dan Area Tulis &lt;textarea&gt;"),
        toc_row("sec-10-4", "10.4 Panduan Lengkap Jenis Atribut type pada Input"),
        toc_row("sec-10-5", "10.5 Validasi Sederhana Tanpa JavaScript"),
        toc_row("ringkasan-10", "Ringkasan Bab 10"),
        toc_row("latihan-10", "Latihan &amp; Challenge Bab 10"),

        toc_row("bab-11", "BAB 11 Tabel HTML untuk Menyusun Data", True),
        toc_row("sec-11-1", "11.1 Mengenal Fungsi Tabel dalam Halaman Web"),
        toc_row("sec-11-2", "11.2 Komponen Pembentuk Tabel &lt;table&gt;, &lt;tr&gt;, &lt;th&gt;, &lt;td&gt;"),
        toc_row("sec-11-3", "11.3 Merapikan Tabel dengan &lt;thead&gt;, &lt;tbody&gt;, dan &lt;tfoot&gt;"),
        toc_row("sec-11-4", "11.4 Atribut Penting pada Tabel (border, colspan, rowspan)"),
        toc_row("ringkasan-11", "Ringkasan Bab 11"),
        toc_row("latihan-11", "Latihan &amp; Challenge Bab 11"),

        toc_row("bab-12", "BAB 12 Semantic HTML (Struktur Modern)", True),
        toc_row("sec-12-1", "12.1 Mengapa Kita Harus Menghindari Penyakit &quot;Div-Soup&quot;?"),
        toc_row("sec-12-2", "12.2 Mengenal Elemen Semantik Layout Modern"),
        toc_row("sec-12-3", "12.3 Pembungkus Netral: Kapan Menggunakan &lt;div&gt; dan &lt;span&gt;?"),
        toc_row("sec-12-4", "12.4 Contoh Kode Tata Letak Berstandar Industri"),
        toc_row("ringkasan-12", "Ringkasan Bab 12"),
        toc_row("latihan-12", "Latihan &amp; Challenge Bab 12"),

        toc_row("bab-13", "BAB 13 SEO Modern &amp; WCAG Accessibility", True),
        toc_row("sec-13-1", "13.1 Hubungan Struktur Semantik dengan SEO Google"),
        toc_row("sec-13-2", "13.2 Pengenalan Standar Aksesibilitas WCAG"),
        toc_row("sec-13-3", "13.3 Pengenalan Atribut ARIA (aria-label) untuk Pembaca Layar"),
        toc_row("ringkasan-13", "Ringkasan Bab 13"),
        toc_row("latihan-13", "Latihan &amp; Challenge Bab 13"),

        toc_row("bab-14", "BAB 14 Inspect Element, DevTools, dan Validasi HTML", True),
        toc_row("sec-14-1", "14.1 Mengintip Dapur Web dengan Inspect Element Chrome DevTools"),
        toc_row("sec-14-2", "14.2 Melakukan Debugging Kesalahan Pengetikan Tag HTML"),
        toc_row("sec-14-3", "14.3 Memanfaatkan W3C Markup Validation Service"),
        toc_row("ringkasan-14", "Ringkasan Bab 14"),
        toc_row("latihan-14", "Latihan &amp; Challenge Bab 14"),

        toc_row("bab-15", "BAB 15 Membangun Website Portofolio", True),
        toc_row("sec-15-1", "15.1 Analisis Kebutuhan Konten &amp; Desain Layout"),
        toc_row("sec-15-2", "15.2 Struktur Folder Proyek yang Rapi dan Standar Industri"),
        toc_row("sec-15-3", "15.3 Membuat Halaman Utama (index.html)"),
        toc_row("sec-15-4", "15.4 Membuat Halaman Profil dan Prestasi (profil.html)"),
        toc_row("sec-15-5", "15.5 Pembuatan Halaman Galeri (galeri.html)"),
        toc_row("sec-15-6", "15.6 Pembuatan Halaman Kontak (kontak.html)"),
        toc_row("sec-15-7", "15.7 Tahap Pengujian Akhir &amp; Validasi Proyek"),
        toc_row("ringkasan-15", "Ringkasan Bab 15"),
        toc_row("latihan-15", "Latihan &amp; Challenge Proyek Akhir"),

        toc_row("penutup", "KATA PENUTUP PENULIS", True),
        toc_row("lampiran-a", "LAMPIRAN A: REFERENSI CEPAT TAG &amp; ATRIBUT HTML5", True),
        toc_row("lampiran-b", "LAMPIRAN B: PEMECAHAN MASALAH &amp; ERROR UMUM HTML", True),
        toc_row("lampiran-c", "LAMPIRAN C: SHORTCUT VS CODE, EMMET &amp; REFERENSI RESMI", True),
        toc_row("glosarium", "GLOSARIUM &amp; INDEKS TOPIK CEPAT", True),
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
  <p>Selamat datang di dunia pengembangan web! Buku <b>HTML Fundamental untuk Pemula</b> ini lahir dari sebuah keresahan sederhana yang sering penulis temui selama lebih dari 5 tahun mengajar di kelas: banyak pemula merasa langsung terintimidasi oleh baris-baris kode pemrograman yang tampak rumit di awal. Mereka sering menganggap <i>coding</i> hanya untuk orang-orang jenius matematika. Padahal, jika kita memulai dengan langkah kaki yang benar, belajar HTML bisa menjadi pengalaman yang sangat menyenangkan, logis, bahkan adiktif.</p>
  <p>Buku ini bukan sekadar buku teori akademis yang kaku. Ini adalah peta jalan (<i>roadmap</i>) taktis yang dirancang khusus untuk kamu mahasiswa baru, siswa SMK Rekayasa Perangkat Lunak (RPL), atau siapa saja yang memulai dari nol mutlak tanpa latar belakang IT. Kami menggunakan pendekatan <i>"Dopamine Hit"</i>, di mana setiap bab memberikan pencapaian kecil (<i>quick wins</i>) yang bisa langsung dilihat hasilnya secara visual di layar browser.</p>
  <p>Melalui buku ini, kami ingin membimbingmu melompati batasan dari sekadar pengguna internet yang pasif menjadi kreator internet yang aktif menciptakan karya-karyamu sendiri—mulai dari memahami sejarah web, memasang editor VS Code, menyusun teks, tautan, multimedia, formulir, tabel, semantik HTML5, hingga membangun website portofolio sekolah yang utuh.</p>
  <p>Terima kasih kepada keluarga besar <b>PERMATA (Persatuan Mahasiswa Teknik Informatika)</b> serta seluruh pihak yang telah mendukung tersusunnya buku ini. Tarik napas dalam-dalam, santai, dan mari kita mulai petualangan seru ini bersama-sama, baris demi baris.</p>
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
        "Berkenalan dengan HTML",
        [
            "Setelah menyelesaikan bab pertama ini, kamu diharapkan dapat memahami apa itu HTML beserta perannya di dunia web, membedakan tiga serangkai teknologi web (HTML, CSS, dan JavaScript), menjelaskan cara kerja browser membaca file kode dari server, serta membuat dan membuka halaman HTML pertamamu.",
            "Sebelum melangkah ke kode, kenali lima istilah kunci lewat analogi sederhana: <b>Internet</b> ibarat jalan raya super cepat penghubung komputer sedunia; <b>Server</b> adalah komputer 24 jam penyimpan file website layaknya gudang toko; <b>Client / Browser</b> (Chrome, Safari, Firefox) adalah pelanggan pengambil halaman; <b>Frontend</b> adalah bagian luar website yang dilihat mata; sedangkan <b>Backend</b> adalah dapur belakang pengolah logika dan database."
        ]
    ))

    parts.append(sec("sec-1-1", "1.1 Pendahuluan"))
    parts.append(def_alinea([
        "Pernahkah kamu bertanya saat membuka Google, Instagram, atau portal berita daring: bagaimana semua teks, gambar, tombol, dan kotak pencarian bisa tersusun begitu rapi di layar? Di balik seluruh tampilan web di dunia maya—baik situs sederhana sekolah maupun platform raksasa seperti Google dan Netflix—terdapat satu bahasa fondasi yang selalu hadir lebih dulu, yaitu HTML.",
    ]))
    parts.append("<p>Di bab ini, kita akan membuka rahasia dapur pembuatan web dan membuktikan bahwa membuat halaman pertama jauh lebih sederhana daripada yang dibayangkan.</p>")

    parts.append(sec("sec-1-2", "1.2 Pengertian HTML"))
    parts.append(def_alinea([
        "Jadi untuk memahami apa sebenarnya HTML (Hypertext Markup Language) itu, kita cukup membedah tiga kata pembentuk namanya. Hypertext merujuk pada teks khusus berkemampuan lompat ke halaman lain lewat tautan (hyperlink); Markup berarti penanda berbasis kurung siku (<code>&lt;...&gt;</code>) untuk memberi peran pada teks—bukan bahasa hitung-hitungan seperti Python atau C++; sedangkan Language menandakan aturan penulisan terstruktur yang disepakati seluruh browser.",
        "Singkatnya, kita bisa memandang HTML ini sebagai bahasa penanda standar untuk merancang dan menyusun kerangka dasar sebuah halaman web.",
    ]))

    parts.append(sec("sec-1-3", "1.3 Tujuan HTML"))
    parts.append(def_alinea([
        "Mengapa kita tidak mengetik halaman web di Microsoft Word atau Notepad biasa saja? Jawabannya terletak pada tujuan diciptakannya HTML: memberi struktur semantik (makna peran) pada dokumen digital agar browser mengerti mana judul utama yang harus besar, mana paragraf biasa, dan di mana tempat meletakkan gambar—bukan sekadar tumpukan teks polos tanpa arah.",
    ]))

    parts.append(sec("sec-1-4", "1.4 Cara Kerja HTML &amp; Browser"))
    parts.append(def_alinea([
        "Begitu kamu mengetik alamat website dan menekan Enter, terjadi tiga tahap berurutan di balik layar: pertama browser mengirim permintaan (<i>request</i>) melewati jaringan internet menuju server; kedua server membalasnya dengan mengirimkan salinan file kode web (<i>response</i>); terakhir browser menerjemahkan penanda kode dari atas ke bawah (<i>parsing</i> dan <i>rendering</i>) menjadi tampilan visual di layar.",
    ]))
    parts.append(callout("tip", "Analogi Rumah Impian: Tiga Pilar Web", "Bayangkan membangun rumah: <b>HTML</b> adalah pondasi dan dinding bata penyusun ruang (letak header, sidebar, menu); <b>CSS</b> adalah cat warna, keramik, serta dekorasi ruangan; sedangkan <b>JavaScript</b> merupakan sistem kelistrikan pintar yang menyalakan interaksi otomatis saat tombol ditekan."))

    parts.append(sec("sec-1-5", "1.5 Ilustrasi Alur Penayangan Web"))
    parts.append(def_alinea([
        "Supaya alur antara penulisan kerangka HTML, penghiasan CSS, serta interaksi JavaScript semakin mudah dibayangkan sebelum menyentuh kode, perhatikan bagaimana ketiga pilar tersebut saling melengkapi membangun satu halaman web yang utuh.",
    ]))
    parts.append(orig_fig("tiga_pilar_web.png", "Gambar: Alur penayangan web dan perbandingan peran tiga pilar teknologi: HTML (struktur), CSS (dekorasi), serta JavaScript (interaksi)."))

    parts.append(sec("sec-1-6", "1.6 Anatomi Tag HTML"))
    parts.append(def_alinea([
        "Agar browser memahami perintah penanda kita, sebuah unit HTML dibangun dari pola <code>&lt;tag_pembuka&gt;Isi Konten&lt;/tag_penutup&gt;</code>. Tag pembuka mengapit nama penanda di dalam kurung siku <code>&lt;...&gt;</code> sebagai tanda efek dimulai, lalu isi teks ditaruh di tengah, dan tag penutup menyisipkan garis miring maju (<code>/</code>) seperti <code>&lt;/h1&gt;</code> sebagai batas berakhirnya efek tersebut.",
    ]))
    parts.append(code_box(
        "HTML: Contoh anatomi satu elemen judul utama &lt;h1&gt;",
        '<h1>Halo Permata!</h1>',
        "<code>&lt;h1&gt;</code> memulai efek judul besar tingkat 1, <code>Halo Permata!</code> adalah kontennya, dan <code>&lt;/h1&gt;</code> mengakhiri efek judul."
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
        "Gambar: Bagian penyusun satu elemen HTML dari tag pembuka, isi konten, hingga tag penutup."
    ))

    parts.append(sec("sec-1-7", "1.7 Kesalahan Umum, Tips &amp; Best Practice"))
    parts.append(def_alinea([
        "Pada hari pertama belajar menulis HTML, kesalahan kecil seperti lupa menutup tag atau memberi nama berkas berakhiran ganda sering membuat tampilan browser gagal muncul—sehingga disiplin terhadap tata cara penulisan bersih jauh lebih penting daripada kecepatan mengetik.",
    ]))
    parts.append(callout("danger", "Kesalahan Umum Hari Pertama", """<ul>
      <li><b>Lupa Menutup Tag:</b> Membuka <code>&lt;ul&gt;</code> tanpa <code>&lt;/ul&gt;</code> akan merusak tata letak seluruh halaman di bawahnya.</li>
      <li><b>Ekstensi Ganda di Windows:</b> Menyimpan file menjadi <code>index.html.txt</code> akibat ekstensi bawaan Windows disembunyikan.</li>
      <li><b>Garis Miring Terbalik:</b> Menulis <code>&lt;h1\\&gt;</code> alih-alih garis miring maju yang benar <code>&lt;/h1&gt;</code>.</li>
      <li><b>Nama File Utama Keliru:</b> Gunakan selalu <code>index.html</code> sebagai gerbang utama situs agar langsung dikenali server.</li>
    </ul>"""))
    parts.append(callout("best", "Tips Belajar &amp; Best Practice Penulisan", """<ul>
      <li>Ketik manual kode sejak awal untuk melatih memori otot, lalu rajin cek elemen lewat <i>Inspect Element</i> di browser.</li>
      <li>Gunakan selalu <b>huruf kecil</b> (<code>&lt;h1&gt;</code>, bukan <code>&lt;H1&gt;</code>) dan terapkan <b>indentasi</b> (<i>Tab</i> 2/4 spasi) saat elemen bersarang di dalam elemen lain.</li>
    </ul>"""))

    parts.append(ringkasan_bab(1, [
        "<b>HTML (Hypertext Markup Language)</b> menyusun kerangka semantik dokumen web agar dipahami browser.",
        "Tiga pilar web bekerja bersama: <b>HTML</b> (kerangka), <b>CSS</b> (tampilan &amp; warna), dan <b>JavaScript</b> (interaksi).",
        "Anatomi elemen dasar terdiri atas tag pembuka, isi konten, dan tag penutup bergaris miring (<code>/</code>)."
    ]))
    parts.append(latihan_bab(1, [
        "Jelaskan dengan bahasamu sendiri perbedaan fungsi <b>HTML</b>, <b>CSS</b>, dan <b>JavaScript</b> memakai analogi rumah!",
        "Tulis nama dan kegunaan tiga komponen pembentuk elemen <code>&lt;p&gt;Belajar Web&lt;/p&gt;</code>."
    ], "Buat berkas <code>index.html</code> di folder proyekmu, isi dengan satu tag <code>&lt;h1&gt;</code> berisi namamu, lalu buka langsung di browser."))
    parts.append(chapter_close())

    # ==================== BAB 2 ====================
    parts.append(chapter_open(
        2,
        "Sejarah Singkat Web &amp; Browser War",
        [
            "Setelah selesai bab kedua ini, kamu dapat menceritakan kronologi lahirnya World Wide Web oleh Sir Tim Berners-Lee, memahami dinamika Perang Browser (Browser War) pertama dan kedua, membedakan visi W3C vs WHATWG, serta memahami konsep HTML5 Living Standard modern.",
            "Sebelum melompat ke mesin waktu sejarah, kenali empat aktor kuncinya: <b>World Wide Web (WWW)</b> sebagai jaringan dokumen beralamat URL yang dihubungkan tautan hiperteks; <b>W3C</b> badan standar web resmi pendirian Tim Berners-Lee; <b>WHATWG</b> kelompok praktisi pengembang browser besar; serta <b>Proprietary Tag</b> (tag sepihak satu browser) dan <b>Living Standard</b> (standar hidup berkelanjutan tanpa nomor versi beku)."
        ]
    ))

    parts.append(sec("sec-2-1", "2.1 Kelahiran World Wide Web (Tim Berners-Lee)"))
    parts.append(def_alinea([
        "Pernahkah kamu membayangkan internet sebelum tahun 1989 yang hanya berisi teks mentah tanpa satu pun gambar ataupun tautan yang bisa diklik? Di laboratorium fisika CERN di perbatasan Swiss–Prancis, ribuan ilmuwan kesulitan bertukar laporan akibat perbedaan jenis komputer—hingga ilmuwan muda Inggris Tim Berners-Lee pada Maret 1989 mencetuskan gagasan World Wide Web (WWW): sistem dokumen global yang saling terhubung lewat tautan hiperteks (<i>hyperlink</i>) sehingga informasi mudah dijelajahi di mesin apa saja.",
    ]))
    parts.append(orig_fig("tim_berners_lee.png", "Gambar: Sir Tim Berners-Lee di laboratorium CERN saat merancang World Wide Web.", max_h="46mm"))

    parts.append(sec("sec-2-2", "2.2 Perang Browser Pertama dan Kedua"))
    parts.append(def_alinea([
        "Begitu web keluar dari ruang riset CERN dan mulai dilirik pasar komersial, meletuslah era persaingan agresif antarpembuat peramban yang dikenal sebagai Browser War (Perang Browser)—periode ketika perusahaan raksasa berebut dominasi pangsa pasar penjelajah web dengan merilis fitur sepihak (<i>proprietary tag</i>) hingga sempat menyulitkan pengembang web menulis satu kode yang seragam.",
    ]))
    parts.append("<p><b>Perang Pertama (Netscape vs Internet Explorer):</b> Awalnya Netscape Navigator menguasai lebih dari 80% pasar, sebelum Microsoft merilis Internet Explorer (IE) pada 1995. Demi memikat pengguna, Netscape membuat tag <code>&lt;blink&gt;</code> dan <code>&lt;multicol&gt;</code>, sedangkan IE membalas dengan <code>&lt;marquee&gt;</code> dan <code>&lt;bgsound&gt;</code>—membuat halaman tampak rusak jika dibuka di browser pesaing. Microsoft memenangkan perang ini dengan memaketkan IE langsung ke Windows 95 dan Windows 98, lalu sisa kode Netscape dilanjutkan komunitas hingga melahirkan Mozilla Firefox.</p>")
    parts.append("<p><b>Perang Kedua (Firefox &amp; Chrome vs IE6):</b> Merasa menang, Microsoft menghentikan pembaruan IE6 yang penuh celah keamanan. Kesempatan itu dimanfaatkan Mozilla Firefox (2004) yang lebih patuh standar, disusul peluncuran Google Chrome (2008) dengan kecepatan JavaScript jauh di atas pesaing hingga akhirnya IE tersingkir dan dihentikan Microsoft.</p>")

    parts.append(sec("sec-2-3", "2.3 Konflik Standarisasi (W3C vs WHATWG)"))
    parts.append(def_alinea([
        "Belajar dari kekacauan tag sepihak di Perang Browser Pertama, komunitas web sepakat membutuhkan aturan bersama—namun sempat terpecah dalam konflik standarisasi antara W3C dan WHATWG. Pada satu kutub, W3C ingin web berpindah ke XHTML yang kaku ala XML (satu tag lupa ditutup langsung memunculkan error layar merah), sedangkan di kubu seberang WHATWG memperjuangkan HTML5 yang tetap toleran bagi pemula (<i>backward compatible</i>) dan membawa pemutar audio, video, serta formulir modern tanpa plugin tambahan.",
    ]))

    parts.append(sec("sec-2-4", "2.4 Memahami Era HTML5 Living Standard Modern"))
    parts.append(def_alinea([
        "Konflik panjang itu berakhir saat komunitas global menyepakati HTML5 Living Standard di bawah pengelolaan aktif WHATWG—yakni standar hidup yang tidak dibekukan pada satu nomor versi kaku (seperti HTML 6 atau 7), melainkan terus diperbarui setiap minggu agar fitur video, audio, dan canvas bawaan tetap selaras serta kode lama tetap berjalan di browser masa depan.",
    ]))
    parts.append("<p>Setiap usulan fitur baru dibahas terbuka oleh WHATWG, ditulis ke spesifikasi resmi jika disetujui, lalu ditanamkan bersama-sama ke Chrome, Safari, Firefox, dan Edge.</p>")

    parts.append(sec("sec-2-5", "2.5 Contoh Perbandingan Kode Sejarah"))
    parts.append(def_alinea([
        "Untuk melihat seberapa jauh praktik penulisan web berubah dari era perang browser menuju standar modern, bandingkan cara pengaturan warna, perataan, dan animasi pada kode lawas tahun 2000-an dengan pemisahan struktur-gaya HTML5 masa kini.",
    ]))
    parts.append(code_box(
        "HTML Lama (Sekitar tahun 2000 — JANGAN dipakai lagi)",
        '<!-- Hindari tag visual usang seperti center, font, marquee, blink! -->\n<!DOCTYPE html>\n<html lang="en">\n<head>\n  <meta charset="UTF-8">\n  <title>Toko Jadul</title>\n</head>\n<body bgcolor="#000000" text="#FFFFFF">\n  <marquee scrollamount="5">Selamat Datang di Website Saya</marquee>\n  <p><blink>Diskon Hari Ini!</blink></p>\n  <center><font size="6" color="red"><b>JUDUL HALAMAN</b></font></center>\n</body>\n</html>'
    ))
    parts.append(code_box(
        "HTML Modern: Struktur Semantik &amp; Dekorasi CSS Terpisah",
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <title>Situs Modern Berstandar Industri</title>\n  <style>\n    body { background-color: #121212; color: #ffffff; font-family: sans-serif; }\n    .judul-utama { text-align: center; color: #ff3333; font-size: 2.2rem; }\n    .animasi-teks { animation: berkedip 1s infinite alternate; }\n    @keyframes berkedip { from { opacity: 1; } to { opacity: 0; } }\n  </style>\n</head>\n<body>\n  <h1 class="judul-utama">JUDUL HALAMAN</h1>\n  <p class="animasi-teks">Diskon Spesial Hari Ini!</p>\n</body>\n</html>',
        "Tag kuno seperti <code>&lt;marquee&gt;</code> dan <code>&lt;blink&gt;</code> diganti aturan CSS <code>&lt;style&gt;</code> agar aksesibel dan valid.",
        allow_break=True
    ))

    parts.append(sec("sec-2-6", "2.6 Kesalahan Umum &amp; Tips Belajar Sejarah Web"))
    parts.append(def_alinea([
        "Meskipun memahami riwayat browser membantu menghindari tag mati, pengembang baru tetap kerap terjebak meniru tutorial video lama yang usang atau membuang waktu menyokong browser purba yang sudah pensiun.",
    ]))
    parts.append(callout("warn", "Hindari Tag Usang &amp; Uji Lintas Browser", """<ul>
      <li>Jangan lagi memakai <code>&lt;center&gt;</code>, <code>&lt;font&gt;</code>, <code>&lt;marquee&gt;</code>, atau <code>&lt;strike&gt;</code>—semuanya telah dihapus dari Living Standard.</li>
      <li>Biasakan menguji halaman di minimal dua browser modern berbeda, alih-alih memaksa dukungan ke browser lawas seperti IE8.</li>
      <li>Gunakan situs <code>https://caniuse.com</code> untuk mengecek persentase dukungan fitur HTML5 terbaru di berbagai browser.</li>
    </ul>"""))

    parts.append(ringkasan_bab(2, [
        "<b>Tim Berners-Lee</b> melahirkan World Wide Web pada 1989 di CERN dengan gagasan tautan hiperteks.",
        "<b>Browser War</b> memunculkan tag sepihak yang memicu lahirnya standarisasi modern di bawah <b>WHATWG (HTML5 Living Standard)</b>.",
        "HTML modern memisahkan makna struktur dokumen dari urusan warna serta tata letak yang kini dipegang CSS."
    ]))
    parts.append(latihan_bab(2, [
        "Jelaskan mengapa tag seperti <code>&lt;marquee&gt;</code> dan <code>&lt;center&gt;</code> tidak lagi dipakai di HTML5 modern!",
        "Kunjungi <code>https://caniuse.com</code> lalu cek dukungan tag <code>&lt;dialog&gt;</code> atau format gambar <code>WebP</code> di browser masa kini."
    ], "Ambil contoh kode era lama dari Subbab 2.5, lalu tulis ulang agar bersih memakai tag <code>&lt;h1&gt;</code>, <code>&lt;p&gt;</code>, dan dekorasi sederhana di dalam <code>&lt;style&gt;</code>."))
    parts.append(chapter_close())

    # ==================== BAB 3 ====================
    parts.append(chapter_open(
        3,
        "Setup Lingkungan Kerja (VS Code &amp; Live Server)",
        [
            "Bayangkan seorang koki tanpa peralatan dapur memadai—persiapan alat yang tepat adalah separuh perjuangan belajar web. Di bab ini kita akan memahami mengapa Visual Studio Code menjadi standar utama developer dunia, menginstalnya di komputer, memasang ekstensi wajib seperti Live Server serta Prettier, dan mengetik kode super cepat memakai shortcut Emmet."
        ]
    ))

    parts.append(sec("sec-3-1", "3.1 Mengenal Code Editor VS Code"))
    parts.append(def_alinea([
        "Di zaman sekarang, menulis kode tidak cukup mengandalkan Notepad polos tanpa warna penanda dan pelengkap otomatis. Oleh sebab itu pengembang web mengandalkan Visual Studio Code (VS Code)—aplikasi <i>code editor</i> gratis dan sumber terbuka buatan Microsoft yang ringan, lintas platform (Windows, macOS, Linux), serta kaya ribuan ekstensi pintar.",
    ]))

    parts.append(sec("sec-3-2", "3.2 Langkah Instalasi Visual Studio Code"))
    parts.append(def_alinea([
        "Sebelum dapat memanfaatkan seluruh fitur bantuannya, kamu perlu melalui tahapan instalasi Visual Studio Code mulai dari mengunduh berkas resmi di <code>https://code.visualstudio.com/</code> hingga mengaktifkan opsi integrasi ke menu klik-kanan Windows Explorer dan <code>PATH</code> sistem.",
    ]))
    parts.append("""<ol>
      <li>Kunjungi situs resmi <code>https://code.visualstudio.com/</code> lalu klik tombol <b>Download for Windows</b> dan tunggu pengunduhan selesai.</li>
      <li>Buka folder unduhan, klik kanan pada file <code>VSCodeUserSetup</code> lalu pilih <b>Open</b>.</li>
      <li>Pada jendela <i>License Agreement</i>, pilih <b>I accept the agreement</b> lalu klik <b>Next</b>.</li>
      <li>Pada langkah <i>Select Additional Tasks</i>, centang seluruh opsi pendukung (khususnya <i>Add "Open with Code"</i> dan <i>Add to PATH</i>) lalu klik <b>Next</b>.</li>
      <li>Terakhir klik <b>Install</b> dan tunggu hingga proses pemasangan tuntas.</li>
    </ol>""")
    parts.append(orig_fig("vscode_step1_web.png", "Screenshot: Halaman resmi code.visualstudio.com dengan tombol unduh Visual Studio Code.", max_h="52mm"))
    parts.append(orig_fig("vscode_step2_open.png", "Screenshot: Membuka berkas installer VS Code lewat klik kanan &rarr; Open di Windows Explorer.", max_h="44mm"))
    parts.append(orig_fig("vscode_step3_license.png", "Screenshot: Menyetujui License Agreement lalu menekan Next pada wizard instalasi.", max_h="54mm"))
    parts.append(orig_fig("vscode_step4_tasks.png", "Screenshot: Mencentang opsi tambahan termasuk Open with Code dan Add to PATH.", max_h="54mm"))
    parts.append(orig_fig("vscode_step5_install.png", "Screenshot: Tahap akhir menekan Install untuk memasang VS Code di komputer.", max_h="52mm"))

    parts.append(sec("sec-3-3", "3.3 Mengenal Extension: Live Server &amp; Prettier"))
    parts.append(def_alinea([
        "Agar pengalaman menulis kode makin praktis—seperti melihat pratinjau halaman otomatis tanpa menekan tombol refresh atau merapikan indentasi sekali tekan—VS Code mengandalkan plugin tambahan bernama <i>extension</i>. Dua ekstensi paling penting bagi pemula adalah Live Server (memuat ulang browser otomatis setiap kali file disimpan) dan Prettier (merapikan format serta indentasi kode secara otomatis).",
    ]))
    parts.append("<p><b>Langkah Pemasangan:</b> Buka VS Code, klik ikon <b>Extensions</b> di bilah kiri (ikon empat kotak), ketik <code>Live Server</code> pada kotak pencarian lalu klik <b>Install</b>. Ulangi pencarian untuk <code>Prettier</code>, serta ekstensi pendukung lain seperti <i>Material Icon Theme</i>, <i>Auto Rename Tag</i>, dan <i>Auto Close Tag</i>.</p>")
    parts.append(orig_fig("vscode_explorer.png", "Screenshot: Panel Explorer di VS Code tempat melihat daftar folder dan berkas proyek.", max_h="46mm"))
    parts.append(orig_fig("vscode_ext_panel.png", "Screenshot: Panel Extensions di bilah kiri VS Code untuk mencari dan memasang plugin bantu.", max_h="50mm"))
    parts.append(orig_fig("vscode_liveserver.png", "Screenshot: Halaman ekstensi Live Server buatan Ritwick Dey siap dipasang lewat tombol Install.", max_h="48mm"))

    parts.append(sec("sec-3-4", "3.4 Produktivitas Ekstrem dengan Shortcut Emmet"))
    parts.append(def_alinea([
        "Pernahkah kamu melihat programmer menghasilkan puluhan baris kerangka HTML dalam hitungan dua detik? Rahasianya ada pada Emmet—fitur singkatan bawaan VS Code yang langsung mengembangkan singkatan pendek menjadi struktur tag lengkap begitu kamu menekan tombol <code>Tab</code> atau <code>Enter</code>.",
    ]))
    parts.append(table_box(
        ["Singkatan Emmet", "Tekan Tombol", "Hasil Tag yang Dihasilkan Otomatis"],
        [
            ["<code>!</code>", "<code>Tab</code> / <code>Enter</code>", "Kerangka penuh dokumen HTML5 (<code>&lt;!DOCTYPE html&gt;</code> s.d. <code>&lt;/html&gt;</code>)"],
            ["<code>ul&gt;li*3</code>", "<code>Tab</code>", "Satu wadah <code>&lt;ul&gt;</code> berisi 3 butir <code>&lt;li&gt;</code> sekaligus"],
            ["<code>div.container&gt;h1+p</code>", "<code>Tab</code>", "Elemen <code>&lt;div class=\"container\"&gt;</code> berisi <code>&lt;h1&gt;</code> dan <code>&lt;p&gt;</code>"],
        ],
        ["26%", "18%", "56%"]
    ))
    parts.append(callout("tip", "Tips Produktivitas Harian", "Latih dirimu memakai singkatan Emmet seperti <code>!</code> maupun <code>h1</code> sejak hari pertama. Selain menyingkat waktu ketik, Emmet juga mencegah lupa menutup tag!"))

    parts.append(ringkasan_bab(3, [
        "<b>VS Code</b> dipilih karena ringan, gratis, lintas platform, dan kaya ekstensi.",
        "<b>Live Server</b> menyegarkan browser otomatis saat kode disimpan, sedangkan <b>Prettier</b> merapikan indentasi kode.",
        "<b>Emmet</b> mempercepat penulisan kerangka HTML5 hanya lewat singkatan seperti <code>!</code> atau <code>ul&gt;li*3</code>."
    ]))
    parts.append(latihan_bab(3, [
        "Pasang Visual Studio Code beserta ekstensi <b>Live Server</b> dan <b>Prettier</b> di komputer atau laptopmu.",
        "Buat file baru <code>uji_emmet.html</code>, ketik tanda seru <code>!</code> lalu tekan <code>Tab</code> untuk membentuk struktur HTML5."
    ], "Di dalam <code>uji_emmet.html</code>, pakai Emmet <code>ul&gt;li*4</code> untuk membuat daftar empat mata kuliah favoritmu dan jalankan memakai tombol <i>Go Live</i> di pojok kanan bawah VS Code."))
    parts.append(chapter_close())

    # ==================== BAB 4 ====================
    parts.append(chapter_open(
        4,
        "Anatomi Dokumen HTML (Tag, Atribut, Elemen &amp; Struktur)",
        [
            "Sebelum membedah struktur lengkap dokumen web, kenali empat istilah kunci: <b>DOCTYPE</b> (instruksi versi HTML untuk browser), <b>DOM / Document Object Model</b> (pohon hierarki hubungan antarelemen), <b>Root Element</b> (elemen induk teratas yaitu <code>&lt;html&gt;</code>), dan <b>Metadata</b> (informasi di balik layar bagi browser dan mesin pencari)."
        ]
    ))

    parts.append(sec("sec-4-1", "4.1 Pengertian Tag, Atribut, dan Elemen"))
    parts.append(def_alinea([
        "Untuk memahami anatomi HTML, kita harus memahami tiga komponen penyusunnya yang saling menyatu. Bayangkan HTML seperti sebuah bangunan: tag adalah label instruksinya (ditulis di antara kurung siku pembuka <code>&lt;p&gt;</code> dan penutup bergaris miring <code>&lt;/p&gt;</code>), atribut merupakan detail spesifikasi tambahan berpasangan nama-nilai di dalam tag pembuka (misalnya <code>class=\"intro\"</code>), sedangkan elemen adalah kesatuan utuh mulai dari tag pembuka, atribut, isi konten, hingga tag penutupnya.",
    ]))
    parts.append(code_box(
        "HTML: Membedakan tag, atribut class, dan satu elemen utuh &lt;p&gt;",
        '<p class="intro">\n    Ini adalah paragraf pengantar.\n</p>',
        "<code>class=\"intro\"</code> menempel sebagai atribut pada tag pembuka <code>&lt;p&gt;</code>, sedangkan seluruh baris dari <code>&lt;p...</code> hingga <code>&lt;/p&gt;</code> adalah satu elemen lengkap."
    ))

    parts.append(sec("sec-4-2", "4.2 Membedah Deklarasi &lt;!DOCTYPE html&gt;"))
    parts.append(def_alinea([
        "Di baris paling pertama berkas HTML modern selalu tertulis deklarasi <code>&lt;!DOCTYPE html&gt;</code>. Jika pada masa web lawas HTML 4.01 pengembang harus menghafal mantra panjang berbelit agar browser tidak masuk ke mode rusak (<i>Quirks Mode</i>), konsorsium WHATWG memangkasnya di HTML5 menjadi cukup 15 karakter sederhana agar seluruh browser langsung bekerja di mode standar modern.",
    ]))
    parts.append(code_box(
        "Perbandingan DOCTYPE Kuno (HTML 4.01) vs HTML5 Modern",
        '<!-- Era kuno yang panjang dan rumit: -->\n<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01//EN" "http://www.w3.org/TR/html4/strict.dtd">\n\n<!-- Era HTML5 modern (cukup 15 karakter): -->\n<!DOCTYPE html>',
        "Walau deklarasi ini tidak peka huruf besar-kecil, standar terbaik menulisnya huruf kapital pada <code>DOCTYPE</code> dan huruf kecil pada <code>html</code>."
    ))

    parts.append(sec("sec-4-3", "4.3 Tiga Serangkai: Tag &lt;html&gt;, &lt;head&gt;, dan &lt;body&gt;"))
    parts.append(def_alinea([
        "Begitu deklarasi DOCTYPE terpasang, seluruh isi dokumen HTML dibagi ke dalam tiga zona utama layaknya tubuh manusia. Tag <code>&lt;html&gt;</code> bertindak sebagai kulit pembungkus terluar (lazim diberi atribut bahasa seperti <code>lang=\"id\"</code> demi SEO lokal dan pembaca layar), tag <code>&lt;head&gt;</code> berfungsi seperti otak penyimpan metadata dan judul tab di balik layar, sementara tag <code>&lt;body&gt;</code> menjadi tubuh fisik tempat seluruh konten visual tampil ke pengguna.",
    ]))
    parts.append(code_box(
        "HTML: Kolaborasi utuh tiga serangkai html, head, dan body",
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n    <meta charset="UTF-8">\n    <title>Halaman Keren Saya</title>\n</head>\n<body>\n    <h1>Selamat Datang di Website Permata!</h1>\n    <p>Ini adalah project pertama saya.</p>\n</body>\n</html>'
    ))
    parts.append(ss_fig("ss_04_03_dasar.png", "Screenshot: Hasil render kode dasar di browser menampilkan judul h1 dan paragraf dari dalam &lt;body&gt;."))

    parts.append(sec("sec-4-4", "4.4 Konsep DOM (Document Object Model)"))
    parts.append(def_alinea([
        "Tahukah kamu bagaimana browser memandang barisan tag HTML yang saling bersarang? Alih-alih membacanya sebagai teks datar, browser menyusun dokumen tersebut menjadi pohon silsilah keluarga terstruktur bernama DOM (<i>Document Object Model</i>), di mana tiap elemen menjadi simpul (<i>node</i>) dengan tiga jenis hubungan: <i>Parent</i> (pembungkus langsung di atasnya), <i>Child</i> (elemen satu tingkat di bawah induknya), dan <i>Sibling</i> (saudara kandung yang berada di bawah satu induk yang sama).",
    ]))
    parts.append("<p>Menguasai silsilah DOM sejak awal sangat menghemat waktu belajarmu kelak saat memakai selektor CSS maupun manipulasi DOM di JavaScript.</p>")
    parts.append(code_box(
        "HTML: Contoh struktur pohon sederhana di dalam &lt;main&gt;",
        '<main>\n    <h1>Tugas yang sudah dipelajari</h1>\n    <ul>\n        <li>Belajar HTML</li>\n        <li>Belajar CSS</li>\n    </ul>\n</main>'
    ))
    parts.append(diag_fig(
        "SILSILAH POHON KELUARGA DOM",
        """<div class="diag-box slate">
          <div class="diag-box-title">Parent Teratas: <code>&lt;main&gt;</code></div>
          <div class="diag-grid-2" style="margin-top:5pt">
            <div class="diag-box"><code>&lt;h1&gt;</code> (Child dari main, Sibling ul)</div>
            <div class="diag-box green"><code>&lt;ul&gt;</code> (Child dari main)<br>
              <div class="diag-grid-2" style="margin-top:4pt">
                <div class="diag-box amber"><code>&lt;li&gt;</code> HTML</div>
                <div class="diag-box amber"><code>&lt;li&gt;</code> CSS</div>
              </div>
            </div>
          </div>
        </div>""",
        "Gambar: Diagram silsilah pohon DOM yang memperlihatkan hubungan Parent (&lt;main&gt;/&lt;ul&gt;), Child (&lt;li&gt;), dan Sibling."
    ))

    parts.append(sec("sec-4-5", "4.5 Kesalahan Umum &amp; Best Practice Penulisan Kode"))
    parts.append(def_alinea([
        "Agar dokumen HTML-mu bersih dari tata letak berantakan sekaligus enak dibaca oleh anggota tim lain, dua hal yang wajib diwaspadai di tahap anatomi adalah persilangan batas pembungkus antar-tag dan penempatan tag visual di zona yang salah.",
    ]))
    parts.append(callout("danger", "Kesalahan Klasik: Tumpang Tindih Tag &amp; Salah Zona &lt;head&gt;", """<ul>
      <li><b>Mismatched Nesting:</b> Tag yang dibuka lebih dulu wajib ditutup terakhir. Hindari <code>&lt;p&gt;&lt;strong&gt;tebal&lt;/p&gt;&lt;/strong&gt;</code>; tulis bersarang rapi <code>&lt;p&gt;&lt;strong&gt;tebal&lt;/strong&gt;&lt;/p&gt;</code>.</li>
      <li><b>Menaruh Konten Visual di &lt;head&gt;:</b> Jangan meletakkan <code>&lt;h1&gt;</code> atau gambar di dalam <code>&lt;head&gt;</code>; semua konten yang tampak wajib masuk ke <code>&lt;body&gt;</code>.</li>
    </ul>"""))
    parts.append(callout("best", "Best Practice: Indentasi Rapi &amp; Huruf Kecil Penuh", "Gunakan indentasi (2 atau 4 spasi) pada tiap level elemen anak supaya hubungan <i>parent–child</i> langsung terlihat sekilas, dan tulis seluruh nama tag maupun atribut dengan huruf kecil (<code>&lt;body&gt;</code>, bukan <code>&lt;BODY&gt;</code>)."))

    parts.append(ringkasan_bab(4, [
        "<code>&lt;!DOCTYPE html&gt;</code> memastikan browser memakai mode standar HTML5 modern.",
        "Tiga zona inti HTML meliputi <code>&lt;html lang=\"id\"&gt;</code> (induk), <code>&lt;head&gt;</code> (otak metadata), dan <code>&lt;body&gt;</code> (tubuh visual).",
        "<b>DOM</b> memandang setiap elemen sebagai pohon keluarga dengan peran <i>Parent</i>, <i>Child</i>, dan <i>Sibling</i>."
    ]))
    parts.append(latihan_bab(4, [
        "Apa perbedaan antara isi di dalam elemen <code>&lt;head&gt;</code> dan isi di dalam elemen <code>&lt;body&gt;</code>?",
        "Pada struktur <code>&lt;body&gt;&lt;div&gt;&lt;h2&gt;Judul&lt;/h2&gt;&lt;p&gt;Teks&lt;/p&gt;&lt;/div&gt;&lt;/body&gt;</code>, tentukan hubungan <code>&lt;div&gt;</code> terhadap <code>&lt;body&gt;</code> serta <code>&lt;h2&gt;</code> terhadap <code>&lt;p&gt;</code>!",
        "Tantangan manual: buat <code>silsilah.html</code> tanpa shortcut Emmet sedalam 4 generasi (<i>Grandparent &rarr; Parent &rarr; Child &rarr; Grandchild</i>) lengkap dengan komentar penjelas."
    ], "Bangun halaman <b>Profil Tim Pengembang Web</b> memakai <code>&lt;!DOCTYPE html&gt;</code>, atribut <code>lang=\"id\"</code>, minimal 2 elemen induk serta 3 elemen anak bersaudara kandung di dalam <code>&lt;body&gt;</code> tanpa tumpang tindih tag, lalu uji via Live Server."))
    parts.append(chapter_close())

    # ==================== BAB 5 ====================
    parts.append(chapter_open(
        5,
        "Head Element &amp; Metadata untuk SEO",
        [
            "Setelah menguasai anatomi besar dokumen web, sekarang kita masuk ke ruang kendali paling penting di balik layar, yaitu elemen <code>&lt;head&gt;</code>. Semua instruksi di sini tidak tampil di area konten putih, namun menentukan bagaimana tab browser menamai situsmu, bagaimana mesin pencari Google merangkum halamanmu, dan bagaimana layar ponsel menyesuaikan skalanya."
        ]
    ))

    parts.append(sec("sec-5-1", "5.1 Judul Halaman lewat Tag &lt;title&gt;"))
    parts.append(def_alinea([
        "Sebagaimana setiap buku memerlukan judul sampul dan tiap toko memasang papan nama di pinggir jalan raya, halaman web juga membutuhkan penanda identitas di dalam <code>&lt;head&gt;</code>. Fungsi itulah yang dijalankan oleh tag <code>&lt;title&gt;</code>—yakni elemen wajib pemberi judul resmi halaman yang tampil pada tab jendela browser sekaligus menjadi tautan judul biru utama di hasil pencarian Google.",
    ]))
    parts.append(code_box(
        "HTML: Memberi judul resmi Permata di dalam &lt;head&gt;",
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n    <meta charset="UTF-8">\n    <meta name="viewport" content="width=device-width, initial-scale=1.0">\n    <title>Permata</title>\n</head>\n<body>\n    <!-- Konten tubuh halaman berada di sini -->\n</body>\n</html>'
    ))
    parts.append(ss_fig("ss_05_01_title.png", "Screenshot: Tampilan judul halaman &lt;title&gt; bertuliskan Permata pada bilah tab Google Chrome.", max_h="31mm"))
    parts.append(callout("warn", "Hindari Judul Kosong atau Terlalu Panjang", "Jangan menulis lebih dari satu <code>&lt;title&gt;</code> atau membiarkannya kosong (browser akan memajang alamat file panjang di tab). Batasi panjangnya sekitar <b>50–60 karakter</b> agar tidak terpotong titik-titik di Google."))

    parts.append(sec("sec-5-2", "5.2 Mengatur Charset UTF-8 &amp; Meta Description untuk SEO"))
    parts.append(def_alinea([
        "Supaya huruf internasional, simbol mata uang, hingga emoji tidak pecah menjadi kotak-kotak aneh di browser sekaligus ringkasan halamanmu tampak menarik di hasil pencarian Google, ada dua tag <code>&lt;meta&gt;</code> yang bekerja beriringan. Pertama, <code>&lt;meta charset=\"UTF-8\"&gt;</code> berperan layaknya mesin penerjemah karakter universal, sedangkan <code>&lt;meta name=\"description\" content=\"...\"&gt;</code> bekerja ibarat sinopsis di belakang sampul buku untuk dibaca Google dan calon pengunjung.",
    ]))
    parts.append(code_box(
        "HTML: Menetapkan pengodean UTF-8 dan ringkasan deskripsi SEO",
        '<head>\n    <meta charset="UTF-8">\n    <meta name="description" content="Panduan belajar HTML dasar untuk pemula langkah demi langkah.">\n    <title>Belajar HTML Dasar | PERMATA</title>\n</head>',
        "Usahakan deskripsi SEO ringkas dan padat di rentang <b>120–160 karakter</b> agar tidak terpotong di halaman hasil pencarian."
    ))

    parts.append(sec("sec-5-3", "5.3 Web Mobile-Friendly dengan Viewport Meta"))
    parts.append(def_alinea([
        "Bayangkan mencoba menyelipkan foto cetak ukuran besar ke dalam bingkai mini dompet—tentu terlipat atau harus dilihat memakai kaca pembesar. Masalah serupa terjadi bila situs dibuka di layar HP tanpa bantuan <i>viewport meta</i>, yakni instruksi agar browser ponsel otomatis menyetarakan skala lebar tampilan halaman dengan lebar fisik layar perangkat.",
    ]))
    parts.append(code_box(
        "HTML: Tag wajib agar tampilan web responsif di layar ponsel",
        '<meta name="viewport" content="width=device-width, initial-scale=1.0">'
    ))

    parts.append(sec("sec-5-4", "5.4 Memasang Favicon Website"))
    parts.append(def_alinea([
        "Ketika puluhan tab browser terbuka berdampingan, ikon mungil di sebelah kiri nama tab membantu pengunjung langsung mengenali situsmu—ikon mini tab dan daftar markah buku ini disebut favicon (<i>Favorite Icon</i>) yang dipasang memakai tag <code>&lt;link rel=\"icon\"&gt;</code> di dalam <code>&lt;head&gt;</code>.",
    ]))
    parts.append(code_box(
        "HTML: Menyematkan ikon tab (favicon) pada website",
        '<link rel="icon" type="image/x-icon" href="images/favicon.ico">'
    ))

    parts.append(ringkasan_bab(5, [
        "<code>&lt;title&gt;</code> menamai tab browser dan tautan Google; <code>charset=\"UTF-8\"</code> menjaga teks &amp; emoji utuh.",
        "<code>description</code> menjadi sinopsis SEO, <code>viewport</code> menyesuaikan layar ponsel, dan <code>rel=\"icon\"</code> memasang favicon."
    ]))
    parts.append(latihan_bab(5, [
        "Apa dampaknya bila <code>&lt;meta charset=\"UTF-8\"&gt;</code> tidak dipasang saat halaman memuat simbol atau emoji?",
        "Tag apa di <code>&lt;head&gt;</code> yang menjadi sinopsis hasil Google serta pengatur skala layar ponsel?"
    ], "Lengkapi satu berkas HTML dengan tag <code>&lt;head&gt;</code> berisi <code>charset</code> UTF-8, <code>viewport</code>, <code>description</code> &le;150 karakter, dan <code>&lt;title&gt;</code>."))
    parts.append(chapter_close())

    return "\n".join(parts)
