# -*- coding: utf-8 -*-
"""
Script Generator Dokumen Word (.docx) untuk WargaSiaga:
1. Draft_WargaSiaga.docx (Draf Panduan Teknis & Rancangan OOP Java Web MVC)
2. Proposal_WargaSiaga.docx (Proposal Lengkap 15 Bab Sesuai Outline Tubes PBO)

Dijalankan dengan: py -3.13 build_wargasiaga_docs.py
"""

import os
import shutil
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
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
    
    # Left border styling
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
    
    # Header row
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
            
    # Data rows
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

    # Set widths & thin grey borders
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

# ==========================================
# 1. GENERATE DRAFT_WARGASIAGA.DOCX
# ==========================================
def generate_draft_docx(output_path):
    doc = Document()
    
    # Margins 1 inch
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        
    # Title Header
    p_pre = doc.add_paragraph()
    p_pre.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_pre = p_pre.add_run("PANDUAN & DRAF TEKNIS TUBES PEMROGRAMAN BERORIENTASI OBJEK (PBO)")
    r_pre.bold = True
    r_pre.font.size = Pt(11)
    r_pre.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
    
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_title = p_title.add_run("WARGASIAGA\nSISTEM PRIORITAS PENANGANAN LAPORAN FASILITAS UMUM")
    r_title.bold = True
    r_title.font.size = Pt(18)
    r_title.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
    
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_sub = p_sub.add_run("Arsitektur Java Web MVC (JSP + Servlet + JavaBeans OOP + JDBC MySQL)\nKonsep OOP Murni, Polimorfisme Skor Prioritas, dan 4 Status Siklus Hidup")
    r_sub.italic = True
    r_sub.font.size = Pt(10)
    r_sub.font.color.rgb = RGBColor(0x47, 0x55, 0x69)
    doc.add_paragraph().paragraph_format.space_after = Pt(8)
    
    add_callout(
        doc,
        "Dokumen ini memuat panduan lengkap arsitektur perangkat lunak, class hierarchy OOP, "
        "rumus perhitungan prioritas polimorfis, rancangan database MySQL Single Table Inheritance, "
        "serta pembagian tanggung jawab 4 anggota tim mahasiswa untuk Tugas Besar PBO WargaSiaga.",
        title="TUJUAN DOKUMEN TEKNIS"
    )
    
    # 1. Gambaran Umum Aplikasi
    build_heading(doc, "1. Gambaran Umum Aplikasi", level=1)
    build_paragraph(
        doc,
        "WargaSiaga adalah aplikasi berbasis Java Web MVC yang dirancang untuk mencatat, memvalidasi, "
        "memprioritaskan secara otomatis, dan memantau penanganan laporan kerusakan fasilitas umum di lingkungan warga "
        "(skala Rukun Tetangga/Rukun Warga hingga Kelurahan). Kerusakan fasilitas umum yang sering diabaikan atau terlambat "
        "ditangani—seperti jalan berlubang, saluran drainase tersumbat pemicu banjir, tumpukan sampah liar, serta lampu "
        "penerangan jalan umum (PJU) mati—dapat memicu kecelakaan fisik dan keresahan sosial. WargaSiaga hadir sebagai jembatan "
        "transparan antara warga masyarakat dan tim satuan tugas (satgas) penanganan kelurahan."
    )
    build_paragraph(doc, "Tujuan Utama Aplikasi:", bold_prefix=None)
    build_bullet(doc, "Menyediakan portal web responsif bagi warga untuk melapor fasilitas rusak secara mandiri tanpa birokrasi berbelit.", "Portal Warga: ")
    build_bullet(doc, "Mengotomatisasi urutan kerja penanganan satgas berbasis skor urgensi, dampak wilayah, hari tunggu, dan polimorfisme kerusakan spesifik.", "Penentuan Prioritas Cerdas: ")
    build_bullet(doc, "Mencatat audit trail penanganan transparan melalui 4 status (MASUK -> DIVERIFIKASI -> DIPROSES -> SELESAI).", "Transparansi Penanganan: ")
    build_bullet(doc, "Menyajikan ringkasan analitik statistik fasilitas untuk pengambil keputusan di tingkat kelurahan.", "Dashboard Manajemen: ")
    
    build_paragraph(doc, "Alur Kerja Aplikasi (End-to-End):", bold_prefix=None)
    build_bullet(doc, "Warga membuka portal web, mengisi form kerusakan, lokasi, urgensi, dampak, serta metrik spesifik.", "1. Input Laporan: ")
    build_bullet(doc, "Controller (LaporWargaServlet) memvalidasi input dan membuat objek konkret (RoadDamage, DrainageIssue, WasteIssue, StreetLightIssue) melalui Factory Pattern.", "2. Instansiasi Objek OOP: ")
    build_bullet(doc, "Model menghitung skor prioritas otomatis melalui implementasi interface Prioritizable.", "3. Kalkulasi Prioritas: ")
    build_bullet(doc, "IssueDAO menyimpan laporan ke database MySQL dan mengembalikan ID Tiket unik untuk pelacakan warga.", "4. Penyimpanan Terstruktur: ")
    build_bullet(doc, "Petugas Satgas login ke dashboard web, memeriksa laporan berprioritas tertinggi, memverifikasi, mengubah status ke DIPROSES, dan mencatat catatan lapangan ke ResolutionHistory.", "5. Tindakan Satgas: ")
    build_bullet(doc, "Saat perbaikan tuntas, status diubah ke SELESAI dan warga dapat melihat bukti penanganan secara real-time.", "6. Penyelesaian & Audit: ")

    # 2. Fitur Utama
    build_heading(doc, "2. Fitur Utama Sistem", level=1)
    t_feat = doc.add_table(rows=1, cols=3)
    format_table(
        t_feat,
        [1.8, 1.2, 3.5],
        ["Fitur Utama", "Aktor", "Fungsi & Deskripsi Teknis"],
        [
            ["Form Pelaporan Mandiri", "Warga", "Input laporan publik, lokasi RT/RW, foto/keterangan, kontak pelapor, dan parameter fisik spesifik per kategori."],
            ["Pelacakan Tiket (Live Tracking)", "Warga", "Mengecek status pengerjaan fasilitas dan membaca linimasa catatan tindak lanjut petugas di lapangan."],
            ["Antrean Prioritas Cerdas", "Petugas Satgas", "Tabel antrean interaktif terurut otomatis dari prioritas Tertinggi ke Terendah dengan badge status visual."],
            ["Verifikasi & Update Status", "Petugas Satgas", "Memperbarui status (MASUK -> DIVERIFIKASI -> DIPROSES -> SELESAI) disertai catatan teknis resolusi."],
            ["Riwayat Penanganan (Audit Trail)", "Semua Aktor", "Mencatat riwayat log perubahan: petugas yang memproses, tanggal/waktu perubahan, dan catatan penanganan."],
            ["Dashboard Statistik & Metrik", "Lurah / Admin", "Ringkasan total laporan masuk, rasio terselesaikan, rerata skor prioritas, dan distribusi kerusakan per RW."]
        ]
    )
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # 3. Memahami Class dengan Sederhana
    build_heading(doc, "3. Konsep Class dan Objek Pemrograman Berorientasi Objek (PBO)", level=1)
    build_paragraph(
        doc,
        "Dalam WargaSiaga, prinsip-prinsip utama OOP (Encapsulation, Inheritance, Polymorphism, dan Abstraction) "
        "diterapkan secara ketat pada domain model bisnis tanpa membebani lapisan antarmuka. Struktur class utama meliputi:"
    )
    build_bullet(doc, "Interface yang mendefinisikan kontrak method wajib calculatePriority(int waitingDays) dan getPriorityLevel() untuk seluruh entitas yang memerlukan pemeringkatan antrean penanganan.", "Interface Prioritizable: ")
    build_bullet(doc, "Abstract Class induk yang menyimpan seluruh atribut umum laporan (id, title, location, citizenName, citizenContact, urgency, impact, waitingDays, status, description, priorityScore, createdAt) dengan enkapsulasi penuh (private fields + public getters/setters). Class ini memiliki abstract method getCategory(), getSpecificMetricLabel(), getSpecificMetricValue(), dan setSpecificMetricValue(int).", "Abstract Class PublicIssue: ")
    build_bullet(doc, "Empat subclass konkret turunan PublicIssue yang meng-override method polimorfis calculatePriority() dengan menyertakan koefisien bobot metrik fisik unik masing-masing.", "4 Subclass Polimorfis: ")
    build_bullet(doc, "Entitas representasi pelapor warga masyarakat yang berelasi asosiasi dengan laporan yang diajukan.", "Class Citizen: ")
    build_bullet(doc, "Entitas petugas/satgas kelurahan yang memiliki kewenangan memvalidasi laporan dan mengeksekusi perubahan status penanganan.", "Class Officer: ")
    build_bullet(doc, "Entitas perekam histori perubahan status penanganan yang mencatat relasi antar-laporan, petugas yang bertanggung jawab, perubahan status, dan catatan lapangan.", "Class ResolutionHistory: ")

    # 4. Ringkasan Atribut dan Method
    build_heading(doc, "4. Ringkasan Atribut dan Method Lengkap", level=1)
    
    t_cls = doc.add_table(rows=1, cols=3)
    format_table(
        t_cls,
        [1.6, 2.2, 2.7],
        ["Nama Class / Interface", "Atribut (Encapsulated)", "Method Utama"],
        [
            ["<<interface>>\nPrioritizable", "- (konstanta bobot)", "+ calculatePriority(int waitingDays): double\n+ getPriorityLevel(): String"],
            ["<<abstract>>\nPublicIssue", "- id: Long\n- title, location: String\n- citizenName, citizenContact: String\n- urgency, impact: String\n- waitingDays: int\n- status: IssueStatus\n- priorityScore: double\n- createdAt: LocalDateTime", "+ calculatePriority(int): double\n+ getPriorityLevel(): String\n+ getCategory(): String {abstract}\n+ getSpecificMetricLabel(): String {abstract}\n+ getSpecificMetricValue(): int {abstract}\n+ setSpecificMetricValue(int): void {abstract}\n+ getters & setters lengkap"],
            ["RoadDamage\n(extends PublicIssue)", "- damageLevel: int (skala 1-5)", "+ RoadDamage(...)\n+ calculatePriority(int): double (override)\n+ getCategory(): String -> 'Jalan Rusak'\n+ getSpecificMetricLabel(): String\n+ getSpecificMetricValue(): int"],
            ["DrainageIssue\n(extends PublicIssue)", "- blockageLevel: int (skala 1-5)", "+ DrainageIssue(...)\n+ calculatePriority(int): double (override)\n+ getCategory(): String -> 'Saluran Tersumbat'\n+ getSpecificMetricLabel(): String\n+ getSpecificMetricValue(): int"],
            ["WasteIssue\n(extends PublicIssue)", "- accumulationLevel: int (skala 1-5)", "+ WasteIssue(...)\n+ calculatePriority(int): double (override)\n+ getCategory(): String -> 'Sampah Menumpuk'\n+ getSpecificMetricLabel(): String\n+ getSpecificMetricValue(): int"],
            ["StreetLightIssue\n(extends PublicIssue)", "- affectedLightCount: int (titik mati)", "+ StreetLightIssue(...)\n+ calculatePriority(int): double (override)\n+ getCategory(): String -> 'Lampu Jalan Mati'\n+ getSpecificMetricLabel(): String\n+ getSpecificMetricValue(): int"],
            ["Citizen", "- citizenId: Long\n- name, phone, address: String", "+ Citizen(...)\n+ getCitizenId(), getName(), getPhone()"],
            ["Officer", "- officerId: Long\n- username, passwordHash: String\n- fullName, role, phone: String", "+ Officer(...)\n+ verifyIssue(PublicIssue): void\n+ updateStatusWithNote(...): ResolutionHistory"],
            ["ResolutionHistory", "- historyId: Long\n- issueId, officerId: Long\n- officerName: String\n- oldStatus, newStatus: IssueStatus\n- note: String\n- changedAt: LocalDateTime", "+ ResolutionHistory(...)\n+ getHistorySummary(): String\n+ getBadgeClass(): String"],
            ["PriorityCalculator", "- urgencyWeight, impactWeight: double\n- waitingWeight, metricWeight: double", "+ calculateScore(PublicIssue, int): double\n+ determineLevel(double): String"],
            ["IssueDAO", "- connection: Connection", "+ getAllIssues(): List<PublicIssue>\n+ getIssueById(Long): PublicIssue\n+ addIssue(PublicIssue): boolean\n+ updateIssue(PublicIssue): boolean\n+ updateStatusWithHistory(...): boolean\n+ deleteIssue(Long): boolean\n+ getHistoryByIssueId(Long): List<ResolutionHistory>"],
            ["DBConnection", "- URL, USER, PASSWORD: String", "+ getConnection(): Connection\n+ initDatabase(): void (auto table & seed)"]
        ]
    )
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # 5. Hubungan Antarclass
    build_heading(doc, "5. Hubungan Antar-Class (OOP Relationships)", level=1)
    build_paragraph(doc, "Hubungan antar class dalam arsitektur WargaSiaga dirancang untuk memenuhi standar akademis PBO dosen penguji:")
    build_bullet(doc, "Class PublicIssue merealisasikan kontrak method antrean dari interface Prioritizable.", "Realization (Implementasi Interface): ")
    build_bullet(doc, "RoadDamage, DrainageIssue, WasteIssue, dan StreetLightIssue mewarisi seluruh atribut umum serta method dari abstract class PublicIssue.", "Generalization / Inheritance: ")
    build_bullet(doc, "Objek PublicIssue menyimpan data pelapor (Citizen) dan dihubungkan pada tabel relasional melalui citizen_id.", "Association (Asosiasi): ")
    build_bullet(doc, "Sebuah PublicIssue memiliki daftar riwayat tindakan (List<ResolutionHistory>). Catatan histori tidak dapat berdiri sendiri tanpa adanya laporan induk.", "Aggregation / Composition: ")
    build_bullet(doc, "Objek Officer berelasi langsung dengan ResolutionHistory saat melakukan verifikasi atau transisi status perbaikan fasilitas.", "Association Petugas ke Histori: ")
    build_bullet(doc, "Lapisan Servlet Controller dan IssueDAO bergantung pada Model Domain untuk membaca, mengolah skor, dan menyimpan data.", "Dependency (Ketergantungan): ")

    # 6. Alur Class dalam Aplikasi Web
    build_heading(doc, "6. Alur Objek dalam Siklus Web MVC", level=1)
    build_paragraph(
        doc,
        "Arsitektur mengikuti standar resmi Java Web Enterprise MVC (Model-View-Controller):\n"
        "1. View (JSP): Menyajikan antarmuka form bagi warga (lapor-warga.jsp) dan dashboard interaktif petugas (display-laporan.jsp).\n"
        "2. Controller (Java Servlet): Menerima HTTP request (POST/GET), mengekstrak parameter, menginstansiasi objek Model, dan mengarahkan ke DAO.\n"
        "3. Model (JavaBeans & Domain Logic): Mengenkapsulasi data laporan, menghitung nilai prioritas berbasis polimorfisme, dan memvalidasi integritas status.\n"
        "4. DAO (Data Access Object): Mengelola query JDBC ke database MySQL, mengimplementasikan Factory Pattern untuk memetakan kolom SQL menjadi objek turunan yang tepat."
    )

    # 7. Petunjuk Pengerjaan & Lingkungan Pengembangan
    build_heading(doc, "7. Lingkungan Pengembangan & Perkakas (Tools)", level=1)
    build_bullet(doc, "Java Development Kit (JDK) versi 17 LTS.", "Java Environment: ")
    build_bullet(doc, "Apache Tomcat versi 9.0.98 (Servlet API 4.0 / JSP 2.3).", "Application Server: ")
    build_bullet(doc, "MySQL Server versi 8.0 / MariaDB (Port 3306), database: wargasiaga_db.", "Database Server: ")
    build_bullet(doc, "JDBC Driver: mysql-connector-j-8.3.0.jar (ditempatkan di WEB-INF/lib).", "Database Driver: ")
    build_bullet(doc, "IDE: NetBeans 17+, Eclipse, IntelliJ IDEA, atau VS Code dengan ekstensi Java.", "IDE Rekomendasi: ")
    build_bullet(doc, "Frontend Framework: Bootstrap 5.3, FontAwesome 6.4, Chart.js untuk visualisasi grafik.", "UI / Styling: ")

    # 8. Urutan Prioritas Pengerjaan
    build_heading(doc, "8. Urutan Pengerjaan Bertahap (Sprint Roadmap)", level=1)
    build_bullet(doc, "Membuat database wargasiaga_db, tabel issues, resolution_history, officers, dan citizens. Menyusun kelas DBConnection.java.", "Tahap 1 - Skema Database & Koneksi: ")
    build_bullet(doc, "Membangun interface Prioritizable, abstract class PublicIssue, dan 4 subclass turunan dengan logika calculatePriority().", "Tahap 2 - Domain Model OOP: ")
    build_bullet(doc, "Menulis IssueDAO.java dengan operasi CRUD, Factory Pattern polimorfis, dan updateStatusWithHistory().", "Tahap 3 - Lapisan Data Access (DAO): ")
    build_bullet(doc, "Membuat Servlet (LaporWargaServlet, GetAllLaporanServlet, UpdateStatusServlet, LoginHandleServlet).", "Tahap 4 - Lapisan Controller: ")
    build_bullet(doc, "Menyusun tampilan JSP (lapor-warga.jsp, display-laporan.jsp, edit-laporan.jsp, login.jsp) dengan styling modern.", "Tahap 5 - Lapisan View (JSP): ")
    build_bullet(doc, "Pengujian alur pelaporan, verifikasi satgas, penanganan selesai, dan penyusunan proposal.", "Tahap 6 - Uji Coba & Dokumentasi: ")

    # 9. Catatan Penting untuk Presentasi
    build_heading(doc, "9. Catatan Penting untuk Presentasi di Hadapan Dosen", level=1)
    add_callout(
        doc,
        "Dosen penguji PBO biasanya memeriksa aspek-aspek berikut secara teliti:\n"
        "1. Apakah Abstract Class benar-benar memiliki abstract method yang wajib di-override? (Ya: getCategory, getSpecificMetricLabel, getSpecificMetricValue, setSpecificMetricValue).\n"
        "2. Apakah ada bukti Polymorphism runtime? (Ya: saat memanggil calculatePriority(), formula yang dieksekusi berbeda di setiap objek RoadDamage, DrainageIssue, WasteIssue, dan StreetLightIssue).\n"
        "3. Apakah enkapsulasi terjaga? (Ya: seluruh field bertipe private, diakses lewat getter/setter).\n"
        "4. Apakah relasi objek tercermin di database? (Ya: Single Table Inheritance pada tabel issues, relasi Foreign Key ke resolution_history dan officers).",
        title="POIN UTAMA PENILAIAN DOSEN PBO",
        border_color="0D9488",
        bg_color="F0FDFA"
    )

    # 10. Penyesuaian Spesifikasi Wajib Dosen
    build_heading(doc, "10. Penyesuaian Spesifikasi Tugas Besar Dosen", level=1)
    build_paragraph(
        doc,
        "Seluruh kriteria penilaian Tugas Besar PBO telah dipenuhi secara menyeluruh:\n"
        "- Minimal 1 Interface (Prioritizable)\n"
        "- Minimal 1 Abstract Class (PublicIssue)\n"
        "- Minimal 4 Subclass Turunan (RoadDamage, DrainageIssue, WasteIssue, StreetLightIssue)\n"
        "- Penerapan Enkapsulasi, Overriding, dan Overloading konstruktor\n"
        "- Penanganan Exception (SQLException, ClassNotFoundException, IllegalArgumentException)\n"
        "- Integrasi Basis Data Relasional MySQL via JDBC\n"
        "- Pemisahan arsitektur Model-View-Controller murni."
    )

    # 11. Arsitektur Sistem Java Web MVC
    build_heading(doc, "11. Arsitektur Sistem Java Web MVC", level=1)
    build_paragraph(
        doc,
        "Arsitektur web murni dipilih untuk menggantikan sistem berbasis desktop Swing karena memberikan keuntungan strategis:\n"
        "1. Aksesibilitas Nyata: Warga dapat mengakses form pelaporan secara langsung melalui peramban ponsel pintar tanpa instalasi file JAR.\n"
        "2. Sentralisasi Data: Seluruh pembaruan status oleh satgas langsung terdistribusi ke seluruh antarmuka secara real-time.\n"
        "3. Kerapian Kode: Konsep OOP tetap 100% utuh pada lapisan JavaBean dan Service tanpa tercampur dengan kode event listener GUI desktop yang rumit."
    )

    # 12. Rancangan Database MySQL
    build_heading(doc, "12. Rancangan Skema Database MySQL (wargasiaga_db)", level=1)
    t_db = doc.add_table(rows=1, cols=4)
    format_table(
        t_db,
        [1.5, 1.4, 1.2, 2.4],
        ["Nama Tabel", "Primary Key", "Foreign Key", "Deskripsi & Kolom Kunci"],
        [
            ["issues", "id (BIGINT AUTO_INCREMENT)", "citizen_id", "Single Table Inheritance: title, location, category, specific_metric_value, urgency, impact, waiting_days, status, priority_score, description, created_at"],
            ["resolution_history", "id (BIGINT AUTO_INCREMENT)", "issue_id, officer_id", "Tabel audit trail: issue_id, officer_id, officer_name, old_status, new_status, note, changed_at"],
            ["officers", "id (BIGINT AUTO_INCREMENT)", "-", "Tabel petugas: username, password_hash, full_name, role, phone, created_at"],
            ["citizens", "id (BIGINT AUTO_INCREMENT)", "-", "Tabel warga: nik, name, phone, address, created_at"]
        ]
    )
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # 13. Pembagian Tugas Anggota Kelompok (4 Orang)
    build_heading(doc, "13. Pembagian Tanggung Jawab Anggota Tim (4 Mahasiswa Berbasis PBO Murni)", level=1)
    build_paragraph(
        doc,
        "Untuk memenuhi kriteria penilaian Pemrograman Berorientasi Objek (PBO) secara merata dan adil, "
        "setiap anggota kelompok memegang tanggung jawab penuh pada seluruh lapisan teknologi (Full-Stack Vertikal): "
        "masing-masing mahasiswa mengembangkan kelas model Java OOP mandiri (inheritance, polymorphism, enkapsulasi), "
        "Java Servlet (controller), operasi DAO JDBC, rancangan tabel database MySQL, serta halaman antarmuka JSP:"
    )
    t_team = doc.add_table(rows=1, cols=4)
    format_table(
        t_team,
        [1.4, 1.3, 1.9, 1.9],
        ["Nama Mahasiswa & NIM", "Peran & Modul Fitur", "Tanggung Jawab Java OOP (Model & Algoritma)", "Tanggung Jawab Web & DB (Servlet, DAO, JSP, Database)"],
        [
            [
                "[Nama Anggota 1 - NIM 1]",
                "Ketua Tim & Lead Developer\n(Modul Kerusakan Jalan & Antrean Utama)",
                "• Prioritizable.java (Interface kontrak antrean)\n• PublicIssue.java (Abstract class induk, enkapsulasi field, getters/setters, dan 4 abstract methods)\n• RoadDamage.java (Subclass polimorfis kerusakan jalan, overriding calculatePriority() dengan bonus damageLevel 1-5)",
                "• GetAllLaporanServlet.java (Pengendali antrean prioritas satgas)\n• DeleteLaporanServlet.java (Hapus laporan)\n• IssueDAO.java (Method getAllIssues, deleteIssue, auto-sorting)\n• JSP: display-laporan.jsp, navbar.jsp, side-panel.jsp\n• DB: Kolom category='Jalan Rusak' pada tabel issues"
            ],
            [
                "[Nama Anggota 2 - NIM 2]",
                "Core Developer\n(Modul Drainase & Portal Pelaporan Warga)",
                "• DrainageIssue.java (Subclass polimorfis saluran air tersumbat, overriding calculatePriority() dengan bobot mitigasi banjir)\n• Citizen.java (Entitas warga masyarakat pelapor dengan enkapsulasi field kontak, NIK, alamat, dan validasi data)",
                "• LaporWargaServlet.java (Pengendali form pengaduan mandiri warga & generator tiket)\n• IssueDAO.java (Method addIssue dengan Factory Pattern instansiasi polimorfis)\n• DBConnection.java (Connection pool & auto-init DB)\n• JSP: lapor-warga.jsp (Form adaptif dynamic field)\n• DB: Tabel citizens & integrasi foreign key"
            ],
            [
                "[Nama Anggota 3 - NIM 3]",
                "Core Developer\n(Modul Sanitasi & Otentikasi Petugas Satgas)",
                "• WasteIssue.java (Subclass polimorfis sampah menumpuk, overriding calculatePriority() dengan koefisien sanitasi lingkungan)\n• Officer.java (Entitas petugas satgas kelurahan dengan method verifyIssue() dan otorisasi hak akses)",
                "• LoginHandleServlet.java & LogoutServlet.java (Autentikasi sesi satgas)\n• AddLaporanServlet.java (Input langsung petugas)\n• OfficerDAO.java (Verifikasi login & enkripsi)\n• JSP: login.jsp, admin.jsp (Profil akun satgas)\n• DB: Tabel officers & verifikasi sesi"
            ],
            [
                "[Nama Anggota 4 - NIM 4]",
                "Core Developer\n(Modul Lampu PJU & Linimasa Audit Trail 4 Status)",
                "• StreetLightIssue.java (Subclass polimorfis lampu PJU mati, overriding calculatePriority() dengan koefisien keamanan malam)\n• ResolutionHistory.java (Entitas rekaman histori status & audit trail)\n• PriorityCalculator.java (Kalkulator multi-kriteria)\n• IssueStatus.java (Enum 4 status lifecycle)",
                "• UpdateStatusServlet.java (Pengendali transisi MASUK->DIVERIFIKASI->DIPROSES->SELESAI)\n• EditLaporanServlet.java (Form penanganan)\n• IssueDAO.java (Method updateStatusWithHistory, getHistoryByIssueId)\n• JSP: edit-laporan.jsp, Live Tracking Timeline\n• DB: Tabel resolution_history (Foreign key & log)"
            ]
        ]
    )
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # 14. Petunjuk Implementasi & Deployment
    build_heading(doc, "14. Petunjuk Kompilasi dan Deployment di Apache Tomcat", level=1)
    build_paragraph(
        doc,
        "Untuk menjalankan sistem WargaSiaga pada lingkungan lokal:\n"
        "1. Pastikan MySQL berjalan di port 3306 dengan kredensial root tanpa password (atau sesuai konfigurasi DBConnection.java).\n"
        "2. Database wargasiaga_db dan tabel akan dibuat secara otomatis saat pertama kali aplikasi dijalankan melalui mekanisme DBConnection.initDatabase().\n"
        "3. Lakukan kompilasi seluruh source code Java ke direktori target/classes dengan classpath mengarah ke library Apache Tomcat (servlet-api.jar dan mysql-connector-j.jar).\n"
        "4. Salin file JSP dan aset web ke context root Tomcat.\n"
        "5. Jalankan Tomcat (catalina.bat run) dan buka http://localhost:8080/lapor-warga.jsp untuk portal warga atau http://localhost:8080/login.jsp untuk petugas."
    )

    # 15. Hal yang Perlu Diingat
    build_heading(doc, "15. Hal yang Perlu Diingat dan Checklist Pengujian", level=1)
    build_bullet(doc, "Akun default Petugas Satgas untuk demo pengujian: Username 'admin' dan Password 'admin123'.", "Akun Petugas: ")
    build_bullet(doc, "Status laporan selalu berawal dari 'MASUK', kemudian satgas mengubahnya ke 'DIVERIFIKASI', lalu 'DIPROSES', dan berakhir di 'SELESAI'.", "Siklus Status: ")
    build_bullet(doc, "Skor prioritas otomatis dihitung ulang jika hari tunggu (waiting days) bertambah.", "Pembaruan Skor: ")
    build_bullet(doc, "Setiap transisi status wajib disertai pengisian form catatan lapangan agar riwayat ResolutionHistory terisi.", "Integritas Data: ")

    try:
        doc.save(output_path)
        print(f"[OK] Draft document saved: {output_path}")
    except PermissionError:
        alt_path = os.path.splitext(output_path)[0] + "_Updated.docx"
        doc.save(alt_path)
        print(f"[NOTE] Draft locked in Word. Saved to alternate path: {alt_path}")
        return alt_path
    return output_path

