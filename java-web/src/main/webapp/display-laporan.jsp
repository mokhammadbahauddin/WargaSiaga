<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<%@ taglib uri="http://java.sun.com/jsp/jstl/core" prefix="c"%>
<%@ taglib uri="http://java.sun.com/jsp/jstl/functions" prefix="fn"%>
<%
    if (session == null || session.getAttribute("officer") == null) {
        response.sendRedirect("login.jsp");
        return;
    }
%>
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>${selectedStatus == 'SELESAI' ? 'Riwayat Laporan Selesai' : 'Antrean Penanganan Prioritas'} | WargaSiaga</title>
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
            --brand-teal-dark: #0a3540;
            --brand-orange: #e36414;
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

        /* Container & Headings */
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
            margin-bottom: 1.5rem;
        }

        /* Filters Bar (Sesuai Gambar 4) */
        .filters-bar {
            display: flex;
            gap: 0.75rem;
            flex-wrap: wrap;
            margin-bottom: 1.25rem;
        }
        .search-box-ws {
            position: relative;
            flex-grow: 1;
            min-width: 260px;
        }
        .search-box-ws input {
            width: 100%;
            border: 1.5px solid var(--border-color);
            border-radius: 8px;
            padding: 0.55rem 0.9rem 0.55rem 2.3rem;
            font-size: 0.92rem;
            color: var(--text-dark);
            background-color: #ffffff;
        }
        .search-box-ws input:focus {
            outline: none;
            border-color: var(--brand-teal);
            box-shadow: 0 0 0 3px rgba(15, 76, 92, 0.15);
        }
        .search-box-ws .search-icon {
            position: absolute;
            left: 0.75rem;
            top: 50%;
            transform: translateY(-50%);
            color: #64748b;
        }

        .filter-select-ws {
            border: 1.5px solid var(--border-color);
            border-radius: 8px;
            padding: 0.55rem 2rem 0.55rem 0.9rem;
            font-size: 0.92rem;
            color: var(--text-dark);
            background-color: #ffffff;
            cursor: pointer;
            min-width: 150px;
        }
        .filter-select-ws:focus {
            outline: none;
            border-color: var(--brand-teal);
        }

        /* Table (Sesuai Gambar 4) */
        .table-card {
            background: #ffffff;
            border: 1px solid var(--border-color);
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.03);
            margin-bottom: 0.85rem;
        }
        .table-mockup {
            margin-bottom: 0;
            width: 100%;
            border-collapse: collapse;
        }
        .table-mockup thead th {
            background-color: var(--brand-teal);
            color: #ffffff;
            font-weight: 700;
            font-size: 0.95rem;
            padding: 0.9rem 1rem;
            border: none;
            letter-spacing: 0.01em;
            vertical-align: middle;
        }
        .table-mockup tbody td {
            padding: 0.95rem 1rem;
            font-size: 0.95rem;
            color: #334155;
            border-top: 1px solid #f1f5f9;
            vertical-align: middle;
        }
        .table-mockup tbody tr {
            cursor: pointer;
            transition: background-color 0.15s ease;
        }
        .table-mockup tbody tr:hover {
            background-color: #f8fafc;
        }

        /* Pill Badges Prioritas (Sesuai Gambar 4) */
        .badge-prioritas-tinggi {
            background-color: #dc2626;
            color: #ffffff;
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 0.04em;
            padding: 0.35rem 0.85rem;
            border-radius: 9999px;
            display: inline-block;
        }
        .badge-prioritas-sedang {
            background-color: #d97706;
            color: #ffffff;
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 0.04em;
            padding: 0.35rem 0.85rem;
            border-radius: 9999px;
            display: inline-block;
        }
        .badge-prioritas-rendah {
            background-color: #2a9d8f;
            color: #ffffff;
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 0.04em;
            padding: 0.35rem 0.85rem;
            border-radius: 9999px;
            display: inline-block;
        }

        /* Badges Status (Sesuai Gambar 4) */
        .badge-status-masuk {
            background-color: #f1f5f9;
            color: #475569;
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 0.04em;
            padding: 0.35rem 0.85rem;
            border-radius: 6px;
            display: inline-block;
        }
        .badge-status-diverifikasi {
            background-color: #e0f2fe;
            color: #0369a1;
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 0.04em;
            padding: 0.35rem 0.85rem;
            border-radius: 6px;
            display: inline-block;
        }
        .badge-status-diproses {
            background-color: #e0f2fe;
            color: #0284c7;
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 0.04em;
            padding: 0.35rem 0.85rem;
            border-radius: 6px;
            display: inline-block;
        }
        .badge-status-selesai {
            background-color: #dcfce7;
            color: #15803d;
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 0.04em;
            padding: 0.35rem 0.85rem;
            border-radius: 6px;
            display: inline-block;
        }

        .table-subtext {
            color: var(--text-muted);
            font-size: 0.88rem;
            text-align: center;
            margin-top: 0.75rem;
            margin-bottom: 2rem;
        }
    </style>
