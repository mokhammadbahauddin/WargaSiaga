<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<%@ taglib uri="http://java.sun.com/jsp/jstl/core" prefix="c"%>
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Login Petugas | WargaSiaga</title>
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
            display: flex;
            flex-direction: column;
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
        .ws-navbar .nav-link-custom:hover, .ws-navbar .nav-link-custom.active {
            color: #ffffff;
            background-color: rgba(255, 255, 255, 0.12);
        }

        .login-card {
            background: #ffffff;
            border: 1px solid var(--border-color);
            border-radius: 12px;
            padding: 2.5rem;
            max-width: 440px;
            width: 100%;
            margin: auto;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.06);
        }

        .btn-submit-ws {
            background-color: var(--brand-teal);
            color: #ffffff;
            font-weight: 700;
            font-size: 1rem;
            border: none;
            border-radius: 8px;
            padding: 0.75rem;
            width: 100%;
            transition: opacity 0.2s;
        }
        .btn-submit-ws:hover {
            opacity: 0.92;
            color: #ffffff;
        }
    </style>
</head>
<body>

    <!-- Mockup Navbar -->
    <header class="ws-navbar">
        <div class="container d-flex justify-content-between align-items-center">
            <div class="d-flex align-items-center gap-4">
                <a href="lapor-warga.jsp" class="brand-title">WargaSiaga</a>
                <nav class="d-flex gap-2">
                    <a href="lapor-warga.jsp" class="nav-link-custom">Lapor</a>
                    <a href="lacak-tiket.jsp" class="nav-link-custom">Lacak Tiket</a>
                    <a href="login.jsp" class="nav-link-custom active">Login Petugas</a>
                </nav>
            </div>
            <div class="text-white-50 small">
                Kel. Sukamaju • RW 03
            </div>
        </div>
    </header>

    <main class="container my-auto py-5">
        <div class="login-card">
            <div class="text-center mb-4">
                <div class="d-inline-flex align-items-center justify-content-center text-white rounded-circle mb-3" 
                     style="width: 56px; height: 56px; background-color: var(--brand-teal);">
                    <i class="bi bi-shield-lock-fill fs-3"></i>
                </div>
                <h3 class="fw-bold mb-1" style="color: var(--brand-teal);">Portal Petugas</h3>
                <p class="text-muted small mb-0">Masuk untuk mengelola antrean verifikasi laporan</p>
            </div>

            <c:if test="${param.error == '1'}">
                <div class="alert alert-danger py-2 small rounded-3 mb-3" role="alert">
                    <i class="bi bi-exclamation-circle-fill me-1"></i> Username atau password salah.
                </div>
            </c:if>

            <form action="Login" method="POST">
                <div class="mb-3">
                    <label for="username" class="form-label fw-bold small text-dark">Username</label>
                    <input type="text" class="form-control" id="username" name="username" required autofocus>
                </div>
                <div class="mb-4">
                    <label for="password" class="form-label fw-bold small text-dark">Password</label>
                    <input type="password" class="form-control" id="password" name="password" required>
                </div>
                <button type="submit" class="btn-submit-ws mb-3">
                    <i class="bi bi-box-arrow-in-right me-1"></i> Masuk Dashboard
                </button>
            </form>

        </div>
    </main>

    <footer class="py-3 text-center text-muted small border-top bg-white">
        WargaSiaga • Kelurahan Sukamaju &copy; 2026
    </footer>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
