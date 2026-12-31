package com.wargasiaga.model;

/**
 * Enum siklus status penanganan laporan (4 Tahap sesuai Proposal Mockup UI).
 * MASUK -> DIVERIFIKASI -> DIPROSES -> SELESAI
 */
public enum IssueStatus {
    MASUK("Masuk", "bg-light text-secondary border"),
    DIVERIFIKASI("Diverifikasi", "badge-diverifikasi"),
    DIPROSES("Diproses", "badge-diproses"),
    SELESAI("Selesai", "badge-selesai");

    private final String label;
    private final String badgeClass;

    IssueStatus(String label, String badgeClass) {
        this.label = label;
        this.badgeClass = badgeClass;
    }

    public String getLabel() {
        return label;
    }

    public String getBadgeClass() {
        return badgeClass;
    }

    public static IssueStatus fromString(String text) {
        if (text == null) return MASUK;
        String t = text.trim().toUpperCase();
        for (IssueStatus s : values()) {
            if (s.name().equals(t) || s.label.equalsIgnoreCase(t)) {
                return s;
            }
        }
        return MASUK;
    }
}