</head>
<body>

    <!-- Mockup Navbar (Sesuai Gambar 4 & 5) -->
    <header class="ws-navbar">
        <div class="container-fluid px-md-4 d-flex justify-content-between align-items-center">
            <div class="d-flex align-items-center gap-4">
                <a href="Petugas" class="brand-title">WargaSiaga</a>
                <nav class="d-flex gap-2">
                    <a href="Petugas?page=dashboard" class="nav-link-custom">Dashboard</a>
                    <a href="Petugas" class="nav-link-custom${selectedStatus == 'SELESAI' ? '' : ' active'}">Antrean Prioritas</a>
                    <a href="Petugas?status=SELESAI" class="nav-link-custom${selectedStatus == 'SELESAI' ? ' active' : ''}">Riwayat</a>
                </nav>
            </div>
            <div class="d-flex align-items-center gap-3">
                <span class="nav-location d-none d-sm-inline">Kel. Sukamaju • RW 03</span>
                <div class="dropdown">
                    <button class="btn btn-sm btn-outline-light dropdown-toggle rounded-pill px-3 py-1.5" data-bs-toggle="dropdown">
                        <i class="bi bi-person-badge-fill me-1"></i> ${not empty sessionScope.officer ? sessionScope.officer.namaLengkap : 'Budi Santoso, S.STP'}
                    </button>
                    <ul class="dropdown-menu dropdown-menu-end shadow p-2" style="min-width: 270px;">
                        <li class="px-2 py-1">
                            <div class="fw-bold text-dark">${not empty sessionScope.officer ? sessionScope.officer.namaLengkap : 'Budi Santoso, S.STP'}</div>
                            <span class="badge bg-primary text-white mt-1">${not empty sessionScope.officer.rank ? sessionScope.officer.rank : 'Koordinator Lapangan'}</span>
                        </li>
                        <li><hr class="dropdown-divider my-1"></li>
                        <li class="px-2 py-1 small text-muted">
                            <div><i class="bi bi-card-heading text-primary me-1"></i> NIP: <strong>${not empty sessionScope.officer.nip ? sessionScope.officer.nip : '198501012010011001'}</strong></div>
                            <div><i class="bi bi-building text-primary me-1"></i> ${not empty sessionScope.officer.department ? sessionScope.officer.department : 'Seksi Trantibum & Sarpras'}</div>
                        </li>
                        <li><hr class="dropdown-divider my-1"></li>
                        <li><a class="dropdown-item text-danger rounded-2" href="Login?action=logout"><i class="bi bi-box-arrow-right me-2"></i>Logout Petugas</a></li>
                    </ul>
                </div>
            </div>
        </div>
    </header>

    <!-- Main Content Container -->
    <main class="container-fluid px-md-4 py-4">

        <!-- Feedback Alert Messages -->
        <c:if test="${param.suksesUpdate == '1'}">
            <div class="alert alert-success alert-dismissible fade show rounded-3 shadow-sm py-2 px-3 mb-3" role="alert">
                <i class="bi bi-check-circle-fill me-2 text-success"></i> Status penanganan laporan dan catatan lapangan berhasil diperbarui.
                <button type="button" class="btn-close py-2" data-bs-dismiss="alert"></button>
            </div>
        </c:if>
        <c:if test="${param.error == '1'}">
            <div class="alert alert-danger py-2 px-3 mb-3" role="alert">Status gagal diperbarui. Laporan tidak ditemukan.</div>
        </c:if>
        <c:if test="${param.suksesHapus == '1'}">
            <div class="alert alert-warning alert-dismissible fade show rounded-3 shadow-sm py-2 px-3 mb-3" role="alert">
                <i class="bi bi-trash-fill me-2 text-warning"></i> Laporan telah dihapus dari antrean.
                <button type="button" class="btn-close py-2" data-bs-dismiss="alert"></button>
            </div>
        </c:if>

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

        <!-- Title & Subtitle (Sesuai Gambar 4) -->
        <h1 class="page-heading">${selectedStatus == 'SELESAI' ? 'Riwayat Laporan Selesai' : 'Antrean Penanganan Prioritas'}</h1>
        <p class="page-subheading">${selectedStatus == 'SELESAI' ? 'Daftar laporan fasilitas umum yang telah selesai ditangani. Klik baris untuk melihat detail atau memperbarui status.' : 'Laporan otomatis terurut dari skor tertinggi. Skor adalah alat bantu; keputusan akhir di tangan petugas.'}</p>

        <!-- Filters Bar (Sesuai Gambar 4) -->
        <form action="Petugas" method="GET" class="filters-bar" id="filterForm">
            <div class="search-box-ws">
                <i class="bi bi-search search-icon"></i>
                <input type="text" name="q" value="${fn:escapeXml(keyword)}" placeholder="Cari judul / lokasi / ID tiket" onchange="document.getElementById('filterForm').submit()">
            </div>

            <select name="kategori" class="filter-select-ws" onchange="document.getElementById('filterForm').submit()">
                <option value="Semua" ${empty selectedKategori || selectedKategori == 'Semua' ? 'selected' : ''}>Kategori: Semua</option>
                <option value="Jalan Rusak" ${selectedKategori == 'Jalan Rusak' ? 'selected' : ''}>Jalan Rusak</option>
                <option value="Saluran Tersumbat" ${selectedKategori == 'Saluran Tersumbat' ? 'selected' : ''}>Saluran</option>
                <option value="Sampah Menumpuk" ${selectedKategori == 'Sampah Menumpuk' ? 'selected' : ''}>Sampah</option>
                <option value="Lampu Jalan Mati" ${selectedKategori == 'Lampu Jalan Mati' ? 'selected' : ''}>Lampu Jalan</option>
            </select>

            <select name="rtRw" class="filter-select-ws" onchange="document.getElementById('filterForm').submit()">
                <option value="Semua" ${empty selectedRtRw || selectedRtRw == 'Semua' ? 'selected' : ''}>RT/RW: Semua</option>
                <option value="RW 01" ${selectedRtRw == 'RW 01' ? 'selected' : ''}>RW 01</option>
                <option value="RW 02" ${selectedRtRw == 'RW 02' ? 'selected' : ''}>RW 02</option>
                <option value="RW 03" ${selectedRtRw == 'RW 03' ? 'selected' : ''}>RW 03</option>
            </select>

            <select name="status" class="filter-select-ws" onchange="document.getElementById('filterForm').submit()">
                <option value="Semua" ${empty selectedStatus || selectedStatus == 'Semua' ? 'selected' : ''}>Status: Semua</option>
                <option value="MASUK" ${selectedStatus == 'MASUK' ? 'selected' : ''}>MASUK</option>
                <option value="DIVERIFIKASI" ${selectedStatus == 'DIVERIFIKASI' ? 'selected' : ''}>DIVERIFIKASI</option>
                <option value="DIPROSES" ${selectedStatus == 'DIPROSES' ? 'selected' : ''}>DIPROSES</option>
                <option value="SELESAI" ${selectedStatus == 'SELESAI' ? 'selected' : ''}>SELESAI</option>
            </select>

            <c:if test="${not empty keyword || not empty selectedKategori || not empty selectedRtRw || not empty selectedStatus}">
                <a href="Petugas" class="btn btn-outline-secondary btn-sm d-flex align-items-center">
                    <i class="bi bi-x-circle me-1"></i> Reset
                </a>
            </c:if>
        </form>

        <!-- Tabel Antrean Prioritas (Sesuai Gambar 4) -->
        <div class="table-card">
            <div class="table-responsive">
                <table class="table table-mockup">
                    <thead>
                        <tr>
                            <th style="width: 50px; text-align: center;">#</th>
                            <th>Judul Laporan</th>
                            <th>Kategori</th>
                            <th>Lokasi</th>
                            <th>Tunggu</th>
                            <th>Skor</th>
                            <th>Prioritas</th>
                            <th>Status</th>
                        </tr>
                    </thead>
                    <tbody>
                        <c:forEach var="item" items="${laporanList}" varStatus="status">
                            <tr onclick="bukaDariBaris(this)"
                                data-id="${item.id}" data-judul="${fn:escapeXml(item.judul)}"
                                data-kategori="${fn:escapeXml(item.kategori)}" data-lokasi="${fn:escapeXml(item.lokasi)}"
                                data-pelapor="${fn:escapeXml(item.namaPelapor)}" data-kontak="${fn:escapeXml(item.kontakPelapor)}"
                                data-urgensi="${fn:escapeXml(item.urgensi)}" data-dampak="${fn:escapeXml(item.dampak)}"
                                data-tunggu="${item.waitingDays}" data-label="${fn:escapeXml(item.specificMetricLabel)}"
                                data-nilai="${item.specificMetricValue}" data-skor="${item.skorFormatted}"
                                data-level="${item.priorityLevel}" data-status="${item.status}"
                                data-deskripsi="${fn:escapeXml(item.deskripsi)}" data-catatan="${fn:escapeXml(item.catatanPetugas)}">
                                <td style="text-align: center; font-weight: 700; color: #0f4c5c;">${status.count}</td>
                                <td class="fw-semibold text-dark">${fn:escapeXml(item.judul)}</td>
                                <td>${item.kategori}</td>
                                <td>${fn:escapeXml(item.lokasi)}</td>
                                <td>${item.waitingDays} hr</td>
                                <td><strong class="fs-6">${item.skorFormatted}</strong></td>
                                <td>
                                    <c:choose>
                                        <c:when test="${item.priorityLevel == 'TINGGI'}">
                                            <span class="badge-prioritas-tinggi">TINGGI</span>
                                        </c:when>
                                        <c:when test="${item.priorityLevel == 'SEDANG'}">
                                            <span class="badge-prioritas-sedang">SEDANG</span>
                                        </c:when>
                                        <c:otherwise>
                                            <span class="badge-prioritas-rendah">RENDAH</span>
                                        </c:otherwise>
                                    </c:choose>
                                </td>
                                <td>
                                    <c:choose>
                                        <c:when test="${item.status == 'MASUK'}">
                                            <span class="badge-status-masuk">MASUK</span>
                                        </c:when>
                                        <c:when test="${item.status == 'DIVERIFIKASI'}">
                                            <span class="badge-status-diverifikasi">DIVERIFIKASI</span>
                                        </c:when>
                                        <c:when test="${item.status == 'DIPROSES'}">
                                            <span class="badge-status-diproses">DIPROSES</span>
                                        </c:when>
                                        <c:otherwise>
                                            <span class="badge-status-selesai">SELESAI</span>
                                        </c:otherwise>
                                    </c:choose>
                                </td>
                            </tr>
                        </c:forEach>
                        <c:if test="${empty laporanList}">
                            <tr>
                                <td colspan="8" class="text-center py-5 text-muted">
                                    <i class="bi bi-inbox fs-1 d-block mb-2"></i>
                                    Tidak ada laporan yang sesuai kriteria pencarian.
                                </td>
                            </tr>
                        </c:if>
                    </tbody>
                </table>
            </div>
        </div>

        <!-- Footer Text (Sesuai Gambar 4) -->
        <div class="table-subtext">
            Menampilkan ${fn:length(laporanList)} dari ${stats.total} laporan • Klik baris untuk verifikasi dan ubah status
        </div>

    </main>

    <!-- Modal Verifikasi & Ubah Status -->
    <div class="modal fade" id="verifyModal" tabindex="-1">
        <div class="modal-dialog modal-lg modal-dialog-centered">
            <div class="modal-content border-0 shadow-lg rounded-3">
                <div class="modal-header text-white" style="background-color: var(--brand-teal);">
                    <h5 class="modal-title fw-bold">
                        <i class="bi bi-shield-check me-2"></i> Verifikasi & Tindak Lanjut Laporan #<span id="mId"></span>
                    </h5>
                    <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal"></button>
                </div>
                <form action="Petugas" method="POST">
                    <input type="hidden" name="id" id="formId">
                    <div class="modal-body p-4">
                        <div class="row g-3 mb-3">
                            <div class="col-md-8">
                                <h4 class="fw-bold mb-1" id="mJudul" style="color: var(--brand-teal);"></h4>
                                <div class="text-muted small">
                                    <i class="bi bi-geo-alt-fill text-danger me-1"></i> <span id="mLokasi"></span>
                                </div>
                            </div>
                            <div class="col-md-4 text-md-end">
                                <div class="small text-muted mb-1">Skor Prioritas</div>
                                <div class="d-flex align-items-center justify-content-md-end gap-2">
                                    <span class="fs-4 fw-bold text-dark" id="mSkor"></span>
                                    <span id="mBadge"></span>
                                </div>
                            </div>
                        </div>

                        <div class="card p-3 mb-3 bg-light border-0 rounded-3">
                            <div class="row g-2 small">
                                <div class="col-6 col-md-3">
                                    <span class="text-muted d-block">Kategori</span>
                                    <strong id="mKategori"></strong>
                                </div>
                                <div class="col-6 col-md-3">
                                    <span class="text-muted d-block">Urgensi / Dampak</span>
                                    <strong id="mUrgensiDampak"></strong>
                                </div>
                                <div class="col-6 col-md-3">
                                    <span class="text-muted d-block">Lama Tunggu</span>
                                    <strong id="mTunggu"></strong>
                                </div>
                                <div class="col-6 col-md-3">
                                    <span class="text-muted d-block" id="mMetricLabel">Nilai Metrik</span>
                                    <strong id="mMetricVal" class="text-primary"></strong>
                                </div>
                            </div>
                        </div>

                        <div class="mb-3">
                            <!-- Rincian Rumus Skor Prioritas PBO (Bab 8.4) -->
                        <div class="p-2.5 rounded bg-info-subtle border border-info-subtle small mb-3">
                            <div class="fw-bold text-dark d-flex justify-content-between align-items-center">
                                <span><i class="bi bi-calculator me-1 text-primary"></i> Rincian Rumus Skor Prioritas (PBO Core):</span>
                                <span class="badge bg-primary text-white" id="mBreakdownTotal"></span>
                            </div>
                            <div class="text-muted mt-1 small" id="mBreakdownFormula"></div>
                        </div>

                        <label class="fw-bold small text-muted">Deskripsi Warga:</label>
                            <div class="p-2.5 rounded bg-white border small text-dark" id="mDeskripsi"></div>
                        </div>

                        <div class="mb-3">
                            <label class="fw-bold small text-muted">Pelapor:</label>
                            <span id="mPelapor" class="fw-semibold"></span> (<span id="mKontak" class="text-muted"></span>)
                        </div>

                        <hr class="my-3">

                        <div class="row g-3">
                            <div class="col-md-5">
                                <div class="small text-muted mb-2">
                                    <i class="bi bi-person-badge text-primary me-1"></i> Petugas Verifikator: <strong>${not empty sessionScope.officer ? sessionScope.officer.namaLengkap : 'Budi Santoso, S.STP'}</strong> [NIP: ${not empty sessionScope.officer.nip ? sessionScope.officer.nip : '198501012010011001'} &bull; ${not empty sessionScope.officer.rank ? sessionScope.officer.rank : 'Koordinator Lapangan'}]
                                </div>
                                <label for="mStatusSelect" class="form-label fw-bold">Update Status:</label>
                                <select name="status" id="mStatusSelect" class="form-select border-2">
                                    <option value="MASUK">MASUK (Baru)</option>
                                    <option value="DIVERIFIKASI">DIVERIFIKASI (Telah Dicek)</option>
                                    <option value="DIPROSES">DIPROSES (Sedang Ditangani)</option>
                                    <option value="SELESAI">SELESAI (Tuntas)</option>
                                </select>
                            </div>
                            <div class="col-md-7">
                                <label for="mCatatan" class="form-label fw-bold">Catatan Lapangan Petugas:</label>
                                <textarea name="catatanPetugas" id="mCatatan" class="form-control" rows="2" placeholder="Tulis progres tindakan atau hasil survei..."></textarea>
                            </div>
                        </div>
                    </div>
                    <div class="modal-footer bg-light">
                        <a href="#" id="mDeleteBtn" class="btn btn-outline-danger btn-sm me-auto" onclick="return confirm('Hapus laporan ini?')">
                            <i class="bi bi-trash"></i> Hapus
                        </a>
                        <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Tutup</button>
                        <button type="submit" class="btn text-white fw-bold px-4" style="background-color: var(--brand-orange);">
                            Simpan Perubahan
                        </button>
                    </div>
                </form>
            </div>
        </div>
    </div>

    <!-- Bootstrap JS Bundle -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>

    <script>
        function bukaDariBaris(tr) {
            const d = tr.dataset;
            openVerifyModal(d.id, d.judul, d.kategori, d.lokasi, d.pelapor, d.kontak, d.urgensi, d.dampak,
                d.tunggu, d.label, d.nilai, d.skor, d.level, d.status, d.deskripsi, d.catatan);
        }

        function openVerifyModal(id, judul, kategori, lokasi, pelapor, kontak, urgensi, dampak, tunggu, metricLabel, metricVal, skor, level, status, deskripsi, catatan) {
            document.getElementById('mId').innerText = id;
            document.getElementById('formId').value = id;
            document.getElementById('mJudul').innerText = judul;
            document.getElementById('mKategori').innerText = kategori;
            document.getElementById('mLokasi').innerText = lokasi;
            document.getElementById('mPelapor').innerText = pelapor;
            document.getElementById('mKontak').innerText = kontak;
            document.getElementById('mUrgensiDampak').innerText = urgensi + ' / ' + dampak;
            document.getElementById('mTunggu').innerText = tunggu + ' hari';
            document.getElementById('mMetricLabel').innerText = metricLabel;
            document.getElementById('mMetricVal').innerText = metricVal;
            document.getElementById('mSkor').innerText = skor;
            document.getElementById('mDeskripsi').innerText = deskripsi && deskripsi !== '-' ? deskripsi : 'Tidak ada catatan tambahan warga.';
            document.getElementById('mCatatan').value = catatan && catatan !== '-' ? catatan : '';
            document.getElementById('mStatusSelect').value = status;
            document.getElementById('mDeleteBtn').href = 'Petugas?action=delete&id=' + id;

            let badgeHtml = '';
            if (level === 'TINGGI') {
                badgeHtml = '<span class="badge-prioritas-tinggi">TINGGI</span>';
            } else if (level === 'SEDANG') {
                badgeHtml = '<span class="badge-prioritas-sedang">SEDANG</span>';
            } else {
                badgeHtml = '<span class="badge-prioritas-rendah">RENDAH</span>';
            }
            document.getElementById('mBadge').innerHTML = badgeHtml;

            // Hitung breakdown skor Bab 8.4 secara dinamis
            let uScore = 50;
            if (urgensi === 'Darurat') uScore = 100;
            else if (urgensi === 'Tinggi') uScore = 75;
            else if (urgensi === 'Sedang') uScore = 50;
            else if (urgensi === 'Rendah') uScore = 25;

            let dScore = 50;
            if (dampak === 'Sangat Luas') dScore = 100;
            else if (dampak === 'Luas') dScore = 75;
            else if (dampak === 'Sedang') dScore = 50;
            else if (dampak === 'Lokal') dScore = 25;

            let waitD = parseInt(tunggu) || 0;
            let wScore = Math.min(waitD / 14.0, 1.0) * 100;
            let baseScore = (uScore * 0.40) + (dScore * 0.35) + (wScore * 0.25);

            let bonus = 0;
            let val = parseInt(metricVal) || 0;
            if (kategori.indexOf('Jalan') !== -1) bonus = Math.min(val * 2, 10);
            else if (kategori.indexOf('Saluran') !== -1) bonus = Math.min(val * 3, 15);
            else if (kategori.indexOf('Sampah') !== -1) bonus = Math.min(val * 2, 10);
            else if (kategori.indexOf('Lampu') !== -1) bonus = Math.min(val * 2, 10);

            let totalCalc = Math.min(100, baseScore + bonus).toFixed(1);

            document.getElementById('mBreakdownTotal').innerText = 'Skor: ' + totalCalc + ' (' + level + ')';
            document.getElementById('mBreakdownFormula').innerHTML = 
                '&bull; <strong>Skor Dasar (' + baseScore.toFixed(1) + ' pts):</strong> [Urgensi: ' + uScore + ' &times; 40%] + [Dampak: ' + dScore + ' &times; 35%] + [Tunggu ' + waitD + ' hr: ' + wScore.toFixed(1) + ' &times; 25%]<br>' +
                '&bull; <strong>Bonus Kategori (' + kategori + '):</strong> +' + bonus + ' pts (Metrik: ' + metricLabel + ' skala ' + val + ')';

            const modal = new bootstrap.Modal(document.getElementById('verifyModal'));
            modal.show();
        }
    </script>
</body>
</html>