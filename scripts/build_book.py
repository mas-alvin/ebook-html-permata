#!/usr/bin/env python3
"""
Two-pass HTML/CSS -> Headless Chrome A5 PDF builder for BUKU AJAR HTML PERMATA.
Pass 1 compiles HTML -> scratch PDF, extracts exact page numbers via pdftotext,
Pass 2 injects synchronized page numbers into clickable TOC dot-leader rows
and compiles final BUKU AJAR HTML PERMATA.pdf.
"""

import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "src"))

from content_part1 import build_bab_1_to_5, build_front_matter  # noqa: E402
from content_part2 import build_bab_6_to_10  # noqa: E402
from content_part3 import build_bab_11_to_end  # noqa: E402


def assemble_html(toc_pages: dict[str, str] | None = None) -> str:
    body = "\n".join([
        build_front_matter(toc_pages),
        build_bab_1_to_5(),
        build_bab_6_to_10(),
        build_bab_11_to_end(),
    ])
    html_doc = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <title>HTML Fundamental Untuk Pemula - PERMATA</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
{body}
</body>
</html>
"""
    out_html = os.path.join(ROOT, "src/book.html")
    with open(out_html, "w", encoding="utf-8") as f:
        f.write(html_doc)
    return out_html


def chrome_print_pdf(html_path: str, pdf_path: str):
    cmd = [
        "google-chrome",
        "--headless",
        "--no-sandbox",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        f"file://{html_path}",
    ]
    subprocess.run(cmd, check=True, capture_output=True)


def extract_pages_text(pdf_path: str) -> list[str]:
    res = subprocess.run(
        ["pdftotext", pdf_path, "-"],
        check=True,
        capture_output=True,
        text=True,
    )
    pages = res.stdout.split("\x0c")
    if pages and not pages[-1].strip():
        pages.pop()
    return [re.sub(r"\s+", " ", p).strip() for p in pages]


TOC_MARKERS = [
    ("hak-cipta", "KETENTUAN HAK CIPTA"),
    ("kata-pengantar", "KATA PENGANTAR"),
    ("daftar-isi", "DAFTAR ISI Contents"),

    ("bab-1", "BAB 1 Berkenalan dengan HTML"),
    ("sec-1-1", "1.1 Pendahuluan"),
    ("sec-1-2", "1.2 Pengertian HTML"),
    ("sec-1-3", "1.3 Tujuan HTML"),
    ("sec-1-4", "1.4 Cara Kerja HTML & Browser"),
    ("sec-1-5", "1.5 Ilustrasi Alur Penayangan Web"),
    ("sec-1-6", "1.6 Anatomi Tag HTML"),
    ("sec-1-7", "1.7 Kesalahan Umum, Tips & Best Practice"),
    ("ringkasan-1", "Ringkasan Bab 1"),
    ("latihan-1", "Latihan & Mini Project"),

    ("bab-2", "BAB 2 Sejarah Singkat Web & Browser War"),
    ("sec-2-1", "2.1 Kelahiran World Wide Web (Tim Berners-Lee)"),
    ("sec-2-2", "2.2 Perang Browser Pertama dan Kedua"),
    ("sec-2-3", "2.3 Konflik Standarisasi (W3C vs WHATWG)"),
    ("sec-2-4", "2.4 Memahami Era HTML5 Living Standard Modern"),
    ("sec-2-5", "2.5 Contoh Perbandingan Kode Sejarah"),
    ("sec-2-6", "2.6 Kesalahan Umum & Tips Belajar Sejarah Web"),
    ("ringkasan-2", "Ringkasan Bab 2"),
    ("latihan-2", "Latihan & Mini Project"),

    ("bab-3", "BAB 3 Setup Lingkungan Kerja (VS Code & Live Server)"),
    ("sec-3-1", "3.1 Mengenal Code Editor VS Code"),
    ("sec-3-2", "3.2 Langkah Instalasi Visual Studio Code"),
    ("sec-3-3", "3.3 Mengenal Extension: Live Server & Prettier"),
    ("sec-3-4", "3.4 Produktivitas Ekstrem dengan Shortcut Emmet"),
    ("ringkasan-3", "Ringkasan Bab 3"),
    ("latihan-3", "Latihan & Mini Project"),

    ("bab-4", "BAB 4 Anatomi Dokumen HTML (Tag, Atribut, Elemen & Struktur)"),
    ("sec-4-1", "4.1 Pengertian Tag, Atribut, dan Elemen"),
    ("sec-4-2", "4.2 Membedah Deklarasi <!DOCTYPE html>"),
    ("sec-4-3", "4.3 Tiga Serangkai: Tag <html>, <head>, dan <body>"),
    ("sec-4-4", "4.4 Konsep DOM (Document Object Model)"),
    ("sec-4-5", "4.5 Kesalahan Umum & Best Practice Penulisan Kode"),
    ("ringkasan-4", "Ringkasan Bab 4"),
    ("latihan-4", "Latihan & Mini Project"),

    ("bab-5", "BAB 5 Head Element & Metadata untuk SEO"),
    ("sec-5-1", "5.1 Judul Halaman lewat Tag <title>"),
    ("sec-5-2", "5.2 Mengatur Charset UTF-8 & Meta Description untuk SEO"),
    ("sec-5-3", "5.3 Web Mobile-Friendly dengan Viewport Meta"),
    ("sec-5-4", "5.4 Memasang Favicon Website"),
    ("ringkasan-5", "Ringkasan Bab 5"),
    ("latihan-5", "Latihan & Mini Project"),

    ("bab-6", "BAB 6 Text Formatting: Semantik dan Aksesibilitas"),
    ("sec-6-1", "6.1 Hierarki Judul dengan Heading <h1> - <h6>"),
    ("sec-6-2", "6.2 Paragraf <p> dan Memaksa Baris Baru <br>"),
    ("sec-6-3", "6.3 Tag Penekanan Semantik: <strong>, <em>, <code>, <pre>"),
    ("sec-6-4", "6.4 Aturan Perilaku Elemen Block vs Inline"),
    ("ringkasan-6", "Ringkasan Bab 6"),
    ("latihan-6", "Latihan & Mini Project"),

    ("bab-7", "BAB 7 Mengelola List dan Karakter Khusus"),
    ("sec-7-1", "7.1 Membuat List Tak Berurutan <ul> & <li>"),
    ("sec-7-2", "7.2 Membuat List Berurutan <ol> & <li>"),
    ("sec-7-3", "7.3 Karakter Khusus (HTML Entities)"),
    ("ringkasan-7", "Ringkasan Bab 7"),
    ("latihan-7", "Latihan & Mini Project"),

    ("bab-8", "BAB 8 Hyperlink & Button"),
    ("sec-8-1", "8.1 Menghubungkan Dunia lewat Tag Anchor (<a>)"),
    ("sec-8-2", '8.2 Atribut href, target="_blank", dan download'),
    ("sec-8-3", "8.3 Perbedaan Penting Absolute vs Relative Path"),
    ("sec-8-4", "8.4 Membuat Navigasi Satu Halaman dengan ID Anchor"),
    ("sec-8-5", "8.5 Tag <button> dan Jenis-Jenisnya"),
    ("ringkasan-8", "Ringkasan Bab 8"),
    ("latihan-8", "Latihan & Mini Project"),

    ("bab-9", "BAB 9 Multimedia: Gambar, Audio, dan Video"),
    ("sec-9-1", "9.1 Tag <img> dan Atribut alt"),
    ("sec-9-2", "9.2 Format Gambar Masa Depan: SVG dan WebP"),
    ("sec-9-3", "9.3 Menyematkan Pemutar Suara <audio> dan Video <video>"),
    ("sec-9-4", "9.4 Menyematkan Konten Eksternal Menggunakan <iframe>"),
    ("ringkasan-9", "Ringkasan Bab 9"),
    ("latihan-9", "Latihan & Mini Project"),

    ("bab-10", "BAB 10 Form HTML5 dan Input Data"),
    ("sec-10-1", "10.1 Mekanisme Form Kirim Data (<form>, action, method)"),
    ("sec-10-2", "10.2 Variasi Input Modern HTML5"),
    ("sec-10-3", "10.3 Pilihan Dropdown <select> dan Area Tulis <textarea>"),
    ("sec-10-4", "10.4 Panduan Lengkap Jenis Atribut type pada Input"),
    ("sec-10-5", "10.5 Validasi Sederhana Tanpa JavaScript"),
    ("ringkasan-10", "Ringkasan Bab 10"),
    ("latihan-10", "Latihan & Mini Project"),

    ("bab-11", "BAB 11 Tabel HTML untuk Menyusun Data"),
    ("sec-11-1", "11.1 Mengenal Fungsi Tabel dalam Halaman Web"),
    ("sec-11-2", "11.2 Komponen Pembentuk Tabel <table>, <tr>, <th>, <td>"),
    ("sec-11-3", "11.3 Merapikan Tabel dengan <thead>, <tbody>, dan <tfoot>"),
    ("sec-11-4", "11.4 Atribut Penting pada Tabel (border, colspan, rowspan)"),
    ("ringkasan-11", "Ringkasan Bab 11"),
    ("latihan-11", "Latihan & Mini Project"),

    ("bab-12", "BAB 12 Semantic HTML (Struktur Modern)"),
    ("sec-12-1", '12.1 Mengapa Kita Harus Menghindari Penyakit "Div-Soup"?'),
    ("sec-12-2", "12.2 Mengenal Elemen Semantik Layout Modern"),
    ("sec-12-3", "12.3 Pembungkus Netral: Kapan Menggunakan <div> dan <span>?"),
    ("sec-12-4", "12.4 Contoh Kode Tata Letak Berstandar Industri"),
    ("ringkasan-12", "Ringkasan Bab 12"),
    ("latihan-12", "Latihan & Mini Project"),

    ("bab-13", "BAB 13 SEO Modern & WCAG Accessibility"),
    ("sec-13-1", "13.1 Hubungan Struktur Semantik dengan SEO Google"),
    ("sec-13-2", "13.2 Pengenalan Standar Aksesibilitas WCAG"),
    ("sec-13-3", "13.3 Pengenalan Atribut ARIA (aria-label) untuk Pembaca Layar"),
    ("ringkasan-13", "Ringkasan Bab 13"),
    ("latihan-13", "Latihan & Mini Project"),

    ("bab-14", "BAB 14 Inspect Element, DevTools, dan Validasi HTML"),
    ("sec-14-1", "14.1 Mengintip Dapur Web dengan Inspect Element Chrome DevTools"),
    ("sec-14-2", "14.2 Melakukan Debugging Kesalahan Pengetikan Tag HTML"),
    ("sec-14-3", "14.3 Memanfaatkan W3C Markup Validation Service"),
    ("ringkasan-14", "Ringkasan Bab 14"),
    ("latihan-14", "Latihan & Mini Project"),

    ("bab-15", "BAB 15 Membangun Website Portofolio"),
    ("sec-15-1", "15.1 Analisis Kebutuhan Konten & Desain Layout"),
    ("sec-15-2", "15.2 Struktur Folder Proyek yang Rapi dan Standar Industri"),
    ("sec-15-3", "15.3 Membuat Halaman Utama (index.html)"),
    ("sec-15-4", "15.4 Membuat Halaman Profil dan Prestasi (profil.html)"),
    ("sec-15-5", "15.5 Pembuatan Halaman Galeri (galeri.html)"),
    ("sec-15-6", "15.6 Pembuatan Halaman Kontak (kontak.html)"),
    ("sec-15-7", "15.7 Tahap Pengujian Akhir & Validasi Proyek"),
    ("ringkasan-15", "Ringkasan Bab 15"),
    ("latihan-15", "Latihan & Mini Project"),

    ("penutup", "KATA PENUTUP PENULIS Langkah Selanjutnya"),
    ("lampiran-a", "LAMPIRAN Lampiran A: Referensi Cepat Tag & Atribut HTML5"),
    ("lampiran-b", "LAMPIRAN Lampiran B: Pemecahan Masalah & Error Umum HTML"),
    ("lampiran-c", "LAMPIRAN Lampiran C: Shortcut VS Code, Emmet & Referensi Resmi"),
    ("glosarium", "GLOSARIUM & INDEKS"),
]


def _page_has_marker(page_text: str, key: str, marker: str) -> bool:
    pt = page_text.replace("-", "")
    mk = marker.replace("-", "")
    if key.startswith("bab-"):
        prefix = f"BAB {key.split('-')[1]} "
        if mk.startswith(prefix):
            return prefix.strip() in pt and mk[len(prefix):] in pt
    if mk.startswith("KATA PENUTUP PENULIS "):
        return "KATA PENUTUP PENULIS" in pt and mk[len("KATA PENUTUP PENULIS "):] in pt
    if mk.startswith("LAMPIRAN Lampiran A:"):
        return "LAMPIRAN" in pt and "Lampiran A:" in pt
    if mk.startswith("LAMPIRAN "):
        return mk[len("LAMPIRAN "):] in pt
    return mk in pt


def compute_toc_pages(pages: list[str]) -> dict[str, str]:
    toc = {}
    toc_start = 0
    for idx, txt in enumerate(pages):
        if "DAFTAR ISI Contents" in txt:
            toc_start = idx
            break

    bab1_idx = toc_start + 1
    for idx in range(toc_start + 1, len(pages)):
        if "Setelah menyelesaikan bab pertama ini" in pages[idx]:
            bab1_idx = idx
            break

    for idx in range(0, bab1_idx):
        if "hak-cipta" not in toc and "KETENTUAN HAK CIPTA" in pages[idx] and "Sanksi Pelanggaran" in pages[idx]:
            toc["hak-cipta"] = str(idx + 1)
        if "kata-pengantar" not in toc and "KATA PENGANTAR" in pages[idx] and "Selamat datang di dunia" in pages[idx]:
            toc["kata-pengantar"] = str(idx + 1)
        if "daftar-isi" not in toc and "DAFTAR ISI Contents" in pages[idx]:
            toc["daftar-isi"] = str(idx + 1)

    cur_idx = bab1_idx
    for key, marker in TOC_MARKERS:
        if key in ("hak-cipta", "kata-pengantar", "daftar-isi"):
            continue
        found = None
        for idx in range(cur_idx, len(pages)):
            if _page_has_marker(pages[idx], key, marker):
                found = idx
                break
        if found is None:
            raise RuntimeError(f"Marker not found after page {cur_idx + 1}: {key} -> {marker!r}")
        toc[key] = str(found + 1)
        cur_idx = found
    return toc


def main():
    scratch_pdf = os.path.join(
        "/home/dev-alvin/.gemini/antigravity/brain/c6b49394-5309-49b5-8fee-222878aa62e5/scratch",
        "html_pass1.pdf",
    )
    os.makedirs(os.path.dirname(scratch_pdf), exist_ok=True)
    final_pdf = os.path.join(ROOT, "BUKU AJAR HTML PERMATA.pdf")

    print("Pass 1: assembling HTML & printing PDF...")
    html_path = assemble_html(None)
    chrome_print_pdf(html_path, scratch_pdf)
    pages1 = extract_pages_text(scratch_pdf)
    print(f"Pass 1 rendered {len(pages1)} pages.")

    toc1 = compute_toc_pages(pages1)
    print("TOC computed. BAB 1 ->", toc1["bab-1"], "| Glosarium ->", toc1["glosarium"])

    print("Pass 2: injecting exact TOC page numbers & rendering final PDF...")
    html_path = assemble_html(toc1)
    chrome_print_pdf(html_path, final_pdf)
    pages2 = extract_pages_text(final_pdf)
    toc2 = compute_toc_pages(pages2)

    mismatches = [(k, toc1[k], toc2[k]) for k in toc1 if toc1[k] != toc2[k]]
    if mismatches:
        print("Page count shifted slightly in TOC; running Pass 3 to stabilize...", mismatches)
        html_path = assemble_html(toc2)
        chrome_print_pdf(html_path, final_pdf)
        pages3 = extract_pages_text(final_pdf)
        toc3 = compute_toc_pages(pages3)
        mismatches = [(k, toc2[k], toc3[k]) for k in toc2 if toc2[k] != toc3[k]]
        pages_final = pages3
    else:
        pages_final = pages2

    print(f"Final PDF generated: {final_pdf} ({len(pages_final)} pages, {os.path.getsize(final_pdf) // 1024} KB)")
    if mismatches:
        print("WARNING remaining TOC mismatches:", mismatches)
    else:
        print("100% TOC page numbers verified & synchronized!")


if __name__ == "__main__":
    main()
