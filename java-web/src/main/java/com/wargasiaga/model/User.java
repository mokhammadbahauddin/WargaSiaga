package com.wargasiaga.model;

import java.time.LocalDateTime;

/**
 * Abstract Class induk untuk seluruh entitas pengguna sistem WargaSiaga.
 * Sesuai Bab 8.2 Class Diagram & Hubungan Generalization (Inheritance).
 * Diwarisi oleh Citizen (Warga Pelapor) dan Officer (Petugas Satgas).
 */
public abstract class User {

    protected Long id;
    protected String username;
    protected String namaLengkap;
    protected String email;
    protected String noTelepon;
    protected LocalDateTime createdAt;

    public User() {
        this.createdAt = LocalDateTime.now();
    }

    public User(Long id, String username, String namaLengkap, String email, String noTelepon) {
        this.id = id;
        this.username = username;
        this.namaLengkap = namaLengkap;
        this.email = email;
        this.noTelepon = noTelepon;
        this.createdAt = LocalDateTime.now();
    }

    // Abstract methods wajib diimplementasikan oleh setiap subclass (Polymorphism)
    public abstract String getRole();
    public abstract String getDisplayInfo();

    // Getter dan Setter (Encapsulation)
    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public String getUsername() {
        return username;
    }

    public void setUsername(String username) {
        this.username = username;
    }

    public String getNamaLengkap() {
        return namaLengkap;
    }

    public void setNamaLengkap(String namaLengkap) {
        this.namaLengkap = namaLengkap;
    }

    public String getName() {
        return namaLengkap != null ? namaLengkap : username;
    }

    public void setName(String name) {
        this.namaLengkap = name;
    }

    public String getEmail() {
        return email;
    }

    public void setEmail(String email) {
        this.email = email;
    }

    public String getNoTelepon() {
        return noTelepon;
    }

    public void setNoTelepon(String noTelepon) {
        this.noTelepon = noTelepon;
    }

    public String getPhone() {
        return noTelepon;
    }

    public void setPhone(String phone) {
        this.noTelepon = phone;
    }

    public LocalDateTime getCreatedAt() {
        return createdAt;
    }

    public void setCreatedAt(LocalDateTime createdAt) {
        this.createdAt = createdAt;
    }
}
