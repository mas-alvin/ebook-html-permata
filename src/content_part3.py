"""Chapters 11-15, Closing, Appendices, Glossary & Index for BUKU AJAR HTML PERMATA."""

from helpers import (
    callout,
    chapter_close,
    chapter_open,
    code_box,
    def_alinea,
    diag_fig,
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
        "Tabel HTML untuk Menyusun Data",
        [
            "Bayangkan kamu melihat rapor nilai semester, jadwal kereta api, atau daftar harga menu makanan. Data semacam itu membingungkan jika dituangkan menjadi paragraf memanjang. Di bab ini kita menyusunnya secara teratur ke dalam kotak berbaris dan berkolom memakai <b>tabel HTML</b>."
        ]
    ))

    parts.append(sec("sec-11-1", "11.1 Mengenal Fungsi Tabel dalam Halaman Web"))
    parts.append(def_alinea([
        "Begitu informasi memiliki beberapa atribut berulang—seperti daftar nilai siswa yang memuat nama, kelas, dan skor sekaligus—penyajian berpola baris dan kolom menjadi jauh lebih mudah dipindai mata daripada kalimat cerita. Peran penyusun data terstruktur layaknya lembar Excel di halaman web inilah yang dijalankan oleh elemen tabel HTML, sehingga pembaca tinggal menggeser pandangan antar-kolom saat membandingkan angka.",
    ]))

    parts.append(sec("sec-11-2", "11.2 Komponen Pembentuk Tabel &lt;table&gt;, &lt;tr&gt;, &lt;th&gt;, &lt;td&gt;"))
    parts.append(def_alinea([
        "Supaya tabel tidak terlihat seperti teks biasa yang bercampur rata, HTML merangkainya dari empat tag kepingan puzzle yang saling bertumpu. Wadah paling luar dibuka dengan <code>&lt;table&gt;</code>; di dalamnya setiap baris baru dibangun memakai <code>&lt;tr&gt;</code> (<i>table row</i>); sel tajuk kolom paling atas ditulis dengan <code>&lt;th&gt;</code> (<i>table header</i>, otomatis tebal dan rata tengah); sedangkan kotak isi datanya memakai <code>&lt;td&gt;</code> (<i>table data</i>).",
    ]))
    parts.append(code_box(
        "HTML: Tabel sederhana daftar nilai siswa",
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n  <meta charset="UTF-8">\n  <title>Contoh Tabel HTML</title>\n</head>\n<body>\n  <h2>Daftar Nilai Siswa</h2>\n  <table border="1">\n    <tr>\n      <th>Nama</th><th>Kelas</th><th>Nilai</th>\n    </tr>\n    <tr>\n      <td>Rian Budiman</td><td>XII RPL 1</td><td>90</td>\n    </tr>\n    <tr>\n      <td>Siti Aminah</td><td>XII RPL 2</td><td>88</td>\n    </tr>\n    <tr>\n      <td>Budi Santoso</td><td>XII RPL 1</td><td>95</td>\n    </tr>\n  </table>\n</body>\n</html>'
    ))
    parts.append(ss_fig("ss_11_02_tabel_sederhana.png", "Screenshot: Hasil render tabel HTML daftar nilai siswa di browser."))

    parts.append(sec("sec-11-3", "11.3 Merapikan Tabel dengan &lt;thead&gt;, &lt;tbody&gt;, dan &lt;tfoot&gt;"))
    parts.append(def_alinea([
        "Ketika baris data mulai membengkak menjadi puluhan hingga ratusan, membaca kode tabel polos tanpa pembatas zona mudah membuat kita tersesat. Supaya strukturnya tetap rapi dan mudah disunting per bagian, HTML menyediakan tiga pengelompok wilayah tabel: <code>&lt;thead&gt;</code> untuk kepala judul kolom, <code>&lt;tbody&gt;</code> untuk kumpulan baris data utama, dan <code>&lt;tfoot&gt;</code> khusus baris kesimpulan atau jumlah akhir di bagian paling bawah.",
    ]))
    parts.append(code_box(
        "HTML: Tabel terstruktur dengan thead, tbody, dan tfoot",
        '<table border="1">\n  <thead>\n    <tr><th>Nama</th><th>Kelas</th><th>Nilai</th></tr>\n  </thead>\n  <tbody>\n    <tr><td>Rian Budiman</td><td>XII RPL 1</td><td>90</td></tr>\n    <tr><td>Siti Aminah</td><td>XII RPL 2</td><td>88</td></tr>\n    <tr><td>Budi Santoso</td><td>XII RPL 1</td><td>95</td></tr>\n  </tbody>\n  <tfoot>\n    <tr><td colspan="2">Rata-rata Kelas</td><td>91</td></tr>\n  </tfoot>\n</table>'
    ))
    parts.append(ss_fig("ss_11_03_tabel_semantik.png", "Screenshot: Hasil render tabel terbagi atas &lt;thead&gt;, &lt;tbody&gt;, dan baris ringkasan &lt;tfoot&gt;."))

    parts.append(sec("sec-11-4", "11.4 Atribut Penting pada Tabel (border, colspan, rowspan)"))
    parts.append(def_alinea([
        "Selain menyusun baris dan kolom seragam, kita sering perlu memunculkan garis pembatas maupun menggabungkan dua sel bertetangga layaknya tombol Merge Cells di spreadsheet. Penambahan atribut <code>border=\"1\"</code> memunculkan garis bantu sederhana (meski di proyek nyata garis tabel biasanya diatur lewat CSS), sedangkan atribut penggabung sel terdiri atas <code>colspan</code> untuk melebarkan satu sel ke beberapa kolom mendatar serta <code>rowspan</code> untuk memanjangkan satu sel ke beberapa baris ke bawah.",
    ]))
    parts.append(diag_fig(
        "PENGGABUNGAN SEL COLSPAN VS ROWSPAN",
        """<div class="diag-grid-2">
          <div class="diag-box"><div class="diag-box-title"><code>colspan="2"</code> (Mendatar)</div>Satu sel melebar menampung 2 kolom</div>
          <div class="diag-box green"><div class="diag-box-title"><code>rowspan="2"</code> (Vertikal)</div>Satu sel memanjang turun 2 baris</div>
        </div>""",
        "Gambar: Arah penggabungan kotak tabel memakai colspan (horizontal) dan rowspan (vertikal)."
    ))
    parts.append(callout("warn", "Gunakan Tabel Khusus Data, Bukan Tata Letak Halaman", "Jangan memaksa elemen <code>&lt;table&gt;</code> untuk mengatur posisi menu, kolom berita, atau kaki halaman. Gunakan tabel murni untuk data tabular; untuk tata letak web modern pakailah elemen semantik HTML5 (Bab 12)."))

    parts.append(ringkasan_bab(11, [
        "Tabel dibentuk dari <code>&lt;table&gt;</code> sebagai wadah, <code>&lt;tr&gt;</code> per baris, <code>&lt;th&gt;</code> untuk judul kolom, dan <code>&lt;td&gt;</code> untuk isi sel.",
        "Kelompokkan tabel panjang dengan <code>&lt;thead&gt;</code>, <code>&lt;tbody&gt;</code>, dan <code>&lt;tfoot&gt;</code>.",
        "Gunakan <code>colspan</code> (gabung horizontal) dan <code>rowspan</code> (gabung vertikal) sesuai kebutuhan sel data."
    ]))
    parts.append(latihan_bab(11, [
        "Apa perbedaan utama antara tag <code>&lt;th&gt;</code> dan <code>&lt;td&gt;</code> dari sisi makna maupun tampilan bawaannya?",
        "Atribut apa yang dipakai bila ingin menyatukan tiga kolom pada baris total di bagian <code>&lt;tfoot&gt;</code>?"
    ], "Buat tabel <b>Jadwal Pelajaran Mingguan</b> (Senin s.d. Jumat) memakai <code>&lt;thead&gt;</code> untuk nama hari dan <code>&lt;tbody&gt;</code> untuk mata pelajaran, lalu manfaatkan <code>colspan</code> agar baris jam istirahat membentang penuh menutupi seluruh kolom hari."))
    parts.append(chapter_close())

    # ==================== BAB 12 ====================
    parts.append(chapter_open(
        12,
        "Semantic HTML (Struktur Modern)",
        [
            "Bayangkan membaca koran yang seluruh teksnya dicetak rata tanpa judul besar, tanpa batas rubrik, dan tanpa keterangan halaman—pasti melelahkan. Di bab ini kita meninggalkan kebiasaan membungkus semua bagian dengan tag polos tak bermakna menuju standar arsitektur <b>Semantic HTML5</b> yang mudah dibaca mesin pencari Google sekaligus pembaca layar."
        ]
    ))

    parts.append(sec("sec-12-1", "12.1 Mengapa Kita Harus Menghindari Penyakit &quot;Div-Soup&quot;?"))
    parts.append(def_alinea([
        "Pada masa awal web sebelum HTML5 hadir, pengembang belum memiliki penanda khusus untuk memisahkan bagian atas, navigasi, artikel, atau kaki halaman—sehingga semua area dibungkus seragam memakai tag generik <code>&lt;div&gt;</code> yang menumpuk berlapis-lapis (dijuluki penyakit <i>Div-Soup</i>). Pola usang ini menyulitkan robot Google mengenali mana inti artikel terpenting dan membuat aplikasi pembaca layar penyandang disabilitas kebingungan melompati menu menuju konten utama.",
    ]))
    parts.append(code_box(
        "HTML Lama (Penyakit Div-Soup — Hindari)",
        '<!-- Hindari menumpuk seluruh layout hanya dengan <div> generik -->\n<div id="header">\n  <div id="navigasi"><!-- Menu di sini --></div>\n</div>\n<div id="konten-utama">\n  <div id="artikel"><!-- Tulisan artikel di sini --></div>\n</div>\n<div id="kaki-bawah"><!-- Hak cipta --></div>'
    ))

    parts.append(sec("sec-12-2", "12.2 Mengenal Elemen Semantik Layout Modern"))
    parts.append(def_alinea([
        "Sebagai pengganti tumpukan kotak netral tak bernama tadi, HTML5 memperkenalkan himpunan tag struktur bermakna (<i>semantic elements</i>) yang namanya langsung menjelaskan perannya bagi manusia, peramban, dan mesin pencari Google.",
    ]))
    parts.append(table_box(
        ["Tag Semantik", "Peran Wilayah di Halaman Web"],
        [
            ["<code>&lt;header&gt;</code>", "Bagian kepala halaman atau pengantar berisi logo, judul situs, dan slogan."],
            ["<code>&lt;nav&gt;</code>", "Wadah khusus kumpulan tautan menu navigasi utama website."],
            ["<code>&lt;main&gt;</code>", "Pusat konten utama halaman (hanya boleh ada satu tag <code>&lt;main&gt;</code> per halaman)."],
            ["<code>&lt;section&gt;</code>", "Pembagi bab atau subkelompok tematik di dalam konten utama."],
            ["<code>&lt;article&gt;</code>", "Unit berita, tulisan blog, atau postingan mandiri yang utuh maknanya bila dibagikan terpisah."],
            ["<code>&lt;aside&gt;</code>", "Informasi pendamping di tepi konten utama (profil singkat, artikel terkait, bilah samping)."],
            ["<code>&lt;footer&gt;</code>", "Kaki halaman di bagian bawah berisi hak cipta, tautan kontak, atau media sosial."],
        ],
        ["24%", "76%"]
    ))
    parts.append(diag_fig(
        "PETA TATA LETAK SEMANTIC HTML5 MODERN",
        """<div class="diag-box slate" style="text-align:left;padding:6pt 8pt">
          <div class="diag-box" style="margin-bottom:4pt"><b><code>&lt;header&gt;</code></b> (Judul &amp; Logo) &bull; <b><code>&lt;nav&gt;</code></b> (Menu Navigasi)</div>
          <div class="diag-grid-3" style="margin-bottom:4pt">
            <div class="diag-box green" style="grid-column:span 2"><b><code>&lt;main&gt;</code></b> berisi <code>&lt;article&gt;</code> &amp; <code>&lt;section&gt;</code></div>
            <div class="diag-box amber"><b><code>&lt;aside&gt;</code></b> (Info Samping)</div>
          </div>
          <div class="diag-box slate"><b><code>&lt;footer&gt;</code></b> (Hak Cipta &amp; Kontak)</div>
        </div>""",
        "Gambar: Pembagian zona tata letak standar industri menggunakan tag semantik HTML5."
    ))

    parts.append(sec("sec-12-3", "12.3 Pembungkus Netral: Kapan Menggunakan &lt;div&gt; dan &lt;span&gt;?"))
    parts.append(def_alinea([
        "Mengenal tag semantik bukan berarti kita membuang <code>&lt;div&gt;</code> dan <code>&lt;span&gt;</code> selamanya; keduanya tetap berguna selama dipakai murni sebagai pembungkus netral untuk kebutuhan dekorasi CSS, bukan penanda struktur makna halaman. Bedanya, <code>&lt;div&gt;</code> bersifat <i>block</i> (membungkus sekelompok elemen untuk tata letak kartu/kolom), sedangkan <code>&lt;span&gt;</code> bersifat <i>inline</i> (membungkus beberapa kata di tengah kalimat agar mudah diwarnai khusus).",
    ]))

    parts.append(sec("sec-12-4", "12.4 Contoh Kode Tata Letak Berstandar Industri"))
    parts.append(def_alinea([
        "Supaya gambaran bagaimana ketujuh tag semantik di atas bekerja berdampingan menjadi semakin konkret, mari rangkai satu halaman portal berita mahasiswa lengkap dari <code>&lt;header&gt;</code> hingga <code>&lt;footer&gt;</code> yang valid tanpa satu pun <i>Div-Soup</i>.",
    ]))
    parts.append(code_box(
        "HTML: Struktur lengkap portal berita berstandar Semantic HTML5",
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <title>Portal Berita Mahasiswa Permata</title>\n</head>\n<body>\n  <header>\n    <h1>Portal Berita Mahasiswa Permata</h1>\n  </header>\n  <nav>\n    <ul>\n      <li><a href="index.html">Beranda</a></li>\n      <li><a href="profil.html">Profil</a></li>\n      <li><a href="kontak.html">Kontak</a></li>\n    </ul>\n  </nav>\n  <main>\n    <article>\n      <h2>Mahasiswa Teknik Informatika Juara AI Internasional</h2>\n      <p>Prestasi membanggakan diraih tim mahasiswa dalam kompetisi riset AI.</p>\n    </article>\n    <section>\n      <h3>Agenda Kegiatan Terdekat</h3>\n      <ul>\n        <li>Seminar Web Modern 2026</li>\n        <li>Bootcamp Backend Developer</li>\n      </ul>\n    </section>\n  </main>\n  <aside>\n    <h3>Profil Penulis</h3>\n    <p>Ditulis oleh Tim Redaksi Informatika.</p>\n  </aside>\n  <footer>\n    <p>&copy; 2026 Persatuan Mahasiswa Teknik Informatika</p>\n  </footer>\n</body>\n</html>',
        allow_break=True
    ))
    parts.append(ss_fig("ss_12_04_semantic_page.png", "Screenshot: Hasil render halaman Portal Berita Mahasiswa yang disusun memakai Semantic HTML5."))

    parts.append(ringkasan_bab(12, [
        "Hindari pola <i>Div-Soup</i> karena menyulitkan indeks SEO Google maupun navigasi pembaca layar disabilitas.",
        "Manfaatkan <code>&lt;header&gt;</code>, <code>&lt;nav&gt;</code>, <code>&lt;main&gt;</code>, <code>&lt;section&gt;</code>, <code>&lt;article&gt;</code>, <code>&lt;aside&gt;</code>, dan <code>&lt;footer&gt;</code> sesuai maknanya.",
        "Gunakan <code>&lt;div&gt;</code> (block) dan <code>&lt;span&gt;</code> (inline) sebatas sebagai pembungkus gaya CSS ketika tidak ada tag semantik yang sesuai."
    ]))
    parts.append(latihan_bab(12, [
        "Mengapa dalam satu berkas HTML sebaiknya hanya ada tepat satu elemen <code>&lt;main&gt;</code>?",
        "Sebutkan kapan tepatnya lebih cocok memakai <code>&lt;span&gt;</code> daripada <code>&lt;div&gt;</code>."
    ], "Buka salah satu portal berita nasional (misal Kompas atau Detik), lalu petakan pada catatanmu bagian layar mana saja yang berperan sebagai <code>&lt;header&gt;</code>, <code>&lt;nav&gt;</code>, <code>&lt;article&gt;</code>, <code>&lt;aside&gt;</code>, dan <code>&lt;footer&gt;</code>."))
    parts.append(chapter_close())

    # ==================== BAB 13 ====================
    parts.append(chapter_open(
        13,
        "SEO Modern &amp; WCAG Accessibility",
        [
            "Sebagai pengembang web profesional, tugas kita bukan sekadar membuat halaman enak dipandang di laptop sendiri. Kita memastikan website mudah ditemukan pengguna lewat mesin pencari (<b>SEO</b>) sekaligus dapat diakses nyaman oleh semua kalangan termasuk penyandang disabilitas (<b>Aksesibilitas WCAG</b>)."
        ]
    ))

    parts.append(sec("sec-13-1", "13.1 Hubungan Struktur Semantik dengan SEO Google"))
    parts.append(def_alinea([
        "Setiap detik, Google menerjunkan program pelacak otomatis bernama <i>Googlebot Spider</i> untuk memetakan miliaran halaman web di seluruh dunia. Supaya halamanmu mudah dipahami dan diprioritaskan robot pencari tersebut (<i>Search Engine Optimization / SEO</i>), struktur semantik yang bersih memberi sinyal tegas di mana judul utama (<code>&lt;h1&gt;</code>), isi berita penting (<code>&lt;article&gt;</code>), serta target pembaca lokal lewat atribut bahasa (<code>lang=\"id\"</code>).",
    ]))

    parts.append(sec("sec-13-2", "13.2 Pengenalan Standar Aksesibilitas WCAG"))
    parts.append(def_alinea([
        "Tidak semua pengunjung membaca web dengan mata yang sehat ataupun menggerakkan mouse secara leluasa. Pedoman internasional WCAG (<i>Web Content Accessibility Guidelines</i>) hadir membakukan syarat agar situs ramah bagi seluruh pengguna, bertumpu pada prinsip seperti <i>Perceivable</i> (informasi bisa dirasakan mata atau pembaca layar lewat teks <code>alt</code> gambar) dan <i>Operable</i> (seluruh menu dapat dijelajahi cukup lewat tombol Tab/panah keyboard tanpa wajib mouse).",
    ]))

    parts.append(sec("sec-13-3", "13.3 Pengenalan Atribut ARIA (aria-label) untuk Pembaca Layar"))
    parts.append(def_alinea([
        "Kadang antarmuka modern memakai tombol berbentuk ikon polos tanpa teks—misalnya tombol bertuliskan simbol silang <code>X</code> di sudut iklan—yang akan membingungkan alat pembaca layar tunanetra karena hanya mengeja huruf X semata. Untuk mengisi suara keterangan bermakna di balik tombol ikon seperti itu tanpa mengubah tampilannya di layar, kita menambahkan atribut ARIA (<i>Accessible Rich Internet Applications</i>) seperti <code>aria-label</code>.",
    ]))
    parts.append(code_box(
        "HTML: Memberi keterangan suara bermakna lewat aria-label",
        '<button aria-label="Tutup Jendela Iklan">X</button>',
        "Saat tombol disorot, aplikasi pembaca layar menyuarakan kalimat ramah: <i>\"Tombol Tutup Jendela Iklan\"</i>."
    ))
    parts.append(ss_fig("ss_13_03_aria_button.png", "Screenshot: Tombol ikon X di browser beserta keterangan aksesibilitas suara dari atribut aria-label.", max_h="23mm"))

    parts.append(ringkasan_bab(13, [
        "Tag semantik (<code>&lt;h1&gt;</code>, <code>&lt;article&gt;</code>) bersama <code>lang=\"id\"</code> mengoptimalkan SEO lokal.",
        "Standar <b>WCAG</b> menjamin web <i>Perceivable</i> dan <i>Operable</i>; <code>aria-label</code> memberi label suara tombol ikon."
    ]))
    parts.append(latihan_bab(13, [
        "Bagaimana peran <code>&lt;h1&gt;</code>, <code>&lt;article&gt;</code>, dan <code>lang=\"id\"</code> membantu bot pencari Google?",
        "Kapan sebuah elemen tombol sangat disarankan memakai atribut <code>aria-label</code>?"
    ], "Tambahkan atribut <code>aria-label</code> pada tombol ikon dan teks <code>alt</code> deskriptif di halaman latihanmu."))
    parts.append(chapter_close())

    # ==================== BAB 14 ====================
    parts.append(chapter_open(
        14,
        "Inspect Element, DevTools, dan Validasi HTML",
        [
            "Layaknya koki yang mencicipi hidangan sebelum diantar ke tamu, kesalahan ketik kecil saat menulis HTML wajar terjadi. Melacak serta membenahi kekeliruan kode itu dinamakan <i>debugging</i>—dan di bab ini kita membedahnya memakai fitur <b>Inspect Element</b> di Chrome DevTools serta alat pemeriksa standar resmi <b>W3C Markup Validation Service</b>."
        ]
    ))

    parts.append(sec("sec-14-1", "14.1 Mengintip Dapur Web dengan Inspect Element Chrome DevTools"))
    parts.append(def_alinea([
        "Pernahkah ingin mengintip bagaimana browser menafsirkan susunan tag halaman sekaligus menguji ubah tampilan sementara secara langsung? Semua itu bisa dilakukan lewat mikroskop bawaan peramban bernama <i>Inspect Element</i> di Chrome DevTools: cukup klik kanan elemen di halaman Chrome lalu pilih <i>Inspect</i> (atau tekan <code>F12</code>) untuk membuka panel <i>Elements</i> guna memantau struktur DOM, menguji CSS instan, serta mendeteksi elemen yang bersarang keliru.",
    ]))
    parts.append(ss_fig("ss_14_01_devtools.png", "Screenshot: Fitur Inspect Element Chrome DevTools menyorot elemen &lt;h1&gt; dan memperlihatkan pohon DOM pada panel Elements."))

    parts.append(sec("sec-14-2", "14.2 Melakukan Debugging Kesalahan Pengetikan Tag HTML"))
    parts.append(def_alinea([
        "Walaupun browser modern bersifat pemaaf (<i>error-tolerant</i>) terhadap kekeliruan kecil tanpa memunculkan layar error, membiarkan tag rusak akan membuat tata letak halaman meluber tak terduga saat CSS mulai ditambahkan. Oleh sebab itu biasakan mengenali dua gejala paling umum selama <i>debugging</i> tag HTML, yaitu pasangan penutup yang tertinggal dan salah eja nama atribut.",
    ]))
    parts.append(table_box(
        ["Jenis Kesalahan", "Gejala yang Muncul di Browser", "Cara Cepat Memperbaikinya"],
        [
            ["<b>Tag Tidak Tertutup</b>", "Gaya tulisan atau tata letak elemen pertama bocor meluber ke elemen bawahnya.", "Cek panel <i>Elements</i> di DevTools untuk mencari pasangan penutup <code>&lt;/tag&gt;</code> yang hilang."],
            ["<b>Atribut Salah Ketik</b>", "Gambar gagal tampil atau gaya CSS tidak masuk akibat salah ketik (semisal <code>scr</code> bukan <code>src</code>).", "Periksa ejaan atribut satu per satu dan pastikan tanda kutip pembuka-penutupnya berpasangan."],
        ],
        ["24%", "38%", "38%"]
    ))

    parts.append(sec("sec-14-3", "14.3 Memanfaatkan W3C Markup Validation Service"))
    parts.append(def_alinea([
        "Setelah kode terlihat berjalan mulus di browser laptopmu sendiri, dari mana kamu yakin kodenya benar-benar patuh standar internasional W3C tanpa ada tag kedaluwarsa atau struktur bersarang terlarang? Layanan gratis daring W3C Markup Validation Service (<code>https://validator.w3.org/</code>) bertindak layaknya penguji kualitas otomatis yang memindai tiap baris HTML milikmu lalu melaporkan kesalahan sintaks beserta saran perbaikannya demi kompatibilitas lintas browser dan SEO sehat.",
    ]))
    parts.append("<p><b>Cara Menggunakannya:</b> Kunjungi <code>https://validator.w3.org/</code>, pilih tab <b>Validate by Direct Input</b>, tempel seluruh kode HTML-mu ke kotak teks, lalu klik tombol <b>Check</b>. Perbaiki tiap peringatan dari atas hingga halaman dinyatakan bebas error.</p>")
    parts.append(diag_fig(
        "ALUR PEMERIKSAAN KUALITAS HTML",
        """<div class="diag-row">
          <div class="diag-box" style="flex:1"><div class="diag-box-title">1. Tulis Kode</div>Susun HTML di VS Code</div>
          <div class="diag-arrow">&rarr;</div>
          <div class="diag-box amber" style="flex:1"><div class="diag-box-title">2. DevTools</div>Cek DOM &amp; tag via <code>F12</code></div>
          <div class="diag-arrow">&rarr;</div>
          <div class="diag-box green" style="flex:1"><div class="diag-box-title">3. W3C Validator</div>Pastikan lolos standar emas</div>
        </div>""",
        "Gambar: Siklus kerja deteksi dini bug DOM lewat Inspect Element hingga sertifikasi valid di W3C Validator."
    ))

    parts.append(ringkasan_bab(14, [
        "<b>Chrome DevTools Inspect Element</b> memperlihatkan struktur DOM nyata dan membantu menguji gaya CSS langsung.",
        "Selalu lacak dua bug klasik HTML: tag penutup yang terlewat dan salah ketik nama/tanda kutip atribut.",
        "<b>W3C Markup Validation Service</b> menguji kepatuhan dokumen HTML terhadap standar web internasional."
    ]))
    parts.append(latihan_bab(14, [
        "Bagaimana langkah cepat membuka panel <i>Elements</i> untuk menyorot satu tombol tertentu di Chrome?",
        "Sebutkan tiga manfaat menguji kode HTML melalui <code>https://validator.w3.org/</code> sebelum proyek dipublikasikan."
    ], "Salin seluruh kode HTML dari proyek Bab 12 atau latihan Bab 4 ke mode <i>Validate by Direct Input</i> di W3C Validator, lalu benahi tiap pesan yang muncul hingga muncul status lolos valid."))
    parts.append(chapter_close())

    # ==================== BAB 15 ====================
    parts.append(chapter_open(
        15,
        "Membangun Website Portofolio",
        [
            "Selamat! Kamu sudah melintasi perjalanan panjang menguasai seluruh fondasi HTML modern. Saatnya menyatukan semua ilmu tadi menjadi satu proyek portofolio nyata: website profil multi-halaman untuk <b>SMK Rekayasa Informatika Utama</b>.",
            "Seluruh proyek di bab puncak ini dibangun memakai <b>HTML murni</b> tanpa bahasa backend (seperti PHP) terlebih dahulu agar fokus melatih arsitektur semantik, navigasi antarmuka, multimedia, formulir, hingga validasi W3C sebelum kelak kamu melanjutkan ke buku PHP."
        ]
    ))

    parts.append(sec("sec-15-1", "15.1 Analisis Kebutuhan Konten &amp; Desain Layout"))
    parts.append(def_alinea([
        "Sebagaimana arsitek selalu menggambar denah sebelum memasang batu bata, pembangunan website multi-halaman diawali oleh analisis kebutuhan konten dan perencanaan layout. Pada tahap ini kita menetapkan halaman apa saja yang wajib ada—Beranda (<code>index.html</code>), Profil (<code>profil.html</code>), Galeri (<code>galeri.html</code>), dan Hubungi Kami (<code>kontak.html</code>)—beserta pembagian tag semantik <code>&lt;header&gt;</code>, <code>&lt;nav&gt;</code>, <code>&lt;main&gt;</code>, dan <code>&lt;footer&gt;</code> agar struktur seluruh halaman seragam.",
    ]))

    parts.append(sec("sec-15-2", "15.2 Struktur Folder Proyek yang Rapi dan Standar Industri"))
    parts.append(def_alinea([
        "Menumpuk puluhan file HTML, foto galeri, ikon, dan berkas video bercampur aduk dalam satu folder akan cepat membingungkan begitu situs berkembang. Dengan menyusun struktur folder berstandar industri, halaman HTML ditaruh di akar folder proyek sementara berkas gambar dipisah ke folder <code>images/</code> dan file rekaman video diletakkan ke dalam folder <code>video/</code>.",
    ]))
    parts.append(term_box(
        "Struktur Folder Proyek: my-school-website/",
        "my-school-website/\n├── index.html\n├── profil.html\n├── galeri.html\n├── kontak.html\n├── images/\n│   ├── favicon.ico\n│   ├── favicon-32x32.png\n│   ├── gedung-lab.webp\n│   ├── perpustakaan.webp\n│   └── cover-video-kampus.jpg\n└── video/\n    ├── profil-sekolah.mp4\n    └── profil-sekolah.webm"
    ))

    parts.append(sec("sec-15-3", "15.3 Membuat Halaman Utama (index.html)"))
    parts.append(def_alinea([
        "Sebagai pintu masuk pertama yang langsung dicari server saat pengunjung mengetik alamat situs, halaman utama <code>index.html</code> berperan menyapa tamu lewat identitas sekolah di <code>&lt;header&gt;</code>, menyediakan bilah navigasi ke tiga halaman lain di <code>&lt;nav&gt;</code>, serta memajang berita terkini di dalam <code>&lt;article&gt;</code> dan ringkasan perkenalan singkat di <code>&lt;section&gt;</code>.",
    ]))
    parts.append(code_box(
        "HTML: Kode lengkap halaman beranda index.html",
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <title>Beranda - SMK Rekayasa Informatika Utama</title>\n  <link rel="icon" type="image/x-icon" href="images/favicon.ico">\n</head>\n<body>\n  <header>\n    <h1>SMK Rekayasa Informatika Utama</h1>\n    <p>Mencetak Generasi Unggul di Era Digital</p>\n  </header>\n  <nav>\n    <ul>\n      <li><a href="index.html"><strong>Beranda</strong></a></li>\n      <li><a href="profil.html">Profil Sekolah</a></li>\n      <li><a href="galeri.html">Galeri Kegiatan</a></li>\n      <li><a href="kontak.html">Hubungi Kami</a></li>\n    </ul>\n  </nav>\n  <main>\n    <article>\n      <h2>SMK Rekayasa Informatika Gelar Coding Bootcamp Intensif</h2>\n      <p>Diterbitkan pada: <time datetime="2026-07-15">15 Juli 2026</time></p>\n      <p>Lebih dari 100 siswa antusias mengikuti Coding Bootcamp untuk menyiapkan talenta era industri 4.0.</p>\n    </article>\n    <section>\n      <h3>Tentang Kami</h3>\n      <p>Sekolah kejuruan berfokus pada pengembangan talenta teknologi informasi dan komunikasi.</p>\n      <p><a href="profil.html">Baca selengkapnya tentang Profil Sekolah kami.</a></p>\n    </section>\n  </main>\n  <footer>\n    <p>Hak Cipta dilindungi undang-undang. &copy; 2026 SMK Rekayasa Informatika Utama</p>\n  </footer>\n</body>\n</html>',
        allow_break=True
    ))
    parts.append(ss_fig("ss_15_03_index.png", "Screenshot: Hasil render halaman beranda index.html proyek akhir di Chrome."))

    parts.append(sec("sec-15-4", "15.4 Membuat Halaman Profil dan Prestasi (profil.html)"))
    parts.append(def_alinea([
        "Begitu pengunjung mengeklik tautan menu Profil Sekolah, halaman <code>profil.html</code> menyajikan jati diri institusi secara lebih mendalam—memanfaatkan pembagian <code>&lt;section&gt;</code> berjenjang untuk memisahkan riwayat berdirinya sekolah, uraian Visi, serta daftar berurut Misi (<code>&lt;ol&gt;</code>) dengan struktur kepala, menu, dan kaki halaman yang tetap konsisten seperti beranda.",
    ]))
    parts.append(code_box(
        "HTML: Kode halaman profil profil.html",
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <title>Profil Sekolah - SMK Rekayasa Informatika Utama</title>\n  <link rel="icon" type="image/x-icon" href="images/favicon.ico">\n</head>\n<body>\n  <header>\n    <h1>Profil Lengkap Sekolah</h1>\n    <p>SMK Rekayasa Informatika Utama</p>\n  </header>\n  <nav>\n    <ul>\n      <li><a href="index.html">Beranda</a></li>\n      <li><a href="profil.html"><strong>Profil Sekolah</strong></a></li>\n      <li><a href="galeri.html">Galeri Kegiatan</a></li>\n      <li><a href="kontak.html">Hubungi Kami</a></li>\n    </ul>\n  </nav>\n  <main>\n    <section>\n      <h2>Sejarah Berdiri</h2>\n      <p>Didirikan pada tahun 2005 dengan 1 program keahlian RPL hingga menjadi salah satu sekolah rujukan nasional.</p>\n    </section>\n    <section>\n      <h2>Visi dan Misi</h2>\n      <h3>Visi:</h3>\n      <p>Menjadi pusat pendidikan teknologi kejuruan terunggul bertaraf internasional pada tahun 2030.</p>\n      <h3>Misi:</h3>\n      <ol>\n        <li>Menyelenggarakan pembelajaran berbasis proyek (<i>Project-Based Learning</i>) standar industri.</li>\n        <li>Menjalin kemitraan dengan perusahaan teknologi multinasional.</li>\n      </ol>\n    </section>\n  </main>\n  <footer>\n    <p>Hak Cipta dilindungi undang-undang. &copy; 2026 SMK Rekayasa Informatika Utama</p>\n  </footer>\n</body>\n</html>',
        allow_break=True
    ))
    parts.append(ss_fig("ss_15_04_profil.png", "Screenshot: Hasil render halaman profil sekolah profil.html di browser."))

    parts.append(sec("sec-15-5", "15.5 Pembuatan Halaman Galeri (galeri.html)"))
    parts.append(def_alinea([
        "Agar dokumentasi fasilitas serta kegiatan pembelajaran tersaji visual tanpa membuat halaman lambat dimuat, halaman <code>galeri.html</code> memadukan gambar berformat hemat WebP yang dibungkus pasangan semantik <code>&lt;figure&gt;</code> dan <code>&lt;figcaption&gt;</code> dengan pemutar <code>&lt;video controls&gt;</code> lengkap ber-<i>poster</i> cuplikan gambar awal.",
    ]))
    parts.append(code_box(
        "HTML: Kode halaman galeri.html memakai figure, WebP, dan video",
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <title>Galeri Kegiatan - SMK Rekayasa Informatika Utama</title>\n  <link rel="icon" type="image/x-icon" href="images/favicon.ico">\n</head>\n<body>\n  <header>\n    <h1>Galeri Visual Sekolah</h1>\n    <p>Dokumentasi Kegiatan dan Fasilitas Pembelajaran Kami</p>\n  </header>\n  <nav>\n    <ul>\n      <li><a href="index.html">Beranda</a></li>\n      <li><a href="profil.html">Profil Sekolah</a></li>\n      <li><a href="galeri.html"><strong>Galeri Kegiatan</strong></a></li>\n      <li><a href="kontak.html">Hubungi Kami</a></li>\n    </ul>\n  </nav>\n  <main>\n    <h2>Album Foto Fasilitas Unggulan</h2>\n    <figure>\n      <img src="images/gedung-lab.webp" alt="Gedung Laboratorium Komputer modern" width="400" height="250">\n      <figcaption>Laboratorium Desain Grafis &amp; Pengembangan Perangkat Lunak</figcaption>\n    </figure>\n    <h2>Video Profil Sekolah</h2>\n    <video controls width="640" poster="images/cover-video-kampus.jpg">\n      <source src="video/profil-sekolah.mp4" type="video/mp4">\n      Maaf, browsermu tidak mendukung pemutar video langsung.\n    </video>\n  </main>\n  <footer>\n    <p>Hak Cipta dilindungi undang-undang. &copy; 2026 SMK Rekayasa Informatika Utama</p>\n  </footer>\n</body>\n</html>',
        allow_break=True
    ))
    parts.append(ss_fig("ss_15_05_galeri.png", "Screenshot: Hasil render halaman galeri.html memuat dokumentasi foto dan pemutar video profil."))

    parts.append(sec("sec-15-6", "15.6 Pembuatan Halaman Kontak (kontak.html)"))
    parts.append(def_alinea([
        "Halaman terakhir <code>kontak.html</code> merangkai formulir pertanyaan calon siswa bersama sematan peta lokasi Google Maps <code>&lt;iframe&gt;</code>. Karena proyek ini berfokus pada HTML murni tanpa server PHP terlebih dahulu, atribut <code>action=\"#\"</code> sengaja dipakai sebagai simulasi tujuan—kelak ketika kamu mempelajari backend PHP, alamat itulah yang diarahkan ke skrip penyimpan pesan.",
    ]))
    parts.append(code_box(
        "HTML: Kode halaman kontak.html lengkap dengan form &amp; peta",
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <title>Hubungi Kami - SMK Rekayasa Informatika Utama</title>\n  <link rel="icon" type="image/x-icon" href="images/favicon.ico">\n</head>\n<body>\n  <header>\n    <h1>Formulir Hubungi Kami</h1>\n    <p>Silakan kirim pertanyaan atau permohonan informasi sekolah di bawah ini</p>\n  </header>\n  <nav>\n    <ul>\n      <li><a href="index.html">Beranda</a></li>\n      <li><a href="profil.html">Profil Sekolah</a></li>\n      <li><a href="galeri.html">Galeri Kegiatan</a></li>\n      <li><a href="kontak.html"><strong>Hubungi Kami</strong></a></li>\n    </ul>\n  </nav>\n  <main>\n    <h2>Formulir Kontak Elektronik</h2>\n    <form action="#" method="GET">\n      <p>\n        <label for="pengirim">Nama Lengkap Anda:</label><br>\n        <input type="text" id="pengirim" name="nama_pengirim" placeholder="Contoh: Budi Santoso" required>\n      </p>\n      <p>\n        <label for="surel">Alamat Email Aktif:</label><br>\n        <input type="email" id="surel" name="email_pengirim" placeholder="nama@email.com" required>\n      </p>\n      <p>\n        <label for="kategori">Kategori Pertanyaan:</label><br>\n        <select id="kategori" name="kategori_pertanyaan">\n          <option value="pendaftaran">Penerimaan Siswa Baru (PPDB)</option>\n          <option value="kerjasama">Kerjasama Industri / Instansi</option>\n          <option value="umum">Informasi Umum</option>\n        </select>\n      </p>\n      <p>\n        <label for="pesan">Pesan Pertanyaan:</label><br>\n        <textarea id="pesan" name="pesan_kontak" rows="4" cols="50" placeholder="Tuliskan pertanyaan secara detail..." required></textarea>\n      </p>\n      <button type="submit">Kirim Pesan Sekarang</button>\n    </form>\n    <h2>Lokasi Peta Google Maps</h2>\n    <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3957.69!2d112.74!3d-7.27!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1" width="100%" height="280" style="border:0;" allowfullscreen loading="lazy"></iframe>\n  </main>\n  <footer>\n    <p>Hak Cipta dilindungi undang-undang. &copy; 2026 SMK Rekayasa Informatika Utama</p>\n  </footer>\n</body>\n</html>',
        allow_break=True
    ))
    parts.append(ss_fig("ss_15_06_kontak.png", "Screenshot: Hasil render formulir elektronik pada halaman kontak.html di Chrome."))

    parts.append(sec("sec-15-7", "15.7 Tahap Pengujian Akhir &amp; Validasi Proyek"))
    parts.append(def_alinea([
        "Sebelum sebuah website dianggap benar-benar rampung untuk dipamerkan atau diunggah ke hosting publik, pengembang selalu menjalankan pemeriksaan mutu akhir (<i>Quality Assurance</i>)—yaitu menguji setiap jalur tautan menu supaya bebas error 404 sekaligus memvalidasi kode keempat halaman lewat standar W3C.",
    ]))
    parts.append("""<ul>
      <li><b>Uji Jalur Navigasi:</b> Jalankan <i>Live Server</i> di VS Code dari <code>index.html</code>, klik bergantian tautan Beranda, Profil Sekolah, Galeri Kegiatan, dan Hubungi Kami untuk memastikan perpindahan halaman mulus tanpa <i>404 Not Found</i>.</li>
      <li><b>Uji Validitas W3C:</b> Salin kode masing-masing berkas HTML ke <code>https://validator.w3.org</code> hingga keempat halaman bersih dari kesalahan struktur.</li>
    </ul>""")

    parts.append(ringkasan_bab(15, [
        "Proyek portofolio multi-halaman terencana memisahkan konten HTML utama dan aset ke folder <code>images/</code> serta <code>video/</code>.",
        "Keempat halaman (<code>index.html</code>, <code>profil.html</code>, <code>galeri.html</code>, <code>kontak.html</code>) memakai kerangka semantik seragam dan <i>relative path</i>.",
        "Pengujian tautan lewat Live Server serta validasi di W3C Validator memastikan website siap dikembangkan lebih lanjut dengan CSS dan PHP."
    ]))
    parts.append(latihan_bab(15, [
        "Susun keempat berkas HTML proyek akhir di dalam satu folder <code>my-school-website/</code> di komputermu dan uji seluruh tautan navigasinya.",
        "Tambahkan satu halaman baru bernama <code>prestasi.html</code> berisi tabel daftar kejuaraan sekolah (memakai <code>&lt;thead&gt;</code> &amp; <code>&lt;tbody&gt;</code>), lalu tautkan dari seluruh menu <code>&lt;nav&gt;</code>!"
    ], "Sesuaikan keempat halaman di proyek <code>my-school-website/</code> menjadi website portofolio pribadimu sendiri (Beranda, Tentang, Karya, Kontak) lalu uji kevalidannya hingga nol error di W3C Validator."))
    parts.append(chapter_close())

    # ==================== KATA PENUTUP PENULIS ====================
    parts.append("""
<div class="page-break" id="penutup">
  <h1 class="section-heading-center">KATA PENUTUP PENULIS</h1>
  <h2>Langkah Selanjutnya Menuju Web Developer Andal</h2>
  <p>Perjalanan panjang yang luar biasa telah kita tempuh bersama-sama dari nol mutlak hingga menghasilkan karya nyata website portofolio multi-halaman berstandar modern.</p>
  <p>Ingatlah selalu bahwa dunia teknologi web terus hidup (<i>Living Standard</i>) dan bergerak cepat. Asah terus memori otot mengetik kodemu setiap hari, jaga disiplin penulisan tag semantik beserta aksesibilitasnya, dan jangan pernah takut melihat daftar kesalahan di Inspect Element atau W3C Validator—justru dari sanalah keahlianmu tumbuh paling pesat.</p>
  <p>Setelah fondasi struktur HTML ini kokoh di tanganmu, langkah berikutnya yang sangat seru menanti di depan: menghias tampilan dengan <b>CSS</b>, menambah interaksi cerdas dengan <b>JavaScript</b>, serta mengolah formulir dan database lewat <b>PHP &amp; MySQL</b>.</p>
  <p><b>Selamat berkarya, dan mari terus membangun internet Indonesia yang lebih cerdas, inklusif, dan berkelas dunia!</b></p>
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
            ["<b>Fondasi &amp; Head</b>", "<code>&lt;!DOCTYPE html&gt;</code>, <code>&lt;html lang=\"id\"&gt;</code>, <code>&lt;head&gt;</code>, <code>&lt;body&gt;</code>, <code>&lt;title&gt;</code>, <code>&lt;meta charset=\"UTF-8\"&gt;</code>, <code>&lt;meta name=\"viewport\"&gt;</code>, <code>&lt;link rel=\"icon\"&gt;</code>", "Deklarasi standar HTML5, zona kepala/tubuh, judul tab, pengodean UTF-8, skala mobile, favicon (Bab 4, 5)."],
            ["<b>Teks &amp; Daftar</b>", "<code>&lt;h1&gt;</code>–<code>&lt;h6&gt;</code>, <code>&lt;p&gt;</code>, <code>&lt;br&gt;</code>, <code>&lt;strong&gt;</code>, <code>&lt;em&gt;</code>, <code>&lt;code&gt;</code>, <code>&lt;pre&gt;</code>, <code>&lt;ul&gt;</code>, <code>&lt;ol&gt;</code>, <code>&lt;li&gt;</code>", "Hierarki judul, paragraf, baris baru, penekanan semantik, dan daftar tak berurut/berurut (Bab 6, 7)."],
            ["<b>Navigasi &amp; Aksi</b>", "<code>&lt;a href=\"...\"&gt;</code>, <code>target=\"_blank\"</code>, <code>download</code>, <code>#id</code>, <code>&lt;button type=\"submit|reset|button\"&gt;</code>, <code>disabled</code>", "Tautan eksternal/internal/anchor, unduh berkas, serta tombol kontrol formulir (Bab 8)."],
            ["<b>Multimedia</b>", "<code>&lt;img src=\"...\" alt=\"...\"&gt;</code>, <code>&lt;figure&gt;</code>, <code>&lt;figcaption&gt;</code>, <code>&lt;audio controls&gt;</code>, <code>&lt;video controls&gt;</code>, <code>&lt;iframe&gt;</code>", "Gambar aksesibel (WebP/SVG), pemutar suara/video bawaan browser, dan sematan YouTube/Peta (Bab 9)."],
            ["<b>Form &amp; Tabel</b>", "<code>&lt;form action method&gt;</code>, <code>&lt;input type=\"...\"&gt;</code>, <code>&lt;select&gt;</code>, <code>&lt;textarea&gt;</code>, <code>required</code>, <code>pattern</code>, <code>&lt;table&gt;</code>, <code>&lt;thead&gt;</code>, <code>&lt;tbody&gt;</code>, <code>&lt;tfoot&gt;</code>, <code>colspan</code>, <code>rowspan</code>", "Input pengguna, validasi bawaan tanpa JS, dan penyusunan data tabel (Bab 10, 11)."],
            ["<b>Semantik &amp; ARIA</b>", "<code>&lt;header&gt;</code>, <code>&lt;nav&gt;</code>, <code>&lt;main&gt;</code>, <code>&lt;section&gt;</code>, <code>&lt;article&gt;</code>, <code>&lt;aside&gt;</code>, <code>&lt;footer&gt;</code>, <code>&lt;div&gt;</code>, <code>&lt;span&gt;</code>, <code>aria-label</code>", "Struktur halaman ramah SEO Google &amp; pembaca layar disabilitas (Bab 12, 13)."],
        ],
        ["20%", "42%", "38%"]
    ))

    parts.append('<h2 id="lampiran-b">Lampiran B: Pemecahan Masalah &amp; Error Umum HTML</h2>')
    parts.append(table_box(
        ["Gejala di Browser", "Penyebab Umum", "Langkah Perbaikan"],
        [
            ["<b>File dibuka menampilkan teks kode mentah</b>", "Nama file berekstensi ganda di Windows (<code>index.html.txt</code>).", "Tampilkan ekstensi berkas di File Explorer lalu ubah namanya murni menjadi <code>.html</code>."],
            ["<b>Gambar gagal muncul (ikon pecah)</b>", "Salah tulis nama atribut (<code>scr</code> bukan <code>src</code>) atau jalur relatif folder keliru.", "Perbaiki ejaan <code>src</code>, cek huruf besar/kecil nama file di folder <code>images/</code>, serta isi <code>alt</code>."],
            ["<b>Simbol mata uang / emoji jadi kotak aneh</b>", "Belum menulis <code>&lt;meta charset=\"UTF-8\"&gt;</code> di dalam <code>&lt;head&gt;</code>.", "Tambahkan <code>&lt;meta charset=\"UTF-8\"&gt;</code> pada baris awal <code>&lt;head&gt;</code>."],
            ["<b>Video atau audio hanya diam tanpa tombol</b>", "Lupa menulis atribut <code>controls</code> di tag <code>&lt;video&gt;</code> / <code>&lt;audio&gt;</code>.", "Tambahkan <code>controls</code> seperti <code>&lt;video controls&gt;</code>."],
            ["<b>Teks tebal/gaya bocor ke paragraf bawah</b>", "Tag pembuka lupa ditutup atau bersarang tumpang tindih (<i>mismatched nesting</i>).", "Periksa DOM di DevTools <code>F12</code> dan tutup tag berpasangan secara berurutan."],
            ["<b>Data input tidak terbaca saat form dikirim</b>", "Kolom input hanya memiliki <code>id</code> tanpa atribut <code>name</code>.", "Tambahkan atribut <code>name=\"nama_kolom\"</code> di setiap elemen input."],
        ],
        ["28%", "34%", "38%"]
    ))

    parts.append('<h2 id="lampiran-c">Lampiran C: Shortcut VS Code, Emmet &amp; Referensi Resmi</h2>')
    parts.append(table_box(
        ["Pintasan / Alat", "Fungsi Utama", "Kapan Dipakai"],
        [
            ["<code>!</code> + <code>Tab</code>", "Hasilkan struktur dasar HTML5 penuh otomatis", "Setiap kali membuat file <code>.html</code> baru"],
            ["<code>ul&gt;li*5</code> + <code>Tab</code>", "Buat daftar <code>&lt;ul&gt;</code> berisi 5 elemen <code>&lt;li&gt;</code> sekaligus", "Menyusun menu navigasi maupun poin daftar"],
            ["<code>Alt + Shift + F</code>", "Merapikan indentasi dokumen otomatis (Format Document)", "Setelah menyunting atau menempel kode panjang"],
            ["<code>F12</code> / Klik Kanan &rarr; Inspect", "Membuka panel <i>Elements</i> Chrome DevTools", "Melacak tag lupa ditutup atau menguji CSS"],
            ["<code>Ctrl + /</code>", "Menonaktifkan/menulis komentar <code>&lt;!-- ... --&gt;</code>", "Menulis catatan penjelas di berkas HTML"],
        ],
        ["26%", "42%", "32%"]
    ))
    parts.append("<p><b>Referensi Resmi Belajar Lanjut:</b> Dokumentasi pengembang web paling terpercaya dan ramah pemula tersedia di <b>MDN Web Docs (developer.mozilla.org)</b>, spesifikasi resmi <b>WHATWG HTML Living Standard (html.spec.whatwg.org)</b>, alat uji kecocokan fitur <b>Can I Use (caniuse.com)</b>, dan validasi kode di <b>W3C Validator (validator.w3.org)</b>.</p>")
    parts.append("</div>\n")

    # ==================== GLOSARIUM & INDEKS ====================
    parts.append("""
<div class="page-break" id="glosarium">
  <h1 class="section-heading-center">GLOSARIUM &amp; INDEKS</h1>
  <p>Daftar istilah penting pengembang web dan HTML yang muncul sepanjang buku, disusun secara alfabetis:</p>
""")
    glossary = [
        ("Absolute Path", "Alamat tautan lengkap beserta protokolnya (misalnya <code>https://permatauimadura.com</code>) untuk merujuk ke situs eksternal."),
        ("ARIA (Accessible Rich Internet Applications)", "Atribut bantu aksesibilitas seperti <code>aria-label</code> agar elemen ikon atau widget dipahami oleh pembaca layar."),
        ("Atribut", "Informasi konfigurasi tambahan berpasangan <code>nama=\"nilai\"</code> yang ditulis di dalam tag pembuka HTML."),
        ("Block Element", "Elemen yang selalu memulai baris baru dan mengambil lebar penuh kontainernya (seperti <code>&lt;h1&gt;</code>, <code>&lt;p&gt;</code>, <code>&lt;div&gt;</code>)."),
        ("Client &amp; Server", "Client adalah browser pengguna yang meminta halaman web (<i>request</i>), sedangkan Server adalah komputer penyimpan file yang mengirim jawaban (<i>response</i>)."),
        ("DOCTYPE (Document Type Declaration)", "Deklarasi <code>&lt;!DOCTYPE html&gt;</code> di baris pertama untuk mengaktifkan mode standar HTML5 modern."),
        ("DOM (Document Object Model)", "Representasi pohon hierarki hubungan antarelemen HTML di memori browser (<i>Parent</i>, <i>Child</i>, dan <i>Sibling</i>)."),
        ("Elemen HTML", "Kesatuan utuh yang mencakup tag pembuka, atribut, isi konten, hingga tag penutup (seperti <code>&lt;p class=\"a\"&gt;Teks&lt;/p&gt;</code>)."),
        ("Emmet", "Fitur pintasan bawaan di editor seperti VS Code untuk mengembangkan singkatan pendek (<code>!</code>, <code>ul&gt;li*3</code>) menjadi HTML lengkap."),
        ("Favicon", "Ikon mini penanda identitas website pada bilah tab browser dan daftar markah buku."),
        ("Form HTML", "Wadah <code>&lt;form&gt;</code> pengumpul masukan pengguna dengan pengatur tujuan <code>action</code> dan jalur pengiriman <code>method</code> (<code>GET</code>/<code>POST</code>)."),
        ("HTML (Hypertext Markup Language)", "Bahasa penanda standar pembentuk kerangka semantik halaman web."),
        ("HTML Entities", "Kode entitas berawalan <code>&amp;</code> dan berakhiran <code>;</code> (seperti <code>&amp;lt;</code>, <code>&amp;copy;</code>) untuk mencetak karakter khusus secara aman."),
        ("Inline Element", "Elemen yang mengalir di baris yang sama dan hanya mengambil ruang selebar isinya (seperti <code>&lt;strong&gt;</code>, <code>&lt;em&gt;</code>, <code>&lt;span&gt;</code>)."),
        ("Living Standard", "Model standar HTML5 modern oleh WHATWG yang terus diperbarui berkelanjutan tanpa dibekukan pada nomor versi kaku."),
        ("Relative Path", "Alamat tautan berbasis lokasi folder internal proyek (misal <code>profil.html</code> atau <code>images/foto.webp</code>)."),
        ("Semantic HTML", "Penulisan tag HTML bermakna peran jelas (<code>&lt;header&gt;</code>, <code>&lt;nav&gt;</code>, <code>&lt;main&gt;</code>, <code>&lt;article&gt;</code>, <code>&lt;footer&gt;</code>) bagi SEO dan disabilitas."),
        ("SEO (Search Engine Optimization)", "Praktik menata kode dan metadata (seperti <code>&lt;title&gt;</code> dan tag semantik) agar halaman mudah ditemukan di mesin pencari Google."),
        ("UTF-8", "Standar pengodean karakter universal agar teks internasional dan emoji tampil akurat tanpa rusak."),
        ("WCAG", "Pedoman standar aksesibilitas internasional agar website mudah dinikmati pengguna penyandang disabilitas."),
    ]
    for term, desc in glossary:
        parts.append(f'<div class="glossary-entry"><b>{term}:</b> {desc}</div>')

    parts.append('<h2>Indeks Topik Cepat</h2>')
    parts.append("""<div class="index-topics">
      <b>A:</b> Absolute vs Relative Path (Bab 8.3) &bull; Aksesibilitas &amp; ARIA (Bab 13.2–13.3) &bull; Anchor &lt;a&gt; &amp; ID (Bab 8.1, 8.4) &bull; Atribut Tag (Bab 4.1) &bull; Audio &lt;audio&gt; (Bab 9.3).<br>
      <b>B–D:</b> Block vs Inline (Bab 6.4) &bull; Browser War (Bab 2.2) &bull; Button &lt;button&gt; (Bab 8.5) &bull; Charset UTF-8 (Bab 5.2) &bull; Chrome DevTools (Bab 14.1) &bull; Colspan &amp; Rowspan (Bab 11.4) &bull; Div-Soup vs Semantic (Bab 12.1–12.2) &bull; DOCTYPE (Bab 4.2) &bull; DOM Tree (Bab 4.4).<br>
      <b>E–H:</b> Elemen HTML (Bab 4.1) &bull; Emmet Shortcut (Bab 3.4) &bull; Favicon (Bab 5.4) &bull; Form &lt;form&gt; GET/POST (Bab 10.1) &bull; Heading h1–h6 (Bab 6.1) &bull; HTML Entities (Bab 7.3) &bull; HTML5 Living Standard (Bab 2.4).<br>
      <b>I–M:</b> Iframe &lt;iframe&gt; (Bab 9.4) &bull; Image &lt;img&gt; &amp; Alt (Bab 9.1) &bull; Input Types (Bab 10.2–10.4) &bull; Inspect Element (Bab 14.1) &bull; List ul/ol/li (Bab 7.1–7.2) &bull; Live Server (Bab 3.3) &bull; Meta Description &amp; Viewport (Bab 5.2–5.3).<br>
      <b>P–W:</b> Paragraf &amp; Break (Bab 6.2) &bull; Proyek Portofolio Sekolah (Bab 15) &bull; Select &amp; Textarea (Bab 10.3) &bull; Semantic Tags (Bab 12.2) &bull; SEO Google (Bab 5.2, 13.1) &bull; SVG &amp; WebP (Bab 9.2) &bull; Tabel thead/tbody/tfoot (Bab 11.2–11.3) &bull; Validasi HTML5 required/pattern (Bab 10.5) &bull; VS Code (Bab 3.1–3.2) &bull; W3C vs WHATWG &amp; Validator (Bab 2.3, 14.3).
    </div>""")
    parts.append("</div>\n")

    return "\n".join(parts)
