"""Chapters 11-15, Closing, Appendices, Glossary & Index for BUKU AJAR HTML PERMATA (Mentor & Senior Engineer edition)."""

from helpers import (
    callout,
    chapter_close,
    chapter_open,
    code_box,
    def_alinea,
    diag_fig,
    glossary_az,
    latihan_bab,
    ringkasan_bab,
    sec,
    ss_fig,
    table_box,
    term_box,
)


def build_bab_11_to_end() -> str:
    parts = []

    # ==================== BAB 11 ====================
    parts.append(chapter_open(
        11,
        "Menyusun Data Terstruktur dengan Tabel HTML",
        [
            "Bayangkan membaca rapor nilai semester, jadwal kereta api, atau daftar harga menu jika semuanya ditulis memanjang sebagai kalimat paragraf—pasti pusing mencarinya. Di bab ini kita belajar menata data dua dimensi (baris dan kolom) secara rapi, semantik, dan aksesibel menggunakan <b>tabel HTML</b>."
        ]
    ))

    parts.append(sec("sec-11-1", "11.1 Mengenal Fungsi Tabel &amp; Komponen &lt;table&gt;, &lt;tr&gt;, &lt;th&gt;, &lt;td&gt;"))
    parts.append(def_alinea([
        "Kapan pun sebuah informasi mempunyai beberapa atribut berulang per baris—seperti nama siswa, kelas, dan skor ujian sekaligus—menyusunnya ke dalam kisi berbaris serta berkolom membuat mata pembaca jauh lebih cepat membandingkan data dibanding membaca cerita. Untuk keperluan penyajian data tabular tersebut, HTML merangkai empat komponen utama: <code>&lt;table&gt;</code> sebagai bingkai terluar, <code>&lt;tr&gt;</code> (<i>table row</i>) pembentuk tiap baris mendatar, <code>&lt;th&gt;</code> (<i>table header</i>) pencetak sel kepala kolom berhuruf tebal, serta <code>&lt;td&gt;</code> (<i>table data</i>) pengisi kotak data biasa.",
    ]))
    parts.append(code_box(
        "HTML: Tabel sederhana daftar nilai siswa",
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n  <meta charset="UTF-8">\n  <title>Contoh Tabel HTML</title>\n</head>\n<body>\n  <h2>Daftar Nilai Siswa</h2>\n  <table border="1">\n    <tr>\n      <th>Nama</th><th>Kelas</th><th>Nilai</th>\n    </tr>\n    <tr>\n      <td>Rian Budiman</td><td>XII RPL 1</td><td>90</td>\n    </tr>\n    <tr>\n      <td>Siti Aminah</td><td>XII RPL 2</td><td>88</td>\n    </tr>\n    <tr>\n      <td>Budi Santoso</td><td>XII RPL 1</td><td>95</td>\n    </tr>\n  </table>\n</body>\n</html>'
    ))
    parts.append(ss_fig("ss_11_02_tabel_sederhana.png", "Screenshot: Hasil render tabel HTML daftar nilai siswa di browser."))

    parts.append(sec("sec-11-2", "11.2 Merapikan Tabel dengan &lt;caption&gt;, &lt;thead&gt;, &lt;tbody&gt;, &lt;tfoot&gt;"))
    parts.append(def_alinea([
        "Menyusun tabel yang hanya berisi deretan <code>&lt;tr&gt;</code> bercampur menjadi satu menyulitkan pembaca layar disabilitas sekaligus membuat browser tidak tahu mana judul kolom tetap bila tabel suatu saat dicetak panjang. Supaya struktur tabel jelas dari kepala hingga kaki, HTML menyediakan tag <code>&lt;caption&gt;</code> tepat di bawah pembuka <code>&lt;table&gt;</code> sebagai judul resmi tabel, <code>&lt;thead&gt;</code> pembungkus baris judul kolom (lengkap atribut <code>scope=\"col\"</code> pada tiap <code>&lt;th&gt;</code>), <code>&lt;tbody&gt;</code> wilayah seluruh data isi, serta <code>&lt;tfoot&gt;</code> khusus baris total atau ringkasan bawah.",
    ]))
    parts.append(code_box(
        "HTML: Tabel terstruktur dengan caption, scope, thead, tbody, dan tfoot",
        '<table border="1">\n  <caption>Rekapitulasi Nilai Praktikum Pemrograman Web</caption>\n  <thead>\n    <tr>\n      <th scope="col">Nama</th>\n      <th scope="col">Kelas</th>\n      <th scope="col">Nilai</th>\n    </tr>\n  </thead>\n  <tbody>\n    <tr><td>Rian Budiman</td><td>XII RPL 1</td><td>90</td></tr>\n    <tr><td>Siti Aminah</td><td>XII RPL 2</td><td>88</td></tr>\n    <tr><td>Budi Santoso</td><td>XII RPL 1</td><td>95</td></tr>\n  </tbody>\n  <tfoot>\n    <tr><td colspan="2">Rata-rata Kelas</td><td>91</td></tr>\n  </tfoot>\n</table>',
        "Atribut <code>scope=\"col\"</code> memberi tahu alat pembaca layar bahwa sel <code>&lt;th&gt;</code> tersebut merupakan judul bagi seluruh kolom di bawahnya."
    ))
    parts.append(ss_fig("ss_11_03_tabel_semantik.png", "Screenshot: Hasil render tabel terbagi atas &lt;thead&gt;, &lt;tbody&gt;, dan baris ringkasan &lt;tfoot&gt;."))

    parts.append(sec("sec-11-3", "11.3 Menggabungkan Sel dengan colspan dan rowspan Secara Tepat"))
    parts.append(def_alinea([
        "Pernah menjumpai jadwal pelajaran di papan pengumuman sekolah yang jam istirahatnya membentang memanjang ke kanan menutupi semua hari, atau satu nama guru berdiri tinggi menjangkau dua jam pelajaran berturut-turut ke bawah? Teknik menyatukan kotak semacam fitur <i>Merge Cells</i> di Excel dijalankan memakai dua atribut: <code>colspan</code> untuk melebar mendatar melintasi beberapa kolom sekaligus, serta <code>rowspan</code> untuk memanjang ke bawah melewati beberapa baris.",
        "Kesalahan paling sering pemula saat memakai <code>rowspan=\"2\"</code> terjadi tepat pada baris kedua di bawahnya: karena slot kolom tersebut sudah diisi oleh sel baris pertama yang memanjang ke bawah, baris kedua tidak perlu menuliskan tag <code>&lt;td&gt;</code> untuk kolom yang sama (misalnya pada tabel 4 kolom di bawah, baris kedua cukup menulis 3 sel tersisa) agar kolom lainnya tidak terdorong geser keluar batas."
    ]))
    parts.append(diag_fig(
        "PENGGABUNGAN SEL COLSPAN VS ROWSPAN",
        """<div class="diag-grid-2">
          <div class="diag-box"><div class="diag-box-title"><code>colspan="2"</code> (Mendatar)</div>Satu sel melebar menampung 2 kolom ke kanan</div>
          <div class="diag-box green"><div class="diag-box-title"><code>rowspan="2"</code> (Vertikal)</div>Satu sel memanjang 2 baris &rarr; baris bawah kurangi 1 sel!</div>
        </div>""",
        "Gambar: Arah penggabungan kotak tabel memakai colspan (horizontal) dan rowspan (vertikal)."
    ))
    parts.append(code_box(
        "HTML: Praktik jadwal kelas memakai rowspan dan colspan",
        '<table border="1">\n  <caption>Jadwal Piket &amp; Belajar Lab</caption>\n  <thead>\n    <tr><th>Waktu</th><th>Senin</th><th>Selasa</th><th>Rabu</th></tr>\n  </thead>\n  <tbody>\n    <tr>\n      <td>08.00 - 09.30</td>\n      <td rowspan="2">Praktik HTML<br>(2 Sesi)</td>\n      <td>Matematika</td>\n      <td>Bahasa Inggris</td>\n    </tr>\n    <tr>\n      <td>09.30 - 11.00</td>\n      <!-- Senin dilewati karena diisi rowspan="2"! -->\n      <td>Basis Data</td>\n      <td>Desain UI</td>\n    </tr>\n    <tr>\n      <td>11.00 - 11.30</td>\n      <td colspan="3">ISTIRAHAT BERSAMA (3 Kolom Digabung)</td>\n    </tr>\n  </tbody>\n</table>',
        allow_break=True
    ))
    parts.append(ss_fig("ss_11_04_jadwal_span.png", "Screenshot: Hasil render jadwal memakai rowspan (kotak jam menyatu 2 baris) dan colspan (istirahat selebar 3 kolom)."))
    parts.append(callout("warn", "Gunakan Tabel Khusus Data, Bukan Tata Letak Halaman", "Jangan memaksa elemen <code>&lt;table&gt;</code> untuk mengatur posisi menu, kolom berita, atau kaki halaman. Gunakan tabel murni untuk data tabular; untuk tata letak web modern pakailah elemen semantik HTML5 (Bab 12)."))

    parts.append(ringkasan_bab(11, [
        "Tabel dibangun memakai <code>&lt;table&gt;</code>, <code>&lt;tr&gt;</code> per baris, <code>&lt;th&gt;</code> untuk tajuk kolom/baris (bersama <code>scope</code>), dan <code>&lt;td&gt;</code> untuk sel data.",
        "Tambahkan <code>&lt;caption&gt;</code> sebagai judul resmi tabel lalu kelompokkan baris menggunakan <code>&lt;thead&gt;</code>, <code>&lt;tbody&gt;</code>, dan <code>&lt;tfoot&gt;</code>.",
        "Atribut <code>colspan</code> menggabungkan sel secara horizontal, sementara <code>rowspan</code> memanjang vertikal dan mengurangi jumlah sel pada baris di bawahnya."
    ]))
    parts.append(latihan_bab(11, [
        "Mengapa pada baris kedua di bawah sel ber-<code>rowspan=\"2\"</code> kita harus mengurangi satu buah elemen <code>&lt;td&gt;</code>?",
        "Apa kegunaan meletakkan <code>&lt;caption&gt;</code> di dalam <code>&lt;table&gt;</code> dibanding sekadar menaruh <code>&lt;h2&gt;</code> di luar tabel?"
    ], "Buat tabel <b>Daftar Piket Mingguan (Senin–Rabu)</b> memakai <code>&lt;caption&gt;</code>, <code>&lt;thead&gt;</code> dengan <code>scope=\"col\"</code>, <code>&lt;tbody&gt;</code>, minimal satu <code>rowspan=\"2\"</code> untuk tugas dua shift berturut-turut, dan baris penutup Evaluasi Mingguan memakai <code>colspan</code>."))
    parts.append(chapter_close())

    # ==================== BAB 12 ====================
    parts.append(chapter_open(
        12,
        "Arsitektur Modern: Semantic HTML5 vs Div-Soup",
        [
            "Bayangkan membaca koran yang seluruh artikelnya dicetak polos seragam tanpa nama rubrik, tanpa kotak berita utama, dan tanpa kolom pojok. Di bab ini kita meninggalkan kebiasaan usang menumpuk kotak tak bermakna menuju arsitektur <b>Semantic HTML5</b> yang membuat robot pencari Google dan alat baca tunanetra langsung memahami peta halamanmu."
        ]
    ))

    parts.append(sec("sec-12-1", "12.1 Mengapa Kita Harus Menghindari Penyakit &quot;Div-Soup&quot;?"))
    parts.append(def_alinea([
        "Dahulu sebelum HTML5 lahir tahun 2014, pengembang tidak memiliki tag khusus untuk membedakan kepala situs, menu navigasi, isi artikel, maupun kaki halaman—akibatnya semua blok dibungkus seragam memakai kotak generik <code>&lt;div&gt;</code> bertumpuk berlapis-lapis atau dikenal sebagai penyakit <i>Div-Soup</i>. Pola kuno ini menyulitkan mesin pencari menemukan mana isi berita inti dan memaksa aplikasi pembaca layar harus membaca seluruh menu dari awal karena tidak ada penanda zona navigasi.",
    ]))
    parts.append(code_box(
        "HTML Lama (Penyakit Div-Soup — Hindari untuk Struktur Utama)",
        '<!-- Hindari menumpuk seluruh layout hanya dengan <div> generik -->\n<div id="header">\n  <div id="navigasi"><!-- Menu di sini --></div>\n</div>\n<div id="konten-utama">\n  <div id="artikel"><!-- Tulisan artikel di sini --></div>\n</div>\n<div id="kaki-bawah"><!-- Hak cipta --></div>'
    ))

    parts.append(sec("sec-12-2", "12.2 Mengenal Elemen Semantik Layout (&lt;article&gt; vs &lt;section&gt;)"))
    parts.append(def_alinea([
        "Agar setiap zona tata letak berbicara jelas mengenai tugasnya kepada peramban, HTML5 menghadirkan tujuh elemen struktur bermakna (<i>semantic landmark elements</i>) mulai dari kepala halaman hingga kaki halaman. Banyak pemula sering bingung membedakan <code>&lt;article&gt;</code> dan <code>&lt;section&gt;</code>: pegang uji mudah ini—pakai <code>&lt;article&gt;</code> untuk konten mandiri yang tetap utuh maknanya bila digunting dan dibagikan terpisah ke media sosial (seperti satu berita lengkap, postingan blog, atau kartu produk), sedangkan pakai <code>&lt;section&gt;</code> untuk bab pengelompokan tematik di dalam halaman (seperti bagian Sejarah dan bagian Visi-Misi).",
    ]))
    parts.append(table_box(
        ["Tag Semantik", "Peran Wilayah di Halaman Web"],
        [
            ["<code>&lt;header&gt;</code>", "Bagian kepala halaman atau pengantar artikel berisi judul situs, logo, dan slogan."],
            ["<code>&lt;nav&gt;</code>", "Wadah khusus kumpulan tautan menu navigasi utama website."],
            ["<code>&lt;main&gt;</code>", "Pusat konten utama halaman (hanya boleh ada tepat satu tag <code>&lt;main&gt;</code> yang terlihat per halaman)."],
            ["<code>&lt;article&gt;</code>", "Unit berita, tulisan blog, atau postingan mandiri yang utuh maknanya jika berdiri terpisah."],
            ["<code>&lt;section&gt;</code>", "Pembagi bab atau subkelompok tematik yang masih menjadi bagian dari dokumen induk."],
            ["<code>&lt;aside&gt;</code>", "Informasi pendamping di tepi konten utama (profil singkat penulis, artikel terkait, bilah samping)."],
            ["<code>&lt;footer&gt;</code>", "Kaki halaman di bagian bawah berisi hak cipta, tautan kontak, atau informasi penerbit."],
        ],
        ["22%", "78%"]
    ))
    parts.append(diag_fig(
        "PETA TATA LETAK SEMANTIC HTML5 MODERN",
        """<div class="diag-box slate" style="text-align:left;padding:6pt 8pt">
          <div class="diag-box" style="margin-bottom:4pt"><b><code>&lt;header&gt;</code></b> (Judul &amp; Logo) &bull; <b><code>&lt;nav&gt;</code></b> (Menu Navigasi)</div>
          <div class="diag-grid-3" style="margin-bottom:4pt">
            <div class="diag-box green" style="grid-column:span 2"><b><code>&lt;main&gt;</code></b> berisi <code>&lt;article&gt;</code> (mandiri) &amp; <code>&lt;section&gt;</code> (bab topik)</div>
            <div class="diag-box amber"><b><code>&lt;aside&gt;</code></b> (Info Samping)</div>
          </div>
          <div class="diag-box slate"><b><code>&lt;footer&gt;</code></b> (Hak Cipta &amp; Kontak)</div>
        </div>""",
        "Gambar: Pembagian zona tata letak standar industri menggunakan tag semantik HTML5."
    ))

    parts.append(sec("sec-12-3", "12.3 Elemen Pendukung: &lt;time&gt;, &lt;details&gt;, serta Pembungkus Netral"))
    parts.append(def_alinea([
        "Di luar tujuh penanda zona utama, HTML5 turut memperlengkapi developer dengan tag semantik mikro yang sangat praktis: <code>&lt;time&gt;</code> beratribut <code>datetime</code> agar tanggal terbit terbaca rapi oleh mesin pencari, serta pasangan <code>&lt;details&gt;</code> dan <code>&lt;summary&gt;</code> untuk menciptakan kotak tanya-jawab buka-tutup (<i>accordion</i>) tanpa sebaris JavaScript pun.",
        "Adapun dua pembungkus netral tanpa makna khusus—yakni <code>&lt;div&gt;</code> (sifat <i>block</i>) dan <code>&lt;span&gt;</code> (sifat <i>inline</i>)—tetap terpakai sah selama tujuannya semata sebagai pembantu penataan gaya visual CSS (seperti mengelompokkan dua kolom kartu dengan <code>&lt;div&gt;</code> atau memberi warna merah khusus pada satu kata lewat <code>&lt;span&gt;</code>)."
    ]))
    parts.append(code_box(
        "HTML: Menulis tanggal semantik &lt;time&gt; dan kotak tanya-jawab &lt;details&gt;",
        '<p>Diterbitkan pada <time datetime="2026-07-15">15 Juli 2026</time></p>\n\n<details>\n  <summary>Apakah belajar HTML5 wajib bisa matematika tinggi?</summary>\n  <p>Tidak! Fokus utama HTML adalah logika struktur dokumen, bukan rumus hitung rumit.</p>\n</details>'
    ))

    parts.append(sec("sec-12-4", "12.4 Contoh Kode Tata Letak Lengkap Berstandar Industri"))
    parts.append(def_alinea([
        "Supaya gambaran kerja sama ketujuh elemen wilayah beserta <code>&lt;time&gt;</code> terasa utuh, sekarang mari kita susun satu kerangka halaman portal berita mahasiswa dari baris pertama hingga baris penutup tanpa sepotong pun <i>Div-Soup</i>.",
    ]))
    parts.append(code_box(
        "HTML: Struktur lengkap portal berita berstandar Semantic HTML5",
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <title>Portal Berita Mahasiswa Permata</title>\n</head>\n<body>\n  <header>\n    <h1>Portal Berita Mahasiswa Permata</h1>\n  </header>\n  <nav>\n    <ul>\n      <li><a href="index.html">Beranda</a></li>\n      <li><a href="profil.html">Profil</a></li>\n      <li><a href="kontak.html">Kontak</a></li>\n    </ul>\n  </nav>\n  <main>\n    <article>\n      <h2>Mahasiswa Teknik Informatika Juara AI Internasional</h2>\n      <p>Dipublikasikan: <time datetime="2026-06-10">10 Juni 2026</time></p>\n      <p>Prestasi membanggakan diraih tim mahasiswa dalam kompetisi riset AI.</p>\n    </article>\n    <section>\n      <h3>Agenda Kegiatan Terdekat</h3>\n      <ul>\n        <li>Seminar Web Modern 2026</li>\n        <li>Bootcamp Backend Developer</li>\n      </ul>\n    </section>\n  </main>\n  <aside>\n    <h3>Profil Penulis</h3>\n    <p>Ditulis oleh Tim Redaksi Informatika.</p>\n  </aside>\n  <footer>\n    <p>&copy; 2026 Persatuan Mahasiswa Teknik Informatika</p>\n  </footer>\n</body>\n</html>',
        allow_break=True
    ))
    parts.append(ss_fig("ss_12_04_semantic_page.png", "Screenshot: Hasil render halaman Portal Berita Mahasiswa yang disusun memakai Semantic HTML5."))

    parts.append(ringkasan_bab(12, [
        "Hindari pola <i>Div-Soup</i> karena menyulitkan indeks SEO Google maupun navigasi pembaca layar disabilitas.",
        "Bedakan <code>&lt;article&gt;</code> (konten utuh mandiri seperti berita/kartu) dan <code>&lt;section&gt;</code> (bab pengelompokan topik halaman).",
        "Manfaatkan <code>&lt;time&gt;</code>, <code>&lt;details&gt;</code>/<code>&lt;summary&gt;</code>, serta gunakan <code>&lt;div&gt;</code>/<code>&lt;span&gt;</code> sebatas untuk kebutuhan tata gaya CSS."
    ]))
    parts.append(latihan_bab(12, [
        "Kapan sebuah kartu daftar produk di toko daring lebih tepat dibungkus tag <code>&lt;article&gt;</code> alih-alih sekadar <code>&lt;div&gt;</code>?",
        "Apa fungsi pasangan <code>&lt;details&gt;</code> dan <code>&lt;summary&gt;</code> ketika merancang bagian FAQ (Pertanyaan Populer) tanpa JavaScript?"
    ], "Buka salah satu portal berita nasional (misal Kompas atau Detik), lalu petakan zona layarnya ke tag <code>&lt;header&gt;</code>, <code>&lt;nav&gt;</code>, <code>&lt;main&gt;</code>, <code>&lt;article&gt;</code>, <code>&lt;aside&gt;</code>, dan <code>&lt;footer&gt;</code> dalam bentuk kerangka kode."))
    parts.append(chapter_close())

    # ==================== BAB 13 ====================
    parts.append(chapter_open(
        13,
        "SEO Teknikal &amp; Aksesibilitas Web Standar WCAG",
        [
            "Sebuah website sehebat apa pun isinya menjadi sia-sia jika tidak pernah ditemukan di halaman pertama Google ataupun tertutup aksesnya bagi pengguna tunanetra dan pengguna yang hanya memakai keyboard. Di bab ini kita menyatukan teknik <b>SEO Teknikal HTML</b> dan empat pilar standar internasional <b>WCAG (POUR)</b>."
        ]
    ))

    parts.append(sec("sec-13-1", "13.1 Cara Struktur Semantik Membantu SEO Google"))
    parts.append(def_alinea([
        "Berbeda dengan pengunjung manusia yang langsung memandang gambar berwarna dan tata letak visual, program pelacak otomatis Google (<i>Googlebot</i>) membaca dokumen HTML mentah baris demi baris layaknya tuna netra. Karena itulah kualitas struktur semantik HTML berperan besar dalam <i>Search Engine Optimization</i> (SEO Teknikal): tag <code>&lt;title&gt;</code> memberi judul hasil pencarian, satu <code>&lt;h1&gt;</code> menegaskan topik pokok halaman, <code>lang=\"id\"</code> mengarahkan sasaran pembaca berbahasa Indonesia, dan teks tautan yang deskriptif memberi tahu halaman apa yang dituju.",
    ]))
    parts.append(table_box(
        ["Aspek HTML", "Kebiasaan Buruk (Lemah SEO)", "Kebiasaan Baik (Kuat SEO)"],
        [
            ["<b>Judul Tautan</b>", "<code>&lt;a href=\"profil.html\"&gt;Klik di sini&lt;/a&gt;</code>", "<code>&lt;a href=\"profil.html\"&gt;Baca Profil Sekolah&lt;/a&gt;</code>"],
            ["<b>Heading Halaman</b>", "Banyak <code>&lt;h1&gt;</code> semata agar teks besar", "Tepat satu <code>&lt;h1&gt;</code> utama diikuti subjudul <code>&lt;h2&gt;</code> rapi"],
            ["<b>Bahasa &amp; Meta</b>", "Tag <code>&lt;html&gt;</code> polos tanpa deskripsi", "Set <code>lang=\"id\"</code> lengkap tag <code>&lt;title&gt;</code> &amp; <code>meta description</code>"],
        ],
        ["20%", "38%", "42%"]
    ))

    parts.append(sec("sec-13-2", "13.2 Empat Pilar Aksesibilitas WCAG (Prinsip POUR)"))
    parts.append(def_alinea([
        "Internet sejatinya dirancang Tim Berners-Lee untuk semua orang tanpa memandang kondisi fisik maupun perangkat yang dipakai—baik pengguna mata sehat, tunanetra pemakai pembaca layar, maupun penyandang gangguan motorik yang hanya mengoperasikan tombol keyboard. Untuk mengukur apakah suatu situs ramah untuk seluruh manusia, konsorsium W3C menetapkan pedoman WCAG berbasis empat pilar akronim POUR: <i>Perceivable</i> (terindrai), <i>Operable</i> (bisa dioperasikan), <i>Understandable</i> (mudah dipahami), dan <i>Robust</i> (tangguh di berbagai peramban).",
    ]))
    parts.append(table_box(
        ["Pilar WCAG (POUR)", "Arti Sederhana untuk Pemula", "Wujud Nyata dalam Kode HTML"],
        [
            ["<b>P &mdash; Perceivable</b><br>(Terindrai)", "Konten tidak mengandalkan satu indera (penglihatan) saja.", "Isi atribut <code>alt</code> pada <code>&lt;img&gt;</code>, caption video, dan kontras teks jelas."],
            ["<b>O &mdash; Operable</b><br>(Dapat Dioperasikan)", "Semua menu &amp; tombol bisa dipakai tanpa wajib mouse.", "Pakai tag asli <code>&lt;button&gt;</code> &amp; <code>&lt;a href&gt;</code> agar bisa dijelajahi tombol <code>Tab</code> keyboard."],
            ["<b>U &mdash; Understandable</b><br>(Mudah Dipahami)", "Bahasa, label formulir, dan aturan pengisian jelas terbaca.", "Pasang <code>lang=\"id\"</code>, kaitkan <code>&lt;label for&gt;</code>, dan susun navigasi konsisten."],
            ["<b>R &mdash; Robust</b><br>(Tangguh Lintas Alat)", "Kode rapi agar kompatibel di HP lama, desktop, hingga screen reader.", "Tulis tag valid tanpa lupa penutup dan hindari struktur bersarang terlarang."],
        ],
        ["22%", "34%", "44%"]
    ))

    parts.append(sec("sec-13-3", "13.3 Menggunakan Atribut ARIA (aria-label &amp; aria-hidden)"))
    parts.append(def_alinea([
        "Terkadang desain tombol antarmuka modern hanya memajang ikon ringkas tanpa kalimat—seperti tanda silang <code>&times;</code> di sudut jendela iklan atau ikon tiga garis menu—yang membuat pembaca layar sekadar mengeja nama simbol asing tersebut dengan membingungkan. Untuk menyelipkan keterangan suara yang manusiawi tanpa mengubah tampilan layar, kita memasang atribut ARIA (<i>Accessible Rich Internet Applications</i>): gunakan <code>aria-label</code> pada elemen tombol untuk memberi nama aksi bermakna, dan tambahkan <code>aria-hidden=\"true\"</code> pada huruf ikon hiasan di dalamnya agar pembaca layar tidak membacanya dua kali.",
    ]))
    parts.append(callout("tip", "Aturan Nomor Satu Sebelum Memakai ARIA", "Jangan pernah memakai ARIA untuk menambal elemen yang salah pilih tag (semisal menulis <code>&lt;div role=\"button\"&gt;</code>)! Bila HTML sudah menyediakan tag asli berfitur lengkap seperti <code>&lt;button&gt;</code>, <code>&lt;nav&gt;</code>, atau <code>&lt;a&gt;</code>, utamakan tag HTML asli terlebih dahulu."))
    parts.append(code_box(
        "HTML: Memadukan aria-label di tombol dengan aria-hidden pada simbol ikon",
        '<button type="button" aria-label="Tutup Jendela Iklan">\n  <span aria-hidden="true">&times;</span>\n</button>',
        "Saat tombol disorot tombol Tab, alat pembaca layar membacakan kalimat bersih: <i>\"Tombol Tutup Jendela Iklan\"</i> tanpa mengeja tanda kali."
    ))
    parts.append(ss_fig("ss_13_03_aria_button.png", "Screenshot: Tombol ikon tutup di browser beserta keterangan aksesibilitas suara dari atribut aria-label.", max_h="23mm"))

    parts.append(ringkasan_bab(13, [
        "Struktur semantik (<code>&lt;title&gt;</code>, satu <code>&lt;h1&gt;</code>, <code>lang=\"id\"</code>, tautan deskriptif) memperkuat peringkat SEO Teknikal di Google.",
        "Standar internasional <b>WCAG</b> berpegang pada empat prinsip <b>POUR</b>: <i>Perceivable</i>, <i>Operable</i>, <i>Understandable</i>, dan <i>Robust</i>.",
        "Gunakan tag semantik asli terlebih dahulu; pakai <code>aria-label</code> dan <code>aria-hidden=\"true\"</code> terutama untuk menyempurnakan tombol berbasis ikon."
    ]))
    parts.append(latihan_bab(13, [
        "Sebutkan keempat kepanjangan pilar <b>POUR</b> beserta satu contoh penerapannya di kode HTML!",
        "Mengapa menuliskan kata tautan <code>&lt;a href=\"#\"&gt;Klik di sini&lt;/a&gt;</code> buruk baik bagi SEO maupun pembaca layar?"
    ], "Audit salah satu halaman HTML buatanmu sebelumnya dengan menekan tombol <code>Tab</code> berulang-ulang di Chrome tanpa menyentuh mouse—pastikan semua menu serta input terjangkau fokus keyboard dan lengkapi satu tombol ikon memakai <code>aria-label</code> + <code>aria-hidden=\"true\"</code>."))
    parts.append(chapter_close())

    # ==================== BAB 14 ====================
    parts.append(chapter_open(
        14,
        "Detektif Kode: Chrome DevTools, Debugging &amp; Validasi W3C",
        [
            "Layaknya mekanik berpengalaman yang tidak pernah menebak-nebak kerusakan mesin dalam gelap, pengembang web andal punya kaca pembesar bawaan bernama <b>Chrome DevTools</b>. Di bab ini kita melatih insting detektif kode: membedah pohon DOM, mengintip kotak ukuran <i>Box Model</i>, menguji tampilan ukuran ponsel tanpa memegang HP, melacak bug tag, hingga meresmikan kelayakan kode lewat <b>W3C Validator</b>."
        ]
    ))

    parts.append(sec("sec-14-1", "14.1 Mengintip DOM, Box Model, &amp; Layar HP via Chrome DevTools"))
    parts.append(def_alinea([
        "Begitu halaman terlihat miring atau teks mendadak tidak rata, menatap editor kode semata sering tidak langsung mengungkap apa yang sebenarnya dirender browser. Untuk mengintip dapur kerja Chrome secara langsung, tekan tombol <code>F12</code> (atau klik kanan elemen &rarr; <i>Inspect</i>) guna membuka panel Chrome DevTools: panel <i>Elements</i> memperlihatkan susunan DOM nyata hasil perbaikan browser, kotak berlapis <i>Box Model</i> (<i>Content &rarr; Padding &rarr; Border &rarr; Margin</i>) menunjukkan penyebab jarak ruang suatu elemen, dan tombol ikon ponsel/tablet (<i>Toggle Device Toolbar</i> atau <code>Ctrl+Shift+M</code>) mensimulasikan tampilan layarmu di berbagai ukuran HP.",
    ]))
    parts.append(ss_fig("ss_14_01_devtools.png", "Screenshot: Fitur Inspect Element Chrome DevTools menyorot elemen &lt;h1&gt; dan memperlihatkan pohon DOM beserta Styles pada panel Elements."))
    parts.append(diag_fig(
        "ANATOMI BOX MODEL DI TAB STYLES DEVTOOLS",
        """<div class="diag-box slate" style="padding:5pt"><b>Margin</b> (Jarak luar antarelemen)
          <div class="diag-box amber" style="margin-top:4pt;padding:5pt"><b>Border</b> (Garis tepi bingkai kotak)
            <div class="diag-box green" style="margin-top:4pt;padding:5pt"><b>Padding</b> (Bantalan ruang di dalam bingkai)
              <div class="diag-box" style="margin-top:4pt"><b>Content</b> (Isi teks atau gambar asli elemen)</div>
            </div>
          </div>
        </div>""",
        "Gambar: Empat lapisan Box Model pada panel Computed/Styles DevTools dari dalam ke luar."
    ))

    parts.append(sec("sec-14-2", "14.2 Melacak &amp; Memperbaiki Bug Penulisan Tag HTML"))
    parts.append(def_alinea([
        "Tidak seperti bahasa pemrograman ketat yang langsung mogok saat kurang titik koma, browser modern bersifat sangat pemaaf (<i>error-tolerant</i>) dengan menebak maksud HTML yang rusak agar pengunjung tetap melihat halaman. Masalahnya, tebakan otomatis browser kerap menyisipkan penutup paksa di tempat keliru sehingga gaya huruf bocor ke bawah atau blok layout berantakan saat CSS diterapkan.",
    ]))
    parts.append(code_box(
        "HTML: Perbandingan bug penulisan tag vs perbaikan yang benar",
        '<!-- SALAH 1: Lupa menutup </strong> -> seluruh kalimat bawah ikut tebal -->\n<p>Pengumuman <strong>penting bagi siswa baru.</p>\n<p>Kalimat ini ikut tebal tak terduga.</p>\n\n<!-- SALAH 2: Urutan tutup tumpang tindih + salah eja atribut scr -->\n<p><b>Teks miring salah tutup</p></b>\n<img scr="foto.jpg" alt="Foto Kelas">\n\n<!-- BENAR: Tutup berurutan dari dalam ke luar (LIFO) & ejaan tepat -->\n<p>Pengumuman <strong>penting</strong> bagi siswa baru.</p>\n<p><strong>Teks penting tertata rapi.</strong></p>\n<img src="foto.jpg" alt="Foto Kelas">',
        allow_break=True
    ))
    parts.append(table_box(
        ["Jenis Kesalahan", "Gejala yang Muncul di Browser", "Cara Cepat Memperbaikinya"],
        [
            ["<b>Tag Tidak Tertutup</b>", "Gaya tulisan atau bingkai elemen bocor menular ke baris berikutnya.", "Sorot elemen di DevTools lalu cek apakah tag penutupnya hilang atau salah posisi."],
            ["<b>Urutan Tutup Silang</b>", "Struktur pohon DOM di DevTools tampak berlipat aneh.", "Tutup selalu anak tag paling dalam lebih dulu sebelum menutup tag induknya."],
            ["<b>Atribut Salah Ketik / Koma</b>", "Gambar pecah atau link gagal diklik karena <code>scr</code> atau lupa tanda kutip tutup.", "Cek warna penyorot sintaks di VS Code; warna string mendatar menandakan kutip belum tutup!"],
        ],
        ["22%", "36%", "42%"]
    ))

    parts.append(sec("sec-14-3", "14.3 Memeriksa Standar Kode di W3C Markup Validation Service"))
    parts.append(def_alinea([
        "Walaupun halaman sudah tampil normal di layar laptop sendiri, kita masih perlu memastikan tidak ada pelanggaran standar HTML tersembunyi—misalnya dua <code>id</code> kembar di halaman yang sama atau tag anak ditaruh di luar tempat sahnya. Di sinilah W3C Markup Validation Service (<code>https://validator.w3.org/</code>) bertindak sebagai pemeriksa kualitas otomatis yang mengurutkan <i>Error</i> (kesalahan struktur wajib dibenahi) dan <i>Warning</i> (saran penyempurnaan).",
    ]))
    parts.append("<p><b>Langkah Praktis Validasi:</b> Buka <code>https://validator.w3.org/</code>, pilih tab <b>Validate by Direct Input</b>, tempel seluruh kode HTML-mu mulai dari <code>&lt;!DOCTYPE html&gt;</code>, lalu klik tombol <b>Check</b>. Fokus benahi pesan <i>Error</i> dari baris paling atas karena satu tag tak tertutup sering memicu deretan peringatan palsu di bawahnya.</p>")
    parts.append(diag_fig(
        "ALUR PEMERIKSAAN KUALITAS HTML",
        """<div class="diag-row">
          <div class="diag-box" style="flex:1"><div class="diag-box-title">1. Tulis Kode</div>Susun HTML rapi di VS Code</div>
          <div class="diag-arrow">&rarr;</div>
          <div class="diag-box amber" style="flex:1"><div class="diag-box-title">2. DevTools (F12)</div>Cek DOM, Box Model, &amp; layar HP</div>
          <div class="diag-arrow">&rarr;</div>
          <div class="diag-box green" style="flex:1"><div class="diag-box-title">3. W3C Validator</div>Pastikan nol Error berstandar emas</div>
        </div>""",
        "Gambar: Siklus kerja deteksi dini bug DOM lewat Inspect Element hingga sertifikasi valid di W3C Validator."
    ))
    parts.append(ss_fig("ss_14_03_w3c_validator.png", "Screenshot: Contoh hasil pemeriksaan lolos standar W3C Markup Validation Service berwarna hijau bersih (No errors or warnings)."))

    parts.append(ringkasan_bab(14, [
        "<b>Chrome DevTools</b> (<code>F12</code>) membantu mengecek DOM nyata, memahami empat lapis <i>Box Model</i>, dan mengetes tampilan ponsel via <i>Device Toolbar</i> (<code>Ctrl+Shift+M</code>).",
        "Walaupun browser pemaaf, tag tanpa penutup, urutan tutup silang, dan salah ketik atribut tetap memicu bug tata letak.",
        "Uji berkas akhir di <b>W3C Validator</b> hingga bebas pesan <i>Error</i> sebelum halaman dipublikasikan."
    ]))
    parts.append(latihan_bab(14, [
        "Sebutkan urutan empat lapisan <i>Box Model</i> mulai dari isi terdalam hingga jarak terluar di panel Chrome DevTools!",
        "Mengapa saat memperbaiki hasil laporan <i>W3C Validator</i> sebaiknya kita selalu membenahi <i>Error</i> nomor paling atas terlebih dahulu?"
    ], "Salin seluruh kode HTML buatanmu di Bab 12 atau latihan Bab 10, tempelkan ke tab <i>Validate by Direct Input</i> di <code>https://validator.w3.org/</code>, catat bila ada pesan error, lalu perbaiki hingga bilah hijau kelulusan muncul."))
    parts.append(chapter_close())

    # ==================== BAB 15 ====================
    parts.append(chapter_open(
        15,
        "Proyek Akhir: Website Portofolio Sekolah Multi-Halaman",
        [
            "Selamat! Kamu sudah melintasi perjalanan panjang menguasai seluruh fondasi HTML modern dari nol mutlak hingga teknik debugging industri. Di bab puncak ini kita merangkai semua ilmu tersebut menjadi satu website portofolio multi-halaman utuh untuk <b>SMK Rekayasa Informatika Utama</b>.",
            "Seluruh proyek dikerjakan memakai <b>HTML5 murni</b> terlebih dahulu (tanpa PHP maupun CSS eksternal rumit) agar arsitektur semantik, navigasi antarfile, multimedia, tabel, dan formulirmu benar-benar kokoh sebelum kamu naik ke tingkat styling CSS atau pemrograman server PHP."
        ]
    ))

    parts.append(sec("sec-15-1", "15.1 Analisis Kebutuhan Konten &amp; Desain Layout"))
    parts.append(def_alinea([
        "Sebagaimana insinyur sipil menggambar denah bangunan sebelum memasang batu bata, pembangunan website multi-halaman diawali tahap analisis kebutuhan konten dan rancangan tata letak. Di langkah perencanaan ini kita menetapkan pembagian empat halaman saling terhubung—Beranda (<code>index.html</code>), Profil (<code>profil.html</code>), Galeri (<code>galeri.html</code>), dan Hubungi Kami (<code>kontak.html</code>)—beserta kerangka seragam <code>&lt;header&gt;</code>, <code>&lt;nav&gt;</code>, <code>&lt;main&gt;</code>, dan <code>&lt;footer&gt;</code> agar pengunjung selalu mengenali identitas situs saat berpindah halaman.",
    ]))

    parts.append(sec("sec-15-2", "15.2 Menyusun Struktur Folder Proyek Standar Industri"))
    parts.append(def_alinea([
        "Meletakkan file HTML, puluhan foto kegiatan, ikon tab browser, dan berkas rekaman video tercampur di satu folder polos akan memicu kekacauan ketika website mulai berkembang. Dengan membangun struktur folder terpisah berstandar industri, keempat halaman utama berada langsung di folder akar <code>my-school-website/</code>, seluruh foto serta favicon dikumpulkan ke subfolder <code>images/</code>, dan berkas video dimasukkan rapi ke subfolder <code>video/</code>.",
    ]))
    parts.append(term_box(
        "Struktur Folder Proyek: my-school-website/",
        "my-school-website/\n├── index.html\n├── profil.html\n├── galeri.html\n├── kontak.html\n├── images/\n│   ├── favicon.ico\n│   ├── favicon-32x32.png\n│   ├── gedung-lab.webp\n│   ├── perpustakaan.webp\n│   └── cover-video-kampus.jpg\n└── video/\n    ├── profil-sekolah.mp4\n    └── profil-sekolah.webm"
    ))

    parts.append(sec("sec-15-3", "15.3 Membuat Halaman Utama (index.html)"))
    parts.append(def_alinea([
        "Setiap server web di dunia secara otomatis mencari berkas bernama <code>index.html</code> sebagai gerbang depan utama begitu pengguna membuka alamat domain. Pada beranda proyek ini, kita memadukan kepala identitas situs di <code>&lt;header&gt;</code>, bilah navigasi daftar tak berurutan di <code>&lt;nav&gt;</code>, cuplikan berita kampus lengkap tanggal <code>&lt;time&gt;</code> di <code>&lt;article&gt;</code>, serta ringkasan ajakan membaca profil sekolah di <code>&lt;section&gt;</code>.",
    ]))
    parts.append(code_box(
        "HTML: Kode lengkap halaman beranda index.html",
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <title>Beranda - SMK Rekayasa Informatika Utama</title>\n  <link rel="icon" type="image/x-icon" href="images/favicon.ico">\n</head>\n<body>\n  <header>\n    <h1>SMK Rekayasa Informatika Utama</h1>\n    <p>Mencetak Generasi Unggul di Era Digital</p>\n  </header>\n  <nav>\n    <ul>\n      <li><a href="index.html"><strong>Beranda</strong></a></li>\n      <li><a href="profil.html">Profil Sekolah</a></li>\n      <li><a href="galeri.html">Galeri Kegiatan</a></li>\n      <li><a href="kontak.html">Hubungi Kami</a></li>\n    </ul>\n  </nav>\n  <main>\n    <article>\n      <h2>SMK Rekayasa Informatika Gelar Coding Bootcamp Intensif</h2>\n      <p>Diterbitkan pada: <time datetime="2026-07-15">15 Juli 2026</time></p>\n      <p>Lebih dari 100 siswa antusias mengikuti Coding Bootcamp untuk menyiapkan talenta era industri 4.0.</p>\n    </article>\n    <section>\n      <h3>Tentang Kami</h3>\n      <p>Sekolah kejuruan berfokus pada pengembangan talenta teknologi informasi dan komunikasi.</p>\n      <p><a href="profil.html">Baca selengkapnya tentang Profil Sekolah kami.</a></p>\n    </section>\n  </main>\n  <footer>\n    <p>Hak Cipta dilindungi undang-undang. &copy; 2026 SMK Rekayasa Informatika Utama</p>\n  </footer>\n</body>\n</html>',
        allow_break=True
    ))
    parts.append(ss_fig("ss_15_03_index.png", "Screenshot: Hasil render halaman beranda index.html proyek akhir di Chrome."))

    parts.append(sec("sec-15-4", "15.4 Membuat Halaman Profil dan Prestasi (profil.html)"))
    parts.append(def_alinea([
        "Begitu tautan Profil Sekolah diklik di menu navigasi, halaman <code>profil.html</code> mempresentasikan sejarah berdirinya sekolah beserta Visi dan Misi yang dirangkai secara sistematis memakai pembungkus <code>&lt;section&gt;</code> dan daftar berurut <code>&lt;ol&gt;</code>, sambil menjaga <code>&lt;header&gt;</code>, <code>&lt;nav&gt;</code>, dan <code>&lt;footer&gt;</code> tetap konsisten di posisinya.",
    ]))
    parts.append(code_box(
        "HTML: Kode halaman profil profil.html",
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <title>Profil Sekolah - SMK Rekayasa Informatika Utama</title>\n  <link rel="icon" type="image/x-icon" href="images/favicon.ico">\n</head>\n<body>\n  <header>\n    <h1>Profil Lengkap Sekolah</h1>\n    <p>SMK Rekayasa Informatika Utama</p>\n  </header>\n  <nav>\n    <ul>\n      <li><a href="index.html">Beranda</a></li>\n      <li><a href="profil.html"><strong>Profil Sekolah</strong></a></li>\n      <li><a href="galeri.html">Galeri Kegiatan</a></li>\n      <li><a href="kontak.html">Hubungi Kami</a></li>\n    </ul>\n  </nav>\n  <main>\n    <section>\n      <h2>Sejarah Berdiri</h2>\n      <p>Didirikan pada tahun 2005 dengan 1 program keahlian RPL hingga menjadi salah satu sekolah rujukan nasional.</p>\n    </section>\n    <section>\n      <h2>Visi dan Misi</h2>\n      <h3>Visi:</h3>\n      <p>Menjadi pusat pendidikan teknologi kejuruan terunggul bertaraf internasional pada tahun 2030.</p>\n      <h3>Misi:</h3>\n      <ol>\n        <li>Menyelenggarakan pembelajaran berbasis proyek (<i>Project-Based Learning</i>) standar industri.</li>\n        <li>Menjalin kemitraan dengan perusahaan teknologi multinasional.</li>\n      </ol>\n    </section>\n  </main>\n  <footer>\n    <p>Hak Cipta dilindungi undang-undang. &copy; 2026 SMK Rekayasa Informatika Utama</p>\n  </footer>\n</body>\n</html>',
        allow_break=True
    ))
    parts.append(ss_fig("ss_15_04_profil.png", "Screenshot: Hasil render halaman profil sekolah profil.html di browser."))

    parts.append(sec("sec-15-5", "15.5 Pembuatan Halaman Galeri (galeri.html)"))
    parts.append(def_alinea([
        "Agar dokumentasi fasilitas kampus dan rekaman profil video tampil ringkas sekaligus ramah kuota pengunjung, halaman <code>galeri.html</code> memadukan gambar berformat ringan WebP di dalam <code>&lt;figure&gt;</code> beserta <code>&lt;figcaption&gt;</code> (lengkap dimensi pasti mencegah layout melonjak) dengan elemen pemutar <code>&lt;video controls&gt;</code> bersampul <code>poster</code>.",
    ]))
    parts.append(code_box(
        "HTML: Kode halaman galeri.html memakai figure, WebP, dan video",
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <title>Galeri Kegiatan - SMK Rekayasa Informatika Utama</title>\n  <link rel="icon" type="image/x-icon" href="images/favicon.ico">\n</head>\n<body>\n  <header>\n    <h1>Galeri Visual Sekolah</h1>\n    <p>Dokumentasi Kegiatan dan Fasilitas Pembelajaran Kami</p>\n  </header>\n  <nav>\n    <ul>\n      <li><a href="index.html">Beranda</a></li>\n      <li><a href="profil.html">Profil Sekolah</a></li>\n      <li><a href="galeri.html"><strong>Galeri Kegiatan</strong></a></li>\n      <li><a href="kontak.html">Hubungi Kami</a></li>\n    </ul>\n  </nav>\n  <main>\n    <h2>Album Foto Fasilitas Unggulan</h2>\n    <figure>\n      <img src="images/gedung-lab.webp" alt="Gedung Laboratorium Komputer modern" width="400" height="250" loading="lazy">\n      <figcaption>Laboratorium Desain Grafis &amp; Pengembangan Perangkat Lunak</figcaption>\n    </figure>\n    <h2>Video Profil Sekolah</h2>\n    <video controls width="640" poster="images/cover-video-kampus.jpg">\n      <source src="video/profil-sekolah.mp4" type="video/mp4">\n      Maaf, browsermu tidak mendukung pemutar video langsung.\n    </video>\n  </main>\n  <footer>\n    <p>Hak Cipta dilindungi undang-undang. &copy; 2026 SMK Rekayasa Informatika Utama</p>\n  </footer>\n</body>\n</html>',
        allow_break=True
    ))
    parts.append(ss_fig("ss_15_05_galeri.png", "Screenshot: Hasil render halaman galeri.html memuat dokumentasi foto dan pemutar video profil."))

    parts.append(sec("sec-15-6", "15.6 Pembuatan Halaman Kontak (kontak.html)"))
    parts.append(def_alinea([
        "Halaman penutup <code>kontak.html</code> menyatukan formulir elektronik calon pendaftar lengkap validasi <code>required</code> dan pasangan <code>&lt;label for&gt;</code> bersama sematan peta lokasi Google Maps menggunakan <code>&lt;iframe&gt;</code> ber-<code>title</code> aksesibel. Selama belum terhubung dengan bahasa backend seperti PHP, atribut <code>action=\"#\"</code> sementara menampung uji coba isian formulir di sisi browser.",
    ]))
    parts.append(code_box(
        "HTML: Kode halaman kontak.html lengkap dengan form &amp; peta",
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <title>Hubungi Kami - SMK Rekayasa Informatika Utama</title>\n  <link rel="icon" type="image/x-icon" href="images/favicon.ico">\n</head>\n<body>\n  <header>\n    <h1>Formulir Hubungi Kami</h1>\n    <p>Silakan kirim pertanyaan atau permohonan informasi sekolah di bawah ini</p>\n  </header>\n  <nav>\n    <ul>\n      <li><a href="index.html">Beranda</a></li>\n      <li><a href="profil.html">Profil Sekolah</a></li>\n      <li><a href="galeri.html">Galeri Kegiatan</a></li>\n      <li><a href="kontak.html"><strong>Hubungi Kami</strong></a></li>\n    </ul>\n  </nav>\n  <main>\n    <h2>Formulir Kontak Elektronik</h2>\n    <form action="#" method="GET">\n      <p>\n        <label for="pengirim">Nama Lengkap Anda:</label><br>\n        <input type="text" id="pengirim" name="nama_pengirim" placeholder="Contoh: Budi Santoso" required>\n      </p>\n      <p>\n        <label for="surel">Alamat Email Aktif:</label><br>\n        <input type="email" id="surel" name="email_pengirim" placeholder="nama@email.com" required>\n      </p>\n      <p>\n        <label for="kategori">Kategori Pertanyaan:</label><br>\n        <select id="kategori" name="kategori_pertanyaan">\n          <option value="pendaftaran">Penerimaan Siswa Baru (PPDB)</option>\n          <option value="kerjasama">Kerjasama Industri / Instansi</option>\n          <option value="umum">Informasi Umum</option>\n        </select>\n      </p>\n      <p>\n        <label for="pesan">Pesan Pertanyaan:</label><br>\n        <textarea id="pesan" name="pesan_kontak" rows="4" cols="50" placeholder="Tuliskan pertanyaan secara detail..." required></textarea>\n      </p>\n      <button type="submit">Kirim Pesan Sekarang</button>\n    </form>\n    <h2>Lokasi Peta Google Maps</h2>\n    <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3957.69!2d112.74!3d-7.27!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1" title="Peta Lokasi Kampus SMK Rekayasa Informatika Utama" width="100%" height="280" style="border:0;" allowfullscreen loading="lazy"></iframe>\n  </main>\n  <footer>\n    <p>Hak Cipta dilindungi undang-undang. &copy; 2026 SMK Rekayasa Informatika Utama</p>\n  </footer>\n</body>\n</html>',
        allow_break=True
    ))
    parts.append(ss_fig("ss_15_06_kontak.png", "Screenshot: Hasil render formulir elektronik pada halaman kontak.html di Chrome."))

    parts.append(sec("sec-15-7", "15.7 Pengujian Navigasi Akhir &amp; Validasi W3C"))
    parts.append(def_alinea([
        "Sebuah website profesional tidak pernah langsung dilepas begitu selesai diketik sebelum melalui pemeriksaan mutu akhir (<i>Quality Assurance</i>). Sebelum proyek portofolio ini dipamerkan atau diunggah ke internet, jalankan empat langkah uji lapangan berikut untuk memastikan seluruh jalur, tampilan layar HP, aksesibilitas keyboard, dan validitas HTML-nya lulus sempurna.",
    ]))
    parts.append("""<ul>
      <li><b>Uji Jalur Navigasi &amp; Gambar:</b> Buka folder proyek lewat <i>Live Server</i> VS Code dari <code>index.html</code>, klik bergantian seluruh menu Beranda, Profil, Galeri, dan Kontak (bolak-balik) untuk memastikan bebas galat <i>404 Not Found</i> dan gambar WebP tampil utuh.</li>
      <li><b>Uji Layar Ponsel (DevTools):</b> Tekan <code>F12</code> lalu aktifkan <i>Toggle Device Toolbar</i> guna mengecek keterbacaan teks serta ruang form di layar selebar 375px.</li>
      <li><b>Uji Keyboard Tanpa Mouse:</b> Tekan tombol <code>Tab</code> berulang-ulang di <code>kontak.html</code> dan pastikan semua kotak input serta tombol dapat difokuskan urut.</li>
      <li><b>Uji Validitas W3C:</b> Validasi seluruh kode keempat halaman di <code>https://validator.w3.org</code> hingga bebas pesan kesalahan.</li>
    </ul>""")

    parts.append(ringkasan_bab(15, [
        "Proyek portofolio multi-halaman terencana memisahkan berkas HTML utama ke akar folder proyek dan aset media ke folder <code>images/</code> serta <code>video/</code>.",
        "Keempat halaman (<code>index.html</code>, <code>profil.html</code>, <code>galeri.html</code>, <code>kontak.html</code>) memakai kerangka semantik seragam dan <i>relative path</i>.",
        "Pengujian tautan lewat Live Server, uji keyboard + layar HP di DevTools, serta validasi di W3C Validator memastikan website kokoh sebelum lanjut ke CSS dan PHP."
    ]))
    parts.append(latihan_bab(15, [
        "Susun keempat berkas HTML proyek akhir di dalam satu folder <code>my-school-website/</code> di komputermu dan uji seluruh tautan navigasi antarmuka secara bolak-balik.",
        "Tambahkan satu halaman baru bernama <code>prestasi.html</code> berisi tabel daftar kejuaraan sekolah (memakai <code>&lt;caption&gt;</code>, <code>&lt;thead&gt;</code>, <code>&lt;tbody&gt;</code>, dan minimal satu <code>colspan</code>), lalu tautkan dari seluruh menu <code>&lt;nav&gt;</code>!"
    ], "Sesuaikan keempat halaman di proyek <code>my-school-website/</code> menjadi website portofolio pribadimu sendiri (Beranda, Tentang, Karya, Kontak) lalu uji kevalidannya hingga nol error di W3C Validator."))
    parts.append(chapter_close())

    # ==================== KATA PENUTUP PENULIS ====================
    parts.append("""
<div class="page-break" id="penutup">
  <h1 class="section-heading-center">KATA PENUTUP PENULIS</h1>
  <h2>Langkah Selanjutnya Menuju Web Developer Andal</h2>
  <p>Perjalanan panjang yang luar biasa telah kita tempuh bersama-sama dari nol mutlak—bahkan bila kamu baru mengenal istilah server dan folder ekstensi hari ini—hingga berhasil menyusun karya nyata website portofolio multi-halaman berstandar modern.</p>
  <p>Ingatlah selalu bahwa dunia teknologi web terus hidup (<i>Living Standard</i>) dan berkembang. Asah terus kebiasaan mengetik kode bersih secara konsisten, jaga disiplin penulisan tag semantik beserta aksesibilitas WCAG, dan jangan pernah takut melihat daftar kesalahan di Inspect Element atau W3C Validator—justru dari sanalah keahlian rekayasa perangkat lunakmu tumbuh paling tajam.</p>
  <p>Setelah fondasi struktur HTML ini kokoh di tanganmu, petualangan berikutnya menanti di depan: menghias tampilan dengan <b>CSS</b>, menambah logika interaktif dengan <b>JavaScript</b>, serta mengolah formulir dan database lewat seri buku berikutnya <b>PHP &amp; MySQL</b>.</p>
  <p><b>Selamat berkarya, dan mari terus membangun internet Indonesia yang cerdas, inklusif, dan berkelas dunia!</b></p>
</div>
""")

    # ==================== LAMPIRAN ====================
    parts.append("""
<div class="page-break" id="lampiran-a">
  <h1 class="section-heading-center">LAMPIRAN</h1>
  <h2>Lampiran A: Referensi Cepat Tag &amp; Atribut HTML5</h2>
  <p>Tabel ringkasan tag dan atribut inti yang paling sering dipakai sepanjang buku, dikelompokkan per kategori:</p>
""")
    parts.append(table_box(
        ["Kategori", "Tag / Atribut Kunci", "Kegunaan Singkat (Bab)"],
        [
            ["<b>Fondasi &amp; Head</b>", "<code>&lt;!DOCTYPE html&gt;</code>, <code>&lt;html lang=\"id\"&gt;</code>, <code>&lt;head&gt;</code>, <code>&lt;body&gt;</code>, <code>&lt;title&gt;</code>, <code>&lt;meta charset=\"UTF-8\"&gt;</code>, <code>&lt;meta name=\"viewport\"&gt;</code>, <code>&lt;link rel=\"icon\"&gt;</code>", "Deklarasi standar HTML5, zona kepala/tubuh, judul tab, pengodean UTF-8, skala ponsel, favicon (Bab 4, 5)."],
            ["<b>Teks &amp; Daftar</b>", "<code>&lt;h1&gt;</code>–<code>&lt;h6&gt;</code>, <code>&lt;p&gt;</code>, <code>&lt;hr&gt;</code>, <code>&lt;br&gt;</code>, <code>&lt;strong&gt;</code>, <code>&lt;em&gt;</code>, <code>&lt;mark&gt;</code>, <code>&lt;blockquote&gt;</code>, <code>&lt;ul&gt;</code>, <code>&lt;ol&gt;</code>, <code>&lt;dl&gt;</code>", "Hierarki judul, paragraf, baris baru, penekanan semantik, daftar biasa/bersarang/istilah (Bab 6, 7)."],
            ["<b>Navigasi &amp; Aksi</b>", "<code>&lt;a href=\"...\"&gt;</code>, <code>target=\"_blank\"</code>, <code>rel=\"noopener noreferrer\"</code>, <code>download</code>, <code>#id</code>, <code>../</code>, <code>&lt;button type=\"...\"&gt;</code>", "Tautan eksternal/internal/anchor, path relatif folder, unduh berkas, serta tombol aksi (Bab 8)."],
            ["<b>Multimedia</b>", "<code>&lt;img src=\"...\" alt=\"...\"&gt;</code>, <code>width/height</code>, <code>loading=\"lazy\"</code>, <code>&lt;figure&gt;</code>, <code>&lt;figcaption&gt;</code>, <code>&lt;audio controls&gt;</code>, <code>&lt;video controls&gt;</code>, <code>&lt;iframe title=\"...\"&gt;</code>", "Gambar aksesibel WebP/SVG berketerangan, pemutar media bawaan, dan sematan eksternal (Bab 9)."],
            ["<b>Form &amp; Tabel</b>", "<code>&lt;form action method&gt;</code>, <code>&lt;label for&gt;</code>, <code>&lt;input type=\"...\"&gt;</code>, <code>&lt;select&gt;</code>, <code>&lt;textarea&gt;</code>, <code>required</code>, <code>&lt;table&gt;</code>, <code>&lt;caption&gt;</code>, <code>&lt;thead&gt;</code>, <code>colspan</code>, <code>rowspan</code>", "Input terikat label, validasi bawaan tanpa JS, dan penyusunan data tabel semantik (Bab 10, 11)."],
            ["<b>Semantik &amp; ARIA</b>", "<code>&lt;header&gt;</code>, <code>&lt;nav&gt;</code>, <code>&lt;main&gt;</code>, <code>&lt;article&gt;</code>, <code>&lt;section&gt;</code>, <code>&lt;aside&gt;</code>, <code>&lt;footer&gt;</code>, <code>&lt;time&gt;</code>, <code>&lt;details&gt;</code>, <code>aria-label</code>, <code>aria-hidden</code>", "Struktur halaman ramah SEO Google &amp; standar POUR pembaca layar (Bab 12, 13)."],
        ],
        ["20%", "42%", "38%"]
    ))

    parts.append('<h2 id="lampiran-b">Lampiran B: Pemecahan Masalah &amp; Error Umum HTML</h2>')
    parts.append(table_box(
        ["Gejala di Browser", "Penyebab Umum", "Langkah Perbaikan"],
        [
            ["<b>File dibuka menampilkan teks kode mentah</b>", "Nama file berekstensi ganda tersembunyi di Windows (<code>index.html.txt</code>).", "Aktifkan <i>File name extensions</i> di File Explorer lalu ubah namanya murni menjadi <code>.html</code>."],
            ["<b>Gambar gagal muncul / error 404</b>", "Salah eja <code>scr</code>, salah huruf besar-kecil, atau lupa naik folder <code>../</code>.", "Periksa nama tepat file &amp; huruf kecil/besar jalur folder (mis. <code>../images/foto.webp</code>) lalu cek ejaan <code>src</code>."],
            ["<b>Simbol mata uang / emoji jadi kotak aneh</b>", "Belum menulis <code>&lt;meta charset=\"UTF-8\"&gt;</code> di dalam <code>&lt;head&gt;</code>.", "Tambahkan <code>&lt;meta charset=\"UTF-8\"&gt;</code> pada baris paling awal <code>&lt;head&gt;</code>."],
            ["<b>Video atau audio hanya diam tanpa tombol</b>", "Lupa menulis atribut <code>controls</code> di tag <code>&lt;video&gt;</code> / <code>&lt;audio&gt;</code>.", "Tambahkan <code>controls</code> seperti <code>&lt;video controls&gt;</code>."],
            ["<b>Kolom tabel geser berantakan ke kanan</b>", "Memakai <code>rowspan=\"2\"</code> namun baris bawah masih menulis jumlah <code>&lt;td&gt;</code> penuh.", "Kurangi jumlah <code>&lt;td&gt;</code> pada baris kedua sebanyak sel yang terserap <code>rowspan</code> dari baris atas."],
            ["<b>Data input tidak terbaca saat form dikirim</b>", "Kolom input hanya memiliki <code>id</code> tanpa atribut <code>name</code>.", "Tambahkan atribut <code>name=\"nama_kolom\"</code> di setiap elemen input maupun <code>select</code>/<code>textarea</code>."],
        ],
        ["28%", "34%", "38%"]
    ))

    parts.append('<h2 id="lampiran-c">Lampiran C: Shortcut VS Code, Emmet &amp; Referensi Resmi</h2>')
    parts.append(table_box(
        ["Pintasan / Alat", "Fungsi Utama", "Kapan Dipakai"],
        [
            ["<code>!</code> + <code>Tab</code>", "Hasilkan kerangka dasar HTML5 lengkap otomatis", "Setiap kali membuat file <code>.html</code> baru"],
            ["<code>ul&gt;li*5</code> + <code>Tab</code>", "Buat daftar <code>&lt;ul&gt;</code> berisi 5 elemen <code>&lt;li&gt;</code> sekaligus", "Menyusun menu navigasi maupun poin daftar"],
            ["<code>Alt + Shift + F</code>", "Merapikan indentasi dokumen otomatis (Format Document)", "Setelah menyunting atau menempel kode panjang"],
            ["<code>F12</code> / <code>Ctrl+Shift+M</code>", "Membuka panel <i>Elements</i> DevTools / simulasi layar ponsel", "Melacak tag bocor, mengecek Box Model, dan menguji tampilan HP"],
            ["<code>Ctrl + /</code>", "Menonaktifkan/menulis komentar <code>&lt;!-- ... --&gt;</code>", "Menulis catatan penjelas di berkas HTML"],
        ],
        ["26%", "42%", "32%"]
    ))
    parts.append("<p><b>Referensi Resmi Belajar Lanjut:</b> Dokumentasi pengembang web paling terpercaya dan ramah pemula tersedia di <b>MDN Web Docs (developer.mozilla.org)</b>, spesifikasi resmi <b>WHATWG HTML Living Standard (html.spec.whatwg.org)</b>, alat uji kecocokan fitur <b>Can I Use (caniuse.com)</b>, serta validasi kode di <b>W3C Validator (validator.w3.org)</b>.</p>")
    parts.append("</div>\n")

    # ==================== GLOSARIUM & INDEKS ====================
    parts.append("""
<div class="page-break" id="glosarium">
  <h1 class="section-heading-center">GLOSARIUM A&ndash;Z &amp; INDEKS</h1>
  <p>Daftar istilah penting pengembang web dan HTML yang muncul sepanjang buku, disusun secara alfabetis:</p>
""")
    glossary = [
        ("Absolute Path", "Alamat tautan lengkap beserta protokolnya (misalnya <code>https://permatauimadura.com</code>) untuk merujuk ke situs eksternal."),
        ("ARIA (Accessible Rich Internet Applications)", "Atribut bantu aksesibilitas seperti <code>aria-label</code> dan <code>aria-hidden</code> agar tombol ikon dipahami oleh pembaca layar."),
        ("Atribut", "Informasi konfigurasi tambahan berpasangan <code>nama=\"nilai\"</code> yang ditulis di dalam tag pembuka HTML."),
        ("Block Element", "Elemen yang selalu memulai baris baru dan mengambil lebar penuh kontainernya (seperti <code>&lt;h1&gt;</code>, <code>&lt;p&gt;</code>, <code>&lt;div&gt;</code>)."),
        ("Box Model", "Konsep empat lapisan kotak elemen di browser (<i>Content &rarr; Padding &rarr; Border &rarr; Margin</i>) yang dapat diamati lewat DevTools."),
        ("Client &amp; Server", "Client adalah browser pengguna yang meminta halaman web (<i>request</i>), sedangkan Server adalah komputer penyimpan file yang mengirim jawaban (<i>response</i>)."),
        ("DOCTYPE (Document Type Declaration)", "Deklarasi <code>&lt;!DOCTYPE html&gt;</code> di baris pertama untuk mengaktifkan Standards Mode HTML5 dan mencegah Quirks Mode."),
        ("DOM (Document Object Model)", "Representasi pohon hierarki hubungan antarelemen HTML di memori browser (<i>Parent</i>, <i>Child</i>, dan <i>Sibling</i>)."),
        ("Elemen HTML", "Kesatuan utuh yang mencakup tag pembuka, atribut, isi konten, hingga tag penutup (seperti <code>&lt;p class=\"a\"&gt;Teks&lt;/p&gt;</code>)."),
        ("Emmet", "Fitur pintasan bawaan di editor seperti VS Code untuk mengembangkan singkatan pendek (<code>!</code>, <code>ul&gt;li*3</code>) menjadi HTML lengkap."),
        ("Favicon", "Ikon mini penanda identitas website pada bilah tab browser dan daftar markah buku."),
        ("Form HTML", "Wadah <code>&lt;form&gt;</code> pengumpul masukan pengguna dengan pengatur tujuan <code>action</code> dan jalur pengiriman <code>method</code> (<code>GET</code>/<code>POST</code>)."),
        ("GET &amp; POST", "Dua metode pengiriman data form HTML: <code>GET</code> menempelkan kata kunci ke URL untuk pencarian, sedangkan <code>POST</code> membungkus data sensitif di dalam badan paket HTTP."),
        ("HTML (Hypertext Markup Language)", "Bahasa penanda standar pembentuk kerangka semantik halaman web."),
        ("HTML Entities", "Kode entitas berawalan <code>&amp;</code> dan berakhiran <code>;</code> (seperti <code>&amp;lt;</code>, <code>&amp;copy;</code>, <code>&amp;nbsp;</code>) untuk mencetak karakter khusus secara aman."),
        ("Inline Element", "Elemen yang mengalir di baris yang sama dan hanya mengambil ruang selebar isinya (seperti <code>&lt;strong&gt;</code>, <code>&lt;em&gt;</code>, <code>&lt;span&gt;</code>)."),
        ("Living Standard", "Model standar HTML5 modern oleh WHATWG yang terus diperbarui berkelanjutan tanpa dibekukan pada nomor versi kaku."),
        ("Meta Tag", "Tag informasi balik layar di dalam <code>&lt;head&gt;</code> untuk mengatur pengodean karakter UTF-8, deskripsi SEO Google, hingga ukuran layar viewport ponsel."),
        ("Nested List", "Daftar bersarang berupa penempatan sub-daftar <code>&lt;ul&gt;</code>/<code>&lt;ol&gt;</code> di dalam elemen induk <code>&lt;li&gt;</code>."),
        ("POUR (Prinsip WCAG)", "Empat pilar standar aksesibilitas web internasional: <i>Perceivable</i>, <i>Operable</i>, <i>Understandable</i>, dan <i>Robust</i>."),
        ("Quirks Mode", "Mode kecocokan browser kuno yang memicu tampilan berantakan apabila file HTML lupa menyertakan deklarasi <code>&lt;!DOCTYPE html&gt;</code>."),
        ("Relative Path", "Alamat tautan berbasis lokasi folder file aktif (misal <code>profil.html</code>, <code>images/foto.webp</code>, atau <code>../index.html</code>)."),
        ("Semantic HTML", "Penulisan tag HTML bermakna peran jelas (<code>&lt;header&gt;</code>, <code>&lt;nav&gt;</code>, <code>&lt;main&gt;</code>, <code>&lt;article&gt;</code>, <code>&lt;footer&gt;</code>) bagi SEO dan disabilitas."),
        ("SEO (Search Engine Optimization)", "Praktik menata kode dan metadata (seperti <code>&lt;title&gt;</code> dan tag semantik) agar halaman mudah ditemukan di mesin pencari Google."),
        ("Tag &amp; Void Element", "Penanda kurung siku <code>&lt;...&gt;</code> pemberi perintah pada browser; sebagian elemen seperti <code>&lt;img&gt;</code>, <code>&lt;br&gt;</code>, dan <code>&lt;hr&gt;</code> berdiri tunggal (void) tanpa tag penutup."),
        ("URL (Uniform Resource Locator)", "Alamat unik sumber daya di internet yang diketik pada bilah alamat browser, misalnya <code>https://permata.ac.id/profil.html</code>."),
        ("UTF-8", "Standar pengodean karakter universal agar teks internasional, aksara daerah, dan emoji tampil akurat tanpa rusak."),
        ("Viewport", "Area pandang layar perangkat yang diatur lewat tag meta agar tampilan web di ponsel proporsional dan tidak mengecil."),
        ("WCAG", "Pedoman standar aksesibilitas internasional oleh W3C agar website dapat diakses nyaman oleh pengguna penyandang disabilitas."),
    ]
    parts.append(glossary_az(glossary))

    parts.append('<h2>Indeks Topik Cepat</h2>')
    parts.append("""<div class="index-topics">
      <b>A:</b> Absolute vs Relative Path (../) (Bab 8.3) &bull; Aksesibilitas POUR &amp; ARIA (Bab 13.2–13.3) &bull; Anchor &lt;a&gt;, rel &amp; ID (Bab 8.1–8.4) &bull; Atribut Tag (Bab 4.1) &bull; Audio &lt;audio&gt; (Bab 9.3).<br>
      <b>B–D:</b> Block vs Inline (Bab 6.4) &bull; Box Model DevTools (Bab 14.1) &bull; Browser War (Bab 3.2) &bull; Button &lt;button&gt; (Bab 8.5) &bull; Charset UTF-8 (Bab 5.2) &bull; Chrome DevTools (Bab 14.1) &bull; Colspan &amp; Rowspan (Bab 11.3) &bull; Div-Soup vs Semantic (Bab 12.1–12.2) &bull; DOCTYPE &amp; Quirks Mode (Bab 4.2) &bull; DOM Tree (Bab 4.4).<br>
      <b>E–H:</b> Elemen HTML (Bab 4.1) &bull; Emmet Shortcut (Bab 2.4) &bull; Favicon &amp; Open Graph (Bab 5.4) &bull; Form &lt;form&gt; GET/POST &amp; &lt;label for&gt; (Bab 10.1–10.2) &bull; Heading h1–h6 (Bab 6.1) &bull; HTML Entities (Bab 7.3) &bull; HTML5 Living Standard (Bab 3.4).<br>
      <b>I–M:</b> Iframe &lt;iframe&gt; (Bab 9.4) &bull; Image &lt;img&gt;, &lt;figure&gt;, &amp; lazy loading (Bab 9.1) &bull; Input Types &amp; Radio vs Checkbox (Bab 10.2–10.4) &bull; Inspect Element &amp; layar HP (Bab 14.1) &bull; List ul/ol, Nested List, &amp; dl (Bab 7.1–7.2) &bull; Live Server (Bab 2.3) &bull; Meta Description &amp; Viewport (Bab 5.2–5.3).<br>
      <b>P–W:</b> Paragraf, hr, br, mark, blockquote (Bab 6.2–6.3) &bull; Proyek Portofolio Sekolah (Bab 15) &bull; Select &amp; Textarea (Bab 10.3) &bull; Semantic Tags &lt;article&gt; vs &lt;section&gt; (Bab 12.2–12.3) &bull; SEO Google (Bab 5.2, 13.1) &bull; JPG, PNG, WebP, SVG (Bab 9.2) &bull; Tabel caption/thead/tbody/tfoot (Bab 11.2) &bull; Validasi required/pattern &amp; name vs id (Bab 10.5) &bull; VS Code &amp; Add to PATH (Bab 2.1–2.2) &bull; W3C vs WHATWG &amp; Validator (Bab 3.3, 14.3).
    </div>""")
    parts.append("</div>\n")

    return "\n".join(parts)
