package com.wargasiaga.controller;

import com.wargasiaga.dao.IssueDAO;
import com.wargasiaga.dao.IssueDAOImpl;
import com.wargasiaga.model.IssueStatus;
import com.wargasiaga.model.Officer;
import com.wargasiaga.model.PublicIssue;

import javax.servlet.ServletException;
import javax.servlet.annotation.WebServlet;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;
import java.io.IOException;
import java.util.List;
import java.util.Map;

/**
 * Servlet Pengendali Petugas: Dashboard Statistik, Antrean Prioritas, & Aksi Petugas.
 * Sesuai Bab 8.1 & Gambar 4, 5 Proposal WargaSiaga.
 * Dipegang bersama oleh Anggota 1 (Penyortiran Antrean & Hapus) dan Anggota 4 (Update Status & Catatan Lapangan).
 */
@WebServlet(name = "PetugasServlet", urlPatterns = {"/Petugas", "/petugas", "/Antrean", "/antrean", "/Dashboard", "/dashboard", "/GetAllLaporan", "/UpdateStatus", "/DeleteLaporan", "/EditLaporan"})
public class PetugasServlet extends HttpServlet {

    private IssueDAO issueDAO;

    @Override
    public void init() throws ServletException {
        this.issueDAO = new IssueDAOImpl();
    }

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        HttpSession session = request.getSession(false);
        if (session == null || session.getAttribute("officer") == null) {
            response.sendRedirect("login.jsp");
            return;
        }

        String uri = request.getRequestURI();
        String action = request.getParameter("action");
        String page = request.getParameter("page");

        // 1. Aksi Hapus Laporan (Tanggung jawab Anggota 1)
        if ("delete".equalsIgnoreCase(action) || uri.endsWith("DeleteLaporan")) {
            try {
                Long id = Long.parseLong(request.getParameter("id"));
                issueDAO.deleteIssue(id);
            } catch (Exception ignored) {}
            response.sendRedirect(request.getContextPath() + "/Petugas?suksesHapus=1");
            return;
        }

        // 2. Aksi Detail / Modal Edit Laporan (Tanggung jawab Anggota 4)
        if ("edit".equalsIgnoreCase(action) || uri.endsWith("EditLaporan")) {
            try {
                Long id = Long.parseLong(request.getParameter("id"));
                PublicIssue issue = issueDAO.getIssueById(id);
                if (issue != null) {
                    request.setAttribute("issue", issue);
                    request.setAttribute("l", issue);
                    request.getRequestDispatcher("edit-laporan.jsp").forward(request, response);
                    return;
                }
            } catch (Exception ignored) {}
        }

        // 3. Tampilan Dashboard Statistik Kelurahan (Gambar 5)
        if ("dashboard".equalsIgnoreCase(page) || uri.endsWith("/Dashboard") || uri.endsWith("/dashboard")) {
            Map<String, Object> stats = issueDAO.getDashboardStats();
            request.setAttribute("stats", stats);
            request.setAttribute("activeMenu", "dashboard");
            request.getRequestDispatcher("dashboard.jsp").forward(request, response);
            return;
        }

        // 4. Tampilan Antrean Penanganan Prioritas (Gambar 4)
        String keyword = request.getParameter("q");
        String kategori = request.getParameter("kategori");
        String rtRw = request.getParameter("rtRw");
        String status = request.getParameter("status");

        List<PublicIssue> laporanList;
        if ((keyword != null && !keyword.trim().isEmpty()) ||
            (kategori != null && !kategori.trim().isEmpty() && !"Semua".equalsIgnoreCase(kategori)) ||
            (rtRw != null && !rtRw.trim().isEmpty() && !"Semua".equalsIgnoreCase(rtRw)) ||
            (status != null && !status.trim().isEmpty() && !"Semua".equalsIgnoreCase(status))) {
            laporanList = issueDAO.getFilteredIssues(keyword, kategori, rtRw, status);
        } else {
            laporanList = issueDAO.getAllIssues();
        }

        Map<String, Object> stats = issueDAO.getDashboardStats();
        request.setAttribute("laporanList", laporanList);
        request.setAttribute("stats", stats);
        request.setAttribute("keyword", keyword);
        request.setAttribute("selectedKategori", kategori);
        request.setAttribute("selectedRtRw", rtRw);
        request.setAttribute("selectedStatus", status);
        request.setAttribute("activeMenu", "antrean");

        request.getRequestDispatcher("display-laporan.jsp").forward(request, response);
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        request.setCharacterEncoding("UTF-8");
        HttpSession session = request.getSession(false);
        if (session == null || session.getAttribute("officer") == null) {
            response.sendRedirect(request.getContextPath() + "/login.jsp");
            return;
        }

        try {
            Long id = Long.parseLong(request.getParameter("id"));
            String statusStr = request.getParameter("status");
            String catatan = request.getParameter("catatanPetugas");
            if (catatan == null || catatan.trim().isEmpty()) catatan = request.getParameter("actionNote");
            if (catatan == null || catatan.trim().isEmpty()) catatan = request.getParameter("catatan");

            IssueStatus status = IssueStatus.fromString(statusStr);
            Officer petugas = (Officer) request.getSession().getAttribute("officer");
            if (status == IssueStatus.DIVERIFIKASI) {
                PublicIssue laporan = issueDAO.getIssueById(id);
                if (petugas.verifyIssue(laporan, catatan)) {
                    status = laporan.getStatus();
                    catatan = laporan.getCatatanPetugas();
                }
            }
            if (!issueDAO.updateStatusWithHistory(id, status, catatan, petugas.getNamaLengkap())) {
                response.sendRedirect(request.getContextPath() + "/Petugas?error=1");
                return;
            }

            response.sendRedirect(request.getContextPath() + "/Petugas?suksesUpdate=1");
        } catch (Exception e) {
            e.printStackTrace();
            response.sendRedirect(request.getContextPath() + "/Petugas?error=1");
        }
    }
}
