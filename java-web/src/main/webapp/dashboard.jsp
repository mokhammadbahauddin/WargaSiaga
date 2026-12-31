<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<%@ taglib uri="http://java.sun.com/jsp/jstl/core" prefix="c"%>
<%
    if (session == null || session.getAttribute("officer") == null) {
        response.sendRedirect("login.jsp");
        return;
    }
    // Jika diakses langsung tanpa lewat servlet, ambil statistik dari DAO
    if (request.getAttribute("stats") == null) {
        com.wargasiaga.dao.IssueDAO dao = new com.wargasiaga.dao.IssueDAOImpl();
        request.setAttribute("stats", dao.getDashboardStats());
    }
%>
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Dashboard Statistik Kelurahan | WargaSiaga</title>
    <!-- Google Font: Plus Jakarta Sans -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <!-- Bootstrap 5.3 CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <!-- Bootstrap Icons -->
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">
    
    <style>
        :root {
            --brand-teal: #0f4c5c;
            --brand-yellow: #e5a900;
            --brand-orange: #e36414;
            --brand-green: #2a9d8f;
            --brand-red: #dc2626;
            --brand-light: #f8fafc;
            --text-dark: #1e293b;
            --text-muted: #64748b;
            --border-color: #cbd5e1;
        }

        body {
            font-family: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
            background-color: var(--brand-light);
            color: var(--text-dark);
            margin: 0;
            padding: 0;
            min-height: 100vh;
        }

        /* Mockup Navbar */
        .ws-navbar {
            background-color: var(--brand-teal);
            padding: 0.9rem 1.5rem;
            color: #ffffff;
            box-shadow: 0 2px 8px rgba(15, 76, 92, 0.15);
        }
        .ws-navbar .brand-title {
            font-size: 1.45rem;
            font-weight: 800;
            letter-spacing: -0.02em;
            color: #ffffff;
            text-decoration: none;
        }
        .ws-navbar .nav-link-custom {
            color: rgba(255, 255, 255, 0.85);
            font-weight: 600;
            font-size: 0.95rem;
            text-decoration: none;
            padding: 0.4rem 0.75rem;
            border-radius: 6px;
            transition: all 0.2s;
        }
        .ws-navbar .nav-link-custom:hover, .ws-navbar .nav-link-custom.active {
            color: #ffffff;
            background-color: rgba(255, 255, 255, 0.12);
        }
        .ws-navbar .nav-location {
            color: rgba(255, 255, 255, 0.9);
            font-size: 0.95rem;
            font-weight: 500;
        }

        /* Headings (Sesuai Gambar 5) */
        .page-heading {
            color: var(--brand-teal);
            font-weight: 800;
            font-size: 1.85rem;
            letter-spacing: -0.02em;
            margin-bottom: 0.35rem;
        }
        .page-subheading {
            color: var(--text-muted);
            font-size: 1rem;
            margin-bottom: 1.75rem;
        }

        /* Stat Cards Grid (Sesuai Gambar 5) */
        .stat-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 1.25rem;
            margin-bottom: 1.75rem;
        }
        @media (max-width: 992px) {
            .stat-grid {
                grid-template-columns: repeat(2, 1fr);
            }
        }
        @media (max-width: 576px) {
            .stat-grid {
                grid-template-columns: 1fr;
            }
        }

        .stat-card {
            border-radius: 12px;
            padding: 1.6rem 1.75rem;
            color: #ffffff;
            box-shadow: 0 4px 14px rgba(0, 0, 0, 0.05);
            transition: transform 0.2s ease;
        }
        .stat-card:hover {
            transform: translateY(-3px);
        }
        .stat-card-teal { background-color: var(--brand-teal); }
        .stat-card-yellow { background-color: var(--brand-yellow); }
        .stat-card-orange { background-color: var(--brand-orange); }
        .stat-card-green { background-color: var(--brand-green); }

        .stat-number {
            font-size: 3rem;
            font-weight: 800;
            line-height: 1;
            margin-bottom: 0.45rem;
            letter-spacing: -0.03em;
        }
        .stat-label {
            font-size: 1.05rem;
            font-weight: 600;
            opacity: 0.95;
        }

        /* Visual Chart Cards (Sesuai Gambar 5) */
        .chart-box {
            background: #ffffff;
            border: 1px solid var(--border-color);
            border-radius: 12px;
            padding: 1.75rem;
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.03);
            height: 100%;
        }
        .chart-heading {
            color: var(--brand-teal);
            font-weight: 800;
            font-size: 1.2rem;
            margin-bottom: 1.5rem;
        }

        /* Distribution Bars */
        .dist-item {
            margin-bottom: 1.25rem;
        }
        .dist-label {
            font-size: 0.95rem;
            font-weight: 600;
            color: var(--text-dark);
            margin-bottom: 0.35rem;
        }
        .dist-bar-track {
            background-color: #f1f5f9;
            height: 24px;
            border-radius: 6px;
            overflow: hidden;
            width: 100%;
        }
        .dist-bar-fill {
            height: 100%;
            border-radius: 6px;
            transition: width 0.8s cubic-bezier(0.4, 0, 0.2, 1);
        }

        /* Segmented Priority Bar (Sesuai Gambar 5) */
        .stacked-priority-bar {
            display: flex;
            height: 28px;
            border-radius: 6px;
            overflow: hidden;
            margin-bottom: 1.25rem;
            background-color: #f1f5f9;
        }
        .seg-red {
            background-color: var(--brand-red);
            height: 100%;
        }
        .seg-yellow {
            background-color: var(--brand-yellow);
            height: 100%;
        }
        .seg-green {
            background-color: var(--brand-green);
            height: 100%;
        }

        .priority-badges-row {
            display: flex;
            gap: 1.5rem;
            align-items: center;
            margin-bottom: 1.5rem;
        }
        .badge-pill-tinggi {
            background-color: var(--brand-red);
            color: #ffffff;
            font-weight: 800;
            font-size: 0.78rem;
            padding: 0.35rem 0.85rem;
            border-radius: 9999px;
            display: inline-block;
        }
        .badge-pill-sedang {
            background-color: var(--brand-yellow);
            color: #ffffff;
            font-weight: 800;
            font-size: 0.78rem;
            padding: 0.35rem 0.85rem;
            border-radius: 9999px;
            display: inline-block;
        }
        .badge-pill-rendah {
            background-color: var(--brand-green);
            color: #ffffff;
            font-weight: 800;
            font-size: 0.78rem;
            padding: 0.35rem 0.85rem;
            border-radius: 9999px;
            display: inline-block;
        }

        .summary-stats-list {
            list-style: none;
            padding: 0;
            margin: 0;
        }
        .summary-stats-list li {
            font-size: 1rem;
            color: var(--text-dark);
            margin-bottom: 0.65rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        .summary-stats-list li strong {
            color: #0f172a;
        }
    </style>
</head>
<body>

    <!-- Mockup Navbar (Sesuai Gambar 5) -->
    <header class="ws-navbar">
        <div class="container-fluid px-md-4 d-flex justify-content-between align-items-center">
            <div class="d-flex align-items-center gap-4">
                <a href="Petugas" class="brand-title">WargaSiaga</a>
                <nav class="d-flex gap-2">
                    <a href="Petugas?page=dashboard" class="nav-link-custom active">Dashboard</a>
                    <a href="Petugas" class="nav-link-custom">Antrean Prioritas</a>
                    <a href="Petugas?status=SELESAI" class="nav-link-custom">Riwayat</a>
                </nav>
            </div>
            <div class="d-flex align-items-center gap-3">
                <span class="nav-location d-none d-sm-inline">Kel. Sukamaju • RW 03</span>
                <a href="Petugas" class="btn btn-sm btn-outline-light rounded-pill px-3 py-1">
                    <i class="bi bi-list-task me-1"></i> Buka Antrean
                </a>
            </div>
        </div>
    </header>

    <!-- Main Container -->
    <main class="container-fluid px-md-4 py-4">

        <!-- Kartu Identitas Resmi Petugas Satgas (Bab 8.2 Class Diagram: Officer) -->
        <div class="card border-0 shadow-sm rounded-3 p-3 mb-4 text-white" style="background: linear-gradient(135deg, var(--brand-teal), #1a6b7d);">
            <div class="d-flex flex-wrap justify-content-between align-items-center gap-3">
                <div class="d-flex align-items-center gap-3">
                    <div class="rounded-circle bg-white text-teal p-2 d-flex align-items-center justify-content-center shadow-sm" style="width: 50px; height: 50px; color: var(--brand-teal);">
                        <i class="bi bi-person-badge-fill fs-3"></i>
                    </div>
                    <div>
                        <div class="small text-white-50 text-uppercase fw-semibold" style="letter-spacing: 0.05em;">Identitas Petugas Satgas Aktif (Officer)</div>
                        <h4 class="fw-bold mb-0 text-white">${not empty sessionScope.officer ? sessionScope.officer.namaLengkap : 'Budi Santoso, S.STP'}</h4>
                    </div>
                </div>
                <div class="d-flex flex-wrap align-items-center gap-2">
                    <span class="badge bg-white text-dark px-3 py-2 fs-6 shadow-sm">
                        <i class="bi bi-award-fill text-warning me-1"></i> Jabatan: <strong>${not empty sessionScope.officer.rank ? sessionScope.officer.rank : 'Koordinator Lapangan'}</strong>
                    </span>
                    <span class="badge bg-white text-dark px-3 py-2 fs-6 shadow-sm">
                        <i class="bi bi-card-heading text-primary me-1"></i> NIP: <strong>${not empty sessionScope.officer.nip ? sessionScope.officer.nip : '198501012010011001'}</strong>
                    </span>
                    <span class="badge bg-white text-dark px-3 py-2 fs-6 shadow-sm">
                        <i class="bi bi-building-fill text-info me-1"></i> ${not empty sessionScope.officer.department ? sessionScope.officer.department : 'Seksi Trantibum & Sarpras'}
                    </span>
                </div>
            </div>
        </div>

        <!-- Header (Sesuai Gambar 5) -->
        <h1 class="page-heading">Dashboard Statistik Kelurahan</h1>
        <p class="page-subheading">Ringkasan laporan fasilitas umum (real-time audit)</p>

        <!-- 4 Kartu Statistik (Sesuai Gambar 5) -->
        <div class="stat-grid">
            <!-- 1. Total Laporan (Dark Teal) -->
            <div class="stat-card stat-card-teal">
                <div class="stat-number">${stats.total}</div>
                <div class="stat-label">Total Laporan</div>
            </div>

            <!-- 2. Masuk (Yellow) -->
            <div class="stat-card stat-card-yellow">
                <div class="stat-number">${stats.masuk}</div>
                <div class="stat-label">Masuk &amp; Diverifikasi</div>
            </div>

            <!-- 3. Sedang Diproses (Orange) -->
            <div class="stat-card stat-card-orange">
                <div class="stat-number">${stats.diproses}</div>
                <div class="stat-label">Sedang Diproses</div>
            </div>

            <!-- 4. Selesai (Teal Green) -->
            <div class="stat-card stat-card-green">
                <div class="stat-number">${stats.selesai}</div>
                <div class="stat-label">Selesai</div>
            </div>
        </div>

        <!-- 2 Kartu Grafik & Distribusi (Sesuai Gambar 5) -->
        <div class="row g-4">
            
            <!-- Kartu Kiri: Distribusi Laporan per Kategori -->
            <div class="col-lg-6">
                <div class="chart-box">
                    <h2 class="chart-heading">Distribusi Laporan per Kategori</h2>

                    <div class="dist-item">
                        <div class="dist-label">Jalan Rusak (${stats.jalan})</div>
                        <div class="dist-bar-track">
                            <div class="dist-bar-fill" style="width: ${stats.pctJalan}%; background-color: var(--brand-teal);"></div>
                        </div>
                    </div>

                    <div class="dist-item">
                        <div class="dist-label">Saluran Tersumbat (${stats.saluran})</div>
                        <div class="dist-bar-track">
                            <div class="dist-bar-fill" style="width: ${stats.pctSaluran}%; background-color: var(--brand-green);"></div>
                        </div>
                    </div>

                    <div class="dist-item">
                        <div class="dist-label">Sampah Menumpuk (${stats.sampah})</div>
                        <div class="dist-bar-track">
                            <div class="dist-bar-fill" style="width: ${stats.pctSampah}%; background-color: var(--brand-orange);"></div>
                        </div>
                    </div>

                    <div class="dist-item mb-0">
                        <div class="dist-label">Lampu Jalan Mati (${stats.lampu})</div>
                        <div class="dist-bar-track">
                            <div class="dist-bar-fill" style="width: ${stats.pctLampu}%; background-color: var(--brand-yellow);"></div>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Kartu Kanan: Komposisi Tingkat Prioritas -->
            <div class="col-lg-6">
                <div class="chart-box">
                    <h2 class="chart-heading">Komposisi Tingkat Prioritas</h2>

                    <!-- Segmented Stacked Bar (Sesuai Gambar 5) -->
                    <div class="stacked-priority-bar">
                        <div class="seg-red" style="width: ${stats.pctTinggi}%;"></div>
                        <div class="seg-yellow" style="width: ${stats.pctSedang}%;"></div>
                        <div class="seg-green" style="width: ${stats.pctRendah}%;"></div>
                    </div>

                    <!-- Badges Row -->
                    <div class="priority-badges-row">
                        <div>
                            <span class="badge-pill-tinggi">TINGGI</span>
                            <span class="fw-bold ms-1 text-dark">${stats.pctTinggi}%</span>
                        </div>
                        <div>
                            <span class="badge-pill-sedang">SEDANG</span>
                            <span class="fw-bold ms-1 text-dark">${stats.pctSedang}%</span>
                        </div>
                        <div>
                            <span class="badge-pill-rendah">RENDAH</span>
                            <span class="fw-bold ms-1 text-dark">${stats.pctRendah}%</span>
                        </div>
                    </div>

                    <!-- Ringkasan Statistik -->
                    <ul class="summary-stats-list">
                        <li>
                            <span>Rasio terselesaikan:</span>
                            <strong>${stats.rasioSelesai}%</strong>
                        </li>
                        <li>
                            <span>Rerata skor prioritas:</span>
                            <strong>${stats.rerataSkor}</strong>
                        </li>
                        <li>
                            <span>Wilayah paling banyak laporan:</span>
                            <strong>${stats.topWilayah}</strong>
                        </li>
                    </ul>
                </div>
            </div>

        </div>

    </main>

    <footer class="py-4 text-center text-muted mt-4" style="font-size: 0.85rem; border-top: 1px solid var(--border-color); background: #ffffff;">
        <div class="container">
            <strong>WargaSiaga</strong> — Dashboard Monitoring Pengurus Lingkungan & Kelurahan • Tugas Besar PBO
        </div>
    </footer>

    <!-- Bootstrap JS Bundle -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>