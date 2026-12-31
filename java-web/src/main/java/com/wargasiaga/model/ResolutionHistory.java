package com.wargasiaga.model;

import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;

/**
 * Entitas Riwayat Penanganan Laporan (ResolutionHistory).
 * Sesuai Bab 8.2 Class Diagram & Hubungan Aggregation (1..* dari PublicIssue).
 * Digunakan untuk audit trail penanganan laporan fasilitas oleh petugas satgas.
 * Dipegang oleh Anggota 4.
 */
public class ResolutionHistory {

    private Long id;
    private Long issueId;
    private String officerName;
    private IssueStatus previousStatus;
    private IssueStatus newStatus;
    private String actionNote;
    private LocalDateTime timestamp;

    public ResolutionHistory() {
        this.timestamp = LocalDateTime.now();
    }

    public ResolutionHistory(Long id, Long issueId, String officerName,
                             IssueStatus previousStatus, IssueStatus newStatus,
                             String actionNote, LocalDateTime timestamp) {
        this.id = id;
        this.issueId = issueId;
        this.officerName = officerName;
        this.previousStatus = previousStatus;
        this.newStatus = newStatus;
        this.actionNote = actionNote;
        this.timestamp = (timestamp != null) ? timestamp : LocalDateTime.now();
    }

    public ResolutionHistory(Long issueId, String officerName,
                             IssueStatus previousStatus, IssueStatus newStatus,
                             String actionNote) {
        this.issueId = issueId;
        this.officerName = officerName;
        this.previousStatus = previousStatus;
        this.newStatus = newStatus;
        this.actionNote = actionNote;
        this.timestamp = LocalDateTime.now();
    }

    public String getFormattedTimestamp() {
        if (timestamp == null) return "-";
        return timestamp.format(DateTimeFormatter.ofPattern("dd MMM yyyy, HH:mm"));
    }

    // Getters and Setters
    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public Long getIssueId() {
        return issueId;
    }

    public void setIssueId(Long issueId) {
        this.issueId = issueId;
    }

    public String getOfficerName() {
        return officerName;
    }

    public void setOfficerName(String officerName) {
        this.officerName = officerName;
    }

    public IssueStatus getPreviousStatus() {
        return previousStatus;
    }

    public void setPreviousStatus(IssueStatus previousStatus) {
        this.previousStatus = previousStatus;
    }

    public IssueStatus getNewStatus() {
        return newStatus;
    }

    public void setNewStatus(IssueStatus newStatus) {
        this.newStatus = newStatus;
    }

    public String getActionNote() {
        return actionNote;
    }

    public void setActionNote(String actionNote) {
        this.actionNote = actionNote;
    }

    public LocalDateTime getTimestamp() {
        return timestamp;
    }

    public void setTimestamp(LocalDateTime timestamp) {
        this.timestamp = timestamp;
    }
}
