package com.wargasiaga.dao;

import com.wargasiaga.model.IssueStatus;
import com.wargasiaga.model.PublicIssue;
import com.wargasiaga.model.ResolutionHistory;
import java.util.List;

import java.util.ArrayList;
import java.util.Map;

/**
 * Interface Data Access Object (DAO) untuk entitas Laporan Fasilitas Umum.
 * Sesuai Bab 8.2 & Hubungan Realization (Interface) pada Proposal WargaSiaga.
 * Merepresentasikan kontrak operasi CRUD basis data yang diimplementasikan oleh IssueDAOImpl.
 * Dipegang oleh seluruh anggota tim (koordinator: Anggota 1).
 */
public interface IssueDAO {

    /**
     * Mengambil seluruh laporan dari database terurut otomatis dari Skor Prioritas TERTINGGI.
     */
    ArrayList<PublicIssue> getAllIssues();

    /**
     * Mengambil laporan dengan filter pencarian kata kunci, kategori, RT/RW, dan status.
     */
    ArrayList<PublicIssue> getFilteredIssues(String keyword, String kategori, String rtRw, String status);

    /**
     * Mengambil satu laporan berdasarkan ID tiket unik.
     */
    PublicIssue getIssueById(Long id);

    /**
     * Menambahkan laporan baru ke database dengan perhitungan skor prioritas otomatis.
     */
    int addIssue(PublicIssue issue);

    /**
     * Memperbarui status penanganan laporan beserta catatan tindakan petugas satgas.
     */
    boolean updateStatus(Long id, IssueStatus status, String catatanPetugas);

    /**
     * Menghapus laporan fasilitas umum berdasarkan ID.
     */
    boolean deleteIssue(Long id);

    /** Ubah status sekaligus catat riwayatnya (satu transaksi). */
    boolean updateStatusWithHistory(Long id, IssueStatus status, String catatanPetugas, String namaPetugas);

    /** Riwayat penanganan satu laporan, urut dari yang paling lama. */
    List<ResolutionHistory> getHistoryByIssueId(Long issueId);

    /**
     * Menghitung statistik lengkap untuk dashboard ringkasan eksekutif kelurahan.
     */
    Map<String, Object> getDashboardStats();

    /**
     * Mengambil statistik ringkas per status laporan.
     */
    Map<String, Integer> getStatistics();

    int getTotalCount();

    int getCountByStatus(IssueStatus status);
}