# ==========================================
# 2. GENERATE PROPOSAL_WARGASIAGA.DOCX
# ==========================================
def generate_proposal_docx(output_path):
    doc = Document()
    
    # Margins 1 inch
    for s in doc.sections:
        s.top_margin = Inches(1.0)
        s.bottom_margin = Inches(1.0)
        s.left_margin = Inches(1.0)
        s.right_margin = Inches(1.0)

    # ------------------------------------------
    # 1. COVER
    # ------------------------------------------
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_inst = p_inst.add_run("PROPOSAL TUGAS BESAR\nPEMROGRAMAN BERORIENTASI OBJEK (PBO)")
    r_inst.bold = True
    r_inst.font.name = "Calibri"
    r_inst.font.size = Pt(13)
    r_inst.font.color.rgb = RGBColor(0x47, 0x55, 0x69)
    doc.add_paragraph().paragraph_format.space_after = Pt(20)

    p_proj = doc.add_paragraph()
    p_proj.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_proj = p_proj.add_run("WARGASIAGA\nSISTEM PRIORITAS PENANGANAN LAPORAN FASILITAS UMUM BERBASIS JAVA WEB MVC")
    r_proj.bold = True
    r_proj.font.name = "Calibri"
    r_proj.font.size = Pt(20)
    r_proj.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    p_tag = doc.add_paragraph()
    p_tag.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_tag = p_tag.add_run("\"Solusi Cerdas Pengurutan Prioritas Penanganan Kerusakan Fasilitas Publik Berbasis Algoritma Polimorfis dan Transparansi Penanganan Lingkungan Warga\"")
    r_tag.italic = True
    r_tag.font.name = "Calibri"
    r_tag.font.size = Pt(11)
    r_tag.font.color.rgb = RGBColor(0x25, 0x63, 0xEB)
    doc.add_paragraph().paragraph_format.space_after = Pt(36)

    # Table Anggota Tim di Cover
    p_tim_label = doc.add_paragraph()
    p_tim_label.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_tim_lbl = p_tim_label.add_run("Disusun Oleh Kelompok 4 Mahasiswa:")
    r_tim_lbl.bold = True
    r_tim_lbl.font.size = Pt(11)

    t_cov = doc.add_table(rows=1, cols=3)
    format_table(
        t_cov,
        [2.0, 1.8, 2.7],
        ["Nama Mahasiswa", "Nomor Induk Mahasiswa (NIM)", "Fokus Modul PBO & Full-Stack"],
        [
            ["[Nama Anggota 1 - NIM 1]", "[NIM Anggota 1]", "Ketua Tim (Modul Kerusakan Jalan & Antrean Utama)"],
            ["[Nama Anggota 2 - NIM 2]", "[NIM Anggota 2]", "Core Developer (Modul Drainase & Portal Warga)"],
            ["[Nama Anggota 3 - NIM 3]", "[NIM Anggota 3]", "Core Developer (Modul Sampah & Otentikasi Satgas)"],
            ["[Nama Anggota 4 - NIM 4]", "[NIM Anggota 4]", "Core Developer (Modul Lampu PJU & Linimasa 4 Status)"]
        ],
        align_cols={1: WD_ALIGN_PARAGRAPH.CENTER}
    )
    doc.add_paragraph().paragraph_format.space_after = Pt(36)

    p_foot = doc.add_paragraph()
    p_foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_foot = p_foot.add_run(
        "Dosen Pengampu: [Nama Dosen Pengampu, M.Kom.]\n"
        "Program Studi Teknik Informatika / Sistem Informasi\n"
        "[Fakultas Ilmu Komputer / Teknologi Informasi]\n"
        "[Universitas / Institut ...]\n"
        "Tahun Akademik 2026 / 2027"
    )
    r_foot.font.name = "Calibri"
    r_foot.font.size = Pt(10.5)
    r_foot.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

    doc.add_page_break()

    # ------------------------------------------
    # 2. LATAR BELAKANG
    # ------------------------------------------
    build_heading(doc, "1. Latar Belakang Masalah", level=1)
    build_paragraph(
        doc,
        "Fasilitas umum di lingkungan permukiman warga—seperti jalan lingkungan, drainase pembuangan air, sarana penampungan sampah, "
        "dan lampu penerangan jalan umum (PJU)—merupakan pilar vital penunjang keselamatan, kesehatan, dan mobilitas masyarakat sehari-hari. "
        "Namun, dalam realitas operasional di tingkat Rukun Tetangga (RT), Rukun Warga (RW), dan Kelurahan, pemeliharaan infrastruktur "
        "publik kerap menghadapi kendala klasik: keterbatasan anggaran perbaikan, rasio personel satuan tugas (satgas) penanganan yang terbatas, "
        "serta volume laporan kerusakan yang masuk secara acak dan sporadis."
    )
    build_paragraph(
        doc,
        "Berdasarkan hasil observasi data pengaduan lingkungan masyarakat, saluran pelaporan konvensional saat ini mayoritas masih "
        "mengandalkan pesan grup percakapan instan (seperti WhatsApp warga) atau pencatatan manual di buku register kantor kelurahan. "
        "Mekanisme konvensional ini memiliki tiga kelemahan fatal:\n"
        "1. Laporan Cepat Tertimbun (Information Overload): Pesan pengaduan warga mudah tenggelam oleh obrolan harian grup, mengakibatkan laporan kerusakan kritis tidak teridentifikasi tepat waktu.\n"
        "2. Penanganan Berdasarkan Subjektivitas ('Siapa yang Paling Keras Bersuara'): Petugas sering kali mendahulukan laporan yang dilaporkan berulang kali oleh tokoh lingkungan, bukan berdasarkan tingkat risiko keselamatan warga dan luasnya dampak bencana.\n"
        "3. Ketiadaan Transparansi Status (Blind Spot): Warga yang telah melapor tidak mengetahui apakah laporannya sudah disurvei, sedang menunggu pengadaan material, atau justru diabaikan, yang berujung pada penurunan kepercayaan publik terhadap pengurus lingkungan."
    )
    build_paragraph(
        doc,
        "Oleh karena itu, diperlukan suatu sistem informasi berbasis web yang tidak hanya mampu mencatat laporan pengaduan, "
        "melainkan memiliki mesin komputasi cerdas yang dapat mengkalkulasi dan menyortir urutan prioritas penanganan secara objektif, "
        "kuantitatif, dan transparan. Proyek Tugas Besar Pemrograman Berorientasi Objek (PBO) ini menghadirkan aplikasi WargaSiaga, "
        "yang memanfaatkan keunggulan paradigma OOP Java murni untuk memodelkan karakteristik fasilitas fisik secara mendalam."
    )

    # ------------------------------------------
    # 3. RUMUSAN MASALAH
    # ------------------------------------------
    build_heading(doc, "2. Rumusan Masalah", level=1)
    build_paragraph(doc, "Berdasarkan konteks latar belakang di atas, rumusan masalah dalam perancangan sistem WargaSiaga dirumuskan sebagai berikut:")
    build_bullet(doc, "Bagaimana merancang sistem pelaporan fasilitas umum berbasis web yang mudah diakses oleh warga tanpa memerlukan instalasi aplikasi yang rumit?", "1. ")
    build_bullet(doc, "Bagaimana memodelkan hierarki kelas berorientasi objek (Object-Oriented Programming) dengan menerapkan prinsip Enkapsulasi, Interface, Abstract Class, dan Polimorfisme pada domain kerusakan fasilitas publik?", "2. ")
    build_bullet(doc, "Bagaimana merumuskan algoritma kalkulasi skor prioritas otomatis yang mempertimbangkan tingkat urgensi bahaya, cakupan dampak wilayah, waktu tunggu laporan, serta metrik kerusakan fisik unik per kategori masalah?", "3. ")
    build_bullet(doc, "Bagaimana merancang arsitektur MVC (Model-View-Controller) Java Web menggunakan Servlet, JSP, dan JDBC MySQL untuk menyajikan transparansi audit trail penanganan secara real-time?", "4. ")

    # ------------------------------------------
    # 4. TUJUAN DAN MANFAAT
    # ------------------------------------------
    build_heading(doc, "3. Tujuan dan Manfaat", level=1)
    build_paragraph(doc, "Tujuan yang Ingin Dicapai (Terukur):", bold_prefix=None)
    build_bullet(doc, "Mengembangkan aplikasi web WargaSiaga berbasis arsitektur Java Web MVC (JSP, Servlet, JDBC MySQL).", "Tujuan Teknis: ")
    build_bullet(doc, "Mengimplementasikan konsep OOP lengkap: 1 Interface (Prioritizable), 1 Abstract Class (PublicIssue), dan 4 Concrete Subclasses (RoadDamage, DrainageIssue, WasteIssue, StreetLightIssue).", "Tujuan Akademis PBO: ")
    build_bullet(doc, "Menghasilkan mesin antrean kerja satgas berbasis skor prioritas terurut otomatis (Highest to Lowest Priority Queue).", "Tujuan Fungsional: ")
    build_bullet(doc, "Menyediakan sistem pelacakan status 4 tahap (MASUK -> DIVERIFIKASI -> DIPROSES -> SELESAI) lengkap dengan pencatatan riwayat penanganan (ResolutionHistory).", "Tujuan Transparansi: ")
    
    build_paragraph(doc, "Manfaat Pengembangan Sistem:", bold_prefix=None)
    build_bullet(doc, "Memberikan kemudahan dalam melaporkan keluhan fasilitas fisik kapan saja serta memantau progres penanganan secara transparan melalui ID Tiket pengaduan.", "Bagi Masyarakat / Warga: ")
    build_bullet(doc, "Memiliki pedoman antrean kerja terstruktur berdasarkan tingkat keparahan objektif, meminimalisasi kesalahan alokasi tim lapangan, dan mencatat rekam jejak kerja satgas yang akuntabel.", "Bagi Petugas & Satgas Kelurahan: ")
    build_bullet(doc, "Menjadi bukti konkret penerapan materi kuliah Pemrograman Berorientasi Objek pada studi kasus dunia nyata, mengasah kemampuan kerja tim 4 mahasiswa dalam arsitektur berstandar enterprise.", "Bagi Akademik & Tim Pengembang: ")

    # ------------------------------------------
    # 5. RUANG LINGKUP DAN BATASAN
    # ------------------------------------------
    build_heading(doc, "4. Ruang Lingkup dan Batasan Sistem", level=1)
    build_paragraph(
        doc,
        "Untuk menjaga fokus dan memastikan ketercapaian proyek sesuai dengan tenggat waktu Tugas Besar, "
        "ruang lingkup dan batasan sistem WargaSiaga ditentukan sebagai berikut:"
    )
    build_bullet(doc, "Sistem ditujukan untuk skala wilayah tingkat kelurahan atau lingkungan gabungan RT/RW permukiman.", "Skala Wilayah Operasional: ")
    build_bullet(doc, "Fokus penanganan dibatasi pada 4 jenis fasilitas publik utama: Jalan Rusak (RoadDamage), Saluran Air Tersumbat (DrainageIssue), Sampah Menumpuk (WasteIssue), dan Lampu Penerangan Jalan Umum Mati (StreetLightIssue).", "Kategori Masalah: ")
    build_bullet(doc, "Skor prioritas yang dihasilkan oleh sistem berfungsi sebagai Alat Bantu Pengambilan Keputusan (Decision Support Tool); kebijakan alokasi teknis akhir dan pengerahan tim lapangan tetap berada pada otoritas petugas/lurah.", "Peran Skor Otomatis: ")
    build_bullet(doc, "Warga dapat mengajukan laporan secara publik tanpa kewajiban registrasi akun (guest reporting dengan verifikasi kontak); akses pembaruan status dan dashboard audit dibatasi khusus bagi Petugas Satgas yang telah terautentikasi.", "Manajemen Hak Akses: ")
    build_bullet(doc, "Pengujian aplikasi dilakukan pada lingkungan server lokal (Apache Tomcat 9 dengan MySQL Database).", "Lingkungan Infrastruktur: ")

    # ------------------------------------------
    # 6. TINJAUAN SINGKAT / SOLUSI SEJENIS
    # ------------------------------------------
    build_heading(doc, "5. Tinjauan Singkat & Komparasi Solusi Sejenis", level=1)
    build_paragraph(
        doc,
        "Sebelum merancang WargaSiaga, tim melakukan analisis komparatif terhadap beberapa platform pengaduan "
        "publik yang telah beroperasi di Indonesia, seperti SP4N-LAPOR! (KemenPAN-RB), Qlue Smart City, dan CRM (Cepat Respon Masyarakat Pemprov DKI Jakarta)."
    )
    
    t_comp = doc.add_table(rows=1, cols=4)
    format_table(
        t_comp,
        [1.6, 1.6, 1.6, 1.7],
        ["Parameter Komparasi", "SP4N-LAPOR!", "Qlue Smart City", "WargaSiaga (Proyek Tubes)"],
        [
            ["Target Pengguna", "Nasional / Lintas Kementerian", "Kota Besar / Metropolitan", "Kelurahan / Lingkungan Komunitas RT/RW"],
            ["Metode Urutan Tindakan", "FIFO (First-In, First-Out) / Manual Disposisi", "Sistem Tiket Berbasis SLA", "Otomasi Skor Berbobot Polimorfis (Urgensi + Dampak + Hari Tunggu + Metrik Fisik)"],
            ["Transparansi Algoritma", "Tertutup (Black-box)", "Tertutup (Proprietary)", "Terbuka & Kuantitatif (Transparan bagi warga dan satgas)"],
            ["Kemudahan Akses Warga", "Formulir Birokrasi Panjang", "Wajib Unduh Aplikasi Mobile", "Web Responsif Ringan (Dapat diakses instan dari browser HP)"],
            ["Struktur Kode OOP", "Sistem Enterprise Kompleks", "Microservices Mobile", "Java Web MVC Murni (Edukatif & Standar Akademis PBO)"]
        ]
    )
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # ------------------------------------------
    # 7. DESKRIPSI SOLUSI
    # ------------------------------------------
    build_heading(doc, "6. Deskripsi Solusi: Sistem WargaSiaga", level=1)
    build_paragraph(
        doc,
        "WargaSiaga hadir sebagai platform terpadu yang memadukan keandalan komputasi Java dengan kemudahan akses web modern. "
        "Arsitektur solusi terdiri dari dua antarmuka utama yang terhubung dalam satu basis data sentral:\n"
        "1. Portal Warga (Citizen Self-Service Portal): Antarmuka bersih di mana warga dapat memilih jenis kerusakan fasilitas umum, mengunggah deskripsi kondisi, menentukan titik lokasi RT/RW, dan mengisi parameter fisik spesifik (misal: jumlah lampu mati atau tingkat kedalaman amblas jalan). Warga langsung mendapatkan ID Tiket pelaporan untuk melacak progres secara real-time.\n"
        "2. Dashboard Operasional Satgas (Officer Management Console): Antarmuka terproteksi login bagi tim satuan tugas kelurahan untuk meninjau antrean laporan yang telah disusun otomatis dari prioritas paling kritis. Petugas dapat memverifikasi kebenaran laporan di lapangan, memperbarui status menjadi 'DIPROSES', memasukkan estimasi penanganan, serta menutup laporan dengan status 'SELESAI'."
    )
    build_paragraph(
        doc,
        "Fitur Utama Sistem:\n"
        "- Auto Priority Sorting: Laporan otomatis terurut berdasarkan skor gabungan dinamis.\n"
        "- 4-State Lifecycle Tracking: Alur status jelas: MASUK -> DIVERIFIKASI -> DIPROSES -> SELESAI.\n"
        "- Resolution History Audit: Setiap intervensi satgas tercatat waktu, nama petugas, dan deskripsi catatannya.\n"
        "- Polimorfisme Parameter Masalah: Form beradaptasi secara dinamis sesuai kategori kerusakan yang dipilih."
    )

    # ------------------------------------------
    # 8. RANCANGAN SISTEM & CLASS DIAGRAM
    # ------------------------------------------
    build_heading(doc, "7. Rancangan Sistem & Arsitektur Perangkat Lunak", level=1)
    
    build_heading(doc, "7.1 Arsitektur Java Web MVC", level=2)
    build_paragraph(
        doc,
        "Sistem dibangun menggunakan pola arsitektur Model-View-Controller (MVC) murni berbasis Java Enterprise:\n"
        "- Model: Terdiri dari JavaBeans enkapsulasi (PublicIssue beserta subclass-nya, Citizen, Officer, ResolutionHistory) serta PriorityCalculator untuk komputasi bisnis.\n"
        "- View: Menggunakan JavaServer Pages (JSP) dengan taglib standar dan templating Bootstrap 5 yang bersih dan responsif.\n"
        "- Controller: Menggunakan Java Servlet (HttpServlet) yang mengendalikan routing, validasi HTTP request, session management, dan pemanggilan lapisan Data Access Object (IssueDAO).\n"
        "- Database: MySQL Relational Database dengan driver JDBC (mysql-connector-j)."
    )

    build_heading(doc, "7.2 Class Diagram & Konsep OOP", level=2)
    build_paragraph(
        doc,
        "Perancangan class diagram memenuhi seluruh kaidah Pemrograman Berorientasi Objek secara komprehensif:\n"
        "1. Interface Prioritizable: Mendeklarasikan method kontrak calculatePriority(int waitingDays) dan getPriorityLevel().\n"
        "2. Abstract Class PublicIssue: Mengimplementasikan Prioritizable, menyimpan field dasar (id, title, location, citizenName, citizenContact, urgency, impact, waitingDays, status, description, priorityScore, createdAt), menyediakan base priority score calculation, serta mendefinisikan 4 abstract methods.\n"
        "3. Concrete Subclasses: RoadDamage (+damageLevel), DrainageIssue (+blockageLevel), WasteIssue (+accumulationLevel), StreetLightIssue (+affectedLightCount). Masing-masing meng-override calculatePriority() dan getCategory().\n"
        "4. Asosiasi & Komposisi: PublicIssue memiliki relasi agregasi/komposisi dengan List<ResolutionHistory>, asosiasi dengan Citizen, dan dimanipulasi oleh Officer.\n"
        "5. Data Access Layer: IssueDAO menggunakan Factory Pattern di dalam resultSetToIssue() untuk menginstansiasi subclass polimorfis yang tepat berdasarkan kolom category di database."
    )
    
    add_callout(
        doc,
        "Hierarki Class OOP WargaSiaga:\n"
        "+-----------------------------------------------------------------------------+\n"
        "|                             <<interface>>                                   |\n"
        "|                             Prioritizable                                   |\n"
        "|  + calculatePriority(waitingDays: int): double                              |\n"
        "|  + getPriorityLevel(): String                                               |\n"
        "+-----------------------------------------------------------------------------+\n"
        "                                      ^\n"
        "                                      |\n"
        "+-----------------------------------------------------------------------------+\n"
        "|                              <<abstract>>                                   |\n"
        "|                              PublicIssue                                    |\n"
        "|  - id: Long                                                                 |\n"
        "|  - title, location, citizenName, citizenContact, urgency, impact: String    |\n"
        "|  - waitingDays: int                                                         |\n"
        "|  - status: IssueStatus {MASUK, DIVERIFIKASI, DIPROSES, SELESAI}             |\n"
        "|  - priorityScore: double                                                    |\n"
        "|  + calculatePriority(waitingDays: int): double (base score)                 |\n"
        "|  + getCategory(): String {abstract}                                         |\n"
        "|  + getSpecificMetricLabel(): String {abstract}                              |\n"
        "|  + getSpecificMetricValue(): int {abstract}                                 |\n"
        "|  + setSpecificMetricValue(val: int): void {abstract}                        |\n"
        "+-----------------------------------------------------------------------------+\n"
        "         |                    |                     |                   |\n"
        "         v                    v                     v                   v\n"
        "  +--------------+    +----------------+    +--------------+    +------------------+\n"
        "  |  RoadDamage  |    | DrainageIssue  |    |  WasteIssue  |    | StreetLightIssue |\n"
        "  | -damageLevel |    | -blockageLevel |    |-accumulation |    |-affectedLightCnt |\n"
        "  +--------------+    +----------------+    +--------------+    +------------------+",
        title="DIAGRAM HIERARKI CLASS OOP"
    )

    build_heading(doc, "7.3 Rumus Matematis Perhitungan Skor Prioritas", level=2)
    build_paragraph(
        doc,
        "Skor prioritas dihitung menggunakan kombinasi pembobotan linier multi-kriteria ditambah dengan nilai penyesuaian polimorfis per kategori kerusakan:"
    )
    build_paragraph(
        doc,
        "Skor Dasar (Base Score) dihitung pada PublicIssue:\n"
        "Base Score = (Bobot Urgensi * 0.40) + (Bobot Dampak * 0.35) + (Hari Tunggu * 0.15)\n\n"
        "Nilai Skala Urgensi:\n"
        "- Darurat = 100 poin (Kondisi kritis mengancam keselamatan nyawa langsung)\n"
        "- Tinggi = 75 poin (Kerusakan berat mengganggu mobilitas total)\n"
        "- Sedang = 50 poin (Gangguan kenyamanan, mobilitas melambat)\n"
        "- Rendah = 25 poin (Kerusakan minor estetika)\n\n"
        "Nilai Skala Dampak Wilayah:\n"
        "- Sangat Luas = 100 poin (Mencakup seluruh kelurahan / jalan arteri utama)\n"
        "- Luas = 75 poin (Mencakup satu lingkungan RW)\n"
        "- Sedang = 50 poin (Mencakup satu lingkungan RT)\n"
        "- Lokal = 25 poin (Tepat di depan 1-2 rumah warga)\n\n"
        "Bonus Polimorfis Metrik Fisik (Polymorphic Modifier):\n"
        "- RoadDamage: Tambahan poin = damageLevel (1-5) * 4 poin (Maks 20 poin)\n"
        "- DrainageIssue: Tambahan poin = blockageLevel (1-5) * 5 poin (Maks 25 poin - mitigasi banjir)\n"
        "- WasteIssue: Tambahan poin = accumulationLevel (1-5) * 3 poin (Maks 15 poin - sanitasi)\n"
        "- StreetLightIssue: Tambahan poin = affectedLightCount * 2 poin (Maks 20 poin - keamanan malam)\n\n"
        "Klasifikasi Tingkat Prioritas (Priority Level):\n"
        "- Skor >= 75.0  : TINGGI (Badge Merah - Target respons < 24 jam)\n"
        "- Skor 45.0 - 74.9: SEDANG (Badge Kuning - Target respons < 3 hari)\n"
        "- Skor < 45.0   : RENDAH (Badge Hijau - Target respons berkala)"
    )

    build_heading(doc, "7.4 Rancangan Basis Data MySQL (Single Table Inheritance)", level=2)
    build_paragraph(
        doc,
        "Untuk memetakan hierarki pewarisan class berorientasi objek ke basis data relasional secara efisien dan cepat, "
        "digunakan pola Single Table Inheritance pada tabel 'issues'. Hal ini menghindarkan overhead query JOIN multi-tabel "
        "yang berlebihan saat menampilkan antrean ribuan laporan."
    )
    
    t_erd = doc.add_table(rows=1, cols=4)
    format_table(
        t_erd,
        [1.5, 1.4, 1.3, 2.3],
        ["Kolom Database", "Tipe Data", "Atribut / Relasi", "Keterangan Pemetaan OOP"],
        [
            ["id", "BIGINT AUTO_INCREMENT", "PRIMARY KEY", "Identifier unik laporan fasilitas."],
            ["title", "VARCHAR(200)", "NOT NULL", "Judul ringkas pengaduan warga."],
            ["location", "VARCHAR(255)", "NOT NULL", "Alamat lokasi, nomor RT/RW."],
            ["citizen_name", "VARCHAR(150)", "NOT NULL", "Nama warga pelapor (objek Citizen)."],
            ["citizen_contact", "VARCHAR(50)", "NOT NULL", "Nomor telepon / WhatsApp pelapor."],
            ["category", "VARCHAR(50)", "NOT NULL", "Discriminator Column: 'Jalan Rusak', 'Saluran Tersumbat', 'Sampah Menumpuk', 'Lampu Jalan Mati'."],
            ["specific_metric_value", "INT", "DEFAULT 0", "Menyimpan nilai metrik unik subclass (damageLevel / blockageLevel / accumulationLevel / lightCount)."],
            ["urgency", "VARCHAR(20)", "NOT NULL", "Nilai skala urgensi ('Darurat', 'Tinggi', dll)."],
            ["impact", "VARCHAR(20)", "NOT NULL", "Nilai skala dampak ('Sangat Luas', 'Luas', dll)."],
            ["waiting_days", "INT", "DEFAULT 0", "Jumlah hari sejak laporan pertama kali diajukan."],
            ["status", "VARCHAR(30)", "DEFAULT 'MASUK'", "Enum IssueStatus (MASUK, DIVERIFIKASI, DIPROSES, SELESAI)."],
            ["priority_score", "DOUBLE", "DEFAULT 0.0", "Hasil kalkulasi method calculatePriority()."],
            ["description", "TEXT", "NULL", "Uraian kondisi lapangan dari warga."],
            ["created_at", "DATETIME", "DEFAULT CURRENT_TIMESTAMP", "Timestamp pencatatan di server."]
        ]
    )
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # ------------------------------------------
    # 9. MOCKUP UI
    # ------------------------------------------
    build_heading(doc, "8. Desain Antarmuka Pengguna (Mockup UI)", level=1)
    build_paragraph(
        doc,
        "Antarmuka pengguna WargaSiaga dirancang mengedepankan prinsip User Experience (UX) modern, "
        "kebersihan visual, serta responsivitas tinggi pada perangkat mobile maupun desktop:"
    )
    build_bullet(doc, "Formulir interaktif satu halaman (lapor-warga.jsp). Menyediakan pemilih kategori kerusakan visual, dropdown urgensi dan dampak disertai panduan keterangan, serta input kondisional dinamis yang otomatis menyesuaikan jenis parameter fisik sesuai kategori kerusakan yang dipilih warga.", "1. Halaman Lapor Warga: ")
    build_bullet(doc, "Halaman pencarian tiket pengaduan publik. Warga dapat memasukkan ID Laporan atau nomor ponsel untuk melihat status terkini secara real-time disertai linimasa (timeline) audit trail penanganan satgas kelurahan.", "2. Halaman Live Ticket Tracking: ")
    build_bullet(doc, "Pusat komando bagi tim satgas (display-laporan.jsp). Menampilkan kartu indikator utama (Total Laporan, Laporan Masuk, Sedang Diproses, Selesai), filter interaktif berdasarkan status dan kategori, serta tabel antrean laporan yang otomatis terurut dari skor prioritas tertinggi.", "3. Dashboard Operasional Satgas: ")
    build_bullet(doc, "Formulir modal dan halaman detail (edit-laporan.jsp) di mana petugas dapat melakukan verifikasi, mengubah status ke tahapan selanjutnya, serta wajib membubuhkan catatan lapangan yang tersimpan permanen pada ResolutionHistory.", "4. Form Verifikasi & Update Status: ")
    build_bullet(doc, "File prototipe mandiri (mockup.html) dengan simulasi interaktif JavaScript, memungkinkan pemangku kepentingan menguji coba seluruh alur kerja sistem tanpa memerlukan koneksi database.", "5. Mockup Interaktif Standalone: ")

    # ------------------------------------------
    # 10. METODE PENGEMBANGAN DAN TEKNOLOGI
    # ------------------------------------------
    build_heading(doc, "9. Metode Pengembangan dan Teknologi", level=1)
    build_paragraph(
        doc,
        "Pengembangan sistem WargaSiaga menggunakan pendekatan Agile / Iteratif yang dibagi ke dalam 4 iterasi sprint:\n"
        "- Sprint 1: Analisis kebutuhan domain, pemodelan class diagram OOP, dan perancangan skema relasional MySQL.\n"
        "- Sprint 2: Implementasi Core Domain Layer (PublicIssue, Subclass, Prioritizable, PriorityCalculator) dan Data Access Layer (DBConnection, IssueDAO).\n"
        "- Sprint 3: Implementasi Controller (Java Servlet), autentikasi session petugas, transisi status 4-state lifecycle, dan integrasi view JSP.\n"
        "- Sprint 4: Penyempurnaan antarmuka pengguna, pengujian end-to-end, simulasi beban antrean, dan dokumentasi laporan akhir."
    )
    
    t_tech = doc.add_table(rows=1, cols=3)
    format_table(
        t_tech,
        [2.0, 2.0, 2.5],
        ["Komponen Perangkat Lunak", "Teknologi / Library", "Alasan & Peran dalam Sistem"],
        [
            ["Bahasa Pemrograman", "Java 17 LTS", "Mendukung fitur modern OOP, strong typing, exception handling, dan stabilitas enterprise."],
            ["Web Container / Engine", "Apache Tomcat 9.0.98", "Mendukung spesifikasi Java Servlet 4.0 dan JavaServer Pages 2.3."],
            ["Basis Data Relasional", "MySQL Server 8.0", "Menyimpan data relasional warga, satgas, laporan, dan riwayat secara andal."],
            ["Database Driver", "MySQL Connector/J 8.3.0", "Konektor JDBC resmi berkinerja tinggi untuk komunikasi database Java."],
            ["Frontend & Styling", "Bootstrap 5.3 + FontAwesome 6", "Menyediakan antarmuka responsif mobile-first dan ikonografi intuitif."],
            ["Visualisasi Analitik", "Chart.js Library", "Menampilkan grafik distribusi kerusakan dan rasio penyelesaian laporan."]
        ]
    )
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # ------------------------------------------
    # 11. PEMBAGIAN TUGAS ANGGOTA
    # ------------------------------------------
    build_heading(doc, "10. Pembagian Tugas dan Tanggung Jawab Anggota Tim (Prinsip Keadilan PBO)", level=1)
    build_paragraph(
        doc,
        "Mengingat fokus utama penilaian mata kuliah ini adalah Pemrograman Berorientasi Objek (PBO), "
        "maka pembagian tugas dirancang dengan prinsip Keadilan PBO (Equitable OOP & Full-Stack Ownership): "
        "setiap mahasiswa TIDAK hanya memegang satu lapisan (seperti hanya membuat database atau hanya membuat JSP), "
        "melainkan setiap anak memegang paket lengkap (full-stack vertikal) yang mencakup: kelas model Java OOP mandiri "
        "(menerapkan inheritance, polymorphism, enkapsulasi), servlet controller, data access JDBC, pemetaan tabel MySQL, "
        "serta antarmuka JSP interaktif:"
    )
    
    t_tugas = doc.add_table(rows=1, cols=4)
    format_table(
        t_tugas,
        [1.4, 1.3, 1.9, 1.9],
        ["Nama Mahasiswa & NIM", "Peran & Fitur Unggulan", "Kelas Java OOP & Logika Algoritma", "Controller Servlet, DAO, DB & JSP"],
        [
            [
                "[Nama Anggota 1 - NIM 1]",
                "Ketua Tim & Lead Developer\n(Modul Kerusakan Jalan & Antrean Utama)",
                "• Prioritizable.java (Interface kontrak antrean)\n• PublicIssue.java (Abstract class induk dengan enkapsulasi penuh, getters/setters, dan 4 abstract methods)\n• RoadDamage.java (Concrete subclass polimorfis, overriding calculatePriority() dengan bonus damageLevel 1-5)",
                "• GetAllLaporanServlet.java (Pengendali antrean prioritas satgas)\n• DeleteLaporanServlet.java (Hapus laporan)\n• IssueDAO.java (Method getAllIssues, deleteIssue, auto-sorting)\n• JSP: display-laporan.jsp, navbar.jsp, side-panel.jsp\n• DB: Kolom category='Jalan Rusak' pada tabel issues"
            ],
            [
                "[Nama Anggota 2 - NIM 2]",
                "Core Developer\n(Modul Drainase & Portal Pelaporan Warga)",
                "• DrainageIssue.java (Concrete subclass polimorfis saluran mampet, overriding calculatePriority() berbobot mitigasi banjir)\n• Citizen.java (Entitas warga masyarakat pelapor dengan enkapsulasi field kontak, NIK, alamat, dan validasi data)",
                "• LaporWargaServlet.java (Pengendali form pengaduan mandiri warga & generator tiket unik)\n• IssueDAO.java (Method addIssue dengan Factory Pattern instansiasi polimorfis)\n• DBConnection.java (Connection pool & auto-init DB)\n• JSP: lapor-warga.jsp (Form adaptif dynamic field)\n• DB: Tabel citizens & integrasi foreign key"
            ],
            [
                "[Nama Anggota 3 - NIM 3]",
                "Core Developer\n(Modul Sanitasi & Otentikasi Petugas Satgas)",
                "• WasteIssue.java (Concrete subclass polimorfis sampah menumpuk, overriding calculatePriority() berbobot sanitasi)\n• Officer.java (Entitas petugas satgas kelurahan dengan method verifyIssue() dan otorisasi hak akses)",
                "• LoginHandleServlet.java & LogoutServlet.java (Autentikasi sesi petugas satgas)\n• AddLaporanServlet.java (Input langsung petugas)\n• OfficerDAO.java (Verifikasi login & enkripsi)\n• JSP: login.jsp, admin.jsp (Profil akun satgas)\n• DB: Tabel officers & verifikasi sesi"
            ],
            [
                "[Nama Anggota 4 - NIM 4]",
                "Core Developer\n(Modul Lampu PJU & Linimasa Audit Trail 4 Status)",
                "• StreetLightIssue.java (Concrete subclass polimorfis lampu PJU mati, overriding calculatePriority() berbobot keamanan malam)\n• ResolutionHistory.java (Entitas rekaman histori status & audit trail)\n• PriorityCalculator.java (Kalkulator multi-kriteria)\n• IssueStatus.java (Enum 4 status lifecycle)",
                "• UpdateStatusServlet.java (Pengendali transisi MASUK->DIVERIFIKASI->DIPROSES->SELESAI)\n• EditLaporanServlet.java (Form penanganan)\n• IssueDAO.java (Method updateStatusWithHistory, getHistoryByIssueId)\n• JSP: edit-laporan.jsp, Live Tracking Timeline\n• DB: Tabel resolution_history (Foreign key & log)"
            ]
        ]
    )
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # ------------------------------------------
    # 12. JADWAL KERJA (TIMELINE)
    # ------------------------------------------
    build_heading(doc, "11. Jadwal Rencana Kerja (Gantt Chart Sederhana)", level=1)
    build_paragraph(doc, "Rencana jadwal pelaksanaan proyek Tugas Besar WargaSiaga dirancang berlangsung selama 6 minggu:")
    
    t_sch = doc.add_table(rows=1, cols=7)
    format_table(
        t_sch,
        [2.3, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7],
        ["Aktivitas / Tahapan Kerja", "M-1", "M-2", "M-3", "M-4", "M-5", "M-6"],
        [
            ["Analisis Kebutuhan & Finalisasi Proposal", "[ V ]", "[   ]", "[   ]", "[   ]", "[   ]", "[   ]"],
            ["Desain Class OOP & Skema Database MySQL", "[   ]", "[ V ]", "[   ]", "[   ]", "[   ]", "[   ]"],
            ["Implementasi Core Domain OOP & DAO Layer", "[   ]", "[   ]", "[ V ]", "[   ]", "[   ]", "[   ]"],
            ["Implementasi Web Servlet & Lapisan View JSP", "[   ]", "[   ]", "[   ]", "[ V ]", "[   ]", "[   ]"],
            ["Integrasi Sistem, Audit Trail, & Testing", "[   ]", "[   ]", "[   ]", "[   ]", "[ V ]", "[   ]"],
            ["Penyusunan Laporan Akhir, Video Demo, & Ujian", "[   ]", "[   ]", "[   ]", "[   ]", "[   ]", "[ V ]"]
        ],
        align_cols={1: WD_ALIGN_PARAGRAPH.CENTER, 2: WD_ALIGN_PARAGRAPH.CENTER, 3: WD_ALIGN_PARAGRAPH.CENTER, 4: WD_ALIGN_PARAGRAPH.CENTER, 5: WD_ALIGN_PARAGRAPH.CENTER, 6: WD_ALIGN_PARAGRAPH.CENTER}
    )
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # ------------------------------------------
    # 13. RISIKO DAN ANTISIPASI
    # ------------------------------------------
    build_heading(doc, "12. Analisis Risiko dan Rencana Antisipasi", level=1)
    
    t_risk = doc.add_table(rows=1, cols=3)
    format_table(
        t_risk,
        [1.8, 2.2, 2.5],
        ["Kategori Risiko", "Potensi Masalah", "Strategi Antisipasi / Solusi"],
        [
            ["Teknis (Arsitektur)", "Kesulitan menghubungkan Java Servlet dengan server MySQL pada platform yang berbeda.", "Menyediakan skrip inisialisasi database otomatis (DBConnection.initDatabase) yang otomatis membuat tabel dan seeder saat aplikasi pertama kali diakses."],
            ["Algoritma & Domain", "Terjadi bias pembobotan di mana kategori tertentu selalu mendominasi antrean tertinggi.", "Melakukan normalisasi bobot pada PriorityCalculator serta mengikutsertakan variabel hari tunggu (waiting days) agar laporan lama tetap naik prioritasnya."],
            ["Kolaborasi Tim", "Konflik penggabungan kode (merge conflict) antara lapisan Controller, DAO, dan JSP.", "Penerapan pemisahan direktori package yang tegas (com.wargasiaga.model, dao, controller) sehingga masing-masing anggota bekerja pada file terisolasi."],
            ["Infrastruktur Server", "Tomcat mengalami port conflict (8080) dengan web server lain.", "Menyediakan instruksi konfigurasi port alternatif di server.xml atau deployment langsung melalui NetBeans/IDE."]
        ]
    )
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # ------------------------------------------
    # 14. HASIL YANG DIHARAPKAN
    # ------------------------------------------
    build_heading(doc, "13. Hasil yang Diharapkan (Deliverables)", level=1)
    build_paragraph(doc, "Luaran konkret yang dihasilkan dari proyek Tugas Besar WargaSiaga ini meliputi:")
    build_bullet(doc, "Source code lengkap aplikasi web Java MVC (Model JavaBeans, Servlet Controller, View JSP, dan JDBC DAO) yang bersih, modular, dan terdokumentasi rapi.", "1. Paket Aplikasi Siap Pakai: ")
    build_bullet(doc, "Skrip database MySQL (.sql) dan mekanisme auto-migration yang memuat skema Single Table Inheritance serta data sampel realistis.", "2. Basis Data Teruji: ")
    build_bullet(doc, "Berkas prototipe antarmuka mandiri (mockup.html) yang dapat dibuka secara offline di peramban web modern.", "3. Interactive Web Mockup: ")
    build_bullet(doc, "Dokumen proposal Word (.docx), draf panduan teknis (.docx), serta slide presentasi interaktif (.md) untuk ujian di hadapan dosen.", "4. Dokumentasi Komprehensif: ")
    build_bullet(doc, "Skenario live demonstration yang memperagakan proses pelaporan warga hingga verifikasi penyelesaian oleh satgas.", "5. Skenario Pengujian & Demo: ")

    # ------------------------------------------
    # 15. PENUTUP DAN DAFTAR PUSTAKA
    # ------------------------------------------
    build_heading(doc, "14. Penutup", level=1)
    build_paragraph(
        doc,
        "Proposal proyek Tugas Besar WargaSiaga ini diajukan sebagai wujud implementasi nyata konsep-konsep inti "
        "Pemrograman Berorientasi Objek (PBO) dalam memecahkan permasalahan krusial di sektor pelayanan fasilitas publik. "
        "Dengan arsitektur Java Web MVC yang kokoh, pemodelan class yang disiplin, algoritma prioritas polimorfis yang objektif, "
        "serta transparansi status 4-state lifecycle, WargaSiaga diharapkan tidak hanya memenuhi seluruh kriteria kelulusan "
        "mata kuliah PBO dengan nilai maksimal, melainkan juga dapat menjadi inspirasi aplikasi pelayanan publik komunitas "
        "yang berdaya guna bagi masyarakat luas."
    )

    build_heading(doc, "15. Daftar Pustaka", level=1)
    build_bullet(doc, "Deitel, P., & Deitel, H. (2018). Java: How to Program (Early Objects), 11th Edition. Pearson Education.", "")
    build_bullet(doc, "Bloch, J. (2018). Effective Java, 3rd Edition. Addison-Wesley Professional.", "")
    build_bullet(doc, "Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). Design Patterns: Elements of Reusable Object-Oriented Software. Addison-Wesley.", "")
    build_bullet(doc, "Fowler, M. (2002). Patterns of Enterprise Application Architecture. Addison-Wesley Professional.", "")
    build_bullet(doc, "Murach, J., & Steelman, A. (2014). Murach's Java Servlets and JSP, 3rd Edition. Mike Murach & Associates.", "")
    build_bullet(doc, "Kementerian PAN-RB. (2020). Laporan Pengelolaan Pengaduan Pelayanan Publik Nasional - SP4N-LAPOR!. Jakarta: KemenPAN-RB.", "")

    try:
        doc.save(output_path)
        print(f"[OK] Proposal document saved: {output_path}")
    except PermissionError:
        alt_path = os.path.splitext(output_path)[0] + "_Updated.docx"
        doc.save(alt_path)
        print(f"[NOTE] Original locked in Word. Saved to alternate path: {alt_path}")
        return alt_path
    return output_path

