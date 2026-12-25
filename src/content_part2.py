"""Chapters 6-10 for BUKU AJAR HTML PERMATA (Mentor & Senior Engineer edition)."""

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
    term_box,
)


def build_bab_6_to_10() -> str:
    parts = []

    # ==================== BAB 6 ====================
    parts.append(chapter_open(
        6,
        "Format Teks Semantik &amp; Perilaku Block vs Inline",
        [
            "Sekarang kita masuk ke wilayah yang paling sering dilihat pengunjung website: isi di dalam tag <code>&lt;body&gt;</code>. Di bab ini kamu tidak sekadar belajar menebalkan atau membesarkan huruf, melainkan menyusun teks dengan makna yang jelas (<i>semantik</i>) sekaligus memahami mengapa ada elemen yang otomatis turun baris baru sementara elemen lain sejajar di satu baris."
        ]
    ))

    parts.append(sec("sec-6-1", "6.1 Hierarki Judul dengan Heading &lt;h1&gt; - &lt;h6&gt;"))
    parts.append(def_alinea([
        "Bayangkan membaca halaman depan koran tanpa ukuran judul yang terstruktur: pembacanya bingung mana berita utama dan mana subtopik kecilnya. Untuk membangun silsilah judul yang teratur di halaman web, HTML menyediakan enam tingkat heading dari <code>&lt;h1&gt;</code> sebagai tajuk paling penting hingga <code>&lt;h6&gt;</code> sebagai subbagian terdalam, di mana semakin kecil angkanya berarti semakin tinggi derajat kepentingannya.",
    ]))
    parts.append(code_box(
        "HTML: Menyusun tiga tingkat heading berurutan",
        '<h1>Belajar Web Development</h1>\n<h2>Mengenal HTML dasar</h2>\n<h3>Memahami tag heading</h3>'
    ))
    parts.append(ss_fig("ss_06_01_heading.png", "Screenshot: Hasil render tingkat heading &lt;h1&gt;, &lt;h2&gt;, dan &lt;h3&gt; di browser."))
    parts.append(callout("warn", "Aturan Emas Hierarki Heading (Jangan Asal Pilih Ukuran!)", "Pertama, idealnya cukup pasang <b>satu <code>&lt;h1&gt;</code></b> sebagai judul utama di tiap halaman. Kedua, jangan melompat acak dari <code>&lt;h1&gt;</code> langsung ke <code>&lt;h4&gt;</code> hanya karena ingin huruf lebih kecil—gunakan urutan bertahap (<code>h1</code> &rarr; <code>h2</code> &rarr; <code>h3</code>), lalu atur besar-kecil huruf memakai CSS kelak."))

    parts.append(sec("sec-6-2", "6.2 Paragraf &lt;p&gt;, Garis Pemisah &lt;hr&gt;, &amp; Baris Baru &lt;br&gt;"))
    parts.append(def_alinea([
        "Pemula kerap heran ketika menekan Enter lima kali dan spasi sepuluh kali di file HTML, lalu di Chrome semua kata tetap menyatu menjadi satu baris rapat. Perilaku bawaan browser memang meringkas spasi serta Enter berlebih (<i>whitespace collapsing</i>), sehingga kita memakai <code>&lt;p&gt;</code> untuk membungkus satu paragraf utuh berjarak, <code>&lt;br&gt;</code> (<i>line break</i>) untuk memaksa turun tepat satu baris rapat di dalam paragraf, serta tag tunggal <code>&lt;hr&gt;</code> (<i>horizontal rule</i>) untuk menarik garis pembatas pergantian topik.",
    ]))
    parts.append(code_box(
        "HTML: Memadukan paragraf &lt;p&gt;, jeda baris &lt;br&gt;, dan garis topik &lt;hr&gt;",
        '<p>Paragraf pembuka tentang agenda kelas HTML hari ini.</p>\n<hr>\n<p>\n    Hari ini saya belajar coding HTML.<br>\n    Dan ini baris baru setelah tag &lt;br&gt;.\n</p>',
        "Tag <code>&lt;hr&gt;</code> dan <code>&lt;br&gt;</code> termasuk tag tunggal (<i>void elements</i>) sehingga tidak memakai <code>&lt;/hr&gt;</code> maupun <code>&lt;/br&gt;</code>."
    ))
    parts.append(ss_fig("ss_06_02_paragraf_br.png", "Screenshot: Tampilan paragraf &lt;p&gt; dengan perpindahan baris rapat memakai &lt;br&gt;."))

    parts.append(sec("sec-6-3", "6.3 Tag Penekanan Semantik: &lt;strong&gt;, &lt;em&gt;, &lt;mark&gt;, &lt;code&gt;, &lt;pre&gt;"))
    parts.append(def_alinea([
        "Mengapa HTML5 lebih menyukai <code>&lt;strong&gt;</code> dibanding tag lawas <code>&lt;b&gt;</code> padahal di layar sama-sama tampil tebal? Rahasianya ada pada pembaca layar (<i>screen reader</i>) milik teman tunanetra dan robot mesin pencari: tag semantik memberi tahu makna di balik huruf—<code>&lt;strong&gt;</code> menandai peringatan penting, <code>&lt;em&gt;</code> memberi penekanan nada bicara, <code>&lt;mark&gt;</code> menyorot kata bagai stabilo kuning, <code>&lt;code&gt;</code> membungkus potongan sintaks sebaris, dan <code>&lt;pre&gt;</code> mempertahankan spasi serta Enter apa adanya.",
        "Sementara itu, bila kamu perlu menuliskan kutipan pernyataan panjang milik tokoh atau buku rujukan secara terpisah, HTML juga menyiapkan blok <code>&lt;blockquote&gt;</code> agar kutipan tersebut menjorok ke dalam dengan rapi."
    ]))
    parts.append(code_box(
        "HTML: Penerapan &lt;strong&gt;, &lt;em&gt;, &lt;mark&gt;, &lt;code&gt;, &lt;blockquote&gt;, dan &lt;pre&gt;",
        '<p>Harap diingat, kamu <strong>wajib</strong> menutup setiap tag berpasangan.</p>\n<p>Dia berkata, <em>"Saya sangat menyukai buku HTML ini!"</em></p>\n<p>Ujian praktik dimulai pukul <mark>08.00 WIB</mark> menggunakan tag <code>&lt;h1&gt;</code>.</p>\n<blockquote>Belajar pemrograman seperti belajar bersepeda: jatuh di awal itu wajar.</blockquote>\n<pre>\nfunction haloPermata() {\n    echo "Selamat Datang di Komunitas Permata!";\n}\n</pre>',
        allow_break=True
    ))
    parts.append(ss_fig("ss_06_03_semantik.png", "Screenshot: Hasil render teks tebal &lt;strong&gt;, miring &lt;em&gt;, inline &lt;code&gt;, serta blok spasi tetap &lt;pre&gt;."))

    parts.append(sec("sec-6-4", "6.4 Aturan Perilaku Elemen Block vs Inline (&lt;div&gt; vs &lt;span&gt;)"))
    parts.append(def_alinea([
        "Pernah bertanya-tanya mengapa menaruh dua tag <code>&lt;p&gt;</code> membuat kalimat kedua langsung turun ke bawah, sedangkan menaruh dua tag <code>&lt;strong&gt;</code> membuat keduanya duduk berdampingan? Seluruh tag tampilan di dalam <code>&lt;body&gt;</code> terbagi ke dua keluarga besar tata letak: elemen block (seperti <code>&lt;h1&gt;</code>, <code>&lt;p&gt;</code>, <code>&lt;div&gt;</code>, <code>&lt;ul&gt;</code>) selalu mengklaim satu baris penuh dari kiri ke kanan, sedangkan elemen inline (seperti <code>&lt;strong&gt;</code>, <code>&lt;em&gt;</code>, <code>&lt;a&gt;</code>, <code>&lt;span&gt;</code>) hanya memakai ruang selebar teksnya tanpa memutus baris.",
    ]))
    parts.append(code_box(
        "HTML: Melihat jelas perbedaan kotak Block (&lt;div&gt;/&lt;p&gt;) vs Inline (&lt;span&gt;)",
        '<!-- Atribut style hanya dipakai sementara untuk memvisualkan batas kotaknya -->\n<div style="border: 1px solid blue;">Kotak DIV 1 (Block: menguasai selebar baris penuh)</div>\n<p style="border: 1px solid navy;">Paragraf P (Block: otomatis turun ke baris baru)</p>\n\n<span style="border: 1px solid green;">SPAN Pertama (Inline)</span>\n<span style="border: 1px solid red;">SPAN Kedua (tetap sebaris di sampingnya!)</span>'
    ))
    parts.append(ss_fig("ss_06_04_block_inline.png", "Screenshot: Pembuktian visual garis tepi elemen Block yang selebar halaman vs Inline yang cuma selebar isi."))
    parts.append(diag_fig(
        "PERILAKU ELEMEN BLOCK VS INLINE",
        """<div class="diag-grid-2">
          <div class="diag-box"><div class="diag-box-title">Block Element</div>Lebar penuh kiri ke kanan &rarr; turun baris baru<br>Contoh: <code>&lt;h1&gt;</code>, <code>&lt;p&gt;</code>, <code>&lt;ul&gt;</code>, <code>&lt;div&gt;</code></div>
          <div class="diag-box green"><div class="diag-box-title">Inline Element</div>Hanya selebar teksnya &rarr; sejajar sebaris<br>Contoh: <code>&lt;strong&gt;</code>, <code>&lt;em&gt;</code>, <code>&lt;a&gt;</code>, <code>&lt;span&gt;</code></div>
        </div>""",
        "Gambar: Ringkasan sifat tata letak elemen Block (mengisi satu baris penuh) dan Inline (mengalir sebaris)."
    ))

    parts.append(ringkasan_bab(6, [
        "Gunakan <code>&lt;h1&gt;</code>–<code>&lt;h6&gt;</code> secara berurutan untuk menandai hierarki topik, bukan semata mengatur ukuran huruf.",
        "<code>&lt;p&gt;</code> membungkus paragraf penuh, <code>&lt;br&gt;</code> memaksa turun sebaris rapat, dan <code>&lt;hr&gt;</code> memisahkan pergantian tema.",
        "Utamakan tag semantik (<code>&lt;strong&gt;</code>, <code>&lt;em&gt;</code>, <code>&lt;mark&gt;</code>, <code>&lt;blockquote&gt;</code>) dan pahami perbedaan perilaku ruang elemen <i>block</i> vs <i>inline</i>."
    ]))
    parts.append(latihan_bab(6, [
        "Mengapa sebaiknya tidak melompati tingkat heading dari <code>&lt;h1&gt;</code> langsung ke <code>&lt;h5&gt;</code>?",
        "Sebutkan tiga elemen berkarakter <i>block</i> dan tiga elemen berkarakter <i>inline</i>, lalu jelaskan cara membuktikannya di browser!"
    ], "Buat halaman bertema <b>Puisi &amp; Kutipan Favorit</b> memakai satu <code>&lt;h1&gt;</code>, tag <code>&lt;pre&gt;</code> untuk bait berspasi tetap, <code>&lt;hr&gt;</code> pemisah bagian, <code>&lt;mark&gt;</code> pada kata kunci, serta <code>&lt;blockquote&gt;</code> di bawahnya."))
    parts.append(chapter_close())

    # ==================== BAB 7 ====================
    parts.append(chapter_open(
        7,
        "Mengelola Daftar (List), Nested List &amp; Karakter Khusus",
        [
            "Dari menu restoran, daftar belanja pasar, hingga langkah tutorial instalasi aplikasi, manusia sangat bergantung pada daftar terstruktur agar informasi mudah dipindai. Di bab ini kita mempelajari daftar biasa, daftar bertingkat (<i>nested list</i>), daftar istilah kamus, serta kode karakter khusus agar simbol teknis tampil utuh tanpa dikira tag HTML."
        ]
    ))

    parts.append(sec("sec-7-1", "7.1 Daftar Tak Berurutan (&lt;ul&gt;) dan Berurutan (&lt;ol&gt;)"))
    parts.append(def_alinea([
        "Sebelum mengetik satu butir pun, tanyakan dahulu pada dirimu: apakah urutan daftar ini akan merusak makna bila diacak? Ketika urutannya bebas bertukar—seperti daftar bahan masakan atau hobi—pakai wadah tak berurutan <code>&lt;ul&gt;</code> (<i>Unordered List</i>) berpenanda bulatan; sebaliknya ketika urutan harus patuh langkah demi langkah—seperti resep masak atau peringkat lomba—pakai wadah berurutan <code>&lt;ol&gt;</code> (<i>Ordered List</i>) agar angka 1, 2, 3 muncul otomatis pada setiap anak <code>&lt;li&gt;</code> (<i>List Item</i>).",
    ]))
    parts.append(code_box(
        "HTML: Perbandingan daftar tak berurutan &lt;ul&gt; dan berurutan &lt;ol&gt;",
        '<h3>Daftar Belanja Pasar (Urutan Bebas):</h3>\n<ul>\n    <li>Bawang Merah</li>\n    <li>Cabai Rawit</li>\n    <li>Minyak Goreng</li>\n</ul>\n\n<h3>Langkah Memasak Mie Instan (Urutan Wajib):</h3>\n<ol>\n    <li>Rebus air hingga mendidih.</li>\n    <li>Masukkan mie ke dalam air panas.</li>\n    <li>Campurkan bumbu di piring lalu sajikan.</li>\n</ol>'
    ))
    parts.append(ss_fig("ss_07_01_ul.png", "Screenshot: Hasil render daftar berpoin bulat menggunakan tag &lt;ul&gt; dan &lt;li&gt;."))
    parts.append(ss_fig("ss_07_02_ol.png", "Screenshot: Hasil render daftar bernomor otomatis menggunakan tag &lt;ol&gt; dan &lt;li&gt;."))

    parts.append(sec("sec-7-2", "7.2 Daftar Bersarang (Nested List) &amp; Daftar Istilah (&lt;dl&gt;)"))
    parts.append(def_alinea([
        "Pada halaman situs sungguhan seperti menu kategori produk atau sub-daftar materi pelajaran, kita kerap butuh menaruh sub-daftar di dalam sebuah item daftar—teknik menyisipkan <code>&lt;ul&gt;</code> atau <code>&lt;ol&gt;</code> baru ke dalam tag induk <code>&lt;li&gt;</code> inilah yang dikenal sebagai daftar bersarang (<i>nested list</i>). Sementara itu, saat kamu perlu menampilkan pasangan kata kunci beserta definisinya (seperti glosarium atau lembar FAQ), HTML menyediakan daftar istilah <code>&lt;dl&gt;</code> (<i>Description List</i>) berisi <code>&lt;dt&gt;</code> untuk nama istilah dan <code>&lt;dd&gt;</code> untuk penjabarannya.",
    ]))
    parts.append(code_box(
        "HTML: Menyusun Nested List yang sah di dalam tag &lt;li&gt;",
        '<h3>Kurikulum Belajar Web:</h3>\n<ul>\n  <li>Fondasi Tampilan\n    <ul>\n      <li>HTML5 Struktur Halaman</li>\n      <li>CSS Tata Letak &amp; Warna</li>\n    </ul>\n  </li>\n  <li>Logika &amp; Server\n    <ul>\n      <li>JavaScript Interaktif</li>\n      <li>PHP &amp; Database MySQL</li>\n    </ul>\n  </li>\n</ul>'
    ))
    parts.append(ss_fig("ss_07_nested_list.png", "Screenshot: Tampilan Nested List bertingkat (sub-butir otomatis menjorok) di browser."))
    parts.append(code_box(
        "HTML: Daftar istilah &lt;dl&gt;, &lt;dt&gt;, dan &lt;dd&gt; untuk glosarium atau FAQ",
        '<h3>Kamus Mini Istilah Web:</h3>\n<dl>\n  <dt>Browser</dt>\n  <dd>Program pembaca dan penampil kode HTML di layar pengguna.</dd>\n  <dt>Live Server</dt>\n  <dd>Server lokal penyegar otomatis tab Chrome tiap kali kode disimpan.</dd>\n</dl>'
    ))
    parts.append(callout("warn", "Aturan Bersarang Wajib di Nested List", "Selalu letakkan sub-daftar <code>&lt;ul&gt;</code> atau <code>&lt;ol&gt;</code> <b>di dalam</b> pembungkus <code>&lt;li&gt;...&lt;/li&gt;</code> milik induknya (sebelum tag penutup <code>&lt;/li&gt;</code>), jangan pernah menaruh <code>&lt;ul&gt;</code> atau <code>&lt;ol&gt;</code> tepat di antara dua <code>&lt;/li&gt;</code> dan <code>&lt;li&gt;</code>."))

    parts.append(sec("sec-7-3", "7.3 Karakter Khusus dan Simbol Aman (HTML Entities)"))
    parts.append(def_alinea([
        "Apa yang bakal terjadi jika kamu menulis kalimat tutorial <code>&quot;Gunakan tag &lt;p&gt; untuk membuat paragraf&quot;</code> langsung di kode HTML? Browser langsung mengira <code>&lt;p&gt;</code> adalah perintah membuka paragraf sungguhan alih-alih sekadar teks huruf! Supaya kurung siku, lambang hak cipta, ataupun simbol mata uang tampil persis sebagai karakter aman di layar, HTML menyediakan kode entitas (<i>HTML Entities</i>) berawalan ampersand <code>&amp;</code> dan berakhiran titik koma <code>;</code>.",
    ]))
    parts.append(table_box(
        ["Simbol", "Kode Entitas HTML", "Kegunaan Umum"],
        [
            ["<code>&lt;</code> dan <code>&gt;</code>", "<code>&amp;lt;</code> &nbsp;|&nbsp; <code>&amp;gt;</code>", "Menulis kurung siku kode tanpa dianggap tag HTML"],
            ["<code>&amp;</code>", "<code>&amp;amp;</code>", "Menampilkan simbol &ldquo;dan&rdquo; secara valid"],
            ["<code>&copy;</code> &bull; <code>&reg;</code>", "<code>&amp;copy;</code> &nbsp;|&nbsp; <code>&amp;reg;</code>", "Lambang hak cipta &amp; merek terdaftar di kaki halaman"],
            ["<code>&quot;</code>", "<code>&amp;quot;</code>", "Menulis tanda kutip ganda aman di dalam nilai atribut"],
            ["Spasi anti-putus", "<code>&amp;nbsp;</code>", "Menjaga dua kata/satuan (semisal <code>Rp&amp;nbsp;50.000</code>) tidak terputus ganti baris"],
        ],
        ["22%", "34%", "44%"]
    ))
    parts.append(code_box(
        "HTML: Mencetak simbol teknis &amp; hak cipta secara aman di browser",
        '<p>Untuk membuat paragraf di HTML, kita memakai tag <code>&amp;lt;p&amp;gt;</code>.</p>\n<p>Harga buku cetak khusus pelajar: Rp&amp;nbsp;50.000 (Stok &amp;gt; 10 buah).</p>\n<p>&amp;copy; 2026 Komunitas Permata &amp;amp; Sahabat Pemula Web.</p>'
    ))

    parts.append(ringkasan_bab(7, [
        "Gunakan <code>&lt;ul&gt;</code> untuk daftar berpoin tak berurutan dan <code>&lt;ol&gt;</code> untuk langkah bernomor urut, masing-masing berisi <code>&lt;li&gt;</code>.",
        "<i>Nested list</i> menempatkan sub-daftar di dalam <code>&lt;li&gt;</code> induknya, sementara <code>&lt;dl&gt;</code>/<code>&lt;dt&gt;</code>/<code>&lt;dd&gt;</code> menyusun kamus istilah.",
        "<b>HTML Entities</b> (seperti <code>&amp;lt;</code>, <code>&amp;gt;</code>, <code>&amp;amp;</code>, <code>&amp;copy;</code>, <code>&amp;nbsp;</code>) mencegah browser salah mengartikan karakter khusus sebagai tag."
    ]))
    parts.append(latihan_bab(7, [
        "Di bagian mana kita harus menutup <code>&lt;/li&gt;</code> apabila di dalam item tersebut terdapat sebuah sub-daftar <code>&lt;ul&gt;</code>?",
        "Tuliskan kode HTML lengkap untuk menampilkan kalimat literal <code>Simbol &lt;strong&gt; &amp; &lt;em&gt; sangat berguna</code> di browser!"
    ], "Buat halaman <b>Menu &amp; Panduan Kafe</b> yang memuat <i>nested list</i> kategori minuman (Kopi &rarr; Espresso, Latte; Non-Kopi &rarr; Matcha, Cokelat) serta daftar istilah penyajian memakai <code>&lt;dl&gt;</code> dan harga pakai <code>Rp&amp;nbsp;25.000</code>."))
    parts.append(chapter_close())

    # ==================== BAB 8 ====================
    parts.append(chapter_open(
        8,
        "Navigasi Hyperlink, Jalur Folder (Path), &amp; Button",
        [
            "Tanpa kemampuan melompat antardokumen, internet hanyalah jutaan lembar kertas bisu yang terpisah-pisah. Di bab ini kita menguasai penggerak utama web bernama <b>Hyperlink</b> (<code>&lt;a&gt;</code>), membedah teka-teki jalur folder <code>./</code> dan <code>../</code> yang kerap membingungkan pemula, serta membedakan peran tautan dengan tombol aksi <b>Button</b>."
        ]
    ))

    parts.append(sec("sec-8-1", "8.1 Menghubungkan Halaman lewat Tag Anchor (&lt;a&gt;)"))
    parts.append(def_alinea([
        "Anggaplah teks atau gambar bertaut di website layaknya pintu ajaib yang menghubungkan satu ruangan ke ruangan lainnya hanya dengan satu klik. Di HTML, peran pintu penghubung itu dimainkan oleh tag anchor <code>&lt;a&gt;</code> bersama atribut wajib <code>href</code> (<i>hypertext reference</i>) sebagai penunjuk alamat sasaran—mulai dari situs eksternal di internet, halaman lain di proyek sendiri, lompatan ID di halaman yang sama, hingga memicu aplikasi email lewat <code>mailto:</code>.",
    ]))
    parts.append(code_box(
        "HTML: Jenis tautan &lt;a&gt; (eksternal, internal, anchor, dan email)",
        '<!-- 1. Link Eksternal -->\n<p>Kunjungi situs resmi <a href="https://permatauimadura.com">Permata UI Madura</a> untuk info lebih lanjut.</p>\n\n<!-- 2. Link Internal -->\n<p>Pelajari profil kami di halaman <a href="profil.html">Profil Saya</a>.</p>\n\n<!-- 3. Anchor Link pada halaman yang sama + Mailto -->\n<p>Langsung lompat ke <a href="#faq">FAQ</a> atau <a href="mailto:halo@permata.id">Kirim Email</a>.</p>'
    ))
    parts.append(ss_fig("ss_08_01_tiga_link.png", "Screenshot: Hasil render tiga jenis tautan (eksternal, internal, dan lompat ID anchor) di browser."))

    parts.append(sec("sec-8-2", "8.2 Atribut href, target=&quot;_blank&quot;, rel, dan download"))
    parts.append(def_alinea([
        "Saat mengarahkan pengunjung keluar ke website lain, membiarkan tab asal tertimpa alamat baru sering membuat mereka lupa jalan kembali ke halamanmu. Supaya alamat tujuan terbuka rapi di tab terpisah, tambahkan <code>target=\"_blank\"</code> dibarengi tameng privasi <code>rel=\"noopener noreferrer\"</code> guna memutus akses kendali tab baru terhadap halaman asalmu, sedangkan atribut <code>download</code> langsung mengunduh berkas panduan PDF atau arsip ZIP ke folder unduhan pengunjung.",
    ]))
    parts.append(code_box(
        "HTML: Membuka tab baru secara aman dan memicu unduhan langsung",
        '<a href="dokumen-panduan.pdf" target="_blank" rel="noopener noreferrer">Unduh PDF (Tab Baru Aman)</a>\n<a href="aplikasi.zip" download="paket-latihan-html.zip">Unduh Aplikasi</a>',
        "Nilai di dalam <code>download=\"...\"</code> bersifat opsional jika kamu ingin menyarankan nama file saat diunduh oleh browser pengguna."
    ))
    parts.append(ss_fig("ss_08_02_target_download.png", "Screenshot: Tampilan tautan Unduh PDF (target _blank) dan Unduh Aplikasi (atribut download)."))

    parts.append(sec("sec-8-3", "8.3 Memahami Peta Jalur Folder: Absolute vs Relative Path (../)"))
    parts.append(def_alinea([
        "Sebagian besar kasus foto pecah atau tautan mati (<i>404 Not Found</i>) pada proyek pemula berasal dari salah menuliskan jalur folder di <code>href</code> atau <code>src</code>. Pembedanya sederhana: gunakan <i>absolute path</i> lengkap berawalan <code>https://</code> hanya bila menunjuk situs milik orang lain di internet, sementara untuk menautkan file atau gambar di dalam folder proyekmu sendiri wajib memakai <i>relative path</i> berpedoman pada posisi file yang sedang mengetik kode saat ini.",
        "Membaca jalur relatif sebenarnya persis seperti memberi petunjuk arah keluar rumah: menulis langsung <code>kontak.html</code> atau <code>./kontak.html</code> berarti file berada di folder yang sama; menulis <code>images/foto.jpg</code> berarti masuk ke subfolder; sedangkan menulis <code>../index.html</code> menggunakan titik dua-kali berarti naik satu tingkat keluar menuju folder induk di atasnya."
    ]))
    parts.append(term_box(
        "Peta Contoh Folder Proyek &amp; Cara Memanggilnya",
        "proyek-web/\n├── index.html        -> href=\"halaman/profil.html\"\n├── images/\n│   └── logo.png      -> (dari index)  src=\"images/logo.png\"\n└── halaman/\n    └── profil.html   -> ke beranda:  href=\"../index.html\"\n                      -> ambil logo:  src=\"../images/logo.png\""
    ))
    parts.append(diag_fig(
        "ABSOLUTE PATH VS RELATIVE PATH",
        """<div class="diag-grid-2">
          <div class="diag-box amber"><div class="diag-box-title">Absolute Path (Eksternal)</div>URL utuh lengkap protokol:<br><code>https://permatauimadura.com</code></div>
          <div class="diag-box green"><div class="diag-box-title">Relative Path (Internal)</div>Masuk: <code>images/logo.png</code><br>Naik folder: <code>../index.html</code></div>
        </div>""",
        "Gambar: Aturan praktis memilih Absolute Path vs Relative Path lengkap beserta navigasi naik-turun folder."
    ))

    parts.append(sec("sec-8-4", "8.4 Navigasi Lompat Satu Halaman dengan ID Anchor"))
    parts.append(def_alinea([
        "Bayangkan membaca halaman syarat layanan panjang ke bawah tanpa daftar pintasan sama sekali—jarimu bakal pegal menggulir layar. Kamu bisa memasang jembatan lompat instan di dalam halaman yang sama cukup dengan menempelkan atribut penanda unik <code>id</code> (tanpa spasi dan jangan diawali angka) ke bagian sasaran, lalu mengisi atribut <code>href</code> tautan menu dengan nama <code>id</code> tersebut didahului tanda pagar (<code>#</code>).",
    ]))
    parts.append(code_box(
        "HTML: Melompat instan ke bagian kontak lewat #bagian-kontak",
        '<!-- Tombol Menu Atas -->\n<a href="#bagian-kontak">Langsung Lompat ke Kontak</a>\n\n<!-- Jarak Konten Panjang -->\n<div style="height: 1000px;"></div>\n\n<!-- Bagian Sasaran di Bawah -->\n<h2 id="bagian-kontak">Kontak Kami</h2>\n<p>Hubungi kami di permata@kampus.ac.id</p>'
    ))
    parts.append(ss_fig("ss_08_04_id_anchor.png", "Screenshot: Navigasi satu halaman dengan ID Anchor #bagian-kontak yang langsung melompat ke bagian Kontak Kami."))

    parts.append(sec("sec-8-5", "8.5 Tag &lt;button&gt;, Variasi type, &amp; Atribut Identitasnya"))
    parts.append(def_alinea([
        "Pemula sering tertukar kapan memakai <code>&lt;a&gt;</code> dan kapan memakai <code>&lt;button&gt;</code> karena kelak CSS bisa membuat keduanya tampak mirip. Pegang aturan emas arsitek web berikut: pakai <code>&lt;a&gt;</code> bila mengklik akan memindahkan pengguna ke halaman atau alamat URL lain, sedangkan pakai <code>&lt;button&gt;</code> bila mengklik akan memicu sebuah aksi perintah—seperti mengirim atau mengosongkan isi formulir.",
        "Di dalam elemen formulir, sifat bawaan <code>&lt;button&gt;</code> tanpa atribut <code>type</code> adalah otomatis menjadi tombol pengirim (<code>submit</code>), sehingga kamu wajib menulis tegas <code>type=\"submit\"</code> (kirim), <code>type=\"reset\"</code> (kosongkan kembali), atau <code>type=\"button\"</code> (tombol biasa untuk JavaScript). Tambahkan <code>disabled</code> untuk mengunci tombol sementara, serta pasangan <code>name</code> dan <code>value</code> bila dua tombol submit perlu dibedakan oleh server."
    ]))
    parts.append(code_box(
        "HTML: Membuat tombol dasar, variasi type, dan tombol disabled",
        '<!-- 1. Tombol dasar -->\n<button type="button">Klik Saya</button>\n\n<!-- 2. Tiga jenis type di dalam form -->\n<form>\n    <label for="nama">Nama:</label>\n    <input type="text" id="nama" name="nama">\n    <button type="submit">Kirim Data</button>\n    <button type="reset">Batal / Reset</button>\n    <button type="button">Tombol Bantuan</button>\n</form>\n\n<!-- 3. Tombol nonaktif & tombol beridentitas name/value -->\n<button disabled>Tombol Tidak Aktif</button>\n<button type="submit" name="pilihan" value="opsi_a">Pilih Paket A</button>',
        "Saat tombol <code>submit</code> diklik di dalam formulir tanpa <code>method=\"post\"</code>, alamat URL menampilkan query <code>?nama=Budi</code> sebagai tanda data berhasil dikirim.",
        allow_break=True
    ))
    parts.append(ss_fig("ss_08_05_button_dasar.png", "Screenshot: Hasil render tombol HTML paling sederhana di Chrome."))
    parts.append(ss_fig("ss_08_05_button_types.png", "Screenshot: Tampilan tiga variasi tombol (submit, reset, button) di dalam sebuah formulir."))
    parts.append(ss_fig("ss_08_05_button_disabled.png", "Screenshot: Perbandingan tampilan tombol nonaktif (disabled) dan tombol aktif siap klik."))

    parts.append(ringkasan_bab(8, [
        "<code>&lt;a href=\"...\"&gt;</code> dipakai untuk navigasi antarhalaman/URL (<i>absolute path</i> vs <i>relative path</i> seperti <code>../index.html</code>) serta lompatan ID (<code>#id</code>).",
        "Selalu sertakan <code>rel=\"noopener noreferrer\"</code> ketika memakai <code>target=\"_blank\"</code>, dan gunakan <code>download</code> untuk mengunduh berkas.",
        "<code>&lt;button&gt;</code> dipakai untuk memicu aksi melalui atribut <code>type</code> (<code>submit</code>, <code>reset</code>, <code>button</code>), status <code>disabled</code>, dan pengenal <code>name</code>/<code>value</code>."
    ]))
    parts.append(latihan_bab(8, [
        "Jika file <code>galeri.html</code> tersimpan di dalam folder <code>halaman/</code> dan ingin memanggil gambar <code>foto.webp</code> di folder sejajar bernama <code>images/</code>, bagaimana penulisan atribut <code>src</code> yang tepat?",
        "Mengapa berbahaya memakai <code>&lt;button&gt;Batal&lt;/button&gt;</code> tanpa menulis <code>type=\"button\"</code> di dalam sebuah formulir?"
    ], "Buat satu folder proyek berisi <code>index.html</code> di akar proyek dan folder <code>materi/catatan.html</code> di dalamnya, lalu hubungkan bolak-balik keduanya memakai jalur relatif lengkap dengan link lompat <code>#atas</code> serta tombol <code>mailto:</code>."))
    parts.append(chapter_close())

    # ==================== BAB 9 ====================
    parts.append(chapter_open(
        9,
        "Multimedia Web: Gambar, Figure, Audio, Video &amp; Iframe",
        [
            "Halaman web yang seluruhnya hanya berisi teks kaku cepat terasa melelahkan. Di bab ini kita belajar menyisipkan gambar dengan cara yang ramah pembaca layar sekaligus tidak membuat halaman melonjak saat dimuat, memilih format file paling ringan, memutar audio/video native HTML5, hingga menyematkan peta atau video YouTube lewat <code>&lt;iframe&gt;</code>."
        ]
    ))

    parts.append(sec("sec-9-1", "9.1 Tag &lt;img&gt;, Atribut Wajib src/alt, &amp; &lt;figure&gt;"))
    parts.append(def_alinea([
        "Berbeda dari paragraf yang butuh pembuka dan penutup, elemen gambar <code>&lt;img&gt;</code> adalah tag tunggal berdiri sendiri yang membutuhkan dua bekal wajib: <code>src</code> sebagai penunjuk jalur file gambar dan <code>alt</code> (<i>alternative text</i>) sebagai kalimat pengganti ketika koneksi gagal memuat foto atau saat dibacakan alat bantu tunanetra. Supaya gambar dokumentasi memiliki keterangan tertulis yang terikat secara semantik dengan fotonya, pengembang web membungkus tag <code>&lt;img&gt;</code> di dalam <code>&lt;figure&gt;</code> bersama label teks <code>&lt;figcaption&gt;</code>.",
        "Selain itu, biasakan mencantumkan dimensi <code>width</code> dan <code>height</code> agar browser sudah memesankan kotak kosong yang pas sebelum gambar selesai diunduh (mencegah tampilan halaman tiba-tiba melonjak ke bawah atau <i>Layout Shift</i>), serta tambahkan <code>loading=\"lazy\"</code> pada foto galeri di bagian bawah agar kuota pengunjung baru terpakai saat layar digulir mendekati foto tersebut."
    ]))
    parts.append(code_box(
        "HTML: Membungkus gambar dengan &lt;figure&gt;, dimensi pasti, dan lazy loading",
        '<figure>\n  <img src="images/kucing.jpg"\n       alt="Seekor kucing anggora berwarna oranye sedang duduk santai"\n       width="180" height="180" loading="lazy">\n  <figcaption>Foto 1: Kucing maskot laboratorium komputer kami.</figcaption>\n</figure>',
        "Aturan atribut <code>alt</code>: isi deskripsi informatif untuk foto bermakna, atau kosongkan menjadi <code>alt=\"\"</code> khusus untuk ikon dekoratif agar tidak mengganggu pembaca layar."
    ))
    parts.append(ss_fig("ss_09_01_img_kucing.png", "Screenshot: Hasil render gambar kucing di browser melalui tag &lt;img&gt;."))

    parts.append(sec("sec-9-2", "9.2 Memilih Format Gambar Modern (JPG, PNG, WebP, SVG)"))
    parts.append(def_alinea([
        "Memasang foto beresolusi kamera asli berukuran beberapa megabita akan membuat website terasa lambat dibuka melalui jaringan seluler. Mengenal sifat empat format gambar populer di bawah ini membantu kamu memilih jenis berkas paling efisien tanpa mengorbankan ketajaman visual di layar.",
    ]))
    parts.append(table_box(
        ["Format", "Jenis Grafis", "Latar Transparan", "Kapan Paling Cocok Dipakai"],
        [
            ["<b>JPG / JPEG</b>", "Raster (piksel)", "Tidak", "Foto pemandangan/wajah bila butuh dukungan kompatibilitas sangat tua."],
            ["<b>PNG</b>", "Raster (piksel)", "Ya (penuh)", "Tangkapan layar antarmuka atau grafis yang wajib bening tanpa kompresi kasar."],
            ["<b>WebP</b>", "Raster Modern", "Ya", "Pilihan utama website modern: ukuran jauh lebih kecil daripada JPG/PNG dengan mutu tajam."],
            ["<b>SVG</b>", "Vektor (kode XML)", "Ya", "Logo instansi, ikon tombol, dan ilustrasi geometris karena tetap tajam bila diperbesar 1000%."],
        ],
        ["18%", "22%", "18%", "42%"]
    ))

    parts.append(sec("sec-9-3", "9.3 Menyematkan Pemutar Suara &lt;audio&gt; dan Video &lt;video&gt;"))
    parts.append(def_alinea([
        "Dahulu memutar lagu atau video di web menuntut pemasangan plugin eksternal seperti Flash Player yang berat dan rawan celah keamanan. Sekarang HTML5 menyediakan pemutar mandiri lewat tag <code>&lt;video&gt;</code> dan <code>&lt;audio&gt;</code> lengkap dukungan beberapa jalur cadangan <code>&lt;source&gt;</code>, dengan syarat wajib menyertakan atribut <code>controls</code> agar tombol Putar, Jeda, serta pengatur volume muncul.",
    ]))
    parts.append(code_box(
        "HTML: Pemutar video (dengan poster cuplikan) dan audio native HTML5",
        '<!-- Pemutar Video dengan fallback & gambar sampul poster -->\n<video controls width="640" poster="images/sampul-video.jpg">\n    <source src="video/profil-web.webm" type="video/webm">\n    <source src="https://www.w3schools.com/html/mov_bbb.mp4" type="video/mp4">\n    Maaf, browsermu tidak mendukung pemutar video.\n</video>\n\n<!-- Pemutar Audio -->\n<audio controls>\n    <source src="https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3" type="audio/mpeg">\n    Maaf, browsermu tidak mendukung pemutar audio.\n</audio>',
        "Browser modern memblokir pemutaran otomatis bersuara keras; atribut <code>autoplay</code> biasanya hanya boleh berjalan apabila didampingi <code>muted</code>."
    ))
    parts.append(ss_fig("ss_09_03_video.png", "Screenshot: Hasil render pemutar video HTML5 menggunakan tag &lt;video controls&gt;."))
    parts.append(ss_fig("ss_09_03_audio.png", "Screenshot: Hasil render pemutar suara HTML5 menggunakan tag &lt;audio controls&gt;."))

    parts.append(sec("sec-9-4", "9.4 Menyematkan Konten Eksternal Menggunakan &lt;iframe&gt;"))
    parts.append(def_alinea([
        "Saat ingin menampilkan peta interaktif Google Maps atau pemutar video YouTube langsung di tengah halaman artikel, kita tidak perlu mengunggah ulang berkas video raksasa ke server sendiri. Sebagai gantinya, tag <code>&lt;iframe&gt;</code> (<i>Inline Frame</i>) membuka jendela berbingkai di dalam halaman aktif guna menampilkan sumber luar, dengan atribut aksesibel wajib <code>title</code> agar pembaca layar tahu isi jendela tersebut.",
    ]))
    parts.append(orig_fig("youtube_share_1.png", "Gambar: Langkah pertama klik Bagikan (Share) lalu pilih Sematkan (Embed) di YouTube.", max_h="54mm"))
    parts.append(orig_fig("youtube_embed_2.png", "Gambar: Salin potongan kode &lt;iframe&gt; yang disediakan YouTube untuk ditempel ke HTML.", max_h="54mm"))
    parts.append(code_box(
        "HTML: Menyematkan video YouTube langsung dengan &lt;iframe&gt; bertitle jelas",
        '<iframe width="560" height="315"\n        src="https://www.youtube.com/embed/jNQXAC9IVRw"\n        title="Video sejarah pertama di YouTube"\n        loading="lazy"\n        allowfullscreen>\n</iframe>',
        "Catatan: Sebagian situs perbankan atau media sosial memasang proteksi keamanan agar tidak bisa ditempel lewat <code>&lt;iframe&gt;</code> sembarangan."
    ))

    parts.append(ringkasan_bab(9, [
        "Tag tunggal <code>&lt;img&gt;</code> mewajibkan <code>src</code> dan <code>alt</code>, serta dianjurkan memiliki <code>width</code>/<code>height</code> dan dibungkus <code>&lt;figure&gt;</code> + <code>&lt;figcaption&gt;</code>.",
        "Gunakan <b>WebP</b> untuk foto efisien dan <b>SVG</b> untuk logo/ikon anti-pecah; pilih PNG bila membutuhkan transparansi lossless.",
        "<code>&lt;audio&gt;</code> dan <code>&lt;video&gt;</code> wajib memakai <code>controls</code> (dan <code>poster</code> opsional), sementara <code>&lt;iframe&gt;</code> wajib memakai <code>title</code> yang jelas."
    ]))
    parts.append(latihan_bab(9, [
        "Mengapa mencantumkan atribut <code>width</code> dan <code>height</code> pada <code>&lt;img&gt;</code> mencegah tampilan halaman melonjak saat koneksi lambat?",
        "Format gambar mana yang paling tepat untuk sebuah logo sekolah bertulisan tajam agar tidak pecah di layar 4K?"
    ], "Misi <b>Bioskop Mini Sekolah</b>: buat <code>bioskop.html</code> berisi satu poster film di dalam <code>&lt;figure&gt;</code> ber-<code>figcaption</code>, satu audio lagu tema (<code>&lt;audio controls&gt;</code>), dan satu trailer YouTube sematan memakai <code>&lt;iframe&gt;</code> ber-<code>title</code> deskriptif."))
    parts.append(chapter_close())

    # ==================== BAB 10 ====================
    parts.append(chapter_open(
        10,
        "Formulir Interaktif HTML5 &amp; Validasi Bawaan",
        [
            "Tanpa formulir, pengunjung website hanya bisa membaca tanpa bisa mendaftar, mencari barang, ataupun mengirim pesan. Di bab ini kita membedah bagaimana formulir mengirim data dari layar pengguna menuju server, mengaitkan label agar ramah disentuh di ponsel, hingga memanfaatkan validasi otomatis HTML5 tanpa perlu mengetik satu baris JavaScript pun."
        ]
    ))

    parts.append(sec("sec-10-1", "10.1 Mekanisme Form Kirim Data (&lt;form&gt;, action, GET vs POST)"))
    parts.append(def_alinea([
        "Jadi untuk memahami interaksi formulir di web secara utuh, bayangkan elemen <code>&lt;form&gt;</code> sebagai sebuah amplop surat resmi sebelum dikirim lewat kantor pos. Atribut <code>action</code> menuliskan alamat file tujuan pemroses di server (seperti skrip PHP), sedangkan atribut <code>method</code> memilih cara pengirimannya: metode <code>GET</code> menempelkan isi formulir secara terbuka di belakang URL (tepat untuk kotak pencarian agar tautannya bisa dibagikan), sementara metode <code>POST</code> menyembunyikan data di dalam badan paket HTTP sehingga wajib dipakai untuk kata sandi, pendaftaran pribadi, serta unggah berkas.",
    ]))
    parts.append(orig_fig("alur_form_post.png", "Gambar: Ilustrasi alur pengiriman data formulir web dari browser menuju backend server memakai metode POST."))

    parts.append(sec("sec-10-2", "10.2 Hubungan &lt;label&gt; dan Input Modern HTML5"))
    parts.append(def_alinea([
        "Sebuah kotak input yang berdiri sendirian tanpa keterangan yang tersambung rapi menyulitkan pengguna ponsel menyentuh titik radio kecil maupun pengguna alat pembaca layar. Menautkan tag <code>&lt;label for=\"...\"&gt;</code> dengan atribut <code>id</code> yang identik pada elemen <code>&lt;input&gt;</code> menciptakan ikatan interaktif: begitu tulisan labelnya disentuh atau diklik, kursor otomatis masuk ke kotak isian!",
        "Ketika menyusun opsi pilihan tunggal memakai <code>type=\"radio\"</code> (misalnya Laki-Laki atau Perempuan), seluruh radio dalam satu kelompok wajib berbagi atribut <code>name</code> yang persis sama sementara masing-masing membawa <code>value</code> yang berbeda agar pengguna cuma bisa memilih satu opsi. Berbeda halnya dengan <code>type=\"checkbox\"</code> yang mengizinkan pengguna mencentang banyak pilihan sekaligus secara bebas."
    ]))
    parts.append(code_box(
        "HTML: Formulir pendaftaran terikat &lt;label for&gt; dengan radio &amp; checkbox",
        '<form action="proses-daftar.php" method="POST">\n  <p>\n    <label for="nama">Nama Lengkap:</label><br>\n    <input type="text" id="nama" name="nama" placeholder="Masukkan nama sesuai ijazah" required>\n  </p>\n  <p>\n    <label for="sandi">Kata Sandi:</label><br>\n    <input type="password" id="sandi" name="sandi" minlength="6" required>\n  </p>\n  <p>\n    <label for="surel">Alamat Email:</label><br>\n    <input type="email" id="surel" name="surel" required>\n  </p>\n  <p>\n    <label for="umur">Umur:</label><br>\n    <input type="number" id="umur" name="umur" min="15" max="30">\n  </p>\n  <p>\n    Jenis Kelamin:<br>\n    <input type="radio" id="laki" name="gender" value="L" required>\n    <label for="laki">Laki-Laki</label>\n    <input type="radio" id="perempuan" name="gender" value="P">\n    <label for="perempuan">Perempuan</label>\n  </p>\n  <p>\n    <input type="checkbox" id="setuju" name="setuju_aturan" value="ya" required>\n    <label for="setuju">Saya menyetujui tata tertib pendaftaran siswa.</label>\n  </p>\n  <button type="submit">Kirim Data Pendaftaran</button>\n</form>',
        allow_break=True
    ))
    parts.append(ss_fig("ss_10_02_form_pendaftaran.png", "Screenshot: Tampilan formulir pendaftaran siswa baru di browser dengan placeholder, password, email, number, dan radio button."))

    parts.append(sec("sec-10-3", "10.3 Pilihan Dropdown &lt;select&gt; dan Area Tulis &lt;textarea&gt;"))
    parts.append(def_alinea([
        "Bayangkan betapa panjang halamanmu bila 38 nama provinsi dipaksa memakai tombol radio bulat satu per satu! Untuk daftar opsi yang panjang, menu tarik-turun <code>&lt;select&gt;</code> membungkus daftar pilihan <code>&lt;option&gt;</code> (dan opsional dikelompokkan lagi dengan <code>&lt;optgroup&gt;</code>), sedangkan untuk komentar atau alamat multi-baris kita memakai pasangan <code>&lt;textarea&gt;...&lt;/textarea&gt;</code>.",
    ]))
    parts.append(code_box(
        "HTML: Menu pilihan &lt;select&gt; dan area komentar &lt;textarea&gt;",
        '<p>\n  <label for="kota">Kota Asal:</label>\n  <select id="kota" name="kota">\n    <optgroup label="Jawa">\n      <option value="jakarta">Jakarta</option>\n      <option value="bandung">Bandung</option>\n      <option value="surabaya" selected>Surabaya</option>\n    </optgroup>\n  </select>\n</p>\n<p>\n  <label for="catatan">Catatan Tambahan:</label><br>\n  <textarea id="catatan" name="catatan" rows="4" cols="50"\n            placeholder="Tuliskan pesan di sini..."></textarea>\n</p>',
        "Berbeda dari <code>&lt;input&gt;</code>, elemen <code>&lt;textarea&gt;</code> bersifat berpasangan: teks bawaannya ditaruh di antara tag buka dan tutup, bukan di atribut <code>value</code>."
    ))
    parts.append(ss_fig("ss_10_03_select_textarea.png", "Screenshot: Hasil render elemen dropdown &lt;select&gt; dan kotak teks panjang &lt;textarea&gt;."))

    parts.append(sec("sec-10-4", "10.4 Panduan Lengkap Jenis Atribut type pada Input"))
    parts.append(def_alinea([
        "Bagaimana satu nama tag <code>&lt;input&gt;</code> sanggup berubah menjadi kotak titik-titik kata sandi, kalender tanggal, penggeser angka, hingga pemilih berkas foto? Rahasianya berada pada atribut <code>type</code> yang berfungsi seperti kenop pemilih mode agar browser menampilkan widget dan validasi khusus sesuai jenis datanya.",
    ]))
    parts.append(table_box(
        ["Kelompok", "Nilai Atribut type", "Fungsi Singkat &amp; Catatan Praktis"],
        [
            ["<b>Teks &amp; Rahasia</b>", "<code>text</code>, <code>password</code>, <code>email</code>, <code>url</code>, <code>tel</code>, <code>search</code>, <code>hidden</code>", "Teks biasa, sandi bertitik, cek format <code>@</code> email/URL, papan angka HP, kolom cari, nilai tersembunyi."],
            ["<b>Angka &amp; Waktu</b>", "<code>number</code>, <code>range</code>, <code>date</code>, <code>time</code>, <code>datetime-local</code>, <code>month</code>, <code>week</code>", "Angka bertombol naik-turun, tuas geser, pemilih kalender tanggal, jam, bulan, atau minggu."],
            ["<b>Pilihan &amp; Warna</b>", "<code>radio</code>, <code>checkbox</code>, <code>color</code>", "Pilihan tunggal bulat (satu saja per <code>name</code>), kotak centang jamak, dan pemilih palet warna."],
            ["<b>Aksi &amp; Berkas</b>", "<code>submit</code>, <code>reset</code>, <code>button</code>, <code>file</code>", "Kirim form, kosongkan form, tombol skrip, serta pemilih unggahan berkas (butuh <code>enctype</code> khusus bila dikirim ke server)."],
        ],
        ["20%", "35%", "45%"]
    ))
    parts.append(code_box(
        "HTML: Demo gabungan ragam tipe input HTML5",
        '<form action="proses.php" method="POST">\n  <label for="f_nama">Nama:</label> <input type="text" id="f_nama" name="nama" required>\n  <label for="f_mail">Email:</label> <input type="email" id="f_mail" name="email" required>\n  <label for="f_pwd">Sandi:</label> <input type="password" id="f_pwd" name="sandi" required>\n  <label for="f_age">Umur:</label> <input type="number" id="f_age" name="umur" min="10" max="99">\n  <label for="f_rng">Kepuasan:</label> <input type="range" id="f_rng" name="range" min="0" max="100">\n  <label for="f_tgl">Tanggal:</label> <input type="date" id="f_tgl" name="tgl_lahir">\n  <label for="f_mgg">Minggu:</label> <input type="week" id="f_mgg" name="minggu">\n  <label for="f_clr">Warna:</label> <input type="color" id="f_clr" name="warna">\n  <label for="f_fil">Foto:</label> <input type="file" id="f_fil" name="foto">\n  <input type="hidden" name="token" value="abc123">\n  <button type="submit">Kirim</button>\n</form>',
        "Tidak perlu menghafal seluruh nilai <code>type</code> sekaligus—jadikan tabel rujukan di atas sebagai kamus praktik tiap kali membuat form baru.",
        allow_break=True
    ))
    parts.append(ss_fig("ss_10_04_semua_input.png", "Screenshot: Demo visual gabungan berbagai jenis &lt;input&gt; HTML5 di browser."))

    parts.append(sec("sec-10-5", "10.5 Validasi Sederhana Tanpa JavaScript &amp; Atribut name vs id"))
    parts.append(def_alinea([
        "Pernah melihat formulir otomatis memunculkan pesan peringatan sebelum dikirim saat kolom wajib masih kosong atau formatnya keliru? Pemeriksaan tahap awal oleh browser itu dikenal sebagai validasi bawaan HTML5—yang cukup dinyalakan lewat atribut <code>required</code> (wajib isi), <code>minlength</code>/<code>maxlength</code> (batas panjang huruf), <code>min</code>/<code>max</code> (rentang angka), <code>placeholder</code> (petunjuk contoh sementara yang bukan pengganti label), serta <code>pattern</code> (syarat pola karakter ketat).",
    ]))
    parts.append(code_box(
        "HTML: Validasi otomatis wajib isi, rentang panjang, dan pola 8 digit angka",
        '<label for="nisn">Nomor Induk Siswa (8 digit):</label>\n<input type="text" id="nisn" name="nisn"\n       placeholder="Contoh: 12345678"\n       pattern="[0-9]{8}" minlength="8" maxlength="8" required>'
    ))
    parts.append(table_box(
        ["Atribut", "Pemilik &amp; Sasaran", "Peran Penting di Formulir"],
        [
            ["<code>id</code>", "Browser (HTML/CSS/JS)", "Pengait unik elemen di halaman agar bisa dipasangkan dengan <code>&lt;label for=\"...\"&gt;</code> atau lompatan <code>#id</code>."],
            ["<code>name</code>", "Server Backend (PHP)", "Nama kunci variabel pengiriman data (tanpa <code>name</code>, data input hilang tidak terbaca oleh server)."],
            ["<code>value</code>", "Data Pilihan / Nilai Awal", "Isi data bawaan di kotak ketik atau nilai baku yang dikirim oleh tombol <code>radio</code>/<code>checkbox</code>."],
        ],
        ["16%", "28%", "56%"]
    ))
    parts.append(callout("danger", "Jangan Gantikan &lt;label&gt; dengan placeholder!", "Teks <code>placeholder</code> langsung menghilang begitu pengguna mulai mengetik sehingga pembaca tidak bisa mengecek ulang nama kolom yang sedang diisi. Selalu pasang <code>&lt;label for=\"...\"&gt;</code> terlebih dahulu, lalu pakai <code>placeholder</code> murni sebagai contoh format."))

    parts.append(ringkasan_bab(10, [
        "<code>&lt;form&gt;</code> membungkus input dengan tujuan <code>action</code> dan jalur <code>method</code> (<code>GET</code> untuk pencarian publik, <code>POST</code> untuk data sensitif).",
        "Pasangkan selalu <code>&lt;label for=\"...\"&gt;</code> dengan <code>id</code> input yang sama; pada <code>radio</code> gunakan <code>name</code> seragam dan <code>value</code> berbeda-beda.",
        "Gunakan <code>required</code>, <code>min</code>/<code>max</code>, <code>minlength</code>/<code>maxlength</code>, dan <code>pattern</code> untuk validasi ringan browser, serta jangan pernah melupakan atribut <code>name</code>."
    ]))
    parts.append(latihan_bab(10, [
        "Mengapa dua tombol radio pilihan jenis kelamin wajib memakai atribut <code>name</code> yang identik, sementara nilai <code>value</code> keduanya harus berbeda?",
        "Jelaskan perbedaan tugas antara atribut <code>id</code>, <code>name</code>, dan <code>value</code> pada elemen input!"
    ], "Buat halaman <b>Formulir Pemesanan Kamar Hotel</b> memakai <code>method=\"POST\"</code> yang memuat input tanggal check-in (<code>date</code>), pilihan tipe kamar (<code>&lt;select&gt;</code> dengan <code>&lt;optgroup&gt;</code>), pilihan paket sarapan (<code>radio</code>), fasilitas tambahan (<code>checkbox</code>), dan catatan khusus (<code>&lt;textarea&gt;</code>) dengan seluruh <code>&lt;label for&gt;</code> terpasang tepat."))
    parts.append(chapter_close())

    return "\n".join(parts)
