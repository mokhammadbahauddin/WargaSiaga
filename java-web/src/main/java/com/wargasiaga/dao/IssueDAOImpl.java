package com.wargasiaga.dao;

import com.wargasiaga.model.*;
import com.wargasiaga.util.DBConnection;

import java.sql.*;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/**
 * Implementasi konkret Data Access Object (DAO) untuk entitas Laporan Fasilitas Umum.
 * Merealisasikan interface IssueDAO sesuai Bab 8.2 & Hubungan Realization pada Proposal WargaSiaga.
 * Menerapkan Factory Pattern untuk instansiasi objek turunan secara polimorfis.
 */
public class IssueDAOImpl implements IssueDAO {

    /** Hitung ulang lama tunggu dari tanggal lapor, lalu simpan skor terbarunya. */
    private void segarkanSkor() {
        String pilih = "SELECT *, TIMESTAMPDIFF(DAY, created_at, UTC_TIMESTAMP()) AS umur FROM issues";
        String ubah = "UPDATE issues SET waiting_days = ?, skor_prioritas = ? WHERE id = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(pilih);
             ResultSet rs = ps.executeQuery();
             PreparedStatement up = conn.prepareStatement(ubah)) {
            while (rs.next()) {
                PublicIssue issue = resultSetToIssue(rs);
                // Laporan SELESAI: lama tunggu dibekukan, skor tetap dihitung ulang sesuai rumus
                int hari = issue.getStatus() == IssueStatus.SELESAI
                        ? issue.getWaitingDays() : Math.max(0, rs.getInt("umur"));
                issue.setWaitingDays(hari);   // setter ini sekaligus menghitung ulang skor
                up.setInt(1, hari);
                up.setDouble(2, issue.getSkorPrioritas());
                up.setLong(3, issue.getId());
                up.addBatch();
            }
            up.executeBatch();
        } catch (SQLException e) {
            e.printStackTrace();
        }
    }

    /**
     * Mengambil seluruh laporan dari database terurut otomatis dari Skor Prioritas TERTINGGI.
     * (Tanggung jawab Anggota 1)
     */
    @Override
    public ArrayList<PublicIssue> getAllIssues() {
        segarkanSkor();
        ArrayList<PublicIssue> list = new ArrayList<>();
        String sql = "SELECT * FROM issues ORDER BY skor_prioritas DESC, id DESC";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql);
             ResultSet rs = ps.executeQuery()) {

            while (rs.next()) {
                list.add(resultSetToIssue(rs));
            }
        } catch (SQLException e) {
            e.printStackTrace();
        }
        return list;
    }

    /**
     * Mengambil laporan dengan filter pencarian judul/lokasi/ID, kategori, RT/RW, dan status.
     * Sesuai filter bar pada Mockup UI Gambar 4.
     */
    @Override
    public ArrayList<PublicIssue> getFilteredIssues(String keyword, String kategori, String rtRw, String status) {
        segarkanSkor();
        ArrayList<PublicIssue> list = new ArrayList<>();
        StringBuilder sql = new StringBuilder("SELECT * FROM issues WHERE 1=1 ");
        List<Object> params = new ArrayList<>();

        if (keyword != null && !keyword.trim().isEmpty()) {
            sql.append("AND (judul LIKE ? OR lokasi LIKE ? OR CAST(id AS CHAR) LIKE ?) ");
            String kw = "%" + keyword.trim() + "%";
            params.add(kw);
            params.add(kw);
            params.add(kw);
        }
        if (kategori != null && !kategori.trim().isEmpty() && !"Semua".equalsIgnoreCase(kategori)) {
            sql.append("AND kategori LIKE ? ");
            params.add("%" + kategori.trim() + "%");
        }
        if (rtRw != null && !rtRw.trim().isEmpty() && !"Semua".equalsIgnoreCase(rtRw)) {
            sql.append("AND lokasi LIKE ? ");
            params.add("%" + rtRw.trim() + "%");
        }
        if (status != null && !status.trim().isEmpty() && !"Semua".equalsIgnoreCase(status)) {
            sql.append("AND status = ? ");
            params.add(status.trim().toUpperCase());
        }

        sql.append("ORDER BY skor_prioritas DESC, id DESC");

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql.toString())) {

            for (int i = 0; i < params.size(); i++) {
                ps.setObject(i + 1, params.get(i));
            }

            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) {
                    list.add(resultSetToIssue(rs));
                }
            }
        } catch (SQLException e) {
            e.printStackTrace();
        }
        return list;
    }

    /**
     * Mengambil satu laporan berdasarkan ID.
     */
    @Override
    public PublicIssue getIssueById(Long id) {
        segarkanSkor();
        String sql = "SELECT * FROM issues WHERE id = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setLong(1, id);
            try (ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    PublicIssue issue = resultSetToIssue(rs);
                    issue.setResolutionHistories(getHistoryByIssueId(id));
                    return issue;
                }
            }
        } catch (SQLException e) {
            e.printStackTrace();
        }
        return null;
    }

    /**
     * Menambahkan laporan baru ke database.
     * Skor prioritas dihitung otomatis via method polimorfis calculatePriority().
     * (Tanggung jawab Anggota 2)
     */
    @Override
    public int addIssue(PublicIssue issue) {
        String sql = "INSERT INTO issues (judul, lokasi, kategori, nama_pelapor, kontak_pelapor, urgensi, dampak, waiting_days, specific_metric_value, deskripsi, skor_prioritas, status, catatan_petugas, created_at) " +
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql, Statement.RETURN_GENERATED_KEYS)) {

            double skor = issue.calculatePriority(issue.getWaitingDays());
            issue.setSkorPrioritas(skor);

            ps.setString(1, issue.getJudul());
            ps.setString(2, issue.getLokasi());
            ps.setString(3, issue.getKategori());
            ps.setString(4, issue.getNamaPelapor());
            ps.setString(5, issue.getKontakPelapor());
            ps.setString(6, issue.getUrgensi());
            ps.setString(7, issue.getDampak());
            ps.setInt(8, issue.getWaitingDays());
            ps.setInt(9, issue.getSpecificMetricValue());
            ps.setString(10, issue.getDeskripsi());
            ps.setDouble(11, issue.getSkorPrioritas());
            ps.setString(12, issue.getStatus() != null ? issue.getStatus().name() : "MASUK");
            ps.setString(13, issue.getCatatanPetugas() != null ? issue.getCatatanPetugas() : "-");
            ps.setTimestamp(14, Timestamp.valueOf(issue.getCreatedAt() != null ? issue.getCreatedAt() : LocalDateTime.now()));

            int rows = ps.executeUpdate();
            if (rows > 0) {
                try (ResultSet generatedKeys = ps.getGeneratedKeys()) {
                    if (generatedKeys.next()) {
                        int generatedId = generatedKeys.getInt(1);
                        issue.setId((long) generatedId);
                        return generatedId;
                    }
                }
            }
        } catch (SQLException e) {
            e.printStackTrace();
        }
        return -1;
    }

    /**
     * Memperbarui status penanganan laporan beserta catatan tindakan petugas.
     * (Tanggung jawab Anggota 3 & 4)
     */
    @Override
    public boolean updateStatus(Long id, IssueStatus status, String catatanPetugas) {
        String sql = "UPDATE issues SET status = ?, catatan_petugas = ? WHERE id = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setString(1, status.name());
            ps.setString(2, catatanPetugas != null ? catatanPetugas : "-");
            ps.setLong(3, id);

            return ps.executeUpdate() > 0;
        } catch (SQLException e) {
            e.printStackTrace();
        }
        return false;
    }

    @Override
    public boolean updateStatusWithHistory(Long id, IssueStatus statusBaru, String catatan, String namaPetugas) {
        PublicIssue issue = getIssueById(id);
        if (issue == null) return false;
        String isi = (catatan == null || catatan.trim().isEmpty()) ? "-" : catatan.trim();
        ResolutionHistory riwayat = new ResolutionHistory(id, namaPetugas, issue.getStatus(), statusBaru, isi);

        String ubah = "UPDATE issues SET status = ?, catatan_petugas = ? WHERE id = ?";
        String catat = "INSERT INTO resolution_history (issue_id, officer_name, status_lama, status_baru, catatan) VALUES (?, ?, ?, ?, ?)";
        try (Connection conn = DBConnection.getConnection()) {
            conn.setAutoCommit(false);
            try (PreparedStatement u = conn.prepareStatement(ubah);
                 PreparedStatement h = conn.prepareStatement(catat)) {
                u.setString(1, statusBaru.name());
                u.setString(2, isi);
                u.setLong(3, id);
                u.executeUpdate();

                h.setLong(1, riwayat.getIssueId());
                h.setString(2, riwayat.getOfficerName());
                h.setString(3, riwayat.getPreviousStatus().name());
                h.setString(4, riwayat.getNewStatus().name());
                h.setString(5, riwayat.getActionNote());
                h.executeUpdate();

                conn.commit();
                return true;
            } catch (SQLException e) {
                conn.rollback();
                throw e;
            }
        } catch (SQLException e) {
            e.printStackTrace();
        }
        return false;
    }

    @Override
    public List<ResolutionHistory> getHistoryByIssueId(Long issueId) {
        List<ResolutionHistory> list = new ArrayList<>();
        String sql = "SELECT * FROM resolution_history WHERE issue_id = ? ORDER BY waktu, id";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setLong(1, issueId);
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) {
                    list.add(new ResolutionHistory(rs.getLong("id"), issueId, rs.getString("officer_name"),
                            IssueStatus.fromString(rs.getString("status_lama")),
                            IssueStatus.fromString(rs.getString("status_baru")),
                            rs.getString("catatan"),
                            rs.getObject("waktu", LocalDateTime.class)));
                }
            }
        } catch (SQLException e) {
            e.printStackTrace();
        }
        return list;
    }

    /**
     * Menghapus laporan berdasarkan ID.
     */
    @Override
    public boolean deleteIssue(Long id) {
        String sql = "DELETE FROM issues WHERE id = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setLong(1, id);
            return ps.executeUpdate() > 0;
        } catch (SQLException e) {
            e.printStackTrace();
        }
        return false;
    }

    /**
     * Menghitung statistik lengkap untuk dashboard ringkasan eksekutif (Gambar 5 Mockup).
     */
    @Override
    public Map<String, Object> getDashboardStats() {
        segarkanSkor();
        Map<String, Object> stats = new HashMap<>();
        int total = 0, masuk = 0, diproses = 0, selesai = 0;
        int jalan = 0, saluran = 0, sampah = 0, lampu = 0;
        int tinggi = 0, sedang = 0, rendah = 0;
        double sumSkor = 0;
        Map<String, Integer> perRw = new HashMap<>();
        java.util.regex.Pattern polaRw = java.util.regex.Pattern.compile("RW\\s*0*(\\d+)", java.util.regex.Pattern.CASE_INSENSITIVE);

        String sql = "SELECT * FROM issues";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql);
             ResultSet rs = ps.executeQuery()) {

            while (rs.next()) {
                total++;
                String st = rs.getString("status");
                if ("MASUK".equalsIgnoreCase(st) || "DIVERIFIKASI".equalsIgnoreCase(st)) masuk++;
                else if ("DIPROSES".equalsIgnoreCase(st)) diproses++;
                else if ("SELESAI".equalsIgnoreCase(st)) selesai++;

                String kat = rs.getString("kategori");
                if (kat != null) {
                    if (kat.startsWith("Jalan")) jalan++;
                    else if (kat.contains("Saluran")) saluran++;
                    else if (kat.contains("Sampah")) sampah++;
                    else if (kat.contains("Lampu")) lampu++;
                }

                java.util.regex.Matcher m = polaRw.matcher(String.valueOf(rs.getString("lokasi")));
                if (m.find()) perRw.merge(String.format("RW %02d", Integer.parseInt(m.group(1))), 1, Integer::sum);

                double skor = rs.getDouble("skor_prioritas");
                sumSkor += skor;
                if (skor >= 70.0) tinggi++;
                else if (skor >= 40.0) sedang++;
                else rendah++;
            }
        } catch (SQLException e) {
            e.printStackTrace();
        }

        stats.put("total", total);
        stats.put("masuk", masuk);
        stats.put("diproses", diproses);
        stats.put("selesai", selesai);

        stats.put("jalan", jalan);
        stats.put("saluran", saluran);
        stats.put("sampah", sampah);
        stats.put("lampu", lampu);

        stats.put("tinggi", tinggi);
        stats.put("sedang", sedang);
        stats.put("rendah", rendah);

        double pctTinggi = total > 0 ? (tinggi * 100.0 / total) : 25.0;
        double pctSedang = total > 0 ? (sedang * 100.0 / total) : 45.0;
        double pctRendah = total > 0 ? (rendah * 100.0 / total) : 30.0;
        double rasioSelesai = total > 0 ? (selesai * 100.0 / total) : 36.0;
        double rerataSkor = total > 0 ? (sumSkor / total) : 58.3;

        stats.put("pctTinggi", Math.round(pctTinggi));
        stats.put("pctSedang", Math.round(pctSedang));
        stats.put("pctRendah", Math.round(pctRendah));
        stats.put("rasioSelesai", Math.round(rasioSelesai));
        stats.put("rerataSkor", String.format(java.util.Locale.US, "%.1f", rerataSkor));
        stats.put("topWilayah", perRw.entrySet().stream().max(Map.Entry.comparingByValue()).map(Map.Entry::getKey).orElse("-"));
        stats.put("pctJalan", total > 0 ? Math.round(jalan * 100.0 / total) : 0);
        stats.put("pctSaluran", total > 0 ? Math.round(saluran * 100.0 / total) : 0);
        stats.put("pctSampah", total > 0 ? Math.round(sampah * 100.0 / total) : 0);
        stats.put("pctLampu", total > 0 ? Math.round(lampu * 100.0 / total) : 0);

        return stats;
    }

    @Override
    public Map<String, Integer> getStatistics() {
        Map<String, Object> ds = getDashboardStats();
        Map<String, Integer> legacy = new HashMap<>();
        legacy.put("total", (Integer) ds.get("total"));
        legacy.put("masuk", (Integer) ds.get("masuk"));
        legacy.put("diproses", (Integer) ds.get("diproses"));
        legacy.put("selesai", (Integer) ds.get("selesai"));
        return legacy;
    }

    @Override
    public int getTotalCount() {
        Map<String, Object> stats = getDashboardStats();
        return (Integer) stats.getOrDefault("total", 0);
    }

    @Override
    public int getCountByStatus(IssueStatus status) {
        if (status == null) return 0;
        Map<String, Object> stats = getDashboardStats();
        switch (status) {
            case MASUK:
            case DIVERIFIKASI:
                return (Integer) stats.getOrDefault("masuk", 0);
            case DIPROSES:
                return (Integer) stats.getOrDefault("diproses", 0);
            case SELESAI:
                return (Integer) stats.getOrDefault("selesai", 0);
            default:
                return 0;
        }
    }

    /**
     * Factory Pattern untuk menginstansiasi subclass turunan polimorfis yang tepat
     * berdasarkan kolom 'kategori' di tabel MySQL.
     */
    private PublicIssue resultSetToIssue(ResultSet rs) throws SQLException {
        String kategori = rs.getString("kategori");
        PublicIssue issue;

        if (kategori != null && (kategori.startsWith("Jalan") || kategori.equalsIgnoreCase("ROAD"))) {
            issue = new RoadDamage();
        } else if (kategori != null && (kategori.contains("Saluran") || kategori.equalsIgnoreCase("DRAINAGE"))) {
            issue = new DrainageIssue();
        } else if (kategori != null && (kategori.contains("Sampah") || kategori.equalsIgnoreCase("WASTE"))) {
            issue = new WasteIssue();
        } else if (kategori != null && (kategori.contains("Lampu") || kategori.equalsIgnoreCase("LIGHT"))) {
            issue = new StreetLightIssue();
        } else {
            issue = new RoadDamage();
        }

        issue.setId(rs.getLong("id"));
        issue.setJudul(rs.getString("judul"));
        issue.setLokasi(rs.getString("lokasi"));
        issue.setNamaPelapor(rs.getString("nama_pelapor"));
        issue.setKontakPelapor(rs.getString("kontak_pelapor"));
        issue.setUrgensi(rs.getString("urgensi"));
        issue.setDampak(rs.getString("dampak"));
        issue.setWaitingDays(rs.getInt("waiting_days"));
        issue.setSpecificMetricValue(rs.getInt("specific_metric_value"));
        issue.setDeskripsi(rs.getString("deskripsi"));
        issue.setSkorPrioritas(rs.getDouble("skor_prioritas"));
        issue.setStatus(IssueStatus.fromString(rs.getString("status")));
        issue.setCatatanPetugas(rs.getString("catatan_petugas"));

        Timestamp ts = rs.getTimestamp("created_at");
        if (ts != null) {
            issue.setCreatedAt(ts.toLocalDateTime());
        }

        return issue;
    }
}
