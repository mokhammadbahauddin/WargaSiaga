package com.wargasiaga.model;

/**
 * Subclass konkret untuk laporan Sampah Menumpuk.
 * Sesuai Bab 8.2 & 8.4 Proposal WargaSiaga.
 * Dipegang oleh Anggota 3.
 */
public class WasteIssue extends PublicIssue {

    private int accumulationLevel = 3; // Skala 1 - 5

    public WasteIssue() {
        super();
        setSkorPrioritas(calculatePriority(getWaitingDays()));
    }

    public WasteIssue(Long id, String judul, String lokasi, String namaPelapor, String kontakPelapor,
                      String urgensi, String dampak, int waitingDays, int accumulationLevel,
                      String deskripsi, IssueStatus status, String catatanPetugas) {
        super(id, judul, lokasi, namaPelapor, kontakPelapor, urgensi, dampak, waitingDays, deskripsi, status, catatanPetugas);
        this.accumulationLevel = Math.max(1, Math.min(5, accumulationLevel));
        setSkorPrioritas(calculatePriority(getWaitingDays()));
    }

    @Override
    public String getKategori() {
        return "Sampah Menumpuk";
    }

    @Override
    public int getBonusKategori() {
        // Bonus: tingkat penumpukan (1-5) x 2, maks 10 (Tabel 7)
        return Math.min(accumulationLevel, 5) * 2;
    }

    @Override
    public String getSpecificMetricLabel() {
        return "Tingkat Penumpukan Sampah (1-5)";
    }

    @Override
    public int getSpecificMetricValue() {
        return accumulationLevel;
    }

    @Override
    public void setSpecificMetricValue(int value) {
        this.accumulationLevel = Math.max(1, Math.min(5, value));
        setSkorPrioritas(calculatePriority(getWaitingDays()));
    }

    public int getAccumulationLevel() {
        return accumulationLevel;
    }

    public void setAccumulationLevel(int accumulationLevel) {
        setSpecificMetricValue(accumulationLevel);
    }
}