if __name__ == "__main__":
    downloads_dir = r"C:\Users\ACER\Downloads"
    docs_dir = r"C:\Users\ACER\siakad-pbo\java-web\docs"
    brain_dir = r"C:\Users\ACER\.gemini\antigravity-cli\brain\2169a961-7bdb-4a09-9b5d-4e70b9a86f72"
    
    draft_dl = os.path.join(downloads_dir, "Draft_WargaSiaga.docx")
    proposal_dl = os.path.join(downloads_dir, "Proposal_WargaSiaga.docx")
    
    actual_draft = generate_draft_docx(draft_dl)
    actual_proposal = generate_proposal_docx(proposal_dl)
    
    # Copy to project docs and brain
    for src in [actual_draft, actual_proposal]:
        if src and os.path.exists(src):
            fname = os.path.basename(src)
            # copy as standard name and actual name
            for target_name in list(set([fname, fname.replace("_Updated", "")])):
                dst_docs = os.path.join(docs_dir, target_name)
                dst_brain = os.path.join(brain_dir, target_name)
                try:
                    shutil.copy2(src, dst_docs)
                    shutil.copy2(src, dst_brain)
                    print(f"Synced {target_name} to {dst_docs} and {dst_brain}")
                except Exception as e:
                    print(f"Sync error for {target_name}: {e}")
    
    print("\nALL WORD DOCUMENTS GENERATED & SYNCED SUCCESSFULLY!")
