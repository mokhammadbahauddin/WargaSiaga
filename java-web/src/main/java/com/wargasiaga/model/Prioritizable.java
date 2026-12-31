package com.wargasiaga.model;

/**
 * Interface kontrak perhitungan skor prioritas penanganan fasilitas umum.
 * Sesuai Bab 8.2 & 8.4 Proposal WargaSiaga.
 * Dipegang oleh Anggota 1.
 */
public interface Prioritizable {
    double calculatePriority(int waitingDays);
    String getPriorityLevel();
    
    // Alias metode untuk keselarasan kurikulum PBO berbahasa Indonesia
    int hitungSkorPrioritas();
    String getLevelPrioritas();
}
