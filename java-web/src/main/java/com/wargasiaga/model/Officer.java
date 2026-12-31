package com.wargasiaga.model;

/**
 * Entitas Petugas Satgas Kelurahan (Officer).
 * Sesuai Bab 8.2 Class Diagram & Hubungan Generalization (Inheritance dari User).
 * Dipegang oleh Anggota 3.
 */
public class Officer extends User {

    private String password;
    private String nip = "198501012010011001";
    private String department = "Seksi Trantibum & Sarpras";
    private String rank = "Koordinator Lapangan";

    public Officer() {
        super();
    }

    public Officer(Long id, String username, String password, String namaLengkap) {
        super(id, username, namaLengkap, null, null);
        this.password = password;
    }

    public Officer(Long id, String username, String password, String namaLengkap,
                   String nip, String department, String rank) {
        super(id, username, namaLengkap, null, null);
        this.password = password;
        this.nip = nip;
        this.department = department;
        this.rank = rank;
    }

    @Override
    public String getRole() {
        return "Petugas Satgas / " + department;
    }

    @Override
    public String getDisplayInfo() {
        return getNamaLengkap() + " [NIP: " + nip + "] - " + rank + " (" + department + ")";
    }

    /**
     * Memverifikasi laporan fasilitas umum.
     * Sesuai Bab 8.2 Pemetaan Fitur ke Method Officer.
     */
    public boolean verifyIssue(PublicIssue issue, String catatan) {
        if (issue == null) return false;
        issue.setStatus(IssueStatus.DIVERIFIKASI);
        issue.setCatatanPetugas(catatan);
        return true;
    }

    public String getPassword() {
        return password;
    }

    public void setPassword(String password) {
        this.password = password;
    }

    public String getNip() {
        return nip;
    }

    public void setNip(String nip) {
        this.nip = nip;
    }

    public String getDepartment() {
        return department;
    }

    public void setDepartment(String department) {
        this.department = department;
    }

    public String getRank() {
        return rank;
    }

    public void setRank(String rank) {
        this.rank = rank;
    }
}
