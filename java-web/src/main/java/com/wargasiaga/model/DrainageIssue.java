package com.wargasiaga.model;

/**
 * Subclass konkret untuk laporan Saluran Tersumbat.
 * Sesuai Bab 8.2 & 8.4 Proposal WargaSiaga.
 * Dipegang oleh Anggota 2.
 */
public class DrainageIssue extends PublicIssue {

    private int blockageLevel = 3; // Skala 1 - 5

    public DrainageIssue() {
        super();
        setSkorPrioritas(calculatePriority(getWaitingDays()));
    }

    public DrainageIssue(Long id, String judul, String lokasi, String namaPelapor, String kontakPelapor,
                         String urgensi, String dampak, int waitingDays, int blockageLevel,
                         String deskripsi, IssueStatus status, String catatanPetugas) {
        super(id, judul, lokasi, namaPelapor, kontakPelapor, urgensi, dampak, waitingDays, deskripsi, status, catatanPetugas);
        this.blockageLevel = Math.max(1, Math.min(5, blockageLevel));
        setSkorPrioritas(calculatePriority(getWaitingDays()));
    }

    @Override
    public String getKategori() {
        return "Saluran Tersumbat";
    }

    @Override
    public int getBonusKategori() {
        // Bonus: tingkat sumbatan (1-5) x 3, maks 15 (Tabel 7)
        return Math.min(blockageLevel, 5) * 3;
    }

    @Override
    public String getSpecificMetricLabel() {
        return "Tingkat Sumbatan Saluran (1-5)";
    }

    @Override
    public int getSpecificMetricValue() {
        return blockageLevel;
    }

    @Override
    public void setSpecificMetricValue(int value) {
        this.blockageLevel = Math.max(1, Math.min(5, value));
        setSkorPrioritas(calculatePriority(getWaitingDays()));
    }

    public int getBlockageLevel() {
        return blockageLevel;
    }

    public void setBlockageLevel(int blockageLevel) {
        setSpecificMetricValue(blockageLevel);
    }
}
