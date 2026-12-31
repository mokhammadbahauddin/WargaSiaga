# Domain Model: WargaSiaga (Sistem Prioritas Penanganan Laporan Fasilitas Umum)

Dokumen ini mendefinisikan glosarium dan model domain resmi untuk sistem WargaSiaga, menggabungkan arsitektur Java Web MVC dengan hierarki kelas PBO (Inheritance, Polymorphism, Interface, Abstract Class).

## Arsitektur Sistem
*   **Pola Arsitektur**: Model-View-Controller (MVC) murni berbasis Java Web (Java EE / Jakarta Servlet 3.1, JSP, JavaBeans, JDBC).
*   **Basis Data**: MySQL Relational Database (`sipro_fasum_db` / `wargasiaga_db`).
*   **Runtime Server**: Apache Tomcat 9.0.98.
*   **Kanal Pengguna**:
    *   **Portal Warga (Public View)**: Pengaduan responsif berbasis web tanpa login untuk warga lingkungan.
    *   **Panel Petugas (Officer View)**: Dashboard penanganan dan verifikasi antrean prioritas berbasis autentikasi.

## Istilah Domain & Entitas Inti

*   **PublicIssue (Laporan Fasilitas Publik - Abstract Class)**:
    Representasi umum masalah fasilitas publik di lingkungan warga. Memiliki atribut bersama (`issueId`, `title`, `location`, `description`, `urgency`, `impact`, `createdAt`, `status`, `waitingDays`, `priorityScore`). Mengimplementasikan kontrak interface `Prioritizable`. Tidak dapat diinstansiasi langsung.

*   **Prioritizable (Interface Kontrak Prioritas)**:
    Interface kontrak yang mewajibkan method `calculatePriority(int waitingDays): double` dan `getPriorityLevel(): String`.

*   **Subclass Masalah Fasilitas (Concrete Issues - Polymorphism)**:
    1.  **RoadDamage**: Laporan kerusakan jalan / aspal / trotoar. Memiliki atribut unik `damageLevel` (skala 1-5). Formula skor memperhitungkan bobot kerusakan fisik aspal.
    2.  **DrainageIssue**: Laporan saluran air / got / gorong-gorong mampet. Memiliki atribut unik `blockageLevel` (skala 1-5). Formula skor memperhitungkan risiko luapan banjir pemukiman.
    3.  **WasteIssue**: Laporan sampah liar / kali tersumbat. Memiliki atribut unik `accumulationLevel` (skala 1-5). Formula skor memperhitungkan volume pencemaran dan bau.
    4.  **StreetLightIssue**: Laporan lampu penerangan jalan umum (PJU) padam. Memiliki atribut unik `affectedLightCount` (jumlah titik tiang lampu). Formula skor meningkat seiring banyaknya titik gelap rawan kriminalitas/kecelakaan.

## Pola Persistensi Database (Single Table Inheritance)
*   Tabel `issues` menyimpan seluruh varian laporan dengan kolom diskriminator `category` (`ROAD_DAMAGE`, `DRAINAGE`, `WASTE`, `STREET_LIGHT`) dan kolom numerik generik `specific_metric_value` yang dipetakan secara polimorfis oleh `IssueDAO` saat merekonstruksi objek.

*   **IssueStatus (Enum Status Penanganan)**:
    Siklus hidup status laporan:
    *   `MASUK` (Laporan baru terkirim oleh warga)
    *   `DIVERIFIKASI` (Telah diverifikasi oleh pengurus RT/RW)
    *   `DIPROSES` (Satgas / petugas teknis sedang memperbaiki di lapangan)
    *   `SELESAI` (Kerusakan telah tuntas diperbaiki dan kembali normal)

*   **Citizen (Warga Pelapor)**:
    Entitas warga lingkungan yang melaporkan kerusakan (`citizenId`, `name`, `phoneNumber`, `address`).

*   **Officer (Petugas Lingkungan / Pengurus RT/RW)**:
    Petugas yang memiliki hak verifikasi, pembaruan status, dan penanganan di lapangan (`officerId`, `name`, `email`, `department`, `role`).

*   **ResolutionHistory (Riwayat Penanganan)**:
    Catatan log audit perubahan status laporan (`historyId`, `issueId`, `officerId`, `oldStatus`, `newStatus`, `actionNote`, `changedAt`).

*   **PriorityCalculator (Mesin Algoritma Skor)**:
    Komponen kalkulasi skor prioritas terbobot objektif (skala 0 - 100) menggabungkan parameter Urgensi Keselamatan, Luas Dampak Warga, Lama Waktu Tunggu, dan Atribut Spesifik Kategori.

## Pembagian Tanggung Jawab Anggota Tim (Prinsip Keadilan PBO & Full-Stack Ownership)

Setiap anggota tim memegang porsi coding berimbang di semua lapisan: Kelas Java OOP, Servlet Controller, DAO JDBC, Basis Data MySQL, dan Tampilan JSP:

1. **Anggota 1 (`[Nama Anggota 1 - NIM 1]`)**:
   - **Java OOP Model**: `Prioritizable.java` (Interface), `PublicIssue.java` (Abstract Class), `RoadDamage.java` (Subclass polimorfis jalan rusak + bonus `damageLevel`).
   - **Java Servlet**: `GetAllLaporanServlet.java`, `DeleteLaporanServlet.java`.
   - **DAO & Database**: `IssueDAO.java` (`getAllIssues`, `deleteIssue`, sorting prioritas) & kolom `category='Jalan Rusak'` di tabel `issues`.
   - **JSP View**: `display-laporan.jsp`, `side-panel.jsp`, `navbar.jsp`.

2. **Anggota 2 (`[Nama Anggota 2 - NIM 2]`)**:
   - **Java OOP Model**: `DrainageIssue.java` (Subclass polimorfis got tersumbat + bonus `blockageLevel`), `Citizen.java` (Entitas pelapor warga).
   - **Java Servlet**: `LaporWargaServlet.java` (Form publik warga & generator ID tiket).
   - **DAO & Database**: `IssueDAO.java` (`addIssue` Factory Pattern), `DBConnection.java` (Connection Pool) & tabel `citizens`.
   - **JSP View**: `lapor-warga.jsp` (Form adaptif dynamic field).

3. **Anggota 3 (`[Nama Anggota 3 - NIM 3]`)**:
   - **Java OOP Model**: `WasteIssue.java` (Subclass polimorfis sampah menumpuk + bonus `accumulationLevel`), `Officer.java` (Entitas satgas kelurahan + `verifyIssue()`).
   - **Java Servlet**: `LoginHandleServlet.java`, `LogoutServlet.java`, `AddLaporanServlet.java`.
   - **DAO & Database**: `OfficerDAO.java` (`validateOfficer`, hashing kredensial) & tabel `officers`.
   - **JSP View**: `login.jsp`, `admin.jsp` (Profil akun satgas).

4. **Anggota 4 (`[Nama Anggota 4 - NIM 4]`)**:
   - **Java OOP Model**: `StreetLightIssue.java` (Subclass polimorfis lampu PJU padam + bonus `affectedLightCount`), `ResolutionHistory.java` (Entitas audit trail), `PriorityCalculator.java`, `IssueStatus.java`.
   - **Java Servlet**: `UpdateStatusServlet.java`, `EditLaporanServlet.java`.
   - **DAO & Database**: `IssueDAO.java` (`updateStatusWithHistory`, `getHistoryByIssueId`) & tabel `resolution_history`.
   - **JSP View**: `edit-laporan.jsp` & Live Ticket Tracking Timeline.
