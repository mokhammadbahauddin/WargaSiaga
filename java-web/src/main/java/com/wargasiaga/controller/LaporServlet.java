package com.wargasiaga.controller;

import com.wargasiaga.dao.IssueDAO;
import com.wargasiaga.dao.IssueDAOImpl;
import com.wargasiaga.model.*;

import javax.servlet.ServletException;
import javax.servlet.annotation.WebServlet;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.net.URLEncoder;

/**
 * Servlet Pengendali Laporan Warga & Lacak Tiket.
 * Sesuai Bab 8.1 & Gambar 3 Proposal WargaSiaga.
 * Dipegang oleh Anggota 2.
 */
@WebServlet(name = "LaporServlet", urlPatterns = {"/Lapor", "/lapor", "/LaporWarga", "/lapor-warga", "/LacakTiket", "/lacak-tiket"})
public class LaporServlet extends HttpServlet {

    private IssueDAO issueDAO;

    @Override
    public void init() throws ServletException {
        this.issueDAO = new IssueDAOImpl();
    }

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String uri = request.getRequestURI();
        String ticketId = request.getParameter("ticketId");
        if (ticketId == null) ticketId = request.getParameter("searchId");

        if (ticketId != null && !ticketId.trim().isEmpty()) {
            request.setAttribute("queryId", ticketId);
            try {
                // Bersihkan prefix jika warga memasukkan format seperti "TKT-1" atau "#1"
                String cleanId = ticketId.replaceAll("[^0-9]", "");
                if (!cleanId.isEmpty()) {
                    Long id = Long.parseLong(cleanId);
                    PublicIssue found = issueDAO.getIssueById(id);
                    request.setAttribute("searchedIssue", found);
                }
            } catch (Exception ignored) {}
        }

        if (uri.endsWith("LacakTiket") || uri.endsWith("lacak-tiket") || request.getParameter("track") != null) {
            request.getRequestDispatcher("lacak-tiket.jsp").forward(request, response);
            return;
        }

        request.getRequestDispatcher("lapor-warga.jsp").forward(request, response);
    }

    private boolean kosong(String s) {
        return s == null || s.trim().isEmpty();
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        request.setCharacterEncoding("UTF-8");

        String judul = request.getParameter("judul");
        String lokasi = request.getParameter("lokasi");
        String kategori = request.getParameter("kategori");
        String namaPelapor = request.getParameter("namaPelapor");
        if (namaPelapor == null || namaPelapor.isEmpty()) namaPelapor = request.getParameter("pelapor");
        String nikPelapor = request.getParameter("nikPelapor");
        String kontakPelapor = request.getParameter("kontakPelapor");
        if (kontakPelapor == null || kontakPelapor.isEmpty()) kontakPelapor = request.getParameter("kontak");

        // Validasi di server: isian wajib terisi dan kategori harus salah satu dari empat pilihan
        if (kosong(judul) || kosong(lokasi) || kosong(kategori) || kosong(namaPelapor)
                || kosong(kontakPelapor) || kosong(request.getParameter("deskripsi"))
                || !java.util.List.of("Jalan Rusak", "Saluran Tersumbat", "Sampah Menumpuk", "Lampu Jalan Mati").contains(kategori)) {
            response.sendRedirect("lapor-warga.jsp?error=1");
            return;
        }

        // Instansiasi objek Citizen sesuai Class Diagram PBO (Anggota 2)
        Citizen citizen = new Citizen(null, namaPelapor, kontakPelapor, lokasi, lokasi);
        if (nikPelapor != null && !nikPelapor.trim().isEmpty()) {
            citizen.setNik(nikPelapor.trim());
        }
        String urgensi = request.getParameter("urgensi");
        String dampak = request.getParameter("dampak");
        String deskripsi = request.getParameter("deskripsi");
        String metricStr = request.getParameter("specificMetricValue");

        if (urgensi == null || urgensi.isEmpty()) urgensi = "Sedang";
        if (dampak == null || dampak.isEmpty()) dampak = "Sedang";
        // Validasi format: nomor WhatsApp, NIK (opsional), urgensi, dan dampak
        boolean nikDiisi = nikPelapor != null && !nikPelapor.trim().isEmpty();
        if (!kontakPelapor.trim().matches("[0-9+ -]{9,20}")
                || (nikDiisi && !nikPelapor.trim().matches("[0-9]{16}"))
                || !java.util.List.of("Darurat", "Tinggi", "Sedang", "Rendah").contains(urgensi)
                || !java.util.List.of("Sangat Luas", "Luas", "Sedang", "Lokal").contains(dampak)) {
            response.sendRedirect("lapor-warga.jsp?error=1");
            return;
        }

        int metricVal = 3;
        try {
            if (metricStr != null && !metricStr.trim().isEmpty()) {
                metricVal = Integer.parseInt(metricStr.trim());
            }
        } catch (NumberFormatException ignored) {}

        // Factory Pattern: Instansiasi subclass polimorfis sesuai kategori (Bab 8.2 & Gambar 1)
        PublicIssue issue;
        if (kategori != null && (kategori.startsWith("Jalan") || kategori.equalsIgnoreCase("ROAD"))) {
            RoadDamage rd = new RoadDamage();
            rd.setDamageLevel(metricVal);
            issue = rd;
        } else if (kategori != null && (kategori.contains("Saluran") || kategori.equalsIgnoreCase("DRAINAGE"))) {
            DrainageIssue di = new DrainageIssue();
            di.setBlockageLevel(metricVal);
            issue = di;
        } else if (kategori != null && (kategori.contains("Sampah") || kategori.equalsIgnoreCase("WASTE"))) {
            WasteIssue wi = new WasteIssue();
            wi.setAccumulationLevel(metricVal);
            issue = wi;
        } else if (kategori != null && (kategori.contains("Lampu") || kategori.equalsIgnoreCase("LIGHT"))) {
            StreetLightIssue sli = new StreetLightIssue();
            sli.setAffectedLightCount(metricVal);
            issue = sli;
        } else {
            RoadDamage rd = new RoadDamage();
            rd.setDamageLevel(metricVal);
            issue = rd;
        }

        issue.setJudul(judul);
        issue.setLokasi(lokasi);
        issue.setNamaPelapor(namaPelapor);
        String kontakDisplay = kontakPelapor + (nikPelapor != null && !nikPelapor.trim().isEmpty() ? " • NIK: " + nikPelapor.trim() : "");
        issue.setKontakPelapor(kontakDisplay);
        issue.setUrgensi(urgensi);
        issue.setDampak(dampak);
        issue.setWaitingDays(0);
        issue.setDeskripsi(deskripsi != null ? deskripsi : "-");
        issue.setStatus(IssueStatus.MASUK);
        issue.setCatatanPetugas("-");

        // Simpan ke database via DAO
        int result = issueDAO.addIssue(issue);

        if (result > 0) {
            String redirectUrl = "lapor-warga.jsp?sukses=1" +
                    "&id=" + issue.getId() +
                    "&judul=" + URLEncoder.encode(judul != null ? judul : "", "UTF-8") +
                    "&kategori=" + URLEncoder.encode(issue.getKategori(), "UTF-8") +
                    "&skor=" + issue.getSkorFormatted() +
                    "&level=" + issue.getPriorityLevel();
            response.sendRedirect(redirectUrl);
        } else {
            response.sendRedirect("lapor-warga.jsp?error=1");
        }
    }
}
