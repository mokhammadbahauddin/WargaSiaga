# WargaSiaga

Sistem Prioritas Penanganan Laporan Fasilitas Umum Berbasis Website (Java Web MVC — JSP, Java Servlet, JDBC, dan MySQL 8).

Tugas Besar Mata Kuliah **Pemrograman Berorientasi Objek (PBO)** — Program Studi Data Sains, Fakultas Informatika, Telkom University Surabaya (2026).

## Anggota Kelompok
| No | Nama | NIM | Modul |
|---|---|---|---|
| 1 | Mokhammad Bahauddin (Ketua) | 103102400080 | Jalan Rusak & Antrean Prioritas |
| 2 | Ariba Raihana Alyashila | 103102400023 | Saluran Air & Portal Pelaporan Warga |
| 3 | Shindy Yusnidha Azzahra | 103102400042 | Sampah & Autentikasi Petugas |
| 4 | Atika Caya Maylinda | 103102400027 | Lampu PJU & Riwayat Status |

## Fitur Utama
- **Portal Warga (tanpa login):** form pelaporan adaptif 4 kategori (*Jalan Rusak*, *Saluran Tersumbat*, *Sampah Menumpuk*, *Lampu Jalan Mati*), validasi berlapis browser + server, serta pelacakan tiket lengkap dengan linimasa riwayat penanganan.
- **Portal Petugas (wajib login):** antrean prioritas terurut otomatis dari skor tertinggi, filter pencarian (kategori, RT/RW, status, kata kunci), pop-up verifikasi & ubah status 4 tahap (`MASUK` → `DIVERIFIKASI` → `DIPROSES` → `SELESAI`), halaman *Riwayat Laporan Selesai*, serta *Dashboard Statistik Kelurahan* real-time.
- **Skor Prioritas Otomatis:** `Skor = min(100, Urgensi 40% + Dampak 35% + Lama Tunggu 25% + Bonus Kategori)`.

## Struktur Proyek
- `java-web/` — Proyek Maven Java Web (`src/main/java/com/wargasiaga/...` dan `src/main/webapp/...`)
- `database/wargasiaga_db.sql` — Skema 3 tabel (`issues`, `officers`, `resolution_history`) dan 42 data contoh
- `Class_Diagram_WargaSiaga.drawio` — Diagram kelas (sesuai kode akhir)

## Cara Menjalankan
1. Pastikan **JDK 17**, **MySQL 8** (port `3306`, user `root`, password `root` atau kosong), **Apache Tomcat 9** (wajib Tomcat 9 karena memakai `javax.servlet`), dan **Apache NetBeans** terpasang.
2. Buka folder `java-web/` di NetBeans, pilih server **Apache Tomcat 9**, lalu **Clean and Build** → **Run**.
3. Basis data `wargasiaga_db` dan 42 data contoh akan dibuat **otomatis** saat aplikasi pertama kali diakses (tidak perlu impor SQL manual).

## Akun Login Petugas (Data Contoh)
- `admin` / `admin123` (Bpk. Hendro — Koordinator Lapangan)
- `petugas1` / `password123` (Bpk. Suryono — Petugas Lapangan)
