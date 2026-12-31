package com.wargasiaga.model;

/**
 * Subclass konkret untuk laporan Lampu Jalan Mati.
 * Sesuai Bab 8.2 & 8.4 Proposal WargaSiaga.
 * Dipegang oleh Anggota 4.
 */
public class StreetLightIssue extends PublicIssue {

    private int affectedLightCount = 3; // Jumlah lampu (1 - 10)

    public StreetLightIssue() {
        super();
        setSkorPrioritas(calculatePriority(getWaitingDays()));
    }

    public StreetLightIssue(Long id, String judul, String lokasi, String namaPelapor, String kontakPelapor,
                            String urgensi, String dampak, int waitingDays, int affectedLightCount,
                            String deskripsi, IssueStatus status, String catatanPetugas) {
        super(id, judul, lokasi, namaPelapor, kontakPelapor, urgensi, dampak, waitingDays, deskripsi, status, catatanPetugas);
        this.affectedLightCount = Math.max(1, Math.min(10, affectedLightCount));
        setSkorPrioritas(calculatePriority(getWaitingDays()));
    }

    @Override
    public String getKategori() {
        return "Lampu Jalan Mati";
    }

    @Override
    public int getBonusKategori() {
        // Bonus: jumlah lampu mati (maks 5) x 2, maks 10 (Tabel 7)
        return Math.min(affectedLightCount, 5) * 2;
    }

    @Override
    public String getSpecificMetricLabel() {
        return "Jumlah Lampu Jalan Mati (1-10)";
    }

    @Override
    public int getSpecificMetricValue() {
        return affectedLightCount;
    }

    @Override
    public void setSpecificMetricValue(int value) {
        this.affectedLightCount = Math.max(1, Math.min(10, value));
        setSkorPrioritas(calculatePriority(getWaitingDays()));
    }

    public int getAffectedLightCount() {
        return affectedLightCount;
    }

    public void setAffectedLightCount(int affectedLightCount) {
        setSpecificMetricValue(affectedLightCount);
    }
}
