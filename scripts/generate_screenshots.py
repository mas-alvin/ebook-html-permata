#!/usr/bin/env python3
"""
Generate clean, minimalist, high-DPI screenshots for BUKU AJAR HTML PERMATA
using the classic Windows Chrome light browser frame and real HTML outputs.
"""

import html
import os
import subprocess
import tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT_DIR = os.path.join(ROOT, "assets", "screenshots")
ORIG_DIR = os.path.join(ROOT, "assets", "original")
os.makedirs(OUT_DIR, exist_ok=True)


def browser_frame(url: str, title: str, body_html: str, extra_css: str = "", no_pad: bool = False) -> str:
    pad_css = "padding: 0;" if no_pad else "padding: 16px 20px;"
    return f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<style>
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    padding: 0;
    background: #ffffff;
    font-family: 'Noto Sans', 'Liberation Sans', sans-serif;
    color: #202124;
  }}
  .win {{
    width: 100%;
    height: 100vh;
    background: #ffffff;
    border: 1px solid #c7cacf;
    display: flex;
    flex-direction: column;
    overflow: hidden;
  }}
  .tabbar {{
    background: #dee1e6;
    height: 36px;
    padding: 7px 10px 0 8px;
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
  }}
  .tabs-left {{
    display: flex;
    align-items: center;
    height: 29px;
  }}
  .tab {{
    background: #ffffff;
    height: 29px;
    min-width: 175px;
    max-width: 245px;
    padding: 0 10px;
    border-radius: 8px 8px 0 0;
    font-size: 12px;
    font-weight: 400;
    color: #3c4043;
    display: flex;
    align-items: center;
    gap: 7px;
  }}
  .tab-title {{
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    flex: 1;
  }}
  .new-tab {{
    margin-left: 10px;
    display: flex;
    align-items: center;
    color: #5f6368;
  }}
  .win-controls {{
    display: flex;
    align-items: center;
    gap: 18px;
    padding: 0 6px 8px 0;
    color: #3c4043;
  }}
  .toolbar {{
    background: #ffffff;
    height: 36px;
    padding: 0 10px;
    display: flex;
    align-items: center;
    gap: 8px;
    border-bottom: 1px solid #dadce0;
  }}
  .nav-group {{
    display: flex;
    align-items: center;
    gap: 9px;
    padding: 0 2px;
  }}
  .omnibox {{
    flex: 1;
    height: 26px;
    background: #f1f3f4;
    border-radius: 999px;
    padding: 0 11px;
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 12.5px;
    color: #3c4043;
  }}
  .omnibox-url {{
    flex: 1;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }}
  .toolbar-right {{
    display: flex;
    align-items: center;
    gap: 11px;
    padding-left: 4px;
  }}
  .viewport {{
    flex: 1;
    {pad_css}
    background: #ffffff;
    font-family: 'Liberation Serif', Georgia, serif;
    font-size: 15px;
    line-height: 1.48;
    color: #111111;
    overflow: hidden;
    display: flex;
    flex-direction: column;
  }}
  .viewport.sans {{
    font-family: 'Noto Sans', 'Liberation Sans', sans-serif;
    color: #202124;
  }}
  .viewport h1 {{ margin: 0 0 8px 0; font-size: 28px; line-height: 1.2; }}
  .viewport h2 {{ margin: 0 0 8px 0; font-size: 22px; line-height: 1.25; }}
  .viewport h3 {{ margin: 0 0 6px 0; font-size: 18px; line-height: 1.3; }}
  .viewport p {{ margin: 0 0 8px 0; }}
  .viewport pre {{
    font-family: 'DejaVu Sans Mono', 'Noto Mono', monospace;
    font-size: 13px;
    line-height: 1.4;
    margin: 6px 0 0 0;
  }}
  {extra_css}
