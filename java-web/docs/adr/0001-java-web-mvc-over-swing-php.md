# 1. Menggunakan Arsitektur Java Web MVC Murni Menggantikan Java Swing + PHP

Date: 2026-11-02

## Status

Accepted

## Konteks

Draf awal proyek (`Draft_WargaSiaga.docx`) menyarankan arsitektur desktop dengan Java Swing sebagai frontend, PHP sebagai backend API, dan MySQL sebagai database. Namun, kelompok telah memiliki fondasi sistem Java Web (Java Servlet, JSP, JDBC, MySQL) yang berjalan stabil di Apache Tomcat 9 dan mendukung dua jenis pengguna: warga pelapor (publik tanpa login) dan pengurus RT/RW (panel petugas terautentikasi).

## Keputusan

Kami memutuskan untuk mengimplementasikan sistem **WargaSiaga** menggunakan **arsitektur Java Web MVC murni**:
- **Model**: JavaBeans murni berbasis hirarki OOP (`PublicIssue`, `RoadDamage`, `DrainageIssue`, `WasteIssue`, `StreetLightIssue`, `Citizen`, `Officer`, `ResolutionHistory`).
- **View**: JSP (JavaServer Pages) modular dengan UI modern berbasis Plus Jakarta Sans dan Bootstrap.
- **Controller**: Java Servlets untuk routing dan orkestrasi logika bisnis.
- **Data Access**: JDBC DAO terstruktur menghubungkan ke database MySQL.

Siklus status laporan mengadopsi 4 status resmi (`MASUK` -> `DIVERIFIKASI` -> `DIPROSES` -> `SELESAI`) dengan pencatatan audit log `ResolutionHistory`.

## Konsekuensi

### Positif
1. Seluruh konsep wajib mata kuliah PBO (Inheritance, Abstract Class, Interface, Polymorphism, Enkapsulasi, Exception Handling) diterapkan murni dan utuh di dalam bahasa Java tanpa terbagi ke bahasa lain (PHP).
2. Menghilangkan ketergantungan konfigurasi ganda dua web runtime (tidak perlu menjalankan Apache PHP sekaligus Java).
3. Aksesibilitas tinggi: Warga dapat langsung mengisi formulir laporan dari perangkat bergerak (smartphone) melalui web browser tanpa perlu instalasi aplikasi desktop.
4. Kode terpusat dan mudah diuji, siap didemokan langsung di hadapan dosen penguji.

### Negatif / Mitigasi
- Draf dokumen panduan NetBeans dan proposal perlu diperbarui untuk mendeskripsikan antarmuka Java Web MVC, bukan form desktop Swing JFrame. Draf dan proposal Word (`.docx`) akan disesuaikan secara konsisten.
