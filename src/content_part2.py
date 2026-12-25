"""Chapters 6-10 for BUKU AJAR HTML PERMATA."""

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


def build_bab_6_to_10() -> str:
    parts = []

    # ==================== BAB 6 ====================
    parts.append(chapter_open(
        6,
        "Text Formatting: Semantik dan Aksesibilitas",
        [
            "Saatnya berpindah dari otak dokumen (<code>&lt;head&gt;</code>) ke tubuh visual situs, yaitu tag <code>&lt;body&gt;</code>. Di bab ini kita akan menata teks agar bukan sekadar tampak menarik di mata pembaca, melainkan juga membawa makna (<i>semantik</i>) yang jelas bagi pembaca layar penyandang disabilitas dan mesin pencari."
        ]
    ))

    parts.append(sec("sec-6-1", "6.1 Hierarki Judul dengan Heading &lt;h1&gt; - &lt;h6&gt;"))
    parts.append(def_alinea([
        "Bayangkan halaman depan surat kabar pagi: ada tajuk utama berukuran raksasa, judul kolom berita di bawahnya, hingga subjudul bagian artikel yang lebih kecil. Untuk membangun tingkatan judul semacam itu di web, HTML menyediakan enam tingkat penanda heading dari <code>&lt;h1&gt;</code> (judul terpenting dan terbesar) sampai <code>&lt;h6&gt;</code> (subbagian terkecil)—semakin kecil angkanya, semakin besar derajat kepentingan judul tersebut.",
    ]))
    parts.append(code_box(
        "HTML: Menyusun tiga tingkat heading berurutan",
        '<h1>Belajar Web Development</h1>\n<h2>Mengenal HTML dasar</h2>\n<h3>Memahami tag heading</h3>'
    ))
    parts.append(ss_fig("ss_06_01_heading.png", "Screenshot: Hasil render tingkat heading &lt;h1&gt;, &lt;h2&gt;, dan &lt;h3&gt; di browser."))
    parts.append(callout("warn", "Kesalahan Pemula: Memakai &lt;h1&gt; Hanya Demi Membesarkan Huruf", "Jangan memakai <code>&lt;h1&gt;</code> sekadar untuk memperbesar atau menebalkan teks biasa! Gunakan heading murni untuk menandai struktur topik artikel; urusan besar-kecil huruf dapat diatur nanti lewat CSS."))

    parts.append(sec("sec-6-2", "6.2 Paragraf &lt;p&gt; dan Memaksa Baris Baru &lt;br&gt;"))
    parts.append(def_alinea([
        "Walaupun di editor teks kita menekan Enter berkali-kali, browser tetap menyatukan baris-baris kata menjadi satu alur jika tanpa penanda khusus. Untuk membungkus satu gagasan menjadi paragraf utuh, kita memakai elemen <code>&lt;p&gt;</code>; sedangkan bila sekadar ingin memaksa teks turun tepat satu baris tanpa memulai jarak paragraf baru (seperti menuliskan bait puisi atau alamat surat), sisipkan tag tunggal pemutus baris <code>&lt;br&gt;</code>.",
    ]))
    parts.append(code_box(
        "HTML: Memisahkan baris di dalam paragraf dengan &lt;br&gt;",
        '<p>\n    Hari ini saya belajar coding HTML.<br>\n    Dan ini baris baru setelah tag &lt;br&gt;.\n</p>'
    ))
    parts.append(ss_fig("ss_06_02_paragraf_br.png", "Screenshot: Tampilan paragraf &lt;p&gt; dengan perpindahan baris langsung memakai &lt;br&gt;."))

    parts.append(sec("sec-6-3", "6.3 Tag Penekanan Semantik: &lt;strong&gt;, &lt;em&gt;, &lt;code&gt;, &lt;pre&gt;"))
    parts.append(def_alinea([
        "Alih-alih sekadar menebalkan atau memiringkan huruf secara visual lewat tag lawas <code>&lt;b&gt;</code> dan <code>&lt;i&gt;</code>, HTML5 mendorong penanda berdasar makna agar pembaca layar tahu nada bicaranya. Jadi untuk menandai kata yang sangat penting gunakan <code>&lt;strong&gt;</code>, untuk penekanan intonasi (<i>emphasis</i>) gunakan <code>&lt;em&gt;</code>, untuk cuplikan baris kode sebaris pakai <code>&lt;code&gt;</code>, dan untuk mempertahankan spasi beserta baris baru apa adanya pakai blok <code>&lt;pre&gt;</code>.",
    ]))
    parts.append(code_box(
        "HTML: Penerapan &lt;strong&gt;, &lt;em&gt;, &lt;code&gt;, dan &lt;pre&gt;",
        '<p>Harap diingat, kamu <strong>wajib</strong> menutup setiap tag berpasangan.</p>\n<p>Dia berkata, <em>"Saya sangat menyukai buku HTML ini!"</em></p>\n<p>Gunakan tag <code>&lt;h1&gt;</code> untuk judul utama.</p>\n<pre>\nfunction haloPermata() {\n    echo "Selamat Datang di Komunitas Permata!";\n}\n</pre>'
    ))
    parts.append(ss_fig("ss_06_03_semantik.png", "Screenshot: Hasil render teks tebal &lt;strong&gt;, miring &lt;em&gt;, inline &lt;code&gt;, serta blok spasi tetap &lt;pre&gt;."))

    parts.append(sec("sec-6-4", "6.4 Aturan Perilaku Elemen Block vs Inline"))
    parts.append(def_alinea([
        "Mengapa dua elemen <code>&lt;p&gt;</code> selalu turun bertumpuk ke bawah, sementara dua tag <code>&lt;strong&gt;</code> tetap duduk berdampingan dalam satu baris? Browser mengelompokkan seluruh tag ke dua tabiat tata letak utama: elemen <i>block</i> (seperti <code>&lt;h1&gt;</code>, <code>&lt;p&gt;</code>, <code>&lt;div&gt;</code>, <code>&lt;ul&gt;</code>) selalu mengambil lebar penuh halaman dan memaksa baris baru, sedangkan elemen <i>inline</i> (seperti <code>&lt;strong&gt;</code>, <code>&lt;em&gt;</code>, <code>&lt;code&gt;</code>, <code>&lt;span&gt;</code>) cukup memakan ruang selebar isinya tanpa memutus baris.",
    ]))
    parts.append(diag_fig(
        "PERILAKU ELEMEN BLOCK VS INLINE",
        """<div class="diag-grid-2">
          <div class="diag-box"><div class="diag-box-title">Block Element</div>Lebar penuh kiri ke kanan &rarr; turun baris baru<br>Contoh: <code>&lt;h1&gt;</code>, <code>&lt;p&gt;</code>, <code>&lt;ul&gt;</code></div>
          <div class="diag-box green"><div class="diag-box-title">Inline Element</div>Hanya selebar teksnya &rarr; sejajar sebaris<br>Contoh: <code>&lt;strong&gt;</code>, <code>&lt;em&gt;</code>, <code>&lt;code&gt;</code></div>
        </div>""",
        "Gambar: Perbedaan perilaku ruang elemen Block (mengisi satu baris penuh) dan Inline (mengalir sebaris)."
    ))

    parts.append(ringkasan_bab(6, [
        "Gunakan <code>&lt;h1&gt;</code>–<code>&lt;h6&gt;</code> untuk struktur hierarki topik, bukan semata memperbesar teks.",
        "<code>&lt;p&gt;</code> membungkus paragraf penuh, sedangkan <code>&lt;br&gt;</code> memaksa turun satu baris di dalam paragraf.",
        "Tag semantik seperti <code>&lt;strong&gt;</code> dan <code>&lt;em&gt;</code> menggantikan <code>&lt;b&gt;</code> dan <code>&lt;i&gt;</code> demi aksesibilitas, sementara tiap tag berperilaku sebagai <i>block</i> atau <i>inline</i>."
    ]))
    parts.append(latihan_bab(6, [
        "Sebutkan tiga contoh elemen bertipe <i>block</i> dan tiga contoh elemen bertipe <i>inline</i>!",
        "Jelaskan perbedaan makna saat memakai <code>&lt;strong&gt;</code> dibanding sekadar tag lawas <code>&lt;b&gt;</code> bagi pembaca layar."
    ], "Buat halaman web bertema <b>Puisi Pendek</b> menggunakan tag <code>&lt;pre&gt;</code>, <code>&lt;em&gt;</code>, dan <code>&lt;strong&gt;</code> agar larik baitnya tertata persis seperti ketikan asli dan punya penekanan kata yang indah."))
    parts.append(chapter_close())

    # ==================== BAB 7 ====================
    parts.append(chapter_open(
        7,
        "Mengelola List dan Karakter Khusus",
        [
            "Dalam keseharian, kita kerap menulis daftar belanjaan, agenda kegiatan, ataupun urutan langkah resep masakan. HTML menyediakan struktur daftar terorganisasi lengkap beserta kode entitas untuk menuliskan karakter simbol khusus agar tidak tertukar dengan tag HTML."
        ]
    ))

    parts.append(sec("sec-7-1", "7.1 Membuat List Tak Berurutan &lt;ul&gt; &amp; &lt;li&gt;"))
    parts.append(def_alinea([
        "Saat kamu harus menuliskan daftar butir yang posisinya boleh bertukar tanpa mengubah makna—seperti daftar bahan masakan atau hobi—gunakan wadah daftar tak berurutan <code>&lt;ul&gt;</code> (<i>Unordered List</i>) dengan setiap butir item di dalamnya dibungkus tag <code>&lt;li&gt;</code> (<i>List Item</i>) sehingga browser otomatis menampilkan penanda bulatan (<i>bullet</i>).",
    ]))
    parts.append(code_box(
        "HTML: Daftar belanja dengan Unordered List &lt;ul&gt;",
        '<h3>Daftar Belanja Pasar:</h3>\n<ul>\n    <li>Bawang Merah</li>\n    <li>Cabai Rawit</li>\n    <li>Minyak Goreng</li>\n</ul>'
    ))
    parts.append(ss_fig("ss_07_01_ul.png", "Screenshot: Hasil render daftar berpoin bulat menggunakan tag &lt;ul&gt; dan &lt;li&gt;."))

    parts.append(sec("sec-7-2", "7.2 Membuat List Berurutan &lt;ol&gt; &amp; &lt;li&gt;"))
    parts.append(def_alinea([
        "Sebaliknya, ketika urutan langkah sangat menentukan hasil—seperti prosedur instalasi perangkat lunak, peringkat juara, atau instruksi resep—kita mengganti bungkus luarnya menjadi <code>&lt;ol&gt;</code> (<i>Ordered List</i>) agar browser otomatis memberi nomor urut 1, 2, 3, dan seterusnya pada setiap anak <code>&lt;li&gt;</code> tanpa perlu diketik manual.",
    ]))
    parts.append(code_box(
        "HTML: Urutan memasak dengan Ordered List &lt;ol&gt;",
        '<h3>Langkah Memasak Mie Instan:</h3>\n<ol>\n    <li>Rebus air hingga mendidih.</li>\n    <li>Masukkan mie ke dalam air panas.</li>\n    <li>Campurkan bumbu di piring lalu sajikan.</li>\n</ol>'
    ))
    parts.append(ss_fig("ss_07_02_ol.png", "Screenshot: Hasil render daftar bernomor otomatis menggunakan tag &lt;ol&gt; dan &lt;li&gt;."))

    parts.append(sec("sec-7-3", "7.3 Karakter Khusus (HTML Entities)"))
    parts.append(def_alinea([
        "Pernahkah kamu ingin menampilkan tulisan <code>&lt;h1&gt;</code> atau lambang hak cipta sebagai teks biasa di halaman web tanpa dianggap tag sungguhan oleh browser? Untuk mencetak karakter cadangan maupun simbol khusus secara aman, HTML memakai kode entitas (<i>HTML Entities</i>) yang selalu diawali tanda ampersand <code>&amp;</code> dan diakhiri titik koma <code>;</code>.",
    ]))
    parts.append(table_box(
        ["Simbol", "Kode Entitas HTML", "Kegunaan Umum"],
        [
            ["<code>&lt;</code> dan <code>&gt;</code>", "<code>&amp;lt;</code> &nbsp;|&nbsp; <code>&amp;gt;</code>", "Menulis kurung siku kode tanpa dianggap tag HTML"],
            ["<code>&amp;</code>", "<code>&amp;amp;</code>", "Menampilkan simbol &ldquo;dan&rdquo; secara valid"],
            ["<code>&copy;</code>", "<code>&amp;copy;</code>", "Lambang hak cipta di kaki halaman website"],
            ["Spasi ekstra", "<code>&amp;nbsp;</code>", "Mempertahankan spasi tunggal yang tidak digabung browser"],
        ],
        ["20%", "34%", "46%"]
    ))

    parts.append(ringkasan_bab(7, [
        "Gunakan <code>&lt;ul&gt;</code> untuk daftar berpoin tak berurutan dan <code>&lt;ol&gt;</code> untuk langkah bernomor urut.",
        "Setiap baris butir di dalam <code>&lt;ul&gt;</code> maupun <code>&lt;ol&gt;</code> wajib dibungkus tag <code>&lt;li&gt;</code>.",
        "Gunakan <b>HTML Entities</b> (seperti <code>&amp;lt;</code>, <code>&amp;gt;</code>, <code>&amp;copy;</code>) untuk menampilkan karakter khusus secara aman."
    ]))
    parts.append(latihan_bab(7, [
        "Kapan sebaiknya memakai <code>&lt;ol&gt;</code> daripada <code>&lt;ul&gt;</code> dalam menyusun halaman artikel?",
        "Bagaimana cara menulis kode HTML yang mencetak kalimat literal <code>Tag &lt;p&gt; dipakai untuk paragraf</code> di browser?"
    ], "Buatlah halaman <b>Biodata Pribadi</b> yang memuat Nama, Alamat, Tempat/Tanggal Lahir, daftar Hobi (memakai <code>&lt;ul&gt;</code>), serta daftar 3 Target Belajar Tahun Ini (memakai <code>&lt;ol&gt;</code>) beserta baris hak cipta <code>&amp;copy; 2026</code> di bawahnya."))
    parts.append(chapter_close())

    # ==================== BAB 8 ====================
    parts.append(chapter_open(
        8,
        "Hyperlink &amp; Button",
        [
            "Inilah fitur paling legendaris yang mengubah sekumpulan file terpisah menjadi jaring informasi global yang saling terhubung: <b>Hyperlink</b> beserta pasangannya elemen interaksi klik <b>Button</b>. Tanpa tautan dan tombol, pengunjung tidak bisa berpindah halaman maupun mengeksekusi aksi formulir."
        ]
    ))

    parts.append(sec("sec-8-1", "8.1 Menghubungkan Dunia lewat Tag Anchor (&lt;a&gt;)"))
    parts.append(def_alinea([
        "Bayangkan pintu ke mana saja di cerita Doraemon: cukup menyentuh gagangnya, kita langsung berpindah ke tempat lain dalam sekejap. Di HTML, peran pintu penghubung itu dimainkan oleh tag anchor <code>&lt;a&gt;</code> bersama atribut wajib <code>href</code> (<i>hypertext reference</i>) sebagai penunjuk alamat tujuan—baik menuju situs eksternal, berkas lain di folder yang sama (internal), maupun melompat ke bagian tertentu di halaman aktif lewat tanda <code>#</code> (<i>anchor link</i>).",
    ]))
    parts.append(code_box(
        "HTML: Tiga jenis tautan &lt;a&gt; (eksternal, internal, dan ID anchor)",
        '<!-- 1. Link Eksternal -->\n<p>Kunjungi situs resmi <a href="https://permatauimadura.com">Permata UI Madura</a> untuk info lebih lanjut.</p>\n\n<!-- 2. Link Internal -->\n<p>Pelajari lebih lanjut tentang kami di halaman <a href="profil.html">Profil Saya</a>.</p>\n\n<!-- 3. Anchor Link pada halaman yang sama -->\n<p>Butuh bantuan cepat? Langsung lompat ke bagian <a href="#faq">Pertanyaan Populer (FAQ)</a>.</p>'
    ))
    parts.append(ss_fig("ss_08_01_tiga_link.png", "Screenshot: Hasil render tiga jenis tautan (eksternal, internal, dan lompat ID anchor) di browser."))

    parts.append(sec("sec-8-2", "8.2 Atribut href, target=&quot;_blank&quot;, dan download"))
    parts.append(def_alinea([
        "Selain menetapkan alamat sasaran di dalam <code>href</code>, kamu sering kali butuh mengatur bagaimana tautan itu berperilaku ketika diklik pengunjung. Penambahan atribut <code>target=\"_blank\"</code> memerintahkan browser membuka tautan di tab baru agar situs utamamu tidak tertutup, sedangkan atribut <code>download</code> membuat browser langsung mengunduh berkas panduan PDF atau arsip ZIP ke perangkat pengunjung alih-alih membukanya di jendela baru.",
    ]))
    parts.append(code_box(
        "HTML: Membuka tab baru dan memicu unduhan langsung",
        '<a href="dokumen-panduan.pdf" target="_blank" rel="noopener noreferrer">Unduh PDF</a>\n<a href="aplikasi.zip" download>Unduh Aplikasi</a>',
        "Tambahkan <code>rel=\"noopener noreferrer\"</code> bersama <code>target=\"_blank\"</code> sebagai kebiasaan aman mencegah tab baru mengakses jendela asal."
    ))
    parts.append(ss_fig("ss_08_02_target_download.png", "Screenshot: Tampilan tautan Unduh PDF (target _blank) dan Unduh Aplikasi (atribut download)."))

    parts.append(sec("sec-8-3", "8.3 Perbedaan Penting Absolute vs Relative Path"))
    parts.append(def_alinea([
        "Menulis tujuan alamat di atribut <code>href</code> terbagi ke dua metode pengalamatan yang tidak boleh tertukar: <i>absolute path</i> dan <i>relative path</i>. Pada <i>absolute path</i>, alamat ditulis utuh lengkap dengan protokol <code>https://</code> untuk menunjuk situs eksternal milik orang lain; berbeda dari <i>relative path</i> yang cukup menyebut nama berkas atau jalur folder lokal (misalnya <code>kontak.html</code> atau <code>profil/biodata.html</code>) ketika menautkan halaman di dalam proyek kita sendiri.",
    ]))
    parts.append(diag_fig(
        "ABSOLUTE PATH VS RELATIVE PATH",
        """<div class="diag-grid-2">
          <div class="diag-box amber"><div class="diag-box-title">Absolute Path (Eksternal)</div>Pakai URL lengkap protokol:<br><code>https://permatauimadura.com</code></div>
          <div class="diag-box green"><div class="diag-box-title">Relative Path (Internal)</div>Cukup jalur folder proyek sendiri:<br><code>kontak.html</code> atau <code>profil/bio.html</code></div>
        </div>""",
        "Gambar: Kapan memakai alamat absolut lengkap dan kapan memakai jalur relatif internal proyek."
    ))

    parts.append(sec("sec-8-4", "8.4 Membuat Navigasi Satu Halaman dengan ID Anchor"))
    parts.append(def_alinea([
        "Saat membuat halaman profil yang panjang ke bawah, pengunjung akan kerepotan menggulir layar secara manual untuk mencari bagian kontak di paling bawah. Kamu dapat memasang navigasi lompat cepat satu halaman dengan memberi atribut penanda unik <code>id</code> pada elemen tujuan, lalu mengarahkan atribut <code>href</code> tautan menu ke nama <code>id</code> tersebut diawali tanda pagar (<code>#</code>).",
    ]))
    parts.append(code_box(
        "HTML: Melompat instan ke bagian kontak lewat #bagian-kontak",
        '<!-- Tombol Menu Atas -->\n<a href="#bagian-kontak">Langsung Lompat ke Kontak</a>\n\n<!-- Jarak Konten Panjang -->\n<div style="height: 1000px;"></div>\n\n<!-- Bagian Sasaran di Bawah -->\n<h2 id="bagian-kontak">Kontak Kami</h2>\n<p>Hubungi kami di permata@kampus.ac.id</p>'
    ))
    parts.append(ss_fig("ss_08_04_id_anchor.png", "Screenshot: Navigasi satu halaman dengan ID Anchor #bagian-kontak yang langsung melompat ke bagian Kontak Kami."))

    parts.append(sec("sec-8-5", "8.5 Tag &lt;button&gt; dan Jenis-Jenisnya"))
    parts.append(def_alinea([
        "Kalau tag <code>&lt;a&gt;</code> bertugas mengantar pengguna berpindah halaman, elemen <code>&lt;button&gt;</code> hadir untuk memicu aksi perintah—terutama di dalam formulir untuk mengirim atau mengosongkan isian. Supaya tombol tidak salah fungsi, atribut <code>type</code> menyediakan tiga peran tegas: <code>submit</code> (mengirim data form, sifat bawaan di dalam form), <code>reset</code> (mengosongkan kembali isian), serta <code>button</code> (tombol polos yang menunggu skrip JavaScript).",
        "Kamu juga bisa menonaktifkan tombol sementara dengan atribut <code>disabled</code> agar tampak pudar dan tidak bisa diklik, atau memasang pasangan atribut pengenal <code>name</code> dan <code>value</code> saat satu formulir memiliki dua tombol aksi berbeda (misalnya Paket A vs Paket B) agar server tahu tombol mana yang ditekan.",
    ]))
    parts.append(code_box(
        "HTML: Membuat tombol dasar, variasi type, dan tombol disabled",
        '<!-- 1. Tombol dasar -->\n<button>Klik Saya</button>\n\n<!-- 2. Tiga jenis type di dalam form -->\n<form>\n    <label for="nama">Nama:</label>\n    <input type="text" id="nama" name="nama">\n    <button type="submit">Kirim Data</button>\n    <button type="reset">Batal / Reset</button>\n    <button type="button">Tombol Bantuan</button>\n</form>\n\n<!-- 3. Tombol nonaktif & tombol beridentitas name/value -->\n<button disabled>Tombol Tidak Aktif</button>\n<button type="submit" name="pilihan" value="opsi_a">Pilih Paket A</button>',
        "Saat tombol <code>submit</code> diklik dalam formulir tanpa <code>method=\"post\"</code>, alamat URL akan menampilkan query <code>?nama=Budi</code> sebagai bukti data terkirim.",
        allow_break=True
    ))
    parts.append(ss_fig("ss_08_05_button_dasar.png", "Screenshot: Hasil render tombol HTML paling sederhana (&lt;button&gt;Klik Saya&lt;/button&gt;)."))
    parts.append(ss_fig("ss_08_05_button_types.png", "Screenshot: Tampilan tiga variasi tombol (submit, reset, button) di dalam sebuah formulir."))
    parts.append(ss_fig("ss_08_05_button_disabled.png", "Screenshot: Perbandingan tampilan tombol nonaktif (disabled) dan tombol aktif siap klik."))

    parts.append(ringkasan_bab(8, [
        "<code>&lt;a href=\"...\"&gt;</code> menghubungkan tautan eksternal (<i>absolute path</i>), internal (<i>relative path</i>), maupun lompatan halaman (<code>#id</code>).",
        "Gunakan <code>target=\"_blank\"</code> (disertai <code>rel=\"noopener noreferrer\"</code>) untuk tab baru, serta <code>download</code> untuk mengunduh berkas langsung.",
        "<code>&lt;button&gt;</code> mengeksekusi aksi melalui atribut <code>type</code> (<code>submit</code>, <code>reset</code>, <code>button</code>), status <code>disabled</code>, dan pengenal <code>name</code>/<code>value</code>."
    ]))
    parts.append(latihan_bab(8, [
        "Sebutkan perbedaan fungsi paling mendasar antara elemen <code>&lt;a&gt;</code> dan elemen <code>&lt;button&gt;</code>!",
        "Jelaskan apa yang terjadi pada teks formulir bila tombol bertipe <code>reset</code> diklik, dan mengapa tombol <code>button</code> diam saja saat ditekan."
    ], "Buat satu folder berisi dua file bernama <code>index.html</code> dan <code>tentang.html</code>, lalu hubungkan keduanya secara bolak-balik memakai <i>relative path</i> serta tambahkan tombol kembali ke atas memakai ID Anchor <code>#atas</code>."))
    parts.append(chapter_close())

    # ==================== BAB 9 ====================
    parts.append(chapter_open(
        9,
        "Multimedia: Gambar, Audio, dan Video",
        [
            "Halaman web yang seluruhnya hanya berisi teks kaku cepat terasa membosankan. Di bab ini kita menyulap halaman menjadi lebih hidup dengan menyisipkan gambar berstandar aksesibel, memilih format media modern yang ringan, memutar audio/video native HTML5, hingga menyematkan peta atau video YouTube lewat <code>&lt;iframe&gt;</code>."
        ]
    ))

    parts.append(sec("sec-9-1", "9.1 Tag &lt;img&gt; dan Atribut alt"))
    parts.append(def_alinea([
        "Berbeda dari paragraf yang membutuhkan pasangan penutup, tag <code>&lt;img&gt;</code> merupakan tag tunggal berdiri sendiri (tanpa <code>&lt;/img&gt;</code>) yang bertugas menampilkan foto atau ilustrasi ke halaman. Agar tampil aman dan inklusif, tag ini wajib membawa dua atribut kunci: <code>src</code> (<i>source</i> penunjuk alamat gambar) dan <code>alt</code> (<i>alternative text</i> deskripsi gambar)—teks <code>alt</code> inilah yang langsung menyelamatkan pengunjung saat gambar gagal dimuat sekaligus dibacakan oleh <i>screen reader</i> bagi penyandang tunanetra.",
    ]))
    parts.append(code_box(
        "HTML: Menyisipkan gambar dengan atribut wajib src dan alt",
        '<img src="images/kucing.jpg"\n     alt="Seekor kucing anggora berwarna oranye"\n     width="180">'
    ))
    parts.append(ss_fig("ss_09_01_img_kucing.png", "Screenshot: Hasil render gambar kucing di browser melalui tag &lt;img&gt;."))

    parts.append(sec("sec-9-2", "9.2 Format Gambar Masa Depan: SVG dan WebP"))
    parts.append(def_alinea([
        "Memasang foto beresolusi mentah berukuran raksasa akan membuat halaman terasa berat dan lambat dibuka di ponsel. Supaya website memuat cepat namun gambarnya tetap tajam, pengembang web modern memilih format WebP (kompresi foto padat berkualitas tinggi) untuk foto galeri, serta format SVG (grafis vektor matematika yang tidak pernah pecah walau diperbesar tanpa batas) untuk logo dan ikon antarmuka.",
    ]))

    parts.append(sec("sec-9-3", "9.3 Menyematkan Pemutar Suara &lt;audio&gt; dan Video &lt;video&gt;"))
    parts.append(def_alinea([
        "Dahulu memutar musik atau video di web menuntut pemasangan plugin eksternal seperti Flash Player yang berat dan rentan celah keamanan. Sekarang HTML5 langsung menyediakan pemutar bawaan melalui tag <code>&lt;video&gt;</code> untuk tayangan visual dan <code>&lt;audio&gt;</code> untuk rekaman suara—dengan satu syarat krusial: wajib menyertakan atribut <code>controls</code> agar tombol Play, Pause, garis durasi, dan pengatur volume muncul di layar pengguna.",
    ]))
    parts.append(code_box(
        "HTML: Pemutar video dan audio native HTML5 lengkap atribut controls",
        '<!-- Pemutar Video -->\n<video controls width="640">\n    <source src="https://www.w3schools.com/html/mov_bbb.mp4" type="video/mp4">\n    Maaf, browsermu tidak mendukung fitur pemutar video.\n</video>\n\n<!-- Pemutar Audio -->\n<audio controls>\n    <source src="https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3" type="audio/mpeg">\n    Maaf, browsermu tidak mendukung fitur pemutar audio.\n</audio>'
    ))
    parts.append(ss_fig("ss_09_03_video.png", "Screenshot: Hasil render pemutar video HTML5 menggunakan tag &lt;video controls&gt;."))
    parts.append(ss_fig("ss_09_03_audio.png", "Screenshot: Hasil render pemutar suara HTML5 menggunakan tag &lt;audio controls&gt;."))

    parts.append(sec("sec-9-4", "9.4 Menyematkan Konten Eksternal Menggunakan &lt;iframe&gt;"))
    parts.append(def_alinea([
        "Pernahkah kamu melihat peta Google Maps atau video YouTube berputar langsung di dalam halaman profil sekolah? Efek menyisipkan website pihak luar tersebut diwujudkan memakai tag <code>&lt;iframe&gt;</code> (<i>Inline Frame</i>)—ibarat jendela berbingkai di dalam halamanmu yang membiarkan pengunjung melihat dan berinteraksi dengan situs luar tanpa meninggalkan tab saat ini.",
    ]))
    parts.append(orig_fig("youtube_share_1.png", "Gambar: Langkah pertama klik Bagikan (Share) lalu pilih Sematkan (Embed) di YouTube.", max_h="56mm"))
    parts.append(orig_fig("youtube_embed_2.png", "Gambar: Salin potongan kode &lt;iframe&gt; yang disediakan YouTube untuk ditempel ke HTML.", max_h="56mm"))
    parts.append(code_box(
        "HTML: Menyematkan video YouTube langsung dengan &lt;iframe&gt;",
        '<iframe width="560" height="315"\n        src="https://www.youtube.com/embed/jNQXAC9IVRw"\n        allowfullscreen>\n</iframe>'
    ))

    parts.append(ringkasan_bab(9, [
        "Tag tunggal <code>&lt;img&gt;</code> mewajibkan atribut <code>src</code> (sumber) dan <code>alt</code> (teks pengganti aksesibel).",
        "Gunakan <b>WebP</b> untuk foto berukuran hemat dan <b>SVG</b> untuk logo/ikon tajam anti-pecah.",
        "<code>&lt;audio&gt;</code> dan <code>&lt;video&gt;</code> wajib memakai atribut <code>controls</code> agar kendali pemutaran muncul, sementara <code>&lt;iframe&gt;</code> menyematkan konten luar seperti YouTube atau peta."
    ]))
    parts.append(latihan_bab(9, [
        "Mengapa atribut <code>alt</code> pada tag <code>&lt;img&gt;</code> pantang dikosongkan meskipun file gambarmu sudah pasti berhasil dimuat?",
        "Atribut apa yang tertinggal jika elemen <code>&lt;video&gt;</code> hanya menampilkan gambar diam tanpa tombol Play?"
    ], "Misi <b>Bioskop Mini</b>: buat halaman <code>bioskop.html</code> yang menggabungkan satu gambar poster film (<code>&lt;img&gt;</code> dengan <code>alt</code> jelas), satu lagu tema (<code>&lt;audio controls&gt;</code>), dan satu trailer YouTube sematan (<code>&lt;iframe&gt;</code>)."))
    parts.append(chapter_close())

    # ==================== BAB 10 ====================
    parts.append(chapter_open(
        10,
        "Form HTML5 dan Input Data",
        [
            "Website yang dinamis tidak hanya memajang informasi searah, melainkan mampu menerima masukan pengunjung—mulai dari pendaftaran siswa, kotak pencarian, hingga login akun. Di bab ini kamu akan menguasai cara membangun formulir HTML5 lengkap berserta validasi otomatis bawaan browser."
        ]
    ))

    parts.append(sec("sec-10-1", "10.1 Mekanisme Form Kirim Data (&lt;form&gt;, action, method)"))
    parts.append(def_alinea([
        "Jadi untuk benar-benar menguasai interaksi formulir di web, kamu perlu memahami wadah pembungkus <code>&lt;form&gt;</code> beserta dua pengatur jalur pengirimannya: atribut <code>action</code> dan atribut <code>method</code>. Ibarat amplop paket, tag <code>&lt;form&gt;</code> menampung seluruh kotak isian; atribut <code>action</code> menuliskan alamat berkas backend (seperti PHP) tujuan pengiriman, sedangkan <code>method</code> memilih cara pengirimannya—<code>GET</code> menempelkan data terbuka di URL (cocok untuk pencarian), sementara <code>POST</code> menyembunyikan data di badan permintaan agar aman bagi kata sandi maupun pendaftaran.",
    ]))
    parts.append(orig_fig("alur_form_post.png", "Gambar: Ilustrasi alur pengiriman data formulir web dari browser menuju backend server memakai metode POST."))

    parts.append(sec("sec-10-2", "10.2 Variasi Input Modern HTML5"))
    parts.append(def_alinea([
        "Pada HTML5 modern, tag <code>&lt;input&gt;</code> mampu bertransformasi menjadi kotak teks biasa, penyamar kata sandi, pengecek format email, pemilih angka dengan batas minimal-maksimal, hingga tombol pilihan tunggal (<i>radio</i>) maupun pilihan jamak (<i>checkbox</i>) hanya dengan mengganti nilai atribut <code>type</code> tanpa kode JavaScript tambahan.",
    ]))
    parts.append(code_box(
        "HTML: Formulir pendaftaran siswa baru dengan ragam tipe &lt;input&gt;",
        '<form action="proses-daftar.php" method="POST">\n  <p>\n    <label for="nama">Nama Lengkap:</label><br>\n    <input type="text" id="nama" name="nama" placeholder="Masukkan nama sesuai ijazah" required>\n  </p>\n  <p>\n    <label for="sandi">Kata Sandi:</label><br>\n    <input type="password" id="sandi" name="sandi" required>\n  </p>\n  <p>\n    <label for="surel">Alamat Email:</label><br>\n    <input type="email" id="surel" name="surel" required>\n  </p>\n  <p>\n    <label for="umur">Umur:</label><br>\n    <input type="number" id="umur" name="umur" min="15" max="30">\n  </p>\n  <p>\n    <label>Jenis Kelamin:</label><br>\n    <input type="radio" id="laki" name="gender" value="L"> <label for="laki">Laki-Laki</label>\n    <input type="radio" id="perempuan" name="gender" value="P"> <label for="perempuan">Perempuan</label>\n  </p>\n  <button type="submit">Kirim Data Pendaftaran</button>\n</form>',
        allow_break=True
    ))
    parts.append(ss_fig("ss_10_02_form_pendaftaran.png", "Screenshot: Tampilan formulir pendaftaran siswa baru di browser dengan placeholder, password, email, number, dan radio button."))

    parts.append(sec("sec-10-3", "10.3 Pilihan Dropdown &lt;select&gt; dan Area Tulis &lt;textarea&gt;"))
    parts.append(def_alinea([
        "Tidak semua isian cocok memakai satu baris kotak <code>&lt;input&gt;</code>; ketika daftar pilihan cukup banyak seperti nama kota kita lebih ringkas memakai menu tarik-turun <code>&lt;select&gt;</code> berisi daftar <code>&lt;option&gt;</code>, sedangkan untuk menulis pesan panjang atau alamat multi-baris kita menyediakan kotak lapang <code>&lt;textarea&gt;</code> dengan ukuran baris (<code>rows</code>) dan kolom (<code>cols</code>).",
    ]))
    parts.append(code_box(
        "HTML: Menu pilihan &lt;select&gt; dan area komentar &lt;textarea&gt;",
        '<p>\n  <label for="kota">Kota Asal:</label>\n  <select id="kota" name="kota">\n    <option value="jakarta">Jakarta</option>\n    <option value="surabaya">Surabaya</option>\n    <option value="bandung">Bandung</option>\n  </select>\n</p>\n<p>\n  <label for="catatan">Catatan Tambahan:</label><br>\n  <textarea id="catatan" name="catatan" rows="4" cols="50"></textarea>\n</p>'
    ))
    parts.append(ss_fig("ss_10_03_select_textarea.png", "Screenshot: Hasil render elemen dropdown &lt;select&gt; dan kotak teks panjang &lt;textarea&gt;."))

    parts.append(sec("sec-10-4", "10.4 Panduan Lengkap Jenis Atribut type pada Input"))
    parts.append(def_alinea([
        "Mengapa satu tag <code>&lt;input&gt;</code> yang sama bisa tampil sebagai titik-titik rahasia, kalender tanggal, penggeser angka, hingga tombol pilih berkas? Rahasianya terletak pada atribut <code>type</code> yang bertindak layaknya sakelar mode penentu wujud dan perilaku kolom input di browser.",
    ]))
    parts.append(table_box(
        ["Kelompok", "Nilai Atribut type", "Fungsi Singkat"],
        [
            ["<b>Teks &amp; Rahasia</b>", "<code>text</code>, <code>password</code>, <code>email</code>, <code>url</code>, <code>tel</code>, <code>search</code>, <code>hidden</code>", "Teks biasa, sandi bertitik, cek format email/URL, papan angka telepon, kolom cari, nilai tersembunyi."],
            ["<b>Angka &amp; Waktu</b>", "<code>number</code>, <code>range</code>, <code>date</code>, <code>time</code>, <code>datetime-local</code>, <code>month</code>, <code>week</code>", "Angka bertombol naik-turun, tuas geser, pemilih kalender tanggal, jam, bulan, atau minggu."],
            ["<b>Pilihan &amp; Warna</b>", "<code>radio</code>, <code>checkbox</code>, <code>color</code>", "Pilihan tunggal bulat (satu saja), kotak centang jamak (banyak), dan pemilih palet warna."],
            ["<b>Aksi &amp; Berkas</b>", "<code>submit</code>, <code>reset</code>, <code>button</code>, <code>image</code>, <code>file</code>", "Kirim form, kosongkan form, tombol skrip, tombol gambar, dan pemilih file unggahan."],
        ],
        ["20%", "36%", "44%"]
    ))
    parts.append(code_box(
        "HTML: Demo gabungan ragam tipe input HTML5",
        '<form action="proses.php" method="POST">\n  Nama: <input type="text" name="nama" required>\n  Email: <input type="email" name="email" required>\n  Sandi: <input type="password" name="sandi" required>\n  Umur: <input type="number" name="umur" min="10" max="99">\n  Kepuasan: <input type="range" name="range" min="0" max="100">\n  Tanggal: <input type="date" name="tgl_lahir">\n  Minggu: <input type="week" name="minggu">\n  Warna: <input type="color" name="warna">\n  Foto: <input type="file" name="foto">\n  <input type="hidden" name="token" value="abc123">\n  <button type="submit">Kirim</button>\n</form>',
        "Tidak perlu menghafal seluruh jenis <code>type</code> sekaligus—jadikan tabel di atas sebagai rujukan cepat setiap kali merancang formulir."
    ))
    parts.append(ss_fig("ss_10_04_semua_input.png", "Screenshot: Demo visual gabungan berbagai jenis &lt;input&gt; HTML5 di browser."))

    parts.append(sec("sec-10-5", "10.5 Validasi Sederhana Tanpa JavaScript"))
    parts.append(def_alinea([
        "Pernah melihat formulir otomatis memunculkan peringatan merah sebelum sempat terkirim ketika ada kotak wajib yang masih kosong? Pemeriksaan kelayakan awal itu disebut validasi bawaan HTML5—yang cukup diaktifkan lewat tiga atribut tanpa satu baris JavaScript pun: <code>required</code> (mewajibkan kolom terisi), <code>placeholder</code> (menampilkan teks contoh abu-abu sementara), dan <code>pattern</code> (mencetak syarat pola karakter ketat semisal 8 digit angka <code>[0-9]{8}</code>).",
    ]))
    parts.append(code_box(
        "HTML: Validasi otomatis wajib isi dan pola 8 digit angka",
        '<label for="nisn">Nomor Induk Siswa (8 digit):</label>\n<input type="text" id="nisn" name="nisn"\n       placeholder="Contoh: 12345678"\n       pattern="[0-9]{8}" required>'
    ))
    parts.append(callout("danger", "Kesalahan Umum Form: Lupa Atribut name &amp; Tertukar dengan id", "Atribut <code>id</code> hanya dipakai sebagai pengait label CSS/JavaScript di browser, sedangkan satu-satunya identitas pengenal data yang dikirim ke server backend PHP adalah atribut <code>name</code>. Tanpa <code>name</code>, isi kotak input tidak akan terbaca oleh server!"))

    parts.append(ringkasan_bab(10, [
        "<code>&lt;form&gt;</code> membungkus input dengan pengatur <code>action</code> (file tujuan) dan <code>method</code> (<code>GET</code> atau <code>POST</code>).",
        "Gunakan variasi <code>type</code> pada <code>&lt;input&gt;</code>, <code>&lt;select&gt;</code> untuk dropdown, serta <code>&lt;textarea&gt;</code> untuk tulisan panjang.",
        "Manfaatkan <code>required</code>, <code>placeholder</code>, dan <code>pattern</code> untuk validasi ringan sisi browser, serta pastikan selalu memberi atribut <code>name</code>."
    ]))
    parts.append(latihan_bab(10, [
        "Jelaskan perbedaan fungsi atribut <code>id</code> dan atribut <code>name</code> ketika sebuah form dikirimkan ke backend PHP!",
        "Tulis baris tag <code>&lt;input&gt;</code> wajib isi untuk kolom nomor induk 6 digit angka dengan petunjuk bayangan."
    ], "Buat halaman <b>Formulir Pemesanan Kamar Hotel</b> yang memuat tanggal check-in (<code>type=\"date\"</code>), pilihan kelas kamar (dropdown <code>&lt;select&gt;</code>), dan jumlah tamu (<code>type=\"number\"</code>), lengkap dengan atribut <code>name</code> pada setiap input."))
    parts.append(chapter_close())

    return "\n".join(parts)