</style>
</head>
<body>
  <div class="win">
    <div class="tabbar">
      <div class="tabs-left">
        <div class="tab">
          <svg width="13" height="13" viewBox="0 0 16 16" fill="none">
            <path d="M4 2h5.5L13 5.5V14H4V2z" stroke="#5f6368" stroke-width="1.3"/>
            <path d="M9.5 2v3.5H13" stroke="#5f6368" stroke-width="1.2"/>
          </svg>
          <span class="tab-title">{html.escape(title)}</span>
          <svg width="9" height="9" viewBox="0 0 10 10" fill="none">
            <path d="M2 2l6 6M8 2L2 8" stroke="#5f6368" stroke-width="1.3" stroke-linecap="round"/>
          </svg>
        </div>
        <div class="new-tab">
          <svg width="12" height="12" viewBox="0 0 14 14" fill="none">
            <path d="M7 2v10M2 7h10" stroke="#5f6368" stroke-width="1.4" stroke-linecap="round"/>
          </svg>
        </div>
      </div>
      <div class="win-controls">
        <svg width="10" height="10" viewBox="0 0 10 10"><path d="M1 5h8" stroke="#3c4043" stroke-width="1.1"/></svg>
        <svg width="10" height="10" viewBox="0 0 10 10"><rect x="1.2" y="1.2" width="7.6" height="7.6" fill="none" stroke="#3c4043" stroke-width="1.1"/></svg>
        <svg width="10" height="10" viewBox="0 0 10 10"><path d="M1.5 1.5l7 7M8.5 1.5l-7 7" stroke="#3c4043" stroke-width="1.1"/></svg>
      </div>
    </div>
    <div class="toolbar">
      <div class="nav-group">
        <svg width="14" height="14" viewBox="0 0 16 16" fill="none"><path d="M13 8H3.5M7.5 4L3.5 8l4 4" stroke="#5f6368" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
        <svg width="14" height="14" viewBox="0 0 16 16" fill="none"><path d="M3 8h9.5M8.5 4l4 4-4 4" stroke="#b0b4b9" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
        <svg width="14" height="14" viewBox="0 0 16 16" fill="none"><path d="M13 7a5 5 0 1 0 1.2 4M13 3.5V7H9.5" stroke="#5f6368" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </div>
      <div class="omnibox">
        <svg width="14" height="14" viewBox="0 0 16 16" fill="none">
          <circle cx="8" cy="8" r="6" stroke="#5f6368" stroke-width="1.3"/>
          <path d="M8 7.2v3.5M8 5.2v.4" stroke="#5f6368" stroke-width="1.4" stroke-linecap="round"/>
        </svg>
        <span class="omnibox-url">{html.escape(url)}</span>
        <svg width="14" height="14" viewBox="0 0 16 16" fill="none">
          <path d="M8 2l1.8 3.8 4.2.6-3 3 .7 4.2L8 11.6l-3.7 2 .7-4.2-3-3 4.2-.6L8 2z" stroke="#5f6368" stroke-width="1.2" stroke-linejoin="round"/>
        </svg>
      </div>
      <div class="toolbar-right">
        <svg width="15" height="15" viewBox="0 0 16 16" fill="none">
          <circle cx="8" cy="8" r="6" fill="#5f6368"/>
          <circle cx="8" cy="6.2" r="2" fill="#ffffff"/>
          <path d="M4.5 12.2c.8-1.5 2-2.2 3.5-2.2s2.7.7 3.5 2.2" fill="#ffffff"/>
        </svg>
        <svg width="12" height="14" viewBox="0 0 12 16" fill="#5f6368">
          <circle cx="6" cy="3.5" r="1.2"/><circle cx="6" cy="8" r="1.2"/><circle cx="6" cy="12.5" r="1.2"/>
        </svg>
      </div>
    </div>
    <div class="viewport">
      {body_html}
    </div>
  </div>
