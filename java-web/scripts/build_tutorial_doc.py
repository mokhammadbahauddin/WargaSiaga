# -*- coding: utf-8 -*-
r"""
Script Generator Dokumen Word Tutorial WargaSiaga:
C:\Users\ACER\Downloads\Tutorial_WargaSiaga.docx
Panduan Lengkap Menjalankan, Menggunakan, & Menjelaskan Sistem di Hadapan Dosen PBO
"""

import os
import shutil
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, hex_color):
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shd)

def set_cell_padding(cell, top=120, bottom=120, left=160, right=160):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for margin_name, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(margin_name)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_callout(doc, text, title=None, border_color="2563EB", bg_color="F8FAFC"):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    cell = table.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_background(cell, bg_color)
    set_cell_padding(cell, top=140, bottom=140, left=200, right=160)
    
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>\n'
        f'  <w:top w:val="none"/>\n'
        f'  <w:left w:val="single" w:sz="36" w:space="0" w:color="{border_color}"/>\n'
        f'  <w:bottom w:val="none"/>\n'
        f'  <w:right w:val="none"/>\n'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    if title:
        run_title = p.add_run(f"{title}\n")
        run_title.bold = True
        run_title.font.name = "Calibri"
        run_title.font.size = Pt(10.5)
        run_title.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
    run_txt = p.add_run(text)
    run_txt.font.name = "Calibri"
    run_txt.font.size = Pt(10)
    run_txt.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def format_table(table, col_widths, headers, data, align_cols=None):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    hdr_cells = table.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].text = title
        set_cell_background(hdr_cells[i], "1E3A8A")
        set_cell_padding(hdr_cells[i], top=120, bottom=120, left=140, right=140)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        for run in p.runs:
            run.bold = True
            run.font.name = "Calibri"
            run.font.size = Pt(9.5)
            run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            
    for r_idx, row_data in enumerate(data):
        row = table.add_row()
        bg_col = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.text = str(val)
            set_cell_background(cell, bg_col)
            set_cell_padding(cell, top=100, bottom=100, left=140, right=140)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            if align_cols and c_idx in align_cols:
                p.alignment = align_cols[c_idx]
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for run in p.runs:
                run.font.name = "Calibri"
                run.font.size = Pt(9)
                run.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)

    for row in table.rows:
        for idx, width in enumerate(col_widths):
            row.cells[idx].width = Inches(width)
            tcPr = row.cells[idx]._tc.get_or_add_tcPr()
            borders = parse_xml(
                f'<w:tcBorders {nsdecls("w")}>\n'
                f'  <w:top w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>\n'
                f'  <w:left w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>\n'
                f'  <w:bottom w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>\n'
                f'  <w:right w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>\n'
                f'</w:tcBorders>'
            )
            tcPr.append(borders)

def build_heading(doc, text, level=1):
    h = doc.add_heading(text, level=level)
    h.paragraph_format.keep_with_next = True
    if level == 1:
        h.paragraph_format.space_before = Pt(14)
        h.paragraph_format.space_after = Pt(6)
        for run in h.runs:
            run.font.name = "Calibri"
            run.font.size = Pt(15)
            run.bold = True
            run.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
    elif level == 2:
        h.paragraph_format.space_before = Pt(10)
        h.paragraph_format.space_after = Pt(4)
        for run in h.runs:
            run.font.name = "Calibri"
            run.font.size = Pt(12)
            run.bold = True
            run.font.color.rgb = RGBColor(0x1E, 0x40, 0xAF)
    elif level == 3:
        h.paragraph_format.space_before = Pt(6)
        h.paragraph_format.space_after = Pt(2)
        for run in h.runs:
            run.font.name = "Calibri"
            run.font.size = Pt(10.5)
            run.bold = True
            run.font.color.rgb = RGBColor(0x25, 0x63, 0xEB)
    return h

def build_paragraph(doc, text, bold_prefix=None, space_after=4):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.bold = True
        r_pre.font.name = "Calibri"
        r_pre.font.size = Pt(10)
        r_pre.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    r_txt = p.add_run(text)
    r_txt.font.name = "Calibri"
    r_txt.font.size = Pt(10)
    r_txt.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
    return p

