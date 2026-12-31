<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<%@ taglib uri="http://java.sun.com/jsp/jstl/core" prefix="c"%>
<%@ taglib uri="http://java.sun.com/jsp/jstl/functions" prefix="fn"%>
<%
    if (session == null || session.getAttribute("officer") == null) {
        response.sendRedirect("login.jsp");
        return;
    }
%>
<c:if test="${empty l && empty issue}">
    <c:redirect url="Petugas"/>
</c:if>
<c:set var="item" value="${not empty issue ? issue : l}"/>
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Tindak Lanjut Laporan #${item.id} | WargaSiaga</title>
    <!-- Google Font: Plus Jakarta Sans -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <!-- Bootstrap 5.3 CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">
    
    <style>
        :root {
            --brand-teal: #0f4c5c;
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
            min-height: 100vh;
        }

        .ws-navbar {
            background-color: var(--brand-teal);
            padding: 0.9rem 1.5rem;
            color: #ffffff;
            box-shadow: 0 2px 8px rgba(15, 76, 92, 0.15);
        }
        .ws-navbar .brand-title {
            font-size: 1.45rem;
            font-weight: 800;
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
        }
        .ws-navbar .nav-link-custom.active {
            color: #ffffff;
            background-color: rgba(255, 255, 255, 0.12);
        }

        .edit-card {
            background: #ffffff;
            border: 1px solid var(--border-color);
            border-radius: 12px;
            padding: 2.25rem;
            margin-top: 2rem;
            margin-bottom: 2.5rem;
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.04);
        }
        .badge-prioritas-tinggi { background-color: #dc2626; }
        .badge-prioritas-sedang { background-color: #d97706; }
        .badge-prioritas-rendah { background-color: #2a9d8f; }
    </style>
</head>
<body>

    <!-- Mockup Navbar -->
    <header class="ws-navbar">
        <div class="container d-flex justify-content-between align-items-center">
            <div class="d-flex align-items-center gap-4">
                <a href="Petugas" class="brand-title">WargaSiaga</a>
                <nav class="d-flex gap-2">
                    <a href="Petugas?page=dashboard" class="nav-link-custom">Dashboard</a>
                    <a href="Petugas" class="nav-link-custom active">Antrean Prioritas</a>
                    <a href="Petugas?status=SELESAI" class="nav-link-custom">Riwayat</a>
                </nav>
            </div>
            <div class="text-white-50 small">
                Kel. Sukamaju • RW 03
            </div>
        </div>
    </header>

    <main class="container">
        <div class="edit-card">
            <div class="d-flex justify-content-between align-items-center mb-4">
                <div>
                    <a href="Petugas" class="text-decoration-none fw-bold small" style="color: var(--brand-teal);">
                        <i class="bi bi-arrow-left me-1"></i> Kembali ke Antrean
                    </a>
                    <h2 class="fw-bold mt-2 mb-0" style="color: var(--brand-teal);">Verifikasi &amp; Tindak Lanjut Tiket #${item.id}</h2>
                </div>
                <div class="text-end">
                    <span class="badge ${item.priorityBadgeClass} fs-6 px-3 py-2">${item.priorityLevel}</span>
                    <div class="small text-muted mt-1">Skor: <strong>${item.skorFormatted}</strong></div>
                </div>
            </div>

            <div class="card p-3 mb-4 bg-light border-0 rounded-3">
                <h4 class="fw-bold text-dark mb-1">${fn:escapeXml(item.judul)}</h4>
                <div class="text-muted small mb-3">
                    <i class="bi bi-geo-alt-fill text-danger me-1"></i> ${fn:escapeXml(item.lokasi)}
                </div>
                <div class="row g-2 small">
                    <div class="col-sm-3"><span class="text-muted d-block">Kategori</span><strong>${item.kategori}</strong></div>
                    <div class="col-sm-3"><span class="text-muted d-block">Urgensi / Dampak</span><strong>${item.urgensi} / ${item.dampak}</strong></div>
                    <div class="col-sm-3"><span class="text-muted d-block">Lama Tunggu</span><strong>${item.waitingDays} hari</strong></div>
                    <div class="col-sm-3"><span class="text-muted d-block">${item.specificMetricLabel}</span><strong class="text-primary">${item.specificMetricValue}</strong></div>
                </div>
            </div>

            <div class="mb-4">
                <label class="fw-bold small text-muted">Deskripsi Warga:</label>
                <div class="p-3 bg-white border rounded small text-dark">${fn:escapeXml(item.deskripsi)}</div>
                <div class="small text-muted mt-1">Pelapor: <strong>${fn:escapeXml(item.namaPelapor)}</strong> (${fn:escapeXml(item.kontakPelapor)})</div>
            </div>

            <form action="Petugas" method="POST">
                <input type="hidden" name="id" value="${item.id}">
                
                <div class="row g-3 mb-4">
                    <div class="col-md-4">
                        <label for="status" class="form-label fw-bold">Update Status:</label>
                        <select name="status" id="status" class="form-select border-2">
                            <option value="MASUK" ${item.status == 'MASUK' ? 'selected' : ''}>MASUK (Baru)</option>
                            <option value="DIVERIFIKASI" ${item.status == 'DIVERIFIKASI' ? 'selected' : ''}>DIVERIFIKASI (Telah Dicek)</option>
                            <option value="DIPROSES" ${item.status == 'DIPROSES' ? 'selected' : ''}>DIPROSES (Sedang Ditangani)</option>
                            <option value="SELESAI" ${item.status == 'SELESAI' ? 'selected' : ''}>SELESAI (Tuntas)</option>
                        </select>
                    </div>

                    <div class="col-md-8">
                        <label for="catatanPetugas" class="form-label fw-bold">Catatan Lapangan Petugas:</label>
                        <textarea name="catatanPetugas" id="catatanPetugas" class="form-control" rows="3" placeholder="Tulis progres tindakan lapangan...">${fn:escapeXml(item.catatanPetugas != '-' ? item.catatanPetugas : '')}</textarea>
                    </div>
                </div>

                <div class="d-flex justify-content-between align-items-center pt-3 border-top">
                    <a href="Petugas?action=delete&id=${item.id}" class="btn btn-outline-danger btn-sm" onclick="return confirm('Hapus laporan ini?')">
                        <i class="bi bi-trash"></i> Hapus Laporan
                    </a>
                    <button type="submit" class="btn text-white fw-bold px-4 py-2" style="background-color: var(--brand-orange);">
                        Simpan Tindak Lanjut
                    </button>
                </div>
            </form>
        </div>
    </main>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
