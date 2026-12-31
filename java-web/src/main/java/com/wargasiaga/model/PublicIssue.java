package com.wargasiaga.model;

import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;

/**
 * Abstract Class induk yang merepresentasikan laporan fasilitas umum.
 * Sesuai Bab 8.2 Class Diagram dan Bab 8.4 Rumus Skor Prioritas Proposal WargaSiaga.
 * Menerapkan Enkapsulasi, Polymorphism, dan mengimplementasikan Prioritizable.
 * Memiliki relasi Aggregation dengan ResolutionHistory.
 * Dipegang oleh Anggota 1.
 */
public abstract class PublicIssue implements Prioritizable {

    private Long id;
    private String judul;
    private String lokasi;
    private String namaPelapor;
    private String kontakPelapor;
    private String urgensi; // "Darurat", "Tinggi", "Sedang", "Rendah"
    private String dampak;  // "Sangat Luas", "Luas", "Sedang", "Lokal"
    private int waitingDays; // Hari tunggu
    private String deskripsi;
    private IssueStatus status; // MASUK, DIVERIFIKASI, DIPROSES, SELESAI
    private double skorPrioritas;
    private String catatanPetugas;
    private LocalDateTime createdAt;

    // Relasi Agregasi (1..*) ke ResolutionHistory sesuai Bab 8.2 Tabel Relasi UML
    private List<ResolutionHistory> resolutionHistories = new ArrayList<>();

    public PublicIssue() {
        this.status = IssueStatus.MASUK;
        this.createdAt = LocalDateTime.now();
        this.urgensi = "Sedang";
        this.dampak = "Sedang";
        this.waitingDays = 0;
        this.deskripsi = "-";
        this.catatanPetugas = "-";
    }

    public PublicIssue(Long id, String judul, String lokasi, String namaPelapor, String kontakPelapor,
                       String urgensi, String dampak, int waitingDays, String deskripsi,
                       IssueStatus status, String catatanPetugas) {
        this.id = id;
        this.judul = judul;
        this.lokasi = lokasi;
        this.namaPelapor = namaPelapor;
        this.kontakPelapor = kontakPelapor;
        this.urgensi = (urgensi != null && !urgensi.isEmpty()) ? urgensi : "Sedang";
        this.dampak = (dampak != null && !dampak.isEmpty()) ? dampak : "Sedang";
        this.waitingDays = Math.max(0, waitingDays);
        this.deskripsi = (deskripsi != null && !deskripsi.isEmpty()) ? deskripsi : "-";
        this.status = (status != null) ? status : IssueStatus.MASUK;
        this.catatanPetugas = (catatanPetugas != null && !catatanPetugas.isEmpty()) ? catatanPetugas : "-";
        this.createdAt = LocalDateTime.now();
        this.skorPrioritas = calculatePriority(this.waitingDays);
    }

    // Abstract methods wajib di-override oleh setiap subclass konkret (Polymorphism)
    public abstract String getKategori();
    public abstract int getBonusKategori();
    public abstract String getSpecificMetricLabel();
    public abstract int getSpecificMetricValue();
    public abstract void setSpecificMetricValue(int value);

    /**
     * Menghitung skor prioritas sesuai Bab 8.4 Proposal WargaSiaga:
     * Skor Dasar = (Urgensi x 40%) + (Dampak x 35%) + (Lama Tunggu x 25%)
     * Skor Akhir = min(100, Skor Dasar + Bonus Kategori)
     */
    @Override
    public double calculatePriority(int days) {
        double urgensiScore = 50.0;
        if ("Darurat".equalsIgnoreCase(urgensi)) urgensiScore = 100.0;
        else if ("Tinggi".equalsIgnoreCase(urgensi)) urgensiScore = 75.0;
        else if ("Sedang".equalsIgnoreCase(urgensi)) urgensiScore = 50.0;
        else if ("Rendah".equalsIgnoreCase(urgensi)) urgensiScore = 25.0;

        double dampakScore = 50.0;
        if ("Sangat Luas".equalsIgnoreCase(dampak)) dampakScore = 100.0;
        else if ("Luas".equalsIgnoreCase(dampak)) dampakScore = 75.0;
        else if ("Sedang".equalsIgnoreCase(dampak)) dampakScore = 50.0;
        else if ("Lokal".equalsIgnoreCase(dampak)) dampakScore = 25.0;

        // Lama tunggu jenuh di 14 hari
        double waitDays = days >= 0 ? days : this.waitingDays;
        double waitingScore = Math.min(waitDays / 14.0, 1.0) * 100.0;

        double baseScore = (urgensiScore * 0.40) + (dampakScore * 0.35) + (waitingScore * 0.25);
        double bonus = getBonusKategori();
        double finalScore = Math.min(100.0, baseScore + bonus);

        // Bulatkan ke 1 desimal
        return Math.round(finalScore * 10.0) / 10.0;
    }

