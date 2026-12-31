package com.wargasiaga.model;

/**
 * Subclass konkret untuk laporan Jalan Rusak.
 * Sesuai Bab 8.2 & 8.4 Proposal WargaSiaga.
 * Dipegang oleh Anggota 1.
 */
public class RoadDamage extends PublicIssue {

    private int damageLevel = 3; // Skala 1 - 5

    public RoadDamage() {
        super();
        setSkorPrioritas(calculatePriority(getWaitingDays()));
    }

    public RoadDamage(Long id, String judul, String lokasi, String namaPelapor, String kontakPelapor,
                      String urgensi, String dampak, int waitingDays, int damageLevel,
                      String deskripsi, IssueStatus status, String catatanPetugas) {
        super(id, judul, lokasi, namaPelapor, kontakPelapor, urgensi, dampak, waitingDays, deskripsi, status, catatanPetugas);
        this.damageLevel = Math.max(1, Math.min(5, damageLevel));
        setSkorPrioritas(calculatePriority(getWaitingDays()));
    }

    @Override
    public String getKategori() {
        return "Jalan Rusak";
    }

    @Override
    public int getBonusKategori() {
        // Bonus: tingkat kerusakan (1-5) x 2, maks 10 (Tabel 7)
        return Math.min(damageLevel, 5) * 2;
    }

    @Override
    public String getSpecificMetricLabel() {
        return "Tingkat Kerusakan Jalan (1-5)";
    }

    @Override
    public int getSpecificMetricValue() {
        return damageLevel;
    }

    @Override
    public void setSpecificMetricValue(int value) {
        this.damageLevel = Math.max(1, Math.min(5, value));
        setSkorPrioritas(calculatePriority(getWaitingDays()));
    }

    public int getDamageLevel() {
        return damageLevel;
    }

    public void setDamageLevel(int damageLevel) {
        setSpecificMetricValue(damageLevel);
    }
}
