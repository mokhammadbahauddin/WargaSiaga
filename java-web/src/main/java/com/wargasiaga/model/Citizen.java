package com.wargasiaga.model;

/**
 * Entitas Warga Pelapor (Citizen).
 * Sesuai Bab 8.2 Class Diagram & Hubungan Generalization (Inheritance dari User).
 * Dipegang oleh Anggota 2.
 */
public class Citizen extends User {

    private String nik;
    private String alamat;
    private String rtRw;

    public Citizen() {
        super();
    }

    public Citizen(Long id, String namaLengkap, String noTelepon, String alamat, String rtRw) {
        super(id, null, namaLengkap, null, noTelepon);
        this.alamat = alamat;
        this.rtRw = rtRw;
    }

    public Citizen(Long id, String username, String namaLengkap, String email, String noTelepon,
                   String nik, String alamat, String rtRw) {
        super(id, username, namaLengkap, email, noTelepon);
        this.nik = nik;
        this.alamat = alamat;
        this.rtRw = rtRw;
    }

    @Override
    public String getRole() {
        return "Warga Pelapor";
    }

    @Override
    public String getDisplayInfo() {
        return getNamaLengkap() + " (" + (rtRw != null ? rtRw : "Warga") + ") - Telp: " + getNoTelepon();
    }

    public String getNik() {
        return nik;
    }

    public void setNik(String nik) {
        this.nik = nik;
    }

    public String getAlamat() {
        return alamat;
    }

    public void setAlamat(String alamat) {
        this.alamat = alamat;
    }

    public String getRtRw() {
        return rtRw;
    }

    public void setRtRw(String rtRw) {
        this.rtRw = rtRw;
    }
}