def build_bullet(doc, text, bold_prefix=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.bold = True
        r_pre.font.name = "Calibri"
        r_pre.font.size = Pt(10)
        r_pre.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    r_txt = p.add_run(text)
    r_txt.font.name = "Calibri"
    r_txt.font.size = Pt(10)
    r_txt.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
    return p

def generate_tutorial_docx(output_path):
    doc = Document()
    
    for s in doc.sections:
        s.top_margin = Inches(1.0)
        s.bottom_margin = Inches(1.0)
        s.left_margin = Inches(1.0)
        s.right_margin = Inches(1.0)

    # Title
    p_pre = doc.add_paragraph()
    p_pre.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_pre = p_pre.add_run("PANDUAN PRAKTIS & TUTORIAL LENGKAP PENGGUNAAN")
    r_pre.bold = True
    r_pre.font.size = Pt(11)
    r_pre.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
    
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_title = p_title.add_run("TUTORIAL WARGASIAGA\nSISTEM PRIORITAS PENANGANAN LAPORAN FASILITAS UMUM")
    r_title.bold = True
    r_title.font.size = Pt(18)
    r_title.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_sub = p_sub.add_run("Panduan Menjalankan Sistem, Skenario Penggunaan, Alur Live Demo, dan Jawaban Pertanyaan Dosen per Anggota Tim")
    r_sub.italic = True
    r_sub.font.size = Pt(10)
    r_sub.font.color.rgb = RGBColor(0x47, 0x55, 0x69)
    doc.add_paragraph().paragraph_format.space_after = Pt(10)

    add_callout(
        doc,
        "Dokumen tutorial ini dirancang khusus untuk seluruh anggota kelompok mahasiswa sebagai panduan operasional "
        "menjalankan aplikasi secara lokal, mempraktikkan proses pelaporan warga hingga penanganan satgas, "
        "serta panduan komprehensif menjawab pertanyaan dosen penguji saat sesi sidang demo Tugas Besar PBO.",
        title="PANDUAN OPERASIONAL & PERSIAPAN UJIAN"
    )

    # BAB 1
    build_heading(doc, "1. Prasyarat Lingkungan & Cara Menjalankan Sistem", level=1)
    build_paragraph(
        doc,
        "Sebelum mendemokan atau menguji coba aplikasi, pastikan seluruh komponen perangkat lunak pendukung "
        "telah aktif di komputer Anda:"
    )
    build_bullet(doc, "JDK 17 LTS (Java Development Kit) telah terpasang dan terdaftar di System PATH.", "1. Java Environment: ")
    build_bullet(doc, "MySQL Server aktif pada port default 3306. Anda dapat menggunakan modul MySQL pada XAMPP Control Panel atau service MySQL bawaan sistem.", "2. Database Server (MySQL): ")
    build_bullet(doc, "Apache Tomcat 9.0.98 telah terpasang dan folder aplikasi siakad-pbo-web-1.0-SNAPSHOT terhubung sebagai context root.", "3. Web Application Server: ")

    build_heading(doc, "Langkah-Langkah Menjalankan Server:", level=2)
    build_bullet(doc, "Buka XAMPP Control Panel lalu klik 'Start' pada modul MySQL (atau pastikan port 3306 terbuka).", "Langkah A: ")
    build_bullet(doc, "Database wargasiaga_db beserta seluruh tabel (issues, resolution_history, officers, citizens) dan data seeder awal AKAN DIBUAT OTOMATIS oleh DBConnection.java saat aplikasi pertama kali dijalankan.", "Langkah B (Auto-Database): ")
    build_bullet(doc, "Jalankan Apache Tomcat dengan membuka terminal/PowerShell di direktori apache-tomcat-9.0.98/bin, lalu ketik perintah: .\\catalina.bat run.", "Langkah C (Start Server): ")
    build_bullet(doc, "Tunggu hingga muncul pesan 'Server startup in [xxxx] milliseconds'. Server kini siap melayani request web di port 8080.", "Langkah D: ")

    # BAB 2
    build_heading(doc, "2. URL Aplikasi & Hak Akses Pengguna", level=1)
    t_url = doc.add_table(rows=1, cols=3)
    format_table(
        t_url,
        [2.2, 1.8, 2.5],
        ["Halaman Antarmuka", "URL Akses Lokal", "Keterangan & Hak Akses"],
        [
            ["Portal Lapor Warga", "http://localhost:8080/lapor-warga.jsp", "Akses publik untuk seluruh warga (tanpa login). Mengisi pengaduan fasilitas rusak & pelacakan tiket."],
            ["Login Petugas Satgas", "http://localhost:8080/login.jsp", "Halaman autentikasi khusus petugas kelurahan / satgas penanganan."],
            ["Kredensial Demo Satgas", "Username: admin\nPassword: admin123", "Akun default yang telah otomatis di-seed ke database untuk sesi ujian."],
            ["Dashboard Antrean Satgas", "http://localhost:8080/GetAllLaporan", "Halaman antrean tugas satgas terurut skor prioritas tertinggi."],
            ["Interactive Mockup", "http://localhost:8080/mockup.html", "Prototipe UI/UX interaktif standalone yang dapat dioperasikan secara offline."]
        ]
    )
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # BAB 3
    build_heading(doc, "3. Skenario Penggunaan Aplikasi (Langkah demi Langkah)", level=1)
    
    build_heading(doc, "Skenario A: Warga Mengajukan Laporan Kerusakan", level=2)
    build_bullet(doc, "Buka peramban (Chrome / Edge / Firefox) dan akses: http://localhost:8080/lapor-warga.jsp.", "1. Buka Portal: ")
    build_bullet(doc, "Pilih salah satu dari 4 kategori kerusakan: 'Jalan Rusak', 'Saluran Tersumbat', 'Sampah Menumpuk', atau 'Lampu Jalan Mati'. Perhatikan bahwa input spesifik di bagian bawah akan otomatis berubah secara dinamis sesuai kategori yang dipilih!", "2. Pilih Kategori: ")
    build_bullet(doc, "Isi judul laporan (contoh: 'Got Mampet Pemicu Genangan'), lokasi persis (contoh: 'Jl. Merpati RT 02 / RW 04'), nama pelapor, nomor WhatsApp, serta tingkat urgensi dan dampak wilayah.", "3. Lengkapi Data: ")
    build_bullet(doc, "Klik tombol 'Kirim Laporan Pengaduan'. Sistem akan menghitung skor prioritas seketika menggunakan rumus polimorfis, menyimpannya ke MySQL, dan menampilkan notifikasi sukses ber-badge prioritas.", "4. Kirim & Simpan: ")

    build_heading(doc, "Skenario B: Petugas Satgas Memverifikasi & Menangani Laporan", level=2)
    build_bullet(doc, "Akses: http://localhost:8080/login.jsp, masukkan username 'admin' dan password 'admin123', lalu klik 'Masuk ke Dashboard'.", "1. Login Petugas: ")
    build_bullet(doc, "Pada halaman antrean laporan (display-laporan.jsp), petugas melihat daftar masalah yang otomatis tersusun dari Skor Prioritas TERTINGGI (Prioritas TINGGI di paling atas).", "2. Tinjau Antrean: ")
    build_bullet(doc, "Klik tombol 'Detail / Tindak Lanjut' pada laporan yang ingin diproses.", "3. Buka Detail: ")
    build_bullet(doc, "Pilih status baru: dari 'MASUK' ubah menjadi 'DIVERIFIKASI' (saat survei awal), lalu 'DIPROSES' (saat regu lapangan tiba membawa material), dan akhirnya 'SELESAI'.", "4. Transisi Status: ")
    build_bullet(doc, "Ketik catatan lapangan (contoh: 'Material aspal curah 2 ton tiba, pengerjaan penambalan dimulai'). Klik tombol 'Simpan & Perbarui Status'. Sistem secara atomik menyimpan catatan ke ResolutionHistory.", "5. Bubuhkan Catatan: ")

    build_heading(doc, "Skenario C: Warga Memantau Linimasa Transparansi (Audit Trail)", level=2)
    build_bullet(doc, "Warga kembali ke halaman pelacakan pada portal lapor warga.", "1. Buka Pelacakan: ")
    build_bullet(doc, "Warga melihat status terkini dan membaca riwayat linimasa (timeline) tindakan satgas secara transparan beserta waktu dan nama petugas yang bertindak.", "2. Transparansi Riwayat: ")

    # BAB 4
    build_heading(doc, "4. Panduan Menjawab Pertanyaan Dosen per Anggota Tim (Sidang PBO)", level=1)
    build_paragraph(
        doc,
        "Saat dosen penguji bertanya 'Bagian mana yang Anda kerjakan dalam kode Java?' "
        "berikut adalah panduan jawaban resmi dan file Java yang harus Anda buka untuk masing-masing mahasiswa:"
    )

    t_jawab = doc.add_table(rows=1, cols=3)
    format_table(
        t_jawab,
        [1.8, 2.0, 2.7],
        ["Mahasiswa & Modul", "File Java Sumber", "Jawaban Kunci & Konsep PBO yang Dijelaskan"],
        [
            [
                "Anggota 1\n(Ketua / Modul Jalan Rusak)",
                "• Prioritizable.java\n• PublicIssue.java\n• RoadDamage.java\n• GetAllLaporanServlet.java\n• IssueDAO.java",
                "\"Saya merancang Interface Prioritizable dan Abstract Class PublicIssue sebagai fondasi enkapsulasi sistem. Saya juga mengimplementasikan subclass RoadDamage dengan overriding method calculatePriority() yang menambahkan pembobotan unik dari damageLevel jalan (skala 1-5). Di lapisan web, saya membuat GetAllLaporanServlet yang menyortir antrean prioritas tertinggi ke terendah secara otomatis.\""
            ],
            [
                "Anggota 2\n(Modul Drainase & Portal Warga)",
                "• DrainageIssue.java\n• Citizen.java\n• LaporWargaServlet.java\n• IssueDAO.java (addIssue)\n• DBConnection.java",
                "\"Saya mengimplementasikan subclass polimorfis DrainageIssue yang menghitung risiko luapan got dengan pengali 5 poin mitigasi banjir. Saya juga merancang class Citizen untuk data pelapor. Pada LaporWargaServlet, saya menerapkan Factory Pattern untuk menginstansiasi subclass objek yang tepat sesuai kategori yang dipilih warga di web sebelum disimpan ke database.\""
            ],
            [
                "Anggota 3\n(Modul Sampah & Otentikasi Satgas)",
                "• WasteIssue.java\n• Officer.java\n• LoginHandleServlet.java\n• LogoutServlet.java\n• OfficerDAO.java",
                "\"Saya bertanggung jawab pada subclass WasteIssue untuk akumulasi tumpukan sampah liar serta entitas Officer. Di lapisan arsitektur, saya mengimplementasikan OfficerDAO dan LoginHandleServlet yang memvalidasi otentikasi login satgas, mengenkripsi kredensial, serta mengamankan sesi kerja petugas di dashboard kelurahan.\""
            ],
            [
                "Anggota 4\n(Modul Lampu PJU & Audit Trail)",
                "• StreetLightIssue.java\n• ResolutionHistory.java\n• PriorityCalculator.java\n• IssueStatus.java\n• UpdateStatusServlet.java",
                "\"Saya mengimplementasikan subclass StreetLightIssue dengan metrik titik lampu padam, komponen PriorityCalculator, dan entitas ResolutionHistory. Saya mengendalikan alur 4 status siklus hidup (MASUK -> DIVERIFIKASI -> DIPROSES -> SELESAI) melalui UpdateStatusServlet yang mencatat histori audit secara permanen setiap kali satgas melakukan penanganan.\""
            ]
        ]
    )
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # BAB 5
    build_heading(doc, "5. Struktur Direktori Proyek & Letak File", level=1)
    build_paragraph(
        doc,
        "Seluruh kode sumber Java Web WargaSiaga tersusun rapi di direktori proyek:\n"
        "C:\\Users\\ACER\\siakad-pbo\\java-web\\\n\n"
        "• Model (PBO Domain): src\\main\\java\\com\\wargasiaga\\model\\\n"
        "  - Prioritizable.java, PublicIssue.java, IssueStatus.java\n"
        "  - RoadDamage.java, DrainageIssue.java, WasteIssue.java, StreetLightIssue.java\n"
        "  - Citizen.java, Officer.java, ResolutionHistory.java, PriorityCalculator.java\n\n"
        "• Data Access Object (DAO): src\\main\\java\\com\\wargasiaga\\dao\\\n"
        "  - IssueDAO.java (CRUD, Factory Pattern, Sorting, Transaksi Histori)\n"
        "  - OfficerDAO.java (Otentikasi Satgas)\n\n"
        "• Database Utility: src\\main\\java\\com\\wargasiaga\\util\\\n"
        "  - DBConnection.java (JDBC Connection Pool & Auto Schema Creator)\n\n"
        "• Controller (Java Servlet): src\\main\\java\\com\\wargasiaga\\controller\\\n"
        "  - LaporWargaServlet.java, GetAllLaporanServlet.java, UpdateStatusServlet.java\n"
        "  - AddLaporanServlet.java, EditLaporanServlet.java, DeleteLaporanServlet.java\n"
        "  - LoginHandleServlet.java, LogoutServlet.java\n\n"
        "• Views & Antarmuka: src\\main\\webapp\\\n"
        "  - lapor-warga.jsp, display-laporan.jsp, edit-laporan.jsp, login.jsp, admin.jsp\n"
        "  - navbar.jsp, side-panel.jsp, mockup.html"
    )

    try:
        doc.save(output_path)
        print(f"[OK] Tutorial document saved: {output_path}")
    except PermissionError:
        alt = os.path.splitext(output_path)[0] + "_Updated.docx"
        doc.save(alt)
        print(f"[NOTE] Locked in Word. Saved to: {alt}")
        return alt
    return output_path

if __name__ == "__main__":
    dl_path = r"C:\Users\ACER\Downloads\Tutorial_WargaSiaga.docx"
    actual = generate_tutorial_docx(dl_path)
    
    docs_dir = r"C:\Users\ACER\siakad-pbo\java-web\docs"
    brain_dir = r"C:\Users\ACER\.gemini\antigravity-cli\brain\2169a961-7bdb-4a09-9b5d-4e70b9a86f72"
    
    for dst in [os.path.join(docs_dir, "Tutorial_WargaSiaga.docx"), os.path.join(brain_dir, "Tutorial_WargaSiaga.docx")]:
        try:
            shutil.copy2(actual, dst)
            print(f"Synced Tutorial to: {dst}")
        except Exception as e:
            print(f"Sync error: {e}")