</body>
</html>"""


def render_html_to_png(html_str: str, out_path: str, width: int = 820, height: int = 280):
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tf:
        tf.write(html_str)
        html_path = tf.name
    try:
        cmd = [
            "google-chrome",
            "--headless",
            "--no-sandbox",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--window-size={width},{height}",
            "--force-device-scale-factor=2",
            f"--screenshot={out_path}",
            f"file://{html_path}",
        ]
        subprocess.run(cmd, check=True, capture_output=True)
    finally:
        if os.path.exists(html_path):
            os.remove(html_path)


def main():
    kitten_uri = f"file://{os.path.join(ORIG_DIR, 'kitten_crop.png')}"
    video_uri = f"file://{os.path.join(ORIG_DIR, 'video_player_crop.png')}"

    specs = []

    # 1. Bab 4.3: Halaman HTML dasar
    specs.append((
        "ss_04_03_dasar.png", 820, 210,
        browser_frame(
            "http://127.0.0.1:5500/index.html", "Halaman Keren Saya",
            "<h1>Selamat Datang di Website Permata!</h1><p>Ini adalah project pertama saya.</p>"
        )
    ))

    # 2. Bab 5.1: Title tag in browser tab
    specs.append((
        "ss_05_01_title.png", 820, 170,
        browser_frame(
            "http://127.0.0.1:5500/index.html", "Permata",
            "<div style='color:#64748b;font-family:Noto Sans,sans-serif;font-size:13.5px'>&uarr; Perhatikan judul resmi halaman <b>Permata</b> yang tampil di bagian tab browser di atas.</div>"
        )
    ))

    # 3. Bab 6.1: Heading h1-h3
    specs.append((
        "ss_06_01_heading.png", 820, 235,
        browser_frame(
            "http://127.0.0.1:5500/heading.html", "Hierarki Heading",
            "<h1>Belajar Web Development</h1><h2>Mengenal HTML dasar</h2><h3>Memahami tag heading</h3>"
        )
    ))

    # 4. Bab 6.2: Paragraf dan <br>
    specs.append((
        "ss_06_02_paragraf_br.png", 820, 195,
        browser_frame(
            "http://127.0.0.1:5500/paragraf.html", "Paragraf & Baris Baru",
            "<p style='font-size:18px'>Hari ini saya belajar coding HTML.<br>Dan ini baris baru setelah tag &lt;br&gt;.</p>"
        )
    ))

    # 5. Bab 6.3: Tag semantik strong, em, code, pre
    specs.append((
        "ss_06_03_semantik.png", 820, 265,
        browser_frame(
            "http://127.0.0.1:5500/semantik.html", "Penekanan Semantik",
            """<p>Harap diingat, kamu <strong>wajib</strong> menutup setiap tag berpasangan.</p>
               <p>Dia berkata, <em>"Saya sangat menyukai buku HTML ini!"</em></p>
               <p>Gunakan tag <code style='background:#f1f3f4;padding:1px 4px'>&lt;h1&gt;</code> untuk judul utama.</p>
               <pre>function haloPermata() {
    echo "Selamat Datang di Komunitas Permata!";
}</pre>"""
        )
    ))

    # 6. Bab 7.1: Unordered List <ul>
    specs.append((
        "ss_07_01_ul.png", 820, 240,
        browser_frame(
            "http://127.0.0.1:5500/list_ul.html", "Daftar Belanja",
            "<h3>Daftar Belanja Pasar:</h3><ul style='margin:6px 0 0 0'><li>Bawang Merah</li><li>Cabai Rawit</li><li>Minyak Goreng</li></ul>"
        )
    ))

    # 7. Bab 7.2: Ordered List <ol>
    specs.append((
        "ss_07_02_ol.png", 820, 240,
        browser_frame(
            "http://127.0.0.1:5500/list_ol.html", "Langkah Memasak",
            "<h3>Langkah Memasak Mie Instan:</h3><ol style='margin:6px 0 0 0'><li>Rebus air hingga mendidih.</li><li>Masukkan mie ke dalam air panas.</li><li>Campurkan bumbu di piring lalu sajikan.</li></ol>"
        )
    ))

    # 8. Bab 8.1: Tiga jenis link
    specs.append((
        "ss_08_01_tiga_link.png", 820, 230,
        browser_frame(
            "http://127.0.0.1:5500/tautan.html", "Jenis Tautan HTML",
            """<p>Kunjungi situs resmi <a href='#' style='color:#1a0dab'>Permata UI Madura</a> untuk info lebih lanjut.</p>
               <p>Pelajari lebih lanjut tentang kami di halaman <a href='#' style='color:#551a8b'>Profil Saya</a>.</p>
               <p>Butuh bantuan cepat? Langsung lompat ke bagian <a href='#' style='color:#1a0dab'>Pertanyaan Populer (FAQ)</a>.</p>"""
        )
    ))

    # 9. Bab 8.2: target="_blank" dan download
    specs.append((
        "ss_08_02_target_download.png", 820, 175,
        browser_frame(
            "http://127.0.0.1:5500/unduh.html", "Atribut Tautan",
            "<div style='font-size:18px'><a href='#' style='color:#1a0dab;margin-right:16px'>Unduh PDF</a><a href='#' style='color:#1a0dab'>Unduh Aplikasi</a></div>"
        )
    ))

    # 10. Bab 8.4: ID Anchor
    specs.append((
        "ss_08_04_id_anchor.png", 820, 235,
        browser_frame(
            "http://127.0.0.1:5500/halaman.html#bagian-kontak", "Navigasi ID Anchor",
            """<p><a href='#bagian-kontak' style='color:#1a0dab'>Langsung Lompat ke Kontak</a></p>
               <div style='border-top:1px dashed #cbd5e1;margin:10px 0;padding-top:10px'>
                 <h2>Kontak Kami</h2>
                 <p>Hubungi kami di permata@kampus.ac.id</p>
               </div>"""
        )
    ))

    # 11. Bab 8.5a: Basic button
    specs.append((
        "ss_08_05_button_dasar.png", 820, 170,
        browser_frame(
            "http://127.0.0.1:5500/tombol.html", "Tombol Dasar",
            "<div><button style='font-size:16px;padding:6px 14px;font-family:Noto Sans,sans-serif;cursor:pointer'>Klik Saya</button></div>"
        )
    ))

    # 12. Bab 8.5b: Button types in form
    specs.append((
        "ss_08_05_button_types.png", 820, 225,
        browser_frame(
            "http://127.0.0.1:5500/form_tombol.html", "Jenis Tipe Button",
            """<div style='font-family:Noto Sans,sans-serif;font-size:14px'>
                 <div style='margin-bottom:12px'>Nama: <input type='text' style='padding:4px 8px;border:1px solid #9ca3af;border-radius:3px;width:210px'></div>
                 <div style='display:flex;gap:8px'>
                   <button style='padding:5px 12px'>Kirim Data</button>
                   <button style='padding:5px 12px'>Batal / Reset</button>
                   <button style='padding:5px 12px'>Tombol Bantuan</button>
                 </div>
               </div>"""
        )
    ))

    # 13. Bab 8.5c: Disabled vs active button
    specs.append((
        "ss_08_05_button_disabled.png", 820, 170,
        browser_frame(
            "http://127.0.0.1:5500/tombol_disabled.html", "Atribut Disabled",
            """<div style='display:flex;gap:10px;font-family:Noto Sans,sans-serif'>
                 <button disabled style='padding:6px 14px;font-size:14px;color:#9ca3af;background:#f3f4f6;border:1px solid #d1d5db;border-radius:3px'>Tombol Tidak Aktif</button>
                 <button style='padding:6px 14px;font-size:14px;color:#111827;background:#f9fafb;border:1px solid #6b7280;border-radius:3px'>Pilih Paket A</button>
               </div>"""
        )
    ))

    # 14. Bab 9.1: Tag <img> kitten
    specs.append((
        "ss_09_01_img_kucing.png", 820, 290,
        browser_frame(
            "http://127.0.0.1:5500/gambar.html", "Menampilkan Gambar",
            f"<div><img src='{kitten_uri}' style='height:175px;width:auto;display:block'></div>"
        )
    ))

    # 15. Bab 9.3a: Tag <video>
    specs.append((
        "ss_09_03_video.png", 820, 345,
        browser_frame(
            "http://127.0.0.1:5500/video.html", "Pemutar Video HTML5",
            f"<div><img src='{video_uri}' style='height:230px;width:auto;display:block;border-radius:2px'></div>"
        )
    ))

    # 16. Bab 9.3b: Tag <audio>
    specs.append((
        "ss_09_03_audio.png", 820, 185,
        browser_frame(
            "http://127.0.0.1:5500/audio.html", "Pemutar Audio HTML5",
            """<div style='display:inline-flex;align-items:center;gap:14px;background:#f1f3f4;border-radius:999px;padding:10px 18px;width:360px;font-family:Noto Sans,sans-serif;font-size:13px;color:#202124'>
                 <span style='font-size:14px'>&#9654;</span>
                 <span>0:00 / 6:12</span>
                 <div style='flex:1;height:4px;background:#bdc1c6;border-radius:2px;position:relative'><div style='width:20%;height:100%;background:#202124;border-radius:2px'></div></div>
                 <span>&#128266;</span>
                 <span>&#8942;</span>
               </div>"""
        )
    ))

    # 17. Bab 10.2: Form pendaftaran siswa baru
    specs.append((
        "ss_10_02_form_pendaftaran.png", 820, 425,
        browser_frame(
            "http://127.0.0.1:5500/daftar.html", "Permata - Form Pendaftaran",
            """<h2 style='margin-bottom:10px'>Pendaftaran Siswa Baru</h2>
               <div style='font-size:13.5px;display:flex;flex-direction:column;gap:8px'>
                 <div><label>Nama Lengkap:</label><br><input type='text' placeholder='Masukkan nama sesuai ijazah' style='width:230px;padding:3px 6px'></div>
                 <div><label>Kata Sandi:</label><br><input type='password' value='••••••' style='width:180px;padding:3px 6px'></div>
                 <div><label>Alamat Email:</label><br><input type='email' placeholder='nama@email.com' style='width:200px;padding:3px 6px'></div>
                 <div><label>Umur:</label><br><input type='number' value='17' style='width:75px;padding:3px 6px'></div>
                 <div>Jenis Kelamin: <input type='radio' checked> Laki-Laki &nbsp; <input type='radio'> Perempuan</div>
                 <div><button style='padding:4px 12px'>Kirim Data Pendaftaran</button></div>
               </div>"""
        )
    ))

    # 18. Bab 10.3: <select> dan <textarea>
    specs.append((
        "ss_10_03_select_textarea.png", 820, 260,
        browser_frame(
            "http://127.0.0.1:5500/dropdown.html", "Select & Textarea",
            """<div style='font-size:14px'>
                 <div style='margin-bottom:12px'>Kota Asal:
                   <select style='padding:3px 8px;margin-left:4px'>
                     <option>Jakarta</option><option>Surabaya</option><option>Bandung</option>
                   </select>
                 </div>
                 <div>Catatan Tambahan:<br>
                   <textarea rows='3' cols='46' style='margin-top:4px;padding:6px'>Mohon info jadwal daftar ulang.</textarea>
                 </div>
               </div>"""
        )
    ))

    # 19. Bab 10.4: Semua jenis tipe input (2 columns clean)
    specs.append((
        "ss_10_04_semua_input.png", 820, 355,
        browser_frame(
            "http://127.0.0.1:5500/semua_input.html", "Demo Semua Jenis Input",
            """<h3 style='margin-bottom:10px'>Formulir Lengkap Semua Tipe Input</h3>
               <div style='display:grid;grid-template-columns:1fr 1fr;gap:8px 24px;font-size:13px'>
                 <div>Nama: <input type='text' value='Budi' style='width:140px;padding:2px 5px'></div>
                 <div>Umur: <input type='number' value='18' style='width:70px;padding:2px 5px'></div>
                 <div>Email: <input type='email' value='budi@kampus.id' style='width:140px;padding:2px 5px'></div>
                 <div>Kepuasan: <input type='range' value='75' style='vertical-align:middle'></div>
                 <div>Sandi: <input type='password' value='123456' style='width:120px;padding:2px 5px'></div>
                 <div>Tanggal: <input type='date' value='2026-07-15' style='padding:2px 4px'></div>
                 <div>Kelamin: <input type='radio' checked> L &nbsp; <input type='radio'> P</div>
                 <div>Warna: <input type='color' value='#0f4c6c' style='vertical-align:middle;height:22px'></div>
                 <div>Hobi: <input type='checkbox' checked> Coding <input type='checkbox'> Membaca</div>
                 <div>Upload: <input type='file' style='font-size:11.5px'></div>
               </div>
               <div style='margin-top:12px;display:flex;gap:8px'><button style='padding:4px 12px'>Kirim</button><button style='padding:4px 12px'>Reset</button><button style='padding:4px 12px'>Tombol Biasa</button></div>"""
        )
    ))

    # 20. Bab 11.2: Tabel sederhana
    specs.append((
        "ss_11_02_tabel_sederhana.png", 820, 285,
        browser_frame(
            "http://127.0.0.1:5500/tabel.html", "Contoh Tabel HTML",
            """<h2 style='margin-bottom:8px'>Daftar Nilai Siswa</h2>
               <table border='1' cellpadding='5' cellspacing='2' style='border-collapse:separate;border:1px solid #333;font-size:15px'>
                 <tr><th>Nama</th><th>Kelas</th><th>Nilai</th></tr>
                 <tr><td>Rian Budiman</td><td>XII RPL 1</td><td>90</td></tr>
                 <tr><td>Siti Aminah</td><td>XII RPL 2</td><td>88</td></tr>
                 <tr><td>Budi Santoso</td><td>XII RPL 1</td><td>95</td></tr>
               </table>"""
        )
    ))

    # 21. Bab 11.3: Tabel semantik thead, tbody, tfoot
    specs.append((
        "ss_11_03_tabel_semantik.png", 820, 280,
        browser_frame(
            "http://127.0.0.1:5500/tabel_semantik.html", "Tabel Semantik HTML5",
            """<table border='1' cellpadding='5' cellspacing='2' style='border-collapse:separate;border:1px solid #333;font-size:15px'>
                 <thead><tr><th>Nama</th><th>Kelas</th><th>Nilai</th></tr></thead>
                 <tbody>
                   <tr><td>Rian Budiman</td><td>XII RPL 1</td><td>90</td></tr>
                   <tr><td>Siti Aminah</td><td>XII RPL 2</td><td>88</td></tr>
                   <tr><td>Budi Santoso</td><td>XII RPL 1</td><td>95</td></tr>
                 </tbody>
                 <tfoot><tr style='font-weight:700'><td colspan='2'>Rata-rata Kelas</td><td>91</td></tr></tfoot>
               </table>"""
        )
    ))

    # 22. Bab 12.4: Semantic HTML5 layout
    specs.append((
        "ss_12_04_semantic_page.png", 820, 360,
        browser_frame(
            "http://127.0.0.1:5500/semantik_layout.html", "Portal Berita Mahasiswa",
            """<h2 style='margin-bottom:6px'>Portal Berita Mahasiswa Permata</h2>
               <ul style='margin:0 0 8px 0;font-size:14px'>
                 <li><a href='#' style='color:#1a0dab'>Beranda</a></li>
                 <li><a href='#' style='color:#1a0dab'>Profil</a></li>
                 <li><a href='#' style='color:#1a0dab'>Kontak</a></li>
               </ul>
               <h3 style='margin:6px 0 4px 0'>Mahasiswa Teknik Informatika Juara AI Internasional</h3>
               <p style='margin:0 0 8px 0;font-size:14px'>Prestasi membanggakan diraih tim mahasiswa dalam kompetisi riset AI.</p>
               <h3 style='margin:4px 0;font-size:16px'>Agenda Kegiatan Terdekat</h3>
               <ul style='margin:0;font-size:13.5px'><li>Seminar Web Modern 2026</li><li>Bootcamp Backend Developer</li></ul>"""
        )
    ))

    # 23. Bab 13.3: ARIA button replacing broken img-094
    specs.append((
        "ss_13_03_aria_button.png", 820, 215,
        browser_frame(
            "http://127.0.0.1:5500/aria.html", "Aksesibilitas ARIA",
            """<div style='font-family:Noto Sans,sans-serif;display:flex;align-items:center;gap:18px'>
                 <button style='padding:8px 14px;font-size:15px;font-weight:700;cursor:pointer;border:2px solid #1a73e8;border-radius:4px;background:#ffffff'>X</button>
                 <div style='background:#f8fafc;border:1px solid #cbd5e1;border-radius:4px;padding:8px 12px;font-size:12.5px;color:#334155'>
                   <div><b>Screen Reader Output:</b> "Tombol <i>Tutup Jendela Iklan</i>"</div>
                   <div style='color:#64748b;margin-top:2px'>Atribut aktif: <code>aria-label="Tutup Jendela Iklan"</code></div>
                 </div>
               </div>"""
        )
    ))

    # 24. Bab 14.1: Inspect Element Chrome DevTools docked bottom
    specs.append((
        "ss_14_01_devtools.png", 820, 375,
        browser_frame(
            "http://127.0.0.1:5500/index.html", "Inspect Element Demo",
            """<div style='padding:16px 20px;flex:1'>
                 <h1 style='margin:0 0 6px 0;background:rgba(111,168,220,0.35);display:inline-block;padding:2px 4px'>Selamat Datang di Permata!</h1>
                 <p style='margin:0'>Belajar membedah struktur HTML secara langsung.</p>
               </div>
               <div style='border-top:1px solid #dadce0;background:#f8f9fa;font-family:Noto Sans,sans-serif;font-size:12px;height:145px'>
                 <div style='display:flex;gap:16px;padding:5px 12px;border-bottom:1px solid #dadce0;color:#5f6368'>
                   <span style='color:#1a73e8;border-bottom:2px solid #1a73e8;padding-bottom:3px;font-weight:600'>Elements</span>
                   <span>Console</span><span>Sources</span><span>Network</span>
                 </div>
                 <div style='padding:8px 14px;font-family:DejaVu Sans Mono,monospace;font-size:11.5px;line-height:1.5;color:#202124'>
                   <div>&lt;<span style='color:#881280'>html</span> <span style='color:#994500'>lang</span>=<span style='color:#1a1aa6'>"id"</span>&gt;</div>
                   <div style='padding-left:14px'>&lt;<span style='color:#881280'>body</span>&gt;</div>
                   <div style='padding-left:28px;background:#e8f0fe'>&lt;<span style='color:#881280'>h1</span>&gt;Selamat Datang di Permata!&lt;/<span style='color:#881280'>h1</span>&gt;</div>
                   <div style='padding-left:28px'>&lt;<span style='color:#881280'>p</span>&gt;Belajar membedah struktur HTML secara langsung.&lt;/<span style='color:#881280'>p</span>&gt;</div>
                   <div style='padding-left:14px'>&lt;/<span style='color:#881280'>body</span>&gt;</div>
                 </div>
               </div>""",
            no_pad=True
        )
    ))

    # 25. Bab 15.3: index.html SMK Rekayasa Informatika Utama
    specs.append((
        "ss_15_03_index.png", 820, 360,
        browser_frame(
            "http://127.0.0.1:5500/my-school-website/index.html", "Beranda - SMK Rekayasa Informatika Utama",
            """<h1 style='font-size:22px;margin-bottom:4px'>SMK Rekayasa Informatika Utama</h1>
               <p style='margin-bottom:6px;font-size:13.5px'>Mencetak Generasi Unggul di Era Digital</p>
               <ul style='margin:0 0 10px 0;font-size:13.5px'>
                 <li><a href='#' style='color:#1a0dab'><strong>Beranda</strong></a></li>
                 <li><a href='#' style='color:#1a0dab'>Profil Sekolah</a></li>
                 <li><a href='#' style='color:#1a0dab'>Galeri Kegiatan</a></li>
                 <li><a href='#' style='color:#1a0dab'>Hubungi Kami</a></li>
               </ul>
               <h2 style='font-size:17px;margin-bottom:4px'>SMK Rekayasa Informatika Gelar Coding Bootcamp Intensif</h2>
               <p style='font-size:13px;color:#475569;margin-bottom:4px'>Diterbitkan pada: 15 Juli 2026</p>
               <p style='font-size:13.5px'>Lebih dari 100 siswa antusias mengikuti Coding Bootcamp untuk menyiapkan talenta era industri 4.0.</p>"""
        )
    ))

    # 26. Bab 15.4: profil.html
    specs.append((
        "ss_15_04_profil.png", 820, 350,
        browser_frame(
            "http://127.0.0.1:5500/my-school-website/profil.html", "Profil Sekolah - SMK Rekayasa Informatika",
            """<h1 style='font-size:22px;margin-bottom:4px'>Profil Lengkap Sekolah</h1>
               <p style='margin-bottom:6px;font-size:13.5px'>SMK Rekayasa Informatika Utama</p>
               <ul style='margin:0 0 8px 0;font-size:13px'>
                 <li><a href='#' style='color:#1a0dab'>Beranda</a></li>
                 <li><a href='#' style='color:#1a0dab'><strong>Profil Sekolah</strong></a></li>
                 <li><a href='#' style='color:#1a0dab'>Galeri Kegiatan</a></li>
               </ul>
               <h2 style='font-size:17px;margin-bottom:3px'>Sejarah Berdiri</h2>
               <p style='font-size:13px;margin-bottom:6px'>Didirikan tahun 2005 dengan 1 program keahlian RPL hingga menjadi sekolah rujukan nasional.</p>
               <h2 style='font-size:17px;margin-bottom:3px'>Visi dan Misi</h2>
               <p style='font-size:13px'><b>Visi:</b> Menjadi pusat pendidikan teknologi kejuruan terunggul bertaraf internasional tahun 2030.</p>"""
        )
    ))

    # 27. Bab 15.5: galeri.html
    specs.append((
        "ss_15_05_galeri.png", 820, 340,
        browser_frame(
            "http://127.0.0.1:5500/my-school-website/galeri.html", "Galeri Kegiatan - SMK Rekayasa Informatika",
            f"""<h1 style='font-size:22px;margin-bottom:4px'>Galeri Visual Sekolah</h1>
               <p style='margin-bottom:6px;font-size:13px'>Dokumentasi Kegiatan dan Fasilitas Pembelajaran Kami</p>
               <h2 style='font-size:17px;margin-bottom:8px'>Album Foto &amp; Video Profil Sekolah</h2>
               <div style='display:flex;gap:14px;align-items:flex-start'>
                 <div style='border:1px solid #cbd5e1;padding:6px;font-size:12px;width:210px'>
                   <div style='height:82px;background:#e2e8f0;display:flex;align-items:center;justify-content:center;color:#334155;font-family:Noto Sans,sans-serif;font-weight:600'>[Lab Komputer RPL]</div>
                   <div style='margin-top:4px'>Laboratorium Desain &amp; RPL</div>
                 </div>
                 <div>
                   <img src='{video_uri}' style='height:110px;width:auto;display:block;border:1px solid #cbd5e1'>
                   <div style='font-size:12px;margin-top:3px'>Video Profil Sekolah</div>
                 </div>
               </div>"""
        )
    ))

    # 28. Bab 15.6: kontak.html
    specs.append((
        "ss_15_06_kontak.png", 820, 415,
        browser_frame(
            "http://127.0.0.1:5500/my-school-website/kontak.html", "Hubungi Kami - SMK Rekayasa Informatika",
            """<h1 style='font-size:22px;margin-bottom:6px'>Formulir Hubungi Kami</h1>
               <div style='font-size:13.5px;display:flex;flex-direction:column;gap:7px'>
                 <div>Nama Lengkap Anda:<br><input type='text' placeholder='Contoh: Budi Santoso' style='width:240px;padding:3px 6px'></div>
                 <div>Alamat Email Aktif:<br><input type='email' placeholder='nama@email.com' style='width:240px;padding:3px 6px'></div>
                 <div>Kategori Pertanyaan:<br>
                   <select style='padding:3px 6px'><option>Penerimaan Siswa Baru (PPDB)</option><option>Kerjasama Industri</option></select>
                 </div>
                 <div>Pesan Pertanyaan:<br><textarea rows='2' cols='44' placeholder='Tuliskan pertanyaan secara detail...'></textarea></div>
                 <div><button style='padding:4px 12px'>Kirim Pesan Sekarang</button></div>
               </div>"""
        )
    ))

    # 29. Bab 1.6/1.7: Halaman pertama pertamaku.html (Dopamine Hit Bab 1)
    specs.append((
        "ss_01_pertamaku.png", 820, 225,
        browser_frame(
            "file:///C:/belajar-web/pertamaku.html", "Web Pertamaku",
            "<h1>Halo Dunia! Ini Web Pertamaku</h1><p>Ternyata membuat halaman web itu seru dan mudah dipahami.</p>"
        )
    ))

    # 30. Bab 6.4: Block vs Inline dengan warna latar bantu visual
    specs.append((
        "ss_06_04_block_inline.png", 820, 235,
        browser_frame(
            "http://127.0.0.1:5500/block_inline.html", "Block vs Inline",
            """<div style='background:#dbeafe;padding:6px 10px;margin-bottom:8px;border:1px solid #93c5fd'>Judul Blok (&lt;h2&gt;): memakan seluruh lebar baris dari kiri ke kanan.</div>
               <p style='margin-bottom:8px;background:#e0f2fe;padding:5px 10px;border:1px solid #7dd3fc'>Paragraf Blok (&lt;p&gt;): selalu turun memulai baris baru.</p>
               <div>Teks biasa dengan <span style='background:#dcfce7;border:1px solid #86efac;padding:2px 6px'>elemen inline (&lt;span&gt;)</span> dan <strong style='background:#fef3c7;border:1px solid #fcd34d;padding:2px 6px'>&lt;strong&gt;</strong> tetap sejajar di baris yang sama!</div>"""
        )
    ))

    # 31. Bab 7.2: Nested List (List Bersarang)
    specs.append((
        "ss_07_nested_list.png", 820, 265,
        browser_frame(
            "http://127.0.0.1:5500/nested_list.html", "Nested List HTML",
            """<h3>Kurikulum Belajar Web:</h3>
               <ul style='margin:6px 0 0 0'>
                 <li>Fondasi Tampilan
                   <ul><li>HTML5 Struktur Halaman</li><li>CSS Tata Letak &amp; Warna</li></ul>
                 </li>
                 <li>Logika &amp; Server
                   <ul><li>JavaScript Interaktif</li><li>PHP &amp; Database MySQL</li></ul>
                 </li>
               </ul>"""
        )
    ))

    # 32. Bab 11.4: Tabel Jadwal dengan colspan dan rowspan
    specs.append((
        "ss_11_04_jadwal_span.png", 820, 290,
        browser_frame(
            "http://127.0.0.1:5500/jadwal.html", "Jadwal Colspan & Rowspan",
            """<h3 style='margin-bottom:8px'>Jadwal Piket &amp; Belajar Lab</h3>
               <table border='1' cellpadding='6' cellspacing='2' style='border-collapse:separate;border:1px solid #333;font-size:14.5px'>
                 <tr><th>Waktu</th><th>Senin</th><th>Selasa</th><th>Rabu</th></tr>
                 <tr><td>08.00 - 09.30</td><td rowspan='2' style='background:#f0fdf4;text-align:center'>Praktik HTML<br>(2 Sesi)</td><td>Matematika</td><td>Bahasa Inggris</td></tr>
                 <tr><td>09.30 - 11.00</td><td>Basis Data</td><td>Desain UI</td></tr>
                 <tr><td>11.00 - 11.30</td><td colspan='3' style='text-align:center;background:#fffbeb;font-weight:700'>ISTIRAHAT BERSAMA (3 Kolom Digabung)</td></tr>
               </table>"""
        )
    ))

    # 33. Bab 14.3: W3C Nu Html Checker Valid
    specs.append((
        "ss_14_03_w3c_validator.png", 820, 260,
        browser_frame(
            "https://validator.w3.org/nu/", "Nu Html Checker - W3C",
            """<div style='font-family:Noto Sans,sans-serif;font-size:13.5px'>
                 <div style='font-weight:700;color:#2f4f8a;font-size:16px;margin-bottom:8px'>Nu Html Checker</div>
                 <div style='background:#f8fafc;border:1px solid #cbd5e1;padding:8px 12px;border-radius:4px;margin-bottom:10px;font-size:12.5px;color:#475569'>
                   Showing results for direct input &mdash; Checking mode: <b>HTML5</b>
                 </div>
                 <div style='background:#dff0d8;border:1px solid #b2dba1;color:#2b542c;padding:10px 14px;border-radius:4px;font-weight:600'>
                   &#10004; Document checking completed. No errors or warnings to show.
                 </div>
               </div>"""
        )
    ))

    for fname, w, h, html_doc in specs:
        out = os.path.join(OUT_DIR, fname)
        render_html_to_png(html_doc, out, width=w, height=h)
        print("Generated:", fname)
    print(f"Done generating {len(specs)} Chrome-framed screenshots.")


if __name__ == "__main__":
    main()