    @Override
    public int hitungSkorPrioritas() {
        return (int) Math.round(calculatePriority(this.waitingDays));
    }

    @Override
    public String getPriorityLevel() {
        if (skorPrioritas >= 70.0) return "TINGGI";
        if (skorPrioritas >= 40.0) return "SEDANG";
        return "RENDAH";
    }

    @Override
    public String getLevelPrioritas() {
        return getPriorityLevel();
    }

    public String getPriorityBadgeClass() {
        String level = getPriorityLevel();
        if ("TINGGI".equals(level)) return "badge-prioritas-tinggi";
        if ("SEDANG".equals(level)) return "badge-prioritas-sedang";
        return "badge-prioritas-rendah";
    }

    public String getSkorFormatted() {
        return String.format(java.util.Locale.US, "%.1f", skorPrioritas);
    }

    // Manajemen Agregasi ResolutionHistory
    public List<ResolutionHistory> getResolutionHistories() {
        return resolutionHistories;
    }

    public void setResolutionHistories(List<ResolutionHistory> resolutionHistories) {
        this.resolutionHistories = resolutionHistories;
    }

    public void addResolutionHistory(ResolutionHistory history) {
        if (this.resolutionHistories == null) {
            this.resolutionHistories = new ArrayList<>();
        }
        this.resolutionHistories.add(history);
    }

    // Getters and Setters with aliases for EL compatibility
    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }

    public String getJudul() { return judul; }
    public void setJudul(String judul) { this.judul = judul; }
    public String getTitle() { return judul; }
    public void setTitle(String title) { this.judul = title; }

    public String getLokasi() { return lokasi; }
    public void setLokasi(String lokasi) { this.lokasi = lokasi; }
    public String getLocation() { return lokasi; }
    public void setLocation(String location) { this.lokasi = location; }

    public String getNamaPelapor() { return namaPelapor; }
    public void setNamaPelapor(String namaPelapor) { this.namaPelapor = namaPelapor; }
    public String getCitizenName() { return namaPelapor; }
    public void setCitizenName(String citizenName) { this.namaPelapor = citizenName; }

    public String getKontakPelapor() { return kontakPelapor; }
    public void setKontakPelapor(String kontakPelapor) { this.kontakPelapor = kontakPelapor; }
    public String getCitizenContact() { return kontakPelapor; }
    public void setCitizenContact(String citizenContact) { this.kontakPelapor = citizenContact; }

    public String getUrgensi() { return urgensi; }
    public void setUrgensi(String urgensi) {
        this.urgensi = urgensi;
        this.skorPrioritas = calculatePriority(this.waitingDays);
    }
    public String getUrgency() { return urgensi; }
    public void setUrgency(String urgency) { setUrgensi(urgency); }

    public String getDampak() { return dampak; }
    public void setDampak(String dampak) {
        this.dampak = dampak;
        this.skorPrioritas = calculatePriority(this.waitingDays);
    }
    public String getImpact() { return dampak; }
    public void setImpact(String impact) { setDampak(impact); }

    public int getWaitingDays() { return waitingDays; }
    public void setWaitingDays(int waitingDays) {
        this.waitingDays = waitingDays;
        this.skorPrioritas = calculatePriority(this.waitingDays);
    }

    public String getDeskripsi() { return deskripsi; }
    public void setDeskripsi(String deskripsi) { this.deskripsi = deskripsi; }
    public String getDescription() { return deskripsi; }
    public void setDescription(String description) { this.deskripsi = description; }

    public IssueStatus getStatus() { return status; }
    public void setStatus(IssueStatus status) { this.status = status; }

    public double getSkorPrioritas() { return skorPrioritas; }
    public void setSkorPrioritas(double skorPrioritas) { this.skorPrioritas = skorPrioritas; }
    public double getPriorityScore() { return skorPrioritas; }
    public void setPriorityScore(double priorityScore) { this.skorPrioritas = priorityScore; }

    public String getCatatanPetugas() { return catatanPetugas; }
    public void setCatatanPetugas(String catatanPetugas) { this.catatanPetugas = catatanPetugas; }

    public LocalDateTime getCreatedAt() { return createdAt; }
    public void setCreatedAt(LocalDateTime createdAt) { this.createdAt = createdAt; }

    public String getCategory() { return getKategori(); }
    public int getBobotKategori() { return getBonusKategori(); }
}
